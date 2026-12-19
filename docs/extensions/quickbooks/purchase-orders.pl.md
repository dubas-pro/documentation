---
title: Zamówienia zakupu – Integracja QuickBooks
description: Synchronizacja zamówień zakupu między EspoCRM Sales Pack a QuickBooks Online.
authors:
    - dubas s.c.
---

# Zamówienia zakupu

Zamówienia zakupu z Sales Pack są synchronizowane w obu kierunkach.

## :material-download: QuickBooks → EspoCRM

- Zamówienia zakupu utworzone lub zmienione w QuickBooks są importowane wraz z numerem, datami, kwotami i pozycjami.
- Dostawca (Vendor) jest dopasowywany do rekordu **Supplier**. Brakujący dostawca jest tworzony automatycznie.
- Gdy zamówienie zostanie wysłane e-mailem z QuickBooks, jego status zmienia się z *Draft* na *Released*.
- Zamówienia usunięte w QuickBooks są usuwane z EspoCRM.

## :material-upload: EspoCRM → QuickBooks

Zamówienie zakupu jest wysyłane do QuickBooks, gdy w EspoCRM otrzyma status **Released**. Przed zwolnieniem upewnij się, że:

- zamówienie ma przypisanego dostawcę (**Supplier**). Jeśli dostawca nie istnieje jeszcze w QuickBooks, zostanie utworzony jako Vendor,
- każda pozycja ma **produkt** powiązany z pozycją (item) QuickBooks.

Jeśli któryś warunek nie jest spełniony, przy zapisie pojawi się czytelny komunikat błędu, a do QuickBooks nic nie zostanie wysłane.

!!! note "Uwaga"
    Usunięcie zamówienia zakupu w EspoCRM nie usuwa go w QuickBooks.

## :material-gesture-tap-button: Akcje ręczne

- **Fetch purchase order from QuickBooks** w menu widoku szczegółów.
- **Fetch selected Purchase Orders**, akcja masowa w widoku listy.
