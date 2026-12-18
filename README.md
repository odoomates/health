# 🏥 Odoo Mates Health

**One open source health suite for Odoo: from a one-doctor clinic to a hospital
with wards. Planned in the open, built together.**

[![Free apps](https://img.shields.io/github/issues/odoomates/health/free%20to%20take?label=apps%20free%20to%20take&color=2ea44f)](https://github.com/odoomates/health/issues?q=is%3Aopen+label%3A%22free+to+take%22)
[![Taken](https://img.shields.io/github/issues/odoomates/health/taken?label=being%20built&color=d93f0b)](https://github.com/odoomates/health/issues?q=is%3Aopen+label%3Ataken)
![Odoo 20.0](https://img.shields.io/badge/Odoo-20.0%20Community-714B67)
![License LGPL-3](https://img.shields.io/badge/license-LGPL--3-blue)

> 🚧 **We are at the planning stage.** There is no app to install yet. The best
> moment to join: what you say now shapes the design.

## The idea

A clinic needs five apps. A hospital needs twenty. A dentist in Dubai and a
hospital in Kenya need different forms, but the same patient, the same visit
and the same invoice. So we build small apps on one shared base, and everybody
installs only what they need.

```mermaid
flowchart LR
    A[📅 Book] --> B[🛎️ Check in] --> C[🩺 Visit]
    C --> D[💊 Prescription]
    C --> E[🔬 Laboratory]
    C --> F[🛏️ Admission]
    D --> G[🧾 Invoice]
    E --> G
    F --> G
```

## The apps

**The number on the right is the issue of the app. Its assignee is the one building it.**
Nobody assigned? It is yours if you want it.

Each app already has its folder here: the right name, the dependencies and a
**`PLAN.md`** that tells what to build: users, models, screens, roles and when it is done.
Start there.

### 🧱 Core, built by Odoo Mates

| App | What it does | Who builds it |
|---|---|---|
| [`om_health`](om_health) | Patient, practitioner, places, visit, roles, log of who opened a file | [#9](https://github.com/odoomates/health/issues/9) |
| [`om_health_code`](om_health_code) | Lists of diagnoses, procedures and tests | [#10](https://github.com/odoomates/health/issues/10) |
| [`om_health_record`](om_health_record) | Conditions, allergies, measurements, signed notes | [#11](https://github.com/odoomates/health/issues/11) |

### 🩺 Clinic

| App | What it does | Who builds it |
|---|---|---|
| [`om_health_appointment`](om_health_appointment) | Bookings, check-in, waiting list | [#12](https://github.com/odoomates/health/issues/12) |
| [`om_health_prescription`](om_health_prescription) | Medicines and printed prescription | [#13](https://github.com/odoomates/health/issues/13) |
| [`om_health_account`](om_health_account) | Charges and invoice of a visit | [#14](https://github.com/odoomates/health/issues/14) |
| [`om_health_consent`](om_health_consent) | Consent forms and signature | [#15](https://github.com/odoomates/health/issues/15) |
| [`om_health_portal`](om_health_portal) | The patient sees visits and invoices | [#16](https://github.com/odoomates/health/issues/16) |
| [`om_health_hr`](om_health_hr) | Links practitioners to employees | [#21](https://github.com/odoomates/health/issues/21) |

### 🏥 Hospital

| App | What it does | Who builds it |
|---|---|---|
| [`om_health_inpatient`](om_health_inpatient) | Admission, bed, transfer, discharge | [#22](https://github.com/odoomates/health/issues/22) |
| [`om_health_nursing`](om_health_nursing) | Rounds, planned care, medicine given | [#23](https://github.com/odoomates/health/issues/23) |
| [`om_health_lab`](om_health_lab) | Test request, sample, result, report | [#24](https://github.com/odoomates/health/issues/24) |
| [`om_health_imaging`](om_health_imaging) | Imaging request and report | [#25](https://github.com/odoomates/health/issues/25) |
| [`om_health_pharmacy`](om_health_pharmacy) | Dispensing from stock, lots, expiry dates | [#26](https://github.com/odoomates/health/issues/26) |
| [`om_health_surgery`](om_health_surgery) | Operating room planning and report | [#27](https://github.com/odoomates/health/issues/27) |
| [`om_health_emergency`](om_health_emergency) | Arrival, triage, waiting board | [#28](https://github.com/odoomates/health/issues/28) |
| [`om_health_insurance`](om_health_insurance) | Cover, approval, patient and insurer shares | [#29](https://github.com/odoomates/health/issues/29) |

### 🦷 Specialties

| App | What it does | Who builds it |
|---|---|---|
| [`om_health_dental`](om_health_dental) | Tooth chart and treatment plan | [#30](https://github.com/odoomates/health/issues/30) |
| [`om_health_eye`](om_health_eye) | Eye exam and glasses prescription | [#31](https://github.com/odoomates/health/issues/31) |
| [`om_health_maternity`](om_health_maternity) | Pregnancy follow-up and birth | [#32](https://github.com/odoomates/health/issues/32) |
| [`om_health_physio`](om_health_physio) | Sessions of a treatment | [#33](https://github.com/odoomates/health/issues/33) |
| [`om_health_vaccination`](om_health_vaccination) | Vaccines, doses, next dates, card | [#18](https://github.com/odoomates/health/issues/18) |

### 🌍 Your country

`om_health_<country>` for patient identifiers and legal forms, such as
`om_health_in` or `om_health_ae`. [Start yours](https://github.com/odoomates/health/issues/new?template=country.yml).

**Something missing?** [Propose an app](https://github.com/odoomates/health/issues/new?template=app.yml).

## ✋ Want to build one? Tell us first

So that two people never build the same app:

1. **Pick** an app that is [free to take](https://github.com/odoomates/health/issues?q=is%3Aopen+label%3A%22free+to+take%22).
2. **Comment "I take this"** on its issue. The first one to comment gets it.
3. **We assign it to you**, and the label changes to *taken*.
4. **Share your design** there, half a page, and then a small first pull request.

Already taken? Say hello in the issue: you can share the work, test it or review
it. No time any more? Just say so, and it is free again. No hard feelings.

You do not work alone: we help with the design, review the code early and test it
with you. The details are in the [contribution guide](CONTRIBUTING.md).

## 🤖 Building with AI? Welcome

Vibe coding is fine here. Open the repository in Claude Code, Codex, Cursor or the tool
you like: it finds our rules in [`AGENTS.md`](AGENTS.md). Then, for the app you took:

> Read AGENTS.md and om_health_vaccination/PLAN.md. Tell me what is unclear, then build
> the models and the access rights with their tests. No screens yet.

1. **Take the app first**, like everybody else.
2. **Small steps.** Models and access rights, then screens, then the printout.
3. **Try it yourself**, with the demo data and as a reception user too.
4. **You answer for the code.** In the review we ask you, not your tool. Say in the pull
   request what you tried and what you did not.

For better Odoo 20 code, add our free
[Odoo development skill](https://github.com/odoomates/odoo-development-skills) to your tool.

Never paste real patient data into an AI tool.

## 🧪 Try it in your browser

Every branch and pull request runs in a [GitHub Codespace](https://docs.github.com/codespaces), with nothing to install:
Odoo 20 starts with the modules of that branch installed, on a new database with demo data.

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/odoomates/health?quickstart=1)

On a pull request: **Code**, then **Codespaces**, then **Create codespace**. Odoo opens on port 8069, sign in with
`admin` / `admin`. The codespace uses the free hours of your GitHub account and stops by itself when unused.

## 💬 Not a developer? We need you even more

Doctors, nurses, pharmacists, receptionists and clinic managers know what
developers do not:

- [Describe a normal day at your clinic](https://github.com/odoomates/health/issues/1)
- [Who must never see what?](https://github.com/odoomates/health/issues/2)
- [What is on a prescription in your country?](https://github.com/odoomates/health/issues/3)
- [Identifiers and legal forms of your country](https://github.com/odoomates/health/issues/4)

## 🗺️ The road

| | Step | State |
|---|---|---|
| 0 | Agree on the plan | **now** |
| 1 | Core | next |
| 2 | Clinic: book, visit, prescribe, invoice | |
| 3 | Community apps join | |
| 4 | Hospital | |
| 5 | Specialties and countries, as people come | |

Read [the whole plan](docs/PLAN.md): the data model, the privacy rules, and when an
app moves from alpha to beta to stable.

## ⚠️ Good to know

- It keeps records and runs the administration. It is **not a medical device**: no
  diagnosis, no dosage, no treatment advice.
- Every app says its own stage. **Never use real patient data in an alpha app.**
- Whoever installs it is responsible for the health and privacy laws of their country.

Made with ❤️ by [Odoo Mates](https://github.com/odoomates) and everyone who joins. ⭐ Star the project to follow it.
