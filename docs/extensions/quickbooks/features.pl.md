---
title: Funkcjonalności – Integracja QuickBooks
description: Pełna lista funkcjonalności integracji Dubas QuickBooks dla EspoCRM.
authors:
    - dubas s.c.
---

# Funkcjonalności

Rozszerzenie łączy EspoCRM z **QuickBooks Online** (API v3, OAuth 2.0). Działa razem z rozszerzeniem **Sales Pack**, które dostarcza faktury, zamówienia zakupu i dostawców.

## :material-connection: Połączenie i konfiguracja

- **Połączenie OAuth 2.0** z QuickBooks (**Administracja > Integracje > QuickBooks**) z automatycznym odświeżaniem tokenów.
- **Wybór firmy QuickBooks (Realm ID)**. Nazwa podłączonej firmy jest widoczna w EspoCRM.
- **Webhook Verifier Token** do weryfikacji podpisu przychodzących webhooków.
- **Ustawienia QuickBooks** (**Administracja > QuickBooks Settings**):
    - synchronizacja klientów do QuickBooks (włącz/wyłącz),
    - tworzenie konta w EspoCRM, gdy faktura z QuickBooks wskazuje nieznanego klienta,
    - usuwanie faktur w QuickBooks po ich usunięciu w EspoCRM,
    - domyślna waluta,
    - tworzenie nowych produktów z pozycji faktur QuickBooks (lub nie).
- **Uprawnienia:** osobny zakres QuickBooks w rolach.

Zobacz [Połączenie z QuickBooks](authorization.md) i [Konfiguracja](configuration.md).

## :material-webhook: Synchronizacja QuickBooks → EspoCRM (webhooki)

- **Odbiór i weryfikacja:** zdarzenia z QuickBooks są odbierane w czasie rzeczywistym i weryfikowane na podstawie podpisu.
- **Przetwarzanie w tle:**
    - zdarzenia trafiają do kolejki i są przetwarzane w tle,
    - opóźnienie ok. 1 minuty pozwala scalić wiele zmian tego samego rekordu,
    - statusy: Created → Processing → Success / Skipped / Failed, wraz z komunikatem błędu,
    - każde zdarzenie jest powiązane z odpowiednim rekordem w EspoCRM.

| Encja QuickBooks | Encja EspoCRM | Operacje |
|---|---|---|
| Invoice | Faktura (Sales Pack) | Create, Update, Delete, Void, Emailed |
| PurchaseOrder | Zamówienie zakupu (Sales Pack) | Create, Update, Delete, Emailed |
| Customer | Konto | Create, Update, Delete |
| Payment | Płatność + pozycje płatności | Create, Update, Delete |
| Employee | Użytkownik | Create, Update, Delete (odłączenie) |
| Vendor | Użytkownik | Create, Update, Delete (odłączenie) |

Zobacz [Webhooki](webhooks.md).

## :material-file-document-outline: Faktury

- **Import z QuickBooks:**
    - numer (tymczasowy `QB-<id>` do czasu nadania numeru w QuickBooks),
    - daty, kwoty, saldo, numer zamówienia klienta, link do faktury online, konto i projekt,
    - pozycje dopasowane do produktów (opcjonalnie tworzonych automatycznie),
    - plik PDF faktury jako załącznik,
    - ponowne pobranie faktury bez numeru po kilku minutach.
- **Mapowanie statusów:**
    - unieważniona (void) → Canceled,
    - opłacona → Paid,
    - wysłana e-mailem → Sent,
    - w pozostałych przypadkach → Draft,
    - statusy Canceled i Rejected nie są nadpisywane.
- **EspoCRM → QuickBooks:**
    - utworzenie faktury (adresy, termin płatności, opis, pozycje); brakujący klient jest zakładany automatycznie,
    - anulowanie w EspoCRM → unieważnienie (void) w QuickBooks,
    - usunięcie w EspoCRM → usunięcie w QuickBooks (opcjonalnie).
- **Akcje ręczne:** pobranie pojedynczej faktury oraz akcja masowa dla zaznaczonych faktur.
- **Automatyczne przypisanie konta** na podstawie projektu.
- **Zadanie cykliczne** odświeżające otwarte faktury.

Zobacz [Faktury](invoices.md).

## :material-cart-outline: Zamówienia zakupu

- **Import z QuickBooks:** numer, pozycje, dostawca (tworzony w EspoCRM, jeśli nie istnieje).
- **Status:** wysłanie e-mailem z QuickBooks → Released.
- **EspoCRM → QuickBooks:** zamówienie jest tworzone przy zwolnieniu (Released); brakujący dostawca jest zakładany automatycznie.
- **Akcje ręczne:** pobranie pojedyncze i masowe.

Zobacz [Zamówienia zakupu](purchase-orders.md).

## :material-account-group-outline: Klienci

- **Import i aktualizacja z QuickBooks:** nazwa, saldo z walutą, e-mail, telefon, adres rozliczeniowy.
- **Wysyłanie nowych kont do QuickBooks** (opcjonalnie).
- **Odświeżanie salda klienta** po zmianach faktur i płatności.
- **Płatności i projekty** widoczne na koncie.

Zobacz [Klienci](customers.md).

## :material-cash-multiple: Płatności

- **Płatności, pozycje płatności i metody płatności** z QuickBooks.
- **Powiązania:** płatności są łączone z fakturami, kontami i projektami.

Zobacz [Płatności](payments.md).

## :material-briefcase-outline: Projekty QuickBooks

- **Rejestracja projektu** w EspoCRM na podstawie ID z QuickBooks.
- **Automatyczne powiązanie** konta, faktur i płatności projektu.
- **Akcja ręczna:** odświeżenie danych projektu.

Zobacz [Projekty](projects.md).

## :material-account-tie-outline: Użytkownicy: pracownicy i dostawcy

- **Wysyłanie do QuickBooks:** użytkownik oznaczony jako Employee lub Vendor jest zakładany w QuickBooks.
- **Dopasowanie po adresie e-mail** przy imporcie z QuickBooks.
- **Usunięcie użytkownika w EspoCRM** dezaktywuje pracownika w QuickBooks.
- **Usunięcie w QuickBooks** jedynie odłącza użytkownika w EspoCRM.
- **Akcja ręczna:** powiązanie użytkownika z pracownikiem w QuickBooks.

Zobacz [Pracownicy i dostawcy](users.md).

## :material-tools: Narzędzia

- **Polecenia konsoli** do pobrania i podglądu rekordu z QuickBooks.
- **Log webhooków** w panelu administracyjnym.
- **Ochrona przed pętlą synchronizacji:** zmiany przychodzące z QuickBooks nie są odsyłane z powrotem.

## :material-alert-circle-outline: Ograniczenia

- **Zamówienia zakupu:** usunięcie zamówienia w EspoCRM nie usuwa go w QuickBooks.
- **Produkty:** nie są synchronizowane jako osobny katalog.
- **Projekty:** nie można ich tworzyć przez API QuickBooks.
- **Zadanie cykliczne** odświeżania faktur trzeba dodać ręcznie w Zaplanowanych zadaniach.
