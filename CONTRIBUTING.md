# How to contribute

## Ways to help

- **Health professionals:** tell us how the work is done, try a module with demo
  data, review a flow. Open an issue and write in plain words.
- **Developers:** take an issue, or propose a module.
- **Testers and translators:** try a module, report what is unclear, translate it.

**Never put real patient data in an issue, a screenshot or a test.**

## Build a module, step by step

1. **Claim it.** Comment "I take this" on the issue of the app. The first one gets it:
   we assign the issue and change its label to *taken*. One person, or one team, per app.
   Please do not start before you are assigned. No issue for your app? Open one first.
2. **Read `PLAN.md`** in the folder of the app. Write in the issue what you would change
   or leave out. A new app has no plan yet: use the template below.
3. **Agree.** We answer with questions or a go. Nobody should write code for a
   week to learn that the design does not fit.
4. **Send a small first pull request**, marked as draft: models, access rights and
   one test. We review early and help you with the rest.
   The folder of the app is already there. Set `installable` to `True` in its manifest
   with the first version that works, and write the stage in its README.
5. **Complete it**: screens, demo data, README, tests.

Stuck? Say so in the pull request. We can suggest the code, write a test with you
or split the task. No news for 30 days: we ask, and then free the issue. Your
work keeps your name on it.

### Design template

    Module:
    Who uses it, and for what:
    Models and main fields:
    What it adds to the visit:
    What each role sees:
    What is left out of the first version:
    Who will test it:

## Building with AI

Fine, and the tools find our rules in [AGENTS.md](AGENTS.md). You stay the author: you read
the code, you tried it, and you can explain it in the review. A pull request that nobody
tried goes back to draft.

## Rules

- One module per pull request. Odoo coding guidelines.
- Do not change the core for your module. If something is missing there, open an issue.
- The core holds nothing specific to a country or a specialty.
- Every module has access rights for each role, and tests that prove them.
- A signed clinical entry is never changed or deleted.
- No diagnosis, dosage or treatment advice.
- Do not add code lists or drug databases unless their license allows it. Give the source.
- Only send code you may publish under LGPL-3. You keep the copyright of your work.

## What we check in a review

1. Does it do what the design says?
2. Can a role see something it should not?
3. Are the figures right: charges, quantities, times in the right time zone?
4. Does it install, upgrade and uninstall cleanly?
5. Does it stay usable on a phone?
6. Tests: do they fail when the feature is broken?

We explain every remark and propose a fix where we can.

## Credit

You are the author of your module in its manifest and README. After two merged
modules you can become the maintainer of an area and review the work of others.
