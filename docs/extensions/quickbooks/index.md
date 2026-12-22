---
title: Dubas QuickBooks Integration for EspoCRM
description: Synchronize invoices, purchase orders, customers, payments, projects and employees between EspoCRM and QuickBooks Online.
authors:
    - dubas s.c.
---

# Dubas QuickBooks Integration for EspoCRM

!!! tip "Buy, pricing and demo"
    [QuickBooks Online Integration on devcrm.it](https://devcrm.it/product/quickbooks/?ref=docs) · Requires EspoCRM 8.0.0+, Sales Pack

## :material-information-outline: General Information

The QuickBooks Integration connects EspoCRM with **QuickBooks Online**. It keeps invoices, purchase orders, customers, payments, projects, employees and vendors consistent between your CRM and your accounting system. You enter data in one place and avoid duplicates and manual copying.

For a complete list of capabilities, see [Features](features.md).

## :material-playlist-check: Requirements

- EspoCRM **8.0.0** or higher.
- PHP **8.1 – 8.4**.
- **Sales Pack** extension installed (Invoices, Purchase Orders, Suppliers, Products).
- A **QuickBooks Online** company. QuickBooks Desktop is not supported.
- An app created in the [Intuit Developer portal](https://developer.intuit.com/app/developer/myapps). You need it for the API keys and the webhooks.
- EspoCRM reachable from the internet over **HTTPS**, so QuickBooks can deliver webhooks.
- EspoCRM cron configured and running. Synchronization runs in background jobs.

## :material-view-grid-plus: Installation

1. Log in to EspoCRM as an administrator.
2. Go to **Administration > Extensions**.
3. Upload the package provided by dubas s.c. and click **Install**.
4. After installation, clear the cache and rebuild (**Administration > Clear Cache**, **Administration > Rebuild**).

## :material-rocket-launch-outline: Quick Start

1. [Connect EspoCRM to QuickBooks](authorization.md).
2. [Configure webhooks](webhooks.md) so changes made in QuickBooks reach EspoCRM automatically.
3. [Adjust the synchronization settings](configuration.md).
4. Optionally, [register QuickBooks Projects](projects.md).

## :material-sync: What Gets Synchronized

| Area | QuickBooks → EspoCRM | EspoCRM → QuickBooks |
|---|---|---|
| [Invoices](invoices.md) | Create, update, payment status, void, delete, PDF | Create, void, delete (optional) |
| [Purchase Orders](purchase-orders.md) | Create, update, delete, "sent" status | Create on release |
| [Customers](customers.md) | Create, update, delete, balance | Create (optional) |
| [Payments](payments.md) | Create, update, delete | — |
| [Projects](projects.md) | Related invoices and payments | — |
| [Employees & Vendors](users.md) | Create, update, deactivate | Create, deactivate |

## :material-alert-circle-outline: Limitations

- Only **QuickBooks Online** is supported.
- Projects cannot be created through the QuickBooks API. They must be registered manually, see [Projects](projects.md).
- Products are not synchronized as a separate catalog. They are matched or created only while importing invoice lines.

## :material-lifebuoy: Support

If something does not work as expected, check [Troubleshooting](troubleshooting.md) first. You can contact us at **contact@dubas.pro**.

!!! tip "Buy, pricing and demo"
    [QuickBooks Online Integration on devcrm.it](https://devcrm.it/product/quickbooks/?ref=docs) · Requires EspoCRM 8.0.0+, Sales Pack
