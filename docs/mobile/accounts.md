# Multiple accounts

One installation of the app can hold any number of EspoCRM accounts: your company instance, a client's instance, a test server, or several users of the same server. Each account is fully independent, so nothing from one account is ever shown in another.

## :material-account-multiple-outline: Adding and switching accounts

- **Add an account:** open the side menu, tap the account header and choose **Add account**. Sign in as usual with a password, two-factor code or single sign-on.
- **Switch:** tap the account header in the side menu and pick another account. The app loads that account's data, language, dashboard and settings.
- **Manage:** the same list leads to **Manage accounts** (Settings → Accounts), where you rename, recolor, set the default or sign out of an account.

## :material-account-star-outline: The default account

One account can be marked as **default**. The app opens it at start without asking. When you have several accounts and none is the default, the app shows an account picker at start, so you always choose consciously.

## :material-account-multiple-outline: What belongs to each account

Everything below is stored separately for every account:

| Per account | Details |
|-------------|---------|
| **Language and formats** | The language and the date, time, number and currency formats of that CRM user ([see Languages](languages.md)) |
| **Name and color** | A display name and a color that tint the avatar, the theme and the Android notifications of that account |
| **Dashboard** | Modules, their order, tile or list style, counters, quick actions and the "+" button |
| **Offline data** | Cached records and the queue of changes waiting to be sent |
| **Notifications** | A separate on/off switch for Android notifications |
| **Automation** | A separate switch and key for Tasker / MacroDroid |
| **Remembered filters and recent records** | Your list filters and the "recently opened" list |

Cached data and tokens are encrypted, and each account has its own entries. Signing out of one account removes only that account's data from the phone.

## :material-bell-outline: Notifications from every account

The background check for new notifications covers **all** signed-in accounts, not only the open one. When an account has new unread notifications, you get one Android notification for it. With several accounts the notification names the account and uses its color, so you can see at once where it comes from. You can mute individual accounts under Settings → Notifications.

!!! note
    Only the account that is open is synchronized and prefetched in the background (offline queue and records for offline reading). Switch to an account to bring its offline data up to date.

## :material-account-multiple-outline: Account settings

Settings → Accounts → tap an account:

- Name and color.
- Default account switch.
- Dashboard layout of that account (available for the active account).
- Notifications and automation switches.
- Sign out. The session token on the server is destroyed (best effort) and the account's cache, queue and settings are removed from the phone.
