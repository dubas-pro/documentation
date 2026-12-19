---
title: Bookings in the CRM – Dubas Booking
description: Approve, reject and edit bookings in EspoCRM, handle callback requests and set up roles.
authors:
    - dubas s.c.
---

# Bookings in the CRM

## :material-file-document-outline: What a Booking Creates

Each booking creates a **Call** (or **Meeting**) with:

- the chosen time, status *Planned* or *Pending* and an assigned user;
- the client linked as an existing **Contact** (with their Account) or **Lead**, or a new Lead;
- guests, contact method, "What is it about" and the client's message in the description;
- **Booking details** – everything the client submitted, including consent, IP address and browser.

Existing Contacts and Leads are never overwritten with form data.

## :material-gesture-tap-button: Actions on a Booking

The record menu of a booked Call or Meeting contains:

| Action | Effect |
|---|---|
| **Approve booking** | *Pending* → *Planned*. |
| **Reject booking** | → *Cancelled*. |
| **Ask the client to reschedule** | Sends the client your message with a link to choose a new time. |
| **Resend confirmation** | Sends the confirmation again. |

The last two require e-mails sent by the extension to be enabled.

## :material-pencil-outline: Manual Changes

You can edit a booking like any other call. Changing its date and time is treated as a reschedule, so the next invitation moves the event in the client's calendar. Setting the status to *Held* or *Not Held* disables the client's self-service link.

## :material-clock-alert-outline: Pending Bookings and Callbacks

*Pending* bookings come from types with manual approval and from *As soon as possible* requests. For callback requests, the dates are the client's availability window – call the client within it and set the status to *Held*. Callback requests do not block the calendar.

!!! tip "Useful list filter"
    Status = Pending, Booking type is not empty, sorted by Date start.

## :material-shield-account-outline: Roles

| Entity | Recommended access |
|---|---|
| Booking Type, Booking Form | Administrators: all; others: read or none. |
| Calendar Source | Users: own; administrators: all. |
| Field *Booking details* | Restrict with Field Level Security if only some roles should see IP and browser data. |
