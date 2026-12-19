======
Health
======

The base of the Odoo Mates health suite: patients, practitioners, places, visits, roles and
the log of who opened a file.

**Stage: alpha.** The fields can still change, and no upgrade is promised yet. Try it with the
demo data, not with real patients.

Set it up
=========

1. *Settings > Users*: give each user a role. *Front Desk*, *Care*, *Health Billing* and *Health
   Administration* are separate: in a small practice one person can have them all.
2. *Health > Configuration > Places*: the facility and its rooms; wards and beds in a hospital.
3. *Health > Configuration > Practitioners*: the people who give care, with their login. It is how
   they find their patients. Nurses also need the places where they work.
4. *Health > Configuration > Settings*: do practitioners see only their patients, or all of them?

Use it
======

* *Patients*: one file per person, with a record number. Somebody arrived without a name? Tick *Not
  Identified*, and merge the file into the right one later.
* *Visits*: plan, *Patient Arrived*, *Start*, *Finish*.
* *Emergency Access*: a practitioner opens the file of a patient who is not theirs, for some hours
  and with a reason. The health managers are told.
* *Privacy > Access Log*: who opened, exported or printed which file. Nobody can change it.

Good to know
============

* A patient file is never deleted: it is archived, or merged.
* Two contacts that both have a patient file cannot be merged from the contacts. Merge the files.
* Grouped figures (pivot, graph) are not written in the access log.
* This app gives no medical advice. Whoever installs it answers for the laws of their country.

For developers
==============

PLAN.md, in this folder, tells what the other apps can use.
