---
title: Allocating Transactions – Dubas Open Banking
description: Allocate bank transactions to invoices, bills and other records in EspoCRM, split payments, handle partial payments and create Sales Pack payments.
authors:
    - dubas s.c.
---

# Allocating Transactions

Allocation determines what a transaction paid for. A transaction can be allocated to a single record or split between several records, including records of different types.

## :material-check-decagram-outline: Confirming a Suggested Match

If the status is **Suggested**, review the **Document** and **Matched By** fields. To accept the match, select **Book Suggested Match** from the menu next to the **Edit** button. The available amount is allocated, up to the amount due.

## :material-hand-pointing-right: Allocating Manually

1. Open a transaction and click **Allocate**.
2. Click the button of a document type, for example **Invoices**, and select one or more records. If a match was suggested, the record is already on the list.
3. Adjust the amounts. By default, each record receives the remaining available amount, up to its amount due.
4. Click **Book**.

![Splitting a bank transaction between an invoice and a charge](images/allocate.png)

The following rules apply:

- An allocated amount cannot exceed the amount due of the record.
- The total cannot exceed the transaction amount.
- The record must be in the same currency as the transaction.
- The transaction does not have to be allocated in full. The remainder is shown in **Unallocated Amount**.

After booking, the result is shown in the **Allocations** panel.

![A booked bank transaction with its allocations](images/booked.png)

!!! note
    A booked transaction cannot be allocated further. To change the allocation or use the remaining amount, undo the allocation first and then allocate the transaction again.

## :material-cash-multiple: Partial Payments

If only part of the amount due is paid, the status of the record does not change. The record can be settled with further transactions. Once nothing remains to be paid, the record is marked as paid.

## :material-receipt-text-outline: Sales Pack Payments

When a transaction is allocated to Sales Pack invoices or bills, a payment is created in Sales Pack. Inbound transactions can be allocated to invoices, and outbound transactions to bills.

Before the first booking, set the **Payment Method** on the bank connection. The method must allow inbound payments and, if you intend to book bills, outbound payments as well.

- All invoices in one transaction must belong to the same customer, and all bills to the same supplier.
- The payment includes the unallocated amount, but not the amounts allocated to other record types.

For example, a transaction of 1,050 is split into 1,000 for an invoice and 40 for a charge. The Sales Pack payment amounts to 1,010, of which 10 remains unallocated.

## :material-undo: Undoing an Allocation

- **Without a Sales Pack payment:** select **Undo Allocation** from the menu. The records revert to their previous statuses.
- **With a Sales Pack payment:** delete the payment in Sales Pack. The allocation is undone automatically, including amounts allocated to other record types. Afterwards, check the status of the invoice or bill, as it is managed by Sales Pack.

The transaction is then set to **Ignored**, so that it is not booked again automatically. You can still allocate it again manually.
