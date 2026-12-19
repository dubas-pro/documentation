---
title: E-mails and Client Self-Service – Dubas Booking
description: Send booking confirmations with reschedule and cancel buttons and calendar invitations, and let clients manage their bookings.
authors:
    - dubas s.c.
---

# E-mails and Client Self-Service

## :material-email-edit-outline: Your Own E-mails (Recommended)

Create an **Email Template** for the **Call** entity (or Meeting) and send it with a Workflow, BPM or manually. These helpers insert booking-specific content:

| Helper | Output |
|---|---|
| `{{bookingDateTime 'full'}}` | Date and time in the client's time zone and language. |
| `{{bookingButton 'reschedule' label="Reschedule"}}` | A button for rescheduling. Use `'cancel'` for cancelling. |
| `{{bookingUrl 'manage'}}` | Link to the client's booking page. Also `'reschedule'`, `'cancel'`, `'ics'`, `'google'`, `'outlook'`, `'book'`. |

Example confirmation:

```handlebars
<p>Hello {{bookingName}},</p>
<p>we confirm your call: <b>{{bookingDateTime 'full'}}</b>.</p>
<p>
  {{bookingButton 'reschedule' label="Reschedule"}}
  {{bookingButton 'cancel' label="Cancel" outline=true}}
</p>
```

The client's language is stored in the **Client language** field, so you can prepare one template per language and choose it in the Workflow.

## :material-calendar-import: Calendar Invitations

When an e-mail about a booking is sent to the client or a guest, an `.ics` invitation is attached automatically. After rescheduling, the invitation moves the event in the client's calendar; after cancellation, it removes it.

## :material-email-outline: E-mails Sent by the Extension

If you prefer not to build your own templates, enable **Send emails to the client** in the booking form. The extension then sends e-mails for a new booking, approval, rescheduling and cancellation. You can edit their texts in **Administration → Template Manager** (templates named *Booking: …*).

## :material-calendar-edit: Client Self-Service

Every booking has a personal link that lets the client see, **reschedule** or **cancel** it without logging in. Put it into your e-mails with the helpers above.

- **Rescheduling** updates the existing booking. If the original user is not free at the new time, another available user takes it over.
- **Cancelling** sets the status to *Cancelled* and adds the client's reason to the description.
- The assigned user receives a CRM notification about every change made by the client.

| Restriction | Default |
|---|---|
| No changes shortly before the start | 2 hours (`manageMinNoticeHours`) |
| Link validity | 180 days (`manageLinkDays`) |
| After the booking is *Held* or *Not Held* | the link stops working |

!!! note "Treat the link like a password"
    Anyone who has the link can change that one booking. Changing the Jwt secret invalidates all links already sent.
