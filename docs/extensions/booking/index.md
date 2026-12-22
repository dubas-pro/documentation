---
title: Dubas Booking for EspoCRM
description: "Dubas Booking adds public booking pages to EspoCRM: clients pick a time from your team's real availability and a Call or Meeting is created in the CRM."
authors:
    - dubas s.c.
---

# Dubas Booking for EspoCRM

!!! tip "Buy, pricing and demo"
    [Dubas Booking on dubas.pro](https://dubas.pro/product/booking-extension/?ref=docs) · Requires EspoCRM 8.0+

## :material-information-outline: General Information

**Dubas Booking** adds public booking pages to EspoCRM. A client opens a link or a form embedded on your website, picks a time from your team's real availability and fills in a short form. A **Call** (or **Meeting**) is then created in the CRM and linked to the right Contact or Lead. The client can later reschedule or cancel through a secure link in their e-mail.

## :material-star-outline: Features

- **Booking page** – responsive page that works from a narrow sidebar to a full screen, with time zones, 12h/24h format, light and dark theme, your colors and Polish or English texts.
- **Real availability** – free slots come from EspoCRM working hours, events already in the EspoCRM calendar and your Google, Outlook or iCloud calendars.
- **CRM records** – each booking creates a Call or Meeting with the client linked as a Contact or Lead.
- **Client self-service** – clients reschedule or cancel without logging in.
- **E-mails and invitations** – your own e-mail templates with reschedule and cancel buttons and automatic `.ics` calendar invitations.
- **Automation** – Workflows, BPM and webhooks react to new, rescheduled and cancelled bookings; a formula function finds the next free slot.
- **Cal.com-compatible links** – existing Cal.com links keep working after you switch.

## :material-playlist-check: Requirements

- EspoCRM **8.0** or newer.
- PHP **8.1** or newer.
- EspoCRM cron running.
- The **Jwt** integration enabled in EspoCRM (used to sign links sent to clients).

## :material-book-open-variant: Concepts

| Term | Meaning |
|---|---|
| **Booking Type** | *What* can be booked: duration, who takes it, approval, available hours. For example "Consultation, 30 min". |
| **Booking Form** | *How* it is presented: texts, fields, colors, consent. One form can offer several booking types. |
| **Calendar Source** | A user's external calendar (Google, Outlook, iCloud) whose busy times block slots. |
| **Booking** | The Call or Meeting created in EspoCRM when a client books. |

Clients can book in three modes:

- **Slot** – an exact time. The booking blocks the calendar.
- **As soon as possible** – the client gives a day and a time window for a callback. The booking is *Pending*.
- **As soon as possible – today** – the same, for today only.

## :material-rocket-launch-outline: Where to Start

1. [Install the extension and create your first booking page](installation.md).
2. [Connect your calendars](calendar-sources.md).
3. [Put the form on your website](website-and-links.md).
4. [Send confirmation e-mails](emails.md).

!!! tip "Buy, pricing and demo"
    [Dubas Booking on dubas.pro](https://dubas.pro/product/booking-extension/?ref=docs) · Requires EspoCRM 8.0+
