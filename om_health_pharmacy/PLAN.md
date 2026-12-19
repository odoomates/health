# Plan of om_health_pharmacy

Dispense a prescription from the stock of Odoo.

| | |
|---|---|
| Issue, and who builds it | [#26](https://github.com/odoomates/medical/issues/26) |
| Depends on | `om_health_prescription`, `stock` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Pharmacist

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.dispense` | prescription, date, pharmacist, transfer, lines |
| `om.health.prescription.line` (extended) | dispensed quantity, left |
| `om.health.medicine` (extended) | product, pack size |

## Screens

- Prescriptions to dispense
- Dispense wizard: products, lots, quantities

## What each role sees

- Pharmacist role (new): signed prescriptions and allergies, not the notes

## In the first version

- Partial dispensing
- The first lot to expire is proposed, an expired one is refused
- The stock move is a normal transfer of Odoo

## Left out

- No replacement by another medicine without the pharmacist choosing it

## How it fits with the rest

- Charges through `om_health_account`, when it is installed

## It is done when

- Never more than prescribed, also with two pharmacists at once
- A return brings the quantity back
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- Is a medicine dispensed by box or by unit in your country?
