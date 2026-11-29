// SPDX-FileCopyrightText: 2026 Daniel Campos Ramos
// SPDX-License-Identifier: GPL-3.0-or-later
// Tokens and Smart Cards (row 498): the readers and tokens connected, the PKCS#11 libraries on this computer, what
// Automatic picks and why, and the person's choice (Automatic, a library, or a library file), applied through polkit.
import QtQuick
import QtQuick.Controls as QQC2
import QtQuick.Layouts
import org.kde.kirigami as Kirigami
import org.kde.kcmutils as KCM

KCM.SimpleKCM {
    id: page
    property var tokens
    readonly property var report: tokens ? tokens.report : ({})
    readonly property var decision: report.decision || ({})
    readonly property var libraries: report.libraries || []
    readonly property var readBack: tokens ? tokens.readBack : ({})
    readonly property bool byHand: !!report.hand
    property string selection: ""
    property int tab: tokens ? tokens.initialTab : 0
    property string focusToken: tokens ? tokens.focusToken : ""

    function libraryName(path) {
        for (const l of libraries) { if (l.path && l.path === path) return l.name }
        return path
    }
    function libraryOf(id) {
        for (const l of libraries) { if (l.id === id) return l }
        return null
    }
    function reasonText() {
        const a = decision.args || []
        switch (decision.reason) {
        case "token": return i18nd("kcm_sparky_tokens", "Automatic uses %1 for the token %2.", a[1], a[0])
        case "card": return i18nd("kcm_sparky_tokens", "Automatic uses OpenSC for the card in %1, which the edition's table does not know.", a[0])
        case "last": return i18nd("kcm_sparky_tokens", "No token is connected: Automatic keeps %1, the library last used for a token.", libraryName(decision.path))
        case "reader": return i18nd("kcm_sparky_tokens", "Automatic uses OpenSC: a smart card reader is connected.")
        case "softhsm": return i18nd("kcm_sparky_tokens", "Automatic uses SoftHSM: no reader or token is connected, and SoftHSM is installed.")
        case "nothing": return i18nd("kcm_sparky_tokens", "Nothing is used: no reader or token is connected, and SoftHSM is not installed.")
        case "token-library-missing": return i18nd("kcm_sparky_tokens", "Nothing is used for the token %1: its library is not installed, and no other library is used in its place.", a[0])
        case "hand": return i18nd("kcm_sparky_tokens", "Set by hand in /etc/default/pkcs11-daemon: %1. That setting wins; remove its PKCS11_LIB line to use the choices on this page.", decision.path)
        case "hand-missing": return i18nd("kcm_sparky_tokens", "PKCS11_LIB in /etc/default/pkcs11-daemon names %1, which is not on this computer, so nothing is used.", a[0])
        case "chosen": return i18nd("kcm_sparky_tokens", "Chosen on this page: %1.", a[0])
        case "chosen-missing": return i18nd("kcm_sparky_tokens", "The library chosen on this page, %1, is not on this computer any more, so nothing is used in its place.", a[0])
        }
        return ""
    }
    function sizeText(bytes) { return Number(bytes / 1e6).toLocaleString(Qt.locale(), "f", 1) }
    function missingText(problem) {
        // args: token, library, maker, who offers it, where, size
        const a = problem.args
        const lib = libraries.find(l => l.name === a[1]) || ({})
        const offered = lib.offered || ({})
        let text = i18nd("kcm_sparky_tokens", "The token %1 needs %2 by %3, which is not installed on this computer.", a[0], a[1], a[2])
        text += " " + i18nd("kcm_sparky_tokens", "Its maker's software is installed from the Token software tab, in its current version; once it is installed, the token is used by itself.")
        return text
    }
    function slotText(slot) {
        if (!slot.token_present)
            return i18nd("kcm_sparky_tokens", "Slot %1, %2: no token", slot.id, slot.description || "")
        const tok = slot.token || ({})
        if (tok.recognized)
            return i18nd("kcm_sparky_tokens", "Slot %1, %2: token “%3” by %4", slot.id, slot.description || "", tok.label, tok.manufacturer)
        if (tok.recognized === false)
            return i18nd("kcm_sparky_tokens", "Slot %1, %2: token not recognized by this library", slot.id, slot.description || "")
        return i18nd("kcm_sparky_tokens", "Slot %1, %2: %3", slot.id, slot.description || "", tok.error || "?")
    }
    function currentSelection() {
        const c = report.choice || "auto"
        return c
    }

    Connections {
        target: page.tokens
        function onReportChanged() { page.selection = page.currentSelection() }
    }
    Component.onCompleted: selection = currentSelection()

    header: QQC2.TabBar {
        id: tabs
        currentIndex: page.tab
        onCurrentIndexChanged: page.tab = currentIndex
        QQC2.TabButton { text: i18nd("kcm_sparky_tokens", "This computer") }
        QQC2.TabButton { objectName: "softwareTab"; text: i18nd("kcm_sparky_tokens", "Token software") }
    }

    ColumnLayout {
    spacing: Kirigami.Units.largeSpacing
    TokenSoftwareView {
        Layout.fillWidth: true
        visible: page.tab === 1
        tokens: page.tokens
        focusToken: page.focusToken
    }
    ColumnLayout {
        visible: page.tab === 0
        Layout.fillWidth: true
        spacing: Kirigami.Units.largeSpacing

        Kirigami.InlineMessage {
            Layout.fillWidth: true
            objectName: "errorMessage"
            visible: !!(page.tokens && page.tokens.error)
            type: Kirigami.MessageType.Error
            text: page.tokens ? page.tokens.error : ""
        }
        Repeater {
            model: (page.report.problems || []).filter(p => p.key.indexOf("pkcs11-token-") === 0)
            delegate: Kirigami.InlineMessage {
                required property var modelData
                Layout.fillWidth: true
                objectName: "missingLibrary"
                visible: true
                type: Kirigami.MessageType.Warning
                text: page.missingText(modelData)
                actions: [
                    Kirigami.Action {
                        text: i18nd("kcm_sparky_tokens", "Install its software…")
                        icon.name: "download"
                        onTriggered: { page.focusToken = modelData.args[0]; page.tab = 1 }
                    }
                ]
            }
        }

        Kirigami.FormLayout {
            Layout.fillWidth: true

            Kirigami.Separator { Kirigami.FormData.label: i18nd("kcm_sparky_tokens", "Readers and tokens"); Kirigami.FormData.isSection: true }
            QQC2.Label {
                visible: page.tokens && page.tokens.loaded && !(page.report.readers || []).length
                text: page.report.pcsc_error ? i18nd("kcm_sparky_tokens", "The smart card service (pcscd) could not be read: %1", page.report.pcsc_error)
                                             : i18nd("kcm_sparky_tokens", "No smart card reader or token is connected.")
                wrapMode: Text.Wrap
                Layout.maximumWidth: Kirigami.Units.gridUnit * 30
            }
            ColumnLayout {
                Kirigami.FormData.label: i18nd("kcm_sparky_tokens", "Reader:")
                visible: (page.report.readers || []).length > 0
                Repeater {
                    model: page.report.readers || []
                    delegate: QQC2.Label {
                        required property var modelData
                        objectName: "reader"
                        text: modelData.card ? i18nd("kcm_sparky_tokens", "%1, a card answering %2", modelData.name, modelData.atr)
                                             : i18nd("kcm_sparky_tokens", "%1, no card", modelData.name)
                        wrapMode: Text.Wrap
                        Layout.maximumWidth: Kirigami.Units.gridUnit * 30
                    }
                }
            }
            ColumnLayout {
                Kirigami.FormData.label: i18nd("kcm_sparky_tokens", "Token:")
                visible: (page.report.tokens || []).length > 0
                Repeater {
                    model: page.report.tokens || []
                    delegate: QQC2.Label {
                        required property var modelData
                        text: modelData.icp ? i18nd("kcm_sparky_tokens", "%1, used for ICP-Brasil certificates", modelData.name) : modelData.name
                        font.bold: true
                    }
                }
            }

            Kirigami.Separator { Kirigami.FormData.label: i18nd("kcm_sparky_tokens", "Library in use"); Kirigami.FormData.isSection: true }
            QQC2.Label {
                objectName: "decision"
                text: page.reasonText()
                wrapMode: Text.Wrap
                Layout.maximumWidth: Kirigami.Units.gridUnit * 30
            }
            QQC2.Label {
                visible: !!page.decision.path
                text: page.decision.path || ""
                font.family: "monospace"
            }
            QQC2.Label {
                visible: page.tokens && page.tokens.loaded
                wrapMode: Text.Wrap
                Layout.maximumWidth: Kirigami.Units.gridUnit * 30
                text: {
                    const d = page.report.daemon || ({})
                    if (!d.installed)
                        return i18nd("kcm_sparky_tokens", "The token service (pkcs11-daemon) is not installed; the library reaches the programs that use p11-kit.")
                    if (d.active === "active")
                        return i18nd("kcm_sparky_tokens", "The token service (pkcs11-daemon) is running with %1.", d.library || "?")
                    return i18nd("kcm_sparky_tokens", "The token service (pkcs11-daemon) is not running.")
                }
            }
            QQC2.Label {
                visible: page.tokens && page.tokens.loaded && !!page.decision.path
                wrapMode: Text.Wrap
                Layout.maximumWidth: Kirigami.Units.gridUnit * 30
                text: {
                    const m = page.report.module_file || ({})
                    if (m.by_hand)
                        return i18nd("kcm_sparky_tokens", "p11-kit: %1 was changed by hand and is left as it is.", m.path)
                    if (m.exists)
                        return i18nd("kcm_sparky_tokens", "p11-kit: registered by this page in %1.", m.path)
                    return i18nd("kcm_sparky_tokens", "p11-kit: registered by its own package.")
                }
            }

            Kirigami.Separator { Kirigami.FormData.label: i18nd("kcm_sparky_tokens", "Choose the library"); Kirigami.FormData.isSection: true }
            QQC2.ButtonGroup { id: choices }
            QQC2.RadioButton {
                objectName: "choiceAuto"
                QQC2.ButtonGroup.group: choices
                enabled: !page.byHand
                text: i18nd("kcm_sparky_tokens", "Automatic, from the tokens and readers connected")
                checked: page.selection === "auto"
                onToggled: if (checked) page.selection = "auto"
            }
            ColumnLayout {
                Repeater {
                    model: page.libraries.filter(l => l.installed)
                    delegate: QQC2.RadioButton {
                        required property var modelData
                        QQC2.ButtonGroup.group: choices
                        enabled: !page.byHand
                        text: i18nd("kcm_sparky_tokens", "%1, by %2 (%3)", modelData.name, modelData.maker,
                                    modelData.kind === "free" ? i18nd("kcm_sparky_tokens", "free") : i18nd("kcm_sparky_tokens", "closed"))
                        checked: page.selection === "library:" + modelData.id
                        onToggled: if (checked) page.selection = "library:" + modelData.id
                    }
                }
            }
            RowLayout {
                QQC2.RadioButton {
                    id: pathChoice
                    QQC2.ButtonGroup.group: choices
                    enabled: !page.byHand
                    text: i18nd("kcm_sparky_tokens", "Another library file:")
                    checked: page.selection.indexOf("path:") === 0
                    onToggled: if (checked) page.selection = "path:" + pathField.text
                }
                QQC2.TextField {
                    id: pathField
                    enabled: pathChoice.checked && !page.byHand
                    placeholderText: i18nd("kcm_sparky_tokens", "Absolute path of a PKCS#11 library")
                    text: (page.report.choice || "").indexOf("path:") === 0 ? page.report.choice.slice(5) : ""
                    Layout.preferredWidth: Kirigami.Units.gridUnit * 18
                    onTextEdited: page.selection = "path:" + text
                }
            }
            QQC2.Button {
                objectName: "apply"
                text: i18nd("kcm_sparky_tokens", "Apply")
                icon.name: "dialog-ok-apply"
                enabled: !page.byHand && page.tokens && !page.tokens.busy && page.selection !== (page.report.choice || "auto")
                         && page.selection !== "path:"
                onClicked: {
                    const s = page.selection
                    page.tokens.choose(s === "auto" ? "auto" : s.slice(s.indexOf(":") + 1))
                }
            }
            QQC2.Label {
                text: i18nd("kcm_sparky_tokens", "Applying asks for your own password and restarts the token service; no PIN is asked for here.")
                wrapMode: Text.Wrap
                opacity: 0.8
                Layout.maximumWidth: Kirigami.Units.gridUnit * 30
            }

            Kirigami.Separator {
                visible: !!(page.readBack && page.readBack.library)
                Kirigami.FormData.label: page.readBack.through === "pkcs11-daemon" ? i18nd("kcm_sparky_tokens", "Read back through the token service")
                                                                                    : i18nd("kcm_sparky_tokens", "Read back from the library")
                Kirigami.FormData.isSection: true
            }
            QQC2.Label {
                visible: !!(page.readBack && page.readBack.error)
                text: i18nd("kcm_sparky_tokens", "The slots could not be read: %1", page.readBack.error || "")
                wrapMode: Text.Wrap
            }
            ColumnLayout {
                visible: !!(page.readBack && page.readBack.slots && page.readBack.slots.length)
                Repeater {
                    model: (page.readBack && page.readBack.slots) || []
                    delegate: QQC2.Label {
                        required property var modelData
                        objectName: "readBackSlot"
                        text: page.slotText(modelData)
                        wrapMode: Text.Wrap
                        Layout.maximumWidth: Kirigami.Units.gridUnit * 30
                    }
                }
            }

            Kirigami.Separator { Kirigami.FormData.label: i18nd("kcm_sparky_tokens", "Libraries on this computer"); Kirigami.FormData.isSection: true }
            GridLayout {
                columns: 2
                Repeater {
                    model: page.libraries
                    delegate: QQC2.Label {
                        required property var modelData
                        text: modelData.name + ":"
                        Layout.row: index
                        Layout.column: 0
                        Layout.alignment: Qt.AlignRight | Qt.AlignTop
                        required property int index
                    }
                }
                Repeater {
                model: page.libraries
                delegate: QQC2.Label {
                    required property var modelData
                    required property int index
                    Layout.row: index
                    Layout.column: 1
                    wrapMode: Text.Wrap
                    Layout.maximumWidth: Kirigami.Units.gridUnit * 30
                    text: modelData.installed
                          ? (modelData.registered ? i18nd("kcm_sparky_tokens", "%1, by %2, registered with p11-kit", modelData.path, modelData.maker)
                                                  : i18nd("kcm_sparky_tokens", "%1, by %2", modelData.path, modelData.maker))
                          : i18nd("kcm_sparky_tokens", "not installed (package %1, by %2)", modelData.package, modelData.maker)
                    opacity: modelData.installed ? 1 : 0.8
                }
                }
            }
            QQC2.Button {
                text: i18nd("kcm_sparky_tokens", "Look again")
                icon.name: "view-refresh"
                enabled: page.tokens && !page.tokens.busy
                onClicked: page.tokens.refresh()
            }
        }
    }
    }
}
