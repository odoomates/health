# Plan of om_health_hr

A practitioner who is also an employee is kept in one place.

| | |
|---|---|
| Issue, and who builds it | [#21](https://github.com/odoomates/medical/issues/21) |
| Depends on | `om_health`, `hr` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Health manager

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.practitioner` (extended) | employee, time off today |

## Screens

- Field *Employee* on the practitioner
- A mark on the practitioners who are on time off

## What each role sees

- Health manager only. Nothing of the private data of the employee is shown

## In the first version

- Found by the user when there is one

## Left out

- No copy of working hours

## How it fits with the rest

- Installs itself with `hr`

## It is done when

- A health manager without HR rights can use the form
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly
