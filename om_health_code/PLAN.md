# Plan of om_health_code

Lists of codes that other apps pick from: diagnoses, procedures, tests, and their import. Each practice loads the lists it has the right to use.

| | |
|---|---|
| Issue, and who builds it | [#10](https://github.com/odoomates/medical/issues/10) |
| Depends on | `om_health` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Health manager: imports and updates a list
- Practitioner: finds a code by its number or its words

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.code.system` | name, version, kind (diagnosis, procedure, observation, other), country, license note, active |
| `om.health.code` | system, code, name (translated), parent, active. Unique on system and code |

## Screens

- Configuration > Code Systems, with the number of codes
- Configuration > Codes, searched by code and name
- Import wizard: CSV file, columns for code, name, parent; a second import updates the names and archives what is gone

## What each role sees

- All health roles read
- Health manager changes

## In the first version

- Import of 50,000 lines without a timeout
- A search that finds `E11` and `diabetes type 2`
- A list of 20 invented codes as demo data

## Left out

- No licensed list in the module, and no link to download one without its license note
- No mapping between two systems

## How it fits with the rest

- A code in use is archived, never deleted

## It is done when

- Importing the same file twice changes nothing
- An archived code still shows on old records
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- Which lists are free to use in your country?
