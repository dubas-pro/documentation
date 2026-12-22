---
title: Dubas Booking für EspoCRM
description: "Öffentliche Buchungsseiten für EspoCRM: Kunden wählen einen Termin aus der echten Verfügbarkeit Ihres Teams, im CRM entsteht ein Anruf oder Meeting."
authors:
    - dubas s.c.
---

# Dubas Booking für EspoCRM

!!! tip "Kauf, Preis und Demo"
    [Dubas Booking auf dubas.pro](https://dubas.pro/product/booking-extension/?ref=docs) · Erfordert EspoCRM 8.0+

## :material-information-outline: Allgemeine Informationen

**Dubas Booking** ergänzt EspoCRM um öffentliche Buchungsseiten. Ein Kunde öffnet einen Link oder ein auf Ihrer Website eingebettetes Formular, wählt einen Termin aus der tatsächlichen Verfügbarkeit Ihres Teams und füllt ein kurzes Formular aus. Anschließend wird im CRM ein **Anruf (Call)** (oder ein **Meeting**) angelegt und mit dem passenden Kontakt oder Lead verknüpft. Später kann der Kunde den Termin über einen sicheren Link in seiner E-Mail verschieben oder stornieren.

## :material-star-outline: Funktionen

- **Buchungsseite** – responsive Seite, die von einer schmalen Seitenleiste bis zum Vollbild funktioniert, mit Zeitzonen, 12-/24-Stunden-Format, hellem und dunklem Design, Ihren Farben und Texten auf Polnisch oder Englisch.
- **Tatsächliche Verfügbarkeit** – freie Termine ergeben sich aus den Arbeitszeiten in EspoCRM, den bereits im EspoCRM-Kalender vorhandenen Ereignissen sowie Ihren Google-, Outlook- oder iCloud-Kalendern.
- **CRM-Datensätze** – jede Buchung legt einen Anruf (Call) oder ein Meeting an, wobei der Kunde als Kontakt oder Lead verknüpft wird.
- **Self-Service für Kunden** – Kunden verschieben oder stornieren Termine, ohne sich anzumelden.
- **E-Mails und Einladungen** – eigene E-Mail-Vorlagen mit Schaltflächen zum Verschieben und Stornieren sowie automatische `.ics`-Kalendereinladungen.
- **Automatisierung** – Workflows, BPM und Webhooks reagieren auf neue, verschobene und stornierte Buchungen; eine Formelfunktion ermittelt den nächsten freien Termin.
- **Cal.com-kompatible Links** – bestehende Cal.com-Links funktionieren nach dem Umstieg weiter.

## :material-playlist-check: Voraussetzungen

- EspoCRM **8.0** oder höher.
- PHP **8.1** oder höher.
- Laufender EspoCRM-Cron.
- In EspoCRM aktivierte Integration **Jwt** (zum Signieren der an Kunden gesendeten Links).

## :material-book-open-variant: Begriffe

| Begriff | Bedeutung |
|---|---|
| **Booking Type** (Buchungstyp) | *Was* gebucht werden kann: Dauer, wer den Termin übernimmt, Freigabe, verfügbare Zeiten. Zum Beispiel „Beratung, 30 Min.“. |
| **Booking Form** (Buchungsformular) | *Wie* es dargestellt wird: Texte, Felder, Farben, Einwilligung. Ein Formular kann mehrere Buchungstypen anbieten. |
| **Calendar Source** (Kalenderquelle) | Ein externer Kalender eines Benutzers (Google, Outlook, iCloud), dessen belegte Zeiten Termine blockieren. |
| **Booking** (Buchung) | Der Anruf (Call) oder das Meeting, das in EspoCRM angelegt wird, wenn ein Kunde bucht. |

Kunden können auf drei Arten buchen:

- **Termin** – eine genaue Uhrzeit. Die Buchung blockiert den Kalender.
- **So bald wie möglich** – der Kunde gibt einen Tag und ein Zeitfenster für einen Rückruf an. Die Buchung hat den Status *Pending*.
- **So bald wie möglich – heute** – dasselbe, nur für heute.

## :material-rocket-launch-outline: Erste Schritte

1. [Installieren Sie die Erweiterung und erstellen Sie Ihre erste Buchungsseite](installation.md).
2. [Verbinden Sie Ihre Kalender](calendar-sources.md).
3. [Binden Sie das Formular auf Ihrer Website ein](website-and-links.md).
4. [Versenden Sie Bestätigungs-E-Mails](emails.md).

!!! tip "Kauf, Preis und Demo"
    [Dubas Booking auf dubas.pro](https://dubas.pro/product/booking-extension/?ref=docs) · Erfordert EspoCRM 8.0+
