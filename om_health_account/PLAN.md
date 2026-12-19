# Plan of om_health_account

What was done in a visit is charged, and the charges become an invoice in Odoo.

| | |
|---|---|
| Issue, and who builds it | [#14](https://github.com/odoomates/medical/issues/14) |
| Depends on | `om_health`, `account` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Billing: checks the charges and invoices
- Reception: takes the payment

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.charge` | visit, product, description, quantity, price, taxes, payer (the patient by default), state (to invoice, invoiced, cancelled), invoice line, source record |
| `om.health.encounter` (extended) | charges, amount to invoice, invoice count |
| `res.company` (extended) | product of a consultation per kind of visit |

## Screens

- Page *Charges* on the visit
- Button *Create Invoice*, one or several visits of a patient
- List *To Invoice*

## What each role sees

- Billing and reception: charges and invoices, no clinical data
- Practitioner: adds charges, sees no invoice

## In the first version

- Finishing a visit adds its consultation
- Prices and taxes come from the pricelist and the fiscal position of Odoo
- A cancelled invoice frees its charges

## Left out

- No split between patient and insurer: that is `om_health_insurance`

## How it fits with the rest

- Other apps create charges with `encounter._add_charge(product, quantity, source)`. They never create invoices
- The description of an invoice line holds no diagnosis

## It is done when

- The invoice total is the sum of its charges, with taxes, in another currency too
- The same charge is never invoiced twice, also with two users at once
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- Is an invoice per visit or per month usual?
