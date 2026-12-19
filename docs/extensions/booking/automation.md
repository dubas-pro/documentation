---
title: Automation – Dubas Booking
description: React to bookings with Workflows, BPM and webhooks, and find the next free slot with a formula function.
authors:
    - dubas s.c.
---

# Automation

## :material-lightning-bolt-outline: Booking Events

Every important change of a booking is recorded in three read-only fields of the Call or Meeting:

| Field | Values |
|---|---|
| **Booking event** | Created, Rescheduled, Cancelled, Approved, Rejected |
| **Event source** | Client, CRM |
| **Event time** | when it happened |

### Workflows and BPM

- **New bookings** – trigger *After record created*, condition *Booking event* = *Created*.
- **Later changes** – trigger *After record saved*, condition *Event time* **changed** and *Booking event* = the event you want (e.g. *Cancelled*).

Typical uses: send a confirmation after *Created*, a "new time" e-mail after *Rescheduled*, a reminder 24 hours before the start, or a follow-up task after *Cancelled*.

### Webhooks

In **Administration → Webhooks** subscribe to `Call.create` for new bookings and to `Call.fieldUpdate.bookingEventAt` for every later change (use `Meeting.…` for meetings). This lets tools such as n8n or Make send Slack messages, SMS or update other systems.

### Hooks for developers

Developers can also use EspoCRM hooks: `afterBookingCreate`, `afterBookingReschedule`, `afterBookingCancel`, `afterBookingApprove` and `afterBookingReject`. Contact us if you need details.

## :material-calendar-arrow-right: Next Free Slot

The formula function `dubasBooking\nextSlot()` returns the next free time of a booking type, and `dubasBooking\nextSlotUser()` returns a user who is free at that time. Use them to schedule follow-ups automatically:

```text
$start = dubasBooking\nextSlot('onboarding', '2bd 9:00');

if ($start) {
    record\create(
        'Call',
        'name', string\concatenate('Onboarding – ', name),
        'dateStart', $start,
        'dateEnd', datetime\addMinutes($start, 45),
        'parentType', 'Opportunity',
        'parentId', id,
        'assignedUserId', dubasBooking\nextSlotUser('onboarding', '2bd 9:00')
    );
}
```

The second argument means "not earlier than". Examples:

| Value | Not earlier than |
|---|---|
| `4h` | in 4 hours |
| `tomorrow`, `tomorrow 10:00` | tomorrow, optionally at a given time |
| `nbd`, `nbd 9:30` | the next business day |
| `2bd` | in 2 business days |
| `next week` | next Monday |
| `2026-11-20 12:00` | a fixed date and time |

The same offsets can be used in the **Earliest start** field of a booking type.

### On your website

The public address `…/Booking/next?type=consultation` returns the next free slot as JSON, for example to show "Next available: tomorrow 10:30" on your website. It works for public booking types only.
