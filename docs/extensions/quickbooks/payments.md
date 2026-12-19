---
title: Payments – QuickBooks Integration
description: Importing QuickBooks payments into EspoCRM.
authors:
    - dubas s.c.
---

# Payments

Payments are recorded in QuickBooks and imported into EspoCRM. They are read-only in EspoCRM, so QuickBooks stays the source of truth for accounting.

## :material-cash-multiple: Data Model

- **Payment**: a payment received from a customer, with its amount, date, payment method, Account and Project.
- **Payment Item**: the part of a payment applied to a specific invoice. One payment can cover several invoices.
- **Payment Method**: the payment methods defined in QuickBooks.

## :material-sync: How It Works

- Created, updated and deleted payments in QuickBooks are reflected in EspoCRM.
- Payment items are linked to the matching invoices. The invoice balance and status are updated, so a fully paid invoice becomes *Paid*.
- The customer's balance is refreshed after each change.

Payments are visible on the **Account**, **Invoice** and **Project** detail views.
