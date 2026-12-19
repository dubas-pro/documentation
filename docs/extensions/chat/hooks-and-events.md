---
title: Hooks and Events – Dubas Chat
description: Reacting to conversation lifecycle events with EspoCRM hooks and delivering verification and conversation codes.
authors:
    - dubas s.c.
---

# Hooks and events

Dubas Chat lets you react to conversation events with standard EspoCRM hooks. Put your hooks in `custom/Espo/Custom/Hooks/ChatConversation/` (or in your own module) so that extension updates never overwrite them.

After adding or renaming a hook class, run **Clear Cache**: EspoCRM caches the list of hooks.

## :material-timeline-outline: Lifecycle events

Each lifecycle event saves the conversation (so EspoCRM Workflows and BPM can react to it) and calls the hook method `afterChatEvent`.

```php
<?php

declare(strict_types=1);

namespace Espo\Custom\Hooks\ChatConversation;

use Espo\Core\Utils\Log;
use Espo\ORM\Entity;

class NotifyNewChat
{
    public function __construct(
        private Log $log
    ) {}

    /**
     * @param array<string, mixed> $options
     * @param array<string, mixed> $hookData
     */
    public function afterChatEvent(Entity $entity, array $options, array $hookData): void
    {
        if (!in_array($hookData['event'] ?? null, ['waiting', 'missed'], true)) {
            return;
        }

        $this->log->warning('Chat #' . $entity->get('number') . ' needs an agent');
    }
}
```

| Event | When | Extra `$hookData` |
|---|---|---|
| `started` | A visitor started a new conversation in the widget. | `status` (`Bot`, `Waiting` or `Offline`), `ignored`, `message` |
| `waiting` | The conversation entered the agent queue (directly or from the assistant). | – |
| `missed` | Nobody accepted it in time, or no agent was available at handoff. | – |
| `assigned` | An agent was assigned. | – |
| `joined` | The conversation became active: an agent took it or the customer joined with a code. | – |
| `transferRequested`, `transferred` | Transfer between agents. | – |
| `invited` | An agent created a conversation with a code. | – |
| `verificationRequested`, `verified` | Identity verification. | – |
| `formSubmitted` | The visitor submitted a chat form. | – |
| `banned` | The visitor was ignored or blocked. | – |
| `handedToBot` | An agent handed the conversation to the assistant. | `agentId` |
| `resumedBot` | The visitor continued a missed chat with the assistant. | – |
| `closed` | The conversation was closed. | – |

The last event and its time are also stored on the conversation in the fields `lifecycleEvent` and `lifecycleEventAt`, which is useful for workflows and debugging.

### Good practice

- **Hooks must be fast and must not throw.** Exceptions are caught and logged as `DubasChat event "<event>": …`, but slow code delays the request. Use short timeouts for HTTP calls.
- **Check types.** `number` is an integer, not a string.
- **Treat visitor data as untrusted.** The conversation name contains the name typed by the visitor. Escape or strip it before putting it into HTML, Markdown or chat cards (Teams, Slack).
- **Keep secrets in configuration.** Store webhook URLs and tokens in `data/config.php` and hide them from the browser with `Resources/metadata/app/config.json` (`"level": "system"`), not in code.
- **Log at `warning` level or higher** when debugging. EspoCRM ignores `info` and `debug` with the default log level.

## :material-send-outline: Delivering codes

Dubas Chat does not send e-mails or SMS on its own. When a code must be delivered, it calls a hook and your code decides how to send it:

| Hook method | When | `$hookData` |
|---|---|---|
| `afterVerificationRequested` | An agent sent a verification code. | `code`, `expiresInMinutes`, `conversationId`, `conversationNumber`, `language`, `recordType`, `recordId`, `email`, `phone`, `visitorName`, `visitorEmail`, `agentId`, `agentName`, `trusted`, `result` |
| `afterInviteCreated` | An agent created a conversation for a Contact or Lead. | `code`, `link`, `expiresAt`, `conversationId`, `conversationNumber`, `language`, `recordType`, `recordId`, `email`, `phone`, `customerEmail`, `customerName`, `message`, `agentId`, `agentName`, `result` |

After a successful delivery, call `$hookData['result']->markDelivered($channel, $address, $toRecord)`. Call it **only after the message was actually sent**. `email` and `phone` are the CRM record's addresses; deliver codes only there, never to the address typed by the visitor.

```php
public function afterVerificationRequested(Entity $entity, array $options, array $hookData): void
{
    $email = $hookData['email'] ?? '';

    if (!is_string($email) || $email === '') {
        return;
    }

    $this->sendCodeEmail($email, (string) $hookData['code'], (int) $hookData['expiresInMinutes']);
    $hookData['result']->markDelivered('email', $email, true);
}
```

!!! danger "Never log codes"
    Do not write codes to logs, notes or external systems. Anyone who can read them can verify as the customer.
