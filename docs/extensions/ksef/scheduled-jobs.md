## :material-book-clock-outline: Available Scheduled Jobs

This section details the scheduled jobs (cron jobs) provided by the KSeF Integration to help you manage and maintain your system data.

---

## :material-calendar-clock: Scheduled Jobs Configuration

The KSeF Integration provides the following scheduled jobs that can be configured in your system:

### `GetInvoicesFromKsef`

This job gathers all active KSeF profiles and schedules fetching expenses for each one of them. It runs periodically to keep your invoice data synchronized with the KSeF system.

### `DailyFetchOfExpenses`

This job performs daily fetching of expenses from KSeF, ensuring your expense records are regularly updated from the KSeF service.

### `SendPendingOfflineDocuments`

Shown as **Send offline24 documents to KSeF**. Every 15 minutes it sends invoices and credit notes issued in [offline mode](./offline.md) to KSeF and reminds you when a deadline is close. The job is created automatically when the extension is installed – make sure it stays **Active**.

---

## :material-calendar-clock: Background Jobs

The KSeF Integration uses background jobs for processing various operations:

### `MonitorJob`

After an invoice is issued, this job monitors whether the issuance was successful or if it became stuck. If the issuance is stuck, it will automatically cancel the operation and allow the user to issue the invoice again.

### `CreateInvoiceInKsef`

This job creates an invoice via cron after a user clicks "Issue via KSeF". It handles the asynchronous processing of invoice creation in the KSeF system.

### `FetchExpensesAfterProfileCreation`

This job allows users to fetch invoices while a KSeF Profile is being created, based on the `fetchSince` parameter. It enables immediate synchronization of historical expense data during profile initialization.

### `GeneratePackageWithDocuments`

After a user clicks "Export Invoices" in a KSeF Profile, this job handles gathering and packaging documents, including UPO confirmations. It notifies the user upon completion of the export process. See [what is inside the package](./download-documents.md#what-is-inside-the-package).

### `GetInvoicesFromKsef`

This job gathers all active profiles and schedules fetching expenses for each one of them, ensuring comprehensive invoice synchronization across all profiles.

### `GetInvoicesFromSingleKsefProfile`

This job fetches invoices from a specific single KSeF profile, allowing targeted synchronization when needed.

### `MigrateExpensesToBills`

*Since version 4.0.0.* Queued once after installation. It does not move anything itself: it splits the Expenses that still need to be moved into chunks of 10 and queues a `MigrateExpenseChunk` job for each chunk. Expenses that were already moved are queued too, so their amounts, statuses and numbers get synchronized. It does not need its own schedule. See [Moving expenses to Supplier Bills](./purchases.md#moving-expenses-to-supplier-bills).

### `MigrateExpenseChunk`

*Since version 4.0.0.* Moves one chunk of up to 10 Expenses to Supplier Bills and Supplier Credits. Because each chunk is a separate job, the migration doesn't run out of memory on large databases. While chunks are still waiting or running, `MigrateExpensesToBills` doesn't queue new ones.
