# Engagement tracker

Two workbooks are provided:

| File | Purpose |
|---|---|
| `Stakeholder_Engagement_Tracker.xlsx` | **Blank tracker.** Empty scores, ready for real use. |
| `Stakeholder_Engagement_Tracker_DEMO.xlsx` | **Worked example with invented scores**, so the flags can be seen firing. Labelled as demo data on its main sheets. It is not a finding about any real group. |

Both score sentiment for nine audiences every fortnight and trigger interventions when a group moves backwards.

## Sheets

| Sheet | Purpose |
|---|---|
| README | Legend, fortnightly routine, flag definitions |
| Dashboard | Sentiment grid by fortnight, latest flag, Week 8 target check, count of entries needing attention |
| Inputs | The only place scores are entered (blue text on yellow); composite, change, flag, intervention and entry check are formulas |
| Stakeholders | Influence, interest, assumed and measured attitude, priority index and tier (formulas) |
| Interventions | Amber and red actions per group, pulled into Inputs automatically |
| Pulse | Five survey items in English and Tamil, plus scoring rubrics |
| KPIs | The engagement targets with actuals and met/not met status |
| Settings | Weights and thresholds (judgement calls; change them here) |

## Scoring

Each fortnight every group gets three scores from 1 to 5:

- pulse survey average (weight 50%)
- behaviour: attendance, override logging, responsiveness (weight 30%)
- group owner's judgement from two logged conversations (weight 20%)

Composite minus the scale midpoint (3) gives sentiment on a scale from -2 (resistant) to +2 (champion).

## Flags

Changes are measured against the last fortnight that has a complete score, so a skipped fortnight does not break the logic.

| Flag | Rule | Response |
|---|---|---|
| RED | Falls 1.0 or more since the last measured fortnight, or sits at -1.5 or lower and is not improving | Escalate to Level 2; intervention within 2 working days |
| AMBER | Falls 0.5 or more, or falls on two measured fortnights in a row | Group owner acts within 3 working days |
| WATCH | Below the Week 8 target (beyond a tolerance) and not improving | Review message and messenger at the next checkpoint |
| RECOVERING | Below target but improving | Keep going; no action |
| OK | None of the above | None |

## Data quality checks

Inputs column Q flags an entry with only some of its three scores (`INCOMPLETE`) and a fortnight skipped while a later one is filled (`MISSING`). The Dashboard counts both, so a half-filled fortnight cannot pass as "no problem".

## Checkpoints

F0 is taken at the start of Week 1, before the first briefing. F1 to F6 are taken at the end of Weeks 2, 4, 6, 8, 10 and 12. The headline target is at least two groups moving from negative to neutral by F4 (Week 8), held at F5.

## Caveats

With small groups, one person moves the average, so treat scores as directional. Show group scores only where at least five people responded, and never use the pulse survey to identify individuals. The workbooks were validated and rendered in LibreOffice but not opened in desktop Excel.
