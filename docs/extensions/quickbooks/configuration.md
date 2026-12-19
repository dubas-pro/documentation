---
title: Configuration – QuickBooks Integration
description: Synchronization settings, scheduled job and access rights of the QuickBooks Integration.
authors:
    - dubas s.c.
---

# Configuration

## :material-tune: Synchronization Settings

Synchronization settings are available under **Administration > QuickBooks Settings**.

| Setting | Description |
|---|---|
| **Enable Customers Sync** | New Accounts created in EspoCRM are automatically created as Customers in QuickBooks. |
| **Create customer if not exist** | When an invoice imported from QuickBooks refers to a customer that does not exist in EspoCRM, a new Account is created. If disabled, the invoice is imported without an Account. |
| **Enable records removal in QuickBooks** | Deleting an invoice in EspoCRM also deletes it in QuickBooks. Disabled by default, so a deletion in the CRM never removes accounting data. |
| **Currency** | Default currency used when QuickBooks does not provide one. |
| **How to manage products from QuickBooks** | *Don't create new products*: invoice lines are only linked to existing products. *Create new products*: missing products are created in EspoCRM. |

## :material-clock-outline: Scheduled Job

The integration provides the **Schedule Invoice Fetching** job. It periodically refreshes invoices that are still open, that is invoices that are not *Paid*, *Canceled* or *Rejected*. It acts as a safety net in case a webhook was missed.

The job is not created automatically. To enable it:

1. Go to **Administration > Scheduled Jobs** and click **Create Scheduled Job**.
2. Select **Schedule Invoice Fetching**.
3. Set the schedule, for example once a day: `0 3 * * *`.
4. Set the status to **Active** and save.

## :material-shield-account-outline: Access Rights

The integration adds the **QuickBooks** scope to Roles. Only users who have access to this scope can use the QuickBooks external account and the manual "Fetch from QuickBooks" actions.
