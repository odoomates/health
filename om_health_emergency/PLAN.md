# Plan of om_health_emergency

Register fast, sort by urgency, follow the waiting room.

| | |
|---|---|
| Issue, and who builds it | [#28](https://github.com/odoomates/medical/issues/28) |
| Depends on | `om_health_record` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Triage nurse
- Emergency doctor
- Reception

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.triage.scale` | name, levels with colour and target time |
| `om.health.encounter` (extended) | arrival by, triage level, triage at, triage by, complaint |

## Screens

- Board: most urgent first, then the longest wait, with the target time
- Registration in one screen, also without a name

## What each role sees

- Emergency staff: all the open emergency visits of their place

## In the first version

- The level is chosen by the nurse
- Triage can be done again, each one stays
- Unknown patient, identified later

## Left out

- The software never proposes a level

## How it fits with the rest

- Uses `is_unidentified` and the merge of files of `om_health`

## It is done when

- The board is right after a patient moves to a ward
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- Which triage scale is used in your country? Is it free to use?
