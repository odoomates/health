# Plan of om_health_nursing

What has to be done on a ward in this shift, and what was done.

| | |
|---|---|
| Issue, and who builds it | [#23](https://github.com/odoomates/medical/issues/23) |
| Depends on | `om_health_inpatient`, `om_health_prescription` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Nurse
- Head nurse: plans

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.care.plan` | visit, title, every (hours) or times of the day, from, until |
| `om.health.care.task` | plan, patient, planned at, done at, done by, state (to do, done, not done), reason, note |
| `om.health.medicine.given` | prescription line, planned at, given at, given by, quantity, refused, reason |

## Screens

- *My Shift*: the tasks by patient and time, usable on a phone
- Late tasks first

## What each role sees

- Nurse: the ward they work in
- Practitioner: reads for their patients

## In the first version

- A task done is signed and stays
- Not done needs a reason
- Handover page: what happened in the last shift

## Left out

- No scanning of the medicine in the first version

## How it fits with the rest

- Tasks are made some hours ahead by a scheduled action, not for weeks

## It is done when

- A stopped prescription has no task after the time it stopped
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- How long are your shifts?
