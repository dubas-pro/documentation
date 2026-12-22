---
title: Integracja Dubas QuickBooks dla EspoCRM
description: Synchronizacja faktur, zamówień zakupu, klientów, płatności, projektów i pracowników między EspoCRM a QuickBooks Online.
authors:
    - dubas s.c.
---

# Integracja Dubas QuickBooks dla EspoCRM

!!! tip "Zakup, cena i demo"
    [Integracja QuickBooks Online w devcrm.it](https://devcrm.it/pl/product/quickbooks/?ref=docs) · Wymaga EspoCRM 8.0.0+, Sales Pack

## :material-information-outline: Informacje ogólne

Integracja QuickBooks łączy EspoCRM z **QuickBooks Online**. Dba o spójność faktur, zamówień zakupu, klientów, płatności, projektów, pracowników i dostawców między CRM a systemem księgowym. Dane wprowadzasz w jednym miejscu, bez duplikatów i ręcznego przepisywania.

Pełną listę możliwości znajdziesz w sekcji [Funkcjonalności](features.md).

## :material-playlist-check: Wymagania

- EspoCRM w wersji **8.0.0** lub wyższej.
- PHP **8.1 – 8.4**.
- Zainstalowane rozszerzenie **Sales Pack** (faktury, zamówienia zakupu, dostawcy, produkty).
- Firma w **QuickBooks Online**. QuickBooks Desktop nie jest obsługiwany.
- Aplikacja utworzona w [portalu Intuit Developer](https://developer.intuit.com/app/developer/myapps). Jest potrzebna do uzyskania kluczy API i obsługi webhooków.
- EspoCRM dostępny z internetu przez **HTTPS**, aby QuickBooks mógł dostarczać webhooki.
- Skonfigurowany i działający cron EspoCRM. Synchronizacja odbywa się w zadaniach w tle.

## :material-view-grid-plus: Instalacja

1. Zaloguj się do EspoCRM jako administrator.
2. Przejdź do **Administracja > Rozszerzenia**.
3. Wgraj paczkę otrzymaną od dubas s.c. i kliknij **Instaluj**.
4. Po instalacji wyczyść pamięć podręczną i przebuduj system (**Administracja > Wyczyść pamięć podręczną**, **Administracja > Przebuduj**).

## :material-rocket-launch-outline: Szybki start

1. [Połącz EspoCRM z QuickBooks](authorization.md).
2. [Skonfiguruj webhooki](webhooks.md), aby zmiany wprowadzone w QuickBooks automatycznie trafiały do EspoCRM.
3. [Dostosuj ustawienia synchronizacji](configuration.md).
4. Opcjonalnie [zarejestruj projekty QuickBooks](projects.md).

## :material-sync: Co jest synchronizowane

| Obszar | QuickBooks → EspoCRM | EspoCRM → QuickBooks |
|---|---|---|
| [Faktury](invoices.md) | Tworzenie, aktualizacja, status płatności, unieważnienie, usunięcie, PDF | Tworzenie, unieważnienie, usunięcie (opcjonalnie) |
| [Zamówienia zakupu](purchase-orders.md) | Tworzenie, aktualizacja, usunięcie, status „wysłane” | Tworzenie przy zwolnieniu |
| [Klienci](customers.md) | Tworzenie, aktualizacja, usunięcie, saldo | Tworzenie (opcjonalnie) |
| [Płatności](payments.md) | Tworzenie, aktualizacja, usunięcie | — |
| [Projekty](projects.md) | Powiązane faktury i płatności | — |
| [Pracownicy i dostawcy](users.md) | Tworzenie, aktualizacja, dezaktywacja | Tworzenie, dezaktywacja |

## :material-alert-circle-outline: Ograniczenia

- Obsługiwany jest wyłącznie **QuickBooks Online**.
- Projektów nie można tworzyć przez API QuickBooks. Należy je zarejestrować ręcznie, zobacz [Projekty](projects.md).
- Produkty nie są synchronizowane jako osobny katalog. Są dopasowywane lub tworzone wyłącznie podczas importu pozycji faktur.

## :material-lifebuoy: Wsparcie

Jeśli coś nie działa zgodnie z oczekiwaniami, zajrzyj najpierw do sekcji [Rozwiązywanie problemów](troubleshooting.md). Możesz też napisać do nas na adres **contact@dubas.pro**.

!!! tip "Zakup, cena i demo"
    [Integracja QuickBooks Online w devcrm.it](https://devcrm.it/pl/product/quickbooks/?ref=docs) · Wymaga EspoCRM 8.0.0+, Sales Pack
