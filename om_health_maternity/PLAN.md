# Plan of om_health_maternity

Follow a pregnancy to the birth, and open the file of the newborn.

| | |
|---|---|
| Issue, and who builds it | [#32](https://github.com/odoomates/medical/issues/32) |
| Depends on | `om_health_record` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Midwife
- Obstetrician

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.pregnancy` | patient, last period, expected date and its source, state, earlier pregnancies |
| `om.health.birth` | pregnancy, date and time, way of birth, weight, height, newborn (patient), order for twins |

## Screens

- Pregnancy with the week at each visit
- Birth wizard: makes the file of the newborn

## What each role sees

- Care roles, as in `om_health_record`

## In the first version

- Twins
- The newborn is linked to the mother as guardian, and has a file of their own
- A loss is recorded with care in the words and in the screens

## Left out

- No risk score
- No reminder that may reach the patient after a loss

## How it fits with the rest

- Measurements are observations of `om_health_record`

## It is done when

- The week of the pregnancy is right on the day of the visit, not on the day it is read
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- Which visits are planned in your country?
