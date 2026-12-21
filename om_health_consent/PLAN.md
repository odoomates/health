# Plan of om_health_consent

The patient reads and signs a form: treatment, use of data, photos. The practice can show it later.

| | |
|---|---|
| Issue, and who builds it | [#15](https://github.com/odoomates/medical/issues/15) |
| Depends on | `om_health` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Reception: gives the tablet
- Patient or guardian: signs
- Practitioner: checks before a treatment

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.consent.template` | name, version, body (translated), required for, valid for (months) |
| `om.health.consent` | patient, visit, template, text as signed, signed by, relation, signature, date, withdrawn on |

## Screens

- Page *Consents* on the patient
- Signing screen, full page, large text
- PDF of the signed form

## What each role sees

- Reception: sees and collects
- Care roles: read

## In the first version

- The text is copied when it is signed: a new version does not change it
- A guardian signs for a minor
- Withdrawal, with its date

## Left out

- No qualified electronic signature

## How it fits with the rest

- Other apps ask `patient._has_consent(template)`

## It is done when

- The PDF still shows the signed text after the template changed
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- From which age does a minor sign in your country?
