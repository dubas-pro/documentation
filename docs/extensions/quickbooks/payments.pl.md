---
title: Płatności – Integracja QuickBooks
description: Import płatności z QuickBooks do EspoCRM.
authors:
    - dubas s.c.
---

# Płatności

Płatności są rejestrowane w QuickBooks i importowane do EspoCRM. W EspoCRM są dostępne tylko do odczytu, dzięki czemu QuickBooks pozostaje jedynym źródłem prawdy dla księgowości.

## :material-cash-multiple: Model danych

- **Payment (płatność)**: płatność otrzymana od klienta, z kwotą, datą, metodą płatności, kontem i projektem.
- **Payment Item (pozycja płatności)**: część płatności przypisana do konkretnej faktury. Jedna płatność może pokrywać kilka faktur.
- **Payment Method (metoda płatności)**: metody płatności zdefiniowane w QuickBooks.

## :material-sync: Jak to działa

- Płatności utworzone, zmienione i usunięte w QuickBooks są odzwierciedlane w EspoCRM.
- Pozycje płatności są łączone z odpowiednimi fakturami. Saldo i status faktury są aktualizowane, więc w pełni opłacona faktura otrzymuje status *Paid*.
- Saldo klienta jest odświeżane po każdej zmianie.

Płatności są widoczne w widokach szczegółów **konta**, **faktury** i **projektu**.
