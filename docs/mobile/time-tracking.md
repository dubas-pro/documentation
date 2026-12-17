# Time tracking

Works with EspoCRM's time tracker module. If your instance does not have it, nothing timer-related is shown.

## :material-play-pause: Starting and stopping

- On a record, tap **play** to start a timer for it (for modules the time tracker supports, and when you may create
  time entries). The icon turns into a running clock with a **stop** button.
- The entry's name and description are filled in from the module's templates, as in the browser.
- Only one timer runs at a time.
- If your server asks for details when stopping, the app asks for a name, a description and, when enabled, progress.

## :material-view-dashboard-outline: On the dashboard

A card shows the running timer with a live clock and a **Stop** button. It also appears when you started the timer
in the browser or on another device.

## :material-cash: Billable

A **Billable** chip on the card switches the time between paid and unpaid. The change is saved at once.
