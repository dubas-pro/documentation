---
title: Hooks und Ereignisse – Dubas Chat
description: Lebenszyklus-Ereignisse von Unterhaltungen in Dubas Chat für EspoCRM-Workflows und BPM sowie die Zustellung von Verifizierungs- und Unterhaltungscodes.
authors:
    - dubas s.c.
---

# Hooks und Ereignisse

Dubas Chat speichert jeden wichtigen Moment einer Unterhaltung als Lebenszyklus-Ereignis. Darauf können Sie mit EspoCRM-Workflows, BPM oder eigenen EspoCRM-Hooks reagieren.

## :material-timeline-outline: Lebenszyklus-Ereignisse

Jedes Lebenszyklus-Ereignis speichert die Unterhaltung, sodass EspoCRM-Workflows und BPM darauf reagieren können.

| Ereignis | Wann |
|---|---|
| `started` | Ein Besucher hat im Widget eine neue Unterhaltung gestartet. |
| `waiting` | Die Unterhaltung wurde in die Warteschlange der Agenten aufgenommen (direkt oder vom Assistenten). |
| `missed` | Niemand hat sie rechtzeitig angenommen, oder bei der Übergabe war kein Agent verfügbar. |
| `assigned` | Ein Agent wurde zugewiesen. |
| `joined` | Die Unterhaltung wurde aktiv: Ein Agent hat sie übernommen oder der Kunde ist mit einem Code beigetreten. |
| `transferRequested`, `transferred` | Weiterleitung zwischen Agenten. |
| `invited` | Ein Agent hat eine Unterhaltung mit einem Code angelegt. |
| `verificationRequested`, `verified` | Identitätsprüfung. |
| `formSubmitted` | Der Besucher hat ein Chat-Formular abgeschickt. |
| `banned` | Der Besucher wurde ignoriert oder blockiert. |
| `handedToBot` | Ein Agent hat die Unterhaltung an den Assistenten übergeben. |
| `resumedBot` | Der Besucher hat einen verpassten Chat mit dem Assistenten fortgesetzt. |
| `closed` | Die Unterhaltung wurde geschlossen. |

Das letzte Ereignis und sein Zeitpunkt werden an der Unterhaltung in den Feldern `lifecycleEvent` und `lifecycleEventAt` gespeichert. Nutzen Sie sie als Bedingungen in Workflows.

## :material-send-outline: Zustellung von Codes { #delivering-codes }

Dubas Chat versendet selbst keine E-Mails oder SMS. Verifizierungs- und Unterhaltungscodes werden über einen Hook in Ihrem EspoCRM zugestellt, sodass Sie Kanal und Anbieter selbst wählen. Codes werden nur an die E-Mail-Adresse oder Telefonnummer des CRM-Datensatzes zugestellt, niemals an eine vom Besucher eingegebene Adresse.

Wenn Sie die Zustellung von Codes per E-Mail oder SMS benötigen, [kontaktieren Sie uns](https://dubas.pro/form/contact) – wir helfen Ihnen bei der Einrichtung.

!!! danger "Codes niemals protokollieren"
    Schreiben Sie Codes nicht in Logs, Notizen oder externe Systeme. Wer sie lesen kann, kann sich als der Kunde verifizieren.
