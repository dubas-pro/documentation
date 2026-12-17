# Dashboard

![Dashboard](screenshots/01-dashboard.png#only-light){ align=right width=220 }
![Dashboard](screenshots/dark/01-dashboard.png#only-dark){ align=right width=220 }

The dashboard is **per account**: modules, their order, tiles or list, counts and quick actions are stored
separately for each account.

## :material-view-grid-outline: Module tiles

![Tile menu](screenshots/04-tile-menu.png#only-light){ align=right width=220 }
![Tile menu](screenshots/dark/04-tile-menu.png#only-dark){ align=right width=220 }

- Each tile shows the module's Font Awesome icon on its EspoCRM color and, optionally, the record count.
- Until you choose modules, the dashboard shows Accounts, Contacts, Leads, Opportunities and Tasks (those you may
  read), otherwise the first tabs of your EspoCRM navigation.
- **Press and hold a tile, then drag** it to another place to reorder. Holding without moving opens a menu:
    - **Move**: drag the tile onto another tile's place, then tap **Done**.
    - **Remove from dashboard**: bring it back from the dashboard layout screen.

## :material-lightning-bolt-outline: Quick actions

![Quick actions](screenshots/02-quick-actions.png#only-light){ align=right width=220 }
![Quick actions](screenshots/dark/02-quick-actions.png#only-dark){ align=right width=220 }
![Layout](screenshots/10-dashboard-layout.png#only-light){ align=right width=220 }
![Layout](screenshots/dark/10-dashboard-layout.png#only-dark){ align=right width=220 }

Buttons under the greeting. You choose which appear, their order, and how they look.

| Action | What it does |
|--------|--------------|
| Voice note | Dictate a note and save it as a stream post on a chosen record or on your own stream |
| Scan a document | Opens Google's document scanner and offers the PDF to the share screen |
| Add a file from the phone | Picks files and offers them to the share screen |
| Scan a code | Opens search and starts the barcode / QR scanner |
| Take a photo | Camera, then the share screen to attach the photo to a record |
| Recently opened | The records you opened lately (kept per account) |

Scan and upload need permission to create documents; other actions are always available.

Choose the look in **Dashboard layout → Actions layout**:

- **Row**: one row that scrolls sideways.
- **Wrapped**: the buttons wrap onto several rows.
- **Menu**: one "Quick actions" button with a drop-down list.

## :material-lightning-bolt-outline: "+" quick create

![Create menu](screenshots/03-create-menu.png#only-light){ align=right width=220 }
![Create menu](screenshots/dark/03-create-menu.png#only-dark){ align=right width=220 }
![Create settings](screenshots/11-dashboard-layout-create.png#only-light){ align=right width=220 }
![Create settings](screenshots/dark/11-dashboard-layout-create.png#only-dark){ align=right width=220 }

An optional round button for creating a record in any module you pick. It is **off by default**; turn it on in the
dashboard layout and tick the modules for its menu. Only modules where your role allows creating are offered.

## :material-apps: Launcher shortcuts

Long-press the app icon on the home screen for shortcuts to **Voice note**, **Scan a document**, **Add a file** and
**Scan a code**. They open the app (after unlocking, if app lock is on) and start the action.

## :material-timer-outline: Starting a timer

When the time tracker module is present, the **Start tracking time** quick action is available while no timer runs. Choose a module, search for a record and tap it; the timer starts at once.

## :material-timer-outline: Running timer

When the time tracker module is present and a timer runs, a card at the top shows the clock, a **Stop** button and,
if the module has the field, a **Billable** switch. See [Time tracking](time-tracking.md).

## :material-refresh: Refreshing

Pull down to refresh counts, metadata and the timer.
