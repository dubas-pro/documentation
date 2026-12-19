---
title: Settings – Dubas Booking
description: Global Dubas Booking settings in data/config.php, rate limits and translations.
authors:
    - dubas s.c.
---

# Settings

Global settings are set under the `dubasBooking` key in `data/config.php`. Add only the keys you want to change:

```php
'dubasBooking' => [
    'termsUrl' => 'https://example.com/terms',
    'privacyUrl' => 'https://example.com/privacy-policy',
    'publicBaseUrl' => 'https://book.example.com',
],
```

Changes take effect immediately.

## :material-tune: Common Settings

| Key | Default | Description |
|---|---|---|
| `termsUrl`, `privacyUrl` | – | Links to your terms and privacy policy. |
| `publicBaseUrl` | – | Your own booking domain, see [Website and Links](website-and-links.md#your-own-domain). |
| `companyName` | – | Sender name in e-mails and organizer in invitations. |
| `accentColor` | – | Default accent color of all forms. |
| `timeZone` | EspoCRM time zone | Time zone of working and booking hours. |
| `minNoticeHours` | `12` | Default minimum notice (a booking type can override it). |
| `horizonDays` | `60` | Default number of days slots are offered ahead. |
| `stepMinutes` | `30` | Interval of start times, e.g. `15` for 9:00, 9:15, 9:30… |
| `titlePrefixFlexible`, `titlePrefixAsap` | Polish texts | Name prefix of callback requests – set your own texts if your CRM is not in Polish. |
| `leadSource` | `Web Site` | Source of newly created Leads. |
| `manageLinkDays` | `180` | Validity of client self-service links. |
| `manageMinNoticeHours` | `2` | Clients cannot change a booking later than this before it starts. |
| `checkEmailDomain` | `true` | Rejects e-mail addresses whose domain cannot receive e-mail. |
| `captcha` | built-in | Captcha provider for all forms, e.g. `['provider' => 'turnstile', 'siteKey' => '…', 'secretKey' => '…']`. |

Working hours come from EspoCRM's **Working Time Calendar**. If you do not use it, set `workHours`, e.g. `1 => ['08:00', '16:00']` for Monday.

## :material-ip-network-outline: Client IP Behind a Proxy { #client-ip-behind-a-proxy }

If EspoCRM runs behind a reverse proxy or Cloudflare, tell the extension where to find the real client IP:

```php
'ipHeader' => 'X-Forwarded-For',
'trustedProxies' => ['203.0.113.10'],
```

Without this, all clients share the proxy's IP address and its rate limit. Behind Cloudflare, add Cloudflare's IP ranges to `trustedProxies`.

## :material-speedometer: Rate Limits { #rate-limits }

Public pages are protected against abuse:

| Key | Default | Limit |
|---|---|---|
| `rateLimitPerHour` | `5` | Successful bookings per IP address per hour. |
| `rateLimitEmailPerDay` | `3` | Successful bookings per e-mail address per day. |
| `rateLimitWhitelist` | – | IP addresses without limits, e.g. your office or for testing. |

`0` disables a limit. When a limit is reached, the client sees "Too many attempts".

## :material-translate: Languages and Texts

The booking page, the self-service page and the extension's e-mails are available in **Polish** and **English**. The language follows the client's browser unless the form or the link sets it.

| What | Where to change it |
|---|---|
| Booking page texts and messages | **Administration → Label Manager**, scope *Booking*. |
| "What is it about" options | **Entity Manager → Booking Type → field `reasons`**. |
| Form title and texts | In the Booking Form record. |
| E-mails sent by the extension | **Administration → Template Manager**. |

!!! tip "Bilingual website"
    Form texts are in one language. For a bilingual website, create two forms (e.g. `contact` and `contact-en`) with the language forced in the embed code.
