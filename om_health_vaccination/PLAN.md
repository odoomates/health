# Plan of om_health_vaccination

The vaccines a patient got, the next ones, and the card.

| | |
|---|---|
| Issue, and who builds it | [#18](https://github.com/odoomates/medical/issues/18) |
| Depends on | `om_health_record` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Nurse
- Practitioner

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.vaccine` | name, diseases, product (optional) |
| `om.health.vaccine.schedule` | name, country, lines (vaccine, dose, age) |
| `om.health.vaccination` | patient, visit, vaccine, dose, lot, expiry, site, given by, date, elsewhere |

## Screens

- Page *Vaccinations* on the patient
- Card as a PDF
- List of the patients with a dose due

## What each role sees

- Care roles, as in `om_health_record`

## In the first version

- Vaccines given elsewhere, from the paper card
- The schedule is data a country app can bring

## Left out

- It shows the schedule, it does not decide for the patient

## How it fits with the rest

- Signature from `om.health.entry.mixin`

## It is done when

- All the patients of one lot are found in seconds
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- Where is the official schedule of your country?
