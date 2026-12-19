---
title: Purchase Orders – QuickBooks Integration
description: Purchase order synchronization between EspoCRM Sales Pack and QuickBooks Online.
authors:
    - dubas s.c.
---

# Purchase Orders

Purchase Orders from the Sales Pack are synchronized in both directions.

## :material-download: QuickBooks → EspoCRM

- Purchase orders created or changed in QuickBooks are imported with their number, dates, amounts and line items.
- The vendor is matched to a **Supplier**. A missing supplier is created automatically.
- When a purchase order is e-mailed from QuickBooks, its status changes from *Draft* to *Released*.
- Purchase orders deleted in QuickBooks are removed from EspoCRM.

## :material-upload: EspoCRM → QuickBooks

A purchase order is sent to QuickBooks when it is **Released** in EspoCRM. Before releasing, make sure that:

- the purchase order has a **Supplier**. If the supplier does not exist in QuickBooks yet, it is created as a Vendor,
- every line item has a **Product** linked to a QuickBooks item.

If a requirement is not met, saving shows a clear error message and nothing is sent to QuickBooks.

!!! note
    Deleting a purchase order in EspoCRM does not delete it in QuickBooks.

## :material-gesture-tap-button: Manual Actions

- **Fetch purchase order from QuickBooks**, in the detail view menu.
- **Fetch selected Purchase Orders**, a mass action in the list view.
