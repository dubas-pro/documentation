---
title: Hooki i zdarzenia – Dubas Chat
description: Reagowanie na zdarzenia cyklu życia rozmowy za pomocą hooków EspoCRM oraz dostarczanie kodów weryfikacyjnych i kodów rozmów.
authors:
    - dubas s.c.
---

# Hooki i zdarzenia

Dubas Chat pozwala reagować na zdarzenia rozmów za pomocą standardowych hooków EspoCRM. Umieszczaj swoje hooki w `custom/Espo/Custom/Hooks/ChatConversation/` (lub we własnym module), aby aktualizacje rozszerzenia nigdy ich nie nadpisały.

Po dodaniu lub zmianie nazwy klasy hooka uruchom **Wyczyść pamięć podręczną**: EspoCRM przechowuje listę hooków w pamięci podręcznej.

## :material-timeline-outline: Zdarzenia cyklu życia

Każde zdarzenie cyklu życia zapisuje rozmowę (dzięki czemu Workflows i BPM w EspoCRM mogą na nie reagować) i wywołuje metodę hooka `afterChatEvent`.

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

| Zdarzenie | Kiedy | Dodatkowe `$hookData` |
|---|---|---|
| `started` | Odwiedzający rozpoczął nową rozmowę w widżecie. | `status` (`Bot`, `Waiting` lub `Offline`), `ignored`, `message` |
| `waiting` | Rozmowa trafiła do kolejki agentów (bezpośrednio lub od asystenta). | – |
| `missed` | Nikt nie przyjął jej na czas lub żaden agent nie był dostępny przy przekazaniu. | – |
| `assigned` | Przypisano agenta. | – |
| `joined` | Rozmowa stała się aktywna: agent ją przejął lub klient dołączył za pomocą kodu. | – |
| `transferRequested`, `transferred` | Przekazanie rozmowy między agentami. | – |
| `invited` | Agent utworzył rozmowę z kodem. | – |
| `verificationRequested`, `verified` | Weryfikacja tożsamości. | – |
| `formSubmitted` | Odwiedzający wysłał formularz czatu. | – |
| `banned` | Odwiedzający został zignorowany lub zablokowany. | – |
| `handedToBot` | Agent przekazał rozmowę asystentowi. | `agentId` |
| `resumedBot` | Odwiedzający kontynuował nieodebraną rozmowę z asystentem. | – |
| `closed` | Rozmowa została zamknięta. | – |

Ostatnie zdarzenie i jego czas są też zapisywane w rozmowie, w polach `lifecycleEvent` i `lifecycleEventAt`, co przydaje się w workflow i przy debugowaniu.

### Dobre praktyki

- **Hooki muszą być szybkie i nie mogą rzucać wyjątków.** Wyjątki są przechwytywane i logowane jako `DubasChat event "<event>": …`, ale wolny kod opóźnia żądanie. Używaj krótkich limitów czasu dla wywołań HTTP.
- **Sprawdzaj typy.** `number` jest liczbą całkowitą, a nie ciągiem znaków.
- **Traktuj dane odwiedzającego jako niezaufane.** Nazwa rozmowy zawiera imię wpisane przez odwiedzającego. Zabezpiecz je (escape) lub oczyść, zanim umieścisz je w HTML, Markdown lub kartach czatu (Teams, Slack).
- **Przechowuj sekrety w konfiguracji.** Adresy URL webhooków i tokeny trzymaj w `data/config.php` i ukrywaj je przed przeglądarką za pomocą `Resources/metadata/app/config.json` (`"level": "system"`), a nie w kodzie.
- **Podczas debugowania loguj na poziomie `warning` lub wyższym.** Przy domyślnym poziomie logowania EspoCRM ignoruje `info` i `debug`.

## :material-send-outline: Dostarczanie kodów { #delivering-codes }

Dubas Chat sam nie wysyła e-maili ani SMS-ów. Gdy trzeba dostarczyć kod, wywołuje hook, a Twój kod decyduje, jak go wysłać:

| Metoda hooka | Kiedy | `$hookData` |
|---|---|---|
| `afterVerificationRequested` | Agent wysłał kod weryfikacyjny. | `code`, `expiresInMinutes`, `conversationId`, `conversationNumber`, `language`, `recordType`, `recordId`, `email`, `phone`, `visitorName`, `visitorEmail`, `agentId`, `agentName`, `trusted`, `result` |
| `afterInviteCreated` | Agent utworzył rozmowę dla Kontaktu lub Potencjalnego klienta (Lead). | `code`, `link`, `expiresAt`, `conversationId`, `conversationNumber`, `language`, `recordType`, `recordId`, `email`, `phone`, `customerEmail`, `customerName`, `message`, `agentId`, `agentName`, `result` |

Po udanym dostarczeniu wywołaj `$hookData['result']->markDelivered($channel, $address, $toRecord)`. Wywołuj tę metodę **dopiero po faktycznym wysłaniu wiadomości**. `email` i `phone` to adresy z rekordu CRM; dostarczaj kody tylko na nie, nigdy na adres wpisany przez odwiedzającego.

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

!!! danger "Nigdy nie loguj kodów"
    Nie zapisuj kodów w logach, notatkach ani systemach zewnętrznych. Każdy, kto może je odczytać, może przejść weryfikację jako klient.
