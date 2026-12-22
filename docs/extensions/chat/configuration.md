---
title: Configuration – Dubas Chat
description: Server-wide configuration keys, trusted proxies and real-time performance settings of Dubas Chat.
authors:
    - dubas s.c.
---

# Configuration

Most settings live on the widget. Server-wide settings are keys in `data/config.php` (or `data/config-internal.php`). Keys marked *system* or *admin* are never sent to non-admin users' browsers.

## :material-key-variant: Keys

| Key | Default | Description |
|---|---|---|
| `dubasChatPublicUrl` | `siteUrl` | Base URL used for the widget and API when the chat is served from a dedicated domain (for example `https://chat.example.com`). |
| `dubasChatTrustedProxies` | `[]` | IP addresses or CIDR ranges of reverse proxies whose `X-Forwarded-For` / `CF-Connecting-IP` headers are trusted. See below. |
| `dubasChatRateLimitFactor` | `1.0` | Multiplies all public rate limits. Use `2` to double them. |
| `dubasChatUploadQuotaMb` | `50` | Daily upload quota per visitor, in MB. |
| `dubasChatClamd` | empty | ClamAV daemon address, for example `unix:///run/clamav/clamd.ctl` or `tcp://clamav:3310`. Empty disables scanning. |
| `dubasChatClamdFailClosed` | `false` | `true` rejects uploads when ClamAV is unreachable. |
| `dubasChatAllowPrivateWebhooks` | `false` | Allows the n8n webhook to point to a private IP address (for n8n in the same internal network). |
| `dubasChatGeoUrl` | empty | URL template for IP geolocation, `{ip}` is replaced with the visitor IP. Empty disables lookups. Behind Cloudflare the country is taken from Cloudflare headers without any lookup. |
| `dubasChatRetentionDays` | `180` | After this many days IP addresses and user agents of closed conversations are anonymized. |
| `dubasChatLongPoll` | `0` | Long-polling time in seconds for the agent console (0–25). `0` uses short polling. |
| `dubasChatLongPollVisitor` | as above | Long-polling time for visitors. |
| `dubasChatLongPollMax` | `20` | Maximum number of simultaneous visitor long-poll requests. |
| `dubasChatLongPollPerConversation` | `2` | Maximum long-poll requests per conversation. |
| `dubasChatTeamEditMinutes` | `15` | How long team chat messages can be edited (1–1440). |
| `dubasChatTeamUploadMb` | `10` | Maximum file size in team chat (up to 50). |
| `dubasChatVapidSubject` | outbound e-mail address | Contact sent to push services, `mailto:…` or `https://…`. Push keys are generated automatically. |

## :material-shield-check-outline: Trusted proxies

Rate limits, bans and visitor tracking rely on the visitor IP address. When EspoCRM runs behind a reverse proxy, a container network or Cloudflare, PHP sees the proxy's address instead. List the proxy networks so the real address is read from the forwarded headers. Enter them in `dubasChatTrustedProxies`, for example `172.16.0.0/12`, `10.0.0.0/8` and `192.168.0.0/16`.

!!! danger "Close direct access"
    Forwarded headers can be forged by anyone who reaches your server without passing through the proxy. Make sure the web server accepts traffic only from the proxy: bind published ports to `127.0.0.1`, use a firewall that allows only your proxy (for Cloudflare: its IP ranges), or use a tunnel.

## :material-speedometer: Real-time updates and performance

Without WebSocket, the console and the widget poll the server.

- **Short polling (default).** The console checks for changes every second with a very light request and loads data only when something changed. Hidden tabs check every 10 seconds.
- **Long polling.** Each waiting request occupies one PHP worker for its whole duration. Enable it only when your PHP-FPM pool is large enough, for example `pm.max_children = 20` with `dubasChatLongPoll = 10` and `dubasChatLongPollMax = 6`.

!!! warning "Small PHP-FPM pools"
    Many PHP-FPM images default to `pm.max_children = 5`. With long polling enabled on such a pool, a few open consoles and chats can occupy all workers and make the whole CRM slow.
