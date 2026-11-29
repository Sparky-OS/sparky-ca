#!/usr/bin/python3
# SPDX-FileCopyrightText: 2026 Daniel Campos Ramos
# SPDX-License-Identifier: GPL-3.0-or-later
"""The Tokens and Smart Cards page's catalogue (domain kcm_sparky_tokens), written by Claude Opus 5.5 for row 498 in the
edition's ten languages; review by native speakers welcome. `translations.py write` writes kcm_sparky_tokens.pot and one
LANG.po per language beside this file from the strings of qml/TokensPage.qml, src/desktop/tokens.cpp and qml/TokenSoftwareView.qml (Token software, row 498
continuation 2), each translation keyed by its English text, and stops when
a string has no translation or a translation changes the placeholders."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SOURCES = ('qml/TokensPage.qml', 'src/desktop/tokens.cpp', 'qml/TokenSoftwareView.qml')

T = {'pl': {"Nothing was downloaded: the server's certificate could not be verified (%1), so the connection was not trusted.": 'Nic nie pobrano: nie udało się zweryfikować certyfikatu serwera (%1), więc połączeniu nie zaufano.',
 'Automatic uses %1 for the token %2.': 'Automatycznie używana jest biblioteka %1 dla tokenu %2.',
        "Automatic uses OpenSC for the card in %1, which the edition's table does not know.": 'Automatycznie używany jest OpenSC dla karty w %1, której tabela edycji nie zna.',
        'No token is connected: Automatic keeps %1, the library last used for a token.': 'Nie podłączono żadnego tokenu: tryb automatyczny zachowuje %1, bibliotekę ostatnio użytą dla tokenu.',
        'Automatic uses OpenSC: a smart card reader is connected.': 'Automatycznie używany jest OpenSC: podłączono czytnik kart inteligentnych.',
        'Automatic uses SoftHSM: no reader or token is connected, and SoftHSM is installed.': 'Automatycznie używany jest SoftHSM: nie podłączono czytnika ani tokenu, a SoftHSM jest zainstalowany.',
        'Nothing is used: no reader or token is connected, and SoftHSM is not installed.': 'Nic nie jest używane: nie podłączono czytnika ani tokenu, a SoftHSM nie jest zainstalowany.',
        'Nothing is used for the token %1: its library is not installed, and no other library is used in its place.': 'Dla tokenu %1 nic nie jest używane: jego biblioteka nie jest zainstalowana, a '
                                                                                                                      'żadna inna nie jest używana w jej miejsce.',
        'Set by hand in /etc/default/pkcs11-daemon: %1. That setting wins; remove its PKCS11_LIB line to use the choices on this page.': 'Ustawione ręcznie w /etc/default/pkcs11-daemon: %1. To '
                                                                                                                                         'ustawienie ma pierwszeństwo; usuń tam wiersz PKCS11_LIB, aby '
                                                                                                                                         'używać wyborów z tej strony.',
        'PKCS11_LIB in /etc/default/pkcs11-daemon names %1, which is not on this computer, so nothing is used.': 'PKCS11_LIB w /etc/default/pkcs11-daemon wskazuje %1, której nie ma na tym '
                                                                                                                 'komputerze, więc nic nie jest używane.',
        'Chosen on this page: %1.': 'Wybrane na tej stronie: %1.',
        'The library chosen on this page, %1, is not on this computer any more, so nothing is used in its place.': 'Biblioteki wybranej na tej stronie, %1, nie ma już na tym komputerze, więc nic nie '
                                                                                                                   'jest używane w jej miejsce.',
        'The token %1 needs %2 by %3, which is not installed on this computer.': 'Token %1 wymaga biblioteki %2 firmy %3, która nie jest zainstalowana na tym komputerze.',
        '%1 offers it for Linux (%2, %3 MB, for %4): %5': '%1 udostępnia ją dla Linuksa (%2, %3 MB, dla %4): %5',
        'Its licence does not allow passing it on, so the edition cannot ship it or download it for you.': 'Jej licencja nie pozwala jej przekazywać, więc edycja nie może jej dostarczyć ani pobrać '
                                                                                                           'za Ciebie.',
        "The edition does not ship or download makers' closed libraries.": 'Edycja nie dostarcza ani nie pobiera zamkniętych bibliotek producentów.',
        'Once it is installed, the token is used by itself.': 'Po jej zainstalowaniu token jest używany samoczynnie.',
        'Slot %1, %2: no token': 'Gniazdo %1, %2: brak tokenu',
        'Slot %1, %2: token “%3” by %4': 'Gniazdo %1, %2: token „%3” firmy %4',
        'Slot %1, %2: token not recognized by this library': 'Gniazdo %1, %2: ta biblioteka nie rozpoznaje tokenu',
        'Slot %1, %2: %3': 'Gniazdo %1, %2: %3',
        'Readers and tokens': 'Czytniki i tokeny',
        'The smart card service (pcscd) could not be read: %1': 'Nie udało się odczytać usługi kart inteligentnych (pcscd): %1',
        'No smart card reader or token is connected.': 'Nie podłączono żadnego czytnika kart inteligentnych ani tokenu.',
        'Reader:': 'Czytnik:',
        '%1, a card answering %2': '%1, karta z odpowiedzią %2',
        '%1, no card': '%1, brak karty',
        'Token:': 'Token:',
        '%1, used for ICP-Brasil certificates': '%1, używany do certyfikatów ICP-Brasil',
        'Library in use': 'Używana biblioteka',
        'The token service (pkcs11-daemon) is not installed; the library reaches the programs that use p11-kit.': 'Usługa tokenów (pkcs11-daemon) nie jest zainstalowana; biblioteka trafia do '
                                                                                                                  'programów używających p11-kit.',
        'The token service (pkcs11-daemon) is running with %1.': 'Usługa tokenów (pkcs11-daemon) działa z biblioteką %1.',
        'The token service (pkcs11-daemon) is not running.': 'Usługa tokenów (pkcs11-daemon) nie działa.',
        'p11-kit: %1 was changed by hand and is left as it is.': 'p11-kit: plik %1 zmieniono ręcznie i pozostaje bez zmian.',
        'p11-kit: registered by this page in %1.': 'p11-kit: zarejestrowana przez tę stronę w %1.',
        'p11-kit: registered by its own package.': 'p11-kit: zarejestrowana przez własny pakiet.',
        'Choose the library': 'Wybierz bibliotekę',
        'Automatic, from the tokens and readers connected': 'Automatycznie, na podstawie podłączonych tokenów i czytników',
        '%1, by %2 (%3)': '%1, firmy %2 (%3)',
        'free': 'wolna',
        'closed': 'zamknięta',
        'Another library file:': 'Inny plik biblioteki:',
        'Absolute path of a PKCS#11 library': 'Bezwzględna ścieżka biblioteki PKCS#11',
        'Apply': 'Zastosuj',
        'Applying asks for your own password and restarts the token service; no PIN is asked for here.': 'Zastosowanie wymaga Twojego hasła i uruchamia ponownie usługę tokenów; nie jest tu wymagany '
                                                                                                         'żaden PIN.',
        'Read back through the token service': 'Odczytane ponownie przez usługę tokenów',
        'Read back from the library': 'Odczytane ponownie z biblioteki',
        'The slots could not be read: %1': 'Nie udało się odczytać gniazd: %1',
        'Libraries on this computer': 'Biblioteki na tym komputerze',
        '%1, by %2, registered with p11-kit': '%1, firmy %2, zarejestrowana w p11-kit',
        '%1, by %2': '%1, firmy %2',
        'not installed (package %1, by %2)': 'niezainstalowana (pakiet %1, firmy %2)',
        'Look again': 'Sprawdź ponownie',
        '%1 could not be started.': 'Nie udało się uruchomić %1.',
        "The hardware layer's tool sparky-stereo-pkcs11 is not installed (sparky-stereo-hardware 0.1.48 or newer).": 'Narzędzie warstwy sprzętowej sparky-stereo-pkcs11 nie jest zainstalowane '
                                                                                                                     '(sparky-stereo-hardware 0.1.48 lub nowszy).',
        'What is connected could not be read: %1': 'Nie udało się odczytać, co jest podłączone: %1',
        'The change was not made: authentication was cancelled or refused.': 'Zmiana nie została wprowadzona: uwierzytelnianie anulowano lub odmówiono.',
        'The change was not made: %1': 'Zmiana nie została wprowadzona: %1',
        "Its maker's software is installed from the Token software tab, in its current version; once it is installed, the token is used by itself.": 'Oprogramowanie producenta instaluje się w karcie '
                                                                                                                                                     'Oprogramowanie tokenów, w bieżącej wersji; po '
                                                                                                                                                     'instalacji token jest używany sam.',
        'This computer': 'Ten komputer',
        'Token software': 'Oprogramowanie tokenów',
        'Install its software…': 'Zainstaluj oprogramowanie…',
        "Sparky CA's token software helper is missing: %1": 'Brak pomocnika oprogramowania tokenów Sparky CA: %1',
        'Nothing was changed: authentication was cancelled or refused.': 'Nic nie zmieniono: uwierzytelnianie anulowano lub odrzucono.',
        'Nothing was downloaded: this computer could not reach the address (%1). Check the connection and try again.': 'Nic nie pobrano: ten komputer nie połączył się z adresem (%1). Sprawdź '
                                                                                                                       'połączenie i spróbuj ponownie.',
        "Nothing was installed: the file is no longer at the address the edition knows (answer %1). The maker or its distributor moved it; the edition's list of token software needs its new address.": 'Nic '
                                                                                                                                                                                                         'nie '
                                                                                                                                                                                                         'zainstalowano: '
                                                                                                                                                                                                         'pliku '
                                                                                                                                                                                                         'nie '
                                                                                                                                                                                                         'ma '
                                                                                                                                                                                                         'już '
                                                                                                                                                                                                         'pod '
                                                                                                                                                                                                         'adresem '
                                                                                                                                                                                                         'znanym '
                                                                                                                                                                                                         'edycji '
                                                                                                                                                                                                         '(odpowiedź '
                                                                                                                                                                                                         '%1). '
                                                                                                                                                                                                         'Producent '
                                                                                                                                                                                                         'lub '
                                                                                                                                                                                                         'dystrybutor '
                                                                                                                                                                                                         'go '
                                                                                                                                                                                                         'przeniósł; '
                                                                                                                                                                                                         'lista '
                                                                                                                                                                                                         'oprogramowania '
                                                                                                                                                                                                         'tokenów '
                                                                                                                                                                                                         'edycji '
                                                                                                                                                                                                         'potrzebuje '
                                                                                                                                                                                                         'nowego '
                                                                                                                                                                                                         'adresu.',
        'Nothing was installed: the server refused the download (answer %1). Try again later.': 'Nic nie zainstalowano: serwer odmówił pobrania (odpowiedź %1). Spróbuj później.',
        'Nothing was installed: the download was interrupted. Try again.': 'Nic nie zainstalowano: pobieranie przerwano. Spróbuj ponownie.',
        "Nothing was installed: the file at the address is not the one the edition checked (its size changed). It may be a newer release; the edition's list of token software needs to be reviewed for it.": 'Nic '
                                                                                                                                                                                                              'nie '
                                                                                                                                                                                                              'zainstalowano: '
                                                                                                                                                                                                              'plik '
                                                                                                                                                                                                              'pod '
                                                                                                                                                                                                              'adresem '
                                                                                                                                                                                                              'nie '
                                                                                                                                                                                                              'jest '
                                                                                                                                                                                                              'tym, '
                                                                                                                                                                                                              'który '
                                                                                                                                                                                                              'edycja '
                                                                                                                                                                                                              'sprawdziła '
                                                                                                                                                                                                              '(zmienił '
                                                                                                                                                                                                              'się '
                                                                                                                                                                                                              'rozmiar). '
                                                                                                                                                                                                              'Może '
                                                                                                                                                                                                              'to '
                                                                                                                                                                                                              'nowsze '
                                                                                                                                                                                                              'wydanie; '
                                                                                                                                                                                                              'lista '
                                                                                                                                                                                                              'oprogramowania '
                                                                                                                                                                                                              'tokenów '
                                                                                                                                                                                                              'edycji '
                                                                                                                                                                                                              'wymaga '
                                                                                                                                                                                                              'przeglądu.',
        'Nothing was installed: the downloaded file does not match the one the edition checked (its SHA-256 differs), so it was deleted.': 'Nic nie zainstalowano: pobrany plik nie zgadza się z tym, '
                                                                                                                                           'który edycja sprawdziła (inny SHA-256), więc go usunięto.',
        "Nothing was installed: the maker's signature on the package does not verify, so it was deleted.": 'Nic nie zainstalowano: podpis producenta na pakiecie się nie zgadza, więc go usunięto.',
        'The package has to be downloaded and checked again before it is installed.': 'Pakiet trzeba ponownie pobrać i sprawdzić przed instalacją.',
        "Nothing was installed: the maker's licence was not accepted.": 'Nic nie zainstalowano: nie zaakceptowano licencji producenta.',
        'Nothing was installed: this package needs 32-bit (i386) packages, which this computer does not take yet.': 'Nic nie zainstalowano: ten pakiet wymaga pakietów 32-bitowych (i386), których ten '
                                                                                                                    'komputer jeszcze nie przyjmuje.',
        'The package manager could not install or remove the package: %1': 'Menedżer pakietów nie mógł zainstalować ani usunąć pakietu: %1',
        'The package was installed, but its library %1 is not where the maker puts it.': 'Pakiet zainstalowano, ale jego biblioteki %1 nie ma tam, gdzie umieszcza ją producent.',
        'That software is not installed.': 'To oprogramowanie nie jest zainstalowane.',
        'The token software helper failed: %1': 'Pomocnik oprogramowania tokenów zawiódł: %1',
        'Installed. The token is used by itself from now on.': 'Zainstalowano. Od teraz token jest używany sam.',
        'Removed.': 'Usunięto.',
        '%1 MB': '%1 MB',
        "Installed: %1, the maker's current version.": 'Zainstalowano: %1, bieżąca wersja producenta.',
        "Installed: %1. The maker's current version is %2.": 'Zainstalowano: %1. Bieżąca wersja producenta to %2.',
        'Not installed.': 'Nie zainstalowano.',
        'from %1, its maker': 'od %1, producenta',
        "from %1, the certificate authority that keeps the maker's last package": 'od %1, urzędu certyfikacji, który przechowuje ostatni pakiet producenta',
        'from %1, a distributor of %2': 'od %1, dystrybutora firmy %2',
        '%1 %2 by %3 (%4), %5, a download of %6.': '%1 %2 firmy %3 (%4), %5, do pobrania %6.',
        "Its maker's package needs 32-bit (i386) libraries: installing it adds the i386 architecture to this computer and the packages apt names for it. Dexon's newest release, 2.0.8, has only a 32-bit library, which 64-bit programs cannot load.": 'Pakiet '
                                                                                                                                                                                                                                                        'producenta '
                                                                                                                                                                                                                                                        'wymaga '
                                                                                                                                                                                                                                                        'bibliotek '
                                                                                                                                                                                                                                                        '32-bitowych '
                                                                                                                                                                                                                                                        '(i386): '
                                                                                                                                                                                                                                                        'jego '
                                                                                                                                                                                                                                                        'instalacja '
                                                                                                                                                                                                                                                        'dodaje '
                                                                                                                                                                                                                                                        'do '
                                                                                                                                                                                                                                                        'tego '
                                                                                                                                                                                                                                                        'komputera '
                                                                                                                                                                                                                                                        'architekturę '
                                                                                                                                                                                                                                                        'i386 '
                                                                                                                                                                                                                                                        'i '
                                                                                                                                                                                                                                                        'pakiety, '
                                                                                                                                                                                                                                                        'które '
                                                                                                                                                                                                                                                        'wskaże '
                                                                                                                                                                                                                                                        'apt. '
                                                                                                                                                                                                                                                        'Najnowsze '
                                                                                                                                                                                                                                                        'wydanie '
                                                                                                                                                                                                                                                        'Dexon, '
                                                                                                                                                                                                                                                        '2.0.8, '
                                                                                                                                                                                                                                                        'ma '
                                                                                                                                                                                                                                                        'tylko '
                                                                                                                                                                                                                                                        'bibliotekę '
                                                                                                                                                                                                                                                        '32-bitową, '
                                                                                                                                                                                                                                                        'której '
                                                                                                                                                                                                                                                        'programy '
                                                                                                                                                                                                                                                        '64-bitowe '
                                                                                                                                                                                                                                                        'nie '
                                                                                                                                                                                                                                                        'wczytają.',
        "Its maker's installer runs a smart card service of its own (pcscd_wd) beside the system's, and leaves two of its folders writable by every user.": 'Instalator producenta uruchamia własną '
                                                                                                                                                            'usługę kart inteligentnych (pcscd_wd) '
                                                                                                                                                            'obok systemowej i zostawia dwa swoje '
                                                                                                                                                            'katalogi zapisywalne dla wszystkich '
                                                                                                                                                            'użytkowników.',
        'This package dates from 2015; whether it still opens the token on this system is known only with the token.': 'Ten pakiet pochodzi z 2015 roku; czy nadal otwiera token w tym systemie, '
                                                                                                                       'wiadomo tylko z tokenem.',
        'Its licence is personal and cannot be passed on, and its copies may not be placed on a public server.': 'Licencja jest osobista i nie można jej przekazać, a kopii nie wolno umieszczać na '
                                                                                                                 'publicznym serwerze.',
        "Its licence does not let it be passed to third parties without the maker's written consent.": 'Licencja nie pozwala przekazać go osobom trzecim bez pisemnej zgody producenta.',
        "No licence text comes with the maker's package.": 'Pakiet producenta nie zawiera tekstu licencji.',
        "%1 hosts an older copy (%2, %3); the edition installs the maker's current one.": '%1 udostępnia starszą kopię (%2, %3); edycja instaluje bieżącą wersję producenta.',
        "Each token's own software, from its maker. Nothing is downloaded until you choose Install; the file is checked against the copy the edition reviewed before anything is installed, and the maker's licence is shown first.": 'Własne '
                                                                                                                                                                                                                                      'oprogramowanie '
                                                                                                                                                                                                                                      'każdego '
                                                                                                                                                                                                                                      'tokenu, '
                                                                                                                                                                                                                                      'od '
                                                                                                                                                                                                                                      'producenta. '
                                                                                                                                                                                                                                      'Nic '
                                                                                                                                                                                                                                      'nie '
                                                                                                                                                                                                                                      'jest '
                                                                                                                                                                                                                                      'pobierane, '
                                                                                                                                                                                                                                      'dopóki '
                                                                                                                                                                                                                                      'nie '
                                                                                                                                                                                                                                      'wybierzesz '
                                                                                                                                                                                                                                      'Zainstaluj; '
                                                                                                                                                                                                                                      'plik '
                                                                                                                                                                                                                                      'jest '
                                                                                                                                                                                                                                      'porównywany '
                                                                                                                                                                                                                                      'z '
                                                                                                                                                                                                                                      'kopią '
                                                                                                                                                                                                                                      'sprawdzoną '
                                                                                                                                                                                                                                      'przez '
                                                                                                                                                                                                                                      'edycję '
                                                                                                                                                                                                                                      'przed '
                                                                                                                                                                                                                                      'jakąkolwiek '
                                                                                                                                                                                                                                      'instalacją, '
                                                                                                                                                                                                                                      'a '
                                                                                                                                                                                                                                      'licencja '
                                                                                                                                                                                                                                      'producenta '
                                                                                                                                                                                                                                      'jest '
                                                                                                                                                                                                                                      'pokazywana '
                                                                                                                                                                                                                                      'najpierw.',
        'This connection is metered: each download below counts against it, with the size shown on its button.': 'To połączenie jest taryfowe: każde pobranie poniżej się do niego wlicza, z rozmiarem '
                                                                                                                 'podanym na przycisku.',
        '%1 (ICP-Brasil)': '%1 (ICP-Brasil)',
        'Served by %1, which is installed: nothing else to install.': 'Obsługiwany przez %1, który jest zainstalowany: nie trzeba nic więcej instalować.',
        'Served by %1 (package %2), which is not installed.': 'Obsługiwany przez %1 (pakiet %2), który nie jest zainstalowany.',
        "%1 can serve this token too, without the maker's software.": '%1 też obsługuje ten token, bez oprogramowania producenta.',
        "Installing accepts %1's licence for it, shown before it is installed. %2": 'Instalacja oznacza akceptację licencji firmy %1, pokazanej przed instalacją. %2',
        'Install (%1)': 'Zainstaluj (%1)',
        'Update to %1 (%2)': 'Zaktualizuj do %1 (%2)',
        'Remove': 'Usuń',
        "Open the maker's token manager": 'Otwórz menedżer tokenów producenta',
        'PJeOffice Pro settings': 'Ustawienia PJeOffice Pro',
        'Install %1': 'Zainstaluj %1',
        '%1 will be downloaded from %2 (%3).': '%1 zostanie pobrane z %2 (%3).',
        'This connection is metered.': 'To połączenie jest taryfowe.',
        "%1's licence": 'Licencja firmy %1',
        "The maker's package carries no licence text.": 'Pakiet producenta nie zawiera tekstu licencji.',
        'Accept and install': 'Akceptuj i zainstaluj',
        'Do not install': 'Nie instaluj',
        'Remove %1': 'Usuń %1',
        'The token stops working on this computer until its software is installed again.': 'Token przestanie działać na tym komputerze, dopóki jego oprogramowanie nie zostanie ponownie '
                                                                                           'zainstalowane.'},
 'pt_BR': {"Nothing was downloaded: the server's certificate could not be verified (%1), so the connection was not trusted.": 'Nada foi baixado: o certificado do servidor não pôde ser verificado (%1), por isso a conexão não foi considerada confiável.',
 'Automatic uses %1 for the token %2.': 'O Automático usa %1 para o token %2.',
           "Automatic uses OpenSC for the card in %1, which the edition's table does not know.": 'O Automático usa o OpenSC para o cartão em %1, que a tabela da edição não conhece.',
           'No token is connected: Automatic keeps %1, the library last used for a token.': 'Nenhum token está conectado: o Automático mantém %1, a biblioteca usada por último para um token.',
           'Automatic uses OpenSC: a smart card reader is connected.': 'O Automático usa o OpenSC: há uma leitora de cartão inteligente conectada.',
           'Automatic uses SoftHSM: no reader or token is connected, and SoftHSM is installed.': 'O Automático usa o SoftHSM: nenhuma leitora nem token está conectado, e o SoftHSM está instalado.',
           'Nothing is used: no reader or token is connected, and SoftHSM is not installed.': 'Nada é usado: nenhuma leitora nem token está conectado, e o SoftHSM não está instalado.',
           'Nothing is used for the token %1: its library is not installed, and no other library is used in its place.': 'Nada é usado para o token %1: sua biblioteca não está instalada, e nenhuma '
                                                                                                                         'outra é usada no lugar.',
           'Set by hand in /etc/default/pkcs11-daemon: %1. That setting wins; remove its PKCS11_LIB line to use the choices on this page.': 'Definida à mão em /etc/default/pkcs11-daemon: %1. Essa '
                                                                                                                                            'definição prevalece; apague a linha PKCS11_LIB de lá para '
                                                                                                                                            'usar as escolhas desta página.',
           'PKCS11_LIB in /etc/default/pkcs11-daemon names %1, which is not on this computer, so nothing is used.': 'PKCS11_LIB em /etc/default/pkcs11-daemon indica %1, que não está neste '
                                                                                                                    'computador; por isso nada é usado.',
           'Chosen on this page: %1.': 'Escolhida nesta página: %1.',
           'The library chosen on this page, %1, is not on this computer any more, so nothing is used in its place.': 'A biblioteca escolhida nesta página, %1, não está mais neste computador; por '
                                                                                                                      'isso nada é usado no lugar.',
           'The token %1 needs %2 by %3, which is not installed on this computer.': 'O token %1 precisa de %2, da %3, que não está instalado neste computador.',
           '%1 offers it for Linux (%2, %3 MB, for %4): %5': '%1 o oferece para Linux (%2, %3 MB, para %4): %5',
           'Its licence does not allow passing it on, so the edition cannot ship it or download it for you.': 'A licença dele não permite repassá-lo; por isso a edição não pode distribuí-lo nem '
                                                                                                              'baixá-lo por você.',
           "The edition does not ship or download makers' closed libraries.": 'A edição não distribui nem baixa bibliotecas fechadas dos fabricantes.',
           'Once it is installed, the token is used by itself.': 'Depois de instalado, o token passa a ser usado sozinho.',
           'Slot %1, %2: no token': 'Slot %1, %2: nenhum token',
           'Slot %1, %2: token “%3” by %4': 'Slot %1, %2: token “%3”, da %4',
           'Slot %1, %2: token not recognized by this library': 'Slot %1, %2: token não reconhecido por esta biblioteca',
           'Slot %1, %2: %3': 'Slot %1, %2: %3',
           'Readers and tokens': 'Leitoras e tokens',
           'The smart card service (pcscd) could not be read: %1': 'Não foi possível ler o serviço de cartões inteligentes (pcscd): %1',
           'No smart card reader or token is connected.': 'Nenhuma leitora de cartão inteligente nem token está conectado.',
           'Reader:': 'Leitora:',
           '%1, a card answering %2': '%1, um cartão que responde %2',
           '%1, no card': '%1, sem cartão',
           'Token:': 'Token:',
           '%1, used for ICP-Brasil certificates': '%1, usado para certificados ICP-Brasil',
           'Library in use': 'Biblioteca em uso',
           'The token service (pkcs11-daemon) is not installed; the library reaches the programs that use p11-kit.': 'O serviço de tokens (pkcs11-daemon) não está instalado; a biblioteca chega aos '
                                                                                                                     'programas que usam o p11-kit.',
           'The token service (pkcs11-daemon) is running with %1.': 'O serviço de tokens (pkcs11-daemon) está rodando com %1.',
           'The token service (pkcs11-daemon) is not running.': 'O serviço de tokens (pkcs11-daemon) não está rodando.',
           'p11-kit: %1 was changed by hand and is left as it is.': 'p11-kit: %1 foi alterado à mão e fica como está.',
           'p11-kit: registered by this page in %1.': 'p11-kit: registrada por esta página em %1.',
           'p11-kit: registered by its own package.': 'p11-kit: registrada pelo próprio pacote.',
           'Choose the library': 'Escolha a biblioteca',
           'Automatic, from the tokens and readers connected': 'Automático, pelos tokens e leitoras conectados',
           '%1, by %2 (%3)': '%1, da %2 (%3)',
           'free': 'livre',
           'closed': 'fechada',
           'Another library file:': 'Outro arquivo de biblioteca:',
           'Absolute path of a PKCS#11 library': 'Caminho absoluto de uma biblioteca PKCS#11',
           'Apply': 'Aplicar',
           'Applying asks for your own password and restarts the token service; no PIN is asked for here.': 'Aplicar pede a sua própria senha e reinicia o serviço de tokens; nenhum PIN é pedido '
                                                                                                            'aqui.',
           'Read back through the token service': 'Lido de volta pelo serviço de tokens',
           'Read back from the library': 'Lido de volta da biblioteca',
           'The slots could not be read: %1': 'Não foi possível ler os slots: %1',
           'Libraries on this computer': 'Bibliotecas neste computador',
           '%1, by %2, registered with p11-kit': '%1, da %2, registrada no p11-kit',
           '%1, by %2': '%1, da %2',
           'not installed (package %1, by %2)': 'não instalada (pacote %1, da %2)',
           'Look again': 'Verificar de novo',
           '%1 could not be started.': 'Não foi possível iniciar %1.',
           "The hardware layer's tool sparky-stereo-pkcs11 is not installed (sparky-stereo-hardware 0.1.48 or newer).": 'A ferramenta sparky-stereo-pkcs11 da camada de hardware não está instalada '
                                                                                                                        '(sparky-stereo-hardware 0.1.48 ou mais nova).',
           'What is connected could not be read: %1': 'Não foi possível ler o que está conectado: %1',
           'The change was not made: authentication was cancelled or refused.': 'A mudança não foi feita: a autenticação foi cancelada ou recusada.',
           'The change was not made: %1': 'A mudança não foi feita: %1',
           "Its maker's software is installed from the Token software tab, in its current version; once it is installed, the token is used by itself.": 'O programa do fabricante é instalado na aba '
                                                                                                                                                        'Programas dos tokens, na versão atual; depois '
                                                                                                                                                        'de instalado, o token passa a ser usado '
                                                                                                                                                        'sozinho.',
           'This computer': 'Este computador',
           'Token software': 'Programas dos tokens',
           'Install its software…': 'Instalar o programa…',
           "Sparky CA's token software helper is missing: %1": 'Falta o auxiliar de programas de token do Sparky CA: %1',
           'Nothing was changed: authentication was cancelled or refused.': 'Nada foi alterado: a autenticação foi cancelada ou recusada.',
           'Nothing was downloaded: this computer could not reach the address (%1). Check the connection and try again.': 'Nada foi baixado: este computador não alcançou o endereço (%1). Verifique a '
                                                                                                                          'conexão e tente de novo.',
           "Nothing was installed: the file is no longer at the address the edition knows (answer %1). The maker or its distributor moved it; the edition's list of token software needs its new address.": 'Nada '
                                                                                                                                                                                                            'foi '
                                                                                                                                                                                                            'instalado: '
                                                                                                                                                                                                            'o '
                                                                                                                                                                                                            'arquivo '
                                                                                                                                                                                                            'não '
                                                                                                                                                                                                            'está '
                                                                                                                                                                                                            'mais '
                                                                                                                                                                                                            'no '
                                                                                                                                                                                                            'endereço '
                                                                                                                                                                                                            'que '
                                                                                                                                                                                                            'a '
                                                                                                                                                                                                            'edição '
                                                                                                                                                                                                            'conhece '
                                                                                                                                                                                                            '(resposta '
                                                                                                                                                                                                            '%1). '
                                                                                                                                                                                                            'O '
                                                                                                                                                                                                            'fabricante '
                                                                                                                                                                                                            'ou '
                                                                                                                                                                                                            'o '
                                                                                                                                                                                                            'distribuidor '
                                                                                                                                                                                                            'o '
                                                                                                                                                                                                            'moveu; '
                                                                                                                                                                                                            'a '
                                                                                                                                                                                                            'lista '
                                                                                                                                                                                                            'de '
                                                                                                                                                                                                            'programas '
                                                                                                                                                                                                            'de '
                                                                                                                                                                                                            'token '
                                                                                                                                                                                                            'da '
                                                                                                                                                                                                            'edição '
                                                                                                                                                                                                            'precisa '
                                                                                                                                                                                                            'do '
                                                                                                                                                                                                            'novo '
                                                                                                                                                                                                            'endereço.',
           'Nothing was installed: the server refused the download (answer %1). Try again later.': 'Nada foi instalado: o servidor recusou o download (resposta %1). Tente mais tarde.',
           'Nothing was installed: the download was interrupted. Try again.': 'Nada foi instalado: o download foi interrompido. Tente de novo.',
           "Nothing was installed: the file at the address is not the one the edition checked (its size changed). It may be a newer release; the edition's list of token software needs to be reviewed for it.": 'Nada '
                                                                                                                                                                                                                 'foi '
                                                                                                                                                                                                                 'instalado: '
                                                                                                                                                                                                                 'o '
                                                                                                                                                                                                                 'arquivo '
                                                                                                                                                                                                                 'no '
                                                                                                                                                                                                                 'endereço '
                                                                                                                                                                                                                 'não '
                                                                                                                                                                                                                 'é '
                                                                                                                                                                                                                 'o '
                                                                                                                                                                                                                 'que '
                                                                                                                                                                                                                 'a '
                                                                                                                                                                                                                 'edição '
                                                                                                                                                                                                                 'conferiu '
                                                                                                                                                                                                                 '(o '
                                                                                                                                                                                                                 'tamanho '
                                                                                                                                                                                                                 'mudou). '
                                                                                                                                                                                                                 'Pode '
                                                                                                                                                                                                                 'ser '
                                                                                                                                                                                                                 'uma '
                                                                                                                                                                                                                 'versão '
                                                                                                                                                                                                                 'nova; '
                                                                                                                                                                                                                 'a '
                                                                                                                                                                                                                 'lista '
                                                                                                                                                                                                                 'de '
                                                                                                                                                                                                                 'programas '
                                                                                                                                                                                                                 'de '
                                                                                                                                                                                                                 'token '
                                                                                                                                                                                                                 'da '
                                                                                                                                                                                                                 'edição '
                                                                                                                                                                                                                 'precisa '
                                                                                                                                                                                                                 'ser '
                                                                                                                                                                                                                 'revista '
                                                                                                                                                                                                                 'para '
                                                                                                                                                                                                                 'ela.',
           'Nothing was installed: the downloaded file does not match the one the edition checked (its SHA-256 differs), so it was deleted.': 'Nada foi instalado: o arquivo baixado não confere com o '
                                                                                                                                              'que a edição conferiu (o SHA-256 é outro), por isso foi '
                                                                                                                                              'apagado.',
           "Nothing was installed: the maker's signature on the package does not verify, so it was deleted.": 'Nada foi instalado: a assinatura do fabricante no pacote não confere, por isso ele foi '
                                                                                                              'apagado.',
           'The package has to be downloaded and checked again before it is installed.': 'O pacote precisa ser baixado e conferido de novo antes de ser instalado.',
           "Nothing was installed: the maker's licence was not accepted.": 'Nada foi instalado: a licença do fabricante não foi aceita.',
           'Nothing was installed: this package needs 32-bit (i386) packages, which this computer does not take yet.': 'Nada foi instalado: este pacote precisa de pacotes de 32 bits (i386), que este '
                                                                                                                       'computador ainda não aceita.',
           'The package manager could not install or remove the package: %1': 'O gerenciador de pacotes não conseguiu instalar ou remover o pacote: %1',
           'The package was installed, but its library %1 is not where the maker puts it.': 'O pacote foi instalado, mas a biblioteca %1 não está onde o fabricante a coloca.',
           'That software is not installed.': 'Esse programa não está instalado.',
           'The token software helper failed: %1': 'O auxiliar de programas de token falhou: %1',
           'Installed. The token is used by itself from now on.': 'Instalado. O token passa a ser usado sozinho.',
           'Removed.': 'Removido.',
           '%1 MB': '%1 MB',
           "Installed: %1, the maker's current version.": 'Instalado: %1, a versão atual do fabricante.',
           "Installed: %1. The maker's current version is %2.": 'Instalado: %1. A versão atual do fabricante é %2.',
           'Not installed.': 'Não instalado.',
           'from %1, its maker': 'de %1, o fabricante',
           "from %1, the certificate authority that keeps the maker's last package": 'de %1, a autoridade certificadora que guarda o último pacote do fabricante',
           'from %1, a distributor of %2': 'de %1, um distribuidor da %2',
           '%1 %2 by %3 (%4), %5, a download of %6.': '%1 %2 da %3 (%4), %5, um download de %6.',
           "Its maker's package needs 32-bit (i386) libraries: installing it adds the i386 architecture to this computer and the packages apt names for it. Dexon's newest release, 2.0.8, has only a 32-bit library, which 64-bit programs cannot load.": 'O '
                                                                                                                                                                                                                                                           'pacote '
                                                                                                                                                                                                                                                           'do '
                                                                                                                                                                                                                                                           'fabricante '
                                                                                                                                                                                                                                                           'precisa '
                                                                                                                                                                                                                                                           'de '
                                                                                                                                                                                                                                                           'bibliotecas '
                                                                                                                                                                                                                                                           'de '
                                                                                                                                                                                                                                                           '32 '
                                                                                                                                                                                                                                                           'bits '
                                                                                                                                                                                                                                                           '(i386): '
                                                                                                                                                                                                                                                           'instalá-lo '
                                                                                                                                                                                                                                                           'acrescenta '
                                                                                                                                                                                                                                                           'a '
                                                                                                                                                                                                                                                           'arquitetura '
                                                                                                                                                                                                                                                           'i386 '
                                                                                                                                                                                                                                                           'a '
                                                                                                                                                                                                                                                           'este '
                                                                                                                                                                                                                                                           'computador '
                                                                                                                                                                                                                                                           'e '
                                                                                                                                                                                                                                                           'os '
                                                                                                                                                                                                                                                           'pacotes '
                                                                                                                                                                                                                                                           'que '
                                                                                                                                                                                                                                                           'o '
                                                                                                                                                                                                                                                           'apt '
                                                                                                                                                                                                                                                           'indicar '
                                                                                                                                                                                                                                                           'para '
                                                                                                                                                                                                                                                           'ela. '
                                                                                                                                                                                                                                                           'A '
                                                                                                                                                                                                                                                           'versão '
                                                                                                                                                                                                                                                           'mais '
                                                                                                                                                                                                                                                           'nova '
                                                                                                                                                                                                                                                           'da '
                                                                                                                                                                                                                                                           'Dexon, '
                                                                                                                                                                                                                                                           '2.0.8, '
                                                                                                                                                                                                                                                           'tem '
                                                                                                                                                                                                                                                           'só '
                                                                                                                                                                                                                                                           'uma '
                                                                                                                                                                                                                                                           'biblioteca '
                                                                                                                                                                                                                                                           'de '
                                                                                                                                                                                                                                                           '32 '
                                                                                                                                                                                                                                                           'bits, '
                                                                                                                                                                                                                                                           'que '
                                                                                                                                                                                                                                                           'programas '
                                                                                                                                                                                                                                                           'de '
                                                                                                                                                                                                                                                           '64 '
                                                                                                                                                                                                                                                           'bits '
                                                                                                                                                                                                                                                           'não '
                                                                                                                                                                                                                                                           'carregam.',
           "Its maker's installer runs a smart card service of its own (pcscd_wd) beside the system's, and leaves two of its folders writable by every user.": 'O instalador do fabricante roda um '
                                                                                                                                                               'serviço de cartão inteligente próprio '
                                                                                                                                                               '(pcscd_wd) ao lado do sistema e deixa '
                                                                                                                                                               'duas pastas suas graváveis por todos '
                                                                                                                                                               'os usuários.',
           'This package dates from 2015; whether it still opens the token on this system is known only with the token.': 'Este pacote é de 2015; se ele ainda abre o token neste sistema só se sabe '
                                                                                                                          'com o token.',
           'Its licence is personal and cannot be passed on, and its copies may not be placed on a public server.': 'A licença é pessoal e não pode ser repassada, e as cópias não podem ser postas '
                                                                                                                    'num servidor público.',
           "Its licence does not let it be passed to third parties without the maker's written consent.": 'A licença não permite repassá-lo a terceiros sem o consentimento por escrito do fabricante.',
           "No licence text comes with the maker's package.": 'O pacote do fabricante não traz texto de licença.',
           "%1 hosts an older copy (%2, %3); the edition installs the maker's current one.": '%1 hospeda uma cópia mais antiga (%2, %3); a edição instala a atual do fabricante.',
           "Each token's own software, from its maker. Nothing is downloaded until you choose Install; the file is checked against the copy the edition reviewed before anything is installed, and the maker's licence is shown first.": 'O '
                                                                                                                                                                                                                                         'programa '
                                                                                                                                                                                                                                         'de '
                                                                                                                                                                                                                                         'cada '
                                                                                                                                                                                                                                         'token, '
                                                                                                                                                                                                                                         'do '
                                                                                                                                                                                                                                         'próprio '
                                                                                                                                                                                                                                         'fabricante. '
                                                                                                                                                                                                                                         'Nada '
                                                                                                                                                                                                                                         'é '
                                                                                                                                                                                                                                         'baixado '
                                                                                                                                                                                                                                         'até '
                                                                                                                                                                                                                                         'você '
                                                                                                                                                                                                                                         'escolher '
                                                                                                                                                                                                                                         'Instalar; '
                                                                                                                                                                                                                                         'o '
                                                                                                                                                                                                                                         'arquivo '
                                                                                                                                                                                                                                         'é '
                                                                                                                                                                                                                                         'conferido '
                                                                                                                                                                                                                                         'com '
                                                                                                                                                                                                                                         'a '
                                                                                                                                                                                                                                         'cópia '
                                                                                                                                                                                                                                         'que '
                                                                                                                                                                                                                                         'a '
                                                                                                                                                                                                                                         'edição '
                                                                                                                                                                                                                                         'revisou '
                                                                                                                                                                                                                                         'antes '
                                                                                                                                                                                                                                         'de '
                                                                                                                                                                                                                                         'qualquer '
                                                                                                                                                                                                                                         'instalação, '
                                                                                                                                                                                                                                         'e '
                                                                                                                                                                                                                                         'a '
                                                                                                                                                                                                                                         'licença '
                                                                                                                                                                                                                                         'do '
                                                                                                                                                                                                                                         'fabricante '
                                                                                                                                                                                                                                         'é '
                                                                                                                                                                                                                                         'mostrada '
                                                                                                                                                                                                                                         'antes.',
           'This connection is metered: each download below counts against it, with the size shown on its button.': 'Esta conexão é limitada: cada download abaixo conta nela, com o tamanho mostrado '
                                                                                                                    'no botão.',
           '%1 (ICP-Brasil)': '%1 (ICP-Brasil)',
           'Served by %1, which is installed: nothing else to install.': 'Atendido pelo %1, que está instalado: não há mais nada a instalar.',
           'Served by %1 (package %2), which is not installed.': 'Atendido pelo %1 (pacote %2), que não está instalado.',
           "%1 can serve this token too, without the maker's software.": 'O %1 também atende este token, sem o programa do fabricante.',
           "Installing accepts %1's licence for it, shown before it is installed. %2": 'Instalar aceita a licença da %1 para ele, mostrada antes da instalação. %2',
           'Install (%1)': 'Instalar (%1)',
           'Update to %1 (%2)': 'Atualizar para %1 (%2)',
           'Remove': 'Remover',
           "Open the maker's token manager": 'Abrir o gerenciador de tokens do fabricante',
           'PJeOffice Pro settings': 'Configurações do PJeOffice Pro',
           'Install %1': 'Instalar %1',
           '%1 will be downloaded from %2 (%3).': '%1 serão baixados de %2 (%3).',
           'This connection is metered.': 'Esta conexão é limitada.',
           "%1's licence": 'Licença da %1',
           "The maker's package carries no licence text.": 'O pacote do fabricante não traz texto de licença.',
           'Accept and install': 'Aceitar e instalar',
           'Do not install': 'Não instalar',
           'Remove %1': 'Remover %1',
           'The token stops working on this computer until its software is installed again.': 'O token deixa de funcionar neste computador até o programa ser instalado de novo.'},
 'fr': {"Nothing was downloaded: the server's certificate could not be verified (%1), so the connection was not trusted.": 'Rien n’a été téléchargé : le certificat du serveur n’a pas pu être vérifié (%1), la connexion n’a donc pas été jugée fiable.',
 'Automatic uses %1 for the token %2.': 'Automatique utilise %1 pour le jeton %2.',
        "Automatic uses OpenSC for the card in %1, which the edition's table does not know.": "Automatique utilise OpenSC pour la carte dans %1, que la table de l'édition ne connaît pas.",
        'No token is connected: Automatic keeps %1, the library last used for a token.': "Aucun jeton n'est branché : Automatique garde %1, la dernière bibliothèque utilisée pour un jeton.",
        'Automatic uses OpenSC: a smart card reader is connected.': 'Automatique utilise OpenSC : un lecteur de cartes à puce est branché.',
        'Automatic uses SoftHSM: no reader or token is connected, and SoftHSM is installed.': "Automatique utilise SoftHSM : aucun lecteur ni jeton n'est branché, et SoftHSM est installé.",
        'Nothing is used: no reader or token is connected, and SoftHSM is not installed.': "Rien n'est utilisé : aucun lecteur ni jeton n'est branché, et SoftHSM n'est pas installé.",
        'Nothing is used for the token %1: its library is not installed, and no other library is used in its place.': "Rien n'est utilisé pour le jeton %1 : sa bibliothèque n'est pas installée, et "
                                                                                                                      "aucune autre n'est utilisée à sa place.",
        'Set by hand in /etc/default/pkcs11-daemon: %1. That setting wins; remove its PKCS11_LIB line to use the choices on this page.': 'Défini à la main dans /etc/default/pkcs11-daemon : %1. Ce '
                                                                                                                                         "réglage l'emporte ; supprimez sa ligne PKCS11_LIB pour "
                                                                                                                                         'utiliser les choix de cette page.',
        'PKCS11_LIB in /etc/default/pkcs11-daemon names %1, which is not on this computer, so nothing is used.': "PKCS11_LIB dans /etc/default/pkcs11-daemon désigne %1, qui n'est pas sur cet "
                                                                                                                 "ordinateur : rien n'est donc utilisé.",
        'Chosen on this page: %1.': 'Choisie sur cette page : %1.',
        'The library chosen on this page, %1, is not on this computer any more, so nothing is used in its place.': "La bibliothèque choisie sur cette page, %1, n'est plus sur cet ordinateur : rien "
                                                                                                                   "n'est donc utilisé à sa place.",
        'The token %1 needs %2 by %3, which is not installed on this computer.': "Le jeton %1 a besoin de %2 de %3, qui n'est pas installé sur cet ordinateur.",
        '%1 offers it for Linux (%2, %3 MB, for %4): %5': '%1 le propose pour Linux (%2, %3 Mo, pour %4) : %5',
        'Its licence does not allow passing it on, so the edition cannot ship it or download it for you.': "Sa licence ne permet pas de le transmettre : l'édition ne peut donc ni le fournir ni le "
                                                                                                           'télécharger pour vous.',
        "The edition does not ship or download makers' closed libraries.": "L'édition ne fournit ni ne télécharge les bibliothèques fermées des fabricants.",
        'Once it is installed, the token is used by itself.': 'Une fois installé, le jeton est utilisé de lui-même.',
        'Slot %1, %2: no token': 'Emplacement %1, %2 : aucun jeton',
        'Slot %1, %2: token “%3” by %4': 'Emplacement %1, %2 : jeton « %3 » de %4',
        'Slot %1, %2: token not recognized by this library': 'Emplacement %1, %2 : jeton non reconnu par cette bibliothèque',
        'Slot %1, %2: %3': 'Emplacement %1, %2 : %3',
        'Readers and tokens': 'Lecteurs et jetons',
        'The smart card service (pcscd) could not be read: %1': "Le service de cartes à puce (pcscd) n'a pas pu être lu : %1",
        'No smart card reader or token is connected.': "Aucun lecteur de cartes à puce ni aucun jeton n'est branché.",
        'Reader:': 'Lecteur :',
        '%1, a card answering %2': '%1, une carte qui répond %2',
        '%1, no card': '%1, aucune carte',
        'Token:': 'Jeton :',
        '%1, used for ICP-Brasil certificates': '%1, utilisé pour les certificats ICP-Brasil',
        'Library in use': 'Bibliothèque utilisée',
        'The token service (pkcs11-daemon) is not installed; the library reaches the programs that use p11-kit.': "Le service de jetons (pkcs11-daemon) n'est pas installé ; la bibliothèque parvient "
                                                                                                                  'aux programmes qui utilisent p11-kit.',
        'The token service (pkcs11-daemon) is running with %1.': 'Le service de jetons (pkcs11-daemon) fonctionne avec %1.',
        'The token service (pkcs11-daemon) is not running.': 'Le service de jetons (pkcs11-daemon) ne fonctionne pas.',
        'p11-kit: %1 was changed by hand and is left as it is.': 'p11-kit : %1 a été modifié à la main et reste tel quel.',
        'p11-kit: registered by this page in %1.': 'p11-kit : enregistrée par cette page dans %1.',
        'p11-kit: registered by its own package.': 'p11-kit : enregistrée par son propre paquet.',
        'Choose the library': 'Choisir la bibliothèque',
        'Automatic, from the tokens and readers connected': "Automatique, d'après les jetons et lecteurs branchés",
        '%1, by %2 (%3)': '%1, de %2 (%3)',
        'free': 'libre',
        'closed': 'fermée',
        'Another library file:': 'Autre fichier de bibliothèque :',
        'Absolute path of a PKCS#11 library': "Chemin absolu d'une bibliothèque PKCS#11",
        'Apply': 'Appliquer',
        'Applying asks for your own password and restarts the token service; no PIN is asked for here.': 'Appliquer demande votre propre mot de passe et redémarre le service de jetons ; aucun code '
                                                                                                         "PIN n'est demandé ici.",
        'Read back through the token service': 'Relu par le service de jetons',
        'Read back from the library': 'Relu depuis la bibliothèque',
        'The slots could not be read: %1': "Les emplacements n'ont pas pu être lus : %1",
        'Libraries on this computer': 'Bibliothèques sur cet ordinateur',
        '%1, by %2, registered with p11-kit': '%1, de %2, enregistrée dans p11-kit',
        '%1, by %2': '%1, de %2',
        'not installed (package %1, by %2)': 'non installée (paquet %1, de %2)',
        'Look again': 'Regarder de nouveau',
        '%1 could not be started.': "%1 n'a pas pu être lancé.",
        "The hardware layer's tool sparky-stereo-pkcs11 is not installed (sparky-stereo-hardware 0.1.48 or newer).": "L'outil sparky-stereo-pkcs11 de la couche matérielle n'est pas installé "
                                                                                                                     '(sparky-stereo-hardware 0.1.48 ou plus récent).',
        'What is connected could not be read: %1': "Ce qui est branché n'a pas pu être lu : %1",
        'The change was not made: authentication was cancelled or refused.': "Le changement n'a pas été fait : l'authentification a été annulée ou refusée.",
        'The change was not made: %1': "Le changement n'a pas été fait : %1",
        "Its maker's software is installed from the Token software tab, in its current version; once it is installed, the token is used by itself.": 'Le logiciel du fabricant s’installe depuis '
                                                                                                                                                     'l’onglet Logiciels des jetons, dans sa version '
                                                                                                                                                     'actuelle ; une fois installé, le jeton est '
                                                                                                                                                     'utilisé tout seul.',
        'This computer': 'Cet ordinateur',
        'Token software': 'Logiciels des jetons',
        'Install its software…': 'Installer son logiciel…',
        "Sparky CA's token software helper is missing: %1": 'L’assistant des logiciels de jetons de Sparky CA est absent : %1',
        'Nothing was changed: authentication was cancelled or refused.': 'Rien n’a été modifié : l’authentification a été annulée ou refusée.',
        'Nothing was downloaded: this computer could not reach the address (%1). Check the connection and try again.': 'Rien n’a été téléchargé : cet ordinateur n’a pas pu joindre l’adresse (%1). '
                                                                                                                       'Vérifiez la connexion et réessayez.',
        "Nothing was installed: the file is no longer at the address the edition knows (answer %1). The maker or its distributor moved it; the edition's list of token software needs its new address.": 'Rien '
                                                                                                                                                                                                         'n’a '
                                                                                                                                                                                                         'été '
                                                                                                                                                                                                         'installé '
                                                                                                                                                                                                         ': '
                                                                                                                                                                                                         'le '
                                                                                                                                                                                                         'fichier '
                                                                                                                                                                                                         'n’est '
                                                                                                                                                                                                         'plus '
                                                                                                                                                                                                         'à '
                                                                                                                                                                                                         'l’adresse '
                                                                                                                                                                                                         'que '
                                                                                                                                                                                                         'l’édition '
                                                                                                                                                                                                         'connaît '
                                                                                                                                                                                                         '(réponse '
                                                                                                                                                                                                         '%1). '
                                                                                                                                                                                                         'Le '
                                                                                                                                                                                                         'fabricant '
                                                                                                                                                                                                         'ou '
                                                                                                                                                                                                         'son '
                                                                                                                                                                                                         'distributeur '
                                                                                                                                                                                                         'l’a '
                                                                                                                                                                                                         'déplacé '
                                                                                                                                                                                                         '; '
                                                                                                                                                                                                         'la '
                                                                                                                                                                                                         'liste '
                                                                                                                                                                                                         'des '
                                                                                                                                                                                                         'logiciels '
                                                                                                                                                                                                         'de '
                                                                                                                                                                                                         'jetons '
                                                                                                                                                                                                         'de '
                                                                                                                                                                                                         'l’édition '
                                                                                                                                                                                                         'a '
                                                                                                                                                                                                         'besoin '
                                                                                                                                                                                                         'de '
                                                                                                                                                                                                         'sa '
                                                                                                                                                                                                         'nouvelle '
                                                                                                                                                                                                         'adresse.',
        'Nothing was installed: the server refused the download (answer %1). Try again later.': 'Rien n’a été installé : le serveur a refusé le téléchargement (réponse %1). Réessayez plus tard.',
        'Nothing was installed: the download was interrupted. Try again.': 'Rien n’a été installé : le téléchargement a été interrompu. Réessayez.',
        "Nothing was installed: the file at the address is not the one the edition checked (its size changed). It may be a newer release; the edition's list of token software needs to be reviewed for it.": 'Rien '
                                                                                                                                                                                                              'n’a '
                                                                                                                                                                                                              'été '
                                                                                                                                                                                                              'installé '
                                                                                                                                                                                                              ': '
                                                                                                                                                                                                              'le '
                                                                                                                                                                                                              'fichier '
                                                                                                                                                                                                              'à '
                                                                                                                                                                                                              'cette '
                                                                                                                                                                                                              'adresse '
                                                                                                                                                                                                              'n’est '
                                                                                                                                                                                                              'pas '
                                                                                                                                                                                                              'celui '
                                                                                                                                                                                                              'que '
                                                                                                                                                                                                              'l’édition '
                                                                                                                                                                                                              'a '
                                                                                                                                                                                                              'vérifié '
                                                                                                                                                                                                              '(sa '
                                                                                                                                                                                                              'taille '
                                                                                                                                                                                                              'a '
                                                                                                                                                                                                              'changé). '
                                                                                                                                                                                                              'C’est '
                                                                                                                                                                                                              'peut-être '
                                                                                                                                                                                                              'une '
                                                                                                                                                                                                              'nouvelle '
                                                                                                                                                                                                              'version '
                                                                                                                                                                                                              '; '
                                                                                                                                                                                                              'la '
                                                                                                                                                                                                              'liste '
                                                                                                                                                                                                              'des '
                                                                                                                                                                                                              'logiciels '
                                                                                                                                                                                                              'de '
                                                                                                                                                                                                              'jetons '
                                                                                                                                                                                                              'de '
                                                                                                                                                                                                              'l’édition '
                                                                                                                                                                                                              'doit '
                                                                                                                                                                                                              'être '
                                                                                                                                                                                                              'revue '
                                                                                                                                                                                                              'pour '
                                                                                                                                                                                                              'elle.',
        'Nothing was installed: the downloaded file does not match the one the edition checked (its SHA-256 differs), so it was deleted.': 'Rien n’a été installé : le fichier téléchargé ne '
                                                                                                                                           'correspond pas à celui que l’édition a vérifié (son '
                                                                                                                                           'SHA-256 diffère), il a donc été supprimé.',
        "Nothing was installed: the maker's signature on the package does not verify, so it was deleted.": 'Rien n’a été installé : la signature du fabricant sur le paquet ne se vérifie pas, il a '
                                                                                                           'donc été supprimé.',
        'The package has to be downloaded and checked again before it is installed.': 'Le paquet doit être téléchargé et vérifié à nouveau avant d’être installé.',
        "Nothing was installed: the maker's licence was not accepted.": 'Rien n’a été installé : la licence du fabricant n’a pas été acceptée.',
        'Nothing was installed: this package needs 32-bit (i386) packages, which this computer does not take yet.': 'Rien n’a été installé : ce paquet a besoin de paquets 32 bits (i386), que cet '
                                                                                                                    'ordinateur n’accepte pas encore.',
        'The package manager could not install or remove the package: %1': 'Le gestionnaire de paquets n’a pas pu installer ou retirer le paquet : %1',
        'The package was installed, but its library %1 is not where the maker puts it.': 'Le paquet a été installé, mais sa bibliothèque %1 n’est pas là où le fabricant la place.',
        'That software is not installed.': 'Ce logiciel n’est pas installé.',
        'The token software helper failed: %1': 'L’assistant des logiciels de jetons a échoué : %1',
        'Installed. The token is used by itself from now on.': 'Installé. Le jeton est désormais utilisé tout seul.',
        'Removed.': 'Retiré.',
        '%1 MB': '%1 Mo',
        "Installed: %1, the maker's current version.": 'Installé : %1, la version actuelle du fabricant.',
        "Installed: %1. The maker's current version is %2.": 'Installé : %1. La version actuelle du fabricant est %2.',
        'Not installed.': 'Non installé.',
        'from %1, its maker': 'de %1, son fabricant',
        "from %1, the certificate authority that keeps the maker's last package": 'de %1, l’autorité de certification qui garde le dernier paquet du fabricant',
        'from %1, a distributor of %2': 'de %1, un distributeur de %2',
        '%1 %2 by %3 (%4), %5, a download of %6.': '%1 %2 de %3 (%4), %5, un téléchargement de %6.',
        "Its maker's package needs 32-bit (i386) libraries: installing it adds the i386 architecture to this computer and the packages apt names for it. Dexon's newest release, 2.0.8, has only a 32-bit library, which 64-bit programs cannot load.": 'Le '
                                                                                                                                                                                                                                                        'paquet '
                                                                                                                                                                                                                                                        'du '
                                                                                                                                                                                                                                                        'fabricant '
                                                                                                                                                                                                                                                        'a '
                                                                                                                                                                                                                                                        'besoin '
                                                                                                                                                                                                                                                        'de '
                                                                                                                                                                                                                                                        'bibliothèques '
                                                                                                                                                                                                                                                        '32 '
                                                                                                                                                                                                                                                        'bits '
                                                                                                                                                                                                                                                        '(i386) '
                                                                                                                                                                                                                                                        ': '
                                                                                                                                                                                                                                                        'l’installer '
                                                                                                                                                                                                                                                        'ajoute '
                                                                                                                                                                                                                                                        'l’architecture '
                                                                                                                                                                                                                                                        'i386 '
                                                                                                                                                                                                                                                        'à '
                                                                                                                                                                                                                                                        'cet '
                                                                                                                                                                                                                                                        'ordinateur '
                                                                                                                                                                                                                                                        'et '
                                                                                                                                                                                                                                                        'les '
                                                                                                                                                                                                                                                        'paquets '
                                                                                                                                                                                                                                                        'qu’apt '
                                                                                                                                                                                                                                                        'indique '
                                                                                                                                                                                                                                                        'pour '
                                                                                                                                                                                                                                                        'elle. '
                                                                                                                                                                                                                                                        'La '
                                                                                                                                                                                                                                                        'version '
                                                                                                                                                                                                                                                        'la '
                                                                                                                                                                                                                                                        'plus '
                                                                                                                                                                                                                                                        'récente '
                                                                                                                                                                                                                                                        'de '
                                                                                                                                                                                                                                                        'Dexon, '
                                                                                                                                                                                                                                                        '2.0.8, '
                                                                                                                                                                                                                                                        'n’a '
                                                                                                                                                                                                                                                        'qu’une '
                                                                                                                                                                                                                                                        'bibliothèque '
                                                                                                                                                                                                                                                        '32 '
                                                                                                                                                                                                                                                        'bits, '
                                                                                                                                                                                                                                                        'que '
                                                                                                                                                                                                                                                        'les '
                                                                                                                                                                                                                                                        'programmes '
                                                                                                                                                                                                                                                        '64 '
                                                                                                                                                                                                                                                        'bits '
                                                                                                                                                                                                                                                        'ne '
                                                                                                                                                                                                                                                        'peuvent '
                                                                                                                                                                                                                                                        'pas '
                                                                                                                                                                                                                                                        'charger.',
        "Its maker's installer runs a smart card service of its own (pcscd_wd) beside the system's, and leaves two of its folders writable by every user.": 'L’installateur du fabricant lance son '
                                                                                                                                                            'propre service de cartes à puce '
                                                                                                                                                            '(pcscd_wd) à côté de celui du système et '
                                                                                                                                                            'laisse deux de ses dossiers accessibles '
                                                                                                                                                            'en écriture à tous les utilisateurs.',
        'This package dates from 2015; whether it still opens the token on this system is known only with the token.': 'Ce paquet date de 2015 ; s’il ouvre encore le jeton sur ce système, seul le '
                                                                                                                       'jeton le dira.',
        'Its licence is personal and cannot be passed on, and its copies may not be placed on a public server.': 'Sa licence est personnelle et ne peut être cédée, et ses copies ne peuvent être '
                                                                                                                 'placées sur un serveur public.',
        "Its licence does not let it be passed to third parties without the maker's written consent.": 'Sa licence ne permet pas de le céder à des tiers sans l’accord écrit du fabricant.',
        "No licence text comes with the maker's package.": 'Aucun texte de licence n’accompagne le paquet du fabricant.',
        "%1 hosts an older copy (%2, %3); the edition installs the maker's current one.": '%1 héberge une copie plus ancienne (%2, %3) ; l’édition installe la version actuelle du fabricant.',
        "Each token's own software, from its maker. Nothing is downloaded until you choose Install; the file is checked against the copy the edition reviewed before anything is installed, and the maker's licence is shown first.": 'Le '
                                                                                                                                                                                                                                      'logiciel '
                                                                                                                                                                                                                                      'propre '
                                                                                                                                                                                                                                      'à '
                                                                                                                                                                                                                                      'chaque '
                                                                                                                                                                                                                                      'jeton, '
                                                                                                                                                                                                                                      'de '
                                                                                                                                                                                                                                      'son '
                                                                                                                                                                                                                                      'fabricant. '
                                                                                                                                                                                                                                      'Rien '
                                                                                                                                                                                                                                      'n’est '
                                                                                                                                                                                                                                      'téléchargé '
                                                                                                                                                                                                                                      'tant '
                                                                                                                                                                                                                                      'que '
                                                                                                                                                                                                                                      'vous '
                                                                                                                                                                                                                                      'ne '
                                                                                                                                                                                                                                      'choisissez '
                                                                                                                                                                                                                                      'pas '
                                                                                                                                                                                                                                      'Installer '
                                                                                                                                                                                                                                      '; '
                                                                                                                                                                                                                                      'le '
                                                                                                                                                                                                                                      'fichier '
                                                                                                                                                                                                                                      'est '
                                                                                                                                                                                                                                      'comparé '
                                                                                                                                                                                                                                      'à '
                                                                                                                                                                                                                                      'la '
                                                                                                                                                                                                                                      'copie '
                                                                                                                                                                                                                                      'vérifiée '
                                                                                                                                                                                                                                      'par '
                                                                                                                                                                                                                                      'l’édition '
                                                                                                                                                                                                                                      'avant '
                                                                                                                                                                                                                                      'toute '
                                                                                                                                                                                                                                      'installation, '
                                                                                                                                                                                                                                      'et '
                                                                                                                                                                                                                                      'la '
                                                                                                                                                                                                                                      'licence '
                                                                                                                                                                                                                                      'du '
                                                                                                                                                                                                                                      'fabricant '
                                                                                                                                                                                                                                      'est '
                                                                                                                                                                                                                                      'affichée '
                                                                                                                                                                                                                                      'd’abord.',
        'This connection is metered: each download below counts against it, with the size shown on its button.': 'Cette connexion est limitée : chaque téléchargement ci-dessous compte dessus, avec '
                                                                                                                 'la taille indiquée sur son bouton.',
        '%1 (ICP-Brasil)': '%1 (ICP-Brasil)',
        'Served by %1, which is installed: nothing else to install.': 'Pris en charge par %1, qui est installé : rien d’autre à installer.',
        'Served by %1 (package %2), which is not installed.': 'Pris en charge par %1 (paquet %2), qui n’est pas installé.',
        "%1 can serve this token too, without the maker's software.": '%1 peut aussi prendre en charge ce jeton, sans le logiciel du fabricant.',
        "Installing accepts %1's licence for it, shown before it is installed. %2": 'Installer accepte la licence de %1, affichée avant l’installation. %2',
        'Install (%1)': 'Installer (%1)',
        'Update to %1 (%2)': 'Mettre à jour vers %1 (%2)',
        'Remove': 'Retirer',
        "Open the maker's token manager": 'Ouvrir le gestionnaire de jetons du fabricant',
        'PJeOffice Pro settings': 'Réglages de PJeOffice Pro',
        'Install %1': 'Installer %1',
        '%1 will be downloaded from %2 (%3).': '%1 seront téléchargés depuis %2 (%3).',
        'This connection is metered.': 'Cette connexion est limitée.',
        "%1's licence": 'Licence de %1',
        "The maker's package carries no licence text.": 'Aucun texte de licence n’accompagne le paquet du fabricant.',
        'Accept and install': 'Accepter et installer',
        'Do not install': 'Ne pas installer',
        'Remove %1': 'Retirer %1',
        'The token stops working on this computer until its software is installed again.': 'Le jeton cesse de fonctionner sur cet ordinateur jusqu’à ce que son logiciel soit réinstallé.'},
 'de': {"Nothing was downloaded: the server's certificate could not be verified (%1), so the connection was not trusted.": 'Nichts wurde heruntergeladen: Das Zertifikat des Servers ließ sich nicht prüfen (%1), daher wurde der Verbindung nicht vertraut.',
 'Automatic uses %1 for the token %2.': 'Automatisch wird %1 für den Token %2 verwendet.',
        "Automatic uses OpenSC for the card in %1, which the edition's table does not know.": 'Automatisch wird OpenSC für die Karte in %1 verwendet, die die Tabelle der Edition nicht kennt.',
        'No token is connected: Automatic keeps %1, the library last used for a token.': 'Kein Token ist angeschlossen: Automatisch behält %1, die zuletzt für einen Token verwendete Bibliothek.',
        'Automatic uses OpenSC: a smart card reader is connected.': 'Automatisch wird OpenSC verwendet: Ein Chipkartenleser ist angeschlossen.',
        'Automatic uses SoftHSM: no reader or token is connected, and SoftHSM is installed.': 'Automatisch wird SoftHSM verwendet: Kein Leser und kein Token ist angeschlossen, und SoftHSM ist '
                                                                                              'installiert.',
        'Nothing is used: no reader or token is connected, and SoftHSM is not installed.': 'Nichts wird verwendet: Kein Leser und kein Token ist angeschlossen, und SoftHSM ist nicht installiert.',
        'Nothing is used for the token %1: its library is not installed, and no other library is used in its place.': 'Für den Token %1 wird nichts verwendet: Seine Bibliothek ist nicht installiert, '
                                                                                                                      'und keine andere wird an ihrer Stelle verwendet.',
        'Set by hand in /etc/default/pkcs11-daemon: %1. That setting wins; remove its PKCS11_LIB line to use the choices on this page.': 'Von Hand in /etc/default/pkcs11-daemon gesetzt: %1. Diese '
                                                                                                                                         'Einstellung hat Vorrang; entfernen Sie dort die Zeile '
                                                                                                                                         'PKCS11_LIB, um die Auswahl auf dieser Seite zu verwenden.',
        'PKCS11_LIB in /etc/default/pkcs11-daemon names %1, which is not on this computer, so nothing is used.': 'PKCS11_LIB in /etc/default/pkcs11-daemon nennt %1, die auf diesem Computer nicht '
                                                                                                                 'vorhanden ist; daher wird nichts verwendet.',
        'Chosen on this page: %1.': 'Auf dieser Seite gewählt: %1.',
        'The library chosen on this page, %1, is not on this computer any more, so nothing is used in its place.': 'Die auf dieser Seite gewählte Bibliothek %1 ist nicht mehr auf diesem Computer; '
                                                                                                                   'daher wird nichts an ihrer Stelle verwendet.',
        'The token %1 needs %2 by %3, which is not installed on this computer.': 'Der Token %1 braucht %2 von %3, das auf diesem Computer nicht installiert ist.',
        '%1 offers it for Linux (%2, %3 MB, for %4): %5': '%1 bietet es für Linux an (%2, %3 MB, für %4): %5',
        'Its licence does not allow passing it on, so the edition cannot ship it or download it for you.': 'Seine Lizenz erlaubt keine Weitergabe; daher kann die Edition es weder ausliefern noch für '
                                                                                                           'Sie herunterladen.',
        "The edition does not ship or download makers' closed libraries.": 'Die Edition liefert keine geschlossenen Bibliotheken der Hersteller aus und lädt sie nicht herunter.',
        'Once it is installed, the token is used by itself.': 'Sobald es installiert ist, wird der Token von selbst verwendet.',
        'Slot %1, %2: no token': 'Steckplatz %1, %2: kein Token',
        'Slot %1, %2: token “%3” by %4': 'Steckplatz %1, %2: Token „%3“ von %4',
        'Slot %1, %2: token not recognized by this library': 'Steckplatz %1, %2: Token wird von dieser Bibliothek nicht erkannt',
        'Slot %1, %2: %3': 'Steckplatz %1, %2: %3',
        'Readers and tokens': 'Leser und Token',
        'The smart card service (pcscd) could not be read: %1': 'Der Chipkartendienst (pcscd) konnte nicht gelesen werden: %1',
        'No smart card reader or token is connected.': 'Kein Chipkartenleser und kein Token ist angeschlossen.',
        'Reader:': 'Leser:',
        '%1, a card answering %2': '%1, eine Karte mit der Antwort %2',
        '%1, no card': '%1, keine Karte',
        'Token:': 'Token:',
        '%1, used for ICP-Brasil certificates': '%1, für ICP-Brasil-Zertifikate verwendet',
        'Library in use': 'Verwendete Bibliothek',
        'The token service (pkcs11-daemon) is not installed; the library reaches the programs that use p11-kit.': 'Der Token-Dienst (pkcs11-daemon) ist nicht installiert; die Bibliothek erreicht die '
                                                                                                                  'Programme, die p11-kit verwenden.',
        'The token service (pkcs11-daemon) is running with %1.': 'Der Token-Dienst (pkcs11-daemon) läuft mit %1.',
        'The token service (pkcs11-daemon) is not running.': 'Der Token-Dienst (pkcs11-daemon) läuft nicht.',
        'p11-kit: %1 was changed by hand and is left as it is.': 'p11-kit: %1 wurde von Hand geändert und bleibt, wie es ist.',
        'p11-kit: registered by this page in %1.': 'p11-kit: von dieser Seite in %1 registriert.',
        'p11-kit: registered by its own package.': 'p11-kit: vom eigenen Paket registriert.',
        'Choose the library': 'Bibliothek wählen',
        'Automatic, from the tokens and readers connected': 'Automatisch, anhand der angeschlossenen Token und Leser',
        '%1, by %2 (%3)': '%1, von %2 (%3)',
        'free': 'frei',
        'closed': 'geschlossen',
        'Another library file:': 'Andere Bibliotheksdatei:',
        'Absolute path of a PKCS#11 library': 'Absoluter Pfad einer PKCS#11-Bibliothek',
        'Apply': 'Anwenden',
        'Applying asks for your own password and restarts the token service; no PIN is asked for here.': 'Anwenden fragt nach Ihrem eigenen Passwort und startet den Token-Dienst neu; hier wird keine '
                                                                                                         'PIN abgefragt.',
        'Read back through the token service': 'Über den Token-Dienst zurückgelesen',
        'Read back from the library': 'Aus der Bibliothek zurückgelesen',
        'The slots could not be read: %1': 'Die Steckplätze konnten nicht gelesen werden: %1',
        'Libraries on this computer': 'Bibliotheken auf diesem Computer',
        '%1, by %2, registered with p11-kit': '%1, von %2, bei p11-kit registriert',
        '%1, by %2': '%1, von %2',
        'not installed (package %1, by %2)': 'nicht installiert (Paket %1, von %2)',
        'Look again': 'Erneut nachsehen',
        '%1 could not be started.': '%1 konnte nicht gestartet werden.',
        "The hardware layer's tool sparky-stereo-pkcs11 is not installed (sparky-stereo-hardware 0.1.48 or newer).": 'Das Werkzeug sparky-stereo-pkcs11 der Hardwareschicht ist nicht installiert '
                                                                                                                     '(sparky-stereo-hardware 0.1.48 oder neuer).',
        'What is connected could not be read: %1': 'Was angeschlossen ist, konnte nicht gelesen werden: %1',
        'The change was not made: authentication was cancelled or refused.': 'Die Änderung wurde nicht vorgenommen: Die Authentifizierung wurde abgebrochen oder verweigert.',
        'The change was not made: %1': 'Die Änderung wurde nicht vorgenommen: %1',
        "Its maker's software is installed from the Token software tab, in its current version; once it is installed, the token is used by itself.": 'Die Software des Herstellers wird im Reiter '
                                                                                                                                                     'Token-Software in ihrer aktuellen Version '
                                                                                                                                                     'installiert; danach wird der Token von selbst '
                                                                                                                                                     'verwendet.',
        'This computer': 'Dieser Rechner',
        'Token software': 'Token-Software',
        'Install its software…': 'Software installieren…',
        "Sparky CA's token software helper is missing: %1": 'Das Token-Software-Hilfsprogramm von Sparky CA fehlt: %1',
        'Nothing was changed: authentication was cancelled or refused.': 'Nichts wurde geändert: Die Authentifizierung wurde abgebrochen oder abgelehnt.',
        'Nothing was downloaded: this computer could not reach the address (%1). Check the connection and try again.': 'Nichts wurde heruntergeladen: Dieser Rechner hat die Adresse nicht erreicht '
                                                                                                                       '(%1). Prüfen Sie die Verbindung und versuchen Sie es erneut.',
        "Nothing was installed: the file is no longer at the address the edition knows (answer %1). The maker or its distributor moved it; the edition's list of token software needs its new address.": 'Nichts '
                                                                                                                                                                                                         'wurde '
                                                                                                                                                                                                         'installiert: '
                                                                                                                                                                                                         'Die '
                                                                                                                                                                                                         'Datei '
                                                                                                                                                                                                         'liegt '
                                                                                                                                                                                                         'nicht '
                                                                                                                                                                                                         'mehr '
                                                                                                                                                                                                         'unter '
                                                                                                                                                                                                         'der '
                                                                                                                                                                                                         'Adresse, '
                                                                                                                                                                                                         'die '
                                                                                                                                                                                                         'die '
                                                                                                                                                                                                         'Edition '
                                                                                                                                                                                                         'kennt '
                                                                                                                                                                                                         '(Antwort '
                                                                                                                                                                                                         '%1). '
                                                                                                                                                                                                         'Der '
                                                                                                                                                                                                         'Hersteller '
                                                                                                                                                                                                         'oder '
                                                                                                                                                                                                         'sein '
                                                                                                                                                                                                         'Vertrieb '
                                                                                                                                                                                                         'hat '
                                                                                                                                                                                                         'sie '
                                                                                                                                                                                                         'verschoben; '
                                                                                                                                                                                                         'die '
                                                                                                                                                                                                         'Token-Software-Liste '
                                                                                                                                                                                                         'der '
                                                                                                                                                                                                         'Edition '
                                                                                                                                                                                                         'braucht '
                                                                                                                                                                                                         'die '
                                                                                                                                                                                                         'neue '
                                                                                                                                                                                                         'Adresse.',
        'Nothing was installed: the server refused the download (answer %1). Try again later.': 'Nichts wurde installiert: Der Server hat den Download abgelehnt (Antwort %1). Versuchen Sie es später '
                                                                                                'erneut.',
        'Nothing was installed: the download was interrupted. Try again.': 'Nichts wurde installiert: Der Download wurde unterbrochen. Versuchen Sie es erneut.',
        "Nothing was installed: the file at the address is not the one the edition checked (its size changed). It may be a newer release; the edition's list of token software needs to be reviewed for it.": 'Nichts '
                                                                                                                                                                                                              'wurde '
                                                                                                                                                                                                              'installiert: '
                                                                                                                                                                                                              'Die '
                                                                                                                                                                                                              'Datei '
                                                                                                                                                                                                              'unter '
                                                                                                                                                                                                              'der '
                                                                                                                                                                                                              'Adresse '
                                                                                                                                                                                                              'ist '
                                                                                                                                                                                                              'nicht '
                                                                                                                                                                                                              'die, '
                                                                                                                                                                                                              'die '
                                                                                                                                                                                                              'die '
                                                                                                                                                                                                              'Edition '
                                                                                                                                                                                                              'geprüft '
                                                                                                                                                                                                              'hat '
                                                                                                                                                                                                              '(ihre '
                                                                                                                                                                                                              'Größe '
                                                                                                                                                                                                              'hat '
                                                                                                                                                                                                              'sich '
                                                                                                                                                                                                              'geändert). '
                                                                                                                                                                                                              'Vielleicht '
                                                                                                                                                                                                              'ist '
                                                                                                                                                                                                              'es '
                                                                                                                                                                                                              'eine '
                                                                                                                                                                                                              'neue '
                                                                                                                                                                                                              'Version; '
                                                                                                                                                                                                              'die '
                                                                                                                                                                                                              'Token-Software-Liste '
                                                                                                                                                                                                              'der '
                                                                                                                                                                                                              'Edition '
                                                                                                                                                                                                              'muss '
                                                                                                                                                                                                              'dafür '
                                                                                                                                                                                                              'geprüft '
                                                                                                                                                                                                              'werden.',
        'Nothing was installed: the downloaded file does not match the one the edition checked (its SHA-256 differs), so it was deleted.': 'Nichts wurde installiert: Die heruntergeladene Datei '
                                                                                                                                           'stimmt nicht mit der geprüften überein (ihr SHA-256 weicht '
                                                                                                                                           'ab), deshalb wurde sie gelöscht.',
        "Nothing was installed: the maker's signature on the package does not verify, so it was deleted.": 'Nichts wurde installiert: Die Signatur des Herstellers auf dem Paket ist ungültig, deshalb '
                                                                                                           'wurde es gelöscht.',
        'The package has to be downloaded and checked again before it is installed.': 'Das Paket muss vor der Installation erneut heruntergeladen und geprüft werden.',
        "Nothing was installed: the maker's licence was not accepted.": 'Nichts wurde installiert: Die Lizenz des Herstellers wurde nicht angenommen.',
        'Nothing was installed: this package needs 32-bit (i386) packages, which this computer does not take yet.': 'Nichts wurde installiert: Dieses Paket braucht 32-Bit-Pakete (i386), die dieser '
                                                                                                                    'Rechner noch nicht annimmt.',
        'The package manager could not install or remove the package: %1': 'Die Paketverwaltung konnte das Paket nicht installieren oder entfernen: %1',
        'The package was installed, but its library %1 is not where the maker puts it.': 'Das Paket wurde installiert, aber seine Bibliothek %1 liegt nicht dort, wo der Hersteller sie ablegt.',
        'That software is not installed.': 'Diese Software ist nicht installiert.',
        'The token software helper failed: %1': 'Das Token-Software-Hilfsprogramm ist fehlgeschlagen: %1',
        'Installed. The token is used by itself from now on.': 'Installiert. Der Token wird ab jetzt von selbst verwendet.',
        'Removed.': 'Entfernt.',
        '%1 MB': '%1 MB',
        "Installed: %1, the maker's current version.": 'Installiert: %1, die aktuelle Version des Herstellers.',
        "Installed: %1. The maker's current version is %2.": 'Installiert: %1. Die aktuelle Version des Herstellers ist %2.',
        'Not installed.': 'Nicht installiert.',
        'from %1, its maker': 'von %1, dem Hersteller',
        "from %1, the certificate authority that keeps the maker's last package": 'von %1, der Zertifizierungsstelle, die das letzte Paket des Herstellers vorhält',
        'from %1, a distributor of %2': 'von %1, einem Vertriebspartner von %2',
        '%1 %2 by %3 (%4), %5, a download of %6.': '%1 %2 von %3 (%4), %5, ein Download von %6.',
        "Its maker's package needs 32-bit (i386) libraries: installing it adds the i386 architecture to this computer and the packages apt names for it. Dexon's newest release, 2.0.8, has only a 32-bit library, which 64-bit programs cannot load.": 'Das '
                                                                                                                                                                                                                                                        'Paket '
                                                                                                                                                                                                                                                        'des '
                                                                                                                                                                                                                                                        'Herstellers '
                                                                                                                                                                                                                                                        'braucht '
                                                                                                                                                                                                                                                        '32-Bit-Bibliotheken '
                                                                                                                                                                                                                                                        '(i386): '
                                                                                                                                                                                                                                                        'Seine '
                                                                                                                                                                                                                                                        'Installation '
                                                                                                                                                                                                                                                        'fügt '
                                                                                                                                                                                                                                                        'diesem '
                                                                                                                                                                                                                                                        'Rechner '
                                                                                                                                                                                                                                                        'die '
                                                                                                                                                                                                                                                        'Architektur '
                                                                                                                                                                                                                                                        'i386 '
                                                                                                                                                                                                                                                        'und '
                                                                                                                                                                                                                                                        'die '
                                                                                                                                                                                                                                                        'Pakete '
                                                                                                                                                                                                                                                        'hinzu, '
                                                                                                                                                                                                                                                        'die '
                                                                                                                                                                                                                                                        'apt '
                                                                                                                                                                                                                                                        'dafür '
                                                                                                                                                                                                                                                        'nennt. '
                                                                                                                                                                                                                                                        'Dexons '
                                                                                                                                                                                                                                                        'neueste '
                                                                                                                                                                                                                                                        'Version '
                                                                                                                                                                                                                                                        '2.0.8 '
                                                                                                                                                                                                                                                        'hat '
                                                                                                                                                                                                                                                        'nur '
                                                                                                                                                                                                                                                        'eine '
                                                                                                                                                                                                                                                        '32-Bit-Bibliothek, '
                                                                                                                                                                                                                                                        'die '
                                                                                                                                                                                                                                                        '64-Bit-Programme '
                                                                                                                                                                                                                                                        'nicht '
                                                                                                                                                                                                                                                        'laden '
                                                                                                                                                                                                                                                        'können.',
        "Its maker's installer runs a smart card service of its own (pcscd_wd) beside the system's, and leaves two of its folders writable by every user.": 'Das Installationsprogramm des Herstellers '
                                                                                                                                                            'startet einen eigenen Chipkartendienst '
                                                                                                                                                            '(pcscd_wd) neben dem des Systems und '
                                                                                                                                                            'macht zwei seiner Ordner für alle '
                                                                                                                                                            'Benutzer beschreibbar.',
        'This package dates from 2015; whether it still opens the token on this system is known only with the token.': 'Dieses Paket stammt von 2015; ob es den Token auf diesem System noch öffnet, '
                                                                                                                       'zeigt erst der Token selbst.',
        'Its licence is personal and cannot be passed on, and its copies may not be placed on a public server.': 'Seine Lizenz ist persönlich und nicht übertragbar, und Kopien dürfen nicht auf einen '
                                                                                                                 'öffentlichen Server gelegt werden.',
        "Its licence does not let it be passed to third parties without the maker's written consent.": 'Seine Lizenz erlaubt keine Weitergabe an Dritte ohne schriftliche Zustimmung des Herstellers.',
        "No licence text comes with the maker's package.": 'Dem Paket des Herstellers liegt kein Lizenztext bei.',
        "%1 hosts an older copy (%2, %3); the edition installs the maker's current one.": '%1 bietet eine ältere Kopie an (%2, %3); die Edition installiert die aktuelle des Herstellers.',
        "Each token's own software, from its maker. Nothing is downloaded until you choose Install; the file is checked against the copy the edition reviewed before anything is installed, and the maker's licence is shown first.": 'Die '
                                                                                                                                                                                                                                      'eigene '
                                                                                                                                                                                                                                      'Software '
                                                                                                                                                                                                                                      'jedes '
                                                                                                                                                                                                                                      'Tokens, '
                                                                                                                                                                                                                                      'vom '
                                                                                                                                                                                                                                      'Hersteller. '
                                                                                                                                                                                                                                      'Nichts '
                                                                                                                                                                                                                                      'wird '
                                                                                                                                                                                                                                      'heruntergeladen, '
                                                                                                                                                                                                                                      'bevor '
                                                                                                                                                                                                                                      'Sie '
                                                                                                                                                                                                                                      'Installieren '
                                                                                                                                                                                                                                      'wählen; '
                                                                                                                                                                                                                                      'die '
                                                                                                                                                                                                                                      'Datei '
                                                                                                                                                                                                                                      'wird '
                                                                                                                                                                                                                                      'vor '
                                                                                                                                                                                                                                      'jeder '
                                                                                                                                                                                                                                      'Installation '
                                                                                                                                                                                                                                      'mit '
                                                                                                                                                                                                                                      'der '
                                                                                                                                                                                                                                      'von '
                                                                                                                                                                                                                                      'der '
                                                                                                                                                                                                                                      'Edition '
                                                                                                                                                                                                                                      'geprüften '
                                                                                                                                                                                                                                      'Kopie '
                                                                                                                                                                                                                                      'verglichen, '
                                                                                                                                                                                                                                      'und '
                                                                                                                                                                                                                                      'die '
                                                                                                                                                                                                                                      'Lizenz '
                                                                                                                                                                                                                                      'des '
                                                                                                                                                                                                                                      'Herstellers '
                                                                                                                                                                                                                                      'wird '
                                                                                                                                                                                                                                      'zuerst '
                                                                                                                                                                                                                                      'angezeigt.',
        'This connection is metered: each download below counts against it, with the size shown on its button.': 'Diese Verbindung ist getaktet: Jeder Download unten zählt darauf, mit der Größe auf '
                                                                                                                 'seinem Knopf.',
        '%1 (ICP-Brasil)': '%1 (ICP-Brasil)',
        'Served by %1, which is installed: nothing else to install.': 'Bedient von %1, das installiert ist: Es ist nichts weiter zu installieren.',
        'Served by %1 (package %2), which is not installed.': 'Bedient von %1 (Paket %2), das nicht installiert ist.',
        "%1 can serve this token too, without the maker's software.": '%1 kann diesen Token auch ohne die Software des Herstellers bedienen.',
        "Installing accepts %1's licence for it, shown before it is installed. %2": 'Die Installation nimmt die Lizenz von %1 dafür an, die vorher angezeigt wird. %2',
        'Install (%1)': 'Installieren (%1)',
        'Update to %1 (%2)': 'Auf %1 aktualisieren (%2)',
        'Remove': 'Entfernen',
        "Open the maker's token manager": 'Token-Verwaltung des Herstellers öffnen',
        'PJeOffice Pro settings': 'PJeOffice-Pro-Einstellungen',
        'Install %1': '%1 installieren',
        '%1 will be downloaded from %2 (%3).': '%1 werden von %2 heruntergeladen (%3).',
        'This connection is metered.': 'Diese Verbindung ist getaktet.',
        "%1's licence": 'Lizenz von %1',
        "The maker's package carries no licence text.": 'Dem Paket des Herstellers liegt kein Lizenztext bei.',
        'Accept and install': 'Annehmen und installieren',
        'Do not install': 'Nicht installieren',
        'Remove %1': '%1 entfernen',
        'The token stops working on this computer until its software is installed again.': 'Der Token funktioniert auf diesem Rechner erst wieder, wenn seine Software erneut installiert ist.'},
 'es': {"Nothing was downloaded: the server's certificate could not be verified (%1), so the connection was not trusted.": 'No se descargó nada: no se pudo verificar el certificado del servidor (%1), así que no se confió en la conexión.',
 'Automatic uses %1 for the token %2.': 'Automático usa %1 para el token %2.',
        "Automatic uses OpenSC for the card in %1, which the edition's table does not know.": 'Automático usa OpenSC para la tarjeta en %1, que la tabla de la edición no conoce.',
        'No token is connected: Automatic keeps %1, the library last used for a token.': 'No hay ningún token conectado: Automático mantiene %1, la última biblioteca usada para un token.',
        'Automatic uses OpenSC: a smart card reader is connected.': 'Automático usa OpenSC: hay un lector de tarjetas inteligentes conectado.',
        'Automatic uses SoftHSM: no reader or token is connected, and SoftHSM is installed.': 'Automático usa SoftHSM: no hay ningún lector ni token conectado, y SoftHSM está instalado.',
        'Nothing is used: no reader or token is connected, and SoftHSM is not installed.': 'No se usa nada: no hay ningún lector ni token conectado, y SoftHSM no está instalado.',
        'Nothing is used for the token %1: its library is not installed, and no other library is used in its place.': 'No se usa nada para el token %1: su biblioteca no está instalada, y no se usa '
                                                                                                                      'ninguna otra en su lugar.',
        'Set by hand in /etc/default/pkcs11-daemon: %1. That setting wins; remove its PKCS11_LIB line to use the choices on this page.': 'Fijada a mano en /etc/default/pkcs11-daemon: %1. Ese ajuste '
                                                                                                                                         'prevalece; elimine allí su línea PKCS11_LIB para usar las '
                                                                                                                                         'opciones de esta página.',
        'PKCS11_LIB in /etc/default/pkcs11-daemon names %1, which is not on this computer, so nothing is used.': 'PKCS11_LIB en /etc/default/pkcs11-daemon indica %1, que no está en este equipo, así '
                                                                                                                 'que no se usa nada.',
        'Chosen on this page: %1.': 'Elegida en esta página: %1.',
        'The library chosen on this page, %1, is not on this computer any more, so nothing is used in its place.': 'La biblioteca elegida en esta página, %1, ya no está en este equipo, así que no se '
                                                                                                                   'usa nada en su lugar.',
        'The token %1 needs %2 by %3, which is not installed on this computer.': 'El token %1 necesita %2 de %3, que no está instalado en este equipo.',
        '%1 offers it for Linux (%2, %3 MB, for %4): %5': '%1 lo ofrece para Linux (%2, %3 MB, para %4): %5',
        'Its licence does not allow passing it on, so the edition cannot ship it or download it for you.': 'Su licencia no permite cederlo, así que la edición no puede distribuirlo ni descargarlo '
                                                                                                           'por usted.',
        "The edition does not ship or download makers' closed libraries.": 'La edición no distribuye ni descarga las bibliotecas cerradas de los fabricantes.',
        'Once it is installed, the token is used by itself.': 'Una vez instalado, el token se usa por sí solo.',
        'Slot %1, %2: no token': 'Ranura %1, %2: ningún token',
        'Slot %1, %2: token “%3” by %4': 'Ranura %1, %2: token «%3» de %4',
        'Slot %1, %2: token not recognized by this library': 'Ranura %1, %2: token no reconocido por esta biblioteca',
        'Slot %1, %2: %3': 'Ranura %1, %2: %3',
        'Readers and tokens': 'Lectores y tokens',
        'The smart card service (pcscd) could not be read: %1': 'No se pudo leer el servicio de tarjetas inteligentes (pcscd): %1',
        'No smart card reader or token is connected.': 'No hay ningún lector de tarjetas inteligentes ni token conectado.',
        'Reader:': 'Lector:',
        '%1, a card answering %2': '%1, una tarjeta que responde %2',
        '%1, no card': '%1, sin tarjeta',
        'Token:': 'Token:',
        '%1, used for ICP-Brasil certificates': '%1, usado para certificados ICP-Brasil',
        'Library in use': 'Biblioteca en uso',
        'The token service (pkcs11-daemon) is not installed; the library reaches the programs that use p11-kit.': 'El servicio de tokens (pkcs11-daemon) no está instalado; la biblioteca llega a los '
                                                                                                                  'programas que usan p11-kit.',
        'The token service (pkcs11-daemon) is running with %1.': 'El servicio de tokens (pkcs11-daemon) está funcionando con %1.',
        'The token service (pkcs11-daemon) is not running.': 'El servicio de tokens (pkcs11-daemon) no está funcionando.',
        'p11-kit: %1 was changed by hand and is left as it is.': 'p11-kit: %1 se cambió a mano y se deja como está.',
        'p11-kit: registered by this page in %1.': 'p11-kit: registrada por esta página en %1.',
        'p11-kit: registered by its own package.': 'p11-kit: registrada por su propio paquete.',
        'Choose the library': 'Elegir la biblioteca',
        'Automatic, from the tokens and readers connected': 'Automático, según los tokens y lectores conectados',
        '%1, by %2 (%3)': '%1, de %2 (%3)',
        'free': 'libre',
        'closed': 'cerrada',
        'Another library file:': 'Otro archivo de biblioteca:',
        'Absolute path of a PKCS#11 library': 'Ruta absoluta de una biblioteca PKCS#11',
        'Apply': 'Aplicar',
        'Applying asks for your own password and restarts the token service; no PIN is asked for here.': 'Aplicar pide su propia contraseña y reinicia el servicio de tokens; aquí no se pide ningún '
                                                                                                         'PIN.',
        'Read back through the token service': 'Leído de nuevo a través del servicio de tokens',
        'Read back from the library': 'Leído de nuevo desde la biblioteca',
        'The slots could not be read: %1': 'No se pudieron leer las ranuras: %1',
        'Libraries on this computer': 'Bibliotecas en este equipo',
        '%1, by %2, registered with p11-kit': '%1, de %2, registrada en p11-kit',
        '%1, by %2': '%1, de %2',
        'not installed (package %1, by %2)': 'no instalada (paquete %1, de %2)',
        'Look again': 'Mirar de nuevo',
        '%1 could not be started.': 'No se pudo iniciar %1.',
        "The hardware layer's tool sparky-stereo-pkcs11 is not installed (sparky-stereo-hardware 0.1.48 or newer).": 'La herramienta sparky-stereo-pkcs11 de la capa de hardware no está instalada '
                                                                                                                     '(sparky-stereo-hardware 0.1.48 o posterior).',
        'What is connected could not be read: %1': 'No se pudo leer lo que está conectado: %1',
        'The change was not made: authentication was cancelled or refused.': 'No se hizo el cambio: la autenticación se canceló o se rechazó.',
        'The change was not made: %1': 'No se hizo el cambio: %1',
        "Its maker's software is installed from the Token software tab, in its current version; once it is installed, the token is used by itself.": 'El programa del fabricante se instala desde la '
                                                                                                                                                     'pestaña Programas de los tokens, en su versión '
                                                                                                                                                     'actual; una vez instalado, el token se usa solo.',
        'This computer': 'Este equipo',
        'Token software': 'Programas de los tokens',
        'Install its software…': 'Instalar su programa…',
        "Sparky CA's token software helper is missing: %1": 'Falta el asistente de programas de tokens de Sparky CA: %1',
        'Nothing was changed: authentication was cancelled or refused.': 'No se cambió nada: la autenticación se canceló o se rechazó.',
        'Nothing was downloaded: this computer could not reach the address (%1). Check the connection and try again.': 'No se descargó nada: este equipo no pudo llegar a la dirección (%1). Compruebe '
                                                                                                                       'la conexión e inténtelo de nuevo.',
        "Nothing was installed: the file is no longer at the address the edition knows (answer %1). The maker or its distributor moved it; the edition's list of token software needs its new address.": 'No '
                                                                                                                                                                                                         'se '
                                                                                                                                                                                                         'instaló '
                                                                                                                                                                                                         'nada: '
                                                                                                                                                                                                         'el '
                                                                                                                                                                                                         'archivo '
                                                                                                                                                                                                         'ya '
                                                                                                                                                                                                         'no '
                                                                                                                                                                                                         'está '
                                                                                                                                                                                                         'en '
                                                                                                                                                                                                         'la '
                                                                                                                                                                                                         'dirección '
                                                                                                                                                                                                         'que '
                                                                                                                                                                                                         'conoce '
                                                                                                                                                                                                         'la '
                                                                                                                                                                                                         'edición '
                                                                                                                                                                                                         '(respuesta '
                                                                                                                                                                                                         '%1). '
                                                                                                                                                                                                         'El '
                                                                                                                                                                                                         'fabricante '
                                                                                                                                                                                                         'o '
                                                                                                                                                                                                         'su '
                                                                                                                                                                                                         'distribuidor '
                                                                                                                                                                                                         'lo '
                                                                                                                                                                                                         'movió; '
                                                                                                                                                                                                         'la '
                                                                                                                                                                                                         'lista '
                                                                                                                                                                                                         'de '
                                                                                                                                                                                                         'programas '
                                                                                                                                                                                                         'de '
                                                                                                                                                                                                         'tokens '
                                                                                                                                                                                                         'de '
                                                                                                                                                                                                         'la '
                                                                                                                                                                                                         'edición '
                                                                                                                                                                                                         'necesita '
                                                                                                                                                                                                         'su '
                                                                                                                                                                                                         'nueva '
                                                                                                                                                                                                         'dirección.',
        'Nothing was installed: the server refused the download (answer %1). Try again later.': 'No se instaló nada: el servidor rechazó la descarga (respuesta %1). Inténtelo más tarde.',
        'Nothing was installed: the download was interrupted. Try again.': 'No se instaló nada: la descarga se interrumpió. Inténtelo de nuevo.',
        "Nothing was installed: the file at the address is not the one the edition checked (its size changed). It may be a newer release; the edition's list of token software needs to be reviewed for it.": 'No '
                                                                                                                                                                                                              'se '
                                                                                                                                                                                                              'instaló '
                                                                                                                                                                                                              'nada: '
                                                                                                                                                                                                              'el '
                                                                                                                                                                                                              'archivo '
                                                                                                                                                                                                              'de '
                                                                                                                                                                                                              'la '
                                                                                                                                                                                                              'dirección '
                                                                                                                                                                                                              'no '
                                                                                                                                                                                                              'es '
                                                                                                                                                                                                              'el '
                                                                                                                                                                                                              'que '
                                                                                                                                                                                                              'comprobó '
                                                                                                                                                                                                              'la '
                                                                                                                                                                                                              'edición '
                                                                                                                                                                                                              '(cambió '
                                                                                                                                                                                                              'su '
                                                                                                                                                                                                              'tamaño). '
                                                                                                                                                                                                              'Puede '
                                                                                                                                                                                                              'ser '
                                                                                                                                                                                                              'una '
                                                                                                                                                                                                              'versión '
                                                                                                                                                                                                              'nueva; '
                                                                                                                                                                                                              'la '
                                                                                                                                                                                                              'lista '
                                                                                                                                                                                                              'de '
                                                                                                                                                                                                              'programas '
                                                                                                                                                                                                              'de '
                                                                                                                                                                                                              'tokens '
                                                                                                                                                                                                              'de '
                                                                                                                                                                                                              'la '
                                                                                                                                                                                                              'edición '
                                                                                                                                                                                                              'debe '
                                                                                                                                                                                                              'revisarse '
                                                                                                                                                                                                              'para '
                                                                                                                                                                                                              'ella.',
        'Nothing was installed: the downloaded file does not match the one the edition checked (its SHA-256 differs), so it was deleted.': 'No se instaló nada: el archivo descargado no coincide con '
                                                                                                                                           'el que comprobó la edición (su SHA-256 es otro), así que '
                                                                                                                                           'se borró.',
        "Nothing was installed: the maker's signature on the package does not verify, so it was deleted.": 'No se instaló nada: la firma del fabricante en el paquete no se verifica, así que se '
                                                                                                           'borró.',
        'The package has to be downloaded and checked again before it is installed.': 'Hay que descargar y comprobar de nuevo el paquete antes de instalarlo.',
        "Nothing was installed: the maker's licence was not accepted.": 'No se instaló nada: no se aceptó la licencia del fabricante.',
        'Nothing was installed: this package needs 32-bit (i386) packages, which this computer does not take yet.': 'No se instaló nada: este paquete necesita paquetes de 32 bits (i386), que este '
                                                                                                                    'equipo aún no admite.',
        'The package manager could not install or remove the package: %1': 'El gestor de paquetes no pudo instalar ni quitar el paquete: %1',
        'The package was installed, but its library %1 is not where the maker puts it.': 'El paquete se instaló, pero su biblioteca %1 no está donde la pone el fabricante.',
        'That software is not installed.': 'Ese programa no está instalado.',
        'The token software helper failed: %1': 'El asistente de programas de tokens falló: %1',
        'Installed. The token is used by itself from now on.': 'Instalado. A partir de ahora el token se usa solo.',
        'Removed.': 'Quitado.',
        '%1 MB': '%1 MB',
        "Installed: %1, the maker's current version.": 'Instalado: %1, la versión actual del fabricante.',
        "Installed: %1. The maker's current version is %2.": 'Instalado: %1. La versión actual del fabricante es %2.',
        'Not installed.': 'No instalado.',
        'from %1, its maker': 'de %1, su fabricante',
        "from %1, the certificate authority that keeps the maker's last package": 'de %1, la autoridad de certificación que guarda el último paquete del fabricante',
        'from %1, a distributor of %2': 'de %1, un distribuidor de %2',
        '%1 %2 by %3 (%4), %5, a download of %6.': '%1 %2 de %3 (%4), %5, una descarga de %6.',
        "Its maker's package needs 32-bit (i386) libraries: installing it adds the i386 architecture to this computer and the packages apt names for it. Dexon's newest release, 2.0.8, has only a 32-bit library, which 64-bit programs cannot load.": 'El '
                                                                                                                                                                                                                                                        'paquete '
                                                                                                                                                                                                                                                        'del '
                                                                                                                                                                                                                                                        'fabricante '
                                                                                                                                                                                                                                                        'necesita '
                                                                                                                                                                                                                                                        'bibliotecas '
                                                                                                                                                                                                                                                        'de '
                                                                                                                                                                                                                                                        '32 '
                                                                                                                                                                                                                                                        'bits '
                                                                                                                                                                                                                                                        '(i386): '
                                                                                                                                                                                                                                                        'instalarlo '
                                                                                                                                                                                                                                                        'añade '
                                                                                                                                                                                                                                                        'la '
                                                                                                                                                                                                                                                        'arquitectura '
                                                                                                                                                                                                                                                        'i386 '
                                                                                                                                                                                                                                                        'a '
                                                                                                                                                                                                                                                        'este '
                                                                                                                                                                                                                                                        'equipo '
                                                                                                                                                                                                                                                        'y '
                                                                                                                                                                                                                                                        'los '
                                                                                                                                                                                                                                                        'paquetes '
                                                                                                                                                                                                                                                        'que '
                                                                                                                                                                                                                                                        'apt '
                                                                                                                                                                                                                                                        'indique '
                                                                                                                                                                                                                                                        'para '
                                                                                                                                                                                                                                                        'ella. '
                                                                                                                                                                                                                                                        'La '
                                                                                                                                                                                                                                                        'versión '
                                                                                                                                                                                                                                                        'más '
                                                                                                                                                                                                                                                        'nueva '
                                                                                                                                                                                                                                                        'de '
                                                                                                                                                                                                                                                        'Dexon, '
                                                                                                                                                                                                                                                        '2.0.8, '
                                                                                                                                                                                                                                                        'solo '
                                                                                                                                                                                                                                                        'tiene '
                                                                                                                                                                                                                                                        'una '
                                                                                                                                                                                                                                                        'biblioteca '
                                                                                                                                                                                                                                                        'de '
                                                                                                                                                                                                                                                        '32 '
                                                                                                                                                                                                                                                        'bits, '
                                                                                                                                                                                                                                                        'que '
                                                                                                                                                                                                                                                        'los '
                                                                                                                                                                                                                                                        'programas '
                                                                                                                                                                                                                                                        'de '
                                                                                                                                                                                                                                                        '64 '
                                                                                                                                                                                                                                                        'bits '
                                                                                                                                                                                                                                                        'no '
                                                                                                                                                                                                                                                        'pueden '
                                                                                                                                                                                                                                                        'cargar.',
        "Its maker's installer runs a smart card service of its own (pcscd_wd) beside the system's, and leaves two of its folders writable by every user.": 'El instalador del fabricante ejecuta un '
                                                                                                                                                            'servicio de tarjetas inteligentes propio '
                                                                                                                                                            '(pcscd_wd) junto al del sistema y deja '
                                                                                                                                                            'dos de sus carpetas con escritura para '
                                                                                                                                                            'todos los usuarios.',
        'This package dates from 2015; whether it still opens the token on this system is known only with the token.': 'Este paquete es de 2015; si aún abre el token en este sistema solo se sabe con '
                                                                                                                       'el token.',
        'Its licence is personal and cannot be passed on, and its copies may not be placed on a public server.': 'Su licencia es personal e intransferible, y sus copias no pueden colocarse en un '
                                                                                                                 'servidor público.',
        "Its licence does not let it be passed to third parties without the maker's written consent.": 'Su licencia no permite cederlo a terceros sin el consentimiento escrito del fabricante.',
        "No licence text comes with the maker's package.": 'El paquete del fabricante no trae texto de licencia.',
        "%1 hosts an older copy (%2, %3); the edition installs the maker's current one.": '%1 aloja una copia más antigua (%2, %3); la edición instala la actual del fabricante.',
        "Each token's own software, from its maker. Nothing is downloaded until you choose Install; the file is checked against the copy the edition reviewed before anything is installed, and the maker's licence is shown first.": 'El '
                                                                                                                                                                                                                                      'programa '
                                                                                                                                                                                                                                      'propio '
                                                                                                                                                                                                                                      'de '
                                                                                                                                                                                                                                      'cada '
                                                                                                                                                                                                                                      'token, '
                                                                                                                                                                                                                                      'de '
                                                                                                                                                                                                                                      'su '
                                                                                                                                                                                                                                      'fabricante. '
                                                                                                                                                                                                                                      'No '
                                                                                                                                                                                                                                      'se '
                                                                                                                                                                                                                                      'descarga '
                                                                                                                                                                                                                                      'nada '
                                                                                                                                                                                                                                      'hasta '
                                                                                                                                                                                                                                      'que '
                                                                                                                                                                                                                                      'elija '
                                                                                                                                                                                                                                      'Instalar; '
                                                                                                                                                                                                                                      'el '
                                                                                                                                                                                                                                      'archivo '
                                                                                                                                                                                                                                      'se '
                                                                                                                                                                                                                                      'compara '
                                                                                                                                                                                                                                      'con '
                                                                                                                                                                                                                                      'la '
                                                                                                                                                                                                                                      'copia '
                                                                                                                                                                                                                                      'que '
                                                                                                                                                                                                                                      'revisó '
                                                                                                                                                                                                                                      'la '
                                                                                                                                                                                                                                      'edición '
                                                                                                                                                                                                                                      'antes '
                                                                                                                                                                                                                                      'de '
                                                                                                                                                                                                                                      'instalar '
                                                                                                                                                                                                                                      'nada, '
                                                                                                                                                                                                                                      'y '
                                                                                                                                                                                                                                      'la '
                                                                                                                                                                                                                                      'licencia '
                                                                                                                                                                                                                                      'del '
                                                                                                                                                                                                                                      'fabricante '
                                                                                                                                                                                                                                      'se '
                                                                                                                                                                                                                                      'muestra '
                                                                                                                                                                                                                                      'primero.',
        'This connection is metered: each download below counts against it, with the size shown on its button.': 'Esta conexión es medida: cada descarga de abajo cuenta en ella, con el tamaño '
                                                                                                                 'indicado en su botón.',
        '%1 (ICP-Brasil)': '%1 (ICP-Brasil)',
        'Served by %1, which is installed: nothing else to install.': 'Lo atiende %1, que está instalado: no hay nada más que instalar.',
        'Served by %1 (package %2), which is not installed.': 'Lo atiende %1 (paquete %2), que no está instalado.',
        "%1 can serve this token too, without the maker's software.": '%1 también puede atender este token, sin el programa del fabricante.',
        "Installing accepts %1's licence for it, shown before it is installed. %2": 'Instalar acepta la licencia de %1 para él, que se muestra antes de instalar. %2',
        'Install (%1)': 'Instalar (%1)',
        'Update to %1 (%2)': 'Actualizar a %1 (%2)',
        'Remove': 'Quitar',
        "Open the maker's token manager": 'Abrir el gestor de tokens del fabricante',
        'PJeOffice Pro settings': 'Ajustes de PJeOffice Pro',
        'Install %1': 'Instalar %1',
        '%1 will be downloaded from %2 (%3).': 'Se descargarán %1 de %2 (%3).',
        'This connection is metered.': 'Esta conexión es medida.',
        "%1's licence": 'Licencia de %1',
        "The maker's package carries no licence text.": 'El paquete del fabricante no trae texto de licencia.',
        'Accept and install': 'Aceptar e instalar',
        'Do not install': 'No instalar',
        'Remove %1': 'Quitar %1',
        'The token stops working on this computer until its software is installed again.': 'El token deja de funcionar en este equipo hasta que su programa se instale de nuevo.'},
 'ja': {"Nothing was downloaded: the server's certificate could not be verified (%1), so the connection was not trusted.": '何もダウンロードされませんでした: サーバーの証明書を検証できなかったため (%1)、接続を信頼しませんでした。',
 'Automatic uses %1 for the token %2.': '「自動」はトークン %2 に %1 を使います。',
        "Automatic uses OpenSC for the card in %1, which the edition's table does not know.": '「自動」は %1 のカードに OpenSC を使います。このカードはエディションの表にありません。',
        'No token is connected: Automatic keeps %1, the library last used for a token.': 'トークンが接続されていません。「自動」は、最後にトークンに使ったライブラリ %1 を使い続けます。',
        'Automatic uses OpenSC: a smart card reader is connected.': '「自動」は OpenSC を使います。スマートカードリーダーが接続されています。',
        'Automatic uses SoftHSM: no reader or token is connected, and SoftHSM is installed.': '「自動」は SoftHSM を使います。リーダーもトークンも接続されておらず、SoftHSM がインストールされています。',
        'Nothing is used: no reader or token is connected, and SoftHSM is not installed.': '何も使われていません。リーダーもトークンも接続されておらず、SoftHSM もインストールされていません。',
        'Nothing is used for the token %1: its library is not installed, and no other library is used in its place.': 'トークン %1 には何も使われていません。そのライブラリがインストールされておらず、代わりに別のライブラリが使われることもありません。',
        'Set by hand in /etc/default/pkcs11-daemon: %1. That setting wins; remove its PKCS11_LIB line to use the choices on this page.': '/etc/default/pkcs11-daemon で手動設定: '
                                                                                                                                         '%1。この設定が優先されます。このページの選択を使うには、そこの PKCS11_LIB の行を削除してください。',
        'PKCS11_LIB in /etc/default/pkcs11-daemon names %1, which is not on this computer, so nothing is used.': '/etc/default/pkcs11-daemon の PKCS11_LIB が指す %1 はこのコンピューターにないため、何も使われていません。',
        'Chosen on this page: %1.': 'このページで選択: %1。',
        'The library chosen on this page, %1, is not on this computer any more, so nothing is used in its place.': 'このページで選んだライブラリ %1 がこのコンピューターにもうないため、代わりのものは何も使われていません。',
        'The token %1 needs %2 by %3, which is not installed on this computer.': 'トークン %1 には %2 (%3) が必要ですが、このコンピューターにはインストールされていません。',
        '%1 offers it for Linux (%2, %3 MB, for %4): %5': '%1 が Linux 用に提供しています (%2、%3 MB、%4 用): %5',
        'Its licence does not allow passing it on, so the edition cannot ship it or download it for you.': 'ライセンスで再配布が認められていないため、このエディションは同梱することも、代わりにダウンロードすることもできません。',
        "The edition does not ship or download makers' closed libraries.": 'このエディションはメーカーのクローズドなライブラリを同梱もダウンロードもしません。',
        'Once it is installed, the token is used by itself.': 'インストールすると、トークンは自動的に使われます。',
        'Slot %1, %2: no token': 'スロット %1、%2: トークンなし',
        'Slot %1, %2: token “%3” by %4': 'スロット %1、%2: トークン「%3」(%4)',
        'Slot %1, %2: token not recognized by this library': 'スロット %1、%2: このライブラリはトークンを認識できません',
        'Slot %1, %2: %3': 'スロット %1、%2: %3',
        'Readers and tokens': 'リーダーとトークン',
        'The smart card service (pcscd) could not be read: %1': 'スマートカードサービス (pcscd) を読み取れませんでした: %1',
        'No smart card reader or token is connected.': 'スマートカードリーダーもトークンも接続されていません。',
        'Reader:': 'リーダー:',
        '%1, a card answering %2': '%1、応答 %2 のカード',
        '%1, no card': '%1、カードなし',
        'Token:': 'トークン:',
        '%1, used for ICP-Brasil certificates': '%1、ICP-Brasil 証明書に使用',
        'Library in use': '使用中のライブラリ',
        'The token service (pkcs11-daemon) is not installed; the library reaches the programs that use p11-kit.': 'トークンサービス (pkcs11-daemon) はインストールされていません。ライブラリは p11-kit を使うプログラムに届きます。',
        'The token service (pkcs11-daemon) is running with %1.': 'トークンサービス (pkcs11-daemon) は %1 で動作しています。',
        'The token service (pkcs11-daemon) is not running.': 'トークンサービス (pkcs11-daemon) は動作していません。',
        'p11-kit: %1 was changed by hand and is left as it is.': 'p11-kit: %1 は手動で変更されたため、そのままにしています。',
        'p11-kit: registered by this page in %1.': 'p11-kit: このページが %1 に登録しました。',
        'p11-kit: registered by its own package.': 'p11-kit: 自身のパッケージが登録しています。',
        'Choose the library': 'ライブラリを選ぶ',
        'Automatic, from the tokens and readers connected': '自動 (接続されたトークンとリーダーから)',
        '%1, by %2 (%3)': '%1、%2 製 (%3)',
        'free': 'フリー',
        'closed': 'クローズド',
        'Another library file:': '別のライブラリファイル:',
        'Absolute path of a PKCS#11 library': 'PKCS#11 ライブラリの絶対パス',
        'Apply': '適用',
        'Applying asks for your own password and restarts the token service; no PIN is asked for here.': '適用するとご自身のパスワードを尋ね、トークンサービスを再起動します。ここで PIN を尋ねることはありません。',
        'Read back through the token service': 'トークンサービス経由で読み直した結果',
        'Read back from the library': 'ライブラリから読み直した結果',
        'The slots could not be read: %1': 'スロットを読み取れませんでした: %1',
        'Libraries on this computer': 'このコンピューターのライブラリ',
        '%1, by %2, registered with p11-kit': '%1、%2 製、p11-kit に登録済み',
        '%1, by %2': '%1、%2 製',
        'not installed (package %1, by %2)': '未インストール (パッケージ %1、%2 製)',
        'Look again': 'もう一度確認',
        '%1 could not be started.': '%1 を起動できませんでした。',
        "The hardware layer's tool sparky-stereo-pkcs11 is not installed (sparky-stereo-hardware 0.1.48 or newer).": 'ハードウェアレイヤーのツール sparky-stereo-pkcs11 がインストールされていません (sparky-stereo-hardware '
                                                                                                                     '0.1.48 以降)。',
        'What is connected could not be read: %1': '接続されているものを読み取れませんでした: %1',
        'The change was not made: authentication was cancelled or refused.': '変更されませんでした: 認証が取り消されたか、拒否されました。',
        'The change was not made: %1': '変更されませんでした: %1',
        "Its maker's software is installed from the Token software tab, in its current version; once it is installed, the token is used by itself.": 'メーカーのソフトウェアは「トークンのソフトウェア」タブから最新版をインストールします。インストール後はトークンが自動で使われます。',
        'This computer': 'このコンピューター',
        'Token software': 'トークンのソフトウェア',
        'Install its software…': 'ソフトウェアをインストール…',
        "Sparky CA's token software helper is missing: %1": 'Sparky CA のトークンソフトウェア補助プログラムがありません: %1',
        'Nothing was changed: authentication was cancelled or refused.': '何も変更されませんでした: 認証がキャンセルまたは拒否されました。',
        'Nothing was downloaded: this computer could not reach the address (%1). Check the connection and try again.': '何もダウンロードされませんでした: このコンピューターはアドレスに接続できませんでした (%1)。接続を確認してもう一度お試しください。',
        "Nothing was installed: the file is no longer at the address the edition knows (answer %1). The maker or its distributor moved it; the edition's list of token software needs its new address.": '何もインストールされませんでした: '
                                                                                                                                                                                                         'ファイルはエディションが知っているアドレスにもうありません '
                                                                                                                                                                                                         '(応答 '
                                                                                                                                                                                                         '%1)。メーカーまたは販売元が移動しました。エディションのトークンソフトウェア一覧に新しいアドレスが必要です。',
        'Nothing was installed: the server refused the download (answer %1). Try again later.': '何もインストールされませんでした: サーバーがダウンロードを拒否しました (応答 %1)。後でもう一度お試しください。',
        'Nothing was installed: the download was interrupted. Try again.': '何もインストールされませんでした: ダウンロードが中断されました。もう一度お試しください。',
        "Nothing was installed: the file at the address is not the one the edition checked (its size changed). It may be a newer release; the edition's list of token software needs to be reviewed for it.": '何もインストールされませんでした: '
                                                                                                                                                                                                              'アドレスにあるファイルはエディションが確認したものではありません '
                                                                                                                                                                                                              '(サイズが変わりました)。新しいリリースかもしれません。エディションのトークンソフトウェア一覧の見直しが必要です。',
        'Nothing was installed: the downloaded file does not match the one the edition checked (its SHA-256 differs), so it was deleted.': '何もインストールされませんでした: ダウンロードしたファイルがエディションの確認したものと一致しない '
                                                                                                                                           '(SHA-256 が異なる) ため、削除しました。',
        "Nothing was installed: the maker's signature on the package does not verify, so it was deleted.": '何もインストールされませんでした: パッケージのメーカー署名が検証できないため、削除しました。',
        'The package has to be downloaded and checked again before it is installed.': 'インストールする前に、パッケージをもう一度ダウンロードして確認する必要があります。',
        "Nothing was installed: the maker's licence was not accepted.": '何もインストールされませんでした: メーカーのライセンスが承諾されませんでした。',
        'Nothing was installed: this package needs 32-bit (i386) packages, which this computer does not take yet.': '何もインストールされませんでした: このパッケージには 32 ビット (i386) パッケージが必要ですが、このコンピューターはまだ受け付けていません。',
        'The package manager could not install or remove the package: %1': 'パッケージマネージャーがパッケージをインストールまたは削除できませんでした: %1',
        'The package was installed, but its library %1 is not where the maker puts it.': 'パッケージはインストールされましたが、ライブラリ %1 がメーカーの配置場所にありません。',
        'That software is not installed.': 'そのソフトウェアはインストールされていません。',
        'The token software helper failed: %1': 'トークンソフトウェア補助プログラムが失敗しました: %1',
        'Installed. The token is used by itself from now on.': 'インストールしました。今後トークンは自動で使われます。',
        'Removed.': '削除しました。',
        '%1 MB': '%1 MB',
        "Installed: %1, the maker's current version.": 'インストール済み: %1 (メーカーの最新版)。',
        "Installed: %1. The maker's current version is %2.": 'インストール済み: %1。メーカーの最新版は %2 です。',
        'Not installed.': '未インストール。',
        'from %1, its maker': 'メーカーの %1 から',
        "from %1, the certificate authority that keeps the maker's last package": 'メーカーの最後のパッケージを保管している認証局 %1 から',
        'from %1, a distributor of %2': '%2 の販売元 %1 から',
        '%1 %2 by %3 (%4), %5, a download of %6.': '%3 の %1 %2 (%4)、%5、ダウンロード %6。',
        "Its maker's package needs 32-bit (i386) libraries: installing it adds the i386 architecture to this computer and the packages apt names for it. Dexon's newest release, 2.0.8, has only a 32-bit library, which 64-bit programs cannot load.": 'メーカーのパッケージには '
                                                                                                                                                                                                                                                        '32 '
                                                                                                                                                                                                                                                        'ビット '
                                                                                                                                                                                                                                                        '(i386) '
                                                                                                                                                                                                                                                        'ライブラリが必要です。インストールすると、このコンピューターに '
                                                                                                                                                                                                                                                        'i386 '
                                                                                                                                                                                                                                                        'アーキテクチャと '
                                                                                                                                                                                                                                                        'apt '
                                                                                                                                                                                                                                                        'が示すパッケージが追加されます。Dexon '
                                                                                                                                                                                                                                                        'の最新リリース '
                                                                                                                                                                                                                                                        '2.0.8 '
                                                                                                                                                                                                                                                        'には '
                                                                                                                                                                                                                                                        '32 '
                                                                                                                                                                                                                                                        'ビットのライブラリしかなく、64 '
                                                                                                                                                                                                                                                        'ビットのプログラムは読み込めません。',
        "Its maker's installer runs a smart card service of its own (pcscd_wd) beside the system's, and leaves two of its folders writable by every user.": 'メーカーのインストーラーはシステムのものとは別に独自のスマートカードサービス '
                                                                                                                                                            '(pcscd_wd) を動かし、2 '
                                                                                                                                                            'つのフォルダーを全ユーザーが書き込める状態にします。',
        'This package dates from 2015; whether it still opens the token on this system is known only with the token.': 'このパッケージは 2015 年のものです。このシステムでまだトークンを開けるかは、トークンがあって初めてわかります。',
        'Its licence is personal and cannot be passed on, and its copies may not be placed on a public server.': 'ライセンスは個人用で譲渡できず、コピーを公開サーバーに置くことはできません。',
        "Its licence does not let it be passed to third parties without the maker's written consent.": 'ライセンスでは、メーカーの書面による同意なしに第三者へ渡すことはできません。',
        "No licence text comes with the maker's package.": 'メーカーのパッケージにはライセンス文がありません。',
        "%1 hosts an older copy (%2, %3); the edition installs the maker's current one.": '%1 には古いコピー (%2、%3) があります。エディションはメーカーの最新版をインストールします。',
        "Each token's own software, from its maker. Nothing is downloaded until you choose Install; the file is checked against the copy the edition reviewed before anything is installed, and the maker's licence is shown first.": '各トークン専用のソフトウェアを、メーカーから入手します。「インストール」を選ぶまで何もダウンロードしません。インストール前にファイルをエディションが確認したコピーと照合し、メーカーのライセンスを先に表示します。',
        'This connection is metered: each download below counts against it, with the size shown on its button.': 'この接続は従量制です: 以下の各ダウンロードはこの接続で計上され、サイズはボタンに表示されます。',
        '%1 (ICP-Brasil)': '%1 (ICP-Brasil)',
        'Served by %1, which is installed: nothing else to install.': '%1 が対応しています (インストール済み): 他にインストールするものはありません。',
        'Served by %1 (package %2), which is not installed.': '%1 (パッケージ %2) が対応していますが、インストールされていません。',
        "%1 can serve this token too, without the maker's software.": '%1 もメーカーのソフトウェアなしでこのトークンに対応できます。',
        "Installing accepts %1's licence for it, shown before it is installed. %2": 'インストールすると %1 のライセンスに同意したことになります (インストール前に表示します)。%2',
        'Install (%1)': 'インストール (%1)',
        'Update to %1 (%2)': '%1 に更新 (%2)',
        'Remove': '削除',
        "Open the maker's token manager": 'メーカーのトークン管理ツールを開く',
        'PJeOffice Pro settings': 'PJeOffice Pro の設定',
        'Install %1': '%1 をインストール',
        '%1 will be downloaded from %2 (%3).': '%1 を %2 からダウンロードします (%3)。',
        'This connection is metered.': 'この接続は従量制です。',
        "%1's licence": '%1 のライセンス',
        "The maker's package carries no licence text.": 'メーカーのパッケージにはライセンス文がありません。',
        'Accept and install': '承諾してインストール',
        'Do not install': 'インストールしない',
        'Remove %1': '%1 を削除',
        'The token stops working on this computer until its software is installed again.': 'ソフトウェアを再インストールするまで、このコンピューターではトークンが使えなくなります。'},
 'ko': {"Nothing was downloaded: the server's certificate could not be verified (%1), so the connection was not trusted.": '아무것도 내려받지 않았습니다: 서버 인증서를 확인할 수 없어(%1) 연결을 신뢰하지 않았습니다.',
 'Automatic uses %1 for the token %2.': '자동은 토큰 %2에 %1을(를) 사용합니다.',
        "Automatic uses OpenSC for the card in %1, which the edition's table does not know.": '자동은 %1의 카드에 OpenSC를 사용합니다. 이 카드는 에디션의 표에 없습니다.',
        'No token is connected: Automatic keeps %1, the library last used for a token.': '연결된 토큰이 없습니다. 자동은 마지막으로 토큰에 사용한 라이브러리 %1을(를) 계속 사용합니다.',
        'Automatic uses OpenSC: a smart card reader is connected.': '자동은 OpenSC를 사용합니다. 스마트 카드 리더가 연결되어 있습니다.',
        'Automatic uses SoftHSM: no reader or token is connected, and SoftHSM is installed.': '자동은 SoftHSM을 사용합니다. 리더나 토큰이 연결되어 있지 않고 SoftHSM이 설치되어 있습니다.',
        'Nothing is used: no reader or token is connected, and SoftHSM is not installed.': '아무것도 사용하지 않습니다. 리더나 토큰이 연결되어 있지 않고 SoftHSM도 설치되어 있지 않습니다.',
        'Nothing is used for the token %1: its library is not installed, and no other library is used in its place.': '토큰 %1에는 아무것도 사용하지 않습니다. 해당 라이브러리가 설치되어 있지 않으며, 다른 라이브러리를 대신 사용하지도 않습니다.',
        'Set by hand in /etc/default/pkcs11-daemon: %1. That setting wins; remove its PKCS11_LIB line to use the choices on this page.': '/etc/default/pkcs11-daemon에서 직접 설정됨: %1. 이 설정이 우선합니다. 이 페이지의 '
                                                                                                                                         '선택을 사용하려면 그곳의 PKCS11_LIB 줄을 지우십시오.',
        'PKCS11_LIB in /etc/default/pkcs11-daemon names %1, which is not on this computer, so nothing is used.': '/etc/default/pkcs11-daemon의 PKCS11_LIB가 가리키는 %1이(가) 이 컴퓨터에 없어서 아무것도 사용하지 않습니다.',
        'Chosen on this page: %1.': '이 페이지에서 선택함: %1.',
        'The library chosen on this page, %1, is not on this computer any more, so nothing is used in its place.': '이 페이지에서 선택한 라이브러리 %1이(가) 이 컴퓨터에 더 이상 없어서 대신 아무것도 사용하지 않습니다.',
        'The token %1 needs %2 by %3, which is not installed on this computer.': '토큰 %1에는 %2(%3)이(가) 필요하지만 이 컴퓨터에 설치되어 있지 않습니다.',
        '%1 offers it for Linux (%2, %3 MB, for %4): %5': '%1에서 Linux용으로 제공합니다(%2, %3 MB, %4용): %5',
        'Its licence does not allow passing it on, so the edition cannot ship it or download it for you.': '라이선스가 재배포를 허용하지 않아 이 에디션은 이를 포함하거나 대신 내려받을 수 없습니다.',
        "The edition does not ship or download makers' closed libraries.": '이 에디션은 제조사의 비공개 라이브러리를 포함하거나 내려받지 않습니다.',
        'Once it is installed, the token is used by itself.': '설치하면 토큰이 자동으로 사용됩니다.',
        'Slot %1, %2: no token': '슬롯 %1, %2: 토큰 없음',
        'Slot %1, %2: token “%3” by %4': '슬롯 %1, %2: 토큰 “%3”(%4)',
        'Slot %1, %2: token not recognized by this library': '슬롯 %1, %2: 이 라이브러리가 토큰을 인식하지 못함',
        'Slot %1, %2: %3': '슬롯 %1, %2: %3',
        'Readers and tokens': '리더 및 토큰',
        'The smart card service (pcscd) could not be read: %1': '스마트 카드 서비스(pcscd)를 읽지 못했습니다: %1',
        'No smart card reader or token is connected.': '연결된 스마트 카드 리더나 토큰이 없습니다.',
        'Reader:': '리더:',
        '%1, a card answering %2': '%1, 응답 %2인 카드',
        '%1, no card': '%1, 카드 없음',
        'Token:': '토큰:',
        '%1, used for ICP-Brasil certificates': '%1, ICP-Brasil 인증서에 사용',
        'Library in use': '사용 중인 라이브러리',
        'The token service (pkcs11-daemon) is not installed; the library reaches the programs that use p11-kit.': '토큰 서비스(pkcs11-daemon)가 설치되어 있지 않습니다. 라이브러리는 p11-kit을 사용하는 프로그램에 전달됩니다.',
        'The token service (pkcs11-daemon) is running with %1.': '토큰 서비스(pkcs11-daemon)가 %1(으)로 실행 중입니다.',
        'The token service (pkcs11-daemon) is not running.': '토큰 서비스(pkcs11-daemon)가 실행 중이 아닙니다.',
        'p11-kit: %1 was changed by hand and is left as it is.': 'p11-kit: %1은(는) 직접 변경되어 그대로 둡니다.',
        'p11-kit: registered by this page in %1.': 'p11-kit: 이 페이지가 %1에 등록했습니다.',
        'p11-kit: registered by its own package.': 'p11-kit: 자체 패키지가 등록했습니다.',
        'Choose the library': '라이브러리 선택',
        'Automatic, from the tokens and readers connected': '자동, 연결된 토큰과 리더에 따라',
        '%1, by %2 (%3)': '%1, %2 제작 (%3)',
        'free': '자유',
        'closed': '비공개',
        'Another library file:': '다른 라이브러리 파일:',
        'Absolute path of a PKCS#11 library': 'PKCS#11 라이브러리의 절대 경로',
        'Apply': '적용',
        'Applying asks for your own password and restarts the token service; no PIN is asked for here.': '적용하면 본인의 암호를 묻고 토큰 서비스를 다시 시작합니다. 여기서 PIN을 묻지는 않습니다.',
        'Read back through the token service': '토큰 서비스를 통해 다시 읽은 결과',
        'Read back from the library': '라이브러리에서 다시 읽은 결과',
        'The slots could not be read: %1': '슬롯을 읽지 못했습니다: %1',
        'Libraries on this computer': '이 컴퓨터의 라이브러리',
        '%1, by %2, registered with p11-kit': '%1, %2 제작, p11-kit에 등록됨',
        '%1, by %2': '%1, %2 제작',
        'not installed (package %1, by %2)': '설치되지 않음 (패키지 %1, %2 제작)',
        'Look again': '다시 확인',
        '%1 could not be started.': '%1을(를) 시작하지 못했습니다.',
        "The hardware layer's tool sparky-stereo-pkcs11 is not installed (sparky-stereo-hardware 0.1.48 or newer).": '하드웨어 계층의 도구 sparky-stereo-pkcs11이 설치되어 있지 않습니다(sparky-stereo-hardware 0.1.48 '
                                                                                                                     '이상).',
        'What is connected could not be read: %1': '연결된 것을 읽지 못했습니다: %1',
        'The change was not made: authentication was cancelled or refused.': '변경되지 않았습니다: 인증이 취소되었거나 거부되었습니다.',
        'The change was not made: %1': '변경되지 않았습니다: %1',
        "Its maker's software is installed from the Token software tab, in its current version; once it is installed, the token is used by itself.": '제조사의 소프트웨어는 토큰 소프트웨어 탭에서 최신 버전으로 설치합니다. 설치하고 나면 '
                                                                                                                                                     '토큰이 알아서 사용됩니다.',
        'This computer': '이 컴퓨터',
        'Token software': '토큰 소프트웨어',
        'Install its software…': '소프트웨어 설치…',
        "Sparky CA's token software helper is missing: %1": 'Sparky CA의 토큰 소프트웨어 도우미가 없습니다: %1',
        'Nothing was changed: authentication was cancelled or refused.': '아무것도 바뀌지 않았습니다: 인증이 취소되었거나 거부되었습니다.',
        'Nothing was downloaded: this computer could not reach the address (%1). Check the connection and try again.': '아무것도 내려받지 않았습니다: 이 컴퓨터가 주소에 연결하지 못했습니다(%1). 연결을 확인하고 다시 시도하십시오.',
        "Nothing was installed: the file is no longer at the address the edition knows (answer %1). The maker or its distributor moved it; the edition's list of token software needs its new address.": '아무것도 '
                                                                                                                                                                                                         '설치하지 '
                                                                                                                                                                                                         '않았습니다: '
                                                                                                                                                                                                         '파일이 '
                                                                                                                                                                                                         '에디션이 '
                                                                                                                                                                                                         '아는 '
                                                                                                                                                                                                         '주소에 '
                                                                                                                                                                                                         '더 '
                                                                                                                                                                                                         '이상 '
                                                                                                                                                                                                         '없습니다(응답 '
                                                                                                                                                                                                         '%1). '
                                                                                                                                                                                                         '제조사나 '
                                                                                                                                                                                                         '유통사가 '
                                                                                                                                                                                                         '옮겼으니 '
                                                                                                                                                                                                         '에디션의 '
                                                                                                                                                                                                         '토큰 '
                                                                                                                                                                                                         '소프트웨어 '
                                                                                                                                                                                                         '목록에 '
                                                                                                                                                                                                         '새 '
                                                                                                                                                                                                         '주소가 '
                                                                                                                                                                                                         '필요합니다.',
        'Nothing was installed: the server refused the download (answer %1). Try again later.': '아무것도 설치하지 않았습니다: 서버가 내려받기를 거부했습니다(응답 %1). 나중에 다시 시도하십시오.',
        'Nothing was installed: the download was interrupted. Try again.': '아무것도 설치하지 않았습니다: 내려받기가 중단되었습니다. 다시 시도하십시오.',
        "Nothing was installed: the file at the address is not the one the edition checked (its size changed). It may be a newer release; the edition's list of token software needs to be reviewed for it.": '아무것도 '
                                                                                                                                                                                                              '설치하지 '
                                                                                                                                                                                                              '않았습니다: '
                                                                                                                                                                                                              '주소의 '
                                                                                                                                                                                                              '파일이 '
                                                                                                                                                                                                              '에디션이 '
                                                                                                                                                                                                              '확인한 '
                                                                                                                                                                                                              '파일이 '
                                                                                                                                                                                                              '아닙니다(크기가 '
                                                                                                                                                                                                              '바뀜). '
                                                                                                                                                                                                              '새 '
                                                                                                                                                                                                              '릴리스일 '
                                                                                                                                                                                                              '수 '
                                                                                                                                                                                                              '있으니 '
                                                                                                                                                                                                              '에디션의 '
                                                                                                                                                                                                              '토큰 '
                                                                                                                                                                                                              '소프트웨어 '
                                                                                                                                                                                                              '목록을 '
                                                                                                                                                                                                              '검토해야 '
                                                                                                                                                                                                              '합니다.',
        'Nothing was installed: the downloaded file does not match the one the edition checked (its SHA-256 differs), so it was deleted.': '아무것도 설치하지 않았습니다: 내려받은 파일이 에디션이 확인한 파일과 맞지 않아(SHA-256이 다름) '
                                                                                                                                           '삭제했습니다.',
        "Nothing was installed: the maker's signature on the package does not verify, so it was deleted.": '아무것도 설치하지 않았습니다: 패키지에 있는 제조사 서명이 확인되지 않아 삭제했습니다.',
        'The package has to be downloaded and checked again before it is installed.': '설치하기 전에 패키지를 다시 내려받고 확인해야 합니다.',
        "Nothing was installed: the maker's licence was not accepted.": '아무것도 설치하지 않았습니다: 제조사의 라이선스에 동의하지 않았습니다.',
        'Nothing was installed: this package needs 32-bit (i386) packages, which this computer does not take yet.': '아무것도 설치하지 않았습니다: 이 패키지에는 32비트(i386) 패키지가 필요한데, 이 컴퓨터는 아직 받아들이지 않습니다.',
        'The package manager could not install or remove the package: %1': '패키지 관리자가 패키지를 설치하거나 제거하지 못했습니다: %1',
        'The package was installed, but its library %1 is not where the maker puts it.': '패키지는 설치되었지만 라이브러리 %1이(가) 제조사가 두는 위치에 없습니다.',
        'That software is not installed.': '그 소프트웨어는 설치되어 있지 않습니다.',
        'The token software helper failed: %1': '토큰 소프트웨어 도우미가 실패했습니다: %1',
        'Installed. The token is used by itself from now on.': '설치했습니다. 이제부터 토큰이 알아서 사용됩니다.',
        'Removed.': '제거했습니다.',
        '%1 MB': '%1 MB',
        "Installed: %1, the maker's current version.": '설치됨: %1, 제조사의 최신 버전.',
        "Installed: %1. The maker's current version is %2.": '설치됨: %1. 제조사의 최신 버전은 %2입니다.',
        'Not installed.': '설치되지 않음.',
        'from %1, its maker': '제조사 %1에서',
        "from %1, the certificate authority that keeps the maker's last package": '제조사의 마지막 패키지를 보관하는 인증 기관 %1에서',
        'from %1, a distributor of %2': '%2의 유통사 %1에서',
        '%1 %2 by %3 (%4), %5, a download of %6.': '%3의 %1 %2(%4), %5, 내려받기 %6.',
        "Its maker's package needs 32-bit (i386) libraries: installing it adds the i386 architecture to this computer and the packages apt names for it. Dexon's newest release, 2.0.8, has only a 32-bit library, which 64-bit programs cannot load.": '제조사의 '
                                                                                                                                                                                                                                                        '패키지에는 '
                                                                                                                                                                                                                                                        '32비트(i386) '
                                                                                                                                                                                                                                                        '라이브러리가 '
                                                                                                                                                                                                                                                        '필요합니다. '
                                                                                                                                                                                                                                                        '설치하면 '
                                                                                                                                                                                                                                                        '이 '
                                                                                                                                                                                                                                                        '컴퓨터에 '
                                                                                                                                                                                                                                                        'i386 '
                                                                                                                                                                                                                                                        '아키텍처와 '
                                                                                                                                                                                                                                                        'apt가 '
                                                                                                                                                                                                                                                        '알려 '
                                                                                                                                                                                                                                                        '주는 '
                                                                                                                                                                                                                                                        '패키지가 '
                                                                                                                                                                                                                                                        '추가됩니다. '
                                                                                                                                                                                                                                                        'Dexon의 '
                                                                                                                                                                                                                                                        '최신 '
                                                                                                                                                                                                                                                        '릴리스 '
                                                                                                                                                                                                                                                        '2.0.8에는 '
                                                                                                                                                                                                                                                        '32비트 '
                                                                                                                                                                                                                                                        '라이브러리만 '
                                                                                                                                                                                                                                                        '있어 '
                                                                                                                                                                                                                                                        '64비트 '
                                                                                                                                                                                                                                                        '프로그램이 '
                                                                                                                                                                                                                                                        '불러올 '
                                                                                                                                                                                                                                                        '수 '
                                                                                                                                                                                                                                                        '없습니다.',
        "Its maker's installer runs a smart card service of its own (pcscd_wd) beside the system's, and leaves two of its folders writable by every user.": '제조사의 설치 프로그램은 시스템 것과 별도로 자체 스마트 카드 '
                                                                                                                                                            '서비스(pcscd_wd)를 실행하고, 자기 폴더 두 개를 모든 사용자가 쓸 '
                                                                                                                                                            '수 있게 남깁니다.',
        'This package dates from 2015; whether it still opens the token on this system is known only with the token.': '이 패키지는 2015년 것입니다. 이 시스템에서 여전히 토큰을 여는지는 토큰이 있어야 알 수 있습니다.',
        'Its licence is personal and cannot be passed on, and its copies may not be placed on a public server.': '라이선스는 개인용이라 넘겨줄 수 없고, 사본을 공개 서버에 둘 수 없습니다.',
        "Its licence does not let it be passed to third parties without the maker's written consent.": '라이선스상 제조사의 서면 동의 없이 제3자에게 넘겨줄 수 없습니다.',
        "No licence text comes with the maker's package.": '제조사의 패키지에 라이선스 문서가 없습니다.',
        "%1 hosts an older copy (%2, %3); the edition installs the maker's current one.": '%1에 이전 사본(%2, %3)이 있지만, 에디션은 제조사의 최신 버전을 설치합니다.',
        "Each token's own software, from its maker. Nothing is downloaded until you choose Install; the file is checked against the copy the edition reviewed before anything is installed, and the maker's licence is shown first.": '각 '
                                                                                                                                                                                                                                      '토큰 '
                                                                                                                                                                                                                                      '전용 '
                                                                                                                                                                                                                                      '소프트웨어를 '
                                                                                                                                                                                                                                      '제조사에서 '
                                                                                                                                                                                                                                      '받습니다. '
                                                                                                                                                                                                                                      '설치를 '
                                                                                                                                                                                                                                      '선택하기 '
                                                                                                                                                                                                                                      '전에는 '
                                                                                                                                                                                                                                      '아무것도 '
                                                                                                                                                                                                                                      '내려받지 '
                                                                                                                                                                                                                                      '않으며, '
                                                                                                                                                                                                                                      '설치하기 '
                                                                                                                                                                                                                                      '전에 '
                                                                                                                                                                                                                                      '파일을 '
                                                                                                                                                                                                                                      '에디션이 '
                                                                                                                                                                                                                                      '검토한 '
                                                                                                                                                                                                                                      '사본과 '
                                                                                                                                                                                                                                      '대조하고 '
                                                                                                                                                                                                                                      '제조사의 '
                                                                                                                                                                                                                                      '라이선스를 '
                                                                                                                                                                                                                                      '먼저 '
                                                                                                                                                                                                                                      '보여 '
                                                                                                                                                                                                                                      '줍니다.',
        'This connection is metered: each download below counts against it, with the size shown on its button.': '이 연결은 데이터 제한이 있습니다: 아래 각 내려받기가 여기에 계산되며, 크기는 단추에 표시됩니다.',
        '%1 (ICP-Brasil)': '%1 (ICP-Brasil)',
        'Served by %1, which is installed: nothing else to install.': '설치된 %1이(가) 지원합니다: 더 설치할 것이 없습니다.',
        'Served by %1 (package %2), which is not installed.': '%1(패키지 %2)이(가) 지원하지만 설치되어 있지 않습니다.',
        "%1 can serve this token too, without the maker's software.": '%1도 제조사 소프트웨어 없이 이 토큰을 지원할 수 있습니다.',
        "Installing accepts %1's licence for it, shown before it is installed. %2": '설치하면 %1의 라이선스에 동의하는 것이며, 설치 전에 보여 줍니다. %2',
        'Install (%1)': '설치(%1)',
        'Update to %1 (%2)': '%1(으)로 업데이트(%2)',
        'Remove': '제거',
        "Open the maker's token manager": '제조사의 토큰 관리자 열기',
        'PJeOffice Pro settings': 'PJeOffice Pro 설정',
        'Install %1': '%1 설치',
        '%1 will be downloaded from %2 (%3).': '%2에서 %1을(를) 내려받습니다(%3).',
        'This connection is metered.': '이 연결은 데이터 제한이 있습니다.',
        "%1's licence": '%1 라이선스',
        "The maker's package carries no licence text.": '제조사의 패키지에 라이선스 문서가 없습니다.',
        'Accept and install': '동의하고 설치',
        'Do not install': '설치하지 않음',
        'Remove %1': '%1 제거',
        'The token stops working on this computer until its software is installed again.': '소프트웨어를 다시 설치할 때까지 이 컴퓨터에서 토큰이 작동하지 않습니다.'},
 'zh_CN': {"Nothing was downloaded: the server's certificate could not be verified (%1), so the connection was not trusted.": '未下载任何内容：无法验证服务器的证书（%1），因此未信任该连接。',
 'Automatic uses %1 for the token %2.': '“自动”为令牌 %2 使用 %1。',
           "Automatic uses OpenSC for the card in %1, which the edition's table does not know.": '“自动”为 %1 中的卡使用 OpenSC，本发行版的表中没有这张卡。',
           'No token is connected: Automatic keeps %1, the library last used for a token.': '未连接令牌：“自动”继续使用 %1，即上次为令牌使用的库。',
           'Automatic uses OpenSC: a smart card reader is connected.': '“自动”使用 OpenSC：已连接智能卡读卡器。',
           'Automatic uses SoftHSM: no reader or token is connected, and SoftHSM is installed.': '“自动”使用 SoftHSM：未连接读卡器或令牌，且已安装 SoftHSM。',
           'Nothing is used: no reader or token is connected, and SoftHSM is not installed.': '未使用任何库：未连接读卡器或令牌，且未安装 SoftHSM。',
           'Nothing is used for the token %1: its library is not installed, and no other library is used in its place.': '令牌 %1 未使用任何库：它的库没有安装，也不会改用其他库。',
           'Set by hand in /etc/default/pkcs11-daemon: %1. That setting wins; remove its PKCS11_LIB line to use the choices on this page.': '在 /etc/default/pkcs11-daemon '
                                                                                                                                            '中手动设置：%1。此设置优先；如要使用本页的选择，请删除那里的 PKCS11_LIB 行。',
           'PKCS11_LIB in /etc/default/pkcs11-daemon names %1, which is not on this computer, so nothing is used.': '/etc/default/pkcs11-daemon 中的 PKCS11_LIB 指向 %1，但此计算机上没有它，因此未使用任何库。',
           'Chosen on this page: %1.': '在本页选择：%1。',
           'The library chosen on this page, %1, is not on this computer any more, so nothing is used in its place.': '在本页选择的库 %1 已不在此计算机上，因此不会改用其他库。',
           'The token %1 needs %2 by %3, which is not installed on this computer.': '令牌 %1 需要 %2（%3），但此计算机上没有安装。',
           '%1 offers it for Linux (%2, %3 MB, for %4): %5': '%1 提供 Linux 版本（%2，%3 MB，适用于 %4）：%5',
           'Its licence does not allow passing it on, so the edition cannot ship it or download it for you.': '它的许可证不允许转让，因此本发行版无法随附它，也无法替您下载。',
           "The edition does not ship or download makers' closed libraries.": '本发行版不随附也不下载厂商的闭源库。',
           'Once it is installed, the token is used by itself.': '安装后，该令牌会自动使用。',
           'Slot %1, %2: no token': '插槽 %1，%2：没有令牌',
           'Slot %1, %2: token “%3” by %4': '插槽 %1，%2：令牌“%3”（%4）',
           'Slot %1, %2: token not recognized by this library': '插槽 %1，%2：此库无法识别该令牌',
           'Slot %1, %2: %3': '插槽 %1，%2：%3',
           'Readers and tokens': '读卡器和令牌',
           'The smart card service (pcscd) could not be read: %1': '无法读取智能卡服务（pcscd）：%1',
           'No smart card reader or token is connected.': '未连接智能卡读卡器或令牌。',
           'Reader:': '读卡器：',
           '%1, a card answering %2': '%1，一张应答为 %2 的卡',
           '%1, no card': '%1，没有卡',
           'Token:': '令牌：',
           '%1, used for ICP-Brasil certificates': '%1，用于 ICP-Brasil 证书',
           'Library in use': '正在使用的库',
           'The token service (pkcs11-daemon) is not installed; the library reaches the programs that use p11-kit.': '令牌服务（pkcs11-daemon）未安装；该库会提供给使用 p11-kit 的程序。',
           'The token service (pkcs11-daemon) is running with %1.': '令牌服务（pkcs11-daemon）正在使用 %1 运行。',
           'The token service (pkcs11-daemon) is not running.': '令牌服务（pkcs11-daemon）未运行。',
           'p11-kit: %1 was changed by hand and is left as it is.': 'p11-kit：%1 已被手动修改，保持原样。',
           'p11-kit: registered by this page in %1.': 'p11-kit：由本页注册于 %1。',
           'p11-kit: registered by its own package.': 'p11-kit：由其自身的软件包注册。',
           'Choose the library': '选择库',
           'Automatic, from the tokens and readers connected': '自动，根据已连接的令牌和读卡器',
           '%1, by %2 (%3)': '%1，%2 出品（%3）',
           'free': '自由',
           'closed': '闭源',
           'Another library file:': '其他库文件：',
           'Absolute path of a PKCS#11 library': 'PKCS#11 库的绝对路径',
           'Apply': '应用',
           'Applying asks for your own password and restarts the token service; no PIN is asked for here.': '应用时会询问您自己的密码并重启令牌服务；此处不会询问 PIN。',
           'Read back through the token service': '通过令牌服务读回的结果',
           'Read back from the library': '从库读回的结果',
           'The slots could not be read: %1': '无法读取插槽：%1',
           'Libraries on this computer': '此计算机上的库',
           '%1, by %2, registered with p11-kit': '%1，%2 出品，已在 p11-kit 中注册',
           '%1, by %2': '%1，%2 出品',
           'not installed (package %1, by %2)': '未安装（软件包 %1，%2 出品）',
           'Look again': '重新检查',
           '%1 could not be started.': '无法启动 %1。',
           "The hardware layer's tool sparky-stereo-pkcs11 is not installed (sparky-stereo-hardware 0.1.48 or newer).": '未安装硬件层的工具 sparky-stereo-pkcs11（sparky-stereo-hardware 0.1.48 或更新版本）。',
           'What is connected could not be read: %1': '无法读取已连接的设备：%1',
           'The change was not made: authentication was cancelled or refused.': '未做更改：身份验证被取消或拒绝。',
           'The change was not made: %1': '未做更改：%1',
           "Its maker's software is installed from the Token software tab, in its current version; once it is installed, the token is used by itself.": '厂商的软件在“令牌软件”选项卡中以当前版本安装；安装后令牌会自动使用。',
           'This computer': '这台电脑',
           'Token software': '令牌软件',
           'Install its software…': '安装其软件…',
           "Sparky CA's token software helper is missing: %1": '缺少 Sparky CA 的令牌软件助手：%1',
           'Nothing was changed: authentication was cancelled or refused.': '未做任何更改：身份验证已取消或被拒绝。',
           'Nothing was downloaded: this computer could not reach the address (%1). Check the connection and try again.': '未下载任何内容：这台电脑无法访问该地址（%1）。请检查连接后重试。',
           "Nothing was installed: the file is no longer at the address the edition knows (answer %1). The maker or its distributor moved it; the edition's list of token software needs its new address.": '未安装任何内容：文件已不在本版本知道的地址（响应 '
                                                                                                                                                                                                            '%1）。厂商或其分销商已移动它；本版本的令牌软件列表需要新地址。',
           'Nothing was installed: the server refused the download (answer %1). Try again later.': '未安装任何内容：服务器拒绝了下载（响应 %1）。请稍后重试。',
           'Nothing was installed: the download was interrupted. Try again.': '未安装任何内容：下载被中断。请重试。',
           "Nothing was installed: the file at the address is not the one the edition checked (its size changed). It may be a newer release; the edition's list of token software needs to be reviewed for it.": '未安装任何内容：该地址上的文件不是本版本核对过的文件（大小已变）。可能是新版本；本版本的令牌软件列表需要为其重新审核。',
           'Nothing was installed: the downloaded file does not match the one the edition checked (its SHA-256 differs), so it was deleted.': '未安装任何内容：下载的文件与本版本核对的不一致（SHA-256 不同），已将其删除。',
           "Nothing was installed: the maker's signature on the package does not verify, so it was deleted.": '未安装任何内容：软件包上的厂商签名无法验证，已将其删除。',
           'The package has to be downloaded and checked again before it is installed.': '安装前需要重新下载并核对软件包。',
           "Nothing was installed: the maker's licence was not accepted.": '未安装任何内容：未接受厂商的许可协议。',
           'Nothing was installed: this package needs 32-bit (i386) packages, which this computer does not take yet.': '未安装任何内容：此软件包需要 32 位（i386）软件包，而这台电脑尚不接受。',
           'The package manager could not install or remove the package: %1': '软件包管理器无法安装或移除该软件包：%1',
           'The package was installed, but its library %1 is not where the maker puts it.': '软件包已安装，但其库 %1 不在厂商放置的位置。',
           'That software is not installed.': '该软件未安装。',
           'The token software helper failed: %1': '令牌软件助手失败：%1',
           'Installed. The token is used by itself from now on.': '已安装。今后令牌会自动使用。',
           'Removed.': '已移除。',
           '%1 MB': '%1 MB',
           "Installed: %1, the maker's current version.": '已安装：%1，厂商的当前版本。',
           "Installed: %1. The maker's current version is %2.": '已安装：%1。厂商的当前版本是 %2。',
           'Not installed.': '未安装。',
           'from %1, its maker': '来自其厂商 %1',
           "from %1, the certificate authority that keeps the maker's last package": '来自保存厂商最后一个软件包的证书颁发机构 %1',
           'from %1, a distributor of %2': '来自 %2 的分销商 %1',
           '%1 %2 by %3 (%4), %5, a download of %6.': '%3 的 %1 %2（%4），%5，下载大小 %6。',
           "Its maker's package needs 32-bit (i386) libraries: installing it adds the i386 architecture to this computer and the packages apt names for it. Dexon's newest release, 2.0.8, has only a 32-bit library, which 64-bit programs cannot load.": '厂商的软件包需要 '
                                                                                                                                                                                                                                                           '32 '
                                                                                                                                                                                                                                                           '位（i386）库：安装它会为这台电脑添加 '
                                                                                                                                                                                                                                                           'i386 '
                                                                                                                                                                                                                                                           '架构以及 '
                                                                                                                                                                                                                                                           'apt '
                                                                                                                                                                                                                                                           '为其列出的软件包。Dexon '
                                                                                                                                                                                                                                                           '的最新版本 '
                                                                                                                                                                                                                                                           '2.0.8 '
                                                                                                                                                                                                                                                           '只有 '
                                                                                                                                                                                                                                                           '32 '
                                                                                                                                                                                                                                                           '位库，64 '
                                                                                                                                                                                                                                                           '位程序无法加载。',
           "Its maker's installer runs a smart card service of its own (pcscd_wd) beside the system's, and leaves two of its folders writable by every user.": '厂商的安装程序会在系统的服务之外运行自己的智能卡服务（pcscd_wd），并让它的两个文件夹对所有用户可写。',
           'This package dates from 2015; whether it still opens the token on this system is known only with the token.': '此软件包发布于 2015 年；它在此系统上能否打开令牌，只有用令牌才能知道。',
           'Its licence is personal and cannot be passed on, and its copies may not be placed on a public server.': '其许可为个人许可，不可转让，副本不得放在公共服务器上。',
           "Its licence does not let it be passed to third parties without the maker's written consent.": '其许可不允许未经厂商书面同意转交给第三方。',
           "No licence text comes with the maker's package.": '厂商的软件包没有附带许可文本。',
           "%1 hosts an older copy (%2, %3); the edition installs the maker's current one.": '%1 提供一个较旧的副本（%2，%3）；本版本安装厂商的当前版本。',
           "Each token's own software, from its maker. Nothing is downloaded until you choose Install; the file is checked against the copy the edition reviewed before anything is installed, and the maker's licence is shown first.": '每个令牌自己的软件，来自其厂商。在你选择“安装”之前不会下载任何内容；安装前会将文件与本版本审核过的副本核对，并先显示厂商的许可。',
           'This connection is metered: each download below counts against it, with the size shown on its button.': '此连接为按流量计费：下面每次下载都会计入，大小显示在按钮上。',
           '%1 (ICP-Brasil)': '%1（ICP-Brasil）',
           'Served by %1, which is installed: nothing else to install.': '由已安装的 %1 支持：无需再安装其他内容。',
           'Served by %1 (package %2), which is not installed.': '由 %1（软件包 %2）支持，但它未安装。',
           "%1 can serve this token too, without the maker's software.": '%1 也能在没有厂商软件的情况下支持此令牌。',
           "Installing accepts %1's licence for it, shown before it is installed. %2": '安装即表示接受 %1 对它的许可，许可会在安装前显示。%2',
           'Install (%1)': '安装（%1）',
           'Update to %1 (%2)': '更新到 %1（%2）',
           'Remove': '移除',
           "Open the maker's token manager": '打开厂商的令牌管理器',
           'PJeOffice Pro settings': 'PJeOffice Pro 设置',
           'Install %1': '安装 %1',
           '%1 will be downloaded from %2 (%3).': '将从 %2 下载 %1（%3）。',
           'This connection is metered.': '此连接为按流量计费。',
           "%1's licence": '%1 的许可',
           "The maker's package carries no licence text.": '厂商的软件包没有附带许可文本。',
           'Accept and install': '接受并安装',
           'Do not install': '不安装',
           'Remove %1': '移除 %1',
           'The token stops working on this computer until its software is installed again.': '在重新安装其软件之前，令牌在这台电脑上将无法使用。'},
 'zh_TW': {"Nothing was downloaded: the server's certificate could not be verified (%1), so the connection was not trusted.": '沒有下載任何內容：無法驗證伺服器的憑證（%1），因此未信任該連線。',
 'Automatic uses %1 for the token %2.': '「自動」為權杖 %2 使用 %1。',
           "Automatic uses OpenSC for the card in %1, which the edition's table does not know.": '「自動」為 %1 中的卡片使用 OpenSC，本發行版的表格中沒有這張卡片。',
           'No token is connected: Automatic keeps %1, the library last used for a token.': '沒有連接權杖：「自動」繼續使用 %1，也就是上次用於權杖的程式庫。',
           'Automatic uses OpenSC: a smart card reader is connected.': '「自動」使用 OpenSC：已連接智慧卡讀卡機。',
           'Automatic uses SoftHSM: no reader or token is connected, and SoftHSM is installed.': '「自動」使用 SoftHSM：沒有連接讀卡機或權杖，且已安裝 SoftHSM。',
           'Nothing is used: no reader or token is connected, and SoftHSM is not installed.': '沒有使用任何程式庫：沒有連接讀卡機或權杖，也沒有安裝 SoftHSM。',
           'Nothing is used for the token %1: its library is not installed, and no other library is used in its place.': '權杖 %1 沒有使用任何程式庫：它的程式庫沒有安裝，也不會改用其他程式庫。',
           'Set by hand in /etc/default/pkcs11-daemon: %1. That setting wins; remove its PKCS11_LIB line to use the choices on this page.': '在 /etc/default/pkcs11-daemon '
                                                                                                                                            '中手動設定：%1。此設定優先；如要使用本頁的選擇，請刪除那裡的 PKCS11_LIB 一行。',
           'PKCS11_LIB in /etc/default/pkcs11-daemon names %1, which is not on this computer, so nothing is used.': '/etc/default/pkcs11-daemon 中的 PKCS11_LIB 指向 %1，但這部電腦上沒有它，因此沒有使用任何程式庫。',
           'Chosen on this page: %1.': '在本頁選擇：%1。',
           'The library chosen on this page, %1, is not on this computer any more, so nothing is used in its place.': '在本頁選擇的程式庫 %1 已不在這部電腦上，因此不會改用其他程式庫。',
           'The token %1 needs %2 by %3, which is not installed on this computer.': '權杖 %1 需要 %2（%3），但這部電腦沒有安裝。',
           '%1 offers it for Linux (%2, %3 MB, for %4): %5': '%1 提供 Linux 版本（%2，%3 MB，適用於 %4）：%5',
           'Its licence does not allow passing it on, so the edition cannot ship it or download it for you.': '它的授權不允許轉讓，因此本發行版無法隨附它，也無法替您下載。',
           "The edition does not ship or download makers' closed libraries.": '本發行版不隨附也不下載廠商的封閉程式庫。',
           'Once it is installed, the token is used by itself.': '安裝後，此權杖會自動使用。',
           'Slot %1, %2: no token': '插槽 %1，%2：沒有權杖',
           'Slot %1, %2: token “%3” by %4': '插槽 %1，%2：權杖「%3」（%4）',
           'Slot %1, %2: token not recognized by this library': '插槽 %1，%2：此程式庫無法辨識該權杖',
           'Slot %1, %2: %3': '插槽 %1，%2：%3',
           'Readers and tokens': '讀卡機與權杖',
           'The smart card service (pcscd) could not be read: %1': '無法讀取智慧卡服務（pcscd）：%1',
           'No smart card reader or token is connected.': '沒有連接智慧卡讀卡機或權杖。',
           'Reader:': '讀卡機：',
           '%1, a card answering %2': '%1，一張回應為 %2 的卡片',
           '%1, no card': '%1，沒有卡片',
           'Token:': '權杖：',
           '%1, used for ICP-Brasil certificates': '%1，用於 ICP-Brasil 憑證',
           'Library in use': '使用中的程式庫',
           'The token service (pkcs11-daemon) is not installed; the library reaches the programs that use p11-kit.': '權杖服務（pkcs11-daemon）沒有安裝；程式庫會提供給使用 p11-kit 的程式。',
           'The token service (pkcs11-daemon) is running with %1.': '權杖服務（pkcs11-daemon）正在以 %1 執行。',
           'The token service (pkcs11-daemon) is not running.': '權杖服務（pkcs11-daemon）沒有執行。',
           'p11-kit: %1 was changed by hand and is left as it is.': 'p11-kit：%1 已被手動修改，保持原樣。',
           'p11-kit: registered by this page in %1.': 'p11-kit：由本頁註冊於 %1。',
           'p11-kit: registered by its own package.': 'p11-kit：由其自身的套件註冊。',
           'Choose the library': '選擇程式庫',
           'Automatic, from the tokens and readers connected': '自動，依已連接的權杖與讀卡機',
           '%1, by %2 (%3)': '%1，%2 出品（%3）',
           'free': '自由',
           'closed': '封閉',
           'Another library file:': '其他程式庫檔案：',
           'Absolute path of a PKCS#11 library': 'PKCS#11 程式庫的絕對路徑',
           'Apply': '套用',
           'Applying asks for your own password and restarts the token service; no PIN is asked for here.': '套用時會詢問您自己的密碼並重新啟動權杖服務；此處不會詢問 PIN。',
           'Read back through the token service': '透過權杖服務讀回的結果',
           'Read back from the library': '從程式庫讀回的結果',
           'The slots could not be read: %1': '無法讀取插槽：%1',
           'Libraries on this computer': '這部電腦上的程式庫',
           '%1, by %2, registered with p11-kit': '%1，%2 出品，已在 p11-kit 中註冊',
           '%1, by %2': '%1，%2 出品',
           'not installed (package %1, by %2)': '未安裝（套件 %1，%2 出品）',
           'Look again': '重新檢查',
           '%1 could not be started.': '無法啟動 %1。',
           "The hardware layer's tool sparky-stereo-pkcs11 is not installed (sparky-stereo-hardware 0.1.48 or newer).": '未安裝硬體層的工具 sparky-stereo-pkcs11（sparky-stereo-hardware 0.1.48 或更新版本）。',
           'What is connected could not be read: %1': '無法讀取已連接的裝置：%1',
           'The change was not made: authentication was cancelled or refused.': '沒有變更：驗證已取消或遭拒。',
           'The change was not made: %1': '沒有變更：%1',
           "Its maker's software is installed from the Token software tab, in its current version; once it is installed, the token is used by itself.": '廠商的軟體在「權杖軟體」分頁以目前版本安裝；安裝後權杖會自動使用。',
           'This computer': '這台電腦',
           'Token software': '權杖軟體',
           'Install its software…': '安裝其軟體…',
           "Sparky CA's token software helper is missing: %1": '缺少 Sparky CA 的權杖軟體助手：%1',
           'Nothing was changed: authentication was cancelled or refused.': '沒有任何變更：驗證已取消或遭拒。',
           'Nothing was downloaded: this computer could not reach the address (%1). Check the connection and try again.': '沒有下載任何內容：這台電腦無法連到該位址（%1）。請檢查連線後再試一次。',
           "Nothing was installed: the file is no longer at the address the edition knows (answer %1). The maker or its distributor moved it; the edition's list of token software needs its new address.": '沒有安裝任何內容：檔案已不在本版本知道的位址（回應 '
                                                                                                                                                                                                            '%1）。廠商或其經銷商已移動它；本版本的權杖軟體清單需要新位址。',
           'Nothing was installed: the server refused the download (answer %1). Try again later.': '沒有安裝任何內容：伺服器拒絕了下載（回應 %1）。請稍後再試。',
           'Nothing was installed: the download was interrupted. Try again.': '沒有安裝任何內容：下載被中斷。請再試一次。',
           "Nothing was installed: the file at the address is not the one the edition checked (its size changed). It may be a newer release; the edition's list of token software needs to be reviewed for it.": '沒有安裝任何內容：該位址上的檔案不是本版本核對過的檔案（大小已變更）。可能是新版本；本版本的權杖軟體清單需要為它重新審核。',
           'Nothing was installed: the downloaded file does not match the one the edition checked (its SHA-256 differs), so it was deleted.': '沒有安裝任何內容：下載的檔案與本版本核對的不符（SHA-256 不同），已將其刪除。',
           "Nothing was installed: the maker's signature on the package does not verify, so it was deleted.": '沒有安裝任何內容：套件上的廠商簽章無法驗證，已將其刪除。',
           'The package has to be downloaded and checked again before it is installed.': '安裝前需要重新下載並核對套件。',
           "Nothing was installed: the maker's licence was not accepted.": '沒有安裝任何內容：未接受廠商的授權條款。',
           'Nothing was installed: this package needs 32-bit (i386) packages, which this computer does not take yet.': '沒有安裝任何內容：此套件需要 32 位元（i386）套件，而這台電腦尚未接受。',
           'The package manager could not install or remove the package: %1': '套件管理員無法安裝或移除該套件：%1',
           'The package was installed, but its library %1 is not where the maker puts it.': '套件已安裝，但其程式庫 %1 不在廠商放置的位置。',
           'That software is not installed.': '該軟體未安裝。',
           'The token software helper failed: %1': '權杖軟體助手失敗：%1',
           'Installed. The token is used by itself from now on.': '已安裝。今後權杖會自動使用。',
           'Removed.': '已移除。',
           '%1 MB': '%1 MB',
           "Installed: %1, the maker's current version.": '已安裝：%1，廠商的目前版本。',
           "Installed: %1. The maker's current version is %2.": '已安裝：%1。廠商的目前版本是 %2。',
           'Not installed.': '未安裝。',
           'from %1, its maker': '來自其廠商 %1',
           "from %1, the certificate authority that keeps the maker's last package": '來自保存廠商最後一個套件的憑證機構 %1',
           'from %1, a distributor of %2': '來自 %2 的經銷商 %1',
           '%1 %2 by %3 (%4), %5, a download of %6.': '%3 的 %1 %2（%4），%5，下載大小 %6。',
           "Its maker's package needs 32-bit (i386) libraries: installing it adds the i386 architecture to this computer and the packages apt names for it. Dexon's newest release, 2.0.8, has only a 32-bit library, which 64-bit programs cannot load.": '廠商的套件需要 '
                                                                                                                                                                                                                                                           '32 '
                                                                                                                                                                                                                                                           '位元（i386）程式庫：安裝它會為這台電腦加入 '
                                                                                                                                                                                                                                                           'i386 '
                                                                                                                                                                                                                                                           '架構以及 '
                                                                                                                                                                                                                                                           'apt '
                                                                                                                                                                                                                                                           '為其列出的套件。Dexon '
                                                                                                                                                                                                                                                           '的最新版本 '
                                                                                                                                                                                                                                                           '2.0.8 '
                                                                                                                                                                                                                                                           '只有 '
                                                                                                                                                                                                                                                           '32 '
                                                                                                                                                                                                                                                           '位元程式庫，64 '
                                                                                                                                                                                                                                                           '位元程式無法載入。',
           "Its maker's installer runs a smart card service of its own (pcscd_wd) beside the system's, and leaves two of its folders writable by every user.": '廠商的安裝程式會在系統的服務之外執行自己的智慧卡服務（pcscd_wd），並讓它的兩個資料夾對所有使用者可寫入。',
           'This package dates from 2015; whether it still opens the token on this system is known only with the token.': '此套件發布於 2015 年；它在此系統上能否開啟權杖，只有用權杖才能知道。',
           'Its licence is personal and cannot be passed on, and its copies may not be placed on a public server.': '其授權為個人授權，不可轉讓，副本不得放在公開伺服器上。',
           "Its licence does not let it be passed to third parties without the maker's written consent.": '其授權不允許未經廠商書面同意轉交給第三方。',
           "No licence text comes with the maker's package.": '廠商的套件沒有附帶授權文字。',
           "%1 hosts an older copy (%2, %3); the edition installs the maker's current one.": '%1 提供較舊的副本（%2，%3）；本版本安裝廠商的目前版本。',
           "Each token's own software, from its maker. Nothing is downloaded until you choose Install; the file is checked against the copy the edition reviewed before anything is installed, and the maker's licence is shown first.": '每個權杖自己的軟體，來自其廠商。在你選擇「安裝」之前不會下載任何內容；安裝前會將檔案與本版本審核過的副本核對，並先顯示廠商的授權。',
           'This connection is metered: each download below counts against it, with the size shown on its button.': '此連線為計量連線：下面每次下載都會計入，大小顯示在按鈕上。',
           '%1 (ICP-Brasil)': '%1（ICP-Brasil）',
           'Served by %1, which is installed: nothing else to install.': '由已安裝的 %1 支援：不需要再安裝其他內容。',
           'Served by %1 (package %2), which is not installed.': '由 %1（套件 %2）支援，但它未安裝。',
           "%1 can serve this token too, without the maker's software.": '%1 也能在沒有廠商軟體的情況下支援此權杖。',
           "Installing accepts %1's licence for it, shown before it is installed. %2": '安裝即表示接受 %1 對它的授權，授權會在安裝前顯示。%2',
           'Install (%1)': '安裝（%1）',
           'Update to %1 (%2)': '更新到 %1（%2）',
           'Remove': '移除',
           "Open the maker's token manager": '開啟廠商的權杖管理員',
           'PJeOffice Pro settings': 'PJeOffice Pro 設定',
           'Install %1': '安裝 %1',
           '%1 will be downloaded from %2 (%3).': '將從 %2 下載 %1（%3）。',
           'This connection is metered.': '此連線為計量連線。',
           "%1's licence": '%1 的授權',
           "The maker's package carries no licence text.": '廠商的套件沒有附帶授權文字。',
           'Accept and install': '接受並安裝',
           'Do not install': '不安裝',
           'Remove %1': '移除 %1',
           'The token stops working on this computer until its software is installed again.': '在重新安裝其軟體之前，權杖在這台電腦上將無法使用。'}}


def msgids():
    ids = []
    for f in SOURCES:
        text = open(os.path.join(ROOT, f), encoding='utf-8').read()
        for m in re.finditer(r'i18nd\("kcm_sparky_tokens",\s*"((?:[^"\\]|\\.)*)"', text):
            if m.group(1) not in ids:
                ids.append(m.group(1))
    return ids


def placeholders(text):
    return sorted(re.findall(r'%\d', text))


def quote(text):
    return '"' + text.replace('\\', '\\\\').replace('"', '\\"') + '"'


def write():
    ids = msgids()
    header = ('msgid ""\nmsgstr ""\n"Project-Id-Version: sparky-ca 2.0.8\\n"\n"Language: %s\\n"\n"MIME-Version: 1.0\\n"\n'
              '"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n'
              '"Last-Translator: Claude Opus 5.5 via Claude Code\\n"\n\n')
    with open(os.path.join(HERE, 'kcm_sparky_tokens.pot'), 'w', encoding='utf-8') as f:
        f.write(header % '')
        for m in ids:
            f.write('msgid %s\nmsgstr ""\n\n' % quote(m))
    bad = 0
    for lang, strings in sorted(T.items()):
        missing = [m for m in ids if m not in strings]
        if missing:
            print('%s: no translation for %d strings, first %r' % (lang, len(missing), missing[0]))
            bad += 1
            continue
        with open(os.path.join(HERE, lang + '.po'), 'w', encoding='utf-8') as f:
            f.write(header % lang)
            for m, t in ((m, strings[m]) for m in ids):
                if placeholders(m) != placeholders(t) or not t.strip():
                    print('%s: placeholders differ for %r' % (lang, m))
                    bad += 1
                f.write('msgid %s\nmsgstr %s\n\n' % (quote(m), quote(t)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(write() if sys.argv[1:] == ['write'] else 2)
