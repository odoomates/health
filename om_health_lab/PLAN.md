# Plan of om_health_lab

From the request of a test to the report.

| | |
|---|---|
| Issue, and who builds it | [#24](https://github.com/odoomates/medical/issues/24) |
| Depends on | `om_health_record` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Practitioner: requests
- Laboratory: samples, results
- Biologist: validates

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.lab.test` | name, code, unit, sample type, panel of tests, normal ranges by sex and age |
| `om.health.lab.request` | visit, practitioner, tests, priority, state |
| `om.health.lab.sample` | request, type, barcode, taken at, taken by, state, reason of a rejection |

## Screens

- Requests by state
- Results entry: one line per test, with the keyboard only
- Report as a PDF

## What each role sees

- Laboratory role (new): the requests, not the rest of the file
- Practitioner: results once validated

## In the first version

- Results are observations of `om_health_record`
- Sample labels with a barcode
- A value outside the range is marked, nothing more

## Left out

- No connection to the machines in the first version
- No interpretation of the result

## How it fits with the rest

- The range used is stored with the result: changing it later changes no report

## It is done when

- A result is not visible to the practitioner before its validation
- The range of a child of 2 months is the right one
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- Who validates, and who may see a result before?
