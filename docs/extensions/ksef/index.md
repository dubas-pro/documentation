---
title: Dubas KSeF Integration for EspoCRM
description: "Dubas KSeF Integration for EspoCRM: download supplier invoices from KSeF, send Sales Pack invoices and credit notes, certificate auth and Offline24 mode."
authors:
  - dubas s.c.
---

# Dubas KSeF Integration

!!! tip "Buy, pricing and demo"
    [KSeF Integration on devcrm.it](https://devcrm.it/product/ksef/?ref=docs) · Requires EspoCRM 9.3.0+, Sales Pack 4.x+

![Dubas KSeF Integration](../../images/ksef.png)

## :material-information-outline: General Information

The Dubas KSeF Integration is a custom extension that enables seamless communication between EspoCRM and the Polish National e-Invoicing System (KSeF). With this extension, you can automatically download contractor invoices from KSeF directly into EspoCRM, as well as issue your own invoices and credit notes to KSeF using the Sales Pack functionality. This solution streamlines your financial document management and ensures secure, efficient handling within your CRM.

!!! danger "Token authorization ends in 2027"
    From 2027, KSeF will stop accepting token authorization. If any KSeF Profile still connects with a token, switch it to a certificate before the end of 2026, or it will stop sending and receiving invoices. See [Authorization](./authorization.md#how-to-generate-ksef-certificates).

!!! info "What's new in 4.0.0"
    * Incoming invoices are stored as Sales Pack [Supplier Bills and Supplier Credits](./purchases.md) with payments, allocations and supplier balances.
    * Existing Expenses are [moved to Supplier Bills](./purchases.md#moving-expenses-to-supplier-bills) automatically after the upgrade.
    * [Cost types](./purchases.md#cost-types) for receipts, taxes and social insurance.
    * [KSeF number in transfer titles](./purchases.md#ksef-number-in-the-transfer-title) and collective identifiers for paying several invoices.
    * [Pay several bills with one transfer](./purchases.md#several-invoices-with-one-transfer), with the payment created and allocated for you.
    * The payment date is filled in automatically when a bill is fully paid.
    * [Rejecting and restoring](./purchases.md#rejecting-a-bill-or-credit) supplier bills and credits.
    * [Finance dashlets](./finance-dashlets.md): summary, monthly chart, receivables and payables, trends, cash flow forecast, aging, monthly VAT, top accounts, cost structure, payment speed and KSeF status.
    * [Taxes and ZUS shown separately](./finance-dashlets.md#taxes-and-zus) from operating costs, with the result before and after them.

!!! info "What's new in 3.0.0"
    * [Credit notes](./credit-notes.md) can be issued to KSeF.
    * [Offline mode](./offline.md): invoices are issued even when KSeF is unavailable and sent to KSeF automatically later.
    * [KSeF Preview](./invoices.md#preview-before-sending): check an invoice or credit note before sending it to KSeF.
    * More checks before sending, so incorrect invoices are stopped in EspoCRM. See [Invoices](./invoices.md).
    * New tax ID type **Private person** for invoices to consumers. See [Accounts](./accounts.md).
    * Duplicate protection for [Expenses](./expenses.md).
    * Automatic Paid / Resolved status after full settlement of invoices and credit notes.
    * The [document package](./download-documents.md) includes credit notes and KSeF delivery confirmations (UPO).

### Key Features

!!! warning "This product is new!"
    Please note that both this extension and the KSeF system are relatively new, and ongoing updates or changes to national standards may occur. We are committed to adapting the integration as needed and supporting individual use cases to ensure continued compatibility and reliability.

* **Total Data Security:** All your data remains secure within your EspoCRM instance. Communication occurs directly between your CRM and the KSeF system. Our integration does not transmit any financial or client information to third parties.
* **Automated Invoice Retrieval:** The integration automatically fetches invoices issued by your contractors from KSeF based on your schedule and preferences.
* **Purchase Documents:** Received invoices are stored as Sales Pack Supplier Bills and Supplier Credits, ready for payments and allocations. You can also enter receipts, taxes and other costs manually.
* **Manual Synchronization:** You can manually initiate the retrieval of invoices from KSeF at any time.
* **Direct Invoice Issuance:** Send invoices and credit notes issued in the EspoCRM Sales Pack directly to the KSeF system.

### :material-map-marker-distance: Roadmap

* :material-checkbox-marked-outline: Authorization via certificates (required before 2027).
* :material-checkbox-marked-outline: Support for Bank Accounts.
* :material-checkbox-marked-outline: Support for multiple KSeF schemes.
* :material-checkbox-marked-outline: Support for Credit Notes.
* :material-checkbox-marked-outline: Incoming invoices as Sales Pack Supplier Bills.
* :material-checkbox-blank-outline: Support for Debit Notes (corrections increasing the amount).
* :material-checkbox-blank-outline: Summary corrections for a period.
* :material-checkbox-marked-outline: Offline24 mode with automatic sending to KSeF (requires an Offline certificate).
* :material-checkbox-blank-outline: Emergency modes (KSeF failure announced by the Ministry of Finance).
* :material-checkbox-blank-outline: Batch processing support for invoice issuance.

---

## :material-playlist-check: Requirements

* EspoCRM version **9.3.0** or higher.
* Sales Pack version **4.x** or higher.
* PHP (for web and cli) in version **8.4** or higher.

---

## :material-book-plus-multiple: How to start?

1. Purchase and install **[Sales Pack extension](https://dubas.pro/link/sp)**
2. Install KSeF extension
3. [Configure KSeF Profile](./profiles.md#how-to-configure-a-ksef-profile)
4. [Configure automatic fetching of incoming invoices](#how-to-configure-the-ksef-cron-job)
5. [Add optional fields to Invoices](./invoices.md#how-to-set-additional-params-for-invoice)
6. [Set the tax ID type for your customers](./accounts.md#tax-id-types) – choose **Private person** for consumers

**[Now you can issue your first invoice!](./invoices.md#how-to-issue-invoice-via-ksef)**

## :material-cog-sync-outline: How to Configure the KSeF Cron Job

1. Navigate to the **Administration** section.
2. Click on **Scheduled Jobs**.
3. Create a new Scheduled Job.
4. Choose the task `Get Invoices From Ksef`.
5. Click **Save**.

By default, this job will automatically download incoming invoices from KSeF every **5 minutes** for all active profiles.

!!! note "Daily checking"
    We recommend to configure another Scheduled Job which is called **Daily Fetch Of Expenses From KSeF** (it fetches incoming invoices as Supplier Bills). Proper schedule is `0 0 * * *`, so at 00:00.

---

## :material-server-network: KSeF Environments

* **Production:** [https://ap.ksef.mf.gov.pl/web/](https://ap.ksef.mf.gov.pl/web/)
* **Demo:** [https://ap-demo.ksef.mf.gov.pl/web/](https://ap-demo.ksef.mf.gov.pl/web/)
* **Test:** [https://ap-test.ksef.mf.gov.pl/web/](https://ap-test.ksef.mf.gov.pl/web/)

---

## :material-link-variant: Related Articles

* [Invoices management](./invoices.md)
* [Credit notes in KSeF](./credit-notes.md)
* [Offline mode](./offline.md)
* [How to download a package with financial documents](./download-documents.md)
* [How to configure a profile for the KSeF test environment](./test-profile.md)
* [How to manage accounts and tax IDs](./accounts.md)
* [Purchase documents](./purchases.md)
* [Expenses (before 4.0.0)](./expenses.md)

!!! tip "Buy, pricing and demo"
    [KSeF Integration on devcrm.it](https://devcrm.it/product/ksef/?ref=docs) · Requires EspoCRM 9.3.0+, Sales Pack 4.x+
