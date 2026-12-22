---
title: Dubas Chat for EspoCRM
description: "Dubas Chat is a self-hosted live chat for EspoCRM: website widget, agent Chat Console, team chat, portal support and an optional AI assistant in your CRM."
authors:
    - dubas s.c.
---

# Dubas Chat for EspoCRM

!!! tip "Buy, pricing and demo"
    [Chat on devcrm.it](https://devcrm.it/product/chat/?ref=docs) · Requires EspoCRM 10+

## :material-information-outline: General Information

Dubas Chat is a self-hosted live chat for EspoCRM. Visitors talk to your team through a widget embedded on your website, agents answer in the **Chat Console** inside EspoCRM, and every conversation, message and contact detail stays in your own CRM database.

Most chat integrations attach a third-party SaaS widget to the CRM and sync transcripts afterwards. Dubas Chat takes the opposite approach: **the conversation lives in the CRM from the first message**. The visitor, the agent, the Contact, the Account, the ticket, the knowledge base and the audit trail are all the same records. No external service holds customer data, and there is no sync that can break.

## :material-star-outline: Features

| Area | What you get |
|---|---|
| [Website widget](widgets.md) | Floating bubble, inline or full-page chat, pre-chat form, GDPR consent, file and screenshot uploads, translated texts, configurable colors and size |
| [Chat Console](console.md) | Inbox with queue, routing, transfers, canned responses, agent aliases, typing preview, desktop and push notifications |
| CRM integration | Conversations linked to Contacts, Leads and Accounts, [tickets](offline-and-tickets.md) (Case or Ticket) from offline messages, [forms](forms.md) that write data to CRM records |
| Identity | Unverified e-mail by default, verification by code, conversation codes (invitations), automatic verification for logged-in website users |
| [AI assistant](ai-assistant.md) | Optional n8n bot with signed requests, handoff to agents, form proposals and agent suggestions |
| [Knowledge base](knowledge-base.md) | Article search in the widget, articles shared by agents |
| [Team chat](team-chat.md) | Internal chat for employees and, optionally, portal users; live support chat inside the EspoCRM portal |
| [Security](security-and-privacy.md) | Domain allow-list, rate limits, bans, upload policy, optional ClamAV scanning, data retention |
| [Developer hooks](hooks-and-events.md) | Lifecycle events for EspoCRM hooks, Workflows and BPM; delivery of codes by e-mail or SMS |

## :material-sitemap-outline: How It Works

- **The widget is served by the CRM itself** (or from a dedicated chat domain) and embedded as an iframe. The host website never touches CRM cookies or APIs.
- **Real-time without extra infrastructure.** When EspoCRM WebSocket is enabled, updates are instant. Otherwise the console and widget fall back to polling and still receive updates within seconds.
- **Integrations never slow down the chat.** Hooks, AI assistant calls and notifications run after the response is sent, so visitors and agents never wait for them.
- **Safe concurrency.** Status changes are atomic, so two agents clicking *Take* at the same moment can never both get the conversation.
- **Lifecycle events are recorded** on every conversation (waiting, assigned, transferred, missed, verified, closed and more), so EspoCRM Workflows, BPM and your own hooks can react to them.

## :material-playlist-check: Requirements

- EspoCRM **10** or newer.
- PHP **8.3** or newer with the `curl`, `mbstring` and `openssl` extensions.
- EspoCRM cron (scheduled jobs) running.
- HTTPS on the CRM domain.

## :material-rocket-launch-outline: Where to Start

1. [Install the extension](installation.md).
2. [Create a widget](widgets.md) and add your domain to **Allowed domains**.
3. [Embed it on your website](embedding.md).
4. Give agents access to the [Chat Console](console.md).
5. Optionally connect the [AI assistant](ai-assistant.md).

!!! tip "Buy, pricing and demo"
    [Chat on devcrm.it](https://devcrm.it/product/chat/?ref=docs) · Requires EspoCRM 10+
