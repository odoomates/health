# Plan of om_health_inpatient

Admit a patient to a bed, move them, discharge them.

| | |
|---|---|
| Issue, and who builds it | [#22](https://github.com/odoomates/medical/issues/22) |
| Depends on | `om_health_record` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Admission desk
- Nurse
- Practitioner: discharges

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.stay` | visit, bed, from, until, reason of the move |
| `om.health.location` (extended) | bed state (free, occupied, cleaning, closed), current stay |
| `om.health.encounter` (extended) | admitted on, expected discharge, discharged on, way of discharge, discharge summary |

## Screens

- Bed board: wards, rooms and beds with their colour, usable on a tablet
- Wizards *Admit*, *Move*, *Discharge*

## What each role sees

- Nurse: the wards they work in
- Admission desk: names and beds, no clinical data

## In the first version

- One admission is one visit, each bed is a line of its stay
- A bed holds one patient: the database refuses two
- Discharge summary, signed

## Left out

- No automatic choice of a bed

## How it fits with the rest

- Charges per night through `om_health_account`, when it is installed

## It is done when

- Two users cannot give the same bed at the same time
- The nights are counted right over midnight and over a change of hour
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- How do you count a night?
