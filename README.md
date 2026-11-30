# Stakeholder Communication Plan: Demand Forecasting Rollout

A 12-week stakeholder engagement plan for introducing a demand forecasting model at a Coimbatore textile manufacturer, where early signs show resistance from production planners who fear losing control.

> **Basis:** the case pack and interview notes referred to in the brief were not supplied. Stakeholder ratings, concerns and conflicts are therefore stated assumptions (see [docs/02-context-and-assumptions.md](docs/02-context-and-assumptions.md)); the method, thresholds and tracking tool are designed to work whatever the real ratings turn out to be.

Prepared by: Haridharan G · Yuva Intern, Data Science Project Coordinator Internship · Submission: 12 December 2026

## What the plan says in four lines

1. **Prioritise by influence over adoption, not seniority.** A priority index (influence × interest × attitude gap) puts planners and plant heads first, with floors that keep the board and the shop floor from being under-served.
2. **Give planners a real role.** The model proposes, planners may override with a one-line reason, and the model and the overrides are measured the same way. A limited live pilot on low-risk product families makes errors real but bounded, with a pre-agreed reversion rule.
3. **Settle conflicts before communicating them.** Sales vs finance, procurement vs the yarn supplier, and management vs the union each get a decision owner and a written position first.
4. **Measure sentiment every fortnight and act on movement.** A tracking workbook scores nine audiences and triggers named interventions when a group moves backwards.

![Stakeholder map: influence vs interest](docs/assets/stakeholder-map.png)

## Where each required deliverable lives

| Brief requirement | Where |
|---|---|
| Stakeholder analysis and stakeholder map | [docs/03-stakeholder-map.md](docs/03-stakeholder-map.md) |
| Key messages, channels, frequency, owners; tone by audience; Tamil material; training; RACI | [docs/05-engagement-strategy.md](docs/05-engagement-strategy.md) |
| Feedback mechanisms and how feedback changes the project or messaging | [docs/06-feedback-mechanisms.md](docs/06-feedback-mechanisms.md) |
| 12-week communication calendar | [docs/07-communication-calendar.md](docs/07-communication-calendar.md) |
| Escalation path and three response plans | [docs/08-escalation-and-scenarios.md](docs/08-escalation-and-scenarios.md) |
| Measurable targets | [docs/09-targets.md](docs/09-targets.md) |
| Engagement tracking sheet (stretch) | [tracker/](tracker/) and [docs/10-tracking-sheet.md](docs/10-tracking-sheet.md) |
| Five sample messages, including Tamil for the shop floor | [docs/11-sample-messages.md](docs/11-sample-messages.md) |
| Justification of prioritisation and handling of conflicts | [docs/04-prioritisation-and-conflicts.md](docs/04-prioritisation-and-conflicts.md) |
| The full report as a Word document | [report/](report/) |

Document numbers match section numbers, so "Section 8" means `docs/08-...`.

## Repository structure

```
.
├── README.md
├── requirements.txt
├── .gitignore
├── report/
│   └── Stakeholder_Communication_Plan_Haridharan_G.docx
├── docs/
│   ├── 01-executive-summary.md
│   ├── 02-context-and-assumptions.md
│   ├── 03-stakeholder-map.md
│   ├── 04-prioritisation-and-conflicts.md
│   ├── 05-engagement-strategy.md
│   ├── 06-feedback-mechanisms.md
│   ├── 07-communication-calendar.md
│   ├── 08-escalation-and-scenarios.md
│   ├── 09-targets.md
│   ├── 10-tracking-sheet.md
│   ├── 11-sample-messages.md
│   ├── 12-limitations.md
│   └── assets/stakeholder-map.png
├── tracker/
│   ├── README.md
│   ├── Stakeholder_Engagement_Tracker.xlsx        (blank, ready for real scores)
│   ├── Stakeholder_Engagement_Tracker_DEMO.xlsx   (invented scores, for illustration)
│   └── build_tracker.py
└── tools/
    └── make_stakeholder_map.py
```

## Using the tracker

Open `tracker/Stakeholder_Engagement_Tracker.xlsx` and read its README sheet first. Open the `_DEMO` file to see the flags fire on invented scores.

1. Replace the assumed ratings on the **Stakeholders** sheet with real evidence when you have it.
2. Each fortnight, enter three 1-to-5 scores per group (pulse average, behaviour, owner judgement) on the **Inputs** sheet.
3. Flags, interventions, data-quality warnings and the Week 8 target check calculate automatically on **Dashboard**.

Details are in [tracker/README.md](tracker/README.md).

## Regenerating the files

```bash
pip install -r requirements.txt
python tracker/build_tracker.py            # blank tracker
python tracker/build_tracker.py --demo     # demo tracker
python tools/make_stakeholder_map.py       # stakeholder map figure
```

The workbook scripts write files without cached values. Excel recalculates on open; in LibreOffice use *Data, Calculate, Recalculate Hard* and save, so previewers show numbers.

## Notes on use

- Do not add real names, plant names, union details or confidential case material to this repository.
- Have a native Tamil speaker review the Tamil text in `docs/11-sample-messages.md` before any real use.
- Sample messages contain square-bracket placeholders (names, dates, figures) that the sender completes; numbers are never to be invented.
- Only two numbers come from the brief (90% planner attendance; two groups from resistant to neutral in eight weeks). Every other threshold is a judgement call; see [docs/12-limitations.md](docs/12-limitations.md).

## Licence

Not yet chosen. Without a licence, all rights are reserved by default, which is the safest position for internship work until you have confirmed who owns it.
