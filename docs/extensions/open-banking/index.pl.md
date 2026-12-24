---
title: Dubas Open Banking dla EspoCRM
description: Import transakcji bankowych do EspoCRM przez Enable Banking (PSD2) i dopasowanie ich do faktur, rachunków i innych rekordów. Tylko odczyt, 30 krajów EOG.
authors:
    - dubas s.c.
---

# Dubas Open Banking dla EspoCRM

!!! tip "Zakup i cena"
    [Zapytaj o wycenę](https://dubas.pro/form/contact) · Wymaga EspoCRM 10.0+, PHP 8.3+

## :material-information-outline: Informacje ogólne

**Dubas Open Banking** importuje transakcje bankowe do EspoCRM i pomaga uzgadniać je z fakturami, rachunkami oraz innymi rekordami, które można opłacić. Dostęp do banków zapewnia [Enable Banking](https://enablebanking.com/) – licencjonowany dostawca usługi dostępu do informacji o rachunku (AISP) w rozumieniu dyrektywy PSD2.

Rozszerzenie działa wyłącznie w trybie odczytu. Nie może zlecać płatności ani wprowadzać żadnych zmian na Twoim rachunku bankowym.

![Transakcja bankowa zaimportowana do EspoCRM z sugerowanym dopasowaniem faktury](images/transaction.png)

## :material-star-outline: Funkcjonalności

- **Automatyczny import** transakcji przychodzących i wychodzących – domyślnie 4 razy dziennie lub na żądanie.
- **Salda rachunków** – saldo księgowe i dostępne każdego rachunku bankowego.
- **Sugerowane dopasowania** na podstawie numeru dokumentu, kontrahenta i kwoty.
- **Automatyczne księgowanie** dokładnych dopasowań (opcjonalnie).
- **Podział transakcji** – jedną transakcję można rozdzielić na wiele rekordów, z osobną kwotą dla każdego z nich.
- **Obsługa Sales Pack** – faktury i rachunki, wraz z automatycznym tworzeniem płatności.
- **Dowolne typy encji** – również własne. Sales Pack nie jest wymagany.
- **Interfejs wielojęzyczny** – angielski, polski i niemiecki.

## :material-playlist-check: Wymagania

- EspoCRM **10.0** lub nowszy.
- PHP **8.3** lub nowszy.
- Skonfigurowane [zadania zaplanowane](https://docs.espocrm.com/administration/server-configuration/#setting-up-crontab) EspoCRM (cron lub daemon).
- Bank obsługiwany przez Enable Banking. Zobacz [Obsługiwane kraje i banki](supported-banks.md).
- Własne konto w Enable Banking. Zobacz [Konfiguracja](setup.md).
- Sales Pack – tylko jeśli chcesz księgować płatności do jego faktur i rachunków.

!!! note "Opłaty Enable Banking"
    Enable Banking to odrębna usługa z własną umową i cennikiem. Jej opłaty nie są wliczone w cenę rozszerzenia. Aktualne warunki sprawdź bezpośrednio w Enable Banking.

## :material-download: Instalacja

1. Zaloguj się do EspoCRM jako administrator.
2. Przejdź do **Administracja → Rozszerzenia**.
3. Prześlij paczkę rozszerzenia i kliknij **Zainstaluj**.
4. Odśwież stronę.

Następnie przejdź do instrukcji [Konfiguracja](setup.md).

## :material-book-open-variant: Pojęcia

| Pojęcie | Znaczenie |
| --- | --- |
| **Aplikacja Enable Banking** | Dane uwierzytelniające API uzyskane w Enable Banking. |
| **Połączenie bankowe** | Połączenie z jednym bankiem, oparte na zgodzie udzielonej w tym banku. |
| **Rachunek bankowy** | Rachunek dostępny w ramach połączenia. Tworzony automatycznie. |
| **Transakcja bankowa** | Transakcja zaimportowana z rachunku bankowego. |
| **Alokacja transakcji** | Część transakcji przypisana do konkretnego rekordu. |
| **Typ dokumentu** | Typ encji, do którego można przypisywać transakcje. |

## :material-book-multiple-outline: Dokumentacja

- [Konfiguracja](setup.md) – rejestracja aplikacji w Enable Banking i połączenie z bankiem.
- [Obsługiwane kraje i banki](supported-banks.md)
- [Transakcje bankowe](transactions.md) – import, salda, pola i statusy.
- [Automatyczne dopasowanie](matching.md) – reguły dopasowania i automatyczne księgowanie.
- [Przypisywanie transakcji](allocation.md) – ręczne przypisywanie, płatności częściowe i płatności Sales Pack.
- [Typy dokumentów](document-types.md) – własne typy encji.
- [Dostęp i bezpieczeństwo](access.md)
- [Rozwiązywanie problemów](troubleshooting.md)

!!! tip "Zakup i cena"
    [Zapytaj o wycenę](https://dubas.pro/form/contact) · Wymaga EspoCRM 10.0+, PHP 8.3+
