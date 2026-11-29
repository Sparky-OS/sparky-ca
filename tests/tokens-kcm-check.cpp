// SPDX-FileCopyrightText: 2026 Daniel Campos Ramos
// SPDX-License-Identifier: GPL-3.0-or-later
// tokens-kcm-check PLUGIN PREFIX [CHOICE]   load the Tokens and Smart Cards KCM (row 498) in a window, wait for its
// report, save PREFIX.png and print what the page shows as JSON; with CHOICE ("auto", a library id or a path), apply it
// through the page's backend (pkexec sparky-stereo-pkcs11 --set CHOICE), wait for the answer, save PREFIX-applied.png.
#include <KPluginMetaData>
#include <KQuickConfigModule>
#include <KQuickConfigModuleLoader>
#include <QApplication>
#include <QFileInfo>
#include <QIcon>
#include <QJsonArray>
#include <QJsonDocument>
#include <QJsonObject>
#include <QQuickItem>
#include <QQuickWindow>
#include <QTest>
#include <QTextStream>

static void collect(QQuickItem *item, const QString &name, QList<QQuickItem *> &found)
{
    for (auto child : item->childItems()) {
        if (child->objectName() == name && child->isVisible())
            found.append(child);
        collect(child, name, found);
    }
}

static QList<QQuickItem *> named(QQuickItem *item, const QString &name)
{
    QList<QQuickItem *> found;
    collect(item, name, found);
    return found;
}

static QJsonObject shown(QQuickItem *item, QObject *tokens)
{
    QJsonArray missing;
    for (auto child : named(item, QStringLiteral("missingLibrary")))
        missing.append(child->property("text").toString());
    QJsonArray readBack;
    for (auto child : named(item, QStringLiteral("readBackSlot")))
        readBack.append(child->property("text").toString());
    const auto decisions = named(item, QStringLiteral("decision"));
    auto decision = decisions.isEmpty() ? nullptr : decisions.first();
    auto error = item->findChild<QQuickItem *>(QStringLiteral("errorMessage"));
    return {{"decision", decision ? decision->property("text").toString() : QString()},
            {"missing", missing},
            {"readBack", readBack},
            {"error", tokens->property("error").toString()},
            {"errorShown", error && error->isVisible()}};
}

int main(int argc, char **argv)
{
    QApplication app(argc, argv);
    app.setApplicationName(QStringLiteral("tokens-kcm-check"));
    if (qEnvironmentVariableIsSet("TOKENS_ICON_THEME"))
        QIcon::setThemeName(qEnvironmentVariable("TOKENS_ICON_THEME"));
    if (argc != 3 && argc != 4)
        return 2;
    const auto module = KQuickConfigModuleLoader::loadModule(KPluginMetaData(QFileInfo(QString::fromLocal8Bit(argv[1])).absoluteFilePath()));
    if (!module.plugin)
        return 3;
    auto item = module.plugin->mainUi();
    auto tokens = module.plugin->property("tokens").value<QObject *>();
    if (!item || !tokens)
        return 4;
    QQuickWindow window;
    window.setTitle(QStringLiteral("Tokens and Smart Cards — System Settings"));
    window.resize(1000, 1100);
    item->setParentItem(window.contentItem());
    item->setSize(window.size());
    window.show();
    if (!QTest::qWaitFor([&] { return tokens->property("loaded").toBool() || !tokens->property("error").toString().isEmpty(); }, 30000))
        return 5;
    QTest::qWait(1500);
    QJsonObject report{{"before", shown(item, tokens)}};
    window.grabWindow().save(QString::fromLocal8Bit(argv[2]) + ".png");
    if (argc == 4) {
        QMetaObject::invokeMethod(tokens, "choose", Q_ARG(QString, QString::fromLocal8Bit(argv[3])));
        QTest::qWait(500);
        if (!QTest::qWaitFor([&] { return !tokens->property("busy").toBool(); }, 120000))
            return 6;
        QTest::qWait(1500);
        report.insert("after", shown(item, tokens));
        window.grabWindow().save(QString::fromLocal8Bit(argv[2]) + "-applied.png");
    }
    item->setParentItem(nullptr);
    QTextStream(stdout) << QJsonDocument(report).toJson(QJsonDocument::Compact) << '\n';
    delete module.plugin;
    return 0;
}
