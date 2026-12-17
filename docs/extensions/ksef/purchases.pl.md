# Dokumenty zakupowe

*Dostępne od wersji 4.0.0*

Faktury zakupowe z KSeF są zapisywane jako **Wydatki** i **Korekty wydatków** z Sales Pack. Płatności, rozliczenia i salda dostawców działają od razu. Przed wersją 4.0.0 faktury zakupowe były zapisywane w starej encji [Wydatki (archiwum)](./expenses.md). Po aktualizacji są automatycznie przenoszone do nowych wydatków, zobacz [Przeniesienie starych wydatków](#przeniesienie-starych-wydatkow).

## :material-file-download: Jak zapisywane są dokumenty zakupowe

Każdy dokument pobrany z KSeF jest automatycznie przydzielany:

| Dokument w KSeF | Rekord w EspoCRM |
|---|---|
| Faktura (VAT, zaliczkowa, rozliczeniowa, uproszczona) | Wydatek |
| Korekta zmniejszająca kwotę (zwrot, rabat) | Korekta wydatku |
| Korekta zwiększająca kwotę | Wydatek |
| Korekta zerowa (np. zmiana adresu) | Wydatek z kwotą zero |

Korekta wydatku jest powiązana z korygowanym wydatkiem (pole **Wydatek**). Wydatek utworzony z korekty zwiększającej kwotę jest powiązany z korygowanym wydatkiem polem **Korygowany wydatek**. Jeśli korekta przyjdzie przed korygowaną fakturą, powiązanie zostanie dodane zaraz po pobraniu faktury.

Każdy dokument otrzymuje:

- status **Wystawiony**,
- pozycje z kodami podatkowymi i VAT wyliczonym przez Sales Pack,
- dostawcę (zobacz [Dostawcy](#dostawcy)),
- oryginalny plik XML, numer KSeF i publiczny link do KSeF,
- numer faktury dostawcy w polach **Referencja** i **Numer faktury dostawcy**,
- rachunki bankowe dostawcy i kod QR do płatności,
- metodę płatności i termin płatności z faktury,
- opisową nazwę, np. `FA Podstawowa FS/2026/11/0815` albo `Korekta in minus KOR/12/2026 (do FS/2026/11/0815)`.

Najważniejsze dane KSeF są w bocznym panelu **KSeF**. Dane płatności są w panelu **Płatność i dostawca**, a dane korekty w panelu **Korekta KSeF**, który pojawia się tylko przy korektach. Przycisk **Podgląd KSeF** pokazuje dokument w takiej postaci, w jakiej jest zapisany w KSeF.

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

Aby pobrać ręcznie, otwórz **Wydatki** i kliknij **Pobierz zbiorczo z KSeF**. Zakres dat w tym oknie dotyczy daty przyjęcia faktury w KSeF. Aby pobrać jeden dokument, użyj **Pobierz fakturę z KSeF** i podaj jej numer KSeF.

!!!warning "Uwaga!"
    Nie pobieraj ręcznie zbyt często, bo możesz przekroczyć limity KSeF i zostać czasowo zablokowany.

## :material-account-tie: Dostawcy

Dostawcy są dopasowywani po numerze NIP:

1. Wyszukiwane jest Konto z tym samym NIP-em i używany jest jego Dostawca.
2. Jeśli Konto nie ma jeszcze Dostawcy, Dostawca jest dla niego tworzony.
3. Jeśli Konto nie zostanie znalezione, tworzone jest nowe Konto (gdy włączono **Twórz konta dla nowych dostawców**) razem z Dostawcą.

## :material-content-duplicate: Ochrona przed duplikatami

Przy zapisie wydatku EspoCRM ostrzega, jeśli istnieje już wydatek z tą samą **Referencją** od dostawcy z tym samym NIP-em.

Jeśli faktura została wprowadzona ręcznie, a później przyjdzie z KSeF, duplikat nie powstanie. Integracja znajdzie wydatek po referencji (lub numerze faktury dostawcy) i NIP-ie dostawcy i uzupełni go o numer KSeF, plik XML, pozycje i rachunki bankowe. Nazwa, osoba przypisana, zespoły i dostawca pozostają bez zmian. Anulowane wydatki i wydatki, które mają już numer KSeF, nie są uzupełniane.

## :material-form-textbox: Nazwa i numer

W Sales Pack **Nazwa** rachunku dostawcy (wydatku) jest zawsze równa jego **Numerowi** i nie można jej edytować. To rozszerzenie zmienia oba ustawienia:

- **Nazwa** jest edytowalna i nie jest już synchronizowana z **Numerem**. Dotyczy to wydatków, korekt wydatków i ich pozycji.
- Dokumenty pobrane z KSeF dostają opisową nazwę (rodzaj dokumentu, numer faktury dostawcy, a w korektach numery korygowanych faktur).
- Gdy zostawisz pustą **Nazwę**, zostanie uzupełniona **Referencją**, a gdy jej brak – **Numerem**.

Skutki:

- **Numer** (np. `B-00042`) nadal jest nadawany przez Sales Pack i pozostaje wewnętrznym numerem w rejestrze.
- Zmiana **Numeru** nie zmienia już **Nazwy**. Istniejące wydatki zachowują obecne nazwy.
- Listy, wyszukiwarka i powiązania pokazują nazwę, więc do wyszukiwania po numerze używaj kolumny lub filtra **Numer**.

Nie musisz zmieniać tych pól w Menedżerze encji. Jeśli zrobiłeś to przed instalacją wersji 4.0.0, ustawienia są takie same i nie trzeba niczego cofać.

## :material-tag: Rodzaje kosztów

Wydatki mają pole **Rodzaj kosztu**: Faktura, Paragon, Podatki, ZUS, Inne. Dokumenty pobrane z KSeF dostają rodzaj **Faktura**. Pozostałych rodzajów używaj dla dokumentów, które nie są fakturami, np. podatków czy składek ZUS:

1. Utwórz dostawcę, np. „Zakład Ubezpieczeń Społecznych” albo „Urząd Skarbowy”.
2. Utwórz wydatek z numerem deklaracji jako **Referencja** (np. `DRA 10/2026`) i wybierz rodzaj kosztu.
3. Użyj kodu podatkowego „poza VAT”, aby dokument nie wpływał na rozliczenie VAT.
4. Opłać go jak każdy inny wydatek.

Wydatki z rodzajem kosztu **Podatki** albo **ZUS** są pokazywane osobno od kosztów operacyjnych w [dashletach finansowych](./finance-dashlets.md#zus-i-podatki), więc widać wynik przed podatkami i ZUS oraz po nich.

## :material-cash-check: Płatności i rozliczenia

Wydatki opłacasz płatnością wychodzącą rozliczoną z wydatkiem. Gdy rozliczenia pokryją całą kwotę, status zmienia się automatycznie:

| Dokument | W pełni rozliczony | Usunięte rozliczenie |
|---|---|---|
| Wydatek | Opłacony | z powrotem Wystawiony |
| Korekta wydatku | Rozliczona | z powrotem Wystawiona |

Automatycznie zmieniane są tylko dokumenty ze statusem **Wystawiony**. Wersje robocze i anulowane dokumenty pozostają bez zmian.

Korektę wydatku rozliczasz na jeden z dwóch sposobów:

- **wydatek nie jest jeszcze opłacony** – rozlicz korektę z wydatkiem, a potem zapłać pozostałą kwotę,
- **wydatek został już opłacony** – zarejestruj zwrot od dostawcy jako płatność przychodzącą i rozlicz go z korektą.

Pole **Data zapłaty** w panelu KSeF jest uzupełniane automatycznie dzisiejszą datą, gdy wydatek zostanie w całości opłacony. Data wpisana ręcznie nie jest nadpisywana i zostaje także wtedy, gdy później usuniesz płatność. Wydatki przeniesione ze starych wydatków zachowują ich datę zapłaty.

## :material-bank-transfer: Numer KSeF w tytule przelewu

Od 1 stycznia 2027 r. przy zapłacie za fakturę wystawioną w KSeF między czynnymi podatnikami VAT trzeba podać w tytule przelewu jej numer KSeF. Przy zapłacie za kilka faktur jednym przelewem podaje się **identyfikator zbiorczy** wygenerowany w KSeF.

### Jedna faktura

Otwórz wydatek i kliknij **Tytuł przelewu**. Okno pokazuje numer KSeF i gotowy tytuł przelewu, każdy z przyciskiem kopiowania. Gdy faktura jest oznaczona do zapłaty w mechanizmie podzielonej płatności (pole **Podzielona płatność (MPP)**), okno pokazuje też gotowy komunikat przelewu MPP z kwotą VAT, NIP-em dostawcy i numerem KSeF.

### Szablony tytułów

Tytuły przelewów ustawiasz w profilu KSeF, w sekcji **Tytuły przelewów**:

| Szablon | Kiedy jest używany | Domyślnie |
|---|---|---|
| Tytuł przelewu – faktura | wydatek ma numer KSeF albo numer faktury (rodzaj kosztu Faktura) | `Rozliczenie faktury {invoiceNumber}[ - nr KSeF: {ksefNumber}][ - płatność {paymentNumber}]` |
| Tytuł przelewu – inne dokumenty | pozostałe wydatki, np. ZUS, podatki, paragony | `{name}[ {number}][ - płatność {paymentNumber}]` |
| Tytuł przelewu – kilka faktur | płatność za kilka faktur z identyfikatorem zbiorczym | `Rozliczenie faktur, IZ KSeF: {collectiveIdentifier}[ - płatność {paymentNumber}]` |

Dostępne zmienne: `{ksefNumber}` (numer KSeF), `{invoiceNumber}` (numer faktury dostawcy), `{number}` (wewnętrzny numer wydatku), `{paymentNumber}` (numer płatności – wypełniany, gdy tytuł tworzysz z płatności albo gdy wydatek jest rozliczony z dokładnie jedną płatnością), `{name}` (nazwa), `{supplier}` (dostawca), `{date}`, `{dueDate}`, `{amount}`. W szablonie dla kilku faktur: `{collectiveIdentifier}`, `{paymentNumber}`, `{supplier}`, `{count}`, `{invoiceNumbers}`, `{amount}`.

Tekst w nawiasach kwadratowych `[...]` jest pomijany, gdy zmienna w środku jest pusta. Dzięki temu jeden szablon działa dla faktur z numerem KSeF i bez niego. Numer KSeF i identyfikator zbiorczy są zawsze dodawane do tytułu, nawet jeśli szablon ich nie zawiera, a tytuł jest skracany do 140 znaków bez obcinania tych numerów.

### Kilka faktur jednym przelewem

Identyfikator zbiorczy obejmuje co najmniej dwie faktury od tego samego dostawcy. Możesz go wygenerować na dwa sposoby:

- **z listy wydatków** – zaznacz wydatki i wybierz z menu akcji **Zapłać jednym przelewem**. W oknie wybierz:
    - **Utwórz płatność i tytuł przelewu** – tworzy jedną płatność wychodzącą (z wybraną datą i metodą płatności) rozliczoną z zaznaczonymi wydatkami, które stają się **Opłacone**. Gdy wszystkie wydatki mają numer KSeF, tworzony jest też identyfikator zbiorczy, a do tytułu trafia numer płatności.
    - **Tylko identyfikator zbiorczy KSeF** – tworzy tylko identyfikator w KSeF; płatność zarejestrujesz później.
  Nic nie trafia do KSeF przed potwierdzeniem,
- **z płatności** – utwórz płatność wychodzącą, rozlicz ją z wydatkami i kliknij **Tytuł przelewu** na płatności. Przy jednym rozliczonym wydatku dostaniesz jego numer KSeF, przy kilku – identyfikator zbiorczy. Przed utworzeniem identyfikatora w KSeF zobaczysz potwierdzenie. Kolejne kliknięcie dla tych samych wydatków od razu pokazuje ten sam identyfikator, bez pytania.

Wszystkie wydatki muszą pochodzić od jednego dostawcy i mieć tę samą walutę. Do identyfikatora zbiorczego potrzebny jest też numer KSeF i jeden profil KSeF; płatność można utworzyć tylko dla wystawionych wydatków z kwotą do zapłaty. Dla wydatków w obcej walucie płatność jest tworzona bez rozliczeń – otwórz ją i rozlicz z wydatkami, żeby Sales Pack wyliczył różnice kursowe. Szkice, odrzucone i anulowane wydatki są odrzucane z błędem.

Wygenerowane identyfikatory są zapisywane w **Identyfikatory zbiorcze KSeF** razem z dostawcą, kwotą i listą wydatków, a na każdym wydatku widać panel z jego identyfikatorami.

!!! note "Uprawnienia"
    Aby korzystać z **Zapłać jednym przelewem**, rola użytkownika potrzebuje:

    * **Płatności** – tworzenie,
    * **Wydatki** (i **Korekty wydatków**) – odczyt i edycja,
    * **Identyfikatory zbiorcze KSeF** – tworzenie i odczyt. To uprawnienie jest potrzebne zawsze, gdy płacisz więcej niż jeden wydatek naraz, także gdy wydatki nie mają numeru KSeF (np. podatki albo ZUS).

## :material-cancel: Odrzucanie wydatku lub korekty

Gdy faktury nie należy płacić (np. wystawiona omyłkowo, duplikat albo sporna), ustaw jej status **Odrzucony**:

- na wydatku: **⋯ → Odrzuć**,
- na liście: zaznacz wydatki i wybierz **Odrzuć** z menu akcji albo użyj **Odrzuć** w menu wiersza.

Korekty wydatków odrzucasz tak samo. Odrzucić można tylko szkic albo wystawiony dokument bez rozliczeń. Odrzucone wydatki nie są liczone w dashletach finansowych, paczce dokumentów, tytułach przelewów ani w filtrze **Otwarte**; zobaczysz je w filtrze **Odrzucone**. **⋯ → Przywróć** przywraca status **Wystawiony** (albo **Wersja robocza**, gdy wydatek nie ma numeru KSeF).

## :material-file-question: Faktury pro forma

Pro forma nie jest fakturą i nie trafia do KSeF, więc nie wprowadzaj jej jako wydatku:

- **otrzymana pro forma** – utwórz Zamówienie zakupu i dołącz PDF pro formy. Zarejestruj płatność do dostawcy bez rozliczenia, a rozlicz ją, gdy z KSeF przyjdzie właściwa faktura.
- **wystawiona pro forma** – użyj Oferty lub Zamówienia z szablonem PDF pro formy. Po otrzymaniu płatności wystaw fakturę zaliczkową lub końcową i rozlicz z nią płatność.

## :material-swap-horizontal: Przeniesienie starych wydatków

Po instalacji wersji 4.0.0 wszystkie stare wydatki (encja **Wydatki (archiwum)**) są przenoszone do wydatków i korekt wydatków przez zadanie w tle **KSeF: move expenses to supplier bills**. Zadanie dzieli stare wydatki na paczki po 10 i przenosi każdą paczkę w osobnym zadaniu w tle, żeby przy dużych bazach migracji nie zabrakło pamięci. Wymaga działającego crona (albo demona). Wydatki nie są usuwane. Pozostają do wglądu i wskazują nowy dokument w polu **Przeniesiono do**.

| Wydatek | Wynik |
|---|---|
| Pobrany z KSeF (z plikiem XML) | Plik XML jest importowany ponownie, tak jak nowy dokument z KSeF. |
| Wprowadzony ręcznie | Z pozycji starego wydatku tworzony jest nowy wydatek (lub korekta wydatku przy ujemnej kwocie). Gdy wydatek nie ma pozycji, tworzona jest jedna pozycja z kwotą wydatku. |

Numer faktury dostawcy ze starego wydatku trafia do pola **Referencja**. Gdy stary wydatek ma wewnętrzny numer (**ID wydatku**), staje się on **Numerem** nowego wydatku; w przeciwnym razie Sales Pack nadaje kolejny numer. Z wydatku kopiowane są: osoba przypisana, zespoły, opis, termin płatności, data zapłaty, plik (jako **Oryginalny dokument**) i załączniki. Typ wydatku staje się rodzajem kosztu (Zamówienie → Inne, Korekta → Faktura).

| Status starego wydatku | Status nowego wydatku |
|---|---|
| Szkic, Oczekuje, Weryfikacja | Wersja robocza (tylko wydatki ręczne, dokumenty z KSeF pozostają Wystawione) |
| Zatwierdzono, Zaksięgowano | Wystawiony |
| Opłacono | Opłacony (Rozliczona dla korekt wydatków) |
| Odrzucono | Odrzucony |
| Anulowano | Anulowany |

!!! warning "Opłacone wydatki"
    Wydatki nie miały płatności, więc wydatek przeniesiony ze statusem **Opłacony** nie ma rozliczeń. Jeśli potrzebujesz poprawnych sald dostawców, zarejestruj płatności i rozlicz je z wydatkami.

Gdy wydatku nie da się przenieść, zostaje oznaczony polem **Błąd przeniesienia do nowych wydatków**, a przyczyna trafia do logu. Popraw wydatek i uruchom [`migrate-expenses-to-bills`](./console-commands.md#migrate-expenses-to-bills). Polecenie ponawia nieudane wydatki i przenosi pozostałe. Ponowne uruchomienie jest bezpieczne: przeniesione wydatki są pomijane. Jeśli usuniesz wydatek lub korektę utworzone przez migrację, polecenie przeniesie stary wydatek ponownie. Na końcu polecenie (i zadanie w tle) przelicza też ręczne wydatki, których kwota po przeniesieniu różni się od starego wydatku (pozycje są tworzone ponownie z właściwą stawką VAT, tylko gdy dokument nie ma rozliczeń), i synchronizuje statusy: nowy wydatek lub korekta, która ma jeszcze status **Wersja robocza** albo **Wystawiony**, dostaje status wynikający ze starego wydatku, np. **Opłacony** albo **Odrzucony**.

## :material-link-variant: Powiązane artykuły

* [Korekty w KSeF](./credit-notes.md)
* [Wydatki (archiwum)](./expenses.md)
* [Dashlety finansowe](./finance-dashlets.md)
