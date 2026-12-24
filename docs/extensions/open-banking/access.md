---
title: Access and Security – Dubas Open Banking
description: Configure role-based access to bank transactions in EspoCRM and learn how Dubas Open Banking protects bank credentials, private keys and financial data.
authors:
    - dubas s.c.
---

# Access and Security

## :material-account-key-outline: Roles

Administrators have full access. For other users, configure access at **Administration → Roles**.

| Action | Required permissions |
| --- | --- |
| View transactions | *Read* access to Bank Transactions and Bank Accounts |
| View allocations | *Read* access to Transaction Allocations |
| Allocate transactions and undo allocations | *Edit* access to Bank Transactions and to the records being paid |
| Book Sales Pack invoices and bills | Additionally, *Create* access to Payments |
| Sync, connect and disconnect a bank | *Edit* access to Bank Connections |

Enable Banking Applications and Document Types are available to administrators only. We recommend that bank connections are also created by administrators.

!!! warning
    Access to bank transactions cannot be restricted to specific accounts. A user with *Read* access sees the transactions of all connected bank accounts.

## :material-shield-lock-outline: Security

- The extension can only read account information. It cannot make payments.
- You log in on the website of your bank or Enable Banking. Bank login credentials are never entered into or stored in EspoCRM.
- The private key is stored encrypted and is not exposed through the API.
- Each company uses its own Enable Banking application. Data flows directly from Enable Banking to your EspoCRM.
- You can revoke access at any time with **Disconnect**, or in your bank if it provides a list of consents.

Imported transactions contain personal and financial data. Grant access only to users who need it, and include this data in your privacy documentation (e.g. your GDPR records of processing).
