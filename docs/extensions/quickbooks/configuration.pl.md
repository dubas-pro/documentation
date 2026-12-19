---
title: Konfiguracja – Integracja QuickBooks
description: Ustawienia synchronizacji, zadanie zaplanowane i uprawnienia integracji QuickBooks.
authors:
    - dubas s.c.
---

# Konfiguracja

## :material-tune: Ustawienia synchronizacji

Ustawienia synchronizacji znajdują się w **Administracja > QuickBooks Settings**.

| Ustawienie | Opis |
|---|---|
| **Enable Customers Sync** | Nowe konta utworzone w EspoCRM są automatycznie zakładane jako klienci (Customers) w QuickBooks. |
| **Create customer if not exist** | Gdy faktura zaimportowana z QuickBooks wskazuje klienta, którego nie ma w EspoCRM, tworzone jest nowe konto. Po wyłączeniu faktura jest importowana bez konta. |
| **Enable records removal in QuickBooks** | Usunięcie faktury w EspoCRM usuwa ją również w QuickBooks. Domyślnie wyłączone, aby usunięcie rekordu w CRM nigdy nie kasowało danych księgowych. |
| **Currency** | Domyślna waluta, używana gdy QuickBooks jej nie przekazuje. |
| **How to manage products from QuickBooks** | *Don't create new products*: pozycje faktur są łączone wyłącznie z istniejącymi produktami. *Create new products*: brakujące produkty są tworzone w EspoCRM. |

## :material-clock-outline: Zadanie zaplanowane

Integracja udostępnia zadanie **Schedule Invoice Fetching**. Okresowo odświeża ono faktury, które są nadal otwarte, czyli nie mają statusu *Paid*, *Canceled* ani *Rejected*. Stanowi zabezpieczenie na wypadek pominięcia webhooka.

Zadanie nie jest tworzone automatycznie. Aby je włączyć:

1. Przejdź do **Administracja > Zaplanowane zadania** i kliknij **Utwórz zaplanowane zadanie**.
2. Wybierz **Schedule Invoice Fetching**.
3. Ustaw harmonogram, na przykład raz dziennie: `0 3 * * *`.
4. Ustaw status na **Aktywne** i zapisz.

## :material-shield-account-outline: Uprawnienia

Integracja dodaje do ról zakres **QuickBooks**. Tylko użytkownicy z dostępem do tego zakresu mogą korzystać z konta zewnętrznego QuickBooks oraz z ręcznych akcji „Fetch from QuickBooks”.
