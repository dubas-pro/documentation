---
title: Dubas Chat dla EspoCRM
description: "Dubas Chat to czat na żywo dla EspoCRM we własnej infrastrukturze: widżet na stronę, konsola agenta, czat zespołowy, obsługa portalu i opcjonalny asystent AI."
authors:
    - dubas s.c.
---

# Dubas Chat dla EspoCRM

!!! tip "Zakup, cena i demo"
    [Chat w devcrm.it](https://devcrm.it/pl/product/chat/?ref=docs) · Wymaga EspoCRM 10+

## :material-information-outline: Informacje ogólne

Dubas Chat to czat na żywo dla EspoCRM, działający na Twoim własnym serwerze. Odwiedzający rozmawiają z Twoim zespołem przez widżet osadzony na stronie internetowej, agenci odpowiadają w **Chat Console** wewnątrz EspoCRM, a każda rozmowa, wiadomość i dane kontaktowe pozostają w Twojej bazie danych CRM.

Większość integracji czatu dołącza do CRM zewnętrzny widżet SaaS i dopiero później synchronizuje zapisy rozmów. Dubas Chat działa odwrotnie: **rozmowa istnieje w CRM od pierwszej wiadomości**. Odwiedzający, agent, Kontakt, Konto, zgłoszenie, baza wiedzy i historia zmian to te same rekordy. Żadna zewnętrzna usługa nie przechowuje danych klientów i nie ma synchronizacji, która mogłaby przestać działać.

## :material-star-outline: Funkcjonalności

| Obszar | Co otrzymujesz |
|---|---|
| [Widżet na stronę](widgets.md) | Pływający dymek, czat osadzony w treści lub na całą stronę, formularz przed rozmową, zgoda RODO, przesyłanie plików i zrzutów ekranu, tłumaczone teksty, konfigurowalne kolory i rozmiar |
| [Chat Console](console.md) | Skrzynka z kolejką, przydzielanie rozmów, przekazywanie, gotowe odpowiedzi, aliasy agentów, podgląd pisania, powiadomienia na pulpicie i powiadomienia push |
| Integracja z CRM | Rozmowy powiązane z Kontaktami, Potencjalnymi klientami (Lead) i Kontami, [zgłoszenia](offline-and-tickets.md) (Case lub Ticket) z wiadomości offline, [formularze](forms.md) zapisujące dane w rekordach CRM |
| Tożsamość | Domyślnie niezweryfikowany e-mail, weryfikacja kodem, kody rozmów (zaproszenia), automatyczna weryfikacja użytkowników zalogowanych na Twojej stronie |
| [Asystent AI](ai-assistant.md) | Opcjonalny bot w n8n z podpisanymi żądaniami, przekazywaniem rozmów agentom, proponowaniem formularzy i podpowiedziami dla agentów |
| [Baza wiedzy](knowledge-base.md) | Wyszukiwanie artykułów w widżecie, artykuły udostępniane przez agentów |
| [Czat zespołowy](team-chat.md) | Wewnętrzny czat dla pracowników i opcjonalnie użytkowników portalu; czat wsparcia na żywo w portalu EspoCRM |
| [Bezpieczeństwo](security-and-privacy.md) | Lista dozwolonych domen, limity żądań, blokady, zasady przesyłania plików, opcjonalne skanowanie ClamAV, retencja danych |
| [Hooki dla programistów](hooks-and-events.md) | Zdarzenia cyklu życia rozmowy dla hooków EspoCRM, Workflows i BPM; dostarczanie kodów e-mailem lub SMS-em |

## :material-sitemap-outline: Jak to działa

- **Widżet jest serwowany przez sam CRM** (lub z osobnej domeny czatu) i osadzany jako iframe. Strona, na której go umieszczasz, nigdy nie ma dostępu do ciasteczek ani API CRM.
- **Czas rzeczywisty bez dodatkowej infrastruktury.** Gdy w EspoCRM włączony jest WebSocket, aktualizacje pojawiają się natychmiast. W przeciwnym razie konsola i widżet przechodzą na odpytywanie serwera (polling) i nadal otrzymują zmiany w ciągu kilku sekund.
- **Integracje nigdy nie spowalniają czatu.** Hooki, wywołania asystenta AI i powiadomienia są wykonywane po wysłaniu odpowiedzi, więc odwiedzający i agenci nigdy na nie nie czekają.
- **Bezpieczna współbieżność.** Zmiany statusu są atomowe, więc dwóch agentów klikających *Take* w tej samej chwili nigdy nie otrzyma tej samej rozmowy.
- **Zdarzenia cyklu życia są rejestrowane** w każdej rozmowie (oczekiwanie, przydzielenie, przekazanie, nieodebranie, weryfikacja, zamknięcie i inne), dzięki czemu Workflows i BPM w EspoCRM oraz Twoje własne hooki mogą na nie reagować.

## :material-playlist-check: Wymagania

- EspoCRM w wersji **10** lub nowszej.
- PHP **8.3** lub nowszy z rozszerzeniami `curl`, `mbstring` i `openssl`.
- Działający cron EspoCRM (zaplanowane zadania).
- HTTPS w domenie CRM.

## :material-rocket-launch-outline: Od czego zacząć

1. [Zainstaluj rozszerzenie](installation.md).
2. [Utwórz widżet](widgets.md) i dodaj swoją domenę w polu **Allowed domains** (dozwolone domeny).
3. [Osadź go na swojej stronie](embedding.md).
4. Nadaj agentom dostęp do [Chat Console](console.md).
5. Opcjonalnie podłącz [asystenta AI](ai-assistant.md).

!!! tip "Zakup, cena i demo"
    [Chat w devcrm.it](https://devcrm.it/pl/product/chat/?ref=docs) · Wymaga EspoCRM 10+
