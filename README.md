# Sparky CA 2

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23309048.svg)](https://doi.org/10.5281/zenodo.23309048)

Sparky CA manages certificate trust and personal identities in KDE, browsers and a text console.
ICP-Brasil is its first catalogue.
The command remains `sparky-ca`, and the desktop entry keeps its original name.

The Kirigami application and System Settings **Certificates** module share one C++ core.
They list certificate subjects, issuers, expiry and state in the catalogue, the system bundle, the browser NSS databases and, where gpgsm exists, GnuPG's S/MIME keybox that Kleopatra reads.
KDE programs and Qt already trust the system store, where the roots go, so nothing is patched in KDE.
System changes request administrator authorization through KAuth.

The catalogue contains 331 distinct certificates, including the retained 2020 Certisign, OAB and Justiça groups.
Expired and revoked certificates remain visible and are excluded from installation.
Root trust depends on reviewed SHA-256 pins.
Downloads require verified HTTPS, ITI's SHA-512 and certificate chain verification.
See [DESIGN.md](DESIGN.md).

## Build

Build in an isolated container.
The core requires Qt 6 Core/Network, KI18n, OpenSSL 3 and libarchive.
The KDE front additionally requires Qt Quick, Kirigami, KAuth, KWallet, KNotifications and KCMUtils.
NSS operations need `certutil`, `pk12util` and `modutil`; token inspection needs OpenSC and the locally installed PKCS#11 middleware.
The Kleopatra integration uses `gpgsm` and `gpgconf` and appears only where gpgsm is installed.
Okular/Poppler development files enable the PDF integration test.

```sh
cmake -S . -B build -G Ninja
cmake --build build -j4
ctest --test-dir build --output-on-failure
```

`-DBUILD_KDE_FRONTENDS=OFF` builds the core and original public CLI command without the desktop dependencies.
CMake installs the fronts, helper policy, KCM, desktop and service-menu entries, the manual page, the message catalogues and the units.
The version 1 shell script and its placeholder locales are retired; git history keeps them.

## Package

`debian/` builds `sparky-ca_2.0.4_amd64.deb` and `openssl-provider-ed521_2.0.4_amd64.deb` as a native Debian package: `dpkg-buildpackage -us -uc -b`.
It needs only stock Debian KDE Frameworks, so it installs on every SparkyLinux edition; `gpgsm` and Kleopatra are recommended and suggested, not required.
The package enables the machine timer and the user timer and path unit when it is installed.
It never starts the update service on install or upgrade, and it never touches the switch files.
The two things to change if the defaults change are `debian/rules` (what is enabled at install) and the unit files in `share/systemd/` (the rhythm).
The notification threshold is the function `noteworthy` in `src/desktop/notify.cpp`.

## Translations

`po/LINGUAS` lists the languages that ship, and a language is listed only when every message is translated.
`tools/update-translations.sh` rebuilds `po/sparky-ca.pot` and merges it into each `po/<language>.po`.
Brazilian Portuguese and Polish are complete.
Daniel Campos Ramos reviews pt_BR, and Paweł Pijanowski reviews pl, after publication.
The desktop entries and the AppStream metadata take their translations from the same files.
The catalogues need the locale to exist on the machine, as KDE's translation library requires.

## Console and files

With a display, `sparky-ca` opens the graphical application.
On a console it keeps the numbered text menu.
`--tty` forces the console front, and scripts remain text commands even when a display exists.

Commands include `list`, `list installed`, `groups`, `install <group>`, `remove <group|all>`, `status`, `profiles`, `update`, `preview <file>`, `import <file>`, `tokens [module]`, `register-token <module>`, `unregister-token`, `gpgsm-import <group>`, `gpgsm-remove <group|all>`, `gpgsm-status`, `gpgsm-confirm` and `auto <status|enable|disable|run>`.
`--nss` chooses a browser database.
Close that browser before making changes.
CLI system operations require root or the user's chosen sudo/pkexec invocation.
`update --output <file>` refreshes a catalogue without installing certificates.

Dolphin's service menu and MIME associations open `.crt`, `.cer`, `.pem`, `.p7b`, `.pfx` and `.p12`.
Public files show a certificate preview; encrypted personal identities prompt for their passphrase.
Preview does not establish trust or a revocation result.

## Keeping certificates current

Installing is always your own act.
Once you have chosen groups, a daily timer keeps those groups current.
It never chooses a group and never adds a root.
Without the Ed521 provider it never installs an Ed521 certificate for you; with it, Ed521 certificates of the groups you chose are verified and kept like any other.

Each run does four things.
It fetches ITI's bundle over verified HTTPS and checks ITI's SHA-512 and every chain against the pinned roots.
It asks each issuing CA's signed CRL about every valid intermediate.
It adds renewed or new intermediates of the groups you chose.
It removes owned certificates that expired or were revoked.
A CRL counts only when it names the issuer, verifies against that issuer's key and has not passed its next update.
A revocation stays once seen.
A good answer lasts only as long as the CRL that gave it.
A certificate with no verified answer stays installed and is reported.

A failed refresh keeps the last verified catalogue and your stores.
The result is written to `/var/lib/sparky-ca/status.json` and to the journal (`journalctl -u sparky-ca-update`).
On the desktop a KDE notification names what was added or removed, or says that an update needs attention.
A catalogue that has not refreshed for seven days is reported.

Two timers do the work.
`sparky-ca-update.timer` runs as root and updates the system store and the shared catalogue.
`sparky-ca-user-update.timer` runs in your session and updates the browser databases you chose, then sends the notification.
Only browser profiles with explicitly selected groups are considered.
A profile with a browser lock is left untouched and tried again on the next run.
This routine deferral appears in `sparky-ca auto status --scope user` and the user service journal, without a desktop notification.
A stale lock is treated conservatively too; Sparky CA never removes browser locks.

Turn it off in the application (**Keep Chosen Groups Current**), or from a terminal:

```sh
sparky-ca auto status
sudo sparky-ca auto disable
sparky-ca auto disable --scope user
```

`auto enable` turns it on again.
`auto run --force` runs once although it is off.
The switch is the file `/etc/sparky-ca/auto-update.disabled` (machine) or `~/.config/sparky-ca/auto-update.disabled` (you).
The units skip their work while it exists, so a package upgrade never turns the timer back on.

The refreshed catalogue replaces the packaged one only when it still holds every certificate the package ships, and only from a root-owned file that nobody else can write.
Everything in it is verified again on load.

## Personal identities, Wallet and PDF signing

An A1 PKCS#12 import checks that its private key matches its certificate, then imports it into the selected NSS profile.
Both the PKCS#12 passphrase and database password can be saved in KDE Wallet **only after explicit opt-in**.
Read and removal actions are explicit.
Password files for scripts preserve spaces and must contain one password in an owner-only file.
Import and temporary password files are private and removed on completion.
No claim of audited memory erasure is made.

Okular reads NSS identities.
Select the same NSS directory in its PDF certificate settings.
Generated RSA and ECDSA identities were imported, listed in Okular and used to sign PDFs; both signatures and their certificate chains validated.
Altering signed document content failed validation.
Browser TLS trust alone does not grant PDF certificate trust.
The signing test explicitly grants the generated root NSS's S/MIME CA trust for the PDF validation step; it also checks that TLS-only trust leaves the issuer untrusted.
That separate purpose is not automatically granted by group installation.

A3 PINs are never stored here.
The token's retry limits and authentication policy apply.
Register the installed p11-kit proxy to expose configured modules.
Removal checks our ownership record and removes our registration, leaving unrelated NSS certificates and the token itself intact.
Vendor SafeSign/SafeNet middleware belongs on the user's machine through APTus; it is not mirrored.
Physical cards and proprietary middleware have not been verified.
A SoftHSM stand-in token is tested end to end through p11-kit's proxy and a real NSS database.
The token and its certificate are detected without a PIN, NSS reaches the certificate and the private key after the PIN is given, a wrong PIN is refused by the token, and no PIN is stored.

## Kleopatra and KMail

Kleopatra and KMail read S/MIME certificates from GnuPG's gpgsm keybox.
`gpgsm-import <group>` imports the group's certificates and the chain up to their roots there.
It never sets trust.
A root becomes trusted only when you confirm it: gpgsm asks through your own pinentry (run `gpgsm-confirm`, or let gpgsm ask when it first needs the root), or you use Kleopatra's Trust Root Certificate.
The application can open Kleopatra on a certificate.
`gpgsm-remove` takes out what Sparky CA imported, and nothing else: a certificate you already had stays.
Trust you confirmed yourself stays in gpgsm's trust list; remove it in Kleopatra.
Version 2.0.0 added its roots to that trust list without asking; 2.0.1 takes back exactly those entries the first time it touches gpgsm.
The console menu offers the same items where gpgsm exists, and nothing about gpgsm where it does not.

Kleopatra uses GnuPG's OpenPGP/S/MIME and smart-card interfaces, rather than browser NSS databases or our PKCS#11 registration.

## Ed521 and store boundaries

ICP-Brasil's root v7 signs with Ed521 (EdDSA over E-521), which OpenSSL, NSS, GnuPG and GnuTLS do not implement.
The package `openssl-provider-ed521`, built from this source and recommended by `sparky-ca`, adds a verification-only provider following Pedro F.
Albanese's e521 reference to OpenSSL's system configuration, beside the default provider.
`openssl verify`, curl, Python's `ssl`, Qt and the other programs that read the system configuration then validate v7 certificates, CRLs and CMS signatures, and Sparky CA treats v7 as signature-verified.
It cannot generate keys or sign, and every other algorithm stays with the providers that answered it before.
Read [its README](ed521-provider/README.md) and the package's `README.Debian` for how it is configured and removed.

**An OpenSSL provider does not add an algorithm to NSS or GnuPG.** NSS 3.130 rejects Ed521/v7 and Ed448/v6 key types.
Browser group installations exclude these entries while keeping them listed.
Gpgsm rejects Ed521 self-signatures, so the import excludes Ed521 certificates.
Okular cannot validate an Ed521 chain until NSS supports it or Poppler gains a backend that can.
The certificates page says which of them validates v7 on this computer and which does not yet; the message can be closed, and it disappears once nothing is missing.
The real ITI archives contain no v7-issued descendant certificate; the tested descendants are synthetic.

Intermediate revocation is checked against the issuing CA's signed CRL (see [Keeping certificates current](#keeping-certificates-current)); an Ed521 issuer's CRL is verified only with the Ed521 provider and otherwise stays unknown.
Two historical MRE entries fail OpenSSL's current explicit-ECC policy, and four optional historical VALID entries have missing issuers.
Their archive records and exclusions remain visible in the source index.
See [VERIFICATION.md](VERIFICATION.md) for measured results and limits.

## Maintainers

Daniel Campos Ramos and Pedro F. Albanese maintain Sparky CA.
GitHub asks both to review every change to the catalogue, the root pins and the Ed521 provider.
That includes the pull request the daily refresh opens when ITI's bundle changes, so a new certificate is seen and approved by a maintainer before it ships.

## License and credits

Sparky CA is GPL-3.0-or-later, without warranty.
Paweł "pavroo" Pijanowski is the original author (2018); Daniel Campos Ramos contributed in 2020 and 2026.
The separate ISC Ed521 provider follows Pedro F.
Albanese's work.
KDE/Qt, OpenSSL, NSS, ITI, Poppler/Okular, GnuPG, p11-kit and OpenSC supply the interfaces and data used here.
Upstream contributions are prepared, not yet published.

## Tokens and Smart Cards

The second page, beside Certificates in System Settings' Security & Privacy, chooses the system's PKCS#11 library: the one pkcs11-daemon serves and the one p11-kit (and through Sparky CA's p11-kit registration, the browsers' NSS databases) reaches.
It shows the readers and tokens connected, the libraries on the computer with their makers, which library Automatic uses and why, and the choice: Automatic, one of the libraries, or a library file.
Detection, the token table (ICP-Brasil tokens first) and the rule are sparky-stereo-hardware's (`sparky-stereo-pkcs11 --list --json`, read as the person); a change is applied by `pkexec sparky-stereo-pkcs11 --set`, with the person's own authentication, and the answer carries the slot list read back through the token service or the library.
A PKCS11_LIB written by hand in /etc/default/pkcs11-daemon wins and is shown as set by hand. No PIN is asked for, sent or kept.
