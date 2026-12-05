# Dokumenty zakupowe

*Dostępne od wersji 4.0.0*

Faktury zakupowe z KSeF są zapisywane jako **Rachunki dostawców** i **Korekty rachunków** z Sales Pack. Płatności, rozliczenia i salda dostawców działają od razu. Przed wersją 4.0.0 faktury zakupowe były zapisywane jako [Wydatki](./expenses.md). Po aktualizacji są automatycznie przenoszone do rachunków, zobacz [Przeniesienie wydatków do rachunków](#przeniesienie-wydatkow-do-rachunkow).

## :material-file-download: Jak zapisywane są dokumenty zakupowe

Każdy dokument pobrany z KSeF jest automatycznie przydzielany:

| Dokument w KSeF | Rekord w EspoCRM |
|---|---|
| Faktura (VAT, zaliczkowa, rozliczeniowa, uproszczona) | Rachunek dostawcy |
| Korekta zmniejszająca kwotę (zwrot, rabat) | Korekta rachunku |
| Korekta zwiększająca kwotę | Rachunek dostawcy |
| Korekta zerowa (np. zmiana adresu) | Rachunek dostawcy z kwotą zero |

Korekta rachunku jest powiązana z korygowanym rachunkiem (pole **Rachunek**). Rachunek utworzony z korekty zwiększającej kwotę jest powiązany z korygowanym rachunkiem polem **Korygowany rachunek**. Jeśli korekta przyjdzie przed korygowaną fakturą, powiązanie zostanie dodane zaraz po pobraniu faktury.

Każdy dokument otrzymuje:

- status **Wystawiony**,
- pozycje z kodami podatkowymi i VAT wyliczonym przez Sales Pack,
- dostawcę (zobacz [Dostawcy](#dostawcy)),
- oryginalny plik XML, numer KSeF i publiczny link do KSeF,
- numer faktury dostawcy w polach **Referencja** i **Numer faktury dostawcy**,
- rachunki bankowe dostawcy i kod QR do płatności,
- metodę płatności i termin płatności z faktury,
- opisową nazwę, np. `FA Podstawowa FS/2026/11/0815` albo `Korekta in minus KOR/12/2026 (do FS/2026/11/0815)`.

Wszystkie dane KSeF są widoczne w bocznym panelu **KSeF**. Przycisk **Podgląd KSeF** pokazuje dokument w takiej postaci, w jakiej jest zapisany w KSeF.

!!! info "Kontrola sum"
    Po imporcie sumy wyliczone przez Sales Pack są porównywane z sumami w pliku XML. Różnica (np. z powodu zaokrągleń po stronie dostawcy) jest zapisywana w logu. Źródłem prawnym zawsze jest plik XML.

## :material-cog: Konfiguracja

Otwórz profil KSeF i przejdź do zakładki **Przychodzące**:

- **Pobieraj faktury zakupowe z KSeF** – włącza automatyczne pobieranie dla tego profilu.
- **Pobieraj faktury zakupowe od** – najwcześniejsza data używana przy pierwszym pobraniu.
- **Twórz konta dla nowych dostawców** – gdy dostawca nie zostanie znaleziony, razem z Dostawcą tworzone jest Konto. Gdy opcja jest wyłączona, tworzony jest tylko Dostawca.
- **Przypisz faktury zakupowe do** i **Domyślny zespół** – przypisywane do każdego pobranego dokumentu.

## :material-sync: Jak działa pobieranie

Pobieranie jest przyrostowe. Każde uruchomienie zaczyna od momentu, w którym skończyło się poprzednie, według daty **przyjęcia faktury w KSeF** (nie daty wystawienia). Dzięki temu:

- faktury wystawione wcześniej, ale wysłane do KSeF później (np. w trybie offline), nie są pomijane,
- pominięte lub nieudane uruchomienie crona nie tworzy luk,
- jedna błędna faktura nie zatrzymuje pozostałych. Jest pomijana i zapisywana w logu, a właściciel dostaje powiadomienie z numerem KSeF i przyczyną.

Aby pobrać ręcznie, otwórz **Rachunki dostawców** i kliknij **Pobierz zbiorczo z KSeF**. Zakres dat w tym oknie dotyczy daty przyjęcia faktury w KSeF. Aby pobrać jeden dokument, użyj **Pobierz fakturę z KSeF** i podaj jej numer KSeF.

!!!warning "Uwaga!"
    Nie pobieraj ręcznie zbyt często, bo możesz przekroczyć limity KSeF i zostać czasowo zablokowany.

## :material-account-tie: Dostawcy

Dostawcy są dopasowywani po numerze NIP:

1. Wyszukiwane jest Konto z tym samym NIP-em i używany jest jego Dostawca.
2. Jeśli Konto nie ma jeszcze Dostawcy, Dostawca jest dla niego tworzony.
3. Jeśli Konto nie zostanie znalezione, tworzone jest nowe Konto (gdy włączono **Twórz konta dla nowych dostawców**) razem z Dostawcą.

## :material-content-duplicate: Ochrona przed duplikatami

Przy zapisie rachunku EspoCRM ostrzega, jeśli istnieje już rachunek z tą samą **Referencją** od dostawcy z tym samym NIP-em.

Jeśli faktura została wprowadzona ręcznie, a później przyjdzie z KSeF, duplikat nie powstanie. Integracja znajdzie rachunek po referencji (lub numerze faktury dostawcy) i NIP-ie dostawcy i uzupełni go o numer KSeF, plik XML, pozycje i rachunki bankowe. Nazwa, osoba przypisana, zespoły i dostawca pozostają bez zmian. Anulowane rachunki i rachunki, które mają już numer KSeF, nie są uzupełniane.

## :material-form-textbox: Nazwa i numer

W Sales Pack **Nazwa** rachunku dostawcy jest zawsze równa jego **Numerowi** i nie można jej edytować. To rozszerzenie zmienia oba ustawienia:

- **Nazwa** jest edytowalna i nie jest już synchronizowana z **Numerem**. Dotyczy to rachunków, korekt rachunków i ich pozycji.
- Dokumenty pobrane z KSeF dostają opisową nazwę (rodzaj dokumentu, numer faktury dostawcy, a w korektach numery korygowanych faktur).
- Gdy zostawisz pustą **Nazwę**, zostanie uzupełniona **Referencją**, a gdy jej brak – **Numerem**.

Skutki:

- **Numer** (np. `B-00042`) nadal jest nadawany przez Sales Pack i pozostaje wewnętrznym numerem w rejestrze.
- Zmiana **Numeru** nie zmienia już **Nazwy**. Istniejące rachunki zachowują obecne nazwy.
- Listy, wyszukiwarka i powiązania pokazują nazwę, więc do wyszukiwania po numerze używaj kolumny lub filtra **Numer**.

Nie musisz zmieniać tych pól w Menedżerze encji. Jeśli zrobiłeś to przed instalacją wersji 4.0.0, ustawienia są takie same i nie trzeba niczego cofać.

## :material-tag: Rodzaje kosztów

Rachunki dostawców mają pole **Rodzaj kosztu**: Faktura, Paragon, Podatki, ZUS, Inne. Dokumenty pobrane z KSeF dostają rodzaj **Faktura**. Pozostałych rodzajów używaj dla dokumentów, które nie są fakturami, np. podatków czy składek ZUS:

1. Utwórz dostawcę, np. „Zakład Ubezpieczeń Społecznych” albo „Urząd Skarbowy”.
2. Utwórz rachunek dostawcy z numerem deklaracji jako **Referencja** (np. `DRA 10/2026`) i wybierz rodzaj kosztu.
3. Użyj kodu podatkowego „poza VAT”, aby dokument nie wpływał na rozliczenie VAT.
4. Opłać go jak każdy inny rachunek.

## :material-cash-check: Płatności i rozliczenia

Rachunki dostawców opłacasz płatnością wychodzącą rozliczoną z rachunkiem. Gdy rozliczenia pokryją całą kwotę, status zmienia się automatycznie:

| Dokument | W pełni rozliczony | Usunięte rozliczenie |
|---|---|---|
| Rachunek dostawcy | Opłacony | z powrotem Wystawiony |
| Korekta rachunku | Rozliczona | z powrotem Wystawiona |

Automatycznie zmieniane są tylko dokumenty ze statusem **Wystawiony**. Wersje robocze i anulowane dokumenty pozostają bez zmian.

Korektę rachunku rozliczasz na jeden z dwóch sposobów:

- **rachunek nie jest jeszcze opłacony** – rozlicz korektę z rachunkiem, a potem zapłać pozostałą kwotę,
- **rachunek został już opłacony** – zarejestruj zwrot od dostawcy jako płatność przychodzącą i rozlicz go z korektą.

Pole **Data zapłaty** w panelu KSeF przechowuje datę zapłaty przeniesioną z wydatków. Dla nowych rachunków używaj płatności i rozliczeń.

## :material-file-question: Faktury pro forma

Pro forma nie jest fakturą i nie trafia do KSeF, więc nie wprowadzaj jej jako rachunku dostawcy:

- **otrzymana pro forma** – utwórz Zamówienie zakupu i dołącz PDF pro formy. Zarejestruj płatność do dostawcy bez rozliczenia, a rozlicz ją, gdy z KSeF przyjdzie właściwa faktura.
- **wystawiona pro forma** – użyj Oferty lub Zamówienia z szablonem PDF pro formy. Po otrzymaniu płatności wystaw fakturę zaliczkową lub końcową i rozlicz z nią płatność.

## :material-swap-horizontal: Przeniesienie wydatków do rachunków

Po instalacji wersji 4.0.0 wszystkie istniejące Wydatki są przenoszone do rachunków i korekt rachunków przez zadanie w tle **KSeF: move expenses to supplier bills**. Zadanie uruchamia się raz, działa partiami i wymaga działającego crona. Wydatki nie są usuwane. Pozostają do wglądu i wskazują nowy dokument w polu **Przeniesiono do**.

| Wydatek | Wynik |
|---|---|
| Pobrany z KSeF (z plikiem XML) | Plik XML jest importowany ponownie, tak jak nowy dokument z KSeF. |
| Wprowadzony ręcznie | Z pozycji wydatku tworzony jest rachunek dostawcy (lub korekta rachunku przy ujemnej kwocie). Gdy wydatek nie ma pozycji, tworzona jest jedna pozycja z kwotą wydatku. |

Z wydatku kopiowane są: osoba przypisana, zespoły, opis, termin płatności, data zapłaty, plik (jako **Oryginalny dokument**) i załączniki. Typ wydatku staje się rodzajem kosztu (Zamówienie → Inne, Korekta → Faktura).

| Status wydatku | Status rachunku |
|---|---|
| Szkic, Oczekuje, Weryfikacja | Wersja robocza (tylko wydatki ręczne, dokumenty z KSeF pozostają Wystawione) |
| Zatwierdzono, Zaksięgowano | Wystawiony |
| Opłacono | Opłacony (Rozliczona dla korekt rachunków) |
| Odrzucono, Anulowano | Anulowany |

!!! warning "Opłacone wydatki"
    Wydatki nie miały płatności, więc rachunek przeniesiony ze statusem **Opłacony** nie ma rozliczeń. Jeśli potrzebujesz poprawnych sald dostawców, zarejestruj płatności i rozlicz je z rachunkami.

Gdy wydatku nie da się przenieść, zostaje oznaczony polem **Błąd przeniesienia do rachunków**, a przyczyna trafia do logu. Popraw wydatek i uruchom [`migrate-expenses-to-bills`](./console-commands.md#migrate-expenses-to-bills). Polecenie ponawia nieudane wydatki i przenosi pozostałe. Ponowne uruchomienie jest bezpieczne: przeniesione wydatki są pomijane.

## Powiązane artykuły

* [Korekty w KSeF](./credit-notes.md)
* [Wydatki](./expenses.md)
* [Dashlety finansowe](./finance-dashlets.md)
