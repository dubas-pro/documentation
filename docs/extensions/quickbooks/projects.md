---
title: Projects – QuickBooks Integration
description: Tracking QuickBooks Projects, with their invoices and payments, in EspoCRM.
authors:
    - dubas s.c.
---

# QuickBooks Projects

A **Project** in EspoCRM collects everything that belongs to one QuickBooks project: invoices, payments and the customer.

!!! info
    QuickBooks does not allow creating projects through its API. Projects therefore have to be created in QuickBooks and registered in EspoCRM.

## :material-plus-circle-outline: Registering a Project

1. Create the project in QuickBooks.
2. Open it and copy its ID from the address bar:

    ```
    https://qbo.intuit.com/app/projects/projectdetails?id=XXXXXXXXX
    ```

    `XXXXXXXXX` is the project ID.

3. In EspoCRM, open **Projects** and click **Create Project**.
4. Enter the **Project Id** and save.

After a short while, from a few seconds to a few minutes, EspoCRM:

- finds the customer of the project and links the **Account**,
- imports and links the project's **invoices**,
- imports and links the project's **payments**.

New invoices created in QuickBooks for the project are linked to it automatically. An invoice that has a project but no Account gets the project's Account.

## :material-refresh: Refreshing

Use **Fetch Project details from QuickBooks** in the project detail view menu to load the newest data at any time.
