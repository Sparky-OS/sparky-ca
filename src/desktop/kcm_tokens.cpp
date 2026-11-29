// SPDX-FileCopyrightText: 2026 Daniel Campos Ramos
// SPDX-License-Identifier: GPL-3.0-or-later
#include "tokens.h"
#include <KPluginFactory>
#include <KQuickConfigModule>

// System Settings, Security & Privacy, Tokens and Smart Cards (row 498): beside Certificates, since a token carries the
// person's certificate (an ICP-Brasil A3 certificate is a token's).
class TokensModule : public KQuickConfigModule
{
    Q_OBJECT
    Q_PROPERTY(TokenSettings *tokens READ tokens CONSTANT)
public:
    TokensModule(QObject *parent, const KPluginMetaData &data)
        : KQuickConfigModule(parent, data)
        , m_tokens(new TokenSettings(this))
    {
        setButtons(NoAdditionalButton);
    }
    TokenSettings *tokens()
    {
        return m_tokens;
    }

private:
    TokenSettings *m_tokens;
};
K_PLUGIN_CLASS_WITH_JSON(TokensModule, "kcm_sparky_tokens.json")
#include "kcm_tokens.moc"
