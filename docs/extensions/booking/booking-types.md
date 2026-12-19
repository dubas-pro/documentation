---
title: Booking Types – Dubas Booking
description: Configure what can be booked – duration, availability, approval, assignment and contact methods.
authors:
    - dubas s.c.
---

# Booking Types

A booking type defines *what* can be booked, for example "Consultation, 30 min". Create them in **Booking Types**.

## :material-cog-outline: General

| Field | Description |
|---|---|
| Name, Description, Color | Shown on the booking page. |
| Code | Used in links, e.g. `consultation`. Lowercase letters, digits, `-` and `_`. |
| Public link | Direct link to this type (read only). |
| Active | Inactive types are never offered. |
| List order | Order of types on the booking page. |
| Available without a form | **On**: the type can be booked through its own public link. **Off**: a *private* type, offered only by forms that list it – useful for selected clients. |

## :material-clock-outline: Duration and Availability

| Field | Description |
|---|---|
| Duration (min) | Default length. |
| Durations to choose from | Lets the client choose the length, e.g. 30 or 60 minutes. |
| Minimum notice (h) | How long in advance a booking must be made. |
| Earliest start | Another lower limit, e.g. `tomorrow` or `nbd` (next business day). |
| Book ahead (days) | How far into the future slots are offered. |
| Buffer before / after (min) | Free time required before and after each booking. |
| Booking hours | Narrows working hours for this type only (see below). |

### Booking hours { #booking-hours }

By default a type is available during the working hours of its users. **Booking hours** restrict this further, one rule per line:

```
mon 10:00-13:00
tue-fri 10:00-12:00, 14:00-16:00
sat, sun off
2026-12-24 off
```

Days can be written as `mon`…`sun`, ranges (`mon-fri`), or `weekdays`, `weekend`, `daily`. Specific dates use `YYYY-MM-DD`. Rules only narrow working hours – they never extend them.

## :material-account-check-outline: Approval and Assignment

| Field | Description |
|---|---|
| Approval | **Automatic** – the booking is *Planned* immediately. **Manual** – it stays *Pending* until approved in the CRM. |
| User assignment | **One at random** – a slot is offered when *any* user is free, and one of them gets the booking. **All attend** – a slot is offered only when *everyone* is free. |
| Available users | Who can receive bookings of this type. |
| Created record | **Call** (default) or **Meeting**. Contact us if you need bookings in your own event entity. |
| Call name format | Name of the created record, e.g. `{type} – {lastName}`. |
| Location / link | e.g. a fixed Teams link or an office address – included in e-mails and invitations. |

## :material-form-select: Form Options

| Field | Description |
|---|---|
| Allowed contact methods | **Phone call**, **Microsoft Teams**, **In person**. With one method the client is not asked. |
| Type (what it is about) | Options of the "What is it about" list. Edit them in **Entity Manager → Booking Type → field `reasons`**. |
| "As soon as possible" | Lets the client request a callback within a time window. |
| "As soon as possible – today" | The same, for today only. |
| Guests | The client may add other attendees (Microsoft Teams only). |

## :material-stethoscope: Availability Diagnostics

Administrators can open **Availability diagnostics** from the booking type's menu. For a chosen day it shows the users, their working hours, busy times from each calendar and the slots finally offered. Start here whenever slots are missing or unexpected.
