# Plan of om_health_prescription

The practitioner writes a prescription in a visit, signs it and prints it.

| | |
|---|---|
| Issue, and who builds it | [#13](https://github.com/odoomates/medical/issues/13) |
| Depends on | `om_health_record`, `product` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Practitioner: writes and signs
- Nurse: reads
- Patient: gets the printout

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.medicine` | name, substance, strength, form, product (optional), active |
| `om.health.prescription` | visit, practitioner, date, valid until, state (draft, signed, cancelled), lines |
| `om.health.prescription.line` | medicine or free text, quantity, instructions typed by the practitioner, duration, repeats |

## Screens

- Page *Prescriptions* on the visit
- Printout: practice, practitioner with license number, patient, lines, date, place for the signature
- *Repeat the last one* makes a draft

## What each role sees

- Practitioner writes; nurse reads; the other roles see nothing

## In the first version

- A signed prescription does not change: it is cancelled and written again
- The allergies of the patient are visible while writing
- A printout a country app can change

## Left out

- No dose proposal, no maximum dose, no interaction check. This is a rule of the project, not a to-do

## How it fits with the rest

- Signature from `om.health.entry.mixin`
- `om_health_pharmacy` dispenses the lines, `om_health_nursing` records what was given

## It is done when

- The printout is right in a language that reads from right to left
- Only a practitioner can sign
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- What must be on the paper in your country?
