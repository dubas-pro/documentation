---
title: Troubleshooting – Dubas Open Banking
description: Solutions to common Dubas Open Banking issues with Enable Banking setup, bank authorization, missing transactions, request limits and booking errors.
authors:
    - dubas s.c.
---

# Troubleshooting

Start by checking the **Last Error** field on the bank connection. Further details may be available at **Administration → Log**.

## :material-connection: Setup and Connection

### The private key could not be read

Copy the entire contents of the `.pem` file, including the `BEGIN` and `END` lines. Do not paste the file name, the application ID or a certificate.

### Enable Banking does not accept the redirect URL

Use the address ending with `/api/v1/OpenBanking/callback`. It must not contain a question mark or query parameters.

### Authorization fails after returning from the bank

- Compare the **Redirect URL** on the Enable Banking Application record with the one registered in Enable Banking. They must be identical, including `http` or `https` and the port.
- Complete the authorization within one hour, as the same EspoCRM user who started it.
- Click **Connect Bank** again. Each authorization attempt can be used only once.
- Errors such as `server_error` originate from the bank or Enable Banking. Try again later. In the sandbox, use the *Mock ASPSP* test bank, as test environments of real banks may be unavailable.

### The bank returned no accounts

In restricted mode, first link your accounts to the application in the Enable Banking control panel. Then click **Connect Bank** again.

### My bank is not on the list

Check the country and the account type, and look for your bank in the [list of supported banks](supported-banks.md#checking-your-bank). Some banks support only business or only personal accounts. In the sandbox, only test banks are available.

## :material-bank-transfer: Transactions

### No new transactions

1. Make sure the connection status is **Active**. If it is **Expired**, click **Connect Bank** to renew the consent.
2. Check **Last Sync** and **Last Error**.
3. Make sure the *Sync Open Banking Transactions* job is active at **Administration → Scheduled Jobs** and that cron is running.
4. Check in your bank whether the transaction has already been booked. Pending transactions are not imported.

### The bank's request limit has been reached

The bank limits the number of requests per day. The import resumes automatically after the time shown in **Paused Until** on the bank account.

### A transaction is not matched

- The record must be open, have an amount due and be in the same currency.
- For custom entity types, check the [document type](document-types.md) settings, especially **Open Statuses** and **Transactions**.
- If several records qualify, the transaction is left for [manual allocation](allocation.md#allocating-manually).

## :material-alert-circle-outline: Booking Errors

| Message | Solution |
| --- | --- |
| Set a payment method in the bank connection first. | Select a **Payment Method** on the bank connection. |
| No document types are available. | Install Sales Pack or add a [document type](document-types.md). Also check your access rights to the records. |
| The document currency differs from the transaction currency. | Transactions can be allocated only to records in the same currency. |
| The document has no amount due. | The record has already been paid, or its status is not one of the open statuses. |
| All invoices must belong to the same customer or supplier. | Allocate the transaction to invoices of a single customer only. |
| Delete the payment in Sales Pack. | Delete the related payment. The allocation is undone automatically. |
