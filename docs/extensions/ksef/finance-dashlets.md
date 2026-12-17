# :material-chart-box: Finance dashlets

Dubas KSeF adds dashlets that show your company's finances on the EspoCRM dashboard. Add them with the **+** button on the dashboard and adjust each one in its **Options**.

| Dashlet | What it shows |
|---|---|
| [Finance Summary](#finance-summary) | Revenue, costs, result and VAT for a period |
| [Revenue and Costs](#revenue-and-costs) | Revenue and costs month by month |
| [Receivables and Payables](#receivables-and-payables) | What customers owe you and what you owe |
| [Year-over-Year Trends](#year-over-year-trends) | This year against previous years, with a forecast |
| [Cash Flow Forecast](#cash-flow-forecast) | Money coming in and going out in the next weeks |
| [Receivables and Payables Aging](#receivables-and-payables-aging) | Overdue amounts by how late they are |
| [Monthly VAT](#monthly-vat) | VAT due and VAT to deduct per month |
| [Top Accounts](#top-accounts) | Biggest customers or suppliers |
| [Cost Structure](#cost-structure) | Where the money goes |
| [Payment Speed](#payment-speed) | How fast you get paid and how fast you pay |
| [KSeF Status](#ksef-status) | Documents not sent to KSeF, errors and profiles |

All amounts are shown in the base currency of EspoCRM. Documents in other currencies are converted with the rate saved on the document (the KSeF rate), or with the rate from the EspoCRM currency settings if the document has none. Every user sees only the documents they have access to.

## :material-bank: Taxes and ZUS

*Availability: Since version 4.0.0*

Taxes and social insurance (ZUS) are not regular operating costs, so the dashlets keep them apart. A supplier bill is treated as:

* **Taxes** – when its **Cost Type** is *Taxes*,
* **ZUS** – when its **Cost Type** is *Social Insurance*,
* **Operating costs** – everything else.

See [Cost types](./purchases.md#cost-types) for how to enter tax and ZUS payments.

**Finance Summary**, **Revenue and Costs**, **Receivables and Payables** and **Year-over-Year Trends** have the **Taxes and ZUS** option:

| Option | What you see |
|---|---|
| Separately, result before and after (default) | Operating costs, taxes and ZUS as separate figures, plus two results: **before** taxes and ZUS, and what is **left after** them. |
| In costs, with breakdown | Taxes and ZUS are included in costs, and listed below them so you can see how much they are. |
| In costs | Taxes and ZUS are included in costs, without a breakdown. |
| Leave out | Only operating costs are shown. |

By default taxes and ZUS are shown even when they are zero, so you always see the split. Turn off **Show Taxes and ZUS Also When Zero** to hide them in periods without such documents.

## :material-view-dashboard: Finance Summary

Tiles with the key figures for the chosen period:

* **Revenue** – invoices and debit notes, minus credit notes,
* **Costs** – supplier bills minus supplier credits,
* **Taxes** and **ZUS** – depending on the [Taxes and ZUS](#taxes-and-zus) option,
* **Result** – revenue minus costs, with the margin (with the default option: result before and after taxes and ZUS),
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
| Taxes and ZUS | See [Taxes and ZUS](#taxes-and-zus). |
| Show Taxes and ZUS Also When Zero | Shows taxes and ZUS even when there are none in the period. |

!!! note
    The VAT tile is an estimate based on documents in EspoCRM. It does not replace your VAT return.

## :material-chart-bar: Revenue and Costs

A monthly chart of revenue and costs (area or bars) for the last 3, 6, 12 or 24 months, with totals and the result for the whole range below the chart. Hover over a month to see its exact amounts, including taxes, ZUS and both results.

In the bar chart, taxes and ZUS are stacked on top of operating costs in their own colors, so the height of the bar is still the total cost. The **Taxes and ZUS** option works the same way as in the [summary](#taxes-and-zus).

The labels above the area chart show the highest month of each series. When two labels would overlap, the lower one is moved below its point.

## :material-cash-clock: Receivables and Payables

Open amounts on both sides:

* **Receivables** – issued invoices that are not fully paid, based on the amount due from Sales Pack payments,
* **Payables** – issued supplier bills without the status **Paid**.

Payables for taxes and ZUS are marked with a label in the list, and their totals are shown under the payables total. Depending on the **Taxes and ZUS** option they can also be shown separately or left out.

For each side you see the total open amount, the overdue amount and a list of the most overdue documents with a link to each one. Choose how many documents to list in the options, or set it to 0 to show only the totals.

The **Listed Documents** option decides which documents appear in the list: **Unpaid** (default, most overdue first), **Overdue only**, or **All, including paid** (unpaid first, then paid documents marked as paid). The totals always show the unpaid and overdue amounts.

## :material-chart-timeline-variant: Year-over-Year Trends

Compares the same months across 2–5 years and forecasts the rest of the current year. In **Metric** choose revenue, operating costs, taxes, ZUS, the result before taxes and ZUS, or the result after them:

* **Year to date** – closed months of this year compared with the same months last year,
* **Forecast** – the full year: actual closed months plus a forecast for the rest,
* **Monthly average** and the pace compared with last year,
* **Best month** of this year.

The current year is the bold line, earlier years are thinner, and the forecast is dashed. Hover over a month to compare the years and see the change year over year.

!!! info "How the forecast works"
    Each remaining month = the average of the same month in previous years × this year's pace (year to date compared with the same months last year, limited to 50–200%). Without earlier years the average of the last 3 months is used. The current month is never forecast below what has already been booked. It is an estimate for planning, not an accounting result.

## :material-cash-fast: Cash Flow Forecast

*Availability: Since version 4.0.0*

Shows what should come in and go out in the next 4, 8, 12 or 26 weeks, based on the due dates of unpaid invoices and supplier bills. Weeks start on Monday. For each week you see the money coming in from customers and going out to suppliers, and the totals for the whole range are shown above the chart.

| Option | Description |
|---|---|
| Weeks | How many weeks to show. |
| Overdue Amounts | What to do with amounts that are already past due: show them in a separate column (default), add them to the current week, or leave them out. |
| Opening Balance | Your bank balance today. When you enter it, a line shows the expected balance week by week, so you can see in advance if money gets tight. |

Click a week to see the documents due in that week.

!!! note
    The forecast only knows about documents in EspoCRM. Salaries, loans and other payments that are not entered as supplier bills are not included.

## :material-timer-sand: Receivables and Payables Aging

*Availability: Since version 4.0.0*

Unpaid amounts grouped by how late they are: not due yet, 1–30, 31–60, 61–90 and over 90 days after the due date. You see the amount and the number of documents in each group, separately for receivables and payables. Click a group to see its documents.

Turn on **Without ZUS and Taxes** to leave tax and ZUS payables out.

## :material-percent: Monthly VAT

*Availability: Since version 4.0.0*

VAT due (from sales) and VAT to deduct (from purchases) for the last 6, 12 or 24 months, with the difference: VAT to pay or a VAT surplus. Hover over a month to see the exact amounts.

With **Show Payment Deadlines** turned on, the dashlet also shows the nearest deadlines: ZUS on the 20th and VAT on the 25th of the month. When the deadline falls on a weekend, it is moved to Monday. Public holidays are not taken into account.

!!! note
    These are estimates from documents in EspoCRM, not your VAT return.

## :material-trophy: Top Accounts

*Availability: Since version 4.0.0*

Your biggest customers (by revenue) or suppliers (by costs) in the chosen period, with their share of the total. Everyone else is summed up in one line. Click an account to see its documents.

If one customer brings in 30% of revenue or more, the dashlet shows a warning: losing that customer would hurt.

| Option | Description |
|---|---|
| Accounts | Customers (revenue) or suppliers (costs). |
| Period | Default: last 12 months. |
| Items to List | 5, 10 or 15 accounts. |
| Amounts | Net or gross. |

## :material-chart-donut: Cost Structure

*Availability: Since version 4.0.0*

A donut chart of your costs in the chosen period (default: this year). In **Split By** choose:

* **Operating costs / ZUS / taxes**,
* **Cost type** – invoice, receipt, taxes, social insurance, other,
* **Suppliers** – the biggest suppliers, the rest summed up as one part.

Click a part of the chart to see the documents behind it.

## :material-clock-fast: Payment Speed

*Availability: Since version 4.0.0*

How many days on average pass from issuing a document to paying it, and how many days after the due date it is paid, month by month for the last 6, 12 or 24 months. Shown separately for your customers (how fast they pay you) and for you (how fast you pay suppliers). The dashlet also shows what share of documents was paid on time.

The payment date is taken from payments allocated to the document. For bills without allocations the **Payment Date** field is used.

## :material-access-point-network: KSeF Status

*Availability: Since version 4.0.0*

A quick check if everything works with KSeF:

* invoices and credit notes **registered** in KSeF and **not sent** yet in the chosen period,
* documents **in progress**, in **offline mode** and with **errors** (regardless of the period),
* the nearest deadline for sending offline documents,
* the latest errors with a link to the document,
* your KSeF profiles: status, mode, whether fetching and sending are enabled, and the date invoices were last fetched.

Use **Items to List** to set how many errors are listed.

## :material-cursor-default-click: Documents behind the figures

Click a tile, a month, a bar or a chart part in any finance dashlet to open the list of documents it is based on, with net, VAT and gross amounts and a link to each document. Receivables and payables show the amount due and due date. The list respects the dashlet options (KSeF profile, KSeF-only) and your access rights, and shows up to 500 documents.

## :material-file-multiple-outline: Which documents are counted

| Document | Counted by | Not counted |
|---|---|---|
| Invoices and debit notes | Date invoiced | Draft, Canceled |
| Credit notes | Date issued (subtracted from revenue) | Draft, Canceled |
| Supplier bills | Date invoiced | Draft, Rejected, Canceled |
| Supplier credits | Date issued (subtracted from costs) | Draft, Canceled |
| Expenses not moved to supplier bills | Date | Draft, Rejected, Canceled |

Expenses that were [moved to supplier bills](./purchases.md#moving-expenses-to-supplier-bills) are counted once, as supplier bills. For expenses that were not moved, the expense type *Taxes* counts as taxes and *Mandatory Insurance* as ZUS.
