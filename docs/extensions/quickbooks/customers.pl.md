---
title: Klienci – Integracja QuickBooks
description: Synchronizacja kont EspoCRM z klientami QuickBooks.
authors:
    - dubas s.c.
---

# Klienci

**Konta** w EspoCRM odpowiadają **klientom (Customers)** w QuickBooks.

## :material-download: QuickBooks → EspoCRM

Klienci utworzeni lub zmienieni w QuickBooks aktualizują odpowiadające im konto:

- nazwę,
- e-mail i telefon,
- adres rozliczeniowy,
- **QuickBooks Balance**, czyli saldo otwartych należności klienta wraz z walutą.

Pola, które są puste w QuickBooks, nie nadpisują danych wprowadzonych już w EspoCRM. Saldo jest odświeżane także przy każdej zmianie faktur lub płatności klienta.

## :material-upload: EspoCRM → QuickBooks

Gdy opcja **Enable Customers Sync** jest włączona, nowe konto utworzone w EspoCRM jest zakładane w QuickBooks wraz z adresem rozliczeniowym, e-mailem i telefonem.

Klient jest też tworzony w QuickBooks automatycznie, gdy wystawiasz fakturę dla konta, które nie jest jeszcze powiązane z QuickBooks.

## :material-link-variant: Powiązane rekordy

Widok szczegółów konta pokazuje **płatności** i **projekty** klienta z QuickBooks.
