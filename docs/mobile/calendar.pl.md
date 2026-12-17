# Kalendarz

Pokazuje Twoje **spotkania, połączenia i zadania** w jednym miejscu, dla jednego lub kilku kont, a opcjonalnie także kalendarze telefonu.

## :material-map-marker-outline: Gdzie go znaleźć

Otwórz menu boczne i dotknij **Kalendarz**. Pojawia się, gdy możesz czytać spotkania, połączenia lub zadania.

## :material-eye-outline: Widoki

- **Miesiąc**: siatka z kolorowymi kropkami pod dniami, w których coś jest. Dotknij dnia, aby zobaczyć jego listę poniżej.
- **Agenda**: wpisy miesiąca pogrupowane według dni.

Strzałkami zmieniasz miesiąc, a **Dziś** wraca do bieżącego. Chipy na górze przełączają widoki oraz spotkania, połączenia i zadania. Dotknięcie wpisu otwiera jego rekord. Zadania stoją na dniu terminu, wpisy całodniowe mają opis „Cały dzień”.

Widać tylko Twoje wpisy (przypisane do Ciebie), tak jak filtr „Moje” w EspoCRM.

## :material-plus-circle-outline: Tworzenie

Przycisk **+** tworzy spotkanie, połączenie lub zadanie (te, które możesz tworzyć). Formularz zaczyna się od wybranego dnia: 9:00 dla spotkań i połączeń, 17:00 dla zadań.

## :material-account-multiple-outline: Kilka kont

**Ustawienia → Kalendarz** wymienia Twoje konta. Włącz te, które mają się pojawić, i wybierz typy rekordów. Bez wyboru widać tylko otwarte konto, ze spotkaniami i zadaniami. Przy kilku kontach kropki mają kolor konta (ustawiany w **Ustawienia → Konta**), a każdy wiersz podaje swoje konto. Dotknięcie wpisu innego konta najpierw przełącza na to konto. Jeśli konto jest nieosiągalne, wiersz nad kalendarzem podaje które.

## :material-wifi-off: Offline

Ostatni stan otwartego konta jest zapisany na urządzeniu w postaci zaszyfrowanej i pokazywany bez połączenia, z uwagą, że może być nieaktualny. Inne konta wymagają połączenia.

## :material-calendar-month-outline: Kalendarz telefonu (opcjonalnie)

Włącz **Kalendarz telefonu** w **Ustawienia → Kalendarz**, aby zobaczyć wydarzenia z kalendarzy zapisanych w telefonie. Aplikacja poprosi o uprawnienie do kalendarza przy włączaniu.

- To **tylko odczyt**. Aplikacja nigdy nie zapisuje do kalendarza telefonu.
- Nic stąd nie trafia do CRM, nie jest przechowywane przez aplikację ani zapisywane w [kopii zapasowej](backup.md).
- Wpis otwiera się w Twojej aplikacji kalendarza, a jego kropka ma kolor tego kalendarza.
- **Ukryj powtórzenia** ukrywa wydarzenia z telefonu o tym samym tytule i początku co wpis z CRM, na przykład gdy CRM synchronizuje się z tym samym kalendarzem Google.
