# Plan of om_health

The base of the suite: who the patient is, who cares for them, where, when, and
who opened the file. Every other app is built on it.

| | |
|---|---|
| Issue, and who builds it | [#9](https://github.com/odoomates/medical/issues/9) |
| Depends on | `mail` |
| Stage | being built |

## Models

| Model | What it is |
|---|---|
| `om.health.patient` | The file of a patient. Name and address are on the contact, which never tells that this person is a patient |
| `om.health.identifier`, `om.health.identifier.type` | National number, passport, insurance card. A country adds types, not fields |
| `om.health.patient.contact` | Guardians and emergency contacts |
| `om.health.practitioner`, `om.health.specialty` | Who gives care, with the license and its expiry |
| `om.health.location` | Facility, building, ward, room, bed |
| `om.health.encounter` | A visit: planned, arrived, in progress, finished or cancelled |
| `om.health.access.log` | Who opened, exported or printed which file. Nobody can change it |
| `om.health.emergency.access` | A file opened in an emergency, for some hours, with a reason |

## What each role sees

| Role | Who the patients are | Visits | Clinical data |
|---|---|---|---|
| Reception | all | all | no |
| Nurse | those in their care | those in their care | yes |
| Practitioner | those in their care | those in their care | yes |
| Billing | all, read only | all, read only | no |
| Health manager | all | all, read only | no |

*In their care*: they made the file, they are the usual practitioner, they are on
a visit, the patient is in one of their places now (nurses), or an emergency
access is running. A small practice can choose that everybody sees all patients.

## What your app uses

| You want | Use |
|---|---|
| To belong to a visit | a many2one to `om.health.encounter`, and one to `om.health.patient` |
| Each opening to be logged | inherit `om.health.audit.mixin`. The patient is found in `patient_id`; otherwise override `_health_get_patient()` |
| Show only the patients in care | an access row for `om_health.group_health_clinical` with `[('patient_id', 'any', [('in_my_care', '=', True)])]` |
| Hide a clinical field from the reception | `groups='om_health.group_health_clinical'` on the field |
| More people to have a patient in care | extend `_get_my_visit_domain()` of the visit |
| A field in a list without a line in the log | `_health_identity_fields`, only for what says who the patient is |

When two files are merged, every many2one to `om.health.patient` follows by itself.

## Left out

- Diagnoses, notes, measurements: `om_health_record`
- Bookings: `om_health_appointment`. Beds and stays: `om_health_inpatient`
- Grouped figures (pivot, graph) are not written in the log
