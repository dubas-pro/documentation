# :material-chart-box: Finance dashlets

Dubas KSeF adds three dashlets that show your company's finances on the EspoCRM dashboard. Add them with the **+** button on the dashboard and adjust each one in its **Options**.

All amounts are shown in the base currency of EspoCRM. Documents in other currencies are converted with the rate saved on the document (the KSeF rate), or with the rate from the EspoCRM currency settings if the document has none. Every user sees only the documents they have access to.

## :material-view-dashboard: Finance Summary

Tiles with the key figures for the chosen period:

* **Revenue** – invoices and debit notes, minus credit notes,
* **Costs** – supplier bills minus supplier credits,
* **Result** – revenue minus costs, with the margin,
* **VAT to pay** or **VAT surplus** – output VAT minus input VAT.

Each tile shows the change compared to the previous period of the same length, for example this quarter against the previous quarter.

| Option | Description |
|---|---|
| Period | This month, last month, this or last quarter, this or last year, last 12 months, or a custom date range. |
| Show | Revenue and costs, revenue only, or costs only. |
| Amounts | Net or gross. |
| Show VAT | Shows or hides the VAT tile. |
| KSeF Profile | Limits the figures to one company. Leave empty to include all companies, also documents without a KSeF profile. |
| Only Documents Registered in KSeF | Counts only invoices and credit notes registered in KSeF. Supplier bills are always counted. |

!!! note
    The VAT tile is an estimate based on documents in EspoCRM. It does not replace your VAT return.

## :material-chart-bar: Revenue and Costs

A monthly chart of revenue and costs (area or bars) for the last 3, 6, 12 or 24 months, with totals and the result for the whole range below the chart. Hover over a month to see its exact amounts.

The labels above the area chart show the highest month of each series. When two labels would overlap, the lower one is moved below its point.

## :material-cash-clock: Receivables and Payables

Open amounts on both sides:

* **Receivables** – issued invoices that are not fully paid, based on the amount due from Sales Pack payments,
* **Payables** – issued supplier bills without the status **Paid**.

For each side you see the total open amount, the overdue amount and a list of the most overdue documents with a link to each one. Choose how many documents to list in the options, or set it to 0 to show only the totals.

The **Listed Documents** option decides which documents appear in the list: **Unpaid** (default, most overdue first), **Overdue only**, or **All, including paid** (unpaid first, then paid documents marked as paid). The totals always show the unpaid and overdue amounts.

## :material-chart-timeline-variant: Year-over-Year Trends

Compares the same months across 2–5 years for revenue, costs or the result, and forecasts the rest of the current year:

* **Year to date** – closed months of this year compared with the same months last year,
* **Forecast** – the full year: actual closed months plus a forecast for the rest,
* **Monthly average** and the pace compared with last year,
* **Best month** of this year.

The current year is the bold line, earlier years are thinner, and the forecast is dashed. Hover over a month to compare the years and see the change year over year.

!!! info "How the forecast works"
    Each remaining month = the average of the same month in previous years × this year's pace (year to date compared with the same months last year, limited to 50–200%). Without earlier years the average of the last 3 months is used. The current month is never forecast below what has already been booked. It is an estimate for planning, not an accounting result.

## :material-cursor-default-click: Documents behind the figures

Click a tile or a month in any finance dashlet to open the list of documents it is based on, with net, VAT and gross amounts and a link to each document. Receivables and payables show the amount due and due date. The list respects the dashlet options (KSeF profile, KSeF-only) and your access rights, and shows up to 500 documents.

## Which documents are counted

| Document | Counted by | Not counted |
|---|---|---|
| Invoices and debit notes | Date invoiced | Draft, Canceled |
| Credit notes | Date issued (subtracted from revenue) | Draft, Canceled |
| Supplier bills | Date invoiced | Draft, Rejected, Canceled |
| Supplier credits | Date issued (subtracted from costs) | Draft, Canceled |
| Expenses not moved to supplier bills | Date | Draft, Rejected, Canceled |

Expenses that were [moved to supplier bills](./purchases.md#moving-expenses-to-supplier-bills) are counted once, as supplier bills.
