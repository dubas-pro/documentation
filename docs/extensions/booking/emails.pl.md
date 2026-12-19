---
title: E-maile i samoobsługa klienta – Dubas Booking
description: Wysyłaj potwierdzenia rezerwacji z przyciskami przełożenia i odwołania oraz zaproszeniami kalendarzowymi i pozwól klientom zarządzać rezerwacjami.
authors:
    - dubas s.c.
---

# E-maile i samoobsługa klienta

## :material-email-edit-outline: Własne e-maile (zalecane)

Utwórz **Szablon e-mail** dla encji **Call** (lub Meeting) i wysyłaj go przez Workflow, BPM lub ręcznie. Poniższe helpery wstawiają treści związane z rezerwacją:

| Helper | Wynik |
|---|---|
| `{{bookingDateTime 'full'}}` | Data i godzina w strefie czasowej i języku klienta. |
| `{{bookingButton 'reschedule' label="Reschedule"}}` | Przycisk przełożenia rezerwacji. Użyj `'cancel'`, aby uzyskać przycisk odwołania. |
| `{{bookingUrl 'manage'}}` | Link do strony rezerwacji klienta. Dostępne też `'reschedule'`, `'cancel'`, `'ics'`, `'google'`, `'outlook'`, `'book'`. |

Przykładowe potwierdzenie:

```handlebars
<p>Hello {{bookingName}},</p>
<p>we confirm your call: <b>{{bookingDateTime 'full'}}</b>.</p>
<p>
  {{bookingButton 'reschedule' label="Reschedule"}}
  {{bookingButton 'cancel' label="Cancel" outline=true}}
</p>
```

Język klienta jest zapisywany w polu **Client language**, więc możesz przygotować osobny szablon dla każdego języka i wybierać go w Workflow.

## :material-calendar-import: Zaproszenia kalendarzowe

Gdy e-mail dotyczący rezerwacji trafia do klienta lub gościa, automatycznie dołączane jest zaproszenie `.ics`. Po przełożeniu zaproszenie przesuwa wydarzenie w kalendarzu klienta, a po odwołaniu – usuwa je.

## :material-email-outline: E-maile wysyłane przez rozszerzenie

Jeśli nie chcesz tworzyć własnych szablonów, włącz **Send emails to the client** w formularzu rezerwacji. Rozszerzenie będzie wtedy wysyłać e-maile przy nowej rezerwacji, zatwierdzeniu, przełożeniu i odwołaniu. Ich treść edytujesz w **Administracja → Menedżer szablonów** (szablony o nazwach *Booking: …*).

## :material-calendar-edit: Samoobsługa klienta

Każda rezerwacja ma osobisty link, przez który klient może ją wyświetlić, **przełożyć** lub **odwołać** bez logowania. Umieść go w swoich e-mailach za pomocą powyższych helperów.

- **Przełożenie** aktualizuje istniejącą rezerwację. Jeśli pierwotnie przypisany użytkownik nie jest wolny w nowym terminie, rezerwację przejmuje inny dostępny użytkownik.
- **Odwołanie** ustawia status *Cancelled* i dopisuje do opisu powód podany przez klienta.
- Przypisany użytkownik otrzymuje w CRM powiadomienie o każdej zmianie wprowadzonej przez klienta.

| Ograniczenie | Domyślnie |
|---|---|
| Brak zmian na krótko przed rozpoczęciem | 2 godziny (`manageMinNoticeHours`) |
| Ważność linku | 180 dni (`manageLinkDays`) |
| Gdy rezerwacja ma status *Held* lub *Not Held* | link przestaje działać |

!!! note "Traktuj link jak hasło"
    Każdy, kto ma link, może zmienić tę jedną rezerwację. Zmiana sekretu Jwt unieważnia wszystkie wysłane już linki.
