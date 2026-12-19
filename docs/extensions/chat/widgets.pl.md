---
title: Widżety – Dubas Chat
description: Tworzenie i konfiguracja widżetów czatu – przydzielanie rozmów, godziny pracy, wygląd, teksty, języki i funkcje.
authors:
    - dubas s.c.
---

# Widżety

Widżet to jedna instalacja czatu: jego wygląd, teksty, godziny pracy, agenci i zachowanie. Możesz mieć kilka widżetów, na przykład osobny dla każdej strony internetowej lub działu.

Przejdź do **Chat Widgets** i kliknij **Utwórz**. Klucz publiczny i sekret HMAC są generowane przy zapisie widżetu.

## :material-cog-outline: Ogólne

| Pole | Opis |
|---|---|
| Name | Nazwa wewnętrzna, widoczna dla agentów. |
| Active | Nieaktywne widżety są ukryte na stronach i w konsoli. |
| Allowed domains | Domeny, na których można osadzić widżet (dozwolone domeny), na przykład `example.com` lub `*.example.com`. **Pusta lista oznacza, że widżetu nie da się osadzić nigdzie** – zawsze dodaj swoją stronę. |
| Embed code | Gotowy fragment kodu do wklejenia na stronę. Zobacz [Osadzanie](embedding.md). |
| Agents | Użytkownicy obsługujący rozmowy z tego widżetu. |
| Available in portals | Użytkownicy wybranych portali mogą rozpocząć rozmowę ze wsparciem w karcie *Messages*. Są automatycznie weryfikowani i powiązani ze swoim Kontaktem i Kontem. |

## :material-call-split: Przydzielanie rozmów

| Pole | Opis |
|---|---|
| Routing | **Everyone sees it** – rozmowę otrzymuje pierwszy agent, który ją przejmie. **Round robin** – rozmowy są przydzielane agentom po kolei. **Least busy agent** – agent z najmniejszą liczbą otwartych rozmów. |
| Max chats per agent | Agenci mający tyle aktywnych rozmów są pomijani przy automatycznym przydzielaniu. |
| Accept timeout (s) | Jeśli nikt nie przyjmie rozmowy w tym czasie, otrzymuje ona status *missed* (nieodebrana), a klientowi proponowany jest formularz wiadomości (oraz asystent AI, jeśli jest skonfigurowany). |
| Auto-close after (min) | Aktywne rozmowy bez aktywności są zamykane po tym czasie. `0` wyłącza tę opcję. |
| Close abandoned chats after (s) | Rozmowy w kolejce, z botem lub nieodebrane są zamykane, gdy odwiedzający nie był widziany przez ten czas. `0` wyłącza tę opcję. |
| Transfer acceptance | Czy agent docelowy musi zaakceptować przekazanie rozmowy: nigdy, tylko gdy agent jest offline, lub zawsze. |
| Transfer acceptance timeout (s) | Jeśli agent docelowy nie odpowie, rozmowa pozostaje u obecnego agenta. |
| Save new customers as | Utwórz **Lead**, **Contact** lub nic (tylko powiąż istniejące rekordy). |

## :material-clock-outline: Godziny pracy

| Pole | Opis |
|---|---|
| Open 24/7 | Ignoruje harmonogram. |
| Time zone | Strefa czasowa harmonogramu. |
| Schedule combination | Użyj własnego harmonogramu, kalendarza pracy EspoCRM, obu jednocześnie (tylko godziny dozwolone w obu) lub któregokolwiek z nich. |
| Monday … Sunday | Zakresy takie jak `09:00-17:00` lub `08:00-12:00,13:00-16:00`. Puste pole oznacza dzień zamknięty. |
| Days off | Daty w formacie `YYYY-MM-DD`. |

Poza godzinami pracy widżet działa zgodnie z ustawieniem **Offline mode** (tryb offline, zobacz [Wiadomości offline i zgłoszenia](offline-and-tickets.md)) albo przekazuje rozmowę asystentowi AI, gdy **Bot mode** ma wartość *Bot when no agents / outside hours*.

## :material-palette-outline: Wygląd

| Pole | Opis |
|---|---|
| Theme | Predefiniowane kolory lub **Custom colors**, które włącza poniższe pola kolorów. |
| Position | Prawy dolny lub lewy dolny róg. |
| Font | Systemowa, szeryfowa lub zaokrąglona. |
| Corner radius (px) | 0–30. |
| Window width (px) | Szerokość okna otwieranego z dymka, 300–640 px. Domyślnie 380. |
| Window height (px) | Maksymalna wysokość tego okna, 400–1100 px. Nigdy nie przekracza okna przeglądarki. Domyślnie 650. |
| Colors | Kolor główny, tekst na kolorze głównym, tło, tekst, dymki klienta i agenta. |

Na ekranach węższych niż 520 px czat zawsze otwiera się na pełnym ekranie. Odwiedzający mogą sami zmienić rozmiar tekstu w menu widżetu. Format czasu (12- lub 24-godzinny) jest zgodny z ustawieniami CRM.

## :material-translate: Teksty i języki

| Pole | Opis |
|---|---|
| Language of texts | Język, w którym zapisano teksty w rekordzie widżetu, na przykład `en_US`. |
| Title, Subtitle | Nagłówek widżetu. |
| Welcome message | Pierwsza wiadomość wyświetlana w nowej rozmowie. |
| Offline message | Wyświetlana poza godzinami pracy. |
| Require GDPR consent / Consent text | Dodaje obowiązkowe pole zgody (RODO) do formularza przed rozmową. |

Inne języki dodasz w panelu **Texts in other languages**. Każdy wpis (*Chat Widget Locale*) ma kod języka (język musi być włączony w EspoCRM), własne teksty i opcjonalne tłumaczenia etykiet w formacie JSON, na przykład:

```json
{"firstName": "Vorname", "category.sales": "Vertrieb"}
```

Widżet wybiera język przeglądarki odwiedzającego albo język z atrybutu `data-lang`. Odwiedzający mogą zmienić język w widżecie.

## :material-form-select: Formularz przed rozmową

**Pre-chat form fields (JSON)** określa, co odwiedzający wypełnia przed rozpoczęciem rozmowy. Pozostaw puste, aby użyć domyślnego formularza (imię, nazwisko, e-mail). Zobacz [Formularze](forms.md#pre-chat-form).

## :material-star-outline: Funkcje

| Pole | Opis |
|---|---|
| Allow file uploads / Allow screenshots | Odwiedzający mogą dołączać pliki lub zrzut ekranu strony. |
| Max file size (MB) | 1–50 MB na plik. |
| Knowledge base in widget / KB categories | Wyświetla wyszukiwarkę artykułów. Zobacz [Baza wiedzy](knowledge-base.md). |
| Meeting booking link | Dodaje pozycję *Book a meeting* do menu widżetu (Calendly, Microsoft Bookings, Google Calendar…). |
| Typing preview for agents | Agenci widzą, co pisze odwiedzający, zanim wyśle wiadomość. Uwzględnij to w polityce prywatności lub wyłącz tę opcję. |
| Track visitors | Pokazuje w konsoli odwiedzających, którzy są aktualnie na Twojej stronie, i pozwala agentom zapraszać ich do rozmowy. Zgodnie z prawem UE wymaga zgody odwiedzającego. |
| Proactive invitation validity (min) | Jak długo zaproszenie wysłane przez agenta pozostaje widoczne. |
| Conversation code validity (h) | Jak długo ważne są kody dołączania do rozmowy. |

Po zakończeniu rozmowy odwiedzający mogą ją ocenić i zostawić komentarz. Ocena jest widoczna dla agentów w konsoli.

## :material-robot-outline: Asystent AI

| Pole | Opis |
|---|---|
| Bot mode | Disabled, **Bot answers first** lub **Bot when no agents / outside hours**. |
| Bot name | Nazwa wyświetlana odwiedzającym. |
| n8n webhook | Adres URL webhooka n8n (HTTPS). |
| HMAC secret | 32–64 znaki bez spacji, używane do podpisywania żądań. Pozostaw puste, aby wygenerować automatycznie. Widoczny tylko dla administratorów. |

Zobacz [Asystent AI (n8n)](ai-assistant.md).

## :material-card-account-details-outline: Tożsamość

| Pole | Opis |
|---|---|
| Identity verification secret | Opcjonalne. Pozwala Twojej stronie oznaczać zalogowanych użytkowników jako zweryfikowanych. Zobacz [Osadzanie](embedding.md#logged-in-users). |

## :material-content-copy: Duplikowanie widżetu

Podczas duplikowania widżetu klucz publiczny i sekret HMAC nie są kopiowane. Kopia otrzymuje nowe wartości przy zapisie, więc oba widżety mają osobne klucze.
