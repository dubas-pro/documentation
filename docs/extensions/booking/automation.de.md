---
title: Automatisierung – Dubas Booking
description: Reagieren Sie mit Workflows, BPM und Webhooks auf Buchungen und ermitteln Sie den nächsten freien Termin mit einer Formelfunktion.
authors:
    - dubas s.c.
---

# Automatisierung

## :material-lightning-bolt-outline: Buchungsereignisse

Jede wichtige Änderung einer Buchung wird in drei schreibgeschützten Feldern des Anrufs oder Meetings festgehalten:

| Feld | Werte |
|---|---|
| **Booking event** | Created, Rescheduled, Cancelled, Approved, Rejected |
| **Event source** | Client, CRM |
| **Event time** | wann es geschah |

### Workflows und BPM

- **Neue Buchungen** – Auslöser *After record created*, Bedingung *Booking event* = *Created*.
- **Spätere Änderungen** – Auslöser *After record saved*, Bedingung *Event time* **changed** und *Booking event* = das gewünschte Ereignis (z. B. *Cancelled*).

Typische Anwendungen: eine Bestätigung nach *Created*, eine E-Mail mit dem neuen Termin nach *Rescheduled*, eine Erinnerung 24 Stunden vor Beginn oder eine Folgeaufgabe nach *Cancelled*.

### Webhooks

Abonnieren Sie unter **Administration → Webhooks** `Call.create` für neue Buchungen und `Call.fieldUpdate.bookingEventAt` für jede spätere Änderung (für Meetings `Meeting.…`). So können Tools wie n8n oder Make Slack-Nachrichten oder SMS senden oder andere Systeme aktualisieren.

### Hooks für Entwickler

Entwickler können außerdem EspoCRM-Hooks verwenden: `afterBookingCreate`, `afterBookingReschedule`, `afterBookingCancel`, `afterBookingApprove` und `afterBookingReject`. Kontaktieren Sie uns, wenn Sie Details benötigen.

## :material-calendar-arrow-right: Nächster freier Termin

Die Formelfunktion `dubasBooking\nextSlot()` liefert den nächsten freien Zeitpunkt eines Buchungstyps, `dubasBooking\nextSlotUser()` einen Benutzer, der zu diesem Zeitpunkt frei ist. Damit planen Sie Folgetermine automatisch:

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

Das zweite Argument bedeutet „nicht früher als“. Beispiele:

| Wert | Nicht früher als |
|---|---|
| `4h` | in 4 Stunden |
| `tomorrow`, `tomorrow 10:00` | morgen, optional zu einer bestimmten Uhrzeit |
| `nbd`, `nbd 9:30` | am nächsten Werktag |
| `2bd` | in 2 Werktagen |
| `next week` | nächster Montag |
| `2026-11-20 12:00` | ein festes Datum mit Uhrzeit |

Dieselben Angaben können Sie im Feld **Earliest start** eines Buchungstyps verwenden.

### Auf Ihrer Website

Die öffentliche Adresse `…/Booking/next?type=consultation` liefert den nächsten freien Termin als JSON, zum Beispiel um auf Ihrer Website „Nächster freier Termin: morgen 10:30“ anzuzeigen. Dies funktioniert nur für öffentliche Buchungstypen.
