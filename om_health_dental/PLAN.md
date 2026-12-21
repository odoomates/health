# Plan of om_health_dental

The chart of the teeth, the treatment plan and its estimate.

| | |
|---|---|
| Issue, and who builds it | [#30](https://github.com/odoomates/medical/issues/30) |
| Depends on | `om_health_record` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Dentist
- Assistant

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.tooth.finding` | patient, visit, tooth, surfaces, kind (existing, to do, done), procedure, date |
| `om.health.dental.plan` | patient, lines, state (proposed, accepted, done) |

## Screens

- Chart to tap, adult and child teeth
- Plan with its price, printed for the patient

## What each role sees

- Care roles, as in `om_health_record`

## In the first version

- Both ways of numbering the teeth
- Each procedure done becomes a charge

## Left out

- No X-ray viewer

## How it fits with the rest

- Charges through `om_health_account`

## It is done when

- The chart of last year can still be shown
- Usable on a tablet
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- Which numbering do dentists use in your country?
