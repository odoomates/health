# Plan

Draft 1, 2026-12-17. Everything here is open to discussion until phase 1 starts.

## Goals

1. A small clinic installs a few modules and works the same day.
2. A hospital adds wards, laboratory, pharmacy and the rest on the same records.
3. Any country can add its identifiers, claims and forms without touching the core.
4. Nothing is built twice: Odoo does invoicing, stock, purchases, HR and the website.

Not a goal: diagnosis, dosage advice, drug interaction alerts, or control of
medical devices. These need certification and are out of scope.

## Modules

Every module starts with `om_health`. One module does one thing. A module that
joins two others is a bridge and installs itself.

### Core: maintained by Odoo Mates

| Module | What it does | Depends on |
|---|---|---|
| `om_health` | Patient, practitioner, facility and places, visit, roles, log of who opened a file | `mail` |
| `om_health_code` | Code lists (diagnoses, procedures, tests) and their import; no licensed list inside | `om_health` |
| `om_health_record` | Conditions, allergies, measurements, notes, signature and correction | `om_health_code` |

### Clinic: Odoo Mates first, then everyone

| Module | What it does | Depends on |
|---|---|---|
| `om_health_appointment` | Bookings become visits, waiting list, check-in | `om_health`, `om_appointment` |
| `om_health_prescription` | Medicines, printed prescription | `om_health_record`, `product` |
| `om_health_account` | Charges of a visit, invoice to the patient | `om_health`, `account` |
| `om_health_hr` | Links practitioners to employees; bridge | `om_health`, `hr` |
| `om_health_consent` | Consent forms and their signature | `om_health` |
| `om_health_portal` | The patient sees their visits, documents and invoices | `om_health`, `portal` |

### Hospital: one owner per module

| Module | What it does | Depends on |
|---|---|---|
| `om_health_inpatient` | Admission, bed, transfer, discharge | `om_health_record` |
| `om_health_nursing` | Nursing rounds, planned care, medicine given | `om_health_inpatient`, `om_health_prescription` |
| `om_health_lab` | Test request, sample, result, validation, report | `om_health_record` |
| `om_health_imaging` | Imaging request, report, link to the image system | `om_health_record` |
| `om_health_pharmacy` | Dispensing from stock, lots and expiry dates | `om_health_prescription`, `stock` |
| `om_health_surgery` | Operating room planning, team, checklist, report | `om_health_record` |
| `om_health_emergency` | Arrival, triage level, waiting board | `om_health_record` |
| `om_health_insurance` | Insurer, cover, approval, share of the patient and of the insurer | `om_health_account` |

### Specialties

`om_health_dental`, `om_health_eye`, `om_health_maternity`, `om_health_physio`,
`om_health_vaccination`... Each adds its own form to a visit. It never changes
the form of another specialty.

### Countries

`om_health_<country code>`: the identifiers and legal forms of a country.
`om_health_<country code>_<service>`: a claim or e-prescription service.

A contributor who works in that country, or has a user there, owns the module.
We do not accept a country module that nobody can test against the real rules.

### Who installs what

| | Solo doctor | Clinic | Hospital |
|---|---|---|---|
| Core | yes | yes | yes |
| Prescription, invoicing | yes | yes | yes |
| Appointments, consent, portal | optional | yes | yes |
| Insurance | optional | optional | yes |
| Laboratory, pharmacy | no | optional | yes |
| Inpatient, nursing, emergency, surgery, imaging | no | no | as needed |

## Data model of the core

This is the part that is hard to change later. Names follow the ideas of HL7
FHIR, so an exchange module can be written later. The core does not implement
FHIR itself.

### Patient: `om.health.patient`

- Linked to one contact (`res.partner`) that holds name, address, phone and email.
- Holds birth date (with "estimated"), sex recorded at birth, gender identity
  (optional), blood group, language, guardian, emergency contact, date of death.
- Own medical record number from a sequence.
- **Identifiers are lines** (type, value, country, expiry), not fields: national
  ID, insurance card, passport. A country adds types, not columns.
- Nothing on the contact tells that the person is a patient. A salesperson who
  opens the contact must not learn it.
- An unknown patient can be registered and identified later. Duplicates can be
  merged, and the merge is logged.

### Practitioner: `om.health.practitioner`

- Linked to a contact, and to a user when they log in. Not to an employee:
  visiting doctors exist. The bridge `om_health_hr` links the two.
- Specialties, license number and its expiry date.

### Place: `om.health.location`

- A tree: facility, building, ward, room, bed. A clinic has one facility and
  maybe two rooms, and never sees the rest.

### Visit: `om.health.encounter`

The centre of everything. Every clinical record and every charge belongs to a visit.

- Kind: outpatient, emergency, inpatient, home, remote.
- State: planned, arrived, in progress, finished, cancelled.
- Patient, main practitioner, care team, place, company, start and end.
- An admission is one visit. Moving from bed to bed adds a line, not a visit.

### Clinical entries (in `om_health_record`)

| Model | Example |
|---|---|
| `om.health.condition` | a diagnosis, active or resolved |
| `om.health.allergy` | substance, reaction, severity |
| `om.health.observation` | one measurement: code, value, unit, time. Used by vital signs and by the laboratory |
| `om.health.note` | the text of the practitioner, from a template |

**A signed entry is never edited or deleted.** A correction makes a new version,
with the author, the time and the reason. The old one stays readable.

### Charge: `om.health.charge` (in `om_health_account`)

- Visit, product, quantity, price, and who pays.
- Invoices are made from charges. Clinical modules create charges, never invoices.
- The invoice shows no diagnosis unless a country requires it.

## Privacy

Part of the first version, not added later.

| Role | Can see |
|---|---|
| Reception | identity, contact details, appointments; no clinical entry |
| Nurse | the visits of their place and care team |
| Practitioner | their patients and the visits of their care team |
| Billing | charges and insurance; no clinical entry |
| Health manager | settings and the access log; no clinical entry by default |

- **Log:** who opened which file, when. Users cannot change or delete it.
- **Emergency access:** a practitioner can open any file after typing a reason.
  The health manager is told.
- Emails and phone messages never hold clinical details, only a link.
- Every module has a test for each role: what it sees, and what it does not.
- An Odoo administrator can technically reach the database. We say so clearly
  and do not promise otherwise.

## Stages of a module

| Stage | Means | May hold real patients |
|---|---|---|
| Alpha | it installs and its tests pass | no, demo data only |
| Beta | a real practice has tried it, the upgrade from the last version works | at the practice's own decision, never for urgent care |
| Stable | a health professional reviewed the flow, two practices use it, the upgrade is tested | yes |

The stage is written in the README and in the summary of the module. Data
models may change in alpha. From beta on, every change comes with a migration.

## Order of work

| Phase | Content | Done when |
|---|---|---|
| 0. Agree | this plan, the first technical checks, a look at similar projects | two health professionals have read the data model and their remarks are answered |
| 1. Core | `om_health`, `om_health_code`, `om_health_record` | every role has its tests; the access log works |
| 2. Clinic | appointment, prescription, invoicing | book, check in, visit, prescribe, invoice, pay: in one go, on a phone and a computer |
| 3. Open | announce, open the issues, first contributors | three modules are merged that Odoo Mates did not write |
| 4. Hospital | inpatient, laboratory, pharmacy, insurance | an admission runs from arrival to the paid invoice |
| 5. Wider | specialties, countries, exchange of data | as contributors come |

We do not open phase 4 before a real clinic has used phase 2.

If nobody comes in phase 3, the clinic modules are still a useful product, and
the hospital part waits. That is why the clinic comes first.

## To decide

1. First practice to try it, and its country.
2. Languages of the first version.
3. Is sex recorded at birth needed in every country, and with which values?
4. How long records are kept: a setting per company, with which default?
5. Which similar projects to learn from, GNU Health and the medical modules of
   OCA first. We read them for ideas. Code is only reused when the license allows it.
