---
title: Dubas Open Banking for EspoCRM
description: Import bank transactions into EspoCRM via Enable Banking (PSD2) and match them with invoices, bills and other records. Read-only, 30 EEA countries.
authors:
    - dubas s.c.
---

# Dubas Open Banking for EspoCRM

!!! tip "Purchase and pricing"
    [Contact us for a quote](https://dubas.pro/form/contact) · Requires EspoCRM 10.0+, PHP 8.3+

## :material-information-outline: General Information

**Dubas Open Banking** imports bank transactions into EspoCRM and helps you reconcile them with invoices, bills and any other records that can be paid. Bank access is provided by [Enable Banking](https://enablebanking.com/), a licensed account information service provider (AISP) under PSD2.

The extension is strictly read-only. It cannot initiate payments or make any changes to your bank account.

![A bank transaction imported into EspoCRM with a suggested invoice match](images/transaction.png)

## :material-star-outline: Features

- **Automatic import** of inbound and outbound transactions, four times a day by default or on demand.
- **Account balances** – booked and available balances of each bank account.
- **Suggested matches** based on the document number, the counterparty and the amount.
- **Automatic booking** of exact matches (optional).
- **Split allocation** – one transaction can be divided between multiple records, with a separate amount for each.
- **Sales Pack support** – invoices and bills, including automatic creation of payments.
- **Any entity type** – including custom ones. Sales Pack is not required.
- **Multilingual interface** in English, Polish and German.

## :material-playlist-check: Requirements

- EspoCRM **10.0** or later.
- PHP **8.3** or later.
- Configured EspoCRM [scheduled jobs](https://docs.espocrm.com/administration/server-configuration/#setting-up-crontab) (cron or daemon).
- A bank supported by Enable Banking. See [Supported Countries and Banks](supported-banks.md).
- Your own Enable Banking account. See [Setup](setup.md).
- Sales Pack – only if you want to book payments for its invoices and bills.

!!! note "Enable Banking fees"
    Enable Banking is a separate service with its own contract and pricing. Its fees are not included in the price of the extension. Please check the current terms directly with Enable Banking.

## :material-download: Installation

1. Log in to EspoCRM as an administrator.
2. Go to **Administration → Extensions**.
3. Upload the extension package and click **Install**.
4. Refresh the page.

Then continue with the [Setup](setup.md) guide.

## :material-book-open-variant: Terminology

| Term | Meaning |
| --- | --- |
| **Enable Banking Application** | API credentials obtained from Enable Banking. |
| **Bank Connection** | A connection to a single bank, based on the consent you give in that bank. |
| **Bank Account** | An account available through a connection. Created automatically. |
| **Bank Transaction** | A transaction imported from a bank account. |
| **Transaction Allocation** | A portion of a transaction assigned to a specific record. |
| **Document Type** | An entity type to which transactions can be allocated. |

## :material-book-multiple-outline: Documentation

- [Setup](setup.md) – registering an Enable Banking application and connecting your bank.
- [Supported Countries and Banks](supported-banks.md)
- [Bank Transactions](transactions.md) – import, balances, fields and statuses.
- [Automatic Matching](matching.md) – matching rules and automatic booking.
- [Allocating Transactions](allocation.md) – manual allocation, partial payments and Sales Pack payments.
- [Document Types](document-types.md) – using custom entity types.
- [Access and Security](access.md)
- [Troubleshooting](troubleshooting.md)

!!! tip "Purchase and pricing"
    [Contact us for a quote](https://dubas.pro/form/contact) · Requires EspoCRM 10.0+, PHP 8.3+
