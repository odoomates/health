# Instructions for AI coding agents

You are helping a contributor of Odoo Mates Health, a suite of health apps for
**Odoo 20.0 Community**. People's health data will be in these apps: correct and
simple beats fast and clever.

## Before you write code

1. Read `PLAN.md` in the folder of the app, then `docs/PLAN.md` for the whole suite
   and `om_health/PLAN.md` for what the base gives you.
2. Ask the contributor whether the issue of the app is assigned to them. If not, stop:
   they claim it first, see `CONTRIBUTING.md`.
3. Read how Odoo Community 20.0 does the same thing. Do not write from memory: a lot
   changed in this version. Access rights, for example, are in `security/ir.access.csv`.
4. Something in the plan is unclear? Ask. Do not invent a medical rule.

For general Odoo knowledge, install the skill
<https://github.com/odoomates/odoo-development-skills>. It is not copied here, so that
there is one version to keep right.

## Rules that are never broken

- Change only the folder of the app. Something missing in `om_health`? Tell the
  contributor to open an issue.
- No diagnosis, dosage, score or treatment advice, also not as a default or a hint.
- No code list, drug database or form unless its license allows it. Name the source.
- Never read, copy or port Odoo Enterprise code, or code of an app whose license does not
  allow LGPL-3.
- No real patient data, anywhere. Demo names end with `(demo)`.
- No clinical data in a log line, an error message, an email or a field without `groups`.
- Every model that belongs to a patient inherits `om.health.audit.mixin` and has access
  rows for each role and for the companies.
- `sudo()` only with a comment that says why it is safe.
- A signed entry is never changed or deleted. It is corrected by a new one.

## How we write

- Modules are `om_health_<name>`, models `om.health.<name>`.
- Small methods, clear names, comments that say why and not what.
- Every text a user sees can be translated. Plain words: *visit*, not *encounter*.
- Screens that work on a phone.

## Before you say it is done

Run it, do not assume it:

```sh
odoo-bin -d test_health --addons-path=<odoo>/addons,<this repository> \
    -i <module> --with-demo --test-tags /<module> --stop-after-init
```

- [ ] Installs without a warning, and upgrades with `-u <module>`
- [ ] For each role, a test of what it sees **and of what it must not see**
- [ ] Each test fails when you take the feature away
- [ ] You opened the screens, also as a reception user
- [ ] `PLAN.md` and `README.rst` say what the app does now, not what it will do

Tell the contributor plainly what you did not test. They must be able to explain each
line in the review.
