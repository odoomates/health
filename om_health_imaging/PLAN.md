# Plan of om_health_imaging

Requests of X-ray, scan or ultrasound, their planning and the report.

| | |
|---|---|
| Issue, and who builds it | [#25](https://github.com/odoomates/medical/issues/25) |
| Depends on | `om_health_record` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Practitioner: requests
- Technician: does the exam
- Radiologist: reports

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.imaging.exam` | name, modality, body part, duration, preparation |
| `om.health.imaging.request` | visit, exam, question of the practitioner, planned at, room, state, link to the images |
| `om.health.imaging.report` | request, text, conclusion, signature |

## Screens

- Planning by room
- Report with templates

## What each role sees

- Imaging role (new): the requests, not the rest of the file

## In the first version

- A link opens the images in the image system
- The preparation is printed for the patient

## Left out

- The images are not stored in Odoo
- No viewer

## How it fits with the rest

- Signature from `om.health.entry.mixin`

## It is done when

- A room is not planned twice at the same time
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- Which image system do you use, and how does it open an exam by a link?
