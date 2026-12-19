---
title: Widgets – Dubas Chat
description: Creating and configuring chat widgets: routing, working hours, appearance, texts, languages and features.
authors:
    - dubas s.c.
---

# Widgets

A widget is one chat installation: its look, texts, working hours, agents and behavior. You can have several widgets, for example one per website or per department.

Go to **Chat Widgets** and click **Create**. The public key and the HMAC secret are generated when you save the widget.

## :material-cog-outline: General

| Field | Description |
|---|---|
| Name | Internal name, shown to agents. |
| Active | Inactive widgets are hidden on websites and in the console. |
| Allowed domains | Domains where the widget may be embedded, for example `example.com` or `*.example.com`. **Empty means the widget cannot be framed anywhere** – always add your site. |
| Embed code | Ready-to-paste snippet for your website. See [Embedding](embedding.md). |
| Agents | Users who handle chats from this widget. |
| Available in portals | Portal users of the selected portals can start a support conversation in the *Messages* tab. They are verified and linked to their Contact and Account automatically. |

## :material-call-split: Routing

| Field | Description |
|---|---|
| Routing | **Everyone sees it** – the first agent who takes the chat gets it. **Round robin** – chats are assigned to agents in turn. **Least busy agent** – the agent with the fewest open chats. |
| Max chats per agent | Agents with this many active chats are skipped by automatic assignment. |
| Accept timeout (s) | If nobody accepts the chat within this time, it becomes *missed* and the customer is offered the message form (and the AI assistant, if configured). |
| Auto-close after (min) | Inactive active chats are closed after this time. `0` disables it. |
| Close abandoned chats after (s) | Queued, bot or missed chats are closed when the visitor has not been seen for this long. `0` disables it. |
| Transfer acceptance | Whether the target agent must accept a transfer: never, only when the agent is offline, or always. |
| Transfer acceptance timeout (s) | If the target agent does not respond, the chat stays with the current agent. |
| Save new customers as | Create a **Lead**, a **Contact**, or nothing (only link existing records). |

## :material-clock-outline: Working hours

| Field | Description |
|---|---|
| Open 24/7 | Ignores the schedule. |
| Time zone | Time zone of the schedule. |
| Schedule combination | Use the custom schedule, an EspoCRM working calendar, both (only times allowed by both) or either. |
| Monday … Sunday | Ranges such as `09:00-17:00` or `08:00-12:00,13:00-16:00`. Empty means closed. |
| Days off | Dates in `YYYY-MM-DD` format. |

Outside working hours the widget behaves according to **Offline mode** (see [Offline messages and tickets](offline-and-tickets.md)) or hands the conversation to the AI assistant when **Bot mode** is *Bot when no agents / outside hours*.

## :material-palette-outline: Appearance

| Field | Description |
|---|---|
| Theme | Preset colors or **Custom colors**, which enables the color fields below. |
| Position | Bottom right or bottom left. |
| Font | System, serif or rounded. |
| Corner radius (px) | 0–30. |
| Window width (px) | Width of the window opened from the bubble, 300–640 px. Default 380. |
| Window height (px) | Maximum height of that window, 400–1100 px. It never exceeds the browser window. Default 650. |
| Colors | Primary color, text on primary color, background, text, customer and agent bubbles. |

On screens narrower than 520 px the chat always opens full screen. Visitors can change the text size themselves from the widget menu. The time format (12 or 24 hours) follows the CRM settings.

## :material-translate: Texts and languages

| Field | Description |
|---|---|
| Language of texts | The language in which the texts on the widget record are written, for example `en_US`. |
| Title, Subtitle | Header of the widget. |
| Welcome message | First message shown in a new chat. |
| Offline message | Shown outside working hours. |
| Require GDPR consent / Consent text | Adds a required consent checkbox to the pre-chat form. |

Add other languages in the **Texts in other languages** panel. Each entry (*Chat Widget Locale*) has a language code (the language must be enabled in EspoCRM), its own texts and optional label translations in JSON, for example:

```json
{"firstName": "Vorname", "category.sales": "Vertrieb"}
```

The widget picks the visitor's browser language, or the language from the `data-lang` attribute. Visitors can switch language in the widget.

## :material-form-select: Pre-chat form

**Pre-chat form fields (JSON)** defines what the visitor fills in before the chat starts. Leave it empty for the default form (first name, last name, e-mail). See [Forms](forms.md#pre-chat-form).

## :material-star-outline: Features

| Field | Description |
|---|---|
| Allow file uploads / Allow screenshots | Visitors may attach files or a screenshot of the page. |
| Max file size (MB) | 1–50 MB per file. |
| Knowledge base in widget / KB categories | Shows article search. See [Knowledge base](knowledge-base.md). |
| Meeting booking link | Adds *Book a meeting* to the widget menu (Calendly, Microsoft Bookings, Google Calendar…). |
| Typing preview for agents | Agents see what the visitor is typing before it is sent. Mention this in your privacy notice or turn it off. |
| Track visitors | Shows visitors currently on your site in the console and lets agents invite them to a chat. Requires visitor consent under EU law. |
| Proactive invitation validity (min) | How long an invitation sent by an agent stays visible. |
| Conversation code validity (h) | How long codes for joining a conversation are valid. |

After a conversation ends, visitors can rate it and leave a comment. The rating is shown to agents in the console.

## :material-robot-outline: AI assistant

| Field | Description |
|---|---|
| Bot mode | Disabled, **Bot answers first**, or **Bot when no agents / outside hours**. |
| Bot name | Name shown to visitors. |
| n8n webhook | HTTPS URL of the n8n webhook. |
| HMAC secret | 32–64 characters without spaces, used to sign requests. Leave empty to generate one. Visible to administrators only. |

See [AI assistant (n8n)](ai-assistant.md).

## :material-card-account-details-outline: Identity

| Field | Description |
|---|---|
| Identity verification secret | Optional. Lets your website mark logged-in users as verified. See [Embedding](embedding.md#logged-in-users). |

## :material-content-copy: Duplicating a widget

When you duplicate a widget, the public key and the HMAC secret are not copied. The copy gets new values when saved, so both widgets have separate keys.
