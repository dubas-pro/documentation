---
title: Customers – QuickBooks Integration
description: Synchronization of EspoCRM Accounts with QuickBooks Customers.
authors:
    - dubas s.c.
---

# Customers

EspoCRM **Accounts** correspond to QuickBooks **Customers**.

## :material-download: QuickBooks → EspoCRM

Customers created or changed in QuickBooks update the matching Account:

- name,
- e-mail and phone,
- billing address,
- **QuickBooks Balance**, the open balance of the customer, with its currency.

Fields that are empty in QuickBooks do not overwrite data already entered in EspoCRM. The balance is also refreshed whenever invoices or payments of the customer change.

## :material-upload: EspoCRM → QuickBooks

When **Enable Customers Sync** is enabled, a new Account created in EspoCRM is created in QuickBooks together with its billing address, e-mail and phone.

A customer is also created in QuickBooks automatically when you create an invoice for an Account that is not yet linked to QuickBooks.

## :material-link-variant: Related Records

The Account detail view shows the customer's QuickBooks **Payments** and **Projects**.
