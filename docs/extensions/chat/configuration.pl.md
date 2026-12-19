---
title: Konfiguracja – Dubas Chat
description: Klucze konfiguracyjne serwera, zaufane serwery proxy i ustawienia wydajności aktualizacji w czasie rzeczywistym w Dubas Chat.
authors:
    - dubas s.c.
---

# Konfiguracja

Większość ustawień znajduje się w widżecie. Ustawienia dla całego serwera to klucze w `data/config.php` (lub `data/config-internal.php`). Klucze oznaczone jako *system* lub *admin* nigdy nie są wysyłane do przeglądarek użytkowników bez uprawnień administratora.

## :material-key-variant: Klucze

| Klucz | Domyślnie | Opis |
|---|---|---|
| `dubasChatPublicUrl` | `siteUrl` | Bazowy adres URL widżetu i API, gdy czat jest serwowany z osobnej domeny (na przykład `https://chat.example.com`). |
| `dubasChatTrustedProxies` | `[]` | Adresy IP lub zakresy CIDR serwerów reverse proxy, których nagłówki `X-Forwarded-For` / `CF-Connecting-IP` są zaufane. Zobacz niżej. |
| `dubasChatRateLimitFactor` | `1.0` | Mnożnik wszystkich publicznych limitów żądań. Ustaw `2`, aby je podwoić. |
| `dubasChatUploadQuotaMb` | `50` | Dzienny limit przesyłanych plików na odwiedzającego, w MB. |
| `dubasChatClamd` | puste | Adres demona ClamAV, na przykład `unix:///run/clamav/clamd.ctl` lub `tcp://clamav:3310`. Puste wyłącza skanowanie. |
| `dubasChatClamdFailClosed` | `false` | `true` odrzuca przesyłane pliki, gdy ClamAV jest niedostępny. |
| `dubasChatAllowPrivateWebhooks` | `false` | Pozwala, aby webhook n8n wskazywał na prywatny adres IP (dla n8n w tej samej sieci wewnętrznej). |
| `dubasChatGeoUrl` | puste | Szablon adresu URL do geolokalizacji IP, `{ip}` jest zastępowane adresem IP odwiedzającego. Puste wyłącza sprawdzanie. Za Cloudflare kraj jest pobierany z nagłówków Cloudflare, bez dodatkowych zapytań. |
| `dubasChatRetentionDays` | `180` | Po tylu dniach adresy IP i identyfikatory przeglądarki (user agent) zamkniętych rozmów są anonimizowane. |
| `dubasChatLongPoll` | `0` | Czas long pollingu w sekundach dla konsoli agenta (0–25). `0` oznacza zwykłe odpytywanie (short polling). |
| `dubasChatLongPollVisitor` | jak wyżej | Czas long pollingu dla odwiedzających. |
| `dubasChatLongPollMax` | `20` | Maksymalna liczba jednoczesnych żądań long pollingu od odwiedzających. |
| `dubasChatLongPollPerConversation` | `2` | Maksymalna liczba żądań long pollingu na rozmowę. |
| `dubasChatTeamEditMinutes` | `15` | Jak długo można edytować wiadomości czatu zespołowego (1–1440). |
| `dubasChatTeamUploadMb` | `10` | Maksymalny rozmiar pliku w czacie zespołowym (do 50). |
| `dubasChatVapidSubject` | adres e-mail poczty wychodzącej | Kontakt przekazywany usługom push, `mailto:…` lub `https://…`. Klucze push są generowane automatycznie. |

## :material-shield-check-outline: Zaufane serwery proxy { #trusted-proxies }

Limity żądań, blokady i śledzenie odwiedzających opierają się na adresie IP odwiedzającego. Gdy EspoCRM działa za reverse proxy, w sieci kontenerów lub za Cloudflare, PHP widzi zamiast niego adres serwera proxy. Wpisz sieci serwerów proxy, aby rzeczywisty adres był odczytywany z przekazywanych nagłówków:

```php
'dubasChatTrustedProxies' => ['172.16.0.0/12', '10.0.0.0/8', '192.168.0.0/16'],
```

!!! danger "Zablokuj bezpośredni dostęp"
    Przekazywane nagłówki może sfałszować każdy, kto dociera do Twojego serwera z pominięciem proxy. Upewnij się, że serwer WWW przyjmuje ruch wyłącznie od proxy: powiąż publikowane porty z `127.0.0.1`, użyj zapory, która przepuszcza tylko Twoje proxy (dla Cloudflare: jego zakresy IP), albo skorzystaj z tunelu.

## :material-speedometer: Aktualizacje w czasie rzeczywistym i wydajność { #real-time-updates-and-performance }

Bez WebSocket konsola i widżet odpytują serwer.

- **Short polling (domyślnie).** Konsola co sekundę sprawdza zmiany bardzo lekkim żądaniem i pobiera dane tylko wtedy, gdy coś się zmieniło. Karty w tle sprawdzają co 10 sekund.
- **Long polling.** Każde oczekujące żądanie zajmuje jeden proces PHP przez cały czas trwania. Włącz go tylko wtedy, gdy pula PHP-FPM jest wystarczająco duża, na przykład `pm.max_children = 20` przy `dubasChatLongPoll = 10` i `dubasChatLongPollMax = 6`.

!!! warning "Małe pule PHP-FPM"
    Wiele obrazów PHP-FPM ma domyślnie `pm.max_children = 5`. Przy włączonym long pollingu na takiej puli kilka otwartych konsol i czatów może zająć wszystkie procesy i spowolnić cały CRM.
