// SPDX-FileCopyrightText: 2026 Daniel Campos Ramos
// SPDX-License-Identifier: GPL-3.0-or-later
#include "tokens.h"
#include <KLocalizedString>
#include <QFileInfo>
#include <QJsonDocument>
#include <QJsonObject>
#include <QProcess>

TokenSettings::TokenSettings(QObject *parent)
    : QObject(parent)
    , m_helper(qEnvironmentVariableIsSet("SPARKY_TOKENS_HELPER") ? qEnvironmentVariable("SPARKY_TOKENS_HELPER")
                                                                 : QStringLiteral("/usr/bin/sparky-stereo-pkcs11"))
    , m_pkexec(qEnvironmentVariableIsSet("SPARKY_TOKENS_PKEXEC") ? qEnvironmentVariable("SPARKY_TOKENS_PKEXEC") : QStringLiteral("pkexec"))
{
    refresh();
}

bool TokenSettings::helperFound() const
{
    return QFileInfo(m_helper).isExecutable();
}

void TokenSettings::setError(const QString &error)
{
    if (m_error != error) {
        m_error = error;
        Q_EMIT errorChanged();
    }
}

void TokenSettings::run(const QString &program, const QStringList &arguments, std::function<void(int, const QByteArray &, const QByteArray &)> done)
{
    m_busy = true;
    Q_EMIT busyChanged();
    auto process = new QProcess(this);
    connect(process, &QProcess::finished, this, [this, process, done](int code, QProcess::ExitStatus status) {
        const QByteArray out = process->readAllStandardOutput();
        const QByteArray err = process->readAllStandardError();
        process->deleteLater();
        m_busy = false;
        Q_EMIT busyChanged();
        done(status == QProcess::NormalExit ? code : -1, out, err);
    });
    connect(process, &QProcess::errorOccurred, this, [this, process, program](QProcess::ProcessError error) {
        if (error != QProcess::FailedToStart)
            return;
        process->deleteLater();
        m_busy = false;
        Q_EMIT busyChanged();
        setError(i18nd("kcm_sparky_tokens", "%1 could not be started.", program));
    });
    process->start(program, arguments);
}

static QVariantMap lastJson(const QByteArray &out)
{
    // the helper's answer is its last JSON object; anything before it is the helper's own log
    const int start = out.indexOf('{');
    if (start < 0)
        return {};
    return QJsonDocument::fromJson(out.mid(start)).object().toVariantMap();
}

void TokenSettings::refresh()
{
    if (!helperFound()) {
        setError(i18nd("kcm_sparky_tokens", "The hardware layer's tool sparky-stereo-pkcs11 is not installed (sparky-stereo-hardware 0.1.48 or newer)."));
        return;
    }
    run(m_helper, {QStringLiteral("--list"), QStringLiteral("--json")}, [this](int code, const QByteArray &out, const QByteArray &err) {
        const QVariantMap report = lastJson(out);
        if (code != 0 || report.isEmpty()) {
            setError(i18nd("kcm_sparky_tokens", "What is connected could not be read: %1", QString::fromUtf8(err).trimmed()));
            return;
        }
        setError(m_pendingError);
        m_pendingError.clear();
        m_report = report;
        m_loaded = true;
        Q_EMIT reportChanged();
    });
}

void TokenSettings::choose(const QString &value)
{
    if (value.isEmpty())
        return;
    run(m_pkexec, {m_helper, QStringLiteral("--set"), value}, [this](int code, const QByteArray &out, const QByteArray &err) {
        // pkexec: 126 the person dismissed the dialog or was not authorized, 127 not authorized
        if (code == 126 || code == 127) {
            m_pendingError = i18nd("kcm_sparky_tokens", "The change was not made: authentication was cancelled or refused.");
            setError(m_pendingError);
            refresh();
            return;
        }
        const QVariantMap report = lastJson(out);
        if (code != 0 || report.isEmpty()) {
            const QString why = QString::fromUtf8(err).trimmed();
            m_pendingError = i18nd("kcm_sparky_tokens", "The change was not made: %1", why.isEmpty() ? QString::number(code) : why);
            setError(m_pendingError);
            refresh();
            return;
        }
        setError(QString());
        m_readBack = report.value(QStringLiteral("read_back")).toMap();
        m_report = report;
        m_loaded = true;
        Q_EMIT reportChanged();
    });
}
