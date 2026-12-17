# Search and scanning

## :material-magnify: Global search

![Search](screenshots/09-search.png#only-light){ align=right width=220 }
![Search](screenshots/dark/09-search.png#only-dark){ align=right width=220 }

The magnifier on every top bar opens a search across every module you may read. Results are debounced while you
type and show the module's icon and name. Tap a result to open the record.

## :material-barcode-scan: Barcode and QR scanner

The scan button in the search field (or the **Scan a code** quick action) opens Google's code scanner. The scanned
value is searched immediately.

- It needs Google Play services but no camera permission for the app.
- **Settings → Data → Search a part of the scanned code**: when on, the value is searched as `%value%`, so it can be
  any part of the text. When off, it matches from the beginning, as EspoCRM's text filter does by default.
