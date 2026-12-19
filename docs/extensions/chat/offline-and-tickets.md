---
title: Offline Messages and Tickets – Dubas Chat
description: Offline mode, ticket creation from offline messages and missed conversations.
authors:
    - dubas s.c.
---

# Offline messages and tickets

When no agent is available, or outside working hours, the widget follows **Offline mode**:

| Offline mode | Behavior |
|---|---|
| Ticket form | The visitor can leave a message. It becomes a ticket in EspoCRM and a conversation with status *Offline*. |
| Hide widget | The widget is not shown at all. |

If **Bot mode** is *Bot when no agents / outside hours*, the AI assistant talks to the visitor first.

## :material-ticket-outline: Ticket entity

| Field | Description |
|---|---|
| Ticket entity | Entity where tickets are created, for example `Case` or a custom `Ticket` entity. Leave empty to use `Ticket` if it exists, otherwise `Case`. |
| Ticket default values (JSON) | Default field values, for example `{"status": "New", "priority": "Normal"}`. Fields that do not exist are skipped. |
| Assign tickets to / Ticket team | Default assignment. |
| Ticket category field | Name of an Enum or Multi-Enum field on the ticket entity. Its options, translated per language, are shown to visitors as categories. |
| Lead from offline form | **Always a new lead**, or **Reuse an existing lead with this email**. |

Links to Lead, Contact and Account are detected automatically on the ticket entity.

## :material-phone-missed-outline: Missed conversations

If a visitor waits longer than **Accept timeout**, the conversation becomes *missed*. The visitor sees:

- **Continue with the assistant**, if the widget has the AI assistant configured. The conversation returns to the assistant, which can try to help or offer an agent again later.
- **Leave a message**, if *Offline mode* is *Ticket form*.

The form has a minimum fill time and rate limits to reduce spam.
