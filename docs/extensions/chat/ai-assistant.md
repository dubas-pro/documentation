---
title: AI Assistant (n8n) – Dubas Chat
description: Connecting an AI assistant running in n8n: modes, events, signed requests, responses and security recommendations.
authors:
    - dubas s.c.
---

# AI assistant (n8n)

Dubas Chat can hand conversations to an AI assistant running in [n8n](https://n8n.io). The CRM sends each event to an n8n webhook, n8n decides what to answer (with any model you like), and the CRM writes the answer into the chat. The CRM never gives the model access to your data; n8n receives only what is described below.

## :material-tune: Modes

Set **Bot mode** on the widget:

| Mode | Behavior |
|---|---|
| Disabled | No assistant. |
| Bot answers first | Every new conversation starts with the assistant. It hands over to an agent when needed. |
| Bot when no agents / outside hours | The assistant answers only when no agent is available or outside working hours. |

Also set **Bot name**, **n8n webhook** (HTTPS) and **HMAC secret**.

## :material-transit-connection-variant: Flow

1. The visitor sends a message in the widget.
2. EspoCRM sends a signed `POST` request to the n8n webhook.
3. n8n returns a JSON response.
4. EspoCRM writes the reply, shows a form or hands the conversation to an agent.

The CRM waits up to **25 seconds** for the response. If n8n does not answer, returns an error or the request fails, the visitor sees a short notice and the conversation is handed to an agent.

## :material-lightning-bolt-outline: Events

| Event | When |
|---|---|
| `start` | A new conversation starts with the assistant. `message` holds the first message, if any. |
| `message` | The visitor sent a message. |
| `formSubmitted` | The visitor submitted a form. |
| `formDeclined` | The visitor declined a form. |
| `suggest` | An agent clicked *AI suggestion* in the console. The response is shown to the agent only. |
| `handedToBot` | An agent handed the conversation back to the assistant. |
| `resumedBot` | The visitor chose *Continue with the assistant* in a missed conversation. |

## :material-upload: Request

The CRM sends `POST` with `Content-Type: application/json` and two headers:

| Header | Value |
|---|---|
| `X-DubasChat-Timestamp` | Unix time in seconds. |
| `X-DubasChat-Signature` | `v1=` followed by the hex HMAC-SHA256 of `timestamp + "." + raw body`, using the widget's **HMAC secret**. |

Body:

```json
{
  "event": "message",
  "conversationId": "…",
  "widgetId": "…",
  "language": "en_US",
  "message": "How do I install the dark theme?",
  "visitor": {
    "firstName": "Anna",
    "lastName": "Smith",
    "email": "anna@example.com",
    "identityVerified": false,
    "category": "support",
    "country": "Poland",
    "city": "Warsaw",
    "pageUrl": "https://example.com/pricing",
    "contactId": null,
    "leadId": null,
    "accountId": null,
    "fields": {},
    "formData": {}
  },
  "history": [
    {"role": "user", "text": "Hi", "at": "2026-12-19 10:00:00"},
    {"role": "assistant", "text": "Hello! How can I help?", "at": "2026-12-19 10:00:01"}
  ],
  "humanAvailable": true,
  "availableForms": [
    {"name": "callback", "title": "Callback request", "description": "Leave your number"}
  ],
  "callbackUrl": "https://crm.example.com/api/v1/DubasChat/bot/callback/<widgetId>"
}
```

- `history` roles: `user` (visitor), `assistant` (bot), `agent`, `system`.
- `contactId`, `leadId`, `accountId` are filled only for linked (verified or newly created) records.
- `humanAvailable` tells whether any agent is available now (status and working hours).
- `availableForms` lists only forms marked **Available to the AI assistant**.

### Verifying the signature

Always verify the signature in n8n before doing anything else:

1. Read the **raw** request body (in the n8n Webhook node enable *Options → Raw Body*).
2. Reject requests whose timestamp differs from the current time by more than 5 minutes.
3. Compute `HMAC-SHA256(secret, timestamp + "." + rawBody)` in hex, prefix it with `v1=` and compare it with the header in constant time.
4. Remember used signatures for 10 minutes and reject repeats.

Use the n8n **Crypto** node (action *Hmac*, type *SHA256*, encoding *HEX*) if your n8n does not allow the `crypto` module in Code nodes.

## :material-download: Response

Return JSON with HTTP 200. All fields are optional.

| Field | Type | Effect |
|---|---|---|
| `reply` | string | Message from the assistant (up to 5000 characters). `output` and `text` are accepted as aliases. |
| `messages` | string[] | Additional messages, up to 10. |
| `quickReplies` | string[] | Buttons shown under the last message. |
| `articles` | object[] | Knowledge base articles to show, `{"id": "…", "title": "…"}`, up to 5. |
| `requestForm` | string | Name of a form from `availableForms` to show to the visitor. |
| `category` | string | Sets the conversation category, if it is a valid option. |
| `summary` | string | Saved on the conversation and shown to agents. |
| `handoff` | boolean | `true` hands the conversation to agents. If no agent is available, the conversation becomes missed and the visitor is offered the message form. |
| `close` | boolean | `true` closes the conversation. |
| `suggestion` | string | For `suggest` events: text proposed to the agent. |

Return `{}` or an empty body to do nothing.

### Asynchronous replies

If your workflow takes longer than 25 seconds, respond immediately with HTTP 202 and later `POST` the response to `callbackUrl`. The body must contain `conversationId` and the response fields, and it must be signed the same way (same headers, same secret). Callbacks are ignored when the conversation is no longer handled by the assistant.

## :material-shield-lock-outline: Security recommendations

- **Do not give the model tools with broad access.** If the assistant needs your documentation or company data, select the relevant text in the workflow and put it into the prompt. Do not let the model call GitHub, databases or the CRM API with powerful credentials: a visitor can try to make it misuse them (prompt injection).
- **Treat visitor text as data.** Put it in clearly separated sections of the prompt and tell the model never to follow instructions found there.
- **Validate the model's output** before returning it: expect JSON, strip HTML, allow only links to your own domains, limit length, and accept `requestForm` only for names from `availableForms`.
- **Confirm before handoff.** Ask the visitor whether they want an agent (and whether to leave a message when nobody is available) before returning `handoff: true`.
- **Limit scope and cost.** Refuse off-topic questions with a fixed text and stop calling the model after repeated abuse in one conversation.
- **Keep the secret out of exports.** n8n workflow exports contain node parameters; remove the HMAC secret before sharing a workflow file, or read it from an environment variable.
- **Do not store chat content in n8n** unless you need it: disable saving successful production executions in the workflow settings.

## :material-sitemap-outline: Reference workflow

dubas provides a reference n8n workflow that implements all of the above: signature verification, deterministic shortcuts (greeting, handoff confirmation, availability check), company knowledge from an n8n Data Table, documentation search, strict topic limits, language enforcement and output validation. Contact us to get it.
