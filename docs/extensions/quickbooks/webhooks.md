---
title: Webhooks – QuickBooks Integration
description: Receiving real-time changes from QuickBooks Online in EspoCRM.
authors:
    - dubas s.c.
---

# Webhooks

Webhooks let QuickBooks notify EspoCRM about changes as soon as they happen. Without webhooks, changes made in QuickBooks reach EspoCRM only through the manual actions and the scheduled job.

## :material-webhook: Setup

1. In the [Intuit Developer portal](https://developer.intuit.com/app/developer/myapps), open your app and go to **Webhooks** for the chosen environment.
2. Enter the endpoint URL:

    ```
    https://your-crm.example.com/api/v1/QuickBooks/webhook
    ```

3. Select the events **Customer**, **Employee**, **Vendor**, **Invoice**, **Payment** and **PurchaseOrder**, for all operations.
4. Save. Then copy the **Verifier Token**.
5. In EspoCRM go to **Administration > Integrations > QuickBooks**, paste it into **Webhook Verifier Token** and save.

!!! danger "Always set the Verifier Token"
    With the token set, EspoCRM accepts only webhooks signed by QuickBooks and rejects all other requests. Without it, webhooks are accepted without verification and a warning is written to the log.

## :material-format-list-checks: Supported Events

| QuickBooks entity | Operations |
|---|---|
| Invoice | Create, Update, Delete, Void, Emailed |
| Purchase Order | Create, Update, Delete, Emailed |
| Customer | Create, Update, Delete |
| Payment | Create, Update, Delete |
| Employee | Create, Update, Delete |
| Vendor | Create, Update, Delete |

Other events are received, logged and marked as *Skipped*.

## :material-timer-sand: Processing

- Events are processed in the background by the EspoCRM job queue, so cron must be running.
- Create and Update events are processed after a short delay of about one minute. Several notifications about the same record are merged into one. This way EspoCRM imports the final version of a document rather than intermediate states while it is still being edited in QuickBooks.
- Each import always applies the full, current state of the record from QuickBooks.

## :material-clipboard-list-outline: Webhook Log

All received webhooks can be reviewed under **Administration > QuickBooks Webhooks**. Each event has a status:

| Status | Meaning |
|---|---|
| **Created** | Received and waiting in the queue. |
| **Processing** | Being processed. |
| **Success** | Processed successfully. |
| **Skipped** | Not supported, or merged with another event for the same record. |
| **Failed** | Processing failed. The error message is stored on the event. |

Each event is linked to the related EspoCRM record whenever it can be found.
