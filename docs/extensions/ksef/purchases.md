# Purchase Documents

*Availability: Since version 4.0.0*

Incoming invoices from KSeF are stored as Sales Pack **Supplier Bills** and **Supplier Credits**. Payments, allocations and supplier balances work out of the box. Before version 4.0.0 incoming invoices were stored as [Expenses](./expenses.md). They are moved to Supplier Bills automatically after the upgrade, see [Moving expenses to Supplier Bills](#moving-expenses-to-supplier-bills).

## :material-file-download: How incoming documents are stored

Every document fetched from KSeF is sorted automatically:

| Document in KSeF | Record in EspoCRM |
|---|---|
| Invoice (VAT, advance, settlement, simplified) | Supplier Bill |
| Correction decreasing the amount (return, discount) | Supplier Credit |
| Correction increasing the amount | Supplier Bill |
| Zero-value correction (e.g. address change) | Supplier Bill with zero amount |

A Supplier Credit is linked to the corrected Supplier Bill (field **Supplier Bill**). A Supplier Bill created from a correction increasing the amount is linked to the corrected bill with the **Corrected Bill** field. When the correction arrives before the corrected invoice, the link is added as soon as the invoice is fetched.

Each document gets:

- status **Issued**,
- items with tax codes and VAT calculated by Sales Pack,
- the supplier (see [Suppliers](#suppliers)),
- the original XML file, KSeF number and public KSeF link,
- the supplier invoice number in **Reference** and **Supplier Invoice Number**,
- supplier bank accounts and a payment QR code,
- payment method and due date from the invoice,
- a descriptive name, e.g. `FA Podstawowa FS/2026/11/0815` or `Korekta in minus KOR/12/2026 (do FS/2026/11/0815)`.

The main KSeF data is shown in the **KSeF** side panel. Payment data is in the **Payment and Supplier** panel and correction data in the **KSeF Correction** panel, which appears only for corrections. Use the **KSeF Preview** button to see the document as it is stored in KSeF.

!!! info "Totals check"
    After import the totals calculated by Sales Pack are compared with the totals in the XML file. A difference (e.g. caused by rounding on the supplier side) is written to the log. The XML file is always the legal source.

## :material-cog: Configuration

Open the KSeF profile and go to the **Incoming** tab:

- **Fetch Incoming Invoices** – enables automatic fetching for this profile.
- **Fetch Incoming Invoices Since** – the earliest date used on the first run.
- **Create Accounts for New Suppliers** – when a supplier is not found, an Account is created together with the Supplier. When disabled, only the Supplier is created.
- **Assign incoming invoices to** and **Default Team** – assigned to every imported document.

## :material-sync: How fetching works

Fetching is incremental. Each run continues from the moment the previous run finished, based on the date the invoice was **received by KSeF** (not the issue date). This means:

- invoices issued earlier but sent to KSeF later (e.g. in offline mode) are not missed,
- a missed or failed cron run does not create gaps,
- one faulty invoice does not stop the others. It is skipped, logged, and the owner receives a notification with the KSeF number and the reason.

To fetch manually, open **Supplier Bills** and click **Fetch Invoices From KSeF**. The date range in this dialog refers to the date the invoice was received by KSeF. To download a single document, use **Download Invoice From KSeF** and enter its KSeF number.

!!!warning "Be careful!"
    Do not fetch manually too often, as you may hit KSeF limits and get temporarily blocked.

## :material-account-tie: Suppliers

Suppliers are matched by tax ID (NIP):

1. An Account with the same tax ID is looked up and its Supplier is used.
2. When the Account has no Supplier yet, a Supplier is created for it.
3. When no Account is found, a new Account is created (if **Create Accounts for New Suppliers** is enabled) together with its Supplier.

## :material-content-duplicate: Duplicate protection

When you save a Supplier Bill, EspoCRM warns you if another bill with the same **Reference** exists for a supplier with the same tax ID.

If you entered an invoice manually and it later arrives from KSeF, no duplicate is created. The integration finds your bill by its reference (or supplier invoice number) and the supplier's tax ID, and completes it with the KSeF number, XML file, items and bank accounts. Your name, assigned user, teams and supplier are kept. Canceled bills and bills that already have a KSeF number are not completed.

## :material-form-textbox: Name and number

In Sales Pack the **Name** of a Supplier Bill always equals its **Number** and cannot be edited. This extension changes both fields:

- **Name** is editable and is no longer synchronized with **Number**. This applies to Supplier Bills, Supplier Credits and their items.
- Documents imported from KSeF get a descriptive name (document type, supplier invoice number and, for corrections, the corrected invoice numbers).
- When you leave **Name** empty, it is filled with **Reference** or, when there is no reference, with **Number**.

Consequences:

- **Number** (e.g. `B-00042`) is still generated by Sales Pack and remains the internal register number.
- Changing **Number** no longer changes **Name**. Existing bills keep their current names.
- Lists, search and links show the name, so search by number uses the **Number** column or filter.

You do not need to change these fields in the Entity Manager. If you did it before installing version 4.0.0, the settings are the same and nothing needs to be reverted.

## :material-tag: Cost types

Supplier Bills have a **Cost Type** field: Invoice, Receipt, Taxes, Social Insurance, Other. Imported documents get **Invoice**. Use the other types for documents that are not invoices, such as tax payments or social insurance contributions (ZUS):

1. Create a supplier, e.g. "Zakład Ubezpieczeń Społecznych" or "Urząd Skarbowy".
2. Create a Supplier Bill with the declaration number as **Reference** (e.g. `DRA 10/2026`) and select the cost type.
3. Use a tax code outside the scope of VAT so the document does not affect VAT reports.
4. Pay it like any other bill.

Bills with the cost type **Taxes** or **Social Insurance** are shown apart from operating costs in the [finance dashlets](./finance-dashlets.md#taxes-and-zus), so you can see your result before and after taxes and ZUS.

## :material-cash-check: Payments and settlement

Pay Supplier Bills with an outbound payment allocated to the bill. When the allocations cover the whole amount, the status changes automatically:

| Document | Fully settled | Allocation removed |
|---|---|---|
| Supplier Bill | Paid | back to Issued |
| Supplier Credit | Resolved | back to Issued |

Only documents with status **Issued** are changed automatically. Drafts and canceled documents are not touched.

A Supplier Credit is settled in one of two ways:

- **the bill is not paid yet** – allocate the Supplier Credit to the Supplier Bill, then pay the remaining amount,
- **the bill was already paid** – register the refund from the supplier as an inbound payment and allocate it to the Supplier Credit.

The **Payment Date** field in the KSeF panel is filled automatically with today's date when a bill becomes fully paid. A date you entered yourself is not overwritten, and the date stays when a payment is removed later. Bills moved from Expenses keep the payment date of the expense.

## :material-bank-transfer: KSeF number in the transfer title

From 1 January 2027, when you pay an invoice issued in KSeF between active VAT payers, the transfer title must contain its KSeF number. When you pay several invoices with one transfer, you give a **collective identifier** generated in KSeF instead.

### One invoice

Open the supplier bill and click **Transfer Title**. The window shows the KSeF number and a ready transfer title, each with a copy button. When the invoice is marked for the split payment mechanism (field **Split Payment (MPP)**), the window also shows a ready split payment message with the VAT amount, the supplier's tax ID and the KSeF number.

### Title templates

Transfer titles are set in the KSeF profile, section **Transfer Titles**:

| Template | Used when | Default |
|---|---|---|
| Invoice Transfer Title | the bill has a KSeF number or an invoice number (cost type Invoice) | `Rozliczenie faktury {invoiceNumber}[ - nr KSeF: {ksefNumber}][ - płatność {paymentNumber}]` |
| Other Document Transfer Title | other bills, e.g. social insurance, taxes, receipts | `{name}[ {number}][ - płatność {paymentNumber}]` |
| Collective Transfer Title | one payment for several invoices with a collective identifier | `Rozliczenie faktur, IZ KSeF: {collectiveIdentifier}[ - płatność {paymentNumber}]` |

Placeholders: `{ksefNumber}`, `{invoiceNumber}` (supplier invoice number), `{number}` (internal bill number), `{paymentNumber}` (payment number – filled when the title is created from a payment, or when the bill is allocated to exactly one payment), `{name}`, `{supplier}`, `{date}`, `{dueDate}`, `{amount}`. In the collective template: `{collectiveIdentifier}`, `{paymentNumber}`, `{supplier}`, `{count}`, `{invoiceNumbers}`, `{amount}`.

Text in square brackets `[...]` is left out when a placeholder inside it is empty, so one template works for invoices with and without a KSeF number. The KSeF number and the collective identifier are always added to the title, even when the template does not contain them, and the title is shortened to 140 characters without cutting these numbers.

### Several invoices with one transfer

A collective identifier covers at least two invoices from the same supplier. You can generate it in two ways:

- **from the list of supplier bills** – select the bills and choose **Pay with One Transfer** from the actions menu. In the window that opens choose:
    - **Create the payment and the transfer title** – creates one outbound payment (with the payment date and method you choose) allocated to the selected bills, which become **Paid**. When all bills have a KSeF number, a collective identifier is generated too and the payment number is added to the title.
    - **Only the KSeF collective identifier** – only creates the identifier in KSeF; you register the payment later.
  Nothing is sent to KSeF before you confirm,
- **from a payment** – create an outbound payment, allocate it to the bills and click **Transfer Title** on the payment. With one allocated bill you get its KSeF number, with several – a collective identifier. You confirm before the identifier is created in KSeF. Clicking again for the same bills shows the same identifier right away, without asking.

All bills must come from one supplier and use the same currency. For a collective identifier they also need a KSeF number and one KSeF profile; a payment can be created only for issued bills with an amount due. For bills in a foreign currency the payment is created without allocations – open it and allocate it to the bills, so that Sales Pack calculates the exchange rate difference. Drafts, rejected and canceled bills are refused with an error.

Generated identifiers are stored in **KSeF Collective Identifiers** with the supplier, amount and list of bills, and each bill shows a panel with its identifiers.

!!! note "Permissions"
    To use **Pay with One Transfer**, the user's role needs:

    * **Payments** – create,
    * **Supplier Bills** (and **Supplier Credits**) – read and edit,
    * **KSeF Collective Identifiers** – create and read. This is needed whenever you pay more than one bill at once, even when the bills have no KSeF number (e.g. taxes or ZUS).

## :material-cancel: Rejecting a bill or credit

When an invoice should not be paid (e.g. issued by mistake, a duplicate or a disputed invoice), set it to **Rejected**:

- on the bill: **⋯ → Reject**,
- in the list: select bills and choose **Reject** from the actions menu, or use **Reject** in the row menu.

Supplier credits are rejected the same way. Only drafts and issued documents without allocations can be rejected. Rejected bills are left out of the finance dashlets, the document package, transfer titles and the **Open** filter; use the **Rejected** filter to see them. **⋯ → Restore** brings a bill back to **Issued** (or **Draft** if it has no KSeF number).

## :material-file-question: Pro forma invoices

A pro forma is not an invoice and is not sent to KSeF, so it should not be entered as a Supplier Bill:

- **pro forma received** – create a Purchase Order and attach the pro forma PDF. Register your payment to the supplier without allocation, and allocate it once the real invoice arrives from KSeF.
- **pro forma issued** – use a Quote or Sales Order with a pro forma PDF template. After receiving the payment, issue an advance or final invoice and allocate the payment to it.

## :material-swap-horizontal: Moving expenses to Supplier Bills

After installing version 4.0.0 all existing Expenses are moved to Supplier Bills and Supplier Credits by the background job **KSeF: move expenses to supplier bills**. It splits the expenses into chunks of 10 and moves each chunk in a separate background job, so the migration doesn't run out of memory on large databases. It needs a working cron (or daemon). Expenses are not deleted. They stay available for reference and link to the new document in the **Moved To** field.

| Expense | Result |
|---|---|
| Fetched from KSeF (with XML file) | The XML file is imported again, exactly like a new document from KSeF. |
| Entered manually | A Supplier Bill (or a Supplier Credit for a negative amount) is created from the expense items. When there are no items, one item with the expense amount is created. |

The supplier's invoice number from the expense becomes **Reference**. When the expense has an internal number (**Expense ID**), it becomes the bill **Number**; otherwise Sales Pack assigns the next number. The following data is copied from the expense: assigned user, teams, description, due date, payment date, file (as **Document**) and attachments. Expense type becomes the cost type (Order becomes Other, Correction becomes Invoice).

| Expense status | Bill status |
|---|---|
| Draft, Pending, In Review | Draft (manual expenses only, imported documents stay Issued) |
| Confirmed, Booked | Issued |
| Paid | Paid (Resolved for Supplier Credits) |
| Rejected | Rejected |
| Canceled | Canceled |

!!! warning "Paid expenses"
    Expenses never had payments, so a bill moved with status **Paid** has no allocations. If you want correct supplier balances, register the payments and allocate them to the bills.

When an expense cannot be moved, it is marked with **Move to Bills Failed** and the reason is written to the log. Fix the expense and run [`migrate-expenses-to-bills`](./console-commands.md#migrate-expenses-to-bills). The command tries failed expenses again and moves the remaining ones. Running it again is safe: expenses that were already moved are skipped. If you deleted a bill or credit created by the migration, the command moves its expense again. At the end the command (and the background job) also recalculates manually entered expenses whose total in the bill differs from the expense (items are created again with the correct VAT rate, only when the bill has no allocations), and synchronizes statuses: a moved bill or credit that is still **Draft** or **Issued** gets the status that follows from its expense, e.g. **Paid** or **Rejected**.

## :material-link-variant: Related articles

* [Credit notes in KSeF](./credit-notes.md)
* [Expenses (archive)](./expenses.md)
* [Finance dashlets](./finance-dashlets.md)
