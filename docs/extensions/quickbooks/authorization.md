---
title: Connecting to QuickBooks
description: How to create QuickBooks API keys and authorize EspoCRM to access your QuickBooks Online company.
authors:
    - dubas s.c.
---

# Connecting to QuickBooks

The connection is established in three steps. First you create an app in the Intuit Developer portal. Then an administrator enters its API keys in EspoCRM. Finally, a user authorizes access to the QuickBooks company.

## :material-key-outline: Step 1 – Create an App in the Intuit Developer Portal

1. Sign in to the [Intuit Developer portal](https://developer.intuit.com/app/developer/myapps).
2. Click **Create an app** and choose **QuickBooks Online and Payments**.
3. Enter the name of the app and select the **Accounting** scope.
4. Open **Keys and credentials** for the environment you want to use (**Development** for a sandbox, **Production** for a live company).
5. Add the redirect URI of your EspoCRM:

    ```
    https://your-crm.example.com/oauth-callback.php
    ```

6. Copy the **Client ID** and **Client Secret**.

!!! warning "Production keys"
    Intuit requires you to complete the app assessment questionnaire before Production keys are issued.

## :material-cog-outline: Step 2 – Enter the Keys in EspoCRM

1. Go to **Administration > Integrations > QuickBooks**.
2. Enable the integration.
3. Paste the **Client ID** and **Client Secret**.
4. Choose the **Environment**. It must match the environment the keys come from.
5. Paste the **Webhook Verifier Token**. See [Webhooks](webhooks.md).
6. Save.

## :material-account-key-outline: Step 3 – Authorize Access

1. Click your user menu and open **External Accounts**.
2. Select **QuickBooks**, enable it and click **Connect**.
3. Sign in to Intuit and choose the QuickBooks company you want to connect.
4. After you return to EspoCRM, make sure the company is selected (**Realm ID**). The name of the connected company is shown in EspoCRM.

The access token is refreshed automatically. If the authorization is revoked in QuickBooks or expires, repeat Step 3.

!!! tip
    Use a dedicated technical user, or an administrator, for the QuickBooks connection. Background synchronization then does not depend on a single employee's account.
