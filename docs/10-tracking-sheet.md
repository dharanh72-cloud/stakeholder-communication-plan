# 10. Engagement tracking sheet

Two workbooks are provided in the repository's `tracker` folder:

- `Stakeholder_Engagement_Tracker.xlsx` is the **blank tracker**, ready for real scores.
- `Stakeholder_Engagement_Tracker_DEMO.xlsx` is a **worked example with invented scores**, so the flags can be seen firing. It is labelled as demo data on every main sheet and is not a finding about any real group.

Sheets: README; Dashboard (sentiment grid, flags, latest status, target check and a count of entries needing attention); Inputs (fortnightly scores per group, with composite score, change, flag, intervention and an entry check calculated by formula); Stakeholders (ratings, tiers and the priority index, calculated by formula); Interventions (library by group); Pulse (survey questions in English and Tamil, scoring rubrics); KPIs (targets with actuals and status); Settings (weights and thresholds).

**Scoring.** Each fortnight every group is scored 1 to 5 on three inputs: the pulse average (50% weight), behaviour (30%: attendance, override logging, responsiveness to requests) and the group owner's judgement from two logged conversations (20%). The composite minus 3 converts to the −2 to +2 attitude scale. The weights are judgement calls and can be changed on the Settings sheet.

**Triggers.** Changes are measured against the last fortnight that has a complete score, so a skipped fortnight does not break the logic.

- **Amber:** sentiment falls by 0.5 or more, or falls on two measured fortnights in a row. The group owner has a conversation within three working days and selects an intervention from the library.
- **Red:** sentiment falls by 1.0 or more, or sits at −1.5 or lower and is not improving. Escalate to Level 2; intervention within two working days.
- **Watch:** below the Week 8 target and not improving. Review the message and the messenger at the next checkpoint.
- **Recovering:** below target but improving. No action.

**Data quality checks.** An entry with only some of its three scores, or a fortnight skipped while a later one is filled, is flagged in the Inputs sheet and counted on the Dashboard, so a half-filled fortnight cannot pass as “no problem”.

**The priority index.** On the Stakeholders sheet the index uses the assumed current attitude until a measured score exists, then the latest measured sentiment, so priorities shift as attitudes move.

**Example interventions.** Planners, amber: an extra forum within five days, a plant-head conversation about friction points found in the override log. Planners, red: the Sponsor attends the next briefing, new features are paused, the working group in Scenario C starts. Union, amber: HR meets the representatives and issues a written Q&A. Union, red: Level 3.

**Caveats.** With small groups (about ten planners) one person moves the average, so scores are directional. Group scores are shown only where at least five people responded, and the survey is never used to identify individuals. The workbooks were validated and rendered in LibreOffice but not opened in desktop Excel.
