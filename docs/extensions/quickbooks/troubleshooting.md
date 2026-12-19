---
title: Troubleshooting – QuickBooks Integration
description: Common issues with the QuickBooks Integration and how to solve them.
authors:
    - dubas s.c.
---

# Troubleshooting

## :material-sync-alert: Changes from QuickBooks Do Not Appear in EspoCRM

1. Check that cron is running (**Administration > Scheduled Jobs**, the *Last run* times are recent).
2. Open **Administration > QuickBooks Webhooks**:
    - **no events at all**: check the endpoint URL in the Intuit Developer portal and make sure EspoCRM is reachable over HTTPS from the internet,
    - events with status **Failed**: open the event to see the error message,
    - events stuck in **Created**: the job queue is not running.
3. Make sure the **Webhook Verifier Token** in EspoCRM matches the one in the Intuit Developer portal. A wrong token causes webhooks to be rejected.
4. Use the manual **Fetch from QuickBooks** action on the record.

## :material-numeric: The Invoice Number in EspoCRM Starts with `QB-`

The invoice had no number in QuickBooks when it was imported. EspoCRM fetches it again automatically after a few minutes. You can also use **Fetch invoice from QuickBooks**.

## :material-lock-alert-outline: "Not Connected" or Authorization Errors

The authorization may have expired or been revoked. Reconnect under **External Accounts > QuickBooks**. Make sure the **Environment** matches the keys you use, Development or Production.

## :material-cart-remove: A Purchase Order Cannot Be Released

Every line item must have a product linked to a QuickBooks item, and the purchase order must have a supplier. The error message names the missing element.

## :material-package-variant-remove: Invoice Lines Have No Products

Set **How to manage products from QuickBooks** to *Create new products*, or create the products in EspoCRM before importing. See [Configuration](configuration.md).

## :material-lifebuoy: Still Having Issues?

Contact us at **contact@dubas.pro**. Include the EspoCRM version, the extension version and, if available, the error message from the webhook log.
