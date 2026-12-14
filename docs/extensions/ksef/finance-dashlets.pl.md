# :material-chart-box: Dashlety finansowe

Dubas KSeF dodaje trzy dashlety, które pokazują finanse firmy na pulpicie EspoCRM. Dodaj je przyciskiem **+** na pulpicie i dostosuj każdy w jego **Opcjach**.

Wszystkie kwoty są pokazywane w walucie bazowej EspoCRM. Dokumenty w innych walutach są przeliczane po kursie zapisanym na dokumencie (kursie KSeF), a gdy dokument go nie ma – po kursie z ustawień walut EspoCRM. Każdy użytkownik widzi tylko dokumenty, do których ma dostęp.

## :material-view-dashboard: Finanse – podsumowanie

Kafelki z najważniejszymi danymi za wybrany okres:

* **Przychody** – faktury i noty obciążeniowe pomniejszone o faktury korygujące,
* **Koszty** – wydatki pomniejszone o korekty wydatków,
* **Wynik** – przychody minus koszty, z marżą,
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

!!! note
    Kafelek VAT to szacunek na podstawie dokumentów w EspoCRM. Nie zastępuje deklaracji VAT.

## :material-chart-bar: Przychody i koszty

Miesięczny wykres przychodów i kosztów (obszarowy lub słupkowy) za ostatnie 3, 6, 12 lub 24 miesiące, z sumami i wynikiem za cały zakres pod wykresem. Najedź na miesiąc, aby zobaczyć dokładne kwoty.

Etykiety nad wykresem obszarowym pokazują najwyższy miesiąc każdej serii. Gdy dwie etykiety by się nachodziły, niższa jest przesuwana pod swój punkt.

## :material-cash-clock: Należności i zobowiązania

Otwarte kwoty po obu stronach:

* **Należności** – wystawione faktury, które nie są w pełni opłacone, na podstawie kwoty do zapłaty z płatności Sales Pack,
* **Zobowiązania** – wystawione wydatki bez statusu **Opłacony**.

Dla każdej strony widać łączną otwartą kwotę, kwotę po terminie i listę dokumentów najdłużej po terminie z odnośnikiem do każdego z nich. Liczbę dokumentów na liście ustawisz w opcjach – wartość 0 pokazuje tylko sumy.

Opcja **Pokazywane dokumenty** decyduje, co trafia na listę: **Nieopłacone** (domyślnie, najdłużej po terminie na górze), **Tylko przeterminowane** albo **Wszystkie, także opłacone** (najpierw nieopłacone, potem opłacone z oznaczeniem). Sumy zawsze pokazują kwoty nieopłacone i przeterminowane.

## :material-chart-timeline-variant: Trendy rok do roku

Porównuje te same miesiące w 2–5 latach dla przychodów, kosztów albo wyniku i prognozuje resztę bieżącego roku:

* **Od początku roku** – zamknięte miesiące tego roku w porównaniu z tymi samymi miesiącami zeszłego roku,
* **Prognoza** – cały rok: zamknięte miesiące plus prognoza na pozostałe,
* **Średnio na miesiąc** i tempo w porównaniu z zeszłym rokiem,
* **Najlepszy miesiąc** tego roku.

Bieżący rok to gruba linia, wcześniejsze lata są cieńsze, a prognoza jest przerywana. Najedź na miesiąc, aby porównać lata i zobaczyć zmianę rok do roku.

!!! info "Jak liczona jest prognoza"
    Każdy pozostały miesiąc = średnia z tego samego miesiąca w poprzednich latach × tegoroczne tempo (od początku roku w porównaniu z tymi samymi miesiącami zeszłego roku, w granicach 50–200%). Bez wcześniejszych lat brana jest średnia z ostatnich 3 miesięcy. Bieżący miesiąc nigdy nie jest prognozowany poniżej tego, co już zaksięgowano. To szacunek do planowania, nie wynik księgowy.

## :material-cursor-default-click: Dokumenty za liczbami

Kliknij kafelek albo miesiąc w dowolnym dashlecie finansowym, aby otworzyć listę dokumentów, z których pochodzi liczba – z kwotami netto, VAT i brutto oraz odnośnikiem do każdego dokumentu. Należności i zobowiązania pokazują też kwotę do zapłaty i termin. Lista uwzględnia opcje dashletu (profil KSeF, tylko KSeF) i Twoje uprawnienia i pokazuje do 500 dokumentów.

## Które dokumenty są liczone

| Dokument | Według daty | Nie są liczone |
|---|---|---|
| Faktury i noty obciążeniowe | Data wystawienia | Wersja robocza, Anulowana |
| Faktury korygujące | Data wystawienia (odejmowane od przychodów) | Wersja robocza, Anulowana |
| Wydatki | Data wystawienia | Wersja robocza, Odrzucony, Anulowany |
| Korekty wydatków | Data wystawienia (odejmowane od kosztów) | Wersja robocza, Anulowana |
| Stare wydatki nieprzeniesione | Data | Szkic, Odrzucono, Anulowano |

Stare wydatki [przeniesione do nowych](./purchases.md#przeniesienie-starych-wydatkow) są liczone raz, jako nowe wydatki.
