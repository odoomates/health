# Plan of om_health_record

The clinical entries of a visit. The heart of the suite for doctors and nurses, and the base of most other apps.

| | |
|---|---|
| Issue, and who builds it | [#11](https://github.com/odoomates/medical/issues/11) |
| Depends on | `om_health_code` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Practitioner: writes notes, diagnoses, signs
- Nurse: measurements, allergies

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.entry.mixin` (abstract) | patient, visit, author, state (draft, signed, replaced), signed on, signed by, replaces, replaced by, reason of the correction |
| `om.health.condition` | code or text, status (active, resolved), since, until |
| `om.health.allergy` | substance, reaction, severity, status |
| `om.health.observation` | code, value (number, text or choice), unit, time, method. Used by vital signs and by the laboratory |
| `om.health.note` | template, body |
| `om.health.note.template` | name, specialty, body |

## Screens

- Pages on the visit: Vital Signs, Notes, Diagnoses
- Pages on the patient: Conditions, Allergies, History
- Allergies shown at the top of every visit

## What each role sees

- Nurse and practitioner, for the patients in their care
- Reception, billing and the health manager: nothing

## In the first version

- A signed entry cannot be edited or deleted, also not by code that writes on it
- *Correct* makes a new version, the old one stays readable
- Vital signs in one line: temperature, pulse, blood pressure, oxygen, weight, height

## Left out

- No alerts, no scores, no interpretation of a value
- No electronic certificate on the signature in the first version

## How it fits with the rest

- Other apps inherit `om.health.entry.mixin` to get the signature and the correction
- Every model uses `om.health.audit.mixin` of `om_health`

## It is done when

- Tests prove that a signed entry resists write, unlink and a changed line
- Correcting twice keeps the three versions in order
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- Who may sign for whom (a resident, a student)?
