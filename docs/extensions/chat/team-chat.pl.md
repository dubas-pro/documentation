---
title: Czat zespołowy i portal – Dubas Chat
description: Wewnętrzny czat zespołowy dla pracowników oraz wiadomości i wsparcie na żywo dla użytkowników portalu EspoCRM.
authors:
    - dubas s.c.
---

# Czat zespołowy i wiadomości w portalu

Oprócz czatu z klientami Dubas Chat zawiera wewnętrzny **czat zespołowy** dla pracowników. Jest dostępny w karcie **Team** w Chat Console oraz w **Internal Messages**. Opcjonalnie mogą z niego korzystać także użytkownicy portalu.

## :material-account-group-outline: Dostęp dla pracowników

Nadaj w rolach następujące zakresy:

| Zakres | Pozwala na |
|---|---|
| Team chat | Korzystanie z czatu zespołowego. |
| Team chat: create threads | Tworzenie nowych wątków grupowych. |
| Team chat: edit and delete | Edytowanie i usuwanie własnych wiadomości w dozwolonym czasie. |
| Internal Message | Kartę *Internal Messages*. |

Wiadomości można edytować przez `dubasChatTeamEditMinutes` minut (domyślnie 15). Możesz dołączać pliki do `dubasChatTeamUploadMb` MB (domyślnie 10), które są skanowane przez ClamAV, jeśli został skonfigurowany. Wiadomości mogą odwoływać się do rekordów CRM.

## :material-message-text-outline: Rozmowy i wiadomości

- **Wiadomości bezpośrednie:** jedna stała rozmowa dla każdej pary użytkowników.
- **Wątki grupowe:** numerowane wątki (na przykład `#12`) z własną ikoną, kolorem, awatarem i tłem. Wątki mają właścicieli i członków; ostatniego właściciela nie można usunąć.
- **Cykl życia wątku:** zamykanie, ponowne otwieranie i wyciszanie wątków. Każdy użytkownik może zarchiwizować wątek; wraca on automatycznie, gdy pojawi się nowa wiadomość.
- **Formatowanie:** Markdown z pogrubieniem, kursywą, przekreśleniem, kodem, linkami, listami i cytatami oraz skróty klawiszowe (Ctrl+B, Ctrl+I, Ctrl+K, Ctrl+E).
- **@wzmianki** z osobnym licznikiem nieprzeczytanych.
- **Odpowiedzi i stałe linki** do pojedynczych wiadomości.
- **Historia edycji:** edytowane wiadomości zachowują historię zmian dla administratorów; usunięte wiadomości są usuwane miękko (soft delete).
- **Potwierdzenia odczytu i wskaźniki pisania:** wysłano (✓) i przeczytano (✓✓).
- **Panele boczne** z galerią udostępnionych multimediów i dokumentów oraz rekordami CRM, do których odwołano się w wątku.

## :material-account-lock-outline: Dostęp dla użytkowników portalu

Użytkownicy portalu potrzebują zakresu **Internal Message** w roli portalu oraz pola użytkownika **Team chat**:

| Wartość | Użytkownik portalu może pisać do |
|---|---|
| None | Nikogo (domyślnie). |
| With staff | Pracowników oznaczonych jako **Visible to portal**. |
| With staff and own company | Jak wyżej oraz użytkowników portalu z tego samego Konta, którzy mają ten sam poziom. |

Pola na kontach pracowników:

| Pole | Skutek |
|---|---|
| Visible to portal | Użytkownicy portalu z dostępem do czatu zespołowego mogą znaleźć tę osobę i do niej pisać. |
| Portal sees my read receipts | Użytkownicy portalu widzą ✓✓, gdy ta osoba przeczyta ich wiadomość. W przeciwnym razie widzą tylko „Sent”. |

Pole **Team chat** nie ma wpływu na konta pracowników; ich dostęp wynika z ról.

## :material-lifebuoy: Wsparcie klienta w portalu

Widżet z włączoną opcją **Available in portals** pozwala użytkownikom portalu rozpocząć rozmowę ze wsparciem z karty *Messages*. Są oni automatycznie weryfikowani i powiązani ze swoim Kontaktem i Kontem. Gdy u użytkownika portalu włączona jest opcja **Keep support chat history**, zakończone rozmowy pozostają widoczne w jego archiwum (tylko do odczytu).

Rozmowy ze wsparciem z portalu pojawiają się w Chat Console z etykietą **Portal** i są dostępne wszystkie standardowe narzędzia. W portalu aktywna rozmowa ze wsparciem jest przypięta na górze listy z oznaczeniem *Live*. Artykuły z bazy wiedzy otwierają się w czytniku na tej samej stronie, w izolowanym środowisku (sandbox) bez skryptów.

## :material-link-lock: Linki do rekordów w portalu

Gdy w rozmowie w portalu (czacie zespołowym lub czacie wsparcia) pojawi się link do rekordu CRM, użytkownik portalu widzi nazwę rekordu z linkiem do widoku w portalu tylko wtedy, gdy jego rola portalu pozwala na odczyt tego rekordu. W przeciwnym razie link jest wyświetlany jako *No access*, dzięki czemu wewnętrzne adresy CRM nigdy nie trafiają do klientów.
