---
title: Installation and Quick Start – Dubas Booking
description: Install Dubas Booking and create your first booking page in about ten minutes.
authors:
    - dubas s.c.
---

# Installation and Quick Start

## :material-package-variant-closed: Installation

1. Go to **Administration → Extensions**, upload the package you received from us and click **Install**.
2. Go to **Administration → Clear Cache**, then **Administration → Rebuild**.
3. In **Administration → Scheduled Jobs**, check that **Sync calendar sources** is active.

To upgrade, install the new package over the old one and run **Clear Cache** and **Rebuild** again. Your data and settings are kept.

!!! warning "Partial update packages"
    If you receive a package with only the changed files (for example `…-changes.zip`), do **not** install it through *Extensions*. Unzip it into the EspoCRM root folder, overwriting files, then run Clear Cache and Rebuild.

## :material-clipboard-check-outline: After Installation { #after-installation }

- [ ] **Administration → Integrations → Jwt** – enabled, with a secret set.
- [ ] **Roles** – administrators get access to *Booking Type* and *Booking Form*; users get access to their own *Calendar Source* records.
- [ ] **Layout Manager → Call** (and **Meeting**) – add the booking fields you want to see, e.g. *Booking type*, *Booking email*, *Booking phone*, *What is it about*. The extension does not change your layouts.
- [ ] Set the links to your terms and privacy policy (step 4 below).

!!! tip "Jwt secret"
    All links sent to clients are signed using the Jwt secret. Changing it later invalidates every link already sent.

## :material-calendar-plus: Step 1 – Create a Booking Type

Go to **Booking Types → Create**:

| Field | Example |
|---|---|
| Name | Consultation |
| Code | `consultation` |
| Duration (min) | 30 |
| Approval | Automatic |
| Available users | the people who take these calls |
| Allowed contact methods | Phone call, Microsoft Teams |

## :material-form-select: Step 2 – Create a Booking Form

Go to **Booking Forms → Create**:

| Field | Example |
|---|---|
| Name | Website |
| Code | `contact` |
| Title | Book a call with us |
| Booking types | Consultation |

Save and open the **Public link**, for example `https://crm.example.com/api/v1/Booking/contact`.

## :material-calendar-sync-outline: Step 3 – Connect Calendars (Optional)

Each user can add a [Calendar Source](calendar-sources.md) so that busy times from Google, Outlook or iCloud block slots. Without it, the user's EspoCRM working hours and calendar are used.

## :material-file-sign: Step 4 – Set the Consent Links

Add to `data/config.php`:

```php
'dubasBooking' => [
    'termsUrl' => 'https://example.com/terms',
    'privacyUrl' => 'https://example.com/privacy-policy',
],
```

Each form can override them in its *Consent and security* tab.

## :material-test-tube: Step 5 – Make a Test Booking

Open the public link, pick a time and submit the form. In the CRM you will find a new **Call** assigned to a free user and the client linked as an existing Contact or Lead, or as a new Lead.

!!! tip "Testing several bookings in a row"
    By default one IP address can make 5 bookings per hour. While testing, add your IP to `rateLimitWhitelist` – see [Settings](settings.md#rate-limits).
