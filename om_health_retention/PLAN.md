# Plan of om_health_retention

How long a patient file is kept, and the list of files whose period has ended. Core: for every country, with no value of any law in it.

| | |
|---|---|
| Issue, and who builds it | [#45](https://github.com/odoomates/medical/issues/45) |
| Depends on | `om_health` |
| Stage | alpha, first version |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Health manager: sets the rules, reads the list of files to review
- Nobody else sees the rules or the list

## Models and main fields

| Model | Fields |
|---|---|
| `om.health.retention.rule` | name, kind of record, count from (last visit, day of becoming an adult), keep for (amount, unit), company, active |
| `om.health.retention.review` | patient, rule that keeps the file the longest, end of the period. One line per file |
| `om.health.patient` (extended) | last visit date: end of the latest finished visit, with any practitioner of the same company |
| `res.company` (extended) | age of an adult, 18 by default |

## Rules of the maintainers (issue #45)

- Several rules for the same record: the longest period wins.
- A minor: a rule can count from the day the patient becomes an adult. The age is a setting.
- No date to count from: the file is not listed. Here this also holds when one of the rules that apply has no date, so a file is never listed before a rule that still applies would let it go.
- The record belongs to the patient at the hospital: a visit with any practitioner of the same company extends the period.
- A file shared by all the companies (no company on it) follows the rules of every company.

## Screens

- *Health > Configuration > Retention Rules*, *Settings* (age of an adult)
- *Health > Privacy > Files to Review* (read only)

## What each role sees

- Health manager: the rules (all rights) and the list (read only)
- Every other role: nothing. The last visit date is for the care roles and the manager

## In the first version

- The rule, the last visit date and the list. A daily scheduled action keeps the list in line with the rules; a new visit takes a file off it
- Opening a line of the list is written in the access log

## Left out, for the next versions

- Counting from the start of treatment or the end of a care episode (needs the admission and the discharge)
- Legal hold, and the decision of the manager: archive or anonymise
- The check for erasure requests (#41)
- Rules for the records of other apps (`om_health_record`)
- The values of a country: in its own app (`om_health_in` for India, see #2)

## It is done when

- Tests prove the rule, the longest period, the last visit, the list and what each role sees
- It installs, upgrades and uninstalls cleanly
- Nothing is deleted by the scheduled action
