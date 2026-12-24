=======================
Health Record Retention
=======================

How long a patient file is kept, and the list of files whose period has ended.

**Stage: alpha.** The fields can still change, and no upgrade is promised yet. Try it with the
demo data, not with real patients.

This app is the core part, for every country, and holds no value of any law. The values of a
country (for example how many years an inpatient file is kept) come with the app of that country.

Set it up
=========

1. Install the app. A health manager then sees *Health > Configuration > Retention Rules*.
2. *Retention Rules*: add a rule with a name, what it counts from, and for how long. When several
   rules fit one file, the longest period counts.
3. *Health > Configuration > Settings*: the age of an adult (18 by default), for the rules that
   count from the day a patient becomes an adult.

Use it
======

* A rule counts either from the **last visit** (each new visit with any practitioner of the same
  company extends the period) or from the **day the patient becomes an adult**.
* Once a day the app lists the files whose period has ended in *Health > Privacy > Files to
  Review*. Only health managers see the list.
* A file with no date to count from is not listed. It is also not listed when one of the rules
  that apply to it has no date, because that rule could still keep it.

Good to know
============

* Nothing is deleted, archived or anonymised by this app: it only lists. A health manager
  decides, in a later version.
* A file shared by all the companies follows the rules of every company.
* This app gives no medical advice. Whoever installs it answers for the laws of their country.

For developers
==============

See PLAN.md in this folder, and the issue https://github.com/odoomates/medical/issues/45.
