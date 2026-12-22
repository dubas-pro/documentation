---
title: Hooki i zdarzenia – Dubas Chat
description: Zdarzenia cyklu życia rozmowy w Dubas Chat dla Workflows i BPM w EspoCRM oraz sposób dostarczania kodów weryfikacyjnych i kodów rozmów.
authors:
    - dubas s.c.
---

# Hooki i zdarzenia

Dubas Chat zapisuje każdy ważny moment rozmowy jako zdarzenie cyklu życia. Możesz na nie reagować za pomocą Workflows i BPM w EspoCRM albo własnych hooków EspoCRM.

## :material-timeline-outline: Zdarzenia cyklu życia

Każde zdarzenie cyklu życia zapisuje rozmowę, dzięki czemu Workflows i BPM w EspoCRM mogą na nie reagować.

| Zdarzenie | Kiedy |
|---|---|
| `started` | Odwiedzający rozpoczął nową rozmowę w widżecie. |
| `waiting` | Rozmowa trafiła do kolejki agentów (bezpośrednio lub od asystenta). |
| `missed` | Nikt nie przyjął jej na czas lub żaden agent nie był dostępny przy przekazaniu. |
| `assigned` | Przypisano agenta. |
| `joined` | Rozmowa stała się aktywna: agent ją przejął lub klient dołączył za pomocą kodu. |
| `transferRequested`, `transferred` | Przekazanie rozmowy między agentami. |
| `invited` | Agent utworzył rozmowę z kodem. |
| `verificationRequested`, `verified` | Weryfikacja tożsamości. |
| `formSubmitted` | Odwiedzający wysłał formularz czatu. |
| `banned` | Odwiedzający został zignorowany lub zablokowany. |
| `handedToBot` | Agent przekazał rozmowę asystentowi. |
| `resumedBot` | Odwiedzający kontynuował nieodebraną rozmowę z asystentem. |
| `closed` | Rozmowa została zamknięta. |

Ostatnie zdarzenie i jego czas są zapisywane w rozmowie, w polach `lifecycleEvent` i `lifecycleEventAt`. Używaj ich jako warunków w workflow.

## :material-send-outline: Dostarczanie kodów { #delivering-codes }

Dubas Chat sam nie wysyła e-maili ani SMS-ów. Kody weryfikacyjne i kody rozmów dostarcza hook w Twoim EspoCRM, więc to Ty decydujesz, jakiego kanału i dostawcy użyć. Kody trafiają tylko na adres e-mail lub numer telefonu zapisany w rekordzie CRM, nigdy na adres wpisany przez odwiedzającego.

Jeśli potrzebujesz dostarczania kodów e-mailem lub SMS-em, [skontaktuj się z nami](https://dubas.pro/form/contact), a pomożemy Ci to skonfigurować.

!!! danger "Nigdy nie loguj kodów"
    Nie zapisuj kodów w logach, notatkach ani systemach zewnętrznych. Każdy, kto może je odczytać, może przejść weryfikację jako klient.
