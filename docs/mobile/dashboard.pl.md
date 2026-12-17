# Pulpit

![Pulpit](screenshots/01-dashboard.png#only-light){ align=right width=220 }
![Pulpit](screenshots/dark/01-dashboard.png#only-dark){ align=right width=220 }

Pulpit jest **osobny dla każdego konta**: moduły, ich kolejność, kafle lub lista, liczniki i szybkie akcje są
zapisywane oddzielnie.

## :material-view-grid-outline: Kafle modułów

![Menu kafla](screenshots/04-tile-menu.png#only-light){ align=right width=220 }
![Menu kafla](screenshots/dark/04-tile-menu.png#only-dark){ align=right width=220 }

- Kafel pokazuje ikonę Font Awesome modułu na jego kolorze z EspoCRM oraz, opcjonalnie, liczbę rekordów.
- Zanim wybierzesz moduły, pulpit pokazuje Klientów, Kontakty, Leady, Szanse sprzedaży i Zadania (te, które możesz
  czytać), a w przeciwnym razie pierwsze zakładki nawigacji EspoCRM.
- **Przytrzymaj kafel i przeciągnij** go w inne miejsce, aby zmienić kolejność. Samo przytrzymanie otwiera menu:
    - **Przesuń**: przeciągnij kafel na miejsce innego, potem dotknij **Gotowe**.
    - **Usuń z pulpitu**: wrócisz do niego z ekranu układu pulpitu.

## :material-lightning-bolt-outline: Szybkie akcje

![Szybkie akcje](screenshots/02-quick-actions.png#only-light){ align=right width=220 }
![Szybkie akcje](screenshots/dark/02-quick-actions.png#only-dark){ align=right width=220 }
![Układ](screenshots/10-dashboard-layout.png#only-light){ align=right width=220 }
![Układ](screenshots/dark/10-dashboard-layout.png#only-dark){ align=right width=220 }

Przyciski pod powitaniem. Wybierasz, które się pokazują, ich kolejność i wygląd.

| Akcja | Co robi |
|-------|---------|
| Notatka głosowa | Dyktujesz notatkę i zapisujesz ją jako wpis w strumieniu wybranego rekordu lub własnym strumieniu |
| Skanuj dokument | Otwiera skaner dokumentów Google i przekazuje PDF na ekran udostępniania |
| Dodaj plik z telefonu | Wybiera pliki i przekazuje je na ekran udostępniania |
| Skanuj kod | Otwiera wyszukiwarkę i uruchamia skaner kodów kreskowych / QR |
| Zrób zdjęcie | Aparat, potem ekran udostępniania, by dołączyć zdjęcie do rekordu |
| Ostatnio otwarte | Rekordy, które ostatnio otwierałeś (osobno dla konta) |

Skanowanie i wysyłanie plików wymagają prawa tworzenia dokumentów; pozostałe akcje są zawsze dostępne.

Wygląd wybierasz w **Układ pulpitu → Wygląd akcji**:

- **Wiersz**: jeden wiersz przewijany w bok.
- **Zawijane**: przyciski zawijają się na kilka wierszy.
- **Menu**: jeden przycisk „Szybkie akcje" z rozwijaną listą.

## :material-lightning-bolt-outline: Przycisk „+" (szybkie tworzenie)

![Menu tworzenia](screenshots/03-create-menu.png#only-light){ align=right width=220 }
![Menu tworzenia](screenshots/dark/03-create-menu.png#only-dark){ align=right width=220 }
![Ustawienia tworzenia](screenshots/11-dashboard-layout-create.png#only-light){ align=right width=220 }
![Ustawienia tworzenia](screenshots/dark/11-dashboard-layout-create.png#only-dark){ align=right width=220 }

Opcjonalny okrągły przycisk do tworzenia rekordu w wybranym module. Jest **domyślnie wyłączony**; włącz go w układzie
pulpitu i zaznacz moduły w jego menu. Do wyboru są tylko moduły, w których Twoja rola pozwala tworzyć rekordy.

## :material-apps: Skróty na ikonie aplikacji

Przytrzymaj ikonę aplikacji na ekranie głównym, aby zobaczyć skróty: **Notatka głosowa**, **Skanuj dokument**,
**Dodaj plik z telefonu** i **Skanuj kod**. Skrót otwiera aplikację (po odblokowaniu, jeśli blokada jest włączona) i
uruchamia akcję.

## :material-timer-outline: Start timera

Gdy jest moduł czasu pracy, na pulpicie jest dostępna szybka akcja **Rozpocznij naliczanie czasu**, dopóki żaden timer nie działa. Wybierz moduł, wyszukaj rekord i dotknij go; timer startuje od razu.

## :material-timer-outline: Działający timer

Gdy jest moduł czasu pracy i timer trwa, karta na górze pokazuje zegar, przycisk **Zakończ** i, jeśli moduł ma to
pole, przełącznik **Płatny**. Zobacz [Czas pracy](time-tracking.md).

## :material-refresh: Odświeżanie

Pociągnij w dół, aby odświeżyć liczniki, metadane i timer.
