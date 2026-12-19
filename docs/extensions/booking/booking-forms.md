---
title: Booking Forms – Dubas Booking
description: Configure how booking types are presented – texts, fields, appearance, consent and embedding.
authors:
    - dubas s.c.
---

# Booking Forms

A booking form controls *how* booking types are presented to clients. Create forms in **Booking Forms**. The record has four tabs.

## :material-cog-outline: General

| Field | Description |
|---|---|
| Name, Code | The code is part of the link, e.g. `…/Booking/contact`. |
| Active | An inactive form is not available. |
| Title, Intro text, Message after booking | Texts shown on the booking page. |
| Booking types | Types offered by the form. Empty = all public types. |
| Users | Optionally limits which users can receive bookings from this form. |

## :material-form-textbox: Form Fields

| Field | Description |
|---|---|
| Visible fields | Phone, company, reference number, "What is it about", contact method, guests, additional information. Name and e-mail are always shown. |
| Required fields | Which of the visible fields are mandatory. |
| Confirm email | The client types the address twice. On by default. |
| Custom fields (JSON) | Your own fields, see below. |

### Custom fields

Add your own fields as JSON. Answers are saved in the booking description and can also be copied to a field of the booking or of a newly created Lead:

```json
[
  {"name": "taxId", "label": {"en_US": "Tax ID", "pl_PL": "NIP"}, "type": "varchar", "saveTo": "Lead.cTaxId"},
  {"name": "size", "label": "Company size", "type": "enum", "required": true, "options": ["1-10", "11-50", "51+"]}
]
```

Available types: `varchar`, `text`, `enum`, `bool`, `int`, `url`. Existing Contacts and Leads are never overwritten.

## :material-palette-outline: Appearance

| Field | Description |
|---|---|
| Accent color | Main color of the page and of buttons in e-mails. |
| Default language | Automatic (Polish for Polish browsers, otherwise English), Polish or English. |
| Time format | Automatic, 24h or 12h. |
| Colors – light / dark theme | Optional colors for each theme. Empty fields use the defaults. |

## :material-shield-check-outline: Consent and Security { #consent-and-security }

| Field | Description |
|---|---|
| Terms link, Privacy policy link | Override the global links for this form. |
| Consent in the form | Always, only when links are set, or never. |
| Captcha | Built-in invisible check (default), Cloudflare Turnstile, hCaptcha, reCAPTCHA or none. |
| Domains allowed to embed the form | One per line, e.g. `https://example.com`. **Empty = any website.** |
| Send emails to the client | E-mails sent by the extension itself. Usually off – see [E-mails](emails.md). |

!!! warning "List your domains"
    With an empty *Domains allowed to embed the form* list, any website can embed your form. List your own domains to prevent this.

## :material-format-list-checks: One Form, Several Types

A form with several types shows a type picker. To open it with one type preselected, add the type code to the link: `…/Booking/contact/consultation`.
