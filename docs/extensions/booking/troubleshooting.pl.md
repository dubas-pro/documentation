---
title: Bezpieczeństwo i rozwiązywanie problemów – Dubas Booking
description: Zalecana konfiguracja bezpieczeństwa i rozwiązania typowych problemów z Dubas Booking.
authors:
    - dubas s.c.
---

# Bezpieczeństwo i rozwiązywanie problemów

## :material-shield-lock-outline: Bezpieczeństwo

Strony rezerwacji są publiczne, dlatego rozszerzenie zaprojektowano defensywnie: strony publiczne nigdy nie ujawniają danych z CRM, każde zgłoszenie jest weryfikowane na serwerze, boty zatrzymuje captcha i limity żądań, podwójne rezerwacje są niemożliwe, a każdy link dla klienta jest podpisany i daje dostęp tylko do jednej rezerwacji.

Zalecana konfiguracja:

- [ ] Wpisz swoje domeny w polu *Domains allowed to embed the form*.
- [ ] Pozwól użytkownikom widzieć tylko własne **Calendar Sources** – zawierają tajne linki do kalendarzy.
- [ ] Ogranicz pole **Booking details** (adres IP, przeglądarka) w Zabezpieczeniach na poziomie pól i uwzględnij te dane w polityce prywatności.
- [ ] Za proxy ustaw `ipHeader` i `trustedProxies` – zobacz [Ustawienia](settings.md#client-ip-behind-a-proxy).
- [ ] W przypadku popularnych formularzy publicznych używaj Cloudflare Turnstile.
- [ ] Nie udostępniaj sekretu Jwt.

Problemy z bezpieczeństwem zgłaszaj nam poufnie [przez formularz](https://dubas.pro/form/contact).

## :material-calendar-blank-outline: Brak wolnych terminów

Otwórz **Availability diagnostics** w menu typu rezerwacji i sprawdź:

1. **Użytkowników** – typ ma ustawione *Available users* i są oni aktywni.
2. **Godziny pracy** – użytkownicy mają Kalendarz czasu pracy obejmujący ten dzień.
3. **Booking hours** typu – brak reguły `off` dla tego dnia.
4. **Minimum notice** i **Earliest start** – nie sięgają zbyt daleko w przyszłość.
5. **Book ahead (days)** – wartość nie jest zbyt mała.
6. **All attend** – jedna stale zajęta osoba ukrywa wszystkie terminy.

## :material-calendar-alert: Zajęte godziny są pomijane { #busy-times-are-ignored }

1. Uruchom **Availability diagnostics** dla tego dnia. Często wolny jest inny użytkownik i to on dostaje termin (*One at random*).
2. Otwórz źródło kalendarza, kliknij **Sync now** i sprawdź *Last error*.
3. Jeśli działa tylko po **Sync now**, cron EspoCRM nie jest uruchomiony.
4. Link musi być **tajnym / opublikowanym adresem ICS** kalendarza.
5. Wydarzenia oznaczone jako *Wolny* oraz odwołane wydarzenia nie blokują terminów.

## :material-speedometer: „Too Many Attempts”

Osiągnięto limit żądań. Na czas testów dodaj swój adres IP do `rateLimitWhitelist`. Za proxy skonfiguruj `ipHeader` i `trustedProxies`.

## :material-timer-off-outline: „The Form Has Expired”

Strona była otwarta dłużej niż 6 godzin albo formularz został już wysłany. Wystarczy odświeżyć stronę.

## :material-eye-off-outline: Formularz nie wyświetla się na mojej stronie

- Twoja domena nie jest wpisana w polu *Domains allowed to embed the form*.
- Twój serwer WWW lub proxy wysyła nagłówek `X-Frame-Options` dla stron rezerwacji.

## :material-link-off: Link w e-mailu wygasł

Rezerwacja ma status *Held* lub *Not Held*, link jest starszy niż `manageLinkDays` albo sekret Jwt został zmieniony.

## :material-paperclip-off: Do e-maila nie dołączono zaproszenia

E-mail musi zawierać link do rezerwacji wygenerowany helperem (lub mieć rezerwację jako rekord nadrzędny – Parent), musi być wysłany do klienta lub gościa i to przez użytkownika, który widzi rezerwację.

## :material-eye-outline: Nowe pola są niewidoczne

Dodaj je w **Menedżerze układów**. Po instalacji lub aktualizacji uruchom **Wyczyść pamięć podręczną** i **Przebuduj**.

## :material-lifebuoy: Nadal masz problem?

[Skontaktuj się z nami](https://dubas.pro/form/contact) i podaj wersję EspoCRM, wersję rozszerzenia oraz opis problemu.
