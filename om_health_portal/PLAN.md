# Plan of om_health_portal

Patients see their visits, shared documents and invoices on their own page.

| | |
|---|---|
| Issue, and who builds it | [#16](https://github.com/odoomates/medical/issues/16) |
| Depends on | `om_health`, `portal` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Patient or guardian

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.document.share` | patient, attachment, shared by, date |

## Screens

- Pages *My Visits* and *My Documents* in the portal
- Button *Share with the Patient* on a document
- Button *Give Access* on the patient

## What each role sees

- A patient sees only their own file, a guardian also the one of the child

## In the first version

- Nothing is visible until somebody of the practice shares it
- Access needs an identity check: the invitation goes to the email on the file, sent by the reception

## Left out

- No free access to notes and results: they are shared one by one
- No chat

## How it fits with the rest

- What a patient opens is logged too
- Never use `sudo()` on a record whose id comes from the URL without checking the patient

## It is done when

- Tests try to open the file of another patient by changing the number in the address
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- When does a guardian lose the access to the file of a child?
