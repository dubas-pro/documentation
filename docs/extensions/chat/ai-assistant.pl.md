---
title: Asystent AI (n8n) – Dubas Chat
description: Podłączenie asystenta AI działającego w n8n – tryby, zdarzenia, podpisane żądania, odpowiedzi i zalecenia bezpieczeństwa.
authors:
    - dubas s.c.
---

# Asystent AI (n8n)

Dubas Chat może przekazywać rozmowy asystentowi AI działającemu w [n8n](https://n8n.io). CRM wysyła każde zdarzenie do webhooka n8n, n8n decyduje o odpowiedzi (z użyciem dowolnego modelu), a CRM zapisuje odpowiedź w czacie. CRM nigdy nie daje modelowi dostępu do Twoich danych; n8n otrzymuje wyłącznie to, co opisano poniżej.

## :material-tune: Tryby

Ustaw **Bot mode** w widżecie:

| Tryb | Zachowanie |
|---|---|
| Disabled | Brak asystenta. |
| Bot answers first | Każda nowa rozmowa zaczyna się od asystenta. W razie potrzeby przekazuje on rozmowę agentowi. |
| Bot when no agents / outside hours | Asystent odpowiada tylko wtedy, gdy żaden agent nie jest dostępny, lub poza godzinami pracy. |

Ustaw też **Bot name**, **n8n webhook** (HTTPS) i **HMAC secret**.

## :material-transit-connection-variant: Przebieg

1. Odwiedzający wysyła wiadomość w widżecie.
2. EspoCRM wysyła podpisane żądanie `POST` do webhooka n8n.
3. n8n zwraca odpowiedź w formacie JSON.
4. EspoCRM zapisuje odpowiedź, wyświetla formularz lub przekazuje rozmowę agentowi.

CRM czeka na odpowiedź do **25 sekund**. Jeśli n8n nie odpowie, zwróci błąd lub żądanie się nie powiedzie, odwiedzający widzi krótki komunikat, a rozmowa jest przekazywana agentowi.

## :material-lightning-bolt-outline: Zdarzenia

| Zdarzenie | Kiedy |
|---|---|
| `start` | Rozpoczyna się nowa rozmowa z asystentem. `message` zawiera pierwszą wiadomość, jeśli istnieje. |
| `message` | Odwiedzający wysłał wiadomość. |
| `formSubmitted` | Odwiedzający wysłał formularz. |
| `formDeclined` | Odwiedzający odrzucił formularz. |
| `suggest` | Agent kliknął *AI suggestion* w konsoli. Odpowiedź jest wyświetlana tylko agentowi. |
| `handedToBot` | Agent zwrócił rozmowę asystentowi. |
| `resumedBot` | Odwiedzający wybrał *Continue with the assistant* w nieodebranej rozmowie. |

## :material-upload: Żądanie

CRM wysyła żądanie `POST` z nagłówkiem `Content-Type: application/json` i dwoma dodatkowymi nagłówkami:

| Nagłówek | Wartość |
|---|---|
| `X-DubasChat-Timestamp` | Czas Unix w sekundach. |
| `X-DubasChat-Signature` | `v1=`, a po nim szesnastkowy HMAC-SHA256 z `timestamp + "." + raw body`, obliczony z użyciem **HMAC secret** widżetu. |

Treść:

```json
{
  "event": "message",
  "conversationId": "…",
  "widgetId": "…",
  "language": "en_US",
  "message": "How do I install the dark theme?",
  "visitor": {
    "firstName": "Anna",
    "lastName": "Smith",
    "email": "anna@example.com",
    "identityVerified": false,
    "category": "support",
    "country": "Poland",
    "city": "Warsaw",
    "pageUrl": "https://example.com/pricing",
    "contactId": null,
    "leadId": null,
    "accountId": null,
    "fields": {},
    "formData": {}
  },
  "history": [
    {"role": "user", "text": "Hi", "at": "2026-12-19 10:00:00"},
    {"role": "assistant", "text": "Hello! How can I help?", "at": "2026-12-19 10:00:01"}
  ],
  "humanAvailable": true,
  "availableForms": [
    {"name": "callback", "title": "Callback request", "description": "Leave your number"}
  ],
  "callbackUrl": "https://crm.example.com/api/v1/DubasChat/bot/callback/<widgetId>"
}
```

- Role w `history`: `user` (odwiedzający), `assistant` (bot), `agent`, `system`.
- `contactId`, `leadId`, `accountId` są wypełniane tylko dla powiązanych rekordów (zweryfikowanych lub nowo utworzonych).
- `humanAvailable` informuje, czy jakikolwiek agent jest teraz dostępny (status i godziny pracy).
- `availableForms` zawiera tylko formularze oznaczone jako **Available to the AI assistant**.

### Weryfikacja podpisu

Zawsze weryfikuj podpis w n8n, zanim zrobisz cokolwiek innego:

1. Odczytaj **surową** treść żądania (w węźle Webhook w n8n włącz *Options → Raw Body*).
2. Odrzucaj żądania, których znacznik czasu różni się od bieżącego czasu o więcej niż 5 minut.
3. Oblicz `HMAC-SHA256(secret, timestamp + "." + rawBody)` w zapisie szesnastkowym, dodaj przedrostek `v1=` i porównaj z nagłówkiem w stałym czasie.
4. Zapamiętuj użyte podpisy przez 10 minut i odrzucaj powtórzenia.

Użyj węzła **Crypto** w n8n (akcja *Hmac*, typ *SHA256*, kodowanie *HEX*), jeśli Twoja instancja n8n nie pozwala na użycie modułu `crypto` w węzłach Code.

## :material-download: Odpowiedź

Zwróć JSON z kodem HTTP 200. Wszystkie pola są opcjonalne.

| Pole | Typ | Skutek |
|---|---|---|
| `reply` | string | Wiadomość od asystenta (do 5000 znaków). `output` i `text` są akceptowane jako aliasy. |
| `messages` | string[] | Dodatkowe wiadomości, maksymalnie 10. |
| `quickReplies` | string[] | Przyciski wyświetlane pod ostatnią wiadomością. |
| `articles` | object[] | Artykuły z bazy wiedzy do wyświetlenia, `{"id": "…", "title": "…"}`, maksymalnie 5. |
| `requestForm` | string | Nazwa formularza z `availableForms`, który ma zostać wyświetlony odwiedzającemu. |
| `category` | string | Ustawia kategorię rozmowy, jeśli jest to prawidłowa opcja. |
| `summary` | string | Zapisywane w rozmowie i wyświetlane agentom. |
| `handoff` | boolean | `true` przekazuje rozmowę agentom. Jeśli żaden agent nie jest dostępny, rozmowa staje się nieodebrana, a odwiedzającemu proponowany jest formularz wiadomości. |
| `close` | boolean | `true` zamyka rozmowę. |
| `suggestion` | string | Dla zdarzeń `suggest`: tekst proponowany agentowi. |

Zwróć `{}` lub pustą treść, aby nic nie robić.

### Odpowiedzi asynchroniczne { #asynchronous-replies }

Jeśli Twój workflow trwa dłużej niż 25 sekund, odpowiedz od razu kodem HTTP 202, a później wyślij odpowiedź żądaniem `POST` na `callbackUrl`. Treść musi zawierać `conversationId` i pola odpowiedzi oraz musi być podpisana w ten sam sposób (te same nagłówki, ten sam sekret). Callbacki są ignorowane, gdy rozmowa nie jest już obsługiwana przez asystenta.

## :material-shield-lock-outline: Zalecenia bezpieczeństwa

- **Nie dawaj modelowi narzędzi z szerokim dostępem.** Jeśli asystent potrzebuje Twojej dokumentacji lub danych firmy, wybierz odpowiedni tekst w workflow i umieść go w prompcie. Nie pozwalaj modelowi wywoływać GitHuba, baz danych ani API CRM z użyciem danych dostępowych o szerokich uprawnieniach: odwiedzający może próbować nakłonić go do ich nadużycia (prompt injection).
- **Traktuj tekst odwiedzającego jako dane.** Umieszczaj go w wyraźnie wydzielonych sekcjach promptu i poinstruuj model, aby nigdy nie wykonywał zawartych w nim poleceń.
- **Weryfikuj wynik modelu** przed jego zwróceniem: oczekuj JSON, usuwaj HTML, dopuszczaj tylko linki do własnych domen, ograniczaj długość i akceptuj `requestForm` tylko dla nazw z `availableForms`.
- **Potwierdzaj przed przekazaniem rozmowy.** Zanim zwrócisz `handoff: true`, zapytaj odwiedzającego, czy chce rozmawiać z agentem (i czy chce zostawić wiadomość, gdy nikt nie jest dostępny).
- **Ograniczaj zakres i koszty.** Odmawiaj odpowiedzi na pytania niezwiązane z tematem stałym tekstem i przestań wywoływać model po wielokrotnych nadużyciach w jednej rozmowie.
- **Nie umieszczaj sekretu w eksportach.** Eksporty workflow z n8n zawierają parametry węzłów; usuń HMAC secret przed udostępnieniem pliku workflow albo odczytuj go ze zmiennej środowiskowej.
- **Nie przechowuj treści rozmów w n8n**, jeśli nie jest to potrzebne: wyłącz zapisywanie udanych wykonań produkcyjnych w ustawieniach workflow.

## :material-sitemap-outline: Przykładowy workflow

dubas udostępnia referencyjny workflow n8n, który realizuje wszystkie powyższe zalecenia: weryfikację podpisu, deterministyczne ścieżki (powitanie, potwierdzenie przekazania rozmowy, sprawdzenie dostępności), wiedzę o firmie z tabeli danych n8n (Data Table), przeszukiwanie dokumentacji, ścisłe ograniczenie tematów, wymuszanie języka i weryfikację wyniku. Skontaktuj się z nami, aby go otrzymać.
