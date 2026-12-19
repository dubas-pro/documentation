---
title: Security and Troubleshooting – Dubas Booking
description: Recommended security configuration and solutions to common Dubas Booking issues.
authors:
    - dubas s.c.
---

# Security and Troubleshooting

## :material-shield-lock-outline: Security

Booking pages are public, so the extension is built defensively: public pages never reveal CRM data, every submission is validated on the server, bots are stopped by a captcha and rate limits, double bookings are impossible, and every client link is signed and gives access to one booking only.

Recommended configuration:

- [ ] List your domains in *Domains allowed to embed the form*.
- [ ] Let users see only their own **Calendar Sources** – they contain secret calendar links.
- [ ] Restrict the **Booking details** field (IP address, browser) with Field Level Security and mention this data in your privacy policy.
- [ ] Behind a proxy, set `ipHeader` and `trustedProxies` – see [Settings](settings.md#client-ip-behind-a-proxy).
- [ ] For popular public forms, use Cloudflare Turnstile.
- [ ] Keep the Jwt secret private.

Please report security issues privately [via our form](https://dubas.pro/form/contact).

## :material-calendar-blank-outline: No Free Slots

Open **Availability diagnostics** in the booking type's menu and check:

1. **Users** – the type has *Available users*, and they are active.
2. **Working hours** – the users have a Working Time Calendar covering that day.
3. **Booking hours** of the type – no `off` rule for that day.
4. **Minimum notice** and **Earliest start** – not too far in the future.
5. **Book ahead (days)** – not too small.
6. **All attend** – one always-busy person hides every slot.

## :material-calendar-alert: Busy Times Are Ignored { #busy-times-are-ignored }

1. Run **Availability diagnostics** for that day. Often a different user is free and takes the slot (*One at random*).
2. Open the Calendar Source, click **Sync now** and check *Last error*.
3. If it works only after **Sync now**, EspoCRM cron is not running.
4. The link must be the **secret / published ICS** address of the calendar.
5. Events marked as *Free* and cancelled events do not block slots.

## :material-speedometer: "Too Many Attempts"

A rate limit was reached. While testing, add your IP to `rateLimitWhitelist`. Behind a proxy, configure `ipHeader` and `trustedProxies`.

## :material-timer-off-outline: "The Form Has Expired"

The page was open for more than 6 hours or the form was already submitted. Refreshing the page fixes it.

## :material-eye-off-outline: The Form Does Not Show on My Website

- Your domain is not listed in *Domains allowed to embed the form*.
- Your web server or proxy sends an `X-Frame-Options` header for the booking pages.

## :material-link-off: The Link in the E-mail Has Expired

The booking is *Held* or *Not Held*, the link is older than `manageLinkDays`, or the Jwt secret was changed.

## :material-paperclip-off: No Invitation Attached to the E-mail

The e-mail must contain a booking link from a helper (or have the booking as its Parent), be sent to the client or a guest, and be sent by a user who can see the booking.

## :material-eye-outline: New Fields Are Not Visible

Add them in **Layout Manager**. After installing or upgrading, run **Clear Cache** and **Rebuild**.

## :material-lifebuoy: Still Having Issues?

[Contact us](https://dubas.pro/form/contact) and include the EspoCRM version, the extension version and a description of the problem.
