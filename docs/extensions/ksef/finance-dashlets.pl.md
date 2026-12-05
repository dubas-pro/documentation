# :material-chart-box: Dashlety finansowe

Dubas KSeF dodaje trzy dashlety, które pokazują finanse firmy na pulpicie EspoCRM. Dodaj je przyciskiem **+** na pulpicie i dostosuj każdy w jego **Opcjach**.

Wszystkie kwoty są pokazywane w walucie bazowej EspoCRM. Dokumenty w innych walutach są przeliczane po kursie zapisanym na dokumencie (kursie KSeF), a gdy dokument go nie ma – po kursie z ustawień walut EspoCRM. Każdy użytkownik widzi tylko dokumenty, do których ma dostęp.

## :material-view-dashboard: Finanse – podsumowanie

Kafelki z najważniejszymi danymi za wybrany okres:

* **Przychody** – faktury i noty obciążeniowe pomniejszone o faktury korygujące,
* **Koszty** – rachunki dostawców pomniejszone o korekty rachunków,
* **Wynik** – przychody minus koszty, z marżą,
* **VAT do zapłaty** albo **Nadwyżka VAT** – VAT należny minus VAT naliczony.

Każdy kafelek pokazuje zmianę względem poprzedniego okresu o tej samej długości, np. bieżący kwartał względem poprzedniego.

| Opcja | Opis |
|---|---|
| Okres | Bieżący lub poprzedni miesiąc, kwartał, rok, ostatnie 12 miesięcy albo własny zakres dat. |
| Pokaż | Przychody i koszty, tylko przychody albo tylko koszty. |
| Kwoty | Netto albo brutto. |
| Pokaż VAT | Pokazuje lub ukrywa kafelek VAT. |
| Profil KSeF | Ogranicza dane do jednej firmy. Pozostaw puste, aby uwzględnić wszystkie. |
| Tylko dokumenty zarejestrowane w KSeF | Liczy tylko faktury i korekty zarejestrowane w KSeF. Rachunki dostawców są liczone zawsze. |

!!! note
    Kafelek VAT to szacunek na podstawie dokumentów w EspoCRM. Nie zastępuje deklaracji VAT.

## :material-chart-bar: Przychody i koszty

Miesięczny wykres słupkowy przychodów i kosztów za ostatnie 3, 6, 12 lub 24 miesiące, z sumami i wynikiem za cały zakres pod wykresem. Najedź na miesiąc, aby zobaczyć dokładne kwoty.

## :material-cash-clock: Należności i zobowiązania

Otwarte kwoty po obu stronach:

* **Należności** – wystawione faktury, które nie są w pełni opłacone, na podstawie kwoty do zapłaty z płatności Sales Pack,
* **Zobowiązania** – wystawione rachunki dostawców bez statusu **Opłacony**.

Dla każdej strony widać łączną otwartą kwotę, kwotę po terminie i listę dokumentów najdłużej po terminie z odnośnikiem do każdego z nich. Liczbę dokumentów na liście ustawisz w opcjach – wartość 0 pokazuje tylko sumy.

## Które dokumenty są liczone

| Dokument | Według daty | Nie są liczone |
|---|---|---|
| Faktury i noty obciążeniowe | Data wystawienia | Wersja robocza, Anulowana |
| Faktury korygujące | Data wystawienia (odejmowane od przychodów) | Wersja robocza, Anulowana |
| Rachunki dostawców | Data wystawienia | Wersja robocza, Anulowany |
| Korekty rachunków | Data wystawienia (odejmowane od kosztów) | Wersja robocza, Anulowana |
| Wydatki nieprzeniesione do rachunków | Data | Szkic, Odrzucono, Anulowano |

Wydatki [przeniesione do rachunków](./purchases.md#przeniesienie-wydatkow-do-rachunkow) są liczone raz, jako rachunki dostawców.
