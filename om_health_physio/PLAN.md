# Plan of om_health_physio

A prescribed series of sessions, what was done, how many are left.

| | |
|---|---|
| Issue, and who builds it | [#33](https://github.com/odoomates/medical/issues/33) |
| Depends on | `om_health_record` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Therapist
- Reception

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.session.series` | patient, practitioner, prescribed by, number of sessions, goal, state |
| `om.health.encounter` (extended) | series, session number |

## Screens

- Series on the patient: 4 of 10 done
- Note per session, starting from the last one

## What each role sees

- Care roles, as in `om_health_record`
- Reception: numbers and dates only

## In the first version

- Planning the whole series at once
- A cancelled session is not counted

## Left out

- No exercise videos

## How it fits with the rest

- Charge per session or per series through `om_health_account`

## It is done when

- The number left is right after a cancelled and a moved session
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- Is a missed session counted in your country?
