---
title: Employees & Vendors – QuickBooks Integration
description: Linking EspoCRM users with QuickBooks Employees and Vendors.
authors:
    - dubas s.c.
---

# Employees & Vendors

EspoCRM **Users** can be linked with QuickBooks **Employees** and **Vendors**. Vendors here are, for example, contractors who work for you.

## :material-account-plus-outline: EspoCRM → QuickBooks

- Check **Quickbooks Employee** on a user to create the user as an Employee in QuickBooks.
- Check **Quickbooks Vendor** on a user to create the user as a Vendor in QuickBooks.
- When a linked user is deleted in EspoCRM, the employee is **deactivated** in QuickBooks. QuickBooks does not allow deleting employees.

## :material-account-arrow-left-outline: QuickBooks → EspoCRM

- Employees and Vendors created or changed in QuickBooks are matched to EspoCRM users by **e-mail address** and updated.
- When an Employee or Vendor is deleted in QuickBooks, the EspoCRM user is only **unlinked** from QuickBooks. The user account itself is never removed.

## :material-link-variant: Linking an Existing User

If an employee already exists in both systems, open the user in EspoCRM and choose **Link User to Employee in QuickBooks** from the menu. EspoCRM finds the matching employee in QuickBooks and links them.
