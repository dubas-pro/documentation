---
title: Buchungen im CRM – Dubas Booking
description: Buchungen in EspoCRM freigeben, ablehnen und bearbeiten, Rückrufanfragen bearbeiten und Rollen einrichten.
authors:
    - dubas s.c.
---

# Buchungen im CRM

## :material-file-document-outline: Was eine Buchung anlegt

Jede Buchung legt einen **Anruf (Call)** (oder ein **Meeting**) an mit:

- dem gewählten Zeitpunkt, dem Status *Planned* oder *Pending* und einem zugewiesenen Benutzer;
- dem Kunden, verknüpft als bestehender **Kontakt** (mit seinem Account) oder **Lead** bzw. als neuer Lead;
- Gästen, Kontaktweg, „What is it about“ und der Nachricht des Kunden in der Beschreibung;
- **Booking details** – allem, was der Kunde übermittelt hat, einschließlich Einwilligung, IP-Adresse und Browser.

Bestehende Kontakte und Leads werden nie mit Formulardaten überschrieben.

## :material-gesture-tap-button: Aktionen für eine Buchung

Das Menü eines gebuchten Anrufs oder Meetings enthält:

| Aktion | Wirkung |
|---|---|
| **Approve booking** | *Pending* → *Planned*. |
| **Reject booking** | → *Cancelled*. |
| **Ask the client to reschedule** | Sendet dem Kunden Ihre Nachricht mit einem Link zur Wahl eines neuen Termins. |
| **Resend confirmation** | Sendet die Bestätigung erneut. |

Die letzten beiden Aktionen setzen voraus, dass E-Mails durch die Erweiterung aktiviert sind.

## :material-pencil-outline: Manuelle Änderungen

Sie können eine Buchung wie jeden anderen Anruf bearbeiten. Eine Änderung von Datum und Uhrzeit gilt als Verschiebung, sodass die nächste Einladung das Ereignis im Kalender des Kunden verlegt. Wird der Status auf *Held* oder *Not Held* gesetzt, wird der Self-Service-Link des Kunden deaktiviert.

## :material-clock-alert-outline: Ausstehende Buchungen und Rückrufe

Buchungen mit dem Status *Pending* stammen aus Typen mit manueller Freigabe und aus Anfragen „So bald wie möglich“. Bei Rückrufanfragen geben die Daten das Zeitfenster an, in dem der Kunde erreichbar ist – rufen Sie ihn in diesem Zeitraum an und setzen Sie den Status auf *Held*. Rückrufanfragen blockieren den Kalender nicht.

!!! tip "Nützlicher Listenfilter"
    Status = Pending, Booking type ist nicht leer, sortiert nach Date start.

## :material-shield-account-outline: Rollen

| Entität | Empfohlener Zugriff |
|---|---|
| Booking Type, Booking Form | Administratoren: alle; andere: lesen oder kein Zugriff. |
| Calendar Source | Benutzer: eigene; Administratoren: alle. |
| Feld *Booking details* | Mit der Sicherheit auf Feldebene einschränken, wenn nur bestimmte Rollen IP- und Browserdaten sehen sollen. |
