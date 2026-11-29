// SPDX-FileCopyrightText: 2026 Daniel Campos Ramos
// SPDX-License-Identifier: GPL-3.0-or-later
#include "tokens.h"
#include <KLocalizedString>
#include <QDBusConnection>
#include <QDBusServiceWatcher>
#include <QFileInfo>
#include <QJsonDocument>
#include <QJsonObject>
#include <QProcess>

TokenSettings::TokenSettings(QObject *parent, const QVariantList &args)
    : QObject(parent)
    , m_helper(qEnvironmentVariableIsSet("SPARKY_TOKENS_HELPER") ? qEnvironmentVariable("SPARKY_TOKENS_HELPER")
                                                                 : QStringLiteral("/usr/bin/sparky-stereo-pkcs11"))
    , m_pkexec(qEnvironmentVariableIsSet("SPARKY_TOKENS_PKEXEC") ? qEnvironmentVariable("SPARKY_TOKENS_PKEXEC") : QStringLiteral("pkexec"))
    , m_software_helper(qEnvironmentVariableIsSet("SPARKY_TOKEN_SOFTWARE") ? qEnvironmentVariable("SPARKY_TOKEN_SOFTWARE")
                                                                           : QStringLiteral("/usr/libexec/sparky-ca/token-software"))
{
    if (!args.isEmpty() && args.first().toString() == QLatin1String("software")) {
        m_initialTab = 1;
        if (args.size() > 1)
            m_focusToken = args.at(1).toString();
    }
    refresh();
    refreshSoftware();
    // The metered note follows NetworkManager while the page is open: a connection that becomes metered, or stops
    // being metered, after the page was opened is said in the next confirmation (row 498, continuation 3)
    auto bus = QDBusConnection::systemBus();
    bus.connect(QStringLiteral("org.freedesktop.NetworkManager"), QStringLiteral("/org/freedesktop/NetworkManager"),
                QStringLiteral("org.freedesktop.DBus.Properties"), QStringLiteral("PropertiesChanged"), this,
                SLOT(networkPropertiesChanged(QString, QVariantMap, QStringList)));
    auto watcher = new QDBusServiceWatcher(QStringLiteral("org.freedesktop.NetworkManager"), bus, QDBusServiceWatcher::WatchForOwnerChange, this);
    connect(watcher, &QDBusServiceWatcher::serviceOwnerChanged, this, [this] {
        if (!m_softwareBusy)
            refreshSoftware();
    });
}

void TokenSettings::networkPropertiesChanged(const QString &interface, const QVariantMap &changed, const QStringList &invalidated)
{
    // while a fetch, install or remove runs, the list is read again when it ends
    if (interface == QLatin1String("org.freedesktop.NetworkManager") && !m_softwareBusy
        && (changed.contains(QStringLiteral("Metered")) || invalidated.contains(QStringLiteral("Metered"))))
        refreshSoftware();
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

void TokenSettings::setSoftwareMessage(const QString &message, bool failed)
{
    m_softwareMessage = message;
    m_softwareFailed = failed;
    Q_EMIT softwareMessageChanged();
}

void TokenSettings::runSoftware(const QStringList &arguments, bool privileged, std::function<void(int, const QVariantMap &)> done)
{
    if (!QFileInfo(m_software_helper).isExecutable()) {
        setSoftwareMessage(i18nd("kcm_sparky_tokens", "Sparky CA's token software helper is missing: %1", m_software_helper), true);
        return;
    }
    m_softwareBusy = true;
    Q_EMIT softwareBusyChanged();
    auto process = new QProcess(this);
    connect(process, &QProcess::finished, this, [this, process, done](int code, QProcess::ExitStatus status) {
        const QVariantMap reply = lastJson(process->readAllStandardOutput());
        process->deleteLater();
        m_softwareBusy = false;
        Q_EMIT softwareBusyChanged();
        done(status == QProcess::NormalExit ? code : -1, reply);
    });
    connect(process, &QProcess::errorOccurred, this, [this, process](QProcess::ProcessError error) {
        if (error != QProcess::FailedToStart)
            return;
        process->deleteLater();
        m_softwareBusy = false;
        Q_EMIT softwareBusyChanged();
        setSoftwareMessage(i18nd("kcm_sparky_tokens", "%1 could not be started.", m_pkexec), true);
    });
    if (privileged)
        process->start(m_pkexec, QStringList{m_software_helper} + arguments);
    else
        process->start(m_software_helper, arguments);
}

QString TokenSettings::failureText(const QString &code, const QVariantMap &detail) const
{
    const auto d = [&detail](const char *key) {
        return detail.value(QString::fromLatin1(key)).toString();
    };
    if (code == QLatin1String("authentication"))
        return i18nd("kcm_sparky_tokens", "Nothing was changed: authentication was cancelled or refused.");
    if (code == QLatin1String("no-connection"))
        return i18nd("kcm_sparky_tokens", "Nothing was downloaded: this computer could not reach the address (%1). Check the connection and try again.", d("reason"));
    if (code == QLatin1String("address-moved"))
        return i18nd("kcm_sparky_tokens", "Nothing was installed: the file is no longer at the address the edition knows (answer %1). The maker or its distributor moved it; the edition's list of token software needs its new address.", d("status"));
    if (code == QLatin1String("certificate-refused"))
        return i18nd("kcm_sparky_tokens", "Nothing was downloaded: the server's certificate could not be verified (%1), so the connection was not trusted.", d("reason"));
    if (code == QLatin1String("server-refused"))
        return i18nd("kcm_sparky_tokens", "Nothing was installed: the server refused the download (answer %1). Try again later.", d("status"));
    if (code == QLatin1String("download-failed") || code == QLatin1String("download-incomplete"))
        return i18nd("kcm_sparky_tokens", "Nothing was installed: the download was interrupted. Try again.");
    if (code == QLatin1String("size-changed"))
        return i18nd("kcm_sparky_tokens", "Nothing was installed: the file at the address is not the one the edition checked (its size changed). It may be a newer release; the edition's list of token software needs to be reviewed for it.");
    if (code == QLatin1String("checksum-mismatch") || code == QLatin1String("package-checksum-mismatch") || code == QLatin1String("package-unexpected") || code == QLatin1String("archive-unreadable") || code == QLatin1String("package-missing"))
        return i18nd("kcm_sparky_tokens", "Nothing was installed: the downloaded file does not match the one the edition checked (its SHA-256 differs), so it was deleted.");
    if (code == QLatin1String("signature-bad") || code == QLatin1String("signature-unreadable"))
        return i18nd("kcm_sparky_tokens", "Nothing was installed: the maker's signature on the package does not verify, so it was deleted.");
    if (code == QLatin1String("not-fetched"))
        return i18nd("kcm_sparky_tokens", "The package has to be downloaded and checked again before it is installed.");
    if (code == QLatin1String("licence-not-accepted"))
        return i18nd("kcm_sparky_tokens", "Nothing was installed: the maker's licence was not accepted.");
    if (code == QLatin1String("needs-foreign-architecture"))
        return i18nd("kcm_sparky_tokens", "Nothing was installed: this package needs 32-bit (i386) packages, which this computer does not take yet.");
    if (code == QLatin1String("apt-failed"))
        return i18nd("kcm_sparky_tokens", "The package manager could not install or remove the package: %1", d("log").trimmed().split(QLatin1Char('\n')).last());
    if (code == QLatin1String("module-missing"))
        return i18nd("kcm_sparky_tokens", "The package was installed, but its library %1 is not where the maker puts it.", d("module"));
    if (code == QLatin1String("not-installed"))
        return i18nd("kcm_sparky_tokens", "That software is not installed.");
    return i18nd("kcm_sparky_tokens", "The token software helper failed: %1", code);
}

static QString failureOf(int code, const QVariantMap &reply)
{
    if (code == 126 || code == 127)
        return QStringLiteral("authentication");
    const QString error = reply.value(QStringLiteral("error")).toString();
    return error.isEmpty() ? QStringLiteral("internal") : error;
}

void TokenSettings::refreshSoftware()
{
    runSoftware({QStringLiteral("list")}, false, [this](int code, const QVariantMap &reply) {
        if (code != 0 || reply.isEmpty()) {
            setSoftwareMessage(failureText(failureOf(code, reply), reply.value(QStringLiteral("detail")).toMap()), true);
            return;
        }
        m_software = reply;
        Q_EMIT softwareChanged();
    });
}

void TokenSettings::fetchSoftware(const QString &id)
{
    setSoftwareMessage(QString(), false);
    runSoftware({QStringLiteral("fetch"), id}, true, [this, id](int code, const QVariantMap &reply) {
        if (code != 0) {
            setSoftwareMessage(failureText(failureOf(code, reply), reply.value(QStringLiteral("detail")).toMap()), true);
            refreshSoftware();
            return;
        }
        Q_EMIT fetched(id);
        readLicence(id);
    });
}

void TokenSettings::readLicence(const QString &id)
{
    runSoftware({QStringLiteral("licence"), id}, false, [this, id](int code, const QVariantMap &reply) {
        if (code != 0) {
            setSoftwareMessage(failureText(failureOf(code, reply), reply.value(QStringLiteral("detail")).toMap()), true);
            return;
        }
        Q_EMIT licenceRead(id, reply.value(QStringLiteral("licence")).toString(), reply.value(QStringLiteral("path")).toString(),
                           reply.value(QStringLiteral("terms")).toString());
    });
}

void TokenSettings::installSoftware(const QString &id, bool addForeignArchitecture)
{
    QStringList arguments{QStringLiteral("install"), id, QStringLiteral("--accept-licence")};
    if (addForeignArchitecture)
        arguments << QStringLiteral("--add-foreign-architecture");
    runSoftware(arguments, true, [this](int code, const QVariantMap &reply) {
        if (code != 0)
            setSoftwareMessage(failureText(failureOf(code, reply), reply.value(QStringLiteral("detail")).toMap()), true);
        else
            setSoftwareMessage(i18nd("kcm_sparky_tokens", "Installed. The token is used by itself from now on."), false);
        refreshSoftware();
        refresh();
    });
}

void TokenSettings::removeSoftware(const QString &id)
{
    runSoftware({QStringLiteral("remove"), id}, true, [this](int code, const QVariantMap &reply) {
        if (code != 0)
            setSoftwareMessage(failureText(failureOf(code, reply), reply.value(QStringLiteral("detail")).toMap()), true);
        else
            setSoftwareMessage(i18nd("kcm_sparky_tokens", "Removed."), false);
        refreshSoftware();
        refresh();
    });
}

bool TokenSettings::startProgram(const QString &path)
{
    if (!QFileInfo(path).isExecutable())
        return false;
    return QProcess::startDetached(path, {});
}
