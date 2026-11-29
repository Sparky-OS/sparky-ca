// SPDX-FileCopyrightText: 2026 Daniel Campos Ramos
// SPDX-License-Identifier: GPL-3.0-or-later
// Token software (row 498, continuation 2): one installer per token, the maker's package for it in its current
// version, fetched from the maker or its distributor only when the person installs it, the size said first, the
// file checked against the edition's reviewed SHA-256, the maker's licence shown before it is installed.
import QtQuick
import QtQuick.Controls as QQC2
import QtQuick.Layouts
import org.kde.kirigami as Kirigami
import org.kde.kcmutils as KCM

ColumnLayout {
    id: view
    property var tokens
    property string focusToken: ""
    readonly property var software: tokens ? tokens.software : ({})
    readonly property var installers: software.software || []
    readonly property var models: {
        const rows = (software.tokens || []).slice()
        const f = view.focusToken
        if (f.length > 0)
            rows.sort((a, b) => ((b.id === f || b.name === f) ? 1 : 0) - ((a.id === f || a.name === f) ? 1 : 0))
        return rows
    }
    property string pendingId: ""
    spacing: Kirigami.Units.largeSpacing

    function installer(id) {
        for (const s of installers) { if (s.id === id) return s }
        return null
    }
    function sizeText(bytes) { return i18nd("kcm_sparky_tokens", "%1 MB", Number(bytes / 1e6).toLocaleString(Qt.locale(), "f", 1)) }
    function stateText(s) {
        if (s.state === "installed")
            return i18nd("kcm_sparky_tokens", "Installed: %1, the maker's current version.", s.installed_version)
        if (s.state === "other-version")
            return i18nd("kcm_sparky_tokens", "Installed: %1. The maker's current version is %2.", s.installed_version, s.version)
        return i18nd("kcm_sparky_tokens", "Not installed.")
    }
    function sourceText(s) {
        const where = s.publisher_role === "maker" ? i18nd("kcm_sparky_tokens", "from %1, its maker", s.publisher)
                    : s.publisher_role === "authority" ? i18nd("kcm_sparky_tokens", "from %1, the certificate authority that keeps the maker's last package", s.publisher)
                    : i18nd("kcm_sparky_tokens", "from %1, a distributor of %2", s.publisher, s.maker)
        return i18nd("kcm_sparky_tokens", "%1 %2 by %3 (%4), %5, a download of %6.", s.product, s.version, s.maker, s.released, where, sizeText(s.size))
    }
    function noteText(note) {
        switch (note) {
        case "needs-i386": return i18nd("kcm_sparky_tokens", "Its maker's package needs 32-bit (i386) libraries: installing it adds the i386 architecture to this computer and the packages apt names for it. Dexon's newest release, 2.0.8, has only a 32-bit library, which 64-bit programs cannot load.")
        case "own-pcscd": return i18nd("kcm_sparky_tokens", "Its maker's installer runs a smart card service of its own (pcscd_wd) beside the system's, and leaves two of its folders writable by every user.")
        case "old-package": return i18nd("kcm_sparky_tokens", "This package dates from 2015; whether it still opens the token on this system is known only with the token.")
        }
        return ""
    }
    function termsText(code) {
        switch (code) {
        case "personal-no-public-server": return i18nd("kcm_sparky_tokens", "Its licence is personal and cannot be passed on, and its copies may not be placed on a public server.")
        case "no-third-parties": return i18nd("kcm_sparky_tokens", "Its licence does not let it be passed to third parties without the maker's written consent.")
        case "no-licence-text": return i18nd("kcm_sparky_tokens", "No licence text comes with the maker's package.")
        }
        return ""
    }
    function elsewhereText(s) {
        const e = s.elsewhere
        if (!e || e.version === s.version)
            return ""
        return i18nd("kcm_sparky_tokens", "%1 hosts an older copy (%2, %3); the edition installs the maker's current one.", e.by, e.version, e.date)
    }

    Connections {
        target: view.tokens
        function onLicenceRead(id, text, path, terms) {
            licenceDialog.softwareId = id
            licenceDialog.licenceText = text
            licenceDialog.terms = terms
            licenceDialog.open()
        }
    }

    Kirigami.InlineMessage {
        Layout.fillWidth: true
        objectName: "softwareMessage"
        visible: !!(view.tokens && view.tokens.softwareMessage)
        type: view.tokens && view.tokens.softwareFailed ? Kirigami.MessageType.Error : Kirigami.MessageType.Positive
        text: view.tokens ? view.tokens.softwareMessage : ""
    }
    QQC2.Label {
        Layout.fillWidth: true
        wrapMode: Text.Wrap
        text: i18nd("kcm_sparky_tokens", "Each token's own software, from its maker. Nothing is downloaded until you choose Install; the file is checked against the copy the edition reviewed before anything is installed, and the maker's licence is shown first.")
    }
    QQC2.Label {
        Layout.fillWidth: true
        wrapMode: Text.Wrap
        visible: view.software.metered === "yes"
        color: Kirigami.Theme.neutralTextColor
        text: i18nd("kcm_sparky_tokens", "This connection is metered: each download below counts against it, with the size shown on its button.")
    }
    QQC2.BusyIndicator { visible: !!(view.tokens && view.tokens.softwareBusy); running: visible }

    Repeater {
        model: view.models
        delegate: Kirigami.AbstractCard {
            id: card
            required property var modelData
            readonly property var soft: modelData.software.length ? view.installer(modelData.software[0]) : null
            objectName: "softwareRow"
            Layout.fillWidth: true
            contentItem: ColumnLayout {
                spacing: Kirigami.Units.smallSpacing
                Kirigami.Heading {
                    level: 3
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: card.modelData.icp ? i18nd("kcm_sparky_tokens", "%1 (ICP-Brasil)", card.modelData.name) : card.modelData.name
                }
                QQC2.Label {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    visible: !card.soft
                    text: card.modelData.free.length
                          ? (card.modelData.free[0].installed ? i18nd("kcm_sparky_tokens", "Served by %1, which is installed: nothing else to install.", card.modelData.free[0].name)
                                                              : i18nd("kcm_sparky_tokens", "Served by %1 (package %2), which is not installed.", card.modelData.free[0].name, card.modelData.free[0].package))
                          : ""
                }
                QQC2.Label { Layout.fillWidth: true; wrapMode: Text.Wrap; visible: !!card.soft; text: card.soft ? view.sourceText(card.soft) : "" }
                QQC2.Label { Layout.fillWidth: true; wrapMode: Text.Wrap; visible: !!card.soft; font.bold: true; text: card.soft ? view.stateText(card.soft) : "" }
                QQC2.Label { Layout.fillWidth: true; wrapMode: Text.Wrap; visible: text.length > 0; text: card.soft ? view.elsewhereText(card.soft) : "" }
                QQC2.Label {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    visible: !!card.soft && card.modelData.free.length > 0
                    text: card.modelData.free.length ? i18nd("kcm_sparky_tokens", "%1 can serve this token too, without the maker's software.", card.modelData.free[0].name) : ""
                }
                Repeater {
                    model: card.soft ? card.soft.notes : []
                    delegate: QQC2.Label {
                        required property var modelData
                        Layout.fillWidth: true
                        wrapMode: Text.Wrap
                        color: Kirigami.Theme.neutralTextColor
                        text: view.noteText(modelData)
                    }
                }
                QQC2.Label {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    visible: !!card.soft
                    font: Kirigami.Theme.smallFont
                    text: card.soft ? i18nd("kcm_sparky_tokens", "Installing accepts %1's licence for it, shown before it is installed. %2", card.soft.maker, view.termsText(card.soft.terms_code)) : ""
                }
                // the buttons wrap: in a row they did not fit a card at System Settings' first size in pt_BR, and pushed the
                // card's text past its edge (row 498, continuation 3)
                Flow {
                    Layout.fillWidth: true
                    spacing: Kirigami.Units.smallSpacing
                    visible: !!card.soft
                    QQC2.Button {
                        objectName: "installButton"
                        visible: !!card.soft && card.soft.state !== "installed"
                        enabled: !(view.tokens && view.tokens.softwareBusy)
                        icon.name: "download"
                        text: card.soft ? (card.soft.state === "absent" ? i18nd("kcm_sparky_tokens", "Install (%1)", view.sizeText(card.soft.size))
                                                                         : i18nd("kcm_sparky_tokens", "Update to %1 (%2)", card.soft.version, view.sizeText(card.soft.size))) : ""
                        onClicked: { confirmDialog.soft = card.soft; confirmDialog.open() }
                    }
                    QQC2.Button {
                        visible: !!card.soft && card.soft.state !== "absent"
                        enabled: !(view.tokens && view.tokens.softwareBusy)
                        icon.name: "edit-delete-remove"
                        text: i18nd("kcm_sparky_tokens", "Remove")
                        onClicked: { removeDialog.soft = card.soft; removeDialog.open() }
                    }
                    QQC2.Button {
                        visible: !!card.soft && card.soft.manager.length > 0
                        icon.name: "configure"
                        text: i18nd("kcm_sparky_tokens", "Open the maker's token manager")
                        onClicked: view.tokens.startProgram(card.soft.manager)
                    }
                    QQC2.Button {
                        visible: !!card.soft && card.soft.state !== "absent"
                        icon.name: "document-sign"
                        text: i18nd("kcm_sparky_tokens", "PJeOffice Pro settings")
                        onClicked: KCM.KCMLauncher.openSystemSettings("kcm_sparkystereo_pjeoffice")
                    }
                }
            }
        }
    }

    Kirigami.PromptDialog {
        id: confirmDialog
        // System Settings gives a page no applicationWindow(), so Kirigami leaves a dialog without a parent and open()
        // shows nothing; KDE's own Users page parents its dialogs the same way (kcm_users)
        parent: view.QQC2.Overlay.overlay
        property var soft: null
        title: soft ? i18nd("kcm_sparky_tokens", "Install %1", soft.product) : ""
        subtitle: soft ? (i18nd("kcm_sparky_tokens", "%1 will be downloaded from %2 (%3).", view.sizeText(soft.size), soft.publisher, soft.url)
                          + (view.software.metered === "yes" ? " " + i18nd("kcm_sparky_tokens", "This connection is metered.") : "")
                          + (soft.foreign.length ? " " + view.noteText("needs-i386") : "")) : ""
        standardButtons: Kirigami.Dialog.Ok | Kirigami.Dialog.Cancel
        onAccepted: { view.pendingId = soft.id; view.tokens.fetchSoftware(soft.id) }
    }
    Kirigami.PromptDialog {
        id: licenceDialog
        parent: view.QQC2.Overlay.overlay
        property string softwareId: ""
        property string licenceText: ""
        property string terms: ""
        readonly property var soft: view.installer(softwareId)
        title: soft ? i18nd("kcm_sparky_tokens", "%1's licence", soft.maker) : ""
        subtitle: licenceText.length ? "" : i18nd("kcm_sparky_tokens", "The maker's package carries no licence text.")
        QQC2.ScrollView {
            visible: licenceDialog.licenceText.length > 0
            implicitHeight: Kirigami.Units.gridUnit * 18
            implicitWidth: Kirigami.Units.gridUnit * 32
            QQC2.TextArea { readOnly: true; wrapMode: Text.Wrap; text: licenceDialog.licenceText }
        }
        customFooterActions: [
            Kirigami.Action {
                text: i18nd("kcm_sparky_tokens", "Accept and install")
                icon.name: "dialog-ok"
                onTriggered: { licenceDialog.close(); view.tokens.installSoftware(licenceDialog.softwareId, !!(licenceDialog.soft && licenceDialog.soft.foreign.length)) }
            },
            Kirigami.Action {
                text: i18nd("kcm_sparky_tokens", "Do not install")
                icon.name: "dialog-cancel"
                onTriggered: licenceDialog.close()
            }
        ]
    }
    Kirigami.PromptDialog {
        id: removeDialog
        parent: view.QQC2.Overlay.overlay
        property var soft: null
        title: soft ? i18nd("kcm_sparky_tokens", "Remove %1", soft.product) : ""
        subtitle: i18nd("kcm_sparky_tokens", "The token stops working on this computer until its software is installed again.")
        standardButtons: Kirigami.Dialog.Ok | Kirigami.Dialog.Cancel
        onAccepted: view.tokens.removeSoftware(soft.id)
    }
}
