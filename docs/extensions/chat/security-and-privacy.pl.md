---
title: Bezpieczeństwo i prywatność – Dubas Chat
description: Jak Dubas Chat chroni Twój CRM, za co odpowiadasz Ty oraz ustawienia związane z RODO.
authors:
    - dubas s.c.
---

# Bezpieczeństwo i prywatność

## :material-shield-lock-outline: Jak czat chroni Twój CRM

| Obszar | Ochrona |
|---|---|
| Publiczne API | Każde żądanie z widżetu przechodzi przez warstwę kontroli: dozwolony host i źródło (origin), limity żądań na adres IP i na odwiedzającego, blokady, limit przesyłanych plików i minimalny czas wypełniania formularza. |
| Osadzanie w ramkach | Strona widżetu wysyła nagłówek Content Security Policy z wartością nonce oraz `frame-ancestors` zbudowanym z listy **Allowed domains**. Pusta lista oznacza, że widżetu nie da się nigdzie osadzić. |
| Dane od odwiedzających | Imiona, tematy i adresy URL są oczyszczane, a każda wartość jest zabezpieczana (escape) przy wyświetlaniu. Wrażliwe parametry zapytań są usuwane z adresów URL stron. |
| Tożsamość | Wpisane adresy e-mail są niezaufane. Istniejące rekordy CRM są tylko sugerowane do czasu weryfikacji tożsamości; historia i linki do rekordów są dostępne wyłącznie dla rekordów zweryfikowanych lub nowo utworzonych. |
| Sesje | Sesje odwiedzających są powiązane z urządzeniem i unieważniane po zamknięciu rozmowy. |
| Kody weryfikacyjne | 6 cyfr, przechowywane jako HMAC, ważne 10 minut, 5 prób. |
| Kody rozmów | Jednorazowe, z limitami nieudanych prób na adres IP i na widżet. |
| Pliki | Lista dozwolonych typów plików (bez SVG, HTML i makr Office), opcjonalne skanowanie ClamAV, podpisane linki do pobrania ważne około 2 godzin, pliki serwowane jako załączniki z polityką sandbox. Osierocone pliki są usuwane. |
| Asystent AI | Żądania są podpisywane HMAC ze znacznikiem czasu; callbacki są weryfikowane, a powtórzenia odrzucane. Adresy URL webhooków muszą używać HTTPS i nie mogą wskazywać na adresy prywatne (chyba że jest to dozwolone), przekierowania nie są wykonywane, a odpowiedzi są ograniczone do 1 MB. |
| API agenta | Każdy dostęp do rozmowy sprawdza, czy agent należy do widżetu. Akcje wprowadzające zmiany wymagają POST. |
| Sekrety | Sekret HMAC i sekret weryfikacji tożsamości są widoczne tylko dla administratorów. |
| Powiadomienia push | Zaimplementowane bez zewnętrznych SDK: uwierzytelnianie VAPID z kluczem prywatnym przechowywanym w konfiguracji wewnętrznej, treść szyfrowana zgodnie z RFC 8291, a jako punkty końcowe akceptowane są tylko znane usługi push (Google, Mozilla, Microsoft, Apple). |

## :material-clipboard-check-outline: Twoje obowiązki

- Dodawaj w **Allowed domains** wyłącznie własne domeny.
- Skonfiguruj [zaufane serwery proxy](configuration.md#trusted-proxies) i zablokuj bezpośredni dostęp do serwera.
- Pozostaw agentom dostęp do encji czatu w rolach na poziomie „nie” (zobacz [Instalacja](installation.md#give-agents-access)).
- Wybierz **KB categories** przeznaczone do publicznego udostępnienia.
- Nigdy nie loguj ani nie przechowuj kodów weryfikacyjnych we własnych hookach.

## :material-incognito: Prywatność (RODO)

- **Zgoda.** Pozostaw włączoną opcję **Require GDPR consent** i umieść w treści zgody link do polityki prywatności.
- **Śledzenie odwiedzających** (obecność na stronie) wymaga zgody zgodnie z prawem UE. Włącz **Track visitors** dopiero wtedy, gdy odwiedzający zaakceptuje to w banerze cookies.
- **Podgląd pisania** pozwala agentom widzieć niewysłany tekst. Uwzględnij to w polityce prywatności lub wyłącz tę opcję.
- **Geolokalizacja** wysyła adresy IP odwiedzających do zewnętrznej usługi tylko wtedy, gdy ustawiony jest klucz `dubasChatGeoUrl`.
- **Retencja.** Adresy IP i identyfikatory przeglądarki (user agent) są anonimizowane po `dubasChatRetentionDays` dniach (domyślnie 180). Dane o obecności odwiedzających są usuwane po 30 dniach. Odbywa się to w zaplanowanym zadaniu, więc cron musi działać.
- **Asystent AI.** Wiadomości odwiedzających są wysyłane do Twojej instancji n8n, a stamtąd do skonfigurowanego dostawcy modelu. Uwzględnij to w polityce prywatności i w umowach powierzenia przetwarzania danych.
