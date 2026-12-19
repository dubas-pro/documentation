---
title: Chat Console – Dubas Chat
description: Obsługa rozmów w Chat Console – statusy, przekazywanie, weryfikacja tożsamości, gotowe odpowiedzi, blokady i powiadomienia.
authors:
    - dubas s.c.
---

# Chat Console

Chat Console (`#ChatConsole`) to miejsce, w którym agenci obsługują rozmowy. Wymaga zakresu **Chat Console** w roli użytkownika, a agenci widzą tylko rozmowy z widżetów, w których są wpisani jako agenci. Administratorzy widzą wszystkie widżety.

## :material-inbox-arrow-down-outline: Skrzynka

Panel boczny zawiera rozmowy **Open** (otwarte) i **Recent** (zamknięte w ciągu ostatnich 24 godzin). Możesz wyszukiwać po numerze rozmowy (`#12`), nazwie odwiedzającego, adresie e-mail lub kodzie rozmowy. Gdy karta konsoli jest w tle, cichy dźwięk przypomina o rozmowach oczekujących w kolejce.

## :material-account-circle-outline: Twój status

Na górze panelu bocznego ustawiasz swój status: **Available** (dostępny), **Away** (zaraz wracam) lub **Invisible** (niewidoczny). Kropka na Twoim awatarze pokazuje aktualny status. Tylko dostępni agenci otrzymują nowe rozmowy z automatycznego przydzielania, a dostępność widżetu (i decyzje asystenta AI) zależą od tego, czy jakikolwiek agent jest dostępny.

Przyciski dzwonka i głośnika sterują powiadomieniami na pulpicie i dźwiękami. Jeśli przeglądarka pozostaje dłużej nieaktywna, Twój status automatycznie zmienia się na „Away”.

## :material-list-status: Statusy rozmów

| Status | Znaczenie |
|---|---|
| Bot | Z odwiedzającym rozmawia asystent AI. |
| Waiting | Odwiedzający czeka w kolejce na agenta. |
| Active | Rozmowę obsługuje agent. |
| Missed | Nikt nie przyjął rozmowy na czas. Odwiedzającemu zaproponowano formularz wiadomości lub asystenta. |
| Invited | Utworzona przez agenta; klient nie dołączył jeszcze za pomocą kodu. |
| Offline | Utworzona z formularza wiadomości offline. |
| Closed | Zakończona. |

Typowy przebieg: `Bot → Waiting → Active → Closed` lub `Waiting → Missed`.

## :material-forum-outline: Obsługa rozmowy

- **Take** – przejmij oczekującą rozmowę, aby zostać jej agentem.
- **Reply** – odpowiedz w polu wiadomości. Wpisz `/` i skrót, aby wstawić [gotową odpowiedź](#canned-responses).
- **Internal notes** – notatki wewnętrzne są widoczne tylko dla agentów.
- **Attachments** – do wiadomości możesz dodawać załączniki i linki do rekordów CRM.
- **Typing preview** pokazuje, co pisze odwiedzający, jeśli opcja jest włączona w widżecie.
- **AI suggestion** prosi asystenta AI o propozycję odpowiedzi, jeśli widżet ma skonfigurowanego asystenta.

## :material-page-layout-sidebar-right: Panel kontekstu

Panel obok rozmowy daje Ci pełny kontekst:

| Karta | Zawartość |
|---|---|
| Details | Dane odwiedzającego, stan weryfikacji, sugerowane i powiązane rekordy CRM, odpowiedzi z formularza przed rozmową, przesłane formularze, ocena. |
| Team | Agenci w rozmowie, status przekazania, współpracownicy online. |
| Session | Adres URL i tytuł bieżącej strony, strona odsyłająca, adres IP, przeglądarka, lokalizacja i strefa czasowa. |
| Knowledge base | Wyszukiwanie artykułów i wysyłanie ich odwiedzającemu. Zobacz [Baza wiedzy](knowledge-base.md). |
| Related records | Rekordy CRM wspomniane w rozmowie lub powiązane ręcznie przez agentów, z linkami do wiadomości, w których się pojawiają. |

Linki do rekordów CRM wklejone w wiadomościach (pełne adresy URL lub `#Entity/view/id`) są wykrywane automatycznie. Każdy użytkownik widzi nazwę rekordu tylko wtedy, gdy ma do niego dostęp. W przeciwnym razie link wyświetla *No access*.

## :material-dots-vertical: Menu rozmowy (⋮)

| Akcja | Opis |
|---|---|
| Transfer | Przekaż rozmowę innemu agentowi. W zależności od ustawienia *Transfer acceptance* agent docelowy może musieć ją zaakceptować. |
| Participants | Zaproś innego agenta do rozmowy bez jej przekazywania. |
| Leave conversation | Opuść rozmowę, do której dołączyłeś jako uczestnik. |
| Send verification code | Wysyła jednorazowy kod na adres e-mail lub numer telefonu rekordu CRM pasującego do odwiedzającego. |
| Confirm identity | Ręcznie oznacz odwiedzającego jako zweryfikowanego po samodzielnym sprawdzeniu jego tożsamości. |
| Send form | Poproś odwiedzającego o wypełnienie [formularza czatu](forms.md). |
| Create ticket | Utwórz z rozmowy Zgłoszenie (Case) lub Ticket. |
| Hand over to the assistant | Zwróć rozmowę asystentowi AI. Dostępne dla agenta obsługującego rozmowę (lub administratora), gdy widżet ma skonfigurowanego asystenta. Opuszczasz wtedy rozmowę. |
| Ignore or block visitor… | Utwórz [blokadę](#ignoring-and-blocking). |
| Conversation language | Zmień język komunikatów systemowych i asystenta AI. |
| Open record | Otwórz rekord rozmowy w EspoCRM. |

## :material-shield-account-outline: Tożsamość i rekordy CRM

Adres e-mail wpisany przez odwiedzającego **nie jest zaufany**. Gdy pasuje do istniejącego Kontaktu, Potencjalnego klienta (Lead) lub Konta, rekord jest wyświetlany tylko jako *sugestia*. Rozmowa zostaje z nim powiązana, a jego historia staje się widoczna, dopiero po potwierdzeniu tożsamości przez:

- kod weryfikacyjny (wysłany z konsoli),
- kod rozmowy wysłany przez agenta na adres e-mail z rekordu,
- oznaczenie zalogowanego użytkownika jako zweryfikowanego przez stronę (zobacz [Osadzanie](embedding.md#logged-in-users)),
- ręczne potwierdzenie tożsamości przez agenta.

Kody weryfikacyjne i kody rozmów dostarczają e-mailem lub SMS-em Twoje własne hooki. Zobacz [Hooki i zdarzenia](hooks-and-events.md#delivering-codes).

## :material-email-plus-outline: Tworzenie rozmowy (zaproszenie)

**Create conversation** rozpoczyna rozmowę z istniejącym Kontaktem lub Potencjalnym klientem (Lead). Wybierasz widżet, piszesz pierwszą wiadomość i otrzymujesz kod oraz link. Klient otwiera link (lub wpisuje kod w widżecie), aby dołączyć. Jeśli masz hook dostarczający kody, kod może zostać wysłany klientowi automatycznie.

## :material-account-eye-outline: Odwiedzający na stronie

Gdy w widżecie włączona jest opcja **Track visitors**, konsola pokazuje odwiedzających, którzy aktualnie przeglądają Twoją stronę, i pozwala wysłać im proaktywne zaproszenie.

## :material-text-box-multiple-outline: Gotowe odpowiedzi { #canned-responses }

*Chat Canned Responses* to wiadomości wielokrotnego użytku.

| Pole | Opis |
|---|---|
| Shortcut | Wstawiasz ją w konsoli poleceniem `/shortcut`. |
| Text | Obsługuje zmienne: `{{visitor.name}}`, `{{visitor.firstName}}`, `{{visitor.lastName}}`, `{{visitor.email}}`, `{{visitor.country}}`, `{{agent.name}}`, `{{agent.firstName}}`, `{{conversation.number}}`, `{{widget.name}}`, `{{date}}`. |
| Shared | Odznaczone: widoczna tylko dla właściciela. |
| Widgets | Puste: dostępna we wszystkich widżetach. |

## :material-account-switch-outline: Aliasy agentów

*Chat Agent Aliases* pozwalają agentowi występować wobec klientów pod inną nazwą, stanowiskiem i awatarem, na przykład „Anna – Obsługa klienta”. Oznacz jeden alias jako domyślny. Pozostaw pole *Widgets* puste, aby używać aliasu we wszystkich widżetach.

## :material-cancel: Ignorowanie i blokowanie { #ignoring-and-blocking }

*Chat Ban* ogranicza urządzenie, adres e-mail, domenę e-mail albo adres IP lub sieć (CIDR, na przykład `1.2.3.0/24`). Blokady tworzone z menu konsoli używają danych odwiedzającego z rozmowy.

| Tryb | Skutek |
|---|---|
| Ignore | Odwiedzający nadal może pisać, ale jego rozmowy nie są zgłaszane agentom. |
| Block | Odwiedzający nie może rozpoczynać rozmów. |

Pozostaw pole *Expires* puste, aby ograniczenie było stałe, a pole *Widgets* puste, aby obowiązywało we wszystkich widżetach. Agenci mogą znosić tylko własne blokady; blokadami globalnymi zarządzają administratorzy.

!!! warning "Blokady IP za proxy"
    Jeśli zaufane serwery proxy nie są skonfigurowane, wszyscy odwiedzający mogą mieć ten sam adres IP, a blokada IP zablokowałaby wszystkich. Zobacz [Konfiguracja](configuration.md#trusted-proxies).

## :material-bell-outline: Powiadomienia

- **W EspoCRM**: powiadomienie o każdej nowej oczekującej rozmowie.
- **Powiadomienia na pulpicie**: wyświetlane na każdej stronie EspoCRM, dopóki EspoCRM jest otwarty w karcie.
- **Powiadomienia push**: docierają nawet wtedy, gdy EspoCRM jest zamknięty. Włącz je przyciskiem dzwonka; przeglądarka poprosi o zgodę. Klucze są generowane automatycznie przy pierwszym użyciu.

Dźwięki i powiadomienia na pulpicie obsługuje tylko jedna karta EspoCRM, nawet gdy masz otwartych kilka kart. Powiadomienia push nie są wysyłane, gdy jesteś aktywny w EspoCRM, więc nie dostajesz alertu dwa razy. Subskrypcje nieużywanych urządzeń są usuwane automatycznie, a wylogowanie usuwa subskrypcję danego urządzenia.
