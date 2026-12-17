# Getting started

## :material-login: Signing in

1. Enter the **server address** (the URL you use in the browser), your **user name** and **password**.
2. If the account uses two-factor authentication, the app asks for the code in a second step.
3. For single sign-on, LDAP or any other method EspoCRM's login page offers, choose **Sign in with the EspoCRM
   page**. The page opens in a hardened in-app web view and the app takes over the session when you finish.

The password is **never stored**. After sign-in the app keeps only an auth token, encrypted with an Android Keystore
key.

### Single sign-on notes

- OIDC pop-up windows used by EspoCRM's login handler are supported.
- Passkeys (WebAuthn) work in the web view if your identity provider supports them.
- The web view has no JavaScript bridges and no file access, and wipes cookies and storage when it closes.

## :material-account-multiple-outline: Several accounts

This is a short summary; see [Multiple accounts](accounts.md) for the details.

The app can hold several accounts at once, for example a work and a client instance.

- Open the menu and tap the account header to switch accounts, add one, or manage them.
- One account can be the **default**: it opens at start without asking.
- Each account keeps its own cache, settings, dashboard, display name and color. The color tints the avatar, the
  theme seed and the Android notifications of that account.

### Account settings

Settings → Accounts → tap an account:

- **Name and color** shown on the dashboard and in the menu.
- **Default account** switch.
- **Dashboard layout** for that account (available for the active account).
- **Notifications** and **Automation** switches for that account.
- **Sign out** from that account. The server token is destroyed (best effort) and the account's cache, queue and
  settings are removed from the device.

## :material-alert-circle-outline: Session errors

- A rejected token (401) signs the account out and returns to the login screen.
- A missing permission (403) shows a "no permission" message instead of crashing.

## :material-account-group-outline: Customer portal

If your EspoCRM has a customer portal, enter its address (for example `company.com/portal/`) as the server and sign in with your portal user. You see what the portal shows you: the records and fields your portal role allows.
