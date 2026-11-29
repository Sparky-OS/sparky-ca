// SPDX-FileCopyrightText: 2026 Daniel Campos Ramos
// SPDX-License-Identifier: GPL-3.0-or-later
#pragma once
#include <QObject>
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
public:
    explicit TokenSettings(QObject *parent = nullptr);
    QVariantMap report() const { return m_report; }
    QVariantMap readBack() const { return m_readBack; }
    bool busy() const { return m_busy; }
    QString error() const { return m_error; }
    bool helperFound() const;
    bool loaded() const { return m_loaded; }
    Q_INVOKABLE void refresh();
    // "auto", a library id of the hardware layer's table, or an absolute path
    Q_INVOKABLE void choose(const QString &value);

Q_SIGNALS:
    void reportChanged();
    void busyChanged();
    void errorChanged();

private:
    void run(const QString &program, const QStringList &arguments, std::function<void(int, const QByteArray &, const QByteArray &)> done);
    void setError(const QString &error);
    QString m_helper;
    QString m_pkexec;
    QVariantMap m_report;
    QVariantMap m_readBack;
    QString m_error;
    QString m_pendingError; // said after the refresh that follows a refused change
    bool m_busy = false;
    bool m_loaded = false;
};
