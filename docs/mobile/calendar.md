# Calendar

Shows your **meetings, calls and tasks** in one place, for one or several accounts, and optionally the calendars of your phone.

## :material-map-marker-outline: Where to find it

Open the side menu and tap **Calendar**. It appears when you may read meetings, calls or tasks.

## :material-eye-outline: Views

- **Month**: a grid with colored dots under the days that have entries. Tap a day to see its list below.
- **Agenda**: the entries of the month grouped by day.

Use the arrows to change the month and **Today** to come back. The chips at the top switch between the views and between meetings, calls and tasks. Tapping an entry opens its record. Tasks are placed on their due date; all-day entries show "All day".

Only your own entries are shown (assigned to you), like the "My" filter in EspoCRM.

## :material-plus-circle-outline: Create

The **+** button creates a meeting, a call or a task (those you may create). The form starts with the day you selected: 9:00 for meetings and calls, 17:00 for tasks.

## :material-account-multiple-outline: Several accounts

**Settings → Calendar** lists your accounts. Turn on the ones that should appear and choose their record types. Without a choice only the open account is shown, with meetings and tasks. With several accounts the dots take the account's color (set in **Settings → Accounts**) and each row names its account. Tapping an entry of another account switches to that account first. If an account cannot be reached, a line above the calendar says which.

## :material-wifi-off: Offline

The last state of the open account is kept encrypted on the device and shown without a connection, with a note that it may be out of date. Other accounts need a connection.

## :material-calendar-month-outline: Phone calendar (optional)

Turn on **Phone calendar** in **Settings → Calendar** to see the events of the calendars saved on your phone. The app asks for the calendar permission when you switch it on.

- It is **read only**. The app never writes to your phone's calendar.
- Nothing from it is sent to a CRM, stored by the app or included in a [backup](backup.md).
- An entry opens in your calendar app, and its dot has that calendar's color.
- **Hide repeats** hides phone events that have the same title and start as a CRM entry, for example when the CRM syncs with the same Google calendar.
