---
title: Ustawienia – Dubas Booking
description: Globalne ustawienia Dubas Booking w data/config.php, limity żądań i tłumaczenia.
authors:
    - dubas s.c.
---

# Ustawienia

Ustawienia globalne definiujesz pod kluczem `dubasBooking` w pliku `data/config.php`. Dodaj tylko te klucze, które chcesz zmienić:

```php
'dubasBooking' => [
    'termsUrl' => 'https://example.com/terms',
    'privacyUrl' => 'https://example.com/privacy-policy',
    'publicBaseUrl' => 'https://book.example.com',
],
```

Zmiany działają natychmiast.

## :material-tune: Najczęściej używane ustawienia

| Klucz | Domyślnie | Opis |
|---|---|---|
| `termsUrl`, `privacyUrl` | – | Linki do regulaminu i polityki prywatności. |
| `publicBaseUrl` | – | Własna domena rezerwacji, zobacz [Strona WWW i linki](website-and-links.md#your-own-domain). |
| `companyName` | – | Nazwa nadawcy w e-mailach i organizatora w zaproszeniach. |
| `accentColor` | – | Domyślny kolor akcentu wszystkich formularzy. |
| `timeZone` | strefa czasowa EspoCRM | Strefa czasowa godzin pracy i godzin rezerwacji. |
| `minNoticeHours` | `12` | Domyślne minimalne wyprzedzenie (typ rezerwacji może je nadpisać). |
| `horizonDays` | `60` | Domyślna liczba dni naprzód, na które oferowane są terminy. |
| `stepMinutes` | `30` | Odstęp między godzinami rozpoczęcia, np. `15` dla 9:00, 9:15, 9:30… |
| `titlePrefixFlexible`, `titlePrefixAsap` | teksty po polsku | Prefiks nazwy próśb o kontakt zwrotny – możesz ustawić własne teksty. |
| `leadSource` | `Web Site` | Źródło nowo tworzonych Potencjalnych klientów. |
| `manageLinkDays` | `180` | Ważność linków samoobsługowych klienta. |
| `manageMinNoticeHours` | `2` | Na ile godzin przed rozpoczęciem klient najpóźniej może zmienić rezerwację. |
| `checkEmailDomain` | `true` | Odrzuca adresy e-mail, których domena nie może odbierać poczty. |
| `captcha` | wbudowana | Dostawca captcha dla wszystkich formularzy, np. `['provider' => 'turnstile', 'siteKey' => '…', 'secretKey' => '…']`. |

Godziny pracy pochodzą z **Kalendarza czasu pracy** EspoCRM. Jeśli go nie używasz, ustaw `workHours`, np. `1 => ['08:00', '16:00']` dla poniedziałku.

## :material-ip-network-outline: Adres IP klienta za proxy { #client-ip-behind-a-proxy }

Jeśli EspoCRM działa za reverse proxy lub Cloudflare, wskaż rozszerzeniu, gdzie znaleźć rzeczywisty adres IP klienta:

```php
'ipHeader' => 'X-Forwarded-For',
'trustedProxies' => ['203.0.113.10'],
```

Bez tego wszyscy klienci współdzielą adres IP proxy i jego limit żądań. Za Cloudflare dodaj zakresy IP Cloudflare do `trustedProxies`.

## :material-speedometer: Limity żądań { #rate-limits }

Strony publiczne są chronione przed nadużyciami:

| Klucz | Domyślnie | Limit |
|---|---|---|
| `rateLimitPerHour` | `5` | Udane rezerwacje z jednego adresu IP na godzinę. |
| `rateLimitEmailPerDay` | `3` | Udane rezerwacje na jeden adres e-mail dziennie. |
| `rateLimitWhitelist` | – | Adresy IP bez limitów, np. Twojego biura lub na czas testów. |

`0` wyłącza limit. Po osiągnięciu limitu klient widzi komunikat „Too many attempts”.

## :material-translate: Języki i teksty

Strona rezerwacji, strona samoobsługi i e-maile rozszerzenia są dostępne po **polsku** i **angielsku**. Język jest dobierany według przeglądarki klienta, chyba że ustawia go formularz lub link.

| Co | Gdzie to zmienić |
|---|---|
| Teksty i komunikaty strony rezerwacji | **Administracja → Menedżer etykiet**, zakres *Booking*. |
| Opcje „What is it about” | **Menedżer encji → Booking Type → pole `reasons`**. |
| Tytuł i teksty formularza | W rekordzie formularza rezerwacji. |
| E-maile wysyłane przez rozszerzenie | **Administracja → Menedżer szablonów**. |

!!! tip "Strona dwujęzyczna"
    Teksty formularza są w jednym języku. Dla strony dwujęzycznej utwórz dwa formularze (np. `contact` i `contact-en`) z językiem wymuszonym w kodzie osadzania.
