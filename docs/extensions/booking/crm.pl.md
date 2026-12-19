---
title: Rezerwacje w CRM – Dubas Booking
description: Zatwierdzaj, odrzucaj i edytuj rezerwacje w EspoCRM, obsługuj prośby o kontakt zwrotny i skonfiguruj role.
authors:
    - dubas s.c.
---

# Rezerwacje w CRM

## :material-file-document-outline: Co tworzy rezerwacja

Każda rezerwacja tworzy **połączenie (Call)** lub **spotkanie (Meeting)** zawierające:

- wybrany termin, status *Planned* lub *Pending* oraz przypisanego użytkownika;
- klienta powiązanego jako istniejący **Kontakt** (wraz z jego Firmą) lub **Potencjalny klient (Lead)** albo jako nowy Potencjalny klient;
- gości, sposób kontaktu, „What is it about” i wiadomość klienta w opisie;
- **Booking details** – wszystko, co przesłał klient, w tym zgody, adres IP i przeglądarkę.

Istniejące Kontakty i Potencjalni klienci nigdy nie są nadpisywani danymi z formularza.

## :material-gesture-tap-button: Akcje na rezerwacji

Menu rekordu zarezerwowanego połączenia lub spotkania zawiera:

| Akcja | Działanie |
|---|---|
| **Approve booking** | *Pending* → *Planned*. |
| **Reject booking** | → *Cancelled*. |
| **Ask the client to reschedule** | Wysyła klientowi Twoją wiadomość z linkiem do wyboru nowego terminu. |
| **Resend confirmation** | Ponownie wysyła potwierdzenie. |

Dwie ostatnie akcje wymagają włączenia e-maili wysyłanych przez rozszerzenie.

## :material-pencil-outline: Zmiany ręczne

Rezerwację możesz edytować jak każde inne połączenie. Zmiana daty i godziny jest traktowana jak przełożenie, więc kolejne zaproszenie przesunie wydarzenie w kalendarzu klienta. Ustawienie statusu *Held* lub *Not Held* wyłącza link samoobsługowy klienta.

## :material-clock-alert-outline: Rezerwacje oczekujące i kontakty zwrotne

Rezerwacje w statusie *Pending* pochodzą z typów z ręcznym zatwierdzaniem oraz z próśb *As soon as possible*. W przypadku próśb o kontakt zwrotny daty oznaczają okno dostępności klienta – zadzwoń do klienta w tym czasie i ustaw status *Held*. Prośby o kontakt zwrotny nie blokują kalendarza.

!!! tip "Przydatny filtr listy"
    Status = Pending, Booking type nie jest puste, sortowanie według Date start.

## :material-shield-account-outline: Role

| Encja | Zalecany dostęp |
|---|---|
| Booking Type, Booking Form | Administratorzy: wszystkie; pozostali: odczyt lub brak. |
| Calendar Source | Użytkownicy: własne; administratorzy: wszystkie. |
| Pole *Booking details* | Ogranicz je w Zabezpieczeniach na poziomie pól, jeśli tylko niektóre role powinny widzieć adres IP i dane przeglądarki. |
