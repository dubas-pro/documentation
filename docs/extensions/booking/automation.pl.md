---
title: Automatyzacja – Dubas Booking
description: Reaguj na rezerwacje za pomocą Workflows, BPM i webhooków oraz wyszukuj najbliższy wolny termin funkcją formuły.
authors:
    - dubas s.c.
---

# Automatyzacja

## :material-lightning-bolt-outline: Zdarzenia rezerwacji

Każda istotna zmiana rezerwacji jest zapisywana w trzech polach tylko do odczytu w połączeniu lub spotkaniu:

| Pole | Wartości |
|---|---|
| **Booking event** | Created, Rescheduled, Cancelled, Approved, Rejected |
| **Event source** | Client, CRM |
| **Event time** | kiedy to nastąpiło |

### Workflows i BPM

- **Nowe rezerwacje** – wyzwalacz *After record created*, warunek *Booking event* = *Created*.
- **Późniejsze zmiany** – wyzwalacz *After record saved*, warunek *Event time* **changed** oraz *Booking event* = interesujące Cię zdarzenie (np. *Cancelled*).

Typowe zastosowania: potwierdzenie po *Created*, e-mail o „nowym terminie” po *Rescheduled*, przypomnienie 24 godziny przed rozpoczęciem lub zadanie kontrolne po *Cancelled*.

### Webhooki

W **Administracja → Webhooki** zasubskrybuj `Call.create` dla nowych rezerwacji i `Call.fieldUpdate.bookingEventAt` dla każdej późniejszej zmiany (dla spotkań użyj `Meeting.…`). Dzięki temu narzędzia takie jak n8n czy Make mogą wysyłać wiadomości na Slacku, SMS-y lub aktualizować inne systemy.

### Hooki dla programistów

Programiści mogą też korzystać z hooków EspoCRM: `afterBookingCreate`, `afterBookingReschedule`, `afterBookingCancel`, `afterBookingApprove` i `afterBookingReject`. Skontaktuj się z nami, jeśli potrzebujesz szczegółów.

## :material-calendar-arrow-right: Najbliższy wolny termin

Funkcja formuły `dubasBooking\nextSlot()` zwraca najbliższy wolny termin dla typu rezerwacji, a `dubasBooking\nextSlotUser()` – użytkownika, który jest wtedy wolny. Użyj ich, aby automatycznie planować kolejne kontakty:

```text
$start = dubasBooking\nextSlot('onboarding', '2bd 9:00');

if ($start) {
    record\create(
        'Call',
        'name', string\concatenate('Onboarding – ', name),
        'dateStart', $start,
        'dateEnd', datetime\addMinutes($start, 45),
        'parentType', 'Opportunity',
        'parentId', id,
        'assignedUserId', dubasBooking\nextSlotUser('onboarding', '2bd 9:00')
    );
}
```

Drugi argument oznacza „nie wcześniej niż”. Przykłady:

| Wartość | Nie wcześniej niż |
|---|---|
| `4h` | za 4 godziny |
| `tomorrow`, `tomorrow 10:00` | jutro, opcjonalnie o podanej godzinie |
| `nbd`, `nbd 9:30` | następny dzień roboczy |
| `2bd` | za 2 dni robocze |
| `next week` | w najbliższy poniedziałek |
| `2026-11-20 12:00` | konkretna data i godzina |

Tych samych przesunięć możesz używać w polu **Earliest start** typu rezerwacji.

### Na Twojej stronie

Publiczny adres `…/Booking/next?type=consultation` zwraca najbliższy wolny termin w formacie JSON, na przykład aby wyświetlić na stronie „Najbliższy wolny termin: jutro 10:30”. Działa tylko dla publicznych typów rezerwacji.
