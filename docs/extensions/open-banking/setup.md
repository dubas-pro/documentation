---
title: Setup – Dubas Open Banking
description: Register an Enable Banking application, add its credentials to EspoCRM, connect your bank and manage consent renewal in Dubas Open Banking.
authors:
    - dubas s.c.
---

# Setup

The setup is performed once by an administrator. It consists of registering an application in Enable Banking, adding its credentials to EspoCRM and connecting your bank.

## :material-numeric-1-circle-outline: Check the Site URL

Go to **Administration → Settings** and make sure that **Site URL** is exactly the address you use to open EspoCRM, for example `https://crm.example.com`. After authorization, the bank redirects you back to this address.

Your redirect URL is the Site URL followed by `/api/v1/OpenBanking/callback`:

```text
https://crm.example.com/api/v1/OpenBanking/callback
```

## :material-numeric-2-circle-outline: Register an Application in Enable Banking

1. Sign in to [Enable Banking](https://enablebanking.com/sign-in/). An account is created on your first sign-in.
2. Open **API applications** and add a new application.
3. Select an environment:
    - **Sandbox** – access to test banks only. Use it to try the extension without real data.
    - **Production** – access to real banks. See [Production access](#production-access).
4. Keep the default option for generating a private key.
5. Enter the application name. It is displayed when you give consent.
6. Add the redirect URL from step 1.
7. Complete the remaining fields and register the application.

Your browser downloads a `.pem` file containing the private key. The file name is the application ID.

!!! warning
    Keep the private key confidential. Never send it by e-mail or chat. If it is lost or disclosed, register a new application.

### Production Access

A new production application is inactive. It can be activated in one of two ways:

- **Restricted mode.** Click **Activate by linking accounts** in the Enable Banking control panel and link your own bank accounts. Only the linked accounts are available. This mode is intended for evaluation and individual, non-commercial use. See the [Enable Banking instructions](https://enablebanking.com/docs/api/linked-accounts/).
- **Full access.** Requires a contract with Enable Banking and business verification (KYB). It is required for regular use within a company.

Linking an account does not connect it to EspoCRM. You still need to complete the steps below.

### Moving from Sandbox to Production

Sandbox and production applications are separate and have different IDs and private keys. Once testing is complete:

1. Register a production application with the same redirect URL.
2. Add it in EspoCRM as a new Enable Banking Application.
3. Create a new bank connection that uses it.
4. Disconnect and delete the test connection.

Transactions imported from the sandbox are not removed automatically. We recommend testing on a separate EspoCRM instance.

## :material-numeric-3-circle-outline: Add the Credentials to EspoCRM

1. Go to **Administration → Enable Banking Applications** and click **Create Application**.
2. Enter a name.
3. In **Application ID**, enter the ID from Enable Banking.
4. In **Private Key**, paste the entire contents of the `.pem` file. Open the file in a text editor to copy it.
5. Save the record.

The private key is stored encrypted and is never displayed again. The **Redirect URL** field shows the address that must be registered in Enable Banking. Compare the two if authorization fails.

## :material-numeric-4-circle-outline: Create a Bank Connection

1. Open **Bank Connections** and create a new record. If the tab is not in the menu, add it at **Administration → User Interface**.
2. Select the application, the country and the account type (*Business* or *Personal*).
3. Select your bank from the list.
4. Optionally, set **Import From** – the date from which transactions are imported for the first time. If left empty, the last 30 days are imported. Banks may limit the available history.
5. If you use Sales Pack, select a **Payment Method**. See [Sales Pack payments](allocation.md#sales-pack-payments).
6. Save the record.

!!! note
    The application, the country, the account type and the bank cannot be changed later. To use a different bank, create another connection.

## :material-numeric-5-circle-outline: Connect the Bank

1. Open the connection and click **Connect Bank**.
2. Log in to your bank and give your consent.
3. You are redirected back to EspoCRM. The status changes to **Active** and your bank accounts appear below.
4. To import transactions immediately, select **Sync Now** from the menu next to the **Edit** button.

Complete the authorization within one hour, in the same browser and as the same EspoCRM user.

![An active bank connection in EspoCRM with linked bank accounts](images/connection.png)

## :material-autorenew: Renewing Consent

Bank consent is valid for a limited period, usually up to 180 days. The expiry date is shown in **Consent Valid Until**.

The user who created the connection receives a notification 14 days before the consent expires. To renew it, open the same connection and click **Connect Bank** again. Existing accounts and transactions are preserved, and transactions are not duplicated.

## :material-link-off: Disconnecting a Bank

Select **Disconnect** from the menu on the connection. The consent is revoked and the import stops. Imported transactions are retained. Deleting the connection also revokes the consent.
