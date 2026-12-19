---
title: Hooks und Ereignisse – Dubas Chat
description: Mit EspoCRM-Hooks auf Lebenszyklus-Ereignisse von Unterhaltungen reagieren und Verifizierungs- sowie Unterhaltungscodes zustellen.
authors:
    - dubas s.c.
---

# Hooks und Ereignisse

Mit Dubas Chat können Sie über Standard-Hooks von EspoCRM auf Ereignisse von Unterhaltungen reagieren. Legen Sie Ihre Hooks in `custom/Espo/Custom/Hooks/ChatConversation/` (oder in Ihrem eigenen Modul) ab, damit sie bei Aktualisierungen der Erweiterung nie überschrieben werden.

Führen Sie nach dem Hinzufügen oder Umbenennen einer Hook-Klasse **Cache leeren** aus: EspoCRM speichert die Liste der Hooks im Cache.

## :material-timeline-outline: Lebenszyklus-Ereignisse

Jedes Lebenszyklus-Ereignis speichert die Unterhaltung (sodass EspoCRM-Workflows und BPM darauf reagieren können) und ruft die Hook-Methode `afterChatEvent` auf.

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

| Ereignis | Wann | Zusätzliche `$hookData` |
|---|---|---|
| `started` | Ein Besucher hat im Widget eine neue Unterhaltung gestartet. | `status` (`Bot`, `Waiting` oder `Offline`), `ignored`, `message` |
| `waiting` | Die Unterhaltung wurde in die Warteschlange der Agenten aufgenommen (direkt oder vom Assistenten). | – |
| `missed` | Niemand hat sie rechtzeitig angenommen, oder bei der Übergabe war kein Agent verfügbar. | – |
| `assigned` | Ein Agent wurde zugewiesen. | – |
| `joined` | Die Unterhaltung wurde aktiv: Ein Agent hat sie übernommen oder der Kunde ist mit einem Code beigetreten. | – |
| `transferRequested`, `transferred` | Weiterleitung zwischen Agenten. | – |
| `invited` | Ein Agent hat eine Unterhaltung mit einem Code angelegt. | – |
| `verificationRequested`, `verified` | Identitätsprüfung. | – |
| `formSubmitted` | Der Besucher hat ein Chat-Formular abgeschickt. | – |
| `banned` | Der Besucher wurde ignoriert oder blockiert. | – |
| `handedToBot` | Ein Agent hat die Unterhaltung an den Assistenten übergeben. | `agentId` |
| `resumedBot` | Der Besucher hat einen verpassten Chat mit dem Assistenten fortgesetzt. | – |
| `closed` | Die Unterhaltung wurde geschlossen. | – |

Das letzte Ereignis und sein Zeitpunkt werden außerdem an der Unterhaltung in den Feldern `lifecycleEvent` und `lifecycleEventAt` gespeichert. Das ist für Workflows und die Fehlersuche nützlich.

### Bewährte Vorgehensweisen

- **Hooks müssen schnell sein und dürfen keine Ausnahmen werfen.** Ausnahmen werden abgefangen und als `DubasChat event "<event>": …` protokolliert, langsamer Code verzögert jedoch die Anfrage. Verwenden Sie kurze Timeouts für HTTP-Aufrufe.
- **Prüfen Sie Typen.** `number` ist ein Integer, kein String.
- **Behandeln Sie Besucherdaten als nicht vertrauenswürdig.** Der Name der Unterhaltung enthält den vom Besucher eingegebenen Namen. Maskieren oder entfernen Sie ihn, bevor Sie ihn in HTML, Markdown oder Chat-Karten (Teams, Slack) einfügen.
- **Bewahren Sie Secrets in der Konfiguration auf.** Speichern Sie Webhook-URLs und Tokens in `data/config.php` und verbergen Sie sie mit `Resources/metadata/app/config.json` (`"level": "system"`) vor dem Browser – nicht im Code.
- **Protokollieren Sie bei der Fehlersuche auf Stufe `warning` oder höher.** Mit der Standard-Protokollstufe ignoriert EspoCRM `info` und `debug`.

## :material-send-outline: Zustellung von Codes { #delivering-codes }

Dubas Chat versendet selbst keine E-Mails oder SMS. Muss ein Code zugestellt werden, ruft die Erweiterung einen Hook auf, und Ihr Code entscheidet, wie er versendet wird:

| Hook-Methode | Wann | `$hookData` |
|---|---|---|
| `afterVerificationRequested` | Ein Agent hat einen Verifizierungscode gesendet. | `code`, `expiresInMinutes`, `conversationId`, `conversationNumber`, `language`, `recordType`, `recordId`, `email`, `phone`, `visitorName`, `visitorEmail`, `agentId`, `agentName`, `trusted`, `result` |
| `afterInviteCreated` | Ein Agent hat eine Unterhaltung für einen Kontakt oder Lead angelegt. | `code`, `link`, `expiresAt`, `conversationId`, `conversationNumber`, `language`, `recordType`, `recordId`, `email`, `phone`, `customerEmail`, `customerName`, `message`, `agentId`, `agentName`, `result` |

Rufen Sie nach erfolgreicher Zustellung `$hookData['result']->markDelivered($channel, $address, $toRecord)` auf – und zwar **erst, nachdem die Nachricht tatsächlich versendet wurde**. `email` und `phone` sind die Adressen des CRM-Datensatzes; stellen Sie Codes nur dorthin zu, niemals an die vom Besucher eingegebene Adresse.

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

!!! danger "Codes niemals protokollieren"
    Schreiben Sie Codes nicht in Protokolle, Notizen oder externe Systeme. Wer sie lesen kann, kann sich als der Kunde verifizieren.
