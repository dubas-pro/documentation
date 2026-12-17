# Rekordy

Wszystko opiera się na **metadanych**: aplikacja czyta metadane, tłumaczenia i układy EspoCRM, więc standardowe i
własne moduły oraz pola działają bez zmian w aplikacji.

## :material-format-list-bulleted: Listy

![Lista](screenshots/05-list.png#only-light){ align=right width=220 }
![Lista](screenshots/dark/05-list.png#only-dark){ align=right width=220 }

- Kolumny pochodzą z układu listy modułu w EspoCRM; wartości list wyboru ze stylami są kolorowymi etykietami.
- **Wyszukiwanie**, **sortowanie**, **filtry główne** (np. „Wszystkie", „Otwarte"), **filtry logiczne** (np. „Tylko
  moje") i **filtry pól** z ustawień filtrów modułu.
- Lista startuje z domyślnym filtrem modułu. Własne filtry i sortowanie są pamiętane osobno dla konta i modułu;
  **Resetuj** wraca do ustawień serwera. Tekst wyszukiwania nie jest pamiętany.
- Wyniki ładują się stronami; ostatnia pierwsza strona jest w pamięci podręcznej i pokazuje się od razu.
- Pociągnij w dół, aby odświeżyć.

### Akcje masowe

Przytrzymaj wiersz, aby zacząć zaznaczanie. Zaznacz kolejne wiersze albo użyj **zaznacz załadowane** / **zaznacz
wszystkie wyniki**. Potem:

- usuń, zbiorczo zmień pole, obserwuj / przestań obserwować,
- wyeksportuj do CSV i udostępnij przez systemowe menu udostępniania.

Akcje masowe wymagają połączenia i respektują Twoje uprawnienia.

## :material-card-text-outline: Szczegóły rekordu

![Szczegóły](screenshots/06-detail.png#only-light){ align=right width=220 }
![Szczegóły](screenshots/dark/06-detail.png#only-dark){ align=right width=220 }

Ekran odwzorowuje układ szczegółów modułu w EspoCRM: panele, zakładki, kolory paneli, komórki na całą szerokość i widoczność z
logiki dynamicznej. Puste pola pokazują „Brak"; pola z podpowiedzią mają ikonę informacji.

- **Panel boczny** i **panele dolne**: relacje z własnymi zwięzłymi układami i „Zobacz listę", aktywności, historia i
  zadania.
- **Strumień**: wpisy z załącznikami, pole pisania z dyktowaniem, Markdown, edycja i usuwanie własnych wpisów
  (administrator: dowolnych).
- Adresy e-mail i numery telefonów są klikalne; adresy otwierają mapę; adresy URL otwierają przeglądarkę.

### Górny pasek i menu

![Menu](screenshots/07-detail-menu.png#only-light){ align=right width=220 }
![Menu](screenshots/dark/07-detail-menu.png#only-dark){ align=right width=220 }

- Ołówek **Edytuj**.
- **Timer** ▶ / ■ dla modułów obsługiwanych przez moduł czasu pracy.
- **Menu ⋮**: Obserwuj / Przestań obserwować, Duplikuj, Otwórz w przeglądarce, Drukuj do PDF, Usuń.
- Przyciski modułów, np. zmiana statusu Zadań, Rozmów i Spotkań.

### Drukowanie do PDF

Wymaga prawa odczytu szablonów PDF. Wybierz szablon; serwer wygeneruje PDF, który otworzy się we wbudowanej
przeglądarce z możliwością zapisu lub udostępnienia.

### Konwersja leada

Leady mają przycisk **Konwertuj**: wybierz Klienta, Kontakt i Szansę sprzedaży i potwierdź. Jeśli EspoCRM zgłosi
podobne rekordy, aplikacja zapyta, czy kontynuować.

## :material-form-select: Formularze

![Edycja](screenshots/08-edit.png#only-light){ align=right width=220 }
![Edycja](screenshots/dark/08-edit.png#only-dark){ align=right width=220 }

- Edytory tekstu, liczb, waluty, list wyboru i wielokrotnego wyboru, dat i dat z godziną, pól logicznych, powiązań,
  powiązań z rodzicem, powiązań wielokrotnych (chipy i wybór) oraz załączników.
- Pola wymagane i komunikaty walidacji z serwera pokazują się przy polu.
- **Tworzenie**, **edycja**, **duplikowanie** (kopię przygotowuje serwer) i **usuwanie**.
- Bez połączenia zapisy trafiają do kolejki: zobacz [Praca offline](offline.md).
