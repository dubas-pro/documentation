---
title: Security and Privacy – Dubas Chat
description: How Dubas Chat protects your CRM, your responsibilities and GDPR-related settings.
authors:
    - dubas s.c.
---

# Security and privacy

## :material-shield-lock-outline: How the chat protects your CRM

| Area | Protection |
|---|---|
| Public API | Every request from the widget passes a guard: allowed host and origin, per-IP and per-visitor rate limits, bans, upload quota and a minimum form fill time. |
| Framing | The widget page sends a Content Security Policy with a nonce and `frame-ancestors` built from **Allowed domains**. An empty list means the widget cannot be embedded anywhere. |
| Visitor input | Names, subjects and URLs are sanitized and every value is escaped when displayed. Sensitive query parameters are removed from page URLs. |
| Identity | Typed e-mails are untrusted. Existing CRM records are only suggested until the identity is verified; history and record links are available only for verified or newly created records. |
| Sessions | Visitor sessions are bound to the device and revoked after the conversation is closed. |
| Verification codes | 6 digits, stored as HMAC, valid 10 minutes, 5 attempts. |
| Conversation codes | Single use, with failure limits per IP and per widget. |
| Files | Allow-list of file types (no SVG, HTML or Office macros), optional ClamAV scan, signed download links valid about 2 hours, files served as attachments with a sandbox policy. Orphaned uploads are removed. |
| AI assistant | Requests are signed with HMAC and a timestamp; callbacks are verified and replays rejected. Webhook URLs must be HTTPS, cannot point to private addresses (unless allowed), redirects are not followed and responses are capped at 1 MB. |
| Agent API | Every conversation access checks that the agent belongs to the widget. Changing actions require POST. |
| Secrets | The HMAC and identity secrets are visible to administrators only. |
| Push notifications | Implemented without third-party SDKs: VAPID authentication with the private key kept in internal configuration, payloads encrypted per RFC 8291, and only known push services (Google, Mozilla, Microsoft, Apple) accepted as endpoints. |

## :material-clipboard-check-outline: Your responsibilities

- Add only your own domains to **Allowed domains**.
- Configure [trusted proxies](configuration.md#trusted-proxies) and block direct access to the server.
- Keep role access to chat entities at "no" for agents (see [Installation](installation.md#give-agents-access)).
- Select **KB categories** that are meant to be public.
- Never log or store verification codes in your own hooks.

## :material-incognito: Privacy (GDPR)

- **Consent.** Keep **Require GDPR consent** enabled and link your privacy notice in the consent text.
- **Visitor tracking** (presence on the site) requires consent under EU law. Enable **Track visitors** only after the visitor accepts it in your cookie banner.
- **Typing preview** lets agents see unsent text. Mention it in your privacy notice or disable it.
- **Geolocation** sends visitor IPs to an external service only when `dubasChatGeoUrl` is set.
- **Retention.** IP addresses and user agents are anonymized after `dubasChatRetentionDays` (default 180). Visitor presence data is removed after 30 days. This runs in the scheduled job, so cron must be active.
- **AI assistant.** Visitor messages are sent to your n8n instance and from there to the model provider you configure. Include this in your privacy notice and in your data processing agreements.
