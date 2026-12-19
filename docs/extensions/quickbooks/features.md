---
title: Features – QuickBooks Integration
description: Complete list of features of the Dubas QuickBooks Integration for EspoCRM.
authors:
    - dubas s.c.
---

# Features

The extension connects EspoCRM with **QuickBooks Online** (API v3, OAuth 2.0). It works together with **Sales Pack**, which provides invoices, purchase orders and suppliers.

## :material-connection: Connection and Configuration

- **OAuth 2.0 connection** to QuickBooks (**Administration > Integrations > QuickBooks**) with automatic token refresh.
- **QuickBooks company selection (Realm ID)**. The name of the connected company is shown in EspoCRM.
- **Webhook Verifier Token** to verify the signature of incoming webhooks.
- **QuickBooks Settings** (**Administration > QuickBooks Settings**):
    - customer synchronization to QuickBooks (on/off),
    - creating an Account in EspoCRM when an invoice from QuickBooks refers to an unknown customer,
    - deleting invoices in QuickBooks when they are deleted in EspoCRM,
    - default currency,
    - creating new products from QuickBooks invoice lines (or not).
- **Access rights:** a separate QuickBooks scope in Roles.

See [Connecting to QuickBooks](authorization.md) and [Configuration](configuration.md).

## :material-webhook: Synchronization QuickBooks → EspoCRM (Webhooks)

- **Receiving and verification:** events from QuickBooks are received in real time and checked against their signature.
- **Background processing:**
    - events are queued and processed in the background,
    - a delay of about one minute merges several changes of the same record,
    - statuses: Created → Processing → Success / Skipped / Failed, with an error message,
    - each event is linked to the related EspoCRM record.

| QuickBooks entity | EspoCRM entity | Operations |
|---|---|---|
| Invoice | Invoice (Sales Pack) | Create, Update, Delete, Void, Emailed |
| PurchaseOrder | Purchase Order (Sales Pack) | Create, Update, Delete, Emailed |
| Customer | Account | Create, Update, Delete |
| Payment | Payment + Payment Items | Create, Update, Delete |
| Employee | User | Create, Update, Delete (unlink) |
| Vendor | User | Create, Update, Delete (unlink) |

See [Webhooks](webhooks.md).

## :material-file-document-outline: Invoices

- **Import from QuickBooks:**
    - number (temporary `QB-<id>` until QuickBooks assigns a number),
    - dates, amounts, balance, customer PO number, link to the online invoice, Account and Project,
    - line items matched to products (optionally created automatically),
    - the invoice PDF as an attachment,
    - invoices without a number are fetched again after a few minutes.
- **Status mapping:**
    - voided → Canceled,
    - paid → Paid,
    - e-mailed → Sent,
    - otherwise → Draft,
    - Canceled and Rejected are never overwritten.
- **EspoCRM → QuickBooks:**
    - creating an invoice (addresses, due date, description, line items); a missing customer is created automatically,
    - canceling in EspoCRM → void in QuickBooks,
    - deleting in EspoCRM → deleting in QuickBooks (optional).
- **Manual actions:** fetching a single invoice and a mass action for selected invoices.
- **Automatic Account assignment** based on the Project.
- **Scheduled job** refreshing open invoices.

See [Invoices](invoices.md).

## :material-cart-outline: Purchase Orders

- **Import from QuickBooks:** number, line items, vendor (created in EspoCRM as a Supplier if it does not exist).
- **Status:** e-mailing in QuickBooks → Released.
- **EspoCRM → QuickBooks:** the purchase order is created when it is Released; a missing vendor is created automatically.
- **Manual actions:** single and mass fetching.

See [Purchase Orders](purchase-orders.md).

## :material-account-group-outline: Customers

- **Import and update from QuickBooks:** name, balance with currency, e-mail, phone, billing address.
- **Sending new Accounts to QuickBooks** (optional).
- **Customer balance refresh** after invoice and payment changes.
- **Payments and Projects** visible on the Account.

See [Customers](customers.md).

## :material-cash-multiple: Payments

- **Payments, Payment Items and Payment Methods** from QuickBooks.
- **Relationships:** payments are linked to invoices, Accounts and Projects.

See [Payments](payments.md).

## :material-briefcase-outline: QuickBooks Projects

- **Registering a project** in EspoCRM by its QuickBooks ID.
- **Automatic linking** of the project's Account, invoices and payments.
- **Manual action:** refreshing the project data.

See [Projects](projects.md).

## :material-account-tie-outline: Users: Employees and Vendors

- **Sending to QuickBooks:** a user marked as Employee or Vendor is created in QuickBooks.
- **Matching by e-mail** when importing from QuickBooks.
- **Deleting a user in EspoCRM** deactivates the employee in QuickBooks.
- **Deleting in QuickBooks** only unlinks the user in EspoCRM.
- **Manual action:** linking a user with an employee in QuickBooks.

See [Employees & Vendors](users.md).

## :material-tools: Tools

- **Console commands** to fetch and preview a record from QuickBooks.
- **Webhook log** in the administration panel.
- **Synchronization loop protection:** changes coming from QuickBooks are not sent back.

## :material-alert-circle-outline: Limitations

- **Purchase orders:** deleting a purchase order in EspoCRM does not delete it in QuickBooks.
- **Products:** not synchronized as a separate catalog.
- **Projects:** cannot be created through the QuickBooks API.
- **Scheduled job:** the invoice refresh job must be added manually in Scheduled Jobs.
