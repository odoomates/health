# Plan of om_health_eye

The form of an eye exam and the prescription of glasses or lenses.

| | |
|---|---|
| Issue, and who builds it | [#31](https://github.com/odoomates/medical/issues/31) |
| Depends on | `om_health_record` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Ophthalmologist
- Optometrist

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.eye.exam` | visit, for each eye: acuity, sphere, cylinder, axis, addition, pressure; notes |
| `om.health.eye.prescription` | exam, kind (glasses, lenses), values, distance of the pupils, valid until |

## Screens

- Exam on one screen, right and left eye side by side
- Printed prescription

## What each role sees

- Care roles, as in `om_health_record`

## In the first version

- Steps of 0.25
- The last exam is shown next to the new one

## Left out

- No calculation of the lenses

## How it fits with the rest

- Signature from `om.health.entry.mixin`

## It is done when

- Plus and minus are never lost on the printout
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- What must be on a prescription of glasses in your country?
