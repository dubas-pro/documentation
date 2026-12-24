---
title: Bank Transactions – Dubas Open Banking
description: How Dubas Open Banking imports bank transactions and balances into EspoCRM, with sync schedule, bank request limits, transaction fields and statuses.
authors:
    - dubas s.c.
---

# Bank Transactions

Imported transactions are available in two places:

- The **Bank Transactions** list, containing transactions from all accounts.
- The **Bank Transactions** panel on each bank account.

![Bank account in EspoCRM with its imported transactions](images/bank-account.png)

## :material-sync: When Transactions Are Imported

The *Sync Open Banking Transactions* scheduled job runs four times a day, every 6 hours. You can also select **Sync Now** on a bank connection.

A transaction appears in EspoCRM once the bank has booked it. Pending transactions are not imported, as their details may still change. How quickly a transaction is booked depends on the bank.

!!! note "Request limits"
    Many banks allow only about four automated requests per day. **Sync Now** counts towards the same limit. When the limit is reached, the account is paused for 6 hours, as shown in its **Paused Until** field. Running the job more frequently is not recommended.

Each sync also re-checks the 7 days preceding the previous sync, so transactions booked late by the bank are not missed. A transaction that has already been imported is never imported again, even if you delete it in EspoCRM.

## :material-scale-balance: Account Balances

Each sync also updates the bank account balances:

- **Booked Balance** includes booked transactions only.
- **Available Balance** is the amount available to spend. Depending on the bank, it may include pending transactions and an overdraft limit.

**Balance Updated At** shows when the balances were received. They are not real-time and may differ from the current balance in your bank.

!!! note
    Not all banks provide both balances. If a balance is empty after a sync, either the bank does not provide it or the consent was given before balances were supported. In the latter case, click **Connect Bank** on the bank connection to renew the consent.

## :material-form-select: Fields

Data received from the bank is read-only.

| Field | Description |
| --- | --- |
| Title | A short description of the transaction. |
| Direction | *Inbound* for money received, *Outbound* for money sent. |
| Amount | The transaction amount and currency. |
| Booking Date, Value Date | Dates provided by the bank. |
| Counterparty, Counterparty IBAN | The other party to the transaction, as provided by the bank. If no IBAN is available, a local account number is used. |
| Counterparty Account | The corresponding account in EspoCRM. Editable. |
| Payment Details | The remittance information entered by the payer. |
| Transaction Type | The bank's name for the operation, for example a transfer or a fee, if provided. |
| Reference Number, Bank Reference | Additional identifiers, if provided by the bank. |

### Counterparty Account

This field links a transaction to an EspoCRM account. Once it is set, subsequent transactions with the same IBAN are recognized automatically. If it is empty when the transaction is booked, it is populated from the paid record.

When the account is known, records belonging to other accounts are not suggested based on the amount alone.

## :material-list-status: Booking Statuses

| Status | Meaning |
| --- | --- |
| Unmatched | No matching record was found. |
| Suggested | A matching record was found and is awaiting your confirmation. |
| Booked | The transaction is allocated to one or more records. |
| Ignored | The transaction is excluded from automatic matching. It can still be allocated manually. |

Use **Ignore** from the menu for transactions that do not require booking, such as bank fees or internal transfers.
