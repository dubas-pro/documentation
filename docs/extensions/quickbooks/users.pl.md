---
title: Pracownicy i dostawcy – Integracja QuickBooks
description: Powiązanie użytkowników EspoCRM z pracownikami i dostawcami w QuickBooks.
authors:
    - dubas s.c.
---

# Pracownicy i dostawcy

**Użytkowników** EspoCRM można powiązać z **pracownikami (Employees)** i **dostawcami (Vendors)** w QuickBooks. Dostawcy to w tym przypadku np. współpracujący z Tobą podwykonawcy.

## :material-account-plus-outline: EspoCRM → QuickBooks

- Zaznacz **Quickbooks Employee** u użytkownika, aby utworzyć go w QuickBooks jako pracownika.
- Zaznacz **Quickbooks Vendor** u użytkownika, aby utworzyć go w QuickBooks jako dostawcę.
- Gdy powiązany użytkownik zostanie usunięty w EspoCRM, pracownik jest **dezaktywowany** w QuickBooks. QuickBooks nie pozwala usuwać pracowników.

## :material-account-arrow-left-outline: QuickBooks → EspoCRM

- Pracownicy i dostawcy utworzeni lub zmienieni w QuickBooks są dopasowywani do użytkowników EspoCRM po **adresie e-mail** i aktualizowani.
- Gdy pracownik lub dostawca zostanie usunięty w QuickBooks, użytkownik EspoCRM jest jedynie **odłączany** od QuickBooks. Samo konto użytkownika nigdy nie jest usuwane.

## :material-link-variant: Powiązanie istniejącego użytkownika

Jeśli pracownik istnieje już w obu systemach, otwórz użytkownika w EspoCRM i wybierz z menu **Link User to Employee in QuickBooks**. EspoCRM odnajdzie odpowiedniego pracownika w QuickBooks i połączy oba rekordy.
