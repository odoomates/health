# Plan of om_health_appointment

A booking, online or by phone, becomes a visit. The reception sees who is here and who waits.

| | |
|---|---|
| Issue, and who builds it | [#12](https://github.com/odoomates/medical/issues/12) |
| Depends on | `om_health`, `om_appointment` |
| Stage | planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Patient: books
- Reception: checks in, follows the waiting room
- Practitioner: calls the next patient

## Models and main fields

| Model | Fields |
|---|---|
| `om.appointment.type` (extended) | is a health appointment, kind of visit, place |
| `om.appointment.booking` (extended) | visit, patient |
| `om.health.encounter` (extended) | booking, waiting since |

## Screens

- Waiting room: one column per practitioner, oldest arrival first, usable on a tablet
- Button *Check In* on the booking

## What each role sees

- Reception: all bookings of the day
- Practitioner: their own

## In the first version

- A confirmed booking makes a planned visit; moved or cancelled, the visit follows
- The online booking never says whether a person is already a patient
- No-show

## Left out

- No medical question on the public page
- No screen for the waiting room with names

## How it fits with the rest

- Needs `om_appointment`, from https://github.com/odoomates/odooapps

## It is done when

- Book, move, cancel and check in: the visit is right after each step
- Two bookings with the same email make one patient only after the reception confirms it
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- How does your reception find out that a caller is already a patient?
