---
title: Installation – Dubas Chat
description: Installing, updating and uninstalling Dubas Chat and giving agents access.
authors:
    - dubas s.c.
---

# Installation

## :material-package-variant-closed: Install the package

1. Go to **Administration → Extensions**.
2. Upload the `dubas-chat-x.y.z.zip` package and click **Install**.
3. Go to **Administration → Rebuild**, then **Administration → Clear Cache**.
4. Reload the browser with a hard refresh (Ctrl+Shift+R).

The installer creates the scheduled job **DubasChat: close stale conversations** that runs every 5 minutes. Make sure EspoCRM cron is running, otherwise stale chats are never closed and data retention is not applied.

!!! warning "Replacing files manually"
    If you update by copying files instead of installing the package, the installer does not run. Create the scheduled job yourself in **Administration → Scheduled Jobs**: job `DubasChatCloseStale`, scheduling `*/5 * * * *`.

## :material-account-key-outline: Give agents access

The Chat Console is controlled by the **Chat Console** scope in roles.

1. Open **Administration → Roles** and edit the role used by your agents.
2. Enable the **Chat Console** scope.
3. Add each agent to the **Agents** panel of every widget they should handle. Administrators see all widgets.

!!! tip "Restrict record access"
    Agents do not need role access to the entities *Chat Conversation*, *Chat Message*, *Chat Participant* or *Chat Visitor*. The console has its own checks based on widget membership. Granting "all" access to these entities in a role lets users read every conversation through the REST API, so keep them at "no" unless you need reports.

## :material-server-network: Behind a reverse proxy

If EspoCRM runs behind a reverse proxy, a container network or Cloudflare, configure trusted proxies so the chat sees the real visitor IP. See [Configuration](configuration.md#trusted-proxies).

## :material-update: Updating

1. Install the new package over the old one.
2. Run **Rebuild** and **Clear Cache**.
3. If you run PHP-FPM with OPcache, restart PHP-FPM (for Docker: `docker compose restart <app-service>`).
4. If your site is behind a CDN, purge the cached `loader.js` or change its `?v=` parameter in the embed code. See [Embedding](embedding.md#caching-and-cdn).

The widget scripts `widget.js` and `widget.css` are versioned automatically and do not need purging.

## :material-delete-outline: Uninstalling

Uninstalling removes the scheduled job and the `data/cache/dubas-chat` directory. Settings stored in `data/config.php` (for example push notification keys) are kept so that a reinstall keeps existing push subscriptions working.
