# :material-tools: KSeF Profiles

This section guides you through setting up and managing KSeF Profiles. By configuring these profiles, you can handle multiple legal entities and various authentication methods within a single EspoCRM instance.

**Quick link:** [Open KSeF Profile Settings](https://dubas.pro/redirect/#KsefProfile)

!!! danger "KSeF tokens stop working in 2027"
    From 2027, KSeF will no longer accept tokens. Profiles with **Authorization Type** set to **Token** will stop sending and receiving invoices. Switch them to **Certificate** before the end of 2026 – see [Authorization](./authorization.md#how-to-generate-ksef-certificates).

---

## :material-book-plus-multiple: How to Configure a KSeF Profile

The integration supports multiple KSeF Profiles, enabling the management of several companies or branches from one centralized dashboard.

1. Navigate to the **Administration** section.
2. Search for **KSeF Settings** and open the section.
3. Click to create a new **KSeF Profile** using the field specifications below.

### :material-book-information-variant: Field Explanations

#### Overview

* **Name:** The internal display name (using the legal company name is recommended).
* **Status:** Set to **Active** to enable the profile for synchronization.
* **Tax ID (NIP):** Enter your Tax Identification Number.
    * *Note: This field is locked and cannot be edited after the profile is saved.*
* **Type:** Select the KSeF environment (Production, Demo, or Test) that matches your credentials.
* **Profile Type:** Select **Own** if this represents your primary business entity.
* **Authorization Type:** Choose **Certificate**. **Token** still works, but only until the end of 2026.
* **Token:** Paste the authentication token generated in the KSeF portal. Tokens stop working in 2027.
* **Authorization Certificate:** The certificate used to establish a secure connection with the KSeF platform.
* **Offline Certificate:** The certificate used specifically for signing invoices in offline mode. Without it, invoices cannot be issued when KSeF is unavailable – see [Offline mode](./offline.md).

---

#### Company Details

* **Company Name:** The full legal name of the entity, as it should appear on issued invoices.
* **Address:** The complete registered address for invoice headers.
* **REGON & KRS Number:** Optional business identifiers to be included on the invoice.
* **Email & Phone Number:** Contact details displayed on the invoice for recipient communication.

---

#### Expenses (Incoming Invoices)

* **Enable Expenses:** Toggle this on to allow the system to fetch incoming invoices into EspoCRM.
* **Fetch Since:** The start date for retrieving historical invoice data.
* **Create Accounts for Expenses:** If enabled, the system will automatically create a new **Account** record if no existing record matches the Tax ID on a fetched invoice.
* **Assign Expenses To:** Specify the default user to whom newly imported expenses will be assigned.
* **Default Team:** Specify the default team to which newly imported expenses will be assigned.

!!! warning "Account Matching & Tax ID Management"
    To understand how the integration identifies existing accounts and prevents duplicates, [please read this detailed article](./accounts.md).

---

#### Invoices (Outgoing Invoices)

* **Enable Invoices:** Toggle this on to allow sending and issuing invoices via EspoCRM using this profile.
* **Default Payment Method:** Set the default method (e.g., Bank Transfer) for invoices issued under this profile.
* **Default Payment Channel:** Set the default bank account or channel. If configured, this will be mapped directly to the official KSeF XML schema. `Available till version 2.0.0`
* **Default Bank Accounts:** Set default accounts which will be copied to Invoice is rule is properly set. `Available from version 2.0.0`
* **Additional Information:** Choose which extra data is added to invoices issued with this profile:
    * **Client number** – the buyer's client number (`NrKlienta`). Requires the [`ksefAccountNumberField`](./config-params.md#custom-account-number-field) config parameter.
    * **Billing contact details** – the billing contact of the invoice is sent as an additional party with the role *employee*. Optionally with a client number (`NrKlienta`) taken from the invoice field set in [`ksefContactNumberField`](./config-params.md#custom-contact-number-field).
    * **Client email address** / **Client phone number** – the buyer's email and phone from the Account.
    * **References to related documents** – numbers of the related Quote, Sales Order and Opportunity (with [`ksefOpportunityNumberField`](./config-params.md#custom-opportunity-number-field)) in the additional description.
    * **Product description** – the description of each item, see [Item details sent to KSeF](./invoices.md#item-details-sent-to-ksef).
    * **Product Serial Number** – the serial number of each item, see [Item details sent to KSeF](./invoices.md#item-details-sent-to-ksef).
