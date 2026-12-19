---
title: Offline-Nachrichten und Tickets – Dubas Chat
description: Offline-Modus, Anlegen von Tickets aus Offline-Nachrichten und verpasste Unterhaltungen.
authors:
    - dubas s.c.
---

# Offline-Nachrichten und Tickets

Ist kein Agent verfügbar oder liegt der Zeitpunkt außerhalb der Arbeitszeiten, verhält sich das Widget gemäß **Offline mode** (Offline-Modus):

| Offline mode | Verhalten |
|---|---|
| Ticket form | Der Besucher kann eine Nachricht hinterlassen. Daraus werden ein Ticket in EspoCRM und eine Unterhaltung mit dem Status *Offline*. |
| Hide widget | Das Widget wird überhaupt nicht angezeigt. |

Steht **Bot mode** auf *Bot when no agents / outside hours*, spricht zuerst der KI-Assistent mit dem Besucher.

## :material-ticket-outline: Ticket-Entität

| Feld | Beschreibung |
|---|---|
| Ticket entity | Entität, in der Tickets angelegt werden, zum Beispiel `Case` oder eine eigene Entität `Ticket`. Leer lassen, um `Ticket` zu verwenden, falls vorhanden, andernfalls `Case`. |
| Ticket default values (JSON) | Standardwerte der Felder, zum Beispiel `{"status": "New", "priority": "Normal"}`. Nicht vorhandene Felder werden übersprungen. |
| Assign tickets to / Ticket team | Standardzuweisung. |
| Ticket category field | Name eines Enum- oder Multi-Enum-Felds der Ticket-Entität. Seine Optionen werden, pro Sprache übersetzt, den Besuchern als Kategorien angezeigt. |
| Lead from offline form | **Always a new lead** (immer ein neuer Lead) oder **Reuse an existing lead with this email** (bestehenden Lead mit dieser E-Mail-Adresse wiederverwenden). |

Verknüpfungen zu Lead, Kontakt und Account werden an der Ticket-Entität automatisch erkannt.

## :material-phone-missed-outline: Verpasste Unterhaltungen

Wartet ein Besucher länger als **Accept timeout**, wird die Unterhaltung als *missed* (verpasst) markiert. Der Besucher sieht:

- **Continue with the assistant**, wenn am Widget der KI-Assistent konfiguriert ist. Die Unterhaltung geht an den Assistenten zurück, der versuchen kann zu helfen oder später erneut einen Agenten anbietet.
- **Leave a message**, wenn *Offline mode* auf *Ticket form* steht.

Das Formular hat eine Mindestausfülldauer und eine Ratenbegrenzung, um Spam zu reduzieren.
