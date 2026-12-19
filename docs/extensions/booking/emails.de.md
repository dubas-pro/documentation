---
title: E-Mails und Self-Service für Kunden – Dubas Booking
description: Versenden Sie Buchungsbestätigungen mit Schaltflächen zum Verschieben und Stornieren sowie Kalendereinladungen, und lassen Sie Kunden ihre Buchungen selbst verwalten.
authors:
    - dubas s.c.
---

# E-Mails und Self-Service für Kunden

## :material-email-edit-outline: Eigene E-Mails (empfohlen)

Erstellen Sie eine **E-Mail-Vorlage** für die Entität **Anruf (Call)** (oder Meeting) und versenden Sie sie per Workflow, BPM oder manuell. Diese Helper fügen buchungsspezifische Inhalte ein:

| Helper | Ausgabe |
|---|---|
| `{{bookingDateTime 'full'}}` | Datum und Uhrzeit in der Zeitzone und Sprache des Kunden. |
| `{{bookingButton 'reschedule' label="Reschedule"}}` | Eine Schaltfläche zum Verschieben. Verwenden Sie `'cancel'` zum Stornieren. |
| `{{bookingUrl 'manage'}}` | Link zur Buchungsseite des Kunden. Außerdem `'reschedule'`, `'cancel'`, `'ics'`, `'google'`, `'outlook'`, `'book'`. |

Beispiel für eine Bestätigung:

```handlebars
<p>Hello {{bookingName}},</p>
<p>we confirm your call: <b>{{bookingDateTime 'full'}}</b>.</p>
<p>
  {{bookingButton 'reschedule' label="Reschedule"}}
  {{bookingButton 'cancel' label="Cancel" outline=true}}
</p>
```

Die Sprache des Kunden wird im Feld **Client language** gespeichert. So können Sie für jede Sprache eine eigene Vorlage vorbereiten und sie im Workflow auswählen.

## :material-calendar-import: Kalendereinladungen

Wird eine E-Mail zu einer Buchung an den Kunden oder einen Gast gesendet, wird automatisch eine `.ics`-Einladung angehängt. Nach einer Verschiebung verlegt die Einladung das Ereignis im Kalender des Kunden, nach einer Stornierung entfernt sie es.

## :material-email-outline: Von der Erweiterung gesendete E-Mails

Wenn Sie keine eigenen Vorlagen erstellen möchten, aktivieren Sie **Send emails to the client** im Buchungsformular. Die Erweiterung versendet dann E-Mails bei einer neuen Buchung, bei Freigabe, Verschiebung und Stornierung. Die Texte bearbeiten Sie unter **Administration → Vorlagen-Manager** (Vorlagen mit dem Namen *Booking: …*).

## :material-calendar-edit: Self-Service für Kunden

Jede Buchung hat einen persönlichen Link, über den der Kunde sie ohne Anmeldung einsehen, **verschieben** oder **stornieren** kann. Fügen Sie ihn mit den oben genannten Helpern in Ihre E-Mails ein.

- **Verschieben** aktualisiert die bestehende Buchung. Ist der ursprüngliche Benutzer zum neuen Zeitpunkt nicht frei, übernimmt ein anderer verfügbarer Benutzer.
- **Stornieren** setzt den Status auf *Cancelled* und ergänzt die Beschreibung um die Begründung des Kunden.
- Der zugewiesene Benutzer erhält zu jeder Änderung durch den Kunden eine CRM-Benachrichtigung.

| Einschränkung | Standard |
|---|---|
| Keine Änderungen kurz vor Beginn | 2 Stunden (`manageMinNoticeHours`) |
| Gültigkeit des Links | 180 Tage (`manageLinkDays`) |
| Nachdem die Buchung *Held* oder *Not Held* ist | funktioniert der Link nicht mehr |

!!! note "Behandeln Sie den Link wie ein Passwort"
    Jeder, der den Link kennt, kann diese eine Buchung ändern. Eine Änderung des Jwt-Secrets macht alle bereits versendeten Links ungültig.
