# 8. Escalation path and response plans

## 8.1 Escalation path

| Level | Who | Response time | Triggers |
|---|---|---|---|
| 1 | Group owner and Project Lead | 2 working days | Amber flag; a single complaint; a query unanswered for five days |
| 2 | Executive Sponsor (steering committee chair) with the CFO and the relevant head of function | 48 hours for red, 5 working days otherwise | Red flag; forecast error beyond tolerance; two or more groups amber; any formal complaint |
| 3 | Managing Director or board, with HR and legal counsel | Same day | Formal union representation or threat of industrial action; a safety incident or major customer loss attributed to the forecast; a supplier confidentiality breach |

```mermaid
flowchart TD
    A["Flag or issue raised"] --> L1["Level 1: group owner and Project Lead, 2 working days"]
    L1 -->|"Red flag, error beyond tolerance, two groups amber, formal complaint"| L2["Level 2: Executive Sponsor with CFO and function head, 48 hours for red"]
    L2 -->|"Formal union representation, safety or major customer loss, confidentiality breach"| L3["Level 3: MD or board with HR and legal, same day"]
    L1 -->|"Resolved and owner confirms"| C["Close in issue register"]
    L2 -->|"Resolved and owner confirms"| C
    L3 -->|"Resolved and owner confirms"| C
```

Rules: bad news goes up within 24 hours; the board hears from the Sponsor, not from rumour; every escalation and decision is logged in an issue register with an owner and a date; an issue is closed only when its owner confirms the group agrees.

## 8.2 Scenario A: forecast error in the first month

**Trigger.** Error above the tolerance agreed in Week 1 for a pilot product family, or an incident (stock-out, over-production) traced to the forecast.

**Prepare in Weeks 1 and 2.** Measure planners' accuracy over the last six months, the benchmark that makes any error meaningful. Agree the tolerance, and what counts as model failure versus an unforecastable event, at the steering committee. Draft a holding statement. Pre-agree the reversion rule: a pilot family returns to the manual plan if error exceeds tolerance for two consecutive weeks, or after any stock-out or over-production incident traced to the forecast.

**Response.**

- Hours 0 to 24: the Project Lead tells the Executive Sponsor and the plant head concerned, and acknowledges the error to the affected planners and sales in plain terms. No defence.
- Days 1 to 3: a root-cause note (data issue, an event the model could not see, or a model limitation), compared with the planners' baseline for the same product family.
- Day 3: a decision with the plant head to keep, adjust, or revert that family to the manual plan. Planners and sales are told the same day; the board gets one paragraph.
- Days 5 to 10: the fix and “what we learned” presented in the planner forum, crediting any planner who flagged the problem first.

**Core message.** “The forecast for [family] was [x]% off against a tolerance of [y]%. This is why. This is what we changed. [Family] returns to your manual plan until [date] while we fix it.”

**Risk if mishandled.** Planners at −2 take the error as proof that the model cannot be trusted, and the resistance becomes permanent. The limited pilot is the safeguard: only low-risk families are exposed, and reversion is pre-agreed.

## 8.3 Scenario B: union concern about job changes

**Trigger.** A representation to HR or a plant head, a petition, or sustained rumours reported through huddle question cards.

**Prepare before Week 2.** The board's position on job impact is decided and recorded. HR and legal confirm any statutory notice or consultation duties. The Tamil FAQ is drafted and approved.

**Response.**

- Within 48 hours: the Head of HR and the plant head meet the representatives; the Executive Sponsor joins if the concern is formal.
- Share facts only: what the system does, what is not changing, what is not yet decided and when it will be.
- Within five working days: a written Q&A in Tamil, issued to the representatives first and then to the shop floor.
- Ongoing: a union nominee is invited to the monthly joint review, and representatives get advance notice of any change to shifts or machine allocation.
- Do not speculate on headcount, rely on a notice board alone, or let supervisors improvise answers.
- Escalate to Level 3 the same day if there is a formal dispute or a threat of industrial action.

**Core message** (only with Executive Sponsor and HR approval). “This system does not decide anyone's shift, machine or job. Any change will be told to you and your representatives [__] days before it happens.”

## 8.4 Scenario C: planners bypass the model

**Trigger** (thresholds to be calibrated on Week 4 data). An override rate above 60% for two cycles with thin reason codes; planners keeping a parallel spreadsheet; attendance below 75% at two briefings; or sentiment at −1.5 or lower and not improving for two fortnights.

**Response.**

- Do not mandate compliance; it produces silent resistance.
- Within one week, run one-to-one interviews and review the override log to separate three causes: the model is wrong (fix it), the planners cannot see why it says what it says (explain, and show forecast value added), or they fear consequences (the plant head states in writing that no performance penalty applies during the pilot and shadow periods).
- Set up a planner-led working group. Each planner nominates up to three product families where they think they beat the model, and these are tested openly for four weeks.
- The plant head restates decision rights at the next briefing.
- Escalate to Level 2 if there is no improvement after two fortnights.

**Core message.** “Overrides are welcome; unexplained overrides are the problem. Tell us where you think the model is wrong and we will test it against you, openly.”
