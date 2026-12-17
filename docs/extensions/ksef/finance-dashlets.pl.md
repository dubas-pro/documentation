# :material-chart-box: Dashlety finansowe

Dubas KSeF dodaje dashlety, które pokazują finanse firmy na pulpicie EspoCRM. Dodaj je przyciskiem **+** na pulpicie i dostosuj każdy w jego **Opcjach**.

| Dashlet | Co pokazuje |
|---|---|
| [Finanse – podsumowanie](#finanse-podsumowanie) | Przychody, koszty, wynik i VAT za okres |
| [Przychody i koszty](#przychody-i-koszty) | Przychody i koszty miesiąc po miesiącu |
| [Należności i zobowiązania](#naleznosci-i-zobowiazania) | Ile są Ci winni klienci i ile Ty jesteś winien |
| [Trendy rok do roku](#trendy-rok-do-roku) | Ten rok na tle poprzednich lat, z prognozą |
| [Prognoza przepływów](#prognoza-przepywow) | Wpływy i wydatki w najbliższych tygodniach |
| [Wiekowanie należności i zobowiązań](#wiekowanie-naleznosci-i-zobowiazan) | Kwoty po terminie według tego, jak bardzo są spóźnione |
| [VAT miesięcznie](#vat-miesiecznie) | VAT należny i naliczony w każdym miesiącu |
| [Najwięksi kontrahenci](#najwieksi-kontrahenci) | Najwięksi klienci albo dostawcy |
| [Struktura kosztów](#struktura-kosztow) | Na co idą pieniądze |
| [Tempo płatności](#tempo-patnosci) | Jak szybko płacą Tobie i jak szybko płacisz Ty |
| [Stan KSeF](#stan-ksef) | Dokumenty niewysłane do KSeF, błędy i profile |

Wszystkie kwoty są pokazywane w walucie bazowej EspoCRM. Dokumenty w innych walutach są przeliczane po kursie zapisanym na dokumencie (kursie KSeF), a gdy dokument go nie ma – po kursie z ustawień walut EspoCRM. Każdy użytkownik widzi tylko dokumenty, do których ma dostęp.

## :material-bank: ZUS i podatki

*Dostępność: od wersji 4.0.0*

Podatki i składki ZUS to nie są zwykłe koszty działalności, dlatego dashlety pokazują je osobno. Wydatek jest liczony jako:

* **Podatki** – gdy jego **Rodzaj kosztu** to *Podatki*,
* **ZUS** – gdy jego **Rodzaj kosztu** to *ZUS*,
* **Koszty operacyjne** – wszystko pozostałe.

Jak wprowadzać płatności podatków i ZUS, opisuje sekcja [Rodzaje kosztów](./purchases.md#rodzaje-kosztow).

Dashlety **Finanse – podsumowanie**, **Przychody i koszty**, **Należności i zobowiązania** i **Trendy rok do roku** mają opcję **ZUS i podatki**:

| Opcja | Co widzisz |
|---|---|
| Osobno, wynik przed i po (domyślnie) | Koszty operacyjne, podatki i ZUS jako osobne kwoty oraz dwa wyniki: **przed** podatkami i ZUS oraz to, co **zostaje po** nich. |
| W kosztach, z rozbiciem | Podatki i ZUS są wliczone w koszty i wypisane pod nimi, żeby było widać, ile wynoszą. |
| W kosztach | Podatki i ZUS są wliczone w koszty, bez rozbicia. |
| Pomiń | Widać tylko koszty operacyjne. |

Domyślnie podatki i ZUS są pokazywane nawet z kwotą 0, żeby podział był zawsze widoczny. Wyłącz **Pokazuj ZUS i podatki także z kwotą 0**, jeśli chcesz je ukryć w okresach bez takich dokumentów.

## :material-view-dashboard: Finanse – podsumowanie

Kafelki z najważniejszymi danymi za wybrany okres:

* **Przychody** – faktury i noty obciążeniowe pomniejszone o faktury korygujące,
* **Koszty** – wydatki pomniejszone o korekty wydatków,
* **Podatki** i **ZUS** – zależnie od opcji [ZUS i podatki](#zus-i-podatki),
* **Wynik** – przychody minus koszty, z marżą (przy domyślnej opcji: wynik przed i po podatkach i ZUS),
* **VAT do zapłaty** albo **Nadwyżka VAT** – VAT należny minus VAT naliczony.

Każdy kafelek pokazuje zmianę względem poprzedniego okresu o tej samej długości, np. bieżący kwartał względem poprzedniego.

| Opcja | Opis |
|---|---|
| Okres | Bieżący lub poprzedni miesiąc, kwartał, rok, ostatnie 12 miesięcy albo własny zakres dat. |
| Pokaż | Przychody i koszty, tylko przychody albo tylko koszty. |
| Kwoty | Netto albo brutto. |
| Pokaż VAT | Pokazuje lub ukrywa kafelek VAT. |
| Profil KSeF | Ogranicza dane do jednej firmy. Pozostaw puste, aby uwzględnić wszystkie firmy, także dokumenty bez profilu KSeF. |
| Tylko dokumenty zarejestrowane w KSeF | Liczy tylko faktury i korekty zarejestrowane w KSeF. Wydatki są liczone zawsze. |
| ZUS i podatki | Zobacz [ZUS i podatki](#zus-i-podatki). |
| Pokazuj ZUS i podatki także z kwotą 0 | Pokazuje podatki i ZUS nawet wtedy, gdy w okresie ich nie ma. |

!!! note
    Kafelek VAT to szacunek na podstawie dokumentów w EspoCRM. Nie zastępuje deklaracji VAT.

## :material-chart-bar: Przychody i koszty

Miesięczny wykres przychodów i kosztów (obszarowy lub słupkowy) za ostatnie 3, 6, 12 lub 24 miesiące, z sumami i wynikiem za cały zakres pod wykresem. Najedź na miesiąc, aby zobaczyć dokładne kwoty, także podatki, ZUS i oba wyniki.

Na wykresie słupkowym podatki i ZUS są dokładane na koszty operacyjne we własnych kolorach, więc wysokość słupka to nadal całe koszty. Opcja **ZUS i podatki** działa tak samo jak w [podsumowaniu](#zus-i-podatki).

Etykiety nad wykresem obszarowym pokazują najwyższy miesiąc każdej serii. Gdy dwie etykiety by się nachodziły, niższa jest przesuwana pod swój punkt.

## :material-cash-clock: Należności i zobowiązania

Otwarte kwoty po obu stronach:

* **Należności** – wystawione faktury, które nie są w pełni opłacone, na podstawie kwoty do zapłaty z płatności Sales Pack,
* **Zobowiązania** – wystawione wydatki bez statusu **Opłacony**.

Zobowiązania z tytułu podatków i ZUS są oznaczone etykietą na liście, a ich sumy widać pod sumą zobowiązań. Zależnie od opcji **ZUS i podatki** można je też pokazać osobno albo pominąć.

Dla każdej strony widać łączną otwartą kwotę, kwotę po terminie i listę dokumentów najdłużej po terminie z odnośnikiem do każdego z nich. Liczbę dokumentów na liście ustawisz w opcjach – wartość 0 pokazuje tylko sumy.

Opcja **Pokazywane dokumenty** decyduje, co trafia na listę: **Nieopłacone** (domyślnie, najdłużej po terminie na górze), **Tylko przeterminowane** albo **Wszystkie, także opłacone** (najpierw nieopłacone, potem opłacone z oznaczeniem). Sumy zawsze pokazują kwoty nieopłacone i przeterminowane.

## :material-chart-timeline-variant: Trendy rok do roku

Porównuje te same miesiące w 2–5 latach i prognozuje resztę bieżącego roku. W opcji **Miara** wybierz przychody, koszty operacyjne, podatki, ZUS, wynik przed podatkami i ZUS albo to, co zostaje po nich:

* **Od początku roku** – zamknięte miesiące tego roku w porównaniu z tymi samymi miesiącami zeszłego roku,
* **Prognoza** – cały rok: zamknięte miesiące plus prognoza na pozostałe,
* **Średnio na miesiąc** i tempo w porównaniu z zeszłym rokiem,
* **Najlepszy miesiąc** tego roku.

Bieżący rok to gruba linia, wcześniejsze lata są cieńsze, a prognoza jest przerywana. Najedź na miesiąc, aby porównać lata i zobaczyć zmianę rok do roku.

!!! info "Jak liczona jest prognoza"
    Każdy pozostały miesiąc = średnia z tego samego miesiąca w poprzednich latach × tegoroczne tempo (od początku roku w porównaniu z tymi samymi miesiącami zeszłego roku, w granicach 50–200%). Bez wcześniejszych lat brana jest średnia z ostatnich 3 miesięcy. Bieżący miesiąc nigdy nie jest prognozowany poniżej tego, co już zaksięgowano. To szacunek do planowania, nie wynik księgowy.

## :material-cash-fast: Prognoza przepływów

*Dostępność: od wersji 4.0.0*

Pokazuje, ile powinno wpłynąć i ile trzeba będzie zapłacić w najbliższych 4, 8, 12 lub 26 tygodniach, na podstawie terminów płatności nieopłaconych faktur i wydatków. Tygodnie zaczynają się w poniedziałek. Dla każdego tygodnia widać wpływy od klientów i wydatki do dostawców, a nad wykresem sumy za cały zakres.

| Opcja | Opis |
|---|---|
| Liczba tygodni | Ile tygodni pokazać. |
| Kwoty po terminie | Co zrobić z kwotami, których termin już minął: pokazać w osobnej kolumnie (domyślnie), doliczyć do bieżącego tygodnia albo pominąć. |
| Saldo początkowe | Stan konta na dziś. Gdy go wpiszesz, linia pokazuje przewidywany stan konta tydzień po tygodniu, więc z wyprzedzeniem widać, kiedy może zabraknąć pieniędzy. |

Kliknij tydzień, aby zobaczyć dokumenty z terminem płatności w tym tygodniu.

!!! note
    Prognoza zna tylko dokumenty z EspoCRM. Wynagrodzenia, raty kredytów i inne płatności, których nie ma jako wydatków, nie są uwzględniane.

## :material-timer-sand: Wiekowanie należności i zobowiązań

*Dostępność: od wersji 4.0.0*

Nieopłacone kwoty pogrupowane według tego, jak bardzo są spóźnione: jeszcze przed terminem, 1–30, 31–60, 61–90 i ponad 90 dni po terminie. W każdej grupie widać kwotę i liczbę dokumentów, osobno dla należności i zobowiązań. Kliknij grupę, aby zobaczyć jej dokumenty.

Włącz **Bez ZUS i podatków**, aby pominąć zobowiązania z tytułu podatków i ZUS.

## :material-percent: VAT miesięcznie

*Dostępność: od wersji 4.0.0*

VAT należny (ze sprzedaży) i VAT naliczony (z zakupów) za ostatnie 6, 12 lub 24 miesiące oraz różnica: VAT do zapłaty albo nadwyżka. Najedź na miesiąc, aby zobaczyć dokładne kwoty.

Przy włączonej opcji **Pokaż terminy płatności** dashlet pokazuje też najbliższe terminy: ZUS do 20. i VAT do 25. dnia miesiąca. Gdy termin wypada w weekend, przesuwa się na poniedziałek. Święta nie są uwzględniane.

!!! note
    To szacunek na podstawie dokumentów w EspoCRM, nie deklaracja VAT.

## :material-trophy: Najwięksi kontrahenci

*Dostępność: od wersji 4.0.0*

Najwięksi klienci (według przychodów) albo dostawcy (według kosztów) w wybranym okresie, z udziałem w całości. Pozostali są zsumowani w jednej linii. Kliknij kontrahenta, aby zobaczyć jego dokumenty.

Jeśli jeden klient daje 30% przychodów lub więcej, dashlet pokazuje ostrzeżenie: utrata takiego klienta mocno by zabolała.

| Opcja | Opis |
|---|---|
| Kontrahenci | Klienci (przychody) albo dostawcy (koszty). |
| Okres | Domyślnie ostatnie 12 miesięcy. |
| Liczba pozycji na liście | 5, 10 lub 15 kontrahentów. |
| Kwoty | Netto albo brutto. |

## :material-chart-donut: Struktura kosztów

*Dostępność: od wersji 4.0.0*

Wykres kołowy kosztów w wybranym okresie (domyślnie bieżący rok). W opcji **Podział według** wybierz:

* **Koszty operacyjne / ZUS / podatki**,
* **Rodzaj kosztu** – faktura, paragon, podatki, ZUS, inne,
* **Dostawcy** – najwięksi dostawcy, reszta zsumowana w jednej części.

Kliknij część wykresu, aby zobaczyć dokumenty, z których się składa.

## :material-clock-fast: Tempo płatności

*Dostępność: od wersji 4.0.0*

Ile średnio dni mija od wystawienia dokumentu do zapłaty i ile dni po terminie jest płacony, miesiąc po miesiącu za ostatnie 6, 12 lub 24 miesiące. Osobno dla klientów (jak szybko płacą Tobie) i dla Ciebie (jak szybko płacisz dostawcom). Dashlet pokazuje też, jaka część dokumentów została zapłacona w terminie.

Data zapłaty jest brana z płatności rozliczonych z dokumentem. Dla wydatków bez rozliczeń używane jest pole **Data zapłaty**.

## :material-access-point-network: Stan KSeF

*Dostępność: od wersji 4.0.0*

Szybkie sprawdzenie, czy z KSeF wszystko działa:

* faktury i korekty **zarejestrowane** w KSeF i jeszcze **niewysłane** w wybranym okresie,
* dokumenty **w trakcie** wysyłki, w **trybie offline** i z **błędami** (niezależnie od okresu),
* najbliższy termin wysłania dokumentów offline,
* ostatnie błędy z odnośnikiem do dokumentu,
* Twoje profile KSeF: status, tryb, czy pobieranie i wysyłanie są włączone oraz do kiedy pobrano faktury.

Opcją **Liczba pozycji na liście** ustawisz, ile błędów pokazać.

## :material-cursor-default-click: Dokumenty za liczbami

Kliknij kafelek, miesiąc, słupek albo część wykresu w dowolnym dashlecie finansowym, aby otworzyć listę dokumentów, z których pochodzi liczba – z kwotami netto, VAT i brutto oraz odnośnikiem do każdego dokumentu. Należności i zobowiązania pokazują też kwotę do zapłaty i termin. Lista uwzględnia opcje dashletu (profil KSeF, tylko KSeF) i Twoje uprawnienia i pokazuje do 500 dokumentów.

## :material-file-multiple-outline: Które dokumenty są liczone

| Dokument | Według daty | Nie są liczone |
|---|---|---|
| Faktury i noty obciążeniowe | Data wystawienia | Wersja robocza, Anulowana |
| Faktury korygujące | Data wystawienia (odejmowane od przychodów) | Wersja robocza, Anulowana |
| Wydatki | Data wystawienia | Wersja robocza, Odrzucony, Anulowany |
| Korekty wydatków | Data wystawienia (odejmowane od kosztów) | Wersja robocza, Anulowana |
| Stare wydatki nieprzeniesione | Data | Szkic, Odrzucono, Anulowano |

Stare wydatki [przeniesione do nowych](./purchases.md#przeniesienie-starych-wydatkow) są liczone raz, jako nowe wydatki. W starych wydatkach, które nie zostały przeniesione, typ *Podatki* jest liczony jako podatki, a *Obowiązkowe ubezpieczenie* jako ZUS.
