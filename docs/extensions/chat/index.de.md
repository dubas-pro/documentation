---
title: Dubas Chat für EspoCRM
description: "Dubas Chat ist ein selbst gehosteter Live-Chat für EspoCRM: Website-Widget, Agenten-Konsole, Team-Chat, Portal-Support und optionaler KI-Assistent im CRM."
authors:
    - dubas s.c.
---

# Dubas Chat für EspoCRM

!!! tip "Kauf, Preis und Demo"
    [Chat auf devcrm.it](https://devcrm.it/product/chat/?ref=docs) · Erfordert EspoCRM 10+

## :material-information-outline: Allgemeine Informationen

Dubas Chat ist ein selbst gehosteter Live-Chat für EspoCRM. Besucher sprechen über ein auf Ihrer Website eingebettetes Widget mit Ihrem Team, Agenten antworten in der **Chat Console** direkt in EspoCRM, und alle Unterhaltungen, Nachrichten und Kontaktdaten bleiben in Ihrer eigenen CRM-Datenbank.

Die meisten Chat-Integrationen binden ein SaaS-Widget eines Drittanbieters an das CRM an und synchronisieren die Verläufe nachträglich. Dubas Chat geht den umgekehrten Weg: **Die Unterhaltung liegt ab der ersten Nachricht im CRM.** Besucher, Agent, Kontakt, Account, Ticket, Wissensdatenbank und Audit-Trail sind dieselben Datensätze. Kein externer Dienst speichert Kundendaten, und es gibt keine Synchronisierung, die ausfallen könnte.

## :material-star-outline: Funktionen

| Bereich | Was Sie erhalten |
|---|---|
| [Website-Widget](widgets.md) | Schwebende Chat-Blase, eingebetteter oder ganzseitiger Chat, Formular vor dem Chat, DSGVO-Einwilligung, Upload von Dateien und Screenshots, übersetzte Texte, anpassbare Farben und Größe |
| [Chat Console](console.md) | Posteingang mit Warteschlange, Routing, Weiterleitungen, Textbausteinen, Agenten-Aliasen, Tippvorschau, Desktop- und Push-Benachrichtigungen |
| CRM-Integration | Unterhaltungen verknüpft mit Kontakten, Leads und Accounts, [Tickets](offline-and-tickets.md) (Fall (Case) oder Ticket) aus Offline-Nachrichten, [Formulare](forms.md), die Daten in CRM-Datensätze schreiben |
| Identität | Standardmäßig nicht verifizierte E-Mail-Adresse, Verifizierung per Code, Unterhaltungscodes (Einladungen), automatische Verifizierung angemeldeter Website-Benutzer |
| [KI-Assistent](ai-assistant.md) | Optionaler n8n-Bot mit signierten Anfragen, Übergabe an Agenten, Formularvorschlägen und Antwortvorschlägen für Agenten |
| [Wissensdatenbank](knowledge-base.md) | Artikelsuche im Widget, von Agenten geteilte Artikel |
| [Team-Chat](team-chat.md) | Interner Chat für Mitarbeiter und optional für Portalbenutzer; Live-Support-Chat im EspoCRM-Portal |
| [Sicherheit](security-and-privacy.md) | Liste erlaubter Domains, Ratenbegrenzung, Sperren, Upload-Richtlinie, optionaler ClamAV-Scan, Datenaufbewahrung |
| [Hooks für Entwickler](hooks-and-events.md) | Lebenszyklus-Ereignisse für EspoCRM-Hooks, Workflows und BPM; Zustellung von Codes per E-Mail oder SMS |

## :material-sitemap-outline: Funktionsweise

- **Das Widget wird vom CRM selbst ausgeliefert** (oder von einer eigenen Chat-Domain) und als iframe eingebettet. Die Website hat keinen Zugriff auf CRM-Cookies oder -APIs.
- **Echtzeit ohne zusätzliche Infrastruktur.** Ist der EspoCRM-WebSocket aktiviert, erscheinen Änderungen sofort. Andernfalls greifen Konsole und Widget auf Polling zurück und erhalten Aktualisierungen trotzdem innerhalb weniger Sekunden.
- **Integrationen bremsen den Chat nie aus.** Hooks, Aufrufe des KI-Assistenten und Benachrichtigungen laufen erst nach dem Senden der Antwort, sodass Besucher und Agenten nie darauf warten.
- **Sichere Nebenläufigkeit.** Statusänderungen sind atomar: Klicken zwei Agenten gleichzeitig auf *Take*, kann nur einer von ihnen die Unterhaltung übernehmen.
- **Lebenszyklus-Ereignisse werden protokolliert** – für jede Unterhaltung (wartend, zugewiesen, weitergeleitet, verpasst, verifiziert, geschlossen und mehr), sodass EspoCRM-Workflows, BPM und Ihre eigenen Hooks darauf reagieren können.

## :material-playlist-check: Voraussetzungen

- EspoCRM **10** oder höher.
- PHP **8.3** oder höher mit den Erweiterungen `curl`, `mbstring` und `openssl`.
- Laufender EspoCRM-Cron (geplante Jobs).
- HTTPS auf der CRM-Domain.

## :material-rocket-launch-outline: Erste Schritte

1. [Installieren Sie die Erweiterung](installation.md).
2. [Legen Sie ein Widget an](widgets.md) und tragen Sie Ihre Domain unter **Allowed domains** (erlaubte Domains) ein.
3. [Betten Sie es auf Ihrer Website ein](embedding.md).
4. Geben Sie Agenten Zugriff auf die [Chat Console](console.md).
5. Verbinden Sie optional den [KI-Assistenten](ai-assistant.md).

!!! tip "Kauf, Preis und Demo"
    [Chat auf devcrm.it](https://devcrm.it/product/chat/?ref=docs) · Erfordert EspoCRM 10+
