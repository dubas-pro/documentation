---
title: Troubleshooting – Dubas Chat
description: Common issues with Dubas Chat and how to solve them.
authors:
    - dubas s.c.
---

# Troubleshooting

## :material-eye-off-outline: The widget does not appear on my site

- Add the site domain to **Allowed domains** on the widget. An empty list blocks embedding everywhere.
- Check that the widget is **Active** and that **Offline mode** is not *Hide widget* outside working hours.
- Open the browser console. A `frame-ancestors` error means the domain is not allowed.

## :material-square-outline: White background around the widget

Browsers paint an opaque background behind an iframe when the color scheme of the page and the frame differ. Current versions set a matching scheme, so this means the page still loads an old `loader.js`:

1. Check what is served: `curl -s https://crm.example.com/client/custom/modules/dubas-chat/widget/loader.js | grep -o "color-scheme:[a-z]*"` should return `color-scheme:light`.
2. If it returns another value, purge `loader.js` in your CDN or add `?v=<number>` to the loader URL in the embed code.

## :material-update: Changes do not show up after an update

- Run **Rebuild** and **Clear Cache**, then hard-refresh the browser.
- Restart PHP-FPM to clear OPcache (Docker: `docker compose restart <app-service>`).
- Purge `loader.js` in your CDN (see [Embedding](embedding.md#caching-and-cdn)).

## :material-speedometer-slow: The whole CRM became slow

Long polling occupies PHP workers. Check `pm.max_children` of your PHP-FPM pool and either set `dubasChatLongPoll` to `0` or increase the pool. See [Configuration](configuration.md#real-time-updates-and-performance).

## :material-account-question-outline: Visitors are not shown in the console

- Enable **Track visitors** on the widget and reload the page with the widget.
- Make sure you are an agent of the widget.
- If the CRM is behind a proxy, configure [trusted proxies](configuration.md#trusted-proxies). Otherwise all visitors share one IP address and quickly hit rate limits.

## :material-timer-off-outline: "Your chat session has expired"

The visitor's session was revoked or the conversation was closed. The visitor can start a new conversation. If it happens immediately for every chat, check that the CRM is up to date and that `siteUrl` matches the address used in the browser.

## :material-robot-confused-outline: The AI assistant does not answer

- Check the n8n execution log. A rejected signature usually means the secret in n8n differs from **HMAC secret** on the widget, the n8n Webhook node does not provide the raw body, or the clocks of the two servers differ by more than 5 minutes.
- The CRM waits 25 seconds. Use the [asynchronous callback](ai-assistant.md#asynchronous-replies) for slow workflows.
- n8n in a private network requires `dubasChatAllowPrivateWebhooks`.
- Check `data/logs` for `DubasChat n8n` entries.

## :material-hook-off: My hook does not run

- Run **Clear Cache** after adding a hook; EspoCRM caches the hook list.
- Check that the namespace and class name match the file path, and that no other hook class for `ChatConversation` has the same short class name.
- Look for `DubasChat event` entries in `data/logs`. Exceptions in hooks are caught and logged there.
- Remember that `info` log messages are not written with the default log level.
- Check the conversation fields `lifecycleEvent` and `lifecycleEventAt` to see which event was recorded last.

## :material-alert-outline: "Content Security Policy … worker-src 'none'" in the browser console

This report-only policy is not sent by EspoCRM or Dubas Chat; it usually comes from a proxy or CDN rule. It does not block anything. To remove the warning, allow `worker-src 'self'` in that policy.

## :material-bell-off-outline: Push notifications do not arrive

- Enable them with the bell button in the console and allow notifications in the browser.
- Push requires HTTPS and a browser that supports service workers.
