---
title: Hooks and Events – Dubas Chat
description: Conversation lifecycle events in Dubas Chat for EspoCRM Workflows and BPM, and how verification and conversation codes are delivered.
authors:
    - dubas s.c.
---

# Hooks and events

Dubas Chat records every important moment of a conversation as a lifecycle event. You can react to these events with EspoCRM Workflows, BPM or your own EspoCRM hooks.

## :material-timeline-outline: Lifecycle events

Each lifecycle event saves the conversation, so EspoCRM Workflows and BPM can react to it.

| Event | When |
|---|---|
| `started` | A visitor started a new conversation in the widget. |
| `waiting` | The conversation entered the agent queue (directly or from the assistant). |
| `missed` | Nobody accepted it in time, or no agent was available at handoff. |
| `assigned` | An agent was assigned. |
| `joined` | The conversation became active: an agent took it or the customer joined with a code. |
| `transferRequested`, `transferred` | Transfer between agents. |
| `invited` | An agent created a conversation with a code. |
| `verificationRequested`, `verified` | Identity verification. |
| `formSubmitted` | The visitor submitted a chat form. |
| `banned` | The visitor was ignored or blocked. |
| `handedToBot` | An agent handed the conversation to the assistant. |
| `resumedBot` | The visitor continued a missed chat with the assistant. |
| `closed` | The conversation was closed. |

The last event and its time are stored on the conversation in the fields `lifecycleEvent` and `lifecycleEventAt`. Use them as conditions in workflows.

## :material-send-outline: Delivering codes { #delivering-codes }

Dubas Chat does not send e-mails or SMS on its own. Verification codes and conversation codes are delivered by a hook in your EspoCRM, so you decide which channel and provider to use. Codes are delivered only to the e-mail address or phone number stored on the CRM record, never to an address typed by the visitor.

If you need code delivery by e-mail or SMS, [contact us](https://dubas.pro/form/contact) and we will help you set it up.

!!! danger "Never log codes"
    Do not write codes to logs, notes or external systems. Anyone who can read them can verify as the customer.
