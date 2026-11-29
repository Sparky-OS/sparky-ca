// SPDX-FileCopyrightText: 2026 Daniel Campos Ramos
// SPDX-License-Identifier: GPL-3.0-or-later
#pragma once
#include <QObject>
#include <QVariantList>
#include <QStringList>
#include <QVariantMap>
#include <functional>

// The Tokens and Smart Cards page's backend (row 498): what the edition's hardware layer reads and decides
// (sparky-stereo-pkcs11 --list --json, run as the person) and the person's choice of the system's PKCS#11 library,
// applied through polkit with the person's own authentication (pkexec sparky-stereo-pkcs11 --set), whose answer
// carries the slot list read back. No PIN is asked for, sent or kept.
class TokenSettings : public QObject
{
    Q_OBJECT
    Q_PROPERTY(QVariantMap report READ report NOTIFY reportChanged)
    Q_PROPERTY(QVariantMap readBack READ readBack NOTIFY reportChanged)
    Q_PROPERTY(bool busy READ busy NOTIFY busyChanged)
    Q_PROPERTY(QString error READ error NOTIFY errorChanged)
    Q_PROPERTY(bool helperFound READ helperFound CONSTANT)
    Q_PROPERTY(bool loaded READ loaded NOTIFY reportChanged)
    // Token software (row 498, continuation 2): each token's maker package, installed from its maker on the person's
    // word through /usr/libexec/sparky-ca/token-software (list as the person; fetch, install and remove through polkit).
    Q_PROPERTY(QVariantMap software READ software NOTIFY softwareChanged)
    Q_PROPERTY(bool softwareBusy READ softwareBusy NOTIFY softwareBusyChanged)
    Q_PROPERTY(QString softwareMessage READ softwareMessage NOTIFY softwareMessageChanged)
    Q_PROPERTY(bool softwareFailed READ softwareFailed NOTIFY softwareMessageChanged)
    Q_PROPERTY(int initialTab READ initialTab CONSTANT)
    Q_PROPERTY(QString focusToken READ focusToken CONSTANT)
public:
    explicit TokenSettings(QObject *parent = nullptr, const QVariantList &args = {});
    QVariantMap report() const { return m_report; }
    QVariantMap readBack() const { return m_readBack; }
    bool busy() const { return m_busy; }
    QString error() const { return m_error; }
    bool helperFound() const;
    bool loaded() const { return m_loaded; }
    Q_INVOKABLE void refresh();
    // "auto", a library id of the hardware layer's table, or an absolute path
    Q_INVOKABLE void choose(const QString &value);
    QVariantMap software() const { return m_software; }
    bool softwareBusy() const { return m_softwareBusy; }
    QString softwareMessage() const { return m_softwareMessage; }
    bool softwareFailed() const { return m_softwareFailed; }
    int initialTab() const { return m_initialTab; }
    QString focusToken() const { return m_focusToken; }
    Q_INVOKABLE void refreshSoftware();
    Q_INVOKABLE void fetchSoftware(const QString &id);
    Q_INVOKABLE void readLicence(const QString &id);
    Q_INVOKABLE void installSoftware(const QString &id, bool addForeignArchitecture);
    Q_INVOKABLE void removeSoftware(const QString &id);
    Q_INVOKABLE bool startProgram(const QString &path);
    Q_INVOKABLE QString failureText(const QString &code, const QVariantMap &detail) const;

Q_SIGNALS:
    void reportChanged();
    void busyChanged();
    void errorChanged();
    void softwareChanged();
    void softwareBusyChanged();
    void softwareMessageChanged();
    void fetched(const QString &id);
    void licenceRead(const QString &id, const QString &text, const QString &path, const QString &terms);

private Q_SLOTS:
    void networkPropertiesChanged(const QString &interface, const QVariantMap &changed, const QStringList &invalidated);

private:
    void run(const QString &program, const QStringList &arguments, std::function<void(int, const QByteArray &, const QByteArray &)> done);
    void setError(const QString &error);
    void runSoftware(const QStringList &arguments, bool privileged, std::function<void(int, const QVariantMap &)> done);
    void setSoftwareMessage(const QString &message, bool failed);
    QString m_helper;
    QString m_pkexec;
    QVariantMap m_report;
    QVariantMap m_readBack;
    QString m_error;
    QString m_pendingError; // said after the refresh that follows a refused change
    bool m_busy = false;
    bool m_loaded = false;
    QString m_software_helper;
    QVariantMap m_software;
    bool m_softwareBusy = false;
    QString m_softwareMessage;
    bool m_softwareFailed = false;
    int m_initialTab = 0;
    QString m_focusToken;
};
