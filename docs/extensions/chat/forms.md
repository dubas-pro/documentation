---
title: Forms – Dubas Chat
description: Pre-chat forms and chat forms sent by agents or the AI assistant during a conversation.
authors:
    - dubas s.c.
---

# Forms

Dubas Chat has two kinds of forms: the **pre-chat form** defined on the widget, and **chat forms** that agents (or the AI assistant) can send during a conversation.

## :material-form-select: Pre-chat form

Set **Pre-chat form fields (JSON)** on the widget. Leave it empty for the default form: first name, last name and e-mail.

```json
[
  {"name": "firstName", "type": "text", "label": "@fieldFirstName", "required": true, "half": true},
  {"name": "lastName", "type": "text", "label": "@fieldLastName", "half": true},
  {"name": "email", "type": "email", "label": "@fieldEmail", "required": true},
  {"name": "category", "type": "select", "label": "Topic", "options": ["sales", "support"]},
  {"name": "message", "type": "textarea", "label": "How can we help?"}
]
```

| Property | Description |
|---|---|
| `name` | Field name. `firstName`, `lastName`, `email`, `phone`, `category` and `message` are recognized and stored on the conversation. |
| `type` | `text`, `email`, `tel`, `select`, `textarea`, `checkbox`. |
| `label` | Text, or a translation key starting with `@`. |
| `required` | Field must be filled in. |
| `half` | Two fields with `half` are shown in one row. |

Translate labels per language in **Texts in other languages → Field labels (JSON)**.

## :material-form-textbox: Chat forms

*Chat Forms* are sent during a conversation, for example to collect a phone number for a callback.

| Field | Description |
|---|---|
| Internal name | Unique name used by agents and by the AI assistant. |
| Title for customer, Message to customer | Shown above the form in the widget. |
| Fields (JSON) | Same format as the pre-chat form, plus types `number` and `date`, and the optional `mapTo` property. |
| Button text | Submit button label. |
| Save to Contact/Lead | Values of fields with `mapTo` (for example `phoneNumber`, `title`, `website`, `addressCity`, `accountName` for Leads) are written into **empty** fields of the Contact or Lead linked to the conversation. |
| Identify customer in CRM | After submission the customer is looked up by e-mail (Contact first, then Lead). If none exists, a new Lead is created and linked. Existing records are only suggested until the identity is verified. The form must contain an e-mail field. |
| Available to the AI assistant | The AI assistant may offer this form. See below. |

The customer can fill in or decline a form. Only one form can be open in a conversation at a time. Submitted values are saved on the conversation and shown to agents.

### Forms offered by the AI assistant

The AI assistant sees only forms that are **active** and have **Available to the AI assistant** checked, and the CRM checks this flag again when the assistant asks to open a form. Enable it only for forms that are safe to show without an agent, such as a callback request. Forms that write to CRM records (*Save to Contact/Lead*, *Identify customer in CRM*) are better left to agents.
