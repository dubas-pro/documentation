---
title: Wiadomości offline i zgłoszenia – Dubas Chat
description: Tryb offline, tworzenie zgłoszeń z wiadomości offline i nieodebrane rozmowy.
authors:
    - dubas s.c.
---

# Wiadomości offline i zgłoszenia

Gdy żaden agent nie jest dostępny lub poza godzinami pracy widżet działa zgodnie z ustawieniem **Offline mode** (tryb offline):

| Offline mode | Zachowanie |
|---|---|
| Ticket form | Odwiedzający może zostawić wiadomość. Staje się ona zgłoszeniem w EspoCRM oraz rozmową ze statusem *Offline*. |
| Hide widget | Widżet w ogóle się nie wyświetla. |

Jeśli **Bot mode** ma wartość *Bot when no agents / outside hours*, z odwiedzającym najpierw rozmawia asystent AI.

## :material-ticket-outline: Encja zgłoszeń

| Pole | Opis |
|---|---|
| Ticket entity | Encja, w której tworzone są zgłoszenia, na przykład `Case` lub własna encja `Ticket`. Pozostaw puste, aby użyć `Ticket`, jeśli istnieje, a w przeciwnym razie `Case`. |
| Ticket default values (JSON) | Domyślne wartości pól, na przykład `{"status": "New", "priority": "Normal"}`. Nieistniejące pola są pomijane. |
| Assign tickets to / Ticket team | Domyślne przypisanie. |
| Ticket category field | Nazwa pola typu Enum lub Multi-Enum w encji zgłoszeń. Jego opcje, przetłumaczone na poszczególne języki, są wyświetlane odwiedzającym jako kategorie. |
| Lead from offline form | **Always a new lead** (zawsze nowy Potencjalny klient) lub **Reuse an existing lead with this email** (użyj istniejącego Potencjalnego klienta z tym adresem e-mail). |

Relacje z Potencjalnym klientem (Lead), Kontaktem i Kontem są wykrywane w encji zgłoszeń automatycznie.

## :material-phone-missed-outline: Nieodebrane rozmowy

Jeśli odwiedzający czeka dłużej niż **Accept timeout**, rozmowa otrzymuje status *missed* (nieodebrana). Odwiedzający widzi:

- **Continue with the assistant**, jeśli widżet ma skonfigurowanego asystenta AI. Rozmowa wraca do asystenta, który może spróbować pomóc lub później ponownie zaproponować agenta.
- **Leave a message**, jeśli *Offline mode* ma wartość *Ticket form*.

Formularz ma minimalny czas wypełniania i limity żądań, które ograniczają spam.
