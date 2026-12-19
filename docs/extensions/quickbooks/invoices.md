---
title: Invoices – QuickBooks Integration
description: Invoice synchronization between EspoCRM Sales Pack and QuickBooks Online.
authors:
    - dubas s.c.
---

# Invoices

Invoices from the Sales Pack are synchronized in both directions.

## :material-download: QuickBooks → EspoCRM

When an invoice is created or changed in QuickBooks, EspoCRM imports:

- **number** and **name**: the invoice number from QuickBooks,
- dates, amounts and **invoice balance**,
- the customer's **purchase order number**,
- **QuickBooks Invoice Link**, the online version of the invoice,
- the related **Account** and **Project**,
- **line items**, matched to existing products, or creating new ones depending on the [configuration](configuration.md),
- **Invoice File**, the PDF version of the invoice.

!!! info "Invoices without a number"
    QuickBooks can send an invoice before it has a number. In that case EspoCRM uses the temporary number `QB-<id>` and fetches the invoice again a few minutes later to pick up the final number.

### Status Mapping

| Situation in QuickBooks | Status in EspoCRM |
|---|---|
| Invoice voided | Canceled |
| Invoice fully paid (balance 0) | Paid |
| Invoice e-mailed to the customer | Sent |
| Otherwise | Draft |

Invoices that are *Canceled* or *Rejected* in EspoCRM keep their status.

## :material-upload: EspoCRM → QuickBooks

- A new invoice created in EspoCRM is created in QuickBooks with its customer, addresses, due date, description and line items. If the customer does not exist in QuickBooks yet, it is created first.
- Products are linked to QuickBooks items when the product has a QuickBooks item assigned.
- Canceling an invoice in EspoCRM **voids** it in QuickBooks.
- Deleting an invoice in EspoCRM deletes it in QuickBooks, but only when **Enable records removal in QuickBooks** is enabled.

## :material-gesture-tap-button: Manual Actions

- **Fetch invoice from QuickBooks**, in the invoice detail view menu, refreshes a single invoice.
- **Fetch selected Invoices**, a mass action in the list view, refreshes many invoices at once.

Use these actions when you need the newest data immediately or a webhook was missed.

## :material-account-cash-outline: Payments

Payments applied to the invoice in QuickBooks are shown in the **Payment Items** panel of the invoice. See [Payments](payments.md).
