---
title: Źródła kalendarzy – Dubas Booking
description: Podłącz kalendarze Google, Outlook i iCloud, aby zajęte w nich godziny blokowały terminy rezerwacji.
authors:
    - dubas s.c.
---

# Źródła kalendarzy

**Calendar Source** (źródło kalendarza) podłącza zewnętrzny kalendarz użytkownika, aby zajęte w nim godziny blokowały terminy rezerwacji. Wydarzenia, które są już w kalendarzu użytkownika w EspoCRM (połączenia, spotkania), blokują terminy automatycznie, bez żadnej konfiguracji.

## :material-plus-circle-outline: Dodawanie kalendarza

1. Przejdź do **Calendar Sources → Create**.
2. Wybierz użytkownika (**User**), do którego należy kalendarz.
3. Wklej **ICS link** kalendarza (zobacz poniżej) i zapisz.
4. Kliknij **Sync now** w menu rekordu, aby od razu go wczytać.

Użytkownik może mieć kilka źródeł, na przykład kalendarz służbowy i prywatny. Kalendarze są synchronizowane automatycznie co 5 minut.

## :material-link-variant: Jak uzyskać link ICS

=== "Google Calendar"

    Ustawienia kalendarza → *Ustawienia moich kalendarzy* → wybierz kalendarz → **Integracja kalendarza** → **Tajny adres w formacie iCal**.

=== "Outlook / Microsoft 365"

    Outlook w przeglądarce → Ustawienia → Kalendarz → **Udostępnione kalendarze** → *Publikowanie kalendarza* → wybierz kalendarz i co najmniej **Może wyświetlać, kiedy jestem zajęty** → **Publikuj** → skopiuj link **ICS**.

=== "iCloud"

    Aplikacja Kalendarz → udostępnij kalendarz jako **Kalendarz publiczny** → skopiuj link.

!!! warning "Te linki są tajne"
    Każdy, kto ma link, może odczytać kalendarz. Skonfiguruj role tak, aby użytkownicy widzieli tylko własne źródła kalendarzy.

## :material-incognito: Prywatność

Zapisywane są wyłącznie godziny rozpoczęcia i zakończenia – nigdy tytuły, opisy ani uczestnicy wydarzeń. Klienci nigdy nie widzą, dlaczego dany termin jest niedostępny.

## :material-heart-pulse: Sprawdzanie kalendarza

Rekord pokazuje pola **Last sync**, **Last error** i **Busy times (60 days)**. Jeśli zajęte godziny nadal są pomijane, zajrzyj do sekcji [Rozwiązywanie problemów](troubleshooting.md#busy-times-are-ignored).
