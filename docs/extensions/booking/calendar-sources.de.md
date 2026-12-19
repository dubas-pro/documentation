---
title: Kalenderquellen – Dubas Booking
description: Verbinden Sie Google-, Outlook- und iCloud-Kalender, damit deren belegte Zeiten Buchungstermine blockieren.
authors:
    - dubas s.c.
---

# Kalenderquellen

Eine **Calendar Source** (Kalenderquelle) verbindet den externen Kalender eines Benutzers, damit dessen belegte Zeiten Buchungstermine blockieren. Ereignisse, die bereits im EspoCRM-Kalender des Benutzers stehen (Anrufe, Meetings), blockieren Termine automatisch und ohne weitere Einrichtung.

## :material-plus-circle-outline: Kalender hinzufügen

1. Gehen Sie zu **Calendar Sources → Create**.
2. Wählen Sie den **User**, dem der Kalender gehört.
3. Fügen Sie den **ICS-Link** des Kalenders ein (siehe unten) und speichern Sie.
4. Klicken Sie im Menü des Datensatzes auf **Sync now**, um den Kalender sofort zu laden.

Ein Benutzer kann mehrere Quellen haben, zum Beispiel einen geschäftlichen und einen privaten Kalender. Kalender werden automatisch alle 5 Minuten synchronisiert.

## :material-link-variant: ICS-Link ermitteln

=== "Google Calendar"

    Kalendereinstellungen → *Einstellungen für meine Kalender* → Kalender auswählen → **Kalender integrieren** → **Privatadresse im iCal-Format**.

=== "Outlook / Microsoft 365"

    Outlook im Web → Einstellungen → Kalender → **Freigegebene Kalender** → *Kalender veröffentlichen* → Kalender auswählen und mindestens **Kann sehen, wann ich beschäftigt bin** → **Veröffentlichen** → **ICS**-Link kopieren.

=== "iCloud"

    Kalender-App → Kalender als **Öffentlicher Kalender** freigeben → Link kopieren.

!!! warning "Diese Links sind geheim"
    Jeder, der den Link kennt, kann den Kalender lesen. Richten Sie die Rollen so ein, dass Benutzer nur ihre eigenen Kalenderquellen sehen.

## :material-incognito: Datenschutz

Gespeichert werden nur Beginn- und Endzeiten – niemals Titel, Beschreibungen oder Teilnehmer von Ereignissen. Kunden sehen nie, warum ein Zeitpunkt nicht verfügbar ist.

## :material-heart-pulse: Kalender prüfen

Der Datensatz zeigt **Last sync**, **Last error** und **Busy times (60 days)**. Werden belegte Zeiten trotzdem ignoriert, lesen Sie [Fehlerbehebung](troubleshooting.md#busy-times-are-ignored).
