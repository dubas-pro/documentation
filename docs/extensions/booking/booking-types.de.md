---
title: Buchungstypen – Dubas Booking
description: Legen Sie fest, was gebucht werden kann – Dauer, Verfügbarkeit, Freigabe, Zuweisung und Kontaktwege.
authors:
    - dubas s.c.
---

# Buchungstypen

Ein Buchungstyp legt fest, *was* gebucht werden kann, zum Beispiel „Beratung, 30 Min.“. Sie legen Buchungstypen unter **Booking Types** an.

## :material-cog-outline: Allgemein

| Feld | Beschreibung |
|---|---|
| Name, Description, Color | Werden auf der Buchungsseite angezeigt. |
| Code | Wird in Links verwendet, z. B. `consultation`. Kleinbuchstaben, Ziffern, `-` und `_`. |
| Public link | Direkter Link zu diesem Typ (schreibgeschützt). |
| Active | Inaktive Typen werden nie angeboten. |
| List order | Reihenfolge der Typen auf der Buchungsseite. |
| Available without a form | **Ein**: Der Typ kann über seinen eigenen öffentlichen Link gebucht werden. **Aus**: ein *privater* Typ, der nur von Formularen angeboten wird, die ihn auflisten – nützlich für ausgewählte Kunden. |

## :material-clock-outline: Dauer und Verfügbarkeit

| Feld | Beschreibung |
|---|---|
| Duration (min) | Standarddauer. |
| Durations to choose from | Der Kunde kann die Dauer wählen, z. B. 30 oder 60 Minuten. |
| Minimum notice (h) | Wie lange im Voraus eine Buchung erfolgen muss. |
| Earliest start | Eine weitere Untergrenze, z. B. `tomorrow` oder `nbd` (nächster Werktag). |
| Book ahead (days) | Wie weit in die Zukunft Termine angeboten werden. |
| Buffer before / after (min) | Freie Zeit, die vor und nach jeder Buchung erforderlich ist (Puffer). |
| Booking hours | Schränkt die Arbeitszeiten nur für diesen Typ ein (siehe unten). |

### Buchungszeiten { #booking-hours }

Standardmäßig ist ein Typ während der Arbeitszeiten seiner Benutzer verfügbar. **Booking hours** schränken dies weiter ein, eine Regel pro Zeile:

```
mon 10:00-13:00
tue-fri 10:00-12:00, 14:00-16:00
sat, sun off
2026-12-24 off
```

Tage können als `mon`…`sun`, als Bereiche (`mon-fri`) oder als `weekdays`, `weekend`, `daily` angegeben werden. Bestimmte Daten verwenden das Format `YYYY-MM-DD`. Die Regeln schränken Arbeitszeiten nur ein – sie erweitern sie nie.

## :material-account-check-outline: Freigabe und Zuweisung

| Feld | Beschreibung |
|---|---|
| Approval | **Automatic** – die Buchung erhält sofort den Status *Planned*. **Manual** – sie bleibt *Pending*, bis sie im CRM freigegeben wird. |
| User assignment | **One at random** – ein Termin wird angeboten, wenn *irgendein* Benutzer frei ist, und einer von ihnen erhält die Buchung. **All attend** – ein Termin wird nur angeboten, wenn *alle* frei sind. |
| Available users | Wer Buchungen dieses Typs erhalten kann. |
| Created record | **Call** (Standard) oder **Meeting**. Kontaktieren Sie uns, wenn Sie Buchungen in einer eigenen Ereignis-Entität benötigen. |
| Call name format | Name des angelegten Datensatzes, z. B. `{type} – {lastName}`. |
| Location / link | z. B. ein fester Teams-Link oder eine Büroadresse – wird in E-Mails und Einladungen übernommen. |

## :material-form-select: Formularoptionen

| Feld | Beschreibung |
|---|---|
| Allowed contact methods | **Phone call**, **Microsoft Teams**, **In person**. Bei nur einem Kontaktweg wird der Kunde nicht gefragt. |
| Type (what it is about) | Optionen der Liste „What is it about“. Bearbeiten Sie sie unter **Entitäten-Manager → Booking Type → Feld `reasons`**. |
| "As soon as possible" | Der Kunde kann einen Rückruf innerhalb eines Zeitfensters anfordern. |
| "As soon as possible – today" | Dasselbe, nur für heute. |
| Guests | Der Kunde kann weitere Teilnehmer hinzufügen (nur Microsoft Teams). |

## :material-stethoscope: Verfügbarkeitsdiagnose

Administratoren können **Availability diagnostics** über das Menü des Buchungstyps öffnen. Für einen gewählten Tag werden die Benutzer, ihre Arbeitszeiten, die belegten Zeiten aus jedem Kalender und die letztlich angebotenen Termine angezeigt. Beginnen Sie hier, wenn Termine fehlen oder unerwartet erscheinen.
