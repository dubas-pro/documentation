---
title: Installation und Schnellstart – Dubas Booking
description: Installieren Sie Dubas Booking und erstellen Sie Ihre erste Buchungsseite in etwa zehn Minuten.
authors:
    - dubas s.c.
---

# Installation und Schnellstart

## :material-package-variant-closed: Installation

1. Gehen Sie zu **Administration → Erweiterungen**, laden Sie das von uns erhaltene Paket hoch und klicken Sie auf **Installieren**.
2. Gehen Sie zu **Administration → Cache leeren** und anschließend zu **Administration → Rebuild**.
3. Prüfen Sie unter **Administration → Geplante Jobs**, ob **Sync calendar sources** aktiv ist.

Für ein Update installieren Sie das neue Paket über das alte und führen erneut **Cache leeren** und **Rebuild** aus. Ihre Daten und Einstellungen bleiben erhalten.

!!! warning "Teilaktualisierungspakete"
    Wenn Sie ein Paket erhalten, das nur die geänderten Dateien enthält (zum Beispiel `…-changes.zip`), installieren Sie es **nicht** über *Erweiterungen*. Entpacken Sie es in das Stammverzeichnis von EspoCRM, überschreiben Sie dabei vorhandene Dateien und führen Sie anschließend Cache leeren und Rebuild aus.

## :material-clipboard-check-outline: Nach der Installation { #after-installation }

- [ ] **Administration → Integrationen → Jwt** – aktiviert, mit gesetztem Secret.
- [ ] **Rollen** – Administratoren erhalten Zugriff auf *Booking Type* und *Booking Form*; Benutzer erhalten Zugriff auf ihre eigenen *Calendar Source*-Datensätze.
- [ ] **Layout-Manager → Anruf (Call)** (und **Meeting**) – fügen Sie die gewünschten Buchungsfelder hinzu, z. B. *Booking type*, *Booking email*, *Booking phone*, *What is it about*. Die Erweiterung ändert Ihre Layouts nicht.
- [ ] Hinterlegen Sie die Links zu Ihren AGB und Ihrer Datenschutzerklärung (Schritt 4 unten).

!!! tip "Jwt-Secret"
    Alle an Kunden gesendeten Links werden mit dem Jwt-Secret signiert. Wenn Sie es später ändern, werden alle bereits versendeten Links ungültig.

## :material-calendar-plus: Schritt 1 – Buchungstyp anlegen

Gehen Sie zu **Booking Types → Create**:

| Feld | Beispiel |
|---|---|
| Name | Beratung |
| Code | `consultation` |
| Duration (min) | 30 |
| Approval | Automatic |
| Available users | die Personen, die diese Anrufe übernehmen |
| Allowed contact methods | Phone call, Microsoft Teams |

## :material-form-select: Schritt 2 – Buchungsformular anlegen

Gehen Sie zu **Booking Forms → Create**:

| Feld | Beispiel |
|---|---|
| Name | Website |
| Code | `contact` |
| Title | Vereinbaren Sie einen Anruf mit uns |
| Booking types | Beratung |

Speichern Sie und öffnen Sie den **Public link**, zum Beispiel `https://crm.example.com/api/v1/Booking/contact`.

## :material-calendar-sync-outline: Schritt 3 – Kalender verbinden (optional)

Jeder Benutzer kann eine [Kalenderquelle](calendar-sources.md) hinzufügen, damit belegte Zeiten aus Google, Outlook oder iCloud Termine blockieren. Ohne sie werden die Arbeitszeiten und der Kalender des Benutzers in EspoCRM verwendet.

## :material-file-sign: Schritt 4 – Links für die Einwilligung festlegen

Ergänzen Sie in `data/config.php`:

```php
'dubasBooking' => [
    'termsUrl' => 'https://example.com/terms',
    'privacyUrl' => 'https://example.com/privacy-policy',
],
```

Jedes Formular kann sie im Tab *Consent and security* überschreiben.

## :material-test-tube: Schritt 5 – Testbuchung durchführen

Öffnen Sie den öffentlichen Link, wählen Sie einen Termin und senden Sie das Formular ab. Im CRM finden Sie einen neuen **Anruf (Call)**, der einem freien Benutzer zugewiesen ist. Der Kunde ist als bestehender Kontakt oder Lead bzw. als neuer Lead verknüpft.

!!! tip "Mehrere Buchungen nacheinander testen"
    Standardmäßig kann eine IP-Adresse 5 Buchungen pro Stunde vornehmen. Fügen Sie Ihre IP während der Tests zu `rateLimitWhitelist` hinzu – siehe [Einstellungen](settings.md#rate-limits).
