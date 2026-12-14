# Orders and invoices

For modules from the sales add-on (Sales Orders, Invoices, Supplier Bills and similar).

- **Positions**: each shows the name, quantity × unit price, discount, and the line amount in its
  currency, sorted by position. The app recognizes them by their shape: an array of objects with a name and a price
  or amount.
- **Tax summary**: one row per tax code with the base and the tax amount.
- Totals such as the amount and grand total appear when they are in the module's detail layout.

!!! note
    Positions are read-only for now; the edit form does not change them.
