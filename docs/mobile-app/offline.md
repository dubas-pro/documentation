# Offline work

## Cache

Recently fetched lists and records are stored in a local database, encrypted per account. Screens show cached data
first and refresh from the network. Data shown from the device carries a "may be out of date" notice with the time it
was saved. A banner shows how many changes are waiting to be sent.

## Offline writes

Creating, updating and deleting records, and text-only stream posts, made while the server is unreachable are applied
to the local cache at once and queued.

- Records created offline get a temporary id until they are sent; the real id replaces it afterwards.
- The queue is sent in order when a network appears, also by a background job.
- Network errors, server errors and an expired session stop the run and retry later. Rejected items (permission,
  validation, not found) are marked **failed**.
- Settings → Offline data lists the queue; you can retry or discard items.
- Conflict rule: **last write wins** per field.

## Prefetch

Every 6 hours (Wi-Fi only by default) the app downloads the newest 50 records of your dashboard modules, with the
fields of their detail and list layouts. It never downloads attachments, streams or relationship panels, and never
overwrites records with queued changes. Pickers search the cached list when offline.

## Needs a connection

Global search, sign-in, language change, attachments, editing or deleting stream posts, time tracker actions,
metadata refresh, mass actions and PDF printing.
