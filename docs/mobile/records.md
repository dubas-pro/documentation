# Records

Everything is **metadata-driven**: the app reads EspoCRM's metadata, translations and layouts, so standard and
custom modules and fields work without app changes.

## :material-format-list-bulleted: Lists

![List](screenshots/05-list.png#only-light){ align=right width=220 }
![List](screenshots/dark/05-list.png#only-dark){ align=right width=220 }

- Columns come from the module's list layout in EspoCRM; enum values with styles are shown as colored badges.
- **Search** box, **sorting**, **primary filters** (e.g. "All", "Open"), **bool filters** (e.g. "Only my") and
  **field filters** from the module's filter settings.
- The list starts with the module's default filter. Your own filters and sort order are remembered per account and
  module; **Reset** returns to the server's defaults. Search text is not remembered.
- Results load page by page; the last first page is cached and shown instantly.
- Pull down to refresh.

### Mass actions

Long-press a row to start selecting. Tick more rows, or use **select loaded** / **select all results**. Then:

- Delete, mass update of a field, follow / unfollow.
- Export to CSV, shared through Android's share sheet.

Mass actions need a connection and follow your permissions.

## :material-card-text-outline: Detail view

![Detail](screenshots/06-detail.png#only-light){ align=right width=220 }
![Detail](screenshots/dark/06-detail.png#only-dark){ align=right width=220 }

The screen follows the module's detail layout in EspoCRM: panels, tabs, panel colors, full-width cells and dynamic-logic
visibility. Empty fields show "None"; fields with a tooltip show an info icon.

- **Side panel** and **bottom panels**: relationship panels with their own compact list layouts and "View list",
  activities, history and tasks.
- **Stream**: posts with attachments, a composer with dictation, Markdown rendering, and edit / delete of your own
  posts (administrators: any post).
- E-mail addresses and phone numbers are tappable; addresses open in a map; URLs open in the browser.

### Top bar and menu

![Menu](screenshots/07-detail-menu.png#only-light){ align=right width=220 }
![Menu](screenshots/dark/07-detail-menu.png#only-dark){ align=right width=220 }

- **Edit** pencil.
- **Timer** play / stop for modules the time tracker supports.
- **⋮ menu**: Follow / Unfollow, Duplicate, Open in browser, Print to PDF, Delete.
- Module chips such as the status buttons of Tasks, Calls and Meetings.

### Print to PDF

Needs permission to read PDF templates. Choose a template; the server renders the PDF, which opens in an
in-app viewer where you can save or share it.

### Lead conversion

Leads show a **Convert** chip: choose Account, Contact and Opportunity and confirm. If EspoCRM reports similar
records, you are asked whether to continue anyway.

## :material-form-select: Forms

![Edit](screenshots/08-edit.png#only-light){ align=right width=220 }
![Edit](screenshots/dark/08-edit.png#only-dark){ align=right width=220 }

- Editors for text, numbers, currency, enums and multi-enums, dates and date-times, booleans, links, link-parent,
  link-multiple (chips and a picker) and attachments.
- Required fields and server validation messages are shown on the field.
- **Create**, **edit**, **duplicate** (the server prepares the copy) and **delete**.
- Without a connection, saves are queued: see [Offline work](offline.md).
