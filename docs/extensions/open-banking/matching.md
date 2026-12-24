---
title: Automatic Matching – Dubas Open Banking
description: How Dubas Open Banking matches bank transactions with invoices by document number, counterparty and amount, and how to enable automatic booking.
authors:
    - dubas s.c.
---

# Automatic Matching

After each sync, transactions with the status *Unmatched* or *Suggested* are compared with open records. Transactions from the last 90 days are re-checked, so a record created after the payment can still be matched.

## :material-format-list-checks: Matching Rules

| Condition | Matched By | Result |
| --- | --- | --- |
| The number is found in the payment details and the amount equals the amount due | Document number | Booked automatically if enabled, otherwise suggested. |
| The number is found in the payment details, but the amount differs | Document number | Suggested |
| No number, but exactly one record of the same account has the same amount due | Account and amount | Suggested |
| No number and the account is unknown, but exactly one record has the same amount due | Amount only | Suggested |
| Multiple possible records | – | Left for manual allocation |

Separators in numbers are ignored. For example, `INV/12/2026` is also recognized as `INV 12 2026` or `inv-12-2026`. For Sales Pack bills, the **Reference** field, which holds the supplier's invoice number, is used.

!!! tip
    Use numbers with a prefix, such as `CH-1042`. Numbers with fewer than 4 letters and digits are never booked automatically, as they may appear in payment details by coincidence.

## :material-robot-outline: Automatic Booking

Automatic booking is disabled by default. You can enable it on a bank connection, separately for each direction:

- **Book Inbound Automatically**
- **Book Outbound Automatically**

Only exact matches are booked: the number is found and the amount equals the amount due. A match based on the amount alone always requires confirmation.

If automatic booking fails, the transaction remains *Suggested* and the reason is shown in **Booking Error**.

We recommend working with suggestions for a while before enabling automatic booking.
