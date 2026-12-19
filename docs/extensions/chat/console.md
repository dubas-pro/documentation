---
title: Chat Console – Dubas Chat
description: Handling conversations in the Chat Console: statuses, transfers, identity verification, canned responses, bans and notifications.
authors:
    - dubas s.c.
---

# Chat Console

The Chat Console (`#ChatConsole`) is where agents handle conversations. It requires the **Chat Console** scope in the user's role, and agents see only conversations from widgets where they are listed as agents. Administrators see all widgets.

## :material-inbox-arrow-down-outline: Inbox

The sidebar lists **Open** conversations and **Recent** ones (closed in the last 24 hours). You can search by conversation number (`#12`), visitor name, e-mail or conversation code. When the console tab is in the background, a soft sound reminds you about conversations waiting in the queue.

## :material-account-circle-outline: Your status

At the top of the sidebar you set your status: **Available**, **Away** or **Invisible**. The dot on your avatar shows the current status. Only available agents receive new chats from automatic routing, and widget availability (and the AI assistant's decisions) depends on whether any agent is available.

The bell and speaker buttons control desktop notifications and sounds. If your browser stays inactive for a longer time, your status changes to away automatically.

## :material-list-status: Conversation statuses

| Status | Meaning |
|---|---|
| Bot | The AI assistant is talking to the visitor. |
| Waiting | The visitor waits in the queue for an agent. |
| Active | An agent is handling the conversation. |
| Missed | Nobody accepted the chat in time. The visitor was offered the message form or the assistant. |
| Invited | Created by an agent; the customer has not joined with the code yet. |
| Offline | Created from the offline message form. |
| Closed | Finished. |

Typical flow: `Bot → Waiting → Active → Closed`, or `Waiting → Missed`.

## :material-forum-outline: Handling a conversation

- **Take** a waiting conversation to become its agent.
- **Reply** in the message field. Type `/` followed by a shortcut to insert a [canned response](#canned-responses).
- **Internal notes** are visible only to agents.
- **Attachments** and links to CRM records can be added to messages.
- **Typing preview** shows what the visitor is typing, if enabled on the widget.
- **AI suggestion** asks the AI assistant for a proposed reply, if the widget has the assistant configured.

## :material-page-layout-sidebar-right: Context panel

The panel next to the conversation gives you the full context:

| Tab | Content |
|---|---|
| Details | Visitor data, verification state, suggested and linked CRM records, pre-chat answers, submitted forms, rating. |
| Team | Agents in the conversation, transfer status, colleagues who are online. |
| Session | Current page URL and title, referrer, IP address, browser, location and time zone. |
| Knowledge base | Search articles and send them to the visitor. See [Knowledge base](knowledge-base.md). |
| Related records | CRM records mentioned in the conversation or linked manually by agents, with links to the messages where they appear. |

Links to CRM records pasted into messages (full URLs or `#Entity/view/id`) are detected automatically. Each user sees the record name only if they have access to the record; otherwise the link shows *No access*.

## :material-dots-vertical: Conversation menu (⋮)

| Action | Description |
|---|---|
| Transfer | Pass the conversation to another agent. Depending on *Transfer acceptance*, the target agent may have to accept. |
| Participants | Invite another agent to join the conversation without transferring it. |
| Leave conversation | Leave a conversation you joined as a participant. |
| Send verification code | Sends a one-time code to the e-mail or phone of the CRM record that matches the visitor. |
| Confirm identity | Mark the visitor as verified manually after checking their identity yourself. |
| Send form | Ask the visitor to fill in a [chat form](forms.md). |
| Create ticket | Create a Case or Ticket from the conversation. |
| Hand over to the assistant | Return the conversation to the AI assistant. Available to the agent handling the chat (or an administrator) when the widget has the assistant configured. You leave the conversation. |
| Ignore or block visitor… | Create a [ban](#ignoring-and-blocking). |
| Conversation language | Change the language used for system messages and the AI assistant. |
| Open record | Open the conversation record in EspoCRM. |

## :material-shield-account-outline: Identity and CRM records

The e-mail typed by a visitor is **not trusted**. When it matches an existing Contact, Lead or Account, the record is shown only as a *suggestion*. The conversation is linked to it, and its history becomes visible, only after the identity is confirmed by:

- the verification code (sent from the console),
- a conversation code the agent sent to the record's e-mail,
- the website marking a logged-in user as verified (see [Embedding](embedding.md#logged-in-users)),
- an agent confirming the identity manually.

Delivering verification codes and conversation codes by e-mail or SMS is done by your own hooks. See [Hooks and events](hooks-and-events.md#delivering-codes).

## :material-email-plus-outline: Creating a conversation (invitation)

**Create conversation** starts a chat with an existing Contact or Lead. You choose the widget, write the first message and get a code and a link. The customer opens the link (or types the code in the widget) to join. With a delivery hook in place, the code can be sent to the customer automatically.

## :material-account-eye-outline: Visitors on the site

When **Track visitors** is enabled on a widget, the console shows visitors currently browsing your site and lets you send them a proactive invitation.

## :material-text-box-multiple-outline: Canned responses

*Chat Canned Responses* are reusable messages.

| Field | Description |
|---|---|
| Shortcut | Insert with `/shortcut` in the console. |
| Text | Supports variables: `{{visitor.name}}`, `{{visitor.firstName}}`, `{{visitor.lastName}}`, `{{visitor.email}}`, `{{visitor.country}}`, `{{agent.name}}`, `{{agent.firstName}}`, `{{conversation.number}}`, `{{widget.name}}`, `{{date}}`. |
| Shared | Unchecked: visible only to the owner. |
| Widgets | Empty: available in all widgets. |

## :material-account-switch-outline: Agent aliases

*Chat Agent Aliases* let an agent appear to customers under a different name, title and avatar, for example "Anna – Customer Support". Mark one alias as default. Leave *Widgets* empty to use the alias in all widgets.

## :material-cancel: Ignoring and blocking

A *Chat Ban* restricts a device, an e-mail, an e-mail domain, or an IP address or network (CIDR, for example `1.2.3.0/24`). Bans created from the console menu use the visitor's details from the conversation.

| Mode | Effect |
|---|---|
| Ignore | The visitor can still chat, but their conversations are not announced to agents. |
| Block | The visitor cannot start conversations. |

Leave *Expires* empty for a permanent restriction and *Widgets* empty to apply it to all widgets. Agents can lift only their own bans; global bans are managed by administrators.

!!! warning "IP bans behind a proxy"
    If trusted proxies are not configured, all visitors may appear to come from the same IP address, and an IP ban would block everyone. See [Configuration](configuration.md#trusted-proxies).

## :material-bell-outline: Notifications

- **In EspoCRM**: a notification about each new waiting conversation.
- **Desktop notifications**: shown on every EspoCRM page while EspoCRM is open in a tab.
- **Push notifications**: delivered even when EspoCRM is closed. Enable them with the bell button; the browser asks for permission. Keys are generated automatically on first use.

Only one EspoCRM tab plays sounds and shows desktop notifications, even when you have several tabs open. Push notifications are not sent while you are active in EspoCRM, so you are not alerted twice. Subscriptions of devices that are no longer used are removed automatically, and logging out removes the subscription of that device.
