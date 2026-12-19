---
title: Calendar Sources – Dubas Booking
description: Connect Google, Outlook and iCloud calendars so their busy times block booking slots.
authors:
    - dubas s.c.
---

# Calendar Sources

A **Calendar Source** connects a user's external calendar so that its busy times block booking slots. Events already in the user's EspoCRM calendar (Calls, Meetings) block slots automatically, without any setup.

## :material-plus-circle-outline: Adding a Calendar

1. Go to **Calendar Sources → Create**.
2. Select the **User** whose calendar it is.
3. Paste the **ICS link** of the calendar (see below) and save.
4. Click **Sync now** in the record menu to load it immediately.

A user can have several sources, for example a work and a private calendar. Calendars are synchronized automatically every 5 minutes.

## :material-link-variant: Getting the ICS Link

=== "Google Calendar"

    Calendar settings → *Settings for my calendars* → choose the calendar → **Integrate calendar** → **Secret address in iCal format**.

=== "Outlook / Microsoft 365"

    Outlook on the web → Settings → Calendar → **Shared calendars** → *Publish a calendar* → choose the calendar and at least **Can view when I'm busy** → **Publish** → copy the **ICS** link.

=== "iCloud"

    Calendar app → share the calendar as **Public Calendar** → copy the link.

!!! warning "These links are secret"
    Anyone with the link can read the calendar. Set up roles so that users see only their own Calendar Sources.

## :material-incognito: Privacy

Only start and end times are stored – never event titles, descriptions or attendees. Clients never see why a time is unavailable.

## :material-heart-pulse: Checking a Calendar

The record shows **Last sync**, **Last error** and **Busy times (60 days)**. If busy times are still ignored, see [Troubleshooting](troubleshooting.md#busy-times-are-ignored).
