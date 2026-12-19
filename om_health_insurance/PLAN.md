# Plan of om_health_insurance

Who pays what: the share of the insurer and of the patient.

| | |
|---|---|
| Issue, and who builds it | [#29](https://github.com/odoomates/medical/issues/29) |
| Depends on | `om_health_account` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Reception: checks the cover
- Billing: invoices and claims

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.insurer` | contact, code |
| `om.health.insurance.plan` | insurer, name, rules (product or category, percent, fixed amount, ceiling) |
| `om.health.cover` | patient, plan, number, holder, from, until |
| `om.health.approval` | visit, insurer, products, number, amount, state, valid until |

## Screens

- Page *Insurance* on the patient
- Shares on the charges of the visit
- Approvals to ask, approved, refused

## What each role sees

- Reception and billing. What is sent to an insurer is shown before it is sent

## In the first version

- A charge is split in two, the two invoices add up to the charge
- The rules of the day of the visit count, not those of today

## Left out

- No claim service of a country: that is `om_health_<country>_<service>`

## How it fits with the rest

- Country apps inherit the approval and the claim

## It is done when

- The rounding never loses or makes a cent
- A ceiling reached in the middle of a visit is right
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- What does a typical plan look like in your country?
