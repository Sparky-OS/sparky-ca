// SPDX-FileCopyrightText: 2026 Daniel Campos Ramos
// SPDX-License-Identifier: GPL-3.0-or-later
#include "core.h"
#include <KLocalizedString>
#include <QEventLoop>
#include <QHostAddress>
#include <QHostInfo>
#include <QNetworkAccessManager>
#include <QNetworkReply>
#include <QSslCertificate>
#include <QSslConfiguration>
#include <QTimer>

namespace SparkyCA
{
QByteArray download(const QUrl &url, const Transport &transport, qint64 limit, bool signedObject)
{
    // Plain HTTP is allowed only for objects whose own signature the caller verifies, such as CRLs.
    const bool plain = signedObject && url.scheme() == "http";
    if (!url.isValid() || (url.scheme() != "https" && !plain) || !url.userInfo().isEmpty() || url.host().isEmpty()) fail(i18n("Downloads require HTTPS."));
    QSslConfiguration ssl = QSslConfiguration::defaultConfiguration();
    if (!transport.caPem.isEmpty()) ssl.setCaCertificates(QSslCertificate::fromData(transport.caPem));
    if (!transport.issuerPem.isEmpty()) {
        QList<Certificate> issuers;
        for (const auto &cert : QSslCertificate::fromData(transport.issuerPem)) issuers.append(Certificate(cert.toPem()));
        if (issuers.isEmpty()) fail(i18n("Cannot parse TLS issuer chain."));
        X509_STORE *store = X509_STORE_new();
        if (transport.caPem.isEmpty()) {
            X509_STORE_set_default_paths(store);
        } else {
            const Certificate root(transport.caPem);
            X509_STORE_add_cert(store, root.get());
        }
        STACK_OF(X509) *chain = sk_X509_new_null();
        for (const auto &issuer : issuers) sk_X509_push(chain, issuer.get());
        bool valid = true;
        for (const auto &issuer : issuers) {
            X509_STORE_CTX *context = X509_STORE_CTX_new();
            X509_STORE_CTX_init(context, store, issuer.get(), chain);
            valid &= issuer.ca() && X509_verify_cert(context) == 1;
            X509_STORE_CTX_free(context);
        }
        sk_X509_free(chain);
        X509_STORE_free(store);
        if (!valid) fail(i18n("TLS issuer does not chain to a trusted root."));
        ssl.addCaCertificates(QSslCertificate::fromData(transport.issuerPem));
    }
    const QString host = url.host();
    // One request. Not followed: a redirect is an answer, and it is said with its target.
    const auto fetch = [&](const QUrl &target, bool byAddress, QByteArray &bytes, QString &problem) {
        QNetworkAccessManager manager;
        QNetworkRequest request(target);
        request.setSslConfiguration(ssl);
        request.setAttribute(QNetworkRequest::RedirectPolicyAttribute, QNetworkRequest::ManualRedirectPolicy);
        request.setTransferTimeout(30000);
        if (byAddress) {
            // The connection goes to one address of the host; the certificate, the TLS server name and the
            // Host header stay the host's own, so nothing about what is trusted changes.
            request.setPeerVerifyName(host);
            request.setRawHeader("Host", (url.port() > 0 ? host + QLatin1Char(':') + QString::number(url.port()) : host).toUtf8());
            request.setAttribute(QNetworkRequest::Http2AllowedAttribute, false);
        }
        QNetworkReply *reply = manager.get(request);
        QEventLoop loop;
        QTimer timer;
        timer.setSingleShot(true);
        QObject::connect(&timer, &QTimer::timeout, reply, &QNetworkReply::abort);
        QObject::connect(reply, &QNetworkReply::finished, &loop, &QEventLoop::quit);
        bool oversized = false;
        bytes.clear();
        QObject::connect(reply, &QNetworkReply::readyRead, &loop, [&] {
            bytes.append(reply->readAll());
            if (bytes.size() > limit) { oversized = true; reply->abort(); }
        });
        timer.start(30000);
        loop.exec();
        bytes.append(reply->readAll());
        if (oversized || bytes.size() > limit) fail(i18n("Download exceeds its size limit."));
        const int status = reply->attribute(QNetworkRequest::HttpStatusCodeAttribute).toInt();
        if (reply->error() == QNetworkReply::NoError && status == 200) return 200;
        if (status > 0 && status != 200) {
            // The server answered, with something else than the file.
            const QString to = reply->attribute(QNetworkRequest::RedirectionTargetAttribute).toUrl().toString();
            problem = to.isEmpty() ? QStringLiteral("HTTP %1").arg(status) : i18n("HTTP %1, a redirect to %2", status, to);
            return status;
        }
        problem = reply->errorString();
        return 0;
    };
    QByteArray bytes;
    QString problem;
    const int status = fetch(url, false, bytes, problem);
    if (status == 200) return bytes;
    if (status == 0) fail(i18n("HTTPS download failed: %1", problem));
    // The host answered, but not with the file. A host served from several addresses can have one that
    // lacks it (measured on ITI's host on 2026-12-13: one of three redirected the SHA-512 file's address
    // to a general page). Each address is asked in turn and each answer is said; the file is verified by
    // its caller whichever address served it.
    QStringList answers{i18n("%1 answered %2", host, problem)};
    QHostAddress literal;
    const QList<QHostAddress> addresses = literal.setAddress(host) ? QList<QHostAddress>() : QHostInfo::fromName(host).addresses();
    if (addresses.size() > 1) {
        for (const QHostAddress &address : addresses) {
            QUrl target = url;
            target.setHost(address.toString());
            QString other;
            const int answer = fetch(target, true, bytes, other);
            if (answer == 200) {
                fprintf(stderr, "%s\n", qUtf8Printable(i18n("%1; its address %2 served %3.", answers.join(QStringLiteral("; ")), address.toString(), url.fileName())));
                return bytes;
            }
            answers.append(i18n("its address %1 answered %2", address.toString(), other));
        }
    }
    fail(i18n("HTTPS download failed: %1", answers.join(QStringLiteral("; "))));
    return bytes;
}
}
