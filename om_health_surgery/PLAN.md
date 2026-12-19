# Plan of om_health_surgery

Plan the operating rooms, the team and the safety checks, and write the report.

| | |
|---|---|
| Issue, and who builds it | [#27](https://github.com/odoomates/medical/issues/27) |
| Depends on | `om_health_record` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Planner
- Surgeon
- Nurse of the operating room

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.surgery` | visit, procedure, room, planned start, duration, state, side of the body |
| `om.health.surgery.team` | surgery, practitioner, role |
| `om.health.surgery.check` | surgery, step (before anesthesia, before the cut, before leaving), question, answer, by, at |
| `om.health.surgery.material` | surgery, product, lot, quantity |

## Screens

- Planning by room and by day
- Checklist on a tablet
- Report of the operation

## What each role sees

- The team of the operation, and the planner without the clinical data

## In the first version

- A room and a surgeon are not planned twice
- The next step needs the checks of the one before
- Implants with their lot

## Left out

- No anesthesia chart in the first version

## How it fits with the rest

- The questions of the checklist are data: each hospital has its own

## It is done when

- The list of patients who got a given lot is found in seconds
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- Which checklist does your hospital use?
