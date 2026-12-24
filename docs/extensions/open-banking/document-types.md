---
title: Document Types – Dubas Open Banking
description: Allocate bank transactions to any EspoCRM entity, such as charges, subscriptions or orders, by configuring document types in Dubas Open Banking.
authors:
    - dubas s.c.
---

# Document Types

Sales Pack invoices and bills are supported out of the box. To allocate transactions to other records, such as charges, subscriptions or orders, an administrator must add the corresponding entity type.

## :material-database-cog-outline: Preparing an Entity Type

The entity type requires a **Currency** field containing the total amount to be paid. The following fields are optional but recommended:

| Field | Type | Purpose |
| --- | --- | --- |
| Number | Varchar, Number, Auto-increment or Integer | Finding the record by payment details. Required for automatic booking. |
| Account | Link to Account | Improved matching by amount. |
| Status | Enum | Excluding records that should not be paid and marking paid records. |

You can add fields at **Administration → Entity Manager**.

## :material-plus-box-outline: Adding a Document Type

1. Go to **Administration → Document Types** and click **Create Document Type**.
2. Select the **Entity Type**. Only entity types with a currency field are listed.
3. In **Transactions**, specify whether records are paid with inbound transactions, outbound transactions or both.
4. Select the fields and statuses described below.
5. Save the record.

![A document type configured for charges](images/document-type.png)

| Setting | Description |
| --- | --- |
| Amount Field | The total amount to be paid. |
| Number Field | The number searched for in the payment details. |
| Account Field | A link to the account that pays or is paid. |
| Status Field | The status of the record. |
| Open Statuses | Only records with these statuses can be paid. If empty, all records except paid ones. |
| Paid Status | Set when the full amount has been paid. |

Each entity type can be added only once. To stop using it, clear the **Active** checkbox.

## :material-calculator-variant-outline: How the Amount Due Is Calculated

The amount due equals the value of the amount field minus all bank transaction allocations. Payments recorded elsewhere, for example cash payments, are not known to the extension. In such cases, change the status of the record to the paid status so that it is no longer suggested.
