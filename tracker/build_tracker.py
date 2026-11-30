"""Generate the Stakeholder Engagement Tracker workbook.

Usage:
    python tracker/build_tracker.py [output_path]          blank tracker, ready to use
    python tracker/build_tracker.py --demo [output_path]   worked example with INVENTED scores

The workbook is written without cached formula values. Excel recalculates on
open; in LibreOffice use Data > Calculate > Recalculate Hard, then save.
"""
import os
import sys

import openpyxl
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

DEMO = '--demo' in sys.argv
args = [a for a in sys.argv[1:] if not a.startswith('--')]
here = os.path.dirname(os.path.abspath(__file__))
default_name = 'Stakeholder_Engagement_Tracker_DEMO.xlsx' if DEMO else 'Stakeholder_Engagement_Tracker.xlsx'
out = args[0] if args else os.path.join(here, default_name)

A = 'Arial'
f_norm = Font(name=A, size=10)
f_bold = Font(name=A, size=10, bold=True)
f_title = Font(name=A, size=14, bold=True, color='1F3864')
f_head = Font(name=A, size=10, bold=True, color='FFFFFF')
f_input = Font(name=A, size=10, color='0000FF')
f_link = Font(name=A, size=10, color='008000')
f_note = Font(name=A, size=9, italic=True, color='595959')
f_demo = Font(name=A, size=10, bold=True, color='C00000')
fill_head = PatternFill('solid', start_color='1F3864')
fill_input = PatternFill('solid', start_color='FFF2CC')
fill_demo = PatternFill('solid', start_color='EDEDED')
thin = Side(style='thin', color='BFBFBF')
box = Border(left=thin, right=thin, top=thin, bottom=thin)
ctr = Alignment(horizontal='center', vertical='center', wrap_text=True)
red = PatternFill('solid', start_color='F8696B', end_color='F8696B')
amb = PatternFill('solid', start_color='FFC000', end_color='FFC000')
wat = PatternFill('solid', start_color='FFEB9C', end_color='FFEB9C')
grn = PatternFill('solid', start_color='C6EFCE', end_color='C6EFCE')
blu = PatternFill('solid', start_color='DDEBF7', end_color='DDEBF7')

DEMO_BANNER = ('ILLUSTRATIVE DEMO DATA: every score in this workbook is invented to show how the flags behave. '
               'None of it is a finding about a real group.')


def put(ws, ref, v, font=f_norm, fill=None, fmt=None, al=None, border=True):
    c = ws[ref]
    c.value = v
    c.font = font
    if fill:
        c.fill = fill
    if fmt:
        c.number_format = fmt
    c.alignment = al if al else Alignment(vertical='top', wrap_text=True)
    if border:
        c.border = box
    return c


def header(ws, row, labels, start_col=1):
    for i, l in enumerate(labels):
        put(ws, f'{get_column_letter(start_col + i)}{row}', l, f_head, fill_head, al=ctr)


def widths(ws, d):
    for k, v in d.items():
        ws.column_dimensions[k].width = v


def flag_cf(ws, rng):
    for text, fill in (('RED', red), ('AMBER', amb), ('WATCH', wat), ('RECOVERING', blu), ('OK', grn)):
        ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=[f'"{text}"'], fill=fill))


groups = [
    # name, owner, influence, interest, assumed current attitude, desired, IR floor, target by Wk 8
    ("Planners", "Project Lead + planning manager", 4, 5, -2, 1, "N", 0),
    ("Plant heads", "Executive Sponsor, then Project Lead", 5, 5, -1, 1, "N", 0),
    ("Sales", "Head of Sales + Project Lead", 4, 4, -1, 1, "N", 0),
    ("Procurement", "Head of Procurement", 3, 5, 0, 1, "N", 0),
    ("Shop floor & union", "Plant heads + Head of HR", 3, 4, 0, 1, "Y", 0),
    ("Board", "Executive Sponsor", 5, 3, 1, 1, "N", 1),
    ("Yarn supplier", "Head of Procurement", 3, 3, 0, 1, "N", 0),
    ("Finance", "CFO + Project Lead", 4, 4, 1, 1, "N", 1),
    ("IT", "Head of IT", 3, 4, 1, 1, "N", 1),
]
NG = len(groups)
FN = 7  # fortnights F0..F6
LAST = 4 + NG * FN  # last data row on Inputs

# ---------------- README ----------------
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'README'
put(ws, 'A1', 'Stakeholder Engagement Tracker: demand forecasting rollout' + (' (DEMO)' if DEMO else ''), f_title, border=False, al=Alignment(vertical='center'))
put(ws, 'A2', 'Fortnightly sentiment scoring for nine audiences, with automatic flags and a library of interventions. Companion to the Stakeholder Communication Plan (Section 10).', f_note, border=False)
rows = []
if DEMO:
    rows.append(('DEMO WORKBOOK', DEMO_BANNER + ' Use the blank file, Stakeholder_Engagement_Tracker.xlsx, for real scoring.'))
else:
    rows.append(('This is the blank tracker', 'Scores are empty. A separate file, Stakeholder_Engagement_Tracker_DEMO.xlsx, holds invented scores so you can see the flags fire.'))
rows += [
    ('', ''),
    ('Legend', ''),
    ('Blue text on yellow', 'Input cells. Edit only these.'),
    ('Black text', 'Formulas. Do not overwrite.'),
    ('Green text', 'Links to another sheet.'),
    ('', ''),
    ('Each fortnight (about 20 minutes)', ''),
    ('1. Collect', "Pulse survey average (1 to 5) per group; a behaviour score (1 to 5) from attendance, override logging and responsiveness; the group owner's judgement (1 to 5) from two logged conversations. Rubrics are on the Pulse sheet."),
    ('2. Enter', 'Type all three scores in Inputs, columns D to F, on the row for that group and fortnight. Everything else calculates. Column Q warns if an entry is incomplete or a fortnight was skipped; the Dashboard counts these.'),
    ('3. Read', 'Dashboard shows the sentiment grid, the latest flag per group and the Week 8 target check.'),
    ('4. Act', 'For every AMBER or RED flag, the owner starts the intervention shown in Inputs column N within the time in the plan (3 working days for AMBER, 2 for RED) and logs it in the issue register.'),
    ('', ''),
    ('Scale', 'Sentiment runs from -2 (resistant) through 0 (neutral) to +2 (champion). Composite = weighted average of the three 1 to 5 inputs; sentiment = composite minus the scale midpoint (3). Weights and thresholds are on the Settings sheet.'),
    ('Flags', 'RED: sentiment falls by 1.0 or more since the last measured fortnight, or sits at -1.5 or lower and is not improving. AMBER: falls by 0.5 or more, or falls on two measured fortnights in a row. WATCH: below the Week 8 target (beyond a tolerance) and not improving. RECOVERING: below target but improving. OK: none of these. Changes are measured against the last fortnight that has a complete score, so a skipped fortnight does not break the logic.'),
    ('Checkpoints', 'F0 = start of Week 1, before the first briefing. F1 to F6 = end of Weeks 2, 4, 6, 8, 10, 12. The headline target is at least two groups moving from negative to neutral by F4 (Week 8), held at F5.'),
    ('', ''),
    ('Priority index', 'On Stakeholders, the index uses the assumed current attitude until a measured score exists, then the latest measured sentiment. It is a ranking aid built from ordinal 1 to 5 ratings: treat differences of under about 10 points as ties.'),
    ('Assumptions', 'No case pack or interview notes were supplied, so all influence, interest, current-attitude and owner entries on the Stakeholders sheet are working assumptions. Replace them with real data when it exists. Weights and thresholds on Settings are judgement calls; calibrate them after the first month of data.'),
    ('Caveats', 'With small groups (about ten planners) one person moves the average, so treat scores as directional. Show group scores only where at least five people responded, and never use the pulse survey to identify individuals. This workbook has been validated and rendered in LibreOffice but not opened in desktop Excel.'),
]
r = 4
for k, v in rows:
    if v == '' and k:
        put(ws, f'A{r}', k, f_bold, border=False)
    elif k or v:
        put(ws, f'A{r}', k, f_demo if k == 'DEMO WORKBOOK' else f_bold, border=False)
        put(ws, f'B{r}', v, f_demo if k == 'DEMO WORKBOOK' else f_norm, border=False)
    r += 1
ws['A7'].font = Font(name=A, size=10, bold=True, color='0000FF'); ws['A7'].fill = fill_input
ws['A9'].font = Font(name=A, size=10, bold=True, color='008000')
widths(ws, {'A': 34, 'B': 110})
ws.merge_cells('A2:B2'); ws.row_dimensions[2].height = 28

# ---------------- Settings ----------------
st = wb.create_sheet('Settings')
put(st, 'A1', 'Settings: weights and thresholds', f_title, border=False, al=Alignment(vertical='center'))
put(st, 'A2', 'Judgement calls, not measured facts. Calibrate after the first month of data. Changing a value here updates every sheet.', f_note, border=False)
header(st, 4, ['Parameter', 'Value', 'Note'])
settings = [
    ('Weight: pulse survey average', 0.5, 'Share of composite score from the pulse survey.'),
    ('Weight: behaviour score', 0.3, 'Attendance, override logging, responsiveness to requests.'),
    ('Weight: group owner judgement', 0.2, 'From two logged conversations per fortnight.'),
    ('Scale midpoint', 3, 'Composite minus this value gives sentiment on the -2 to +2 scale.'),
    ('AMBER: fall since last measured fortnight of at least', 0.5, 'Sentiment points.'),
    ('RED: fall since last measured fortnight of at least', 1.0, 'Sentiment points.'),
    ('RED: sentiment at or below (and not improving)', -1.5, 'Persistent resistance trigger.'),
    ('Tier 1: priority index at or above', 60, 'Index = influence x interest x (1 + attitude gap). A ranking aid, not a measurement.'),
    ('Tier 2: priority index at or above', 24, 'Below this is Tier 3, before the sponsor and industrial-relations floors.'),
    ('WATCH / RECOVERING: tolerance below target', 0.25, 'Sentiment points; avoids flagging trivial dips for groups already at target.'),
]
for i, (p, v, n) in enumerate(settings):
    rr = 5 + i
    put(st, f'A{rr}', p)
    put(st, f'B{rr}', v, f_input, fill_input, fmt='0.0' if isinstance(v, float) else '0')
    put(st, f'C{rr}', n)
put(st, 'A15', 'Check: the three weights sum to 1')
put(st, 'B15', '=IF(ROUND(SUM(B5:B7),6)=1,"OK","FIX WEIGHTS")', f_bold)
widths(st, {'A': 52, 'B': 14, 'C': 80})

# ---------------- Stakeholders ----------------
sk = wb.create_sheet('Stakeholders')
put(sk, 'A1', 'Stakeholder map and priority index', f_title, border=False, al=Alignment(vertical='center'))
put(sk, 'A2', 'All ratings are working assumptions (no case pack was supplied); replace them with real data when it exists. Attitude scale: -2 resistant, -1 sceptical, 0 neutral, +1 supportive, +2 champion.', f_note, border=False)
header(sk, 4, ['Group', 'Message owner (placeholder)', 'Influence (1-5)', 'Interest (1-5)', 'Assumed current attitude',
               'Latest measured sentiment', 'Current attitude used', 'Desired attitude (Wk 12)', 'Attitude gap',
               'Priority index', 'Tier by score', 'Industrial-relations floor (Y/N)', 'Final tier', 'Target attitude by Wk 8'])
for g, (n, o, inf, intr, cur, des, ir, tg) in enumerate(groups):
    rr = 5 + g
    put(sk, f'A{rr}', n, f_bold)
    put(sk, f'B{rr}', o, f_input, fill_input)
    put(sk, f'C{rr}', inf, f_input, fill_input, al=ctr)
    put(sk, f'D{rr}', intr, f_input, fill_input, al=ctr)
    put(sk, f'E{rr}', cur, f_input, fill_input, fmt='+0;-0;0', al=ctr)
    put(sk, f'F{rr}', f'=IF(ISNUMBER(Dashboard!K{10+g}),Dashboard!K{10+g},"")', f_link, fmt='+0.0;-0.0;0.0', al=ctr)
    put(sk, f'G{rr}', f'=IF(ISNUMBER(F{rr}),F{rr},E{rr})', fmt='+0.0;-0.0;0.0', al=ctr)
    put(sk, f'H{rr}', des, f_input, fill_input, fmt='+0;-0;0', al=ctr)
    put(sk, f'I{rr}', f'=MAX(0,H{rr}-G{rr})', fmt='0.0', al=ctr)
    put(sk, f'J{rr}', f'=C{rr}*D{rr}*(1+I{rr})', fmt='0', al=ctr)
    put(sk, f'K{rr}', f'=IF(J{rr}>=Settings!$B$12,1,IF(J{rr}>=Settings!$B$13,2,3))', al=ctr)
    put(sk, f'L{rr}', ir, f_input, fill_input, al=ctr)
    put(sk, f'M{rr}', f'=IF(OR(C{rr}=5,L{rr}="Y"),MIN(K{rr},2),K{rr})', f_bold, al=ctr)
    put(sk, f'N{rr}', tg, f_input, fill_input, fmt='+0;-0;0', al=ctr)
put(sk, 'A15', 'Floors: any group with influence 5 (sponsor floor) or flagged Y (industrial-relations floor) is never below Tier 2. Target attitude by Wk 8 drives the WATCH flag; sales is a stretch target for the Week 8 neutral goal. The index is a ranking aid built from ordinal ratings: treat gaps under about 10 points as ties.', f_note, border=False)
widths(sk, {'A': 22, 'B': 34, 'C': 11, 'D': 11, 'E': 13, 'F': 13, 'G': 13, 'H': 13, 'I': 9, 'J': 10, 'K': 9, 'L': 15, 'M': 9, 'N': 13})
sk.row_dimensions[4].height = 54
dv = DataValidation(type='whole', operator='between', formula1='1', formula2='5', allow_blank=True)
sk.add_data_validation(dv); dv.add('C5:D13')
dv2 = DataValidation(type='whole', operator='between', formula1='-2', formula2='2', allow_blank=True)
sk.add_data_validation(dv2); dv2.add('E5:E13'); dv2.add('H5:H13'); dv2.add('N5:N13')
sk.freeze_panes = 'B5'

# ---------------- Interventions ----------------
iv = wb.create_sheet('Interventions')
put(iv, 'A1', 'Intervention library', f_title, border=False, al=Alignment(vertical='center'))
put(iv, 'A2', 'Triggered automatically by AMBER or RED flags in Inputs column N. Edit the text to fit the firm.', f_note, border=False)
header(iv, 4, ['Group', 'AMBER intervention (owner acts within 3 working days)', 'RED intervention (escalate to Level 2; act within 2 working days)', 'Owner'])
texts = {
    "Planners": ("Extra planner forum within 5 working days. Plant head and Project Lead hear friction points from the override log. Fix or explain the top issue at the next briefing.",
                 "Executive Sponsor attends the next briefing. Pause new features. Start the planner-led working group (Scenario C). Escalate to Level 2 within 48 hours."),
    "Plant heads": ("Project Lead meets the plant head one to one within 3 working days. Review plant-level accuracy together. Confirm decision rights in writing.",
                    "Executive Sponsor meets the plant head within 48 hours. Delay that plant's move to forecast-led planning. Escalate to Level 2."),
    "Sales": ("Head of Sales and Project Lead review the last cycle's customer-intelligence entries and overrides. Fix the entry window or the reason codes.",
              "Joint sales, finance and procurement session within 5 days to revisit service-level classes. Escalate to Level 2."),
    "Procurement": ("Head of Procurement and Project Lead review the logged lead-time mismatches. Adjust the forecast horizon or the extract.",
                    "Hold changes to the weekly extract. Level 2 review of forecast horizon against yarn lead times."),
    "Shop floor & union": ("HR and plant head meet union representatives within 48 hours. Issue a written Tamil Q&A answering the top questions from huddle cards.",
                           "Level 3 the same day. Executive Sponsor and HR meet representatives. Legal review before any further announcement. Pause other communication until the position is agreed."),
    "Board": ("Executive Sponsor speaks one to one with the board members concerned and sends a short interim note with facts and next steps.",
              "Sponsor-led board session within a week. Revisit targets and timeline. Level 2 or 3 as the issue requires."),
    "Yarn supplier": ("Head of Procurement calls the supplier within 3 working days. Clarify the volume range and the confidentiality terms.",
                      "Senior call (Executive Sponsor and supplier principal). Suspend the volume outlook until terms are agreed. Level 2."),
    "Finance": ("CFO and Project Lead review the benefits baseline and tracking. Close the reporting gaps.",
                "Level 2: re-agree benefit definitions and the reporting of the cost of overrides with the CFO."),
    "IT": ("Head of IT and Project Lead review data-quality incidents and support load. Reprioritise the change backlog.",
           "Level 2: agree support resourcing and freeze new requests until stable."),
}
for g, (n, *_r) in enumerate(groups):
    rr = 5 + g
    put(iv, f'A{rr}', f'=Stakeholders!A{rr}', Font(name=A, size=10, bold=True, color='008000'))
    put(iv, f'B{rr}', texts[n][0], f_input, fill_input)
    put(iv, f'C{rr}', texts[n][1], f_input, fill_input)
    put(iv, f'D{rr}', f'=Stakeholders!B{rr}', f_link)
widths(iv, {'A': 22, 'B': 62, 'C': 62, 'D': 30})

# ---------------- Inputs ----------------
inp = wb.create_sheet('Inputs')
put(inp, 'A1', 'Fortnightly inputs and flags', f_title, border=False, al=Alignment(vertical='center'))
if DEMO:
    put(inp, 'A2', DEMO_BANNER, f_demo, border=False)
else:
    put(inp, 'A2', 'Enter all three scores in the blue-on-yellow cells (D to F) for each fortnight. Leave future fortnights empty. Column Q warns about incomplete or skipped entries.', f_note, border=False)
header(inp, 4, ['Group', 'Fortnight', 'Week (end of; 0 = start)', 'Pulse average (1-5)', 'Behaviour (1-5)', 'Owner judgement (1-5)',
                'Composite (1-5)', 'Sentiment (-2 to +2)', 'Previous measured sentiment', 'Change', 'Previous measured change',
                'Target by Wk 8', 'Flag', 'Intervention to start', 'Intervention owner', 'Data status', 'Entry check'])
demo = {
    "Planners": [-1.9, -1.4, -2.0, -1.7],
    "Plant heads": [-1.0, -0.8, -0.5, -0.2],
    "Sales": [-1.0, -1.0, -1.3, -1.6],
    "Procurement": [0.0, 0.2, 0.3, 0.4],
    "Shop floor & union": [0.0, -0.1, -0.9, -0.8],
    "Board": [1.0, 1.0, 0.9, 1.1],
    "Yarn supplier": [0.0, 0.0, 0.2, 0.2],
    "Finance": [1.0, 1.0, 1.0, 1.2],
    "IT": [1.0, 1.0, 1.1, 1.1],
}


def triple(s):
    c = round(s + 3, 1)
    if c < 1.4:
        p = b = q = c
    else:
        p, b, q = round(c + 0.2, 1), round(c - 0.2, 1), round(c - 0.2, 1)
    return [max(1.0, min(5.0, x)) for x in (p, b, q)]


for g, (n, *_r) in enumerate(groups):
    s0 = 5 + g * FN          # first row of this group
    end = s0 + FN - 1        # last row of this group
    for k in range(FN):
        r = s0 + k
        put(inp, f'A{r}', f'=Stakeholders!$A${5+g}', Font(name=A, size=10, bold=True, color='008000'))
        put(inp, f'B{r}', k, al=ctr)
        put(inp, f'C{r}', 0 if k == 0 else 2 * k, al=ctr)
        if DEMO and k < 4:
            vals = triple(demo[n][k]); status = 'DEMO'
        else:
            vals = (None, None, None); status = None
        for col, v in zip('DEF', vals):
            put(inp, f'{col}{r}', v, f_input, fill_input, fmt='0.0', al=ctr)
        put(inp, f'G{r}', f'=IF(COUNT(D{r}:F{r})=3,Settings!$B$5*D{r}+Settings!$B$6*E{r}+Settings!$B$7*F{r},"")', fmt='0.00', al=ctr)
        put(inp, f'H{r}', f'=IF(G{r}="","",G{r}-Settings!$B$8)', f_bold, fmt='+0.00;-0.00;0.00', al=ctr)
        if k == 0:
            put(inp, f'I{r}', None, fmt='+0.00;-0.00;0.00', al=ctr)
            put(inp, f'K{r}', None, fmt='+0.00;-0.00;0.00', al=ctr)
        else:
            put(inp, f'I{r}', f'=IFERROR(LOOKUP(2,1/ISNUMBER(H${s0}:H{r-1}),H${s0}:H{r-1}),"")', fmt='+0.00;-0.00;0.00', al=ctr)
            put(inp, f'K{r}', f'=IFERROR(LOOKUP(2,1/ISNUMBER(J${s0}:J{r-1}),J${s0}:J{r-1}),"")', fmt='+0.00;-0.00;0.00', al=ctr)
        put(inp, f'J{r}', f'=IF(OR(H{r}="",I{r}=""),"",H{r}-I{r})', fmt='+0.00;-0.00;0.00', al=ctr)
        put(inp, f'L{r}', f'=INDEX(Stakeholders!$N$5:$N$13,MATCH(A{r},Stakeholders!$A$5:$A$13,0))', f_link, fmt='+0;-0;0', al=ctr)
        put(inp, f'M{r}', f'=IF(J{r}="","",IF(OR(J{r}<=-Settings!$B$10,AND(H{r}<=Settings!$B$11,J{r}<=0)),"RED",IF(OR(J{r}<=-Settings!$B$9,AND(J{r}<0,ISNUMBER(K{r}),K{r}<0)),"AMBER",IF(H{r}<L{r}-Settings!$B$14,IF(J{r}<=0,"WATCH","RECOVERING"),"OK"))))', f_bold, al=ctr)
        put(inp, f'N{r}', f'=IF(OR(M{r}="RED",M{r}="AMBER"),INDEX(Interventions!$B$5:$C$13,MATCH(A{r},Interventions!$A$5:$A$13,0),IF(M{r}="RED",2,1)),IF(M{r}="WATCH","Review the message and the messenger with the group owner at the next checkpoint",""))')
        put(inp, f'O{r}', f'=INDEX(Stakeholders!$B$5:$B$13,MATCH(A{r},Stakeholders!$A$5:$A$13,0))', f_link)
        put(inp, f'P{r}', status, f_input, fill_demo if status else fill_input, al=ctr)
        later = f',IF(COUNT(D{r+1}:F{end})>0,"MISSING: a later fortnight is filled","")' if k < FN - 1 else ',""'
        put(inp, f'Q{r}', f'=IF(COUNT(D{r}:F{r})=3,"OK",IF(COUNT(D{r}:F{r})>0,"INCOMPLETE: enter all three scores"{later}))', al=ctr)
dv3 = DataValidation(type='decimal', operator='between', formula1='1', formula2='5', allow_blank=True,
                     errorTitle='Score out of range', error='Enter a score from 1 to 5.')
inp.add_data_validation(dv3); dv3.add(f'D5:F{LAST}')
widths(inp, {'A': 20, 'B': 10, 'C': 12, 'D': 11, 'E': 11, 'F': 11, 'G': 11, 'H': 12, 'I': 12, 'J': 10, 'K': 12, 'L': 10, 'M': 12, 'N': 60, 'O': 28, 'P': 10, 'Q': 34})
inp.row_dimensions[4].height = 42
inp.freeze_panes = 'D5'
flag_cf(inp, f'M5:M{LAST}')
inp.conditional_formatting.add(f'Q5:Q{LAST}', FormulaRule(formula=['OR(LEFT(Q5,4)="INCO",LEFT(Q5,4)="MISS")'], fill=red))

# ---------------- Dashboard ----------------
db = wb.create_sheet('Dashboard', 1)
put(db, 'A1', 'Dashboard: stakeholder sentiment by fortnight', f_title, border=False, al=Alignment(vertical='center'))
if DEMO:
    put(db, 'A2', DEMO_BANNER, f_demo, border=False)
else:
    put(db, 'A2', 'Calculated from Inputs. F0 = start of Week 1; F1 to F6 = end of Weeks 2, 4, 6, 8, 10, 12. Empty until scores are entered.', f_note, border=False)
put(db, 'A4', 'Groups moved from negative to neutral by Week 8 (target: 2 or more)', f_bold)
put(db, 'B4', '=SUM(O10:O18)', f_bold, al=ctr)
put(db, 'C4', '=IF(COUNT(H10:H18)=0,"Pending Week 8 checkpoint",IF(B4>=2,"Target met","Target not met"))', f_bold, border=False)
put(db, 'A5', 'Groups currently RED (latest fortnight)', f_bold)
put(db, 'B5', '=COUNTIF(L10:L18,"RED")', f_bold, al=ctr)
put(db, 'A6', 'Groups currently AMBER (latest fortnight)', f_bold)
put(db, 'B6', '=COUNTIF(L10:L18,"AMBER")', f_bold, al=ctr)
put(db, 'A7', 'Entries needing attention (incomplete or skipped)', f_bold)
put(db, 'B7', f'=COUNTIF(Inputs!Q5:Q{LAST},"INCOMPLETE*")+COUNTIF(Inputs!Q5:Q{LAST},"MISSING*")', f_bold, al=ctr)
put(db, 'C7', '=IF(B7>0,"Fix these on Inputs, column Q","")', f_demo, border=False)
wk = ['F0 (start Wk 1)', 'F1 (Wk 2)', 'F2 (Wk 4)', 'F3 (Wk 6)', 'F4 (Wk 8)', 'F5 (Wk 10)', 'F6 (Wk 12)']
put(db, 'A8', 'Sentiment score (-2 resistant to +2 champion)', f_bold, border=False)
header(db, 9, ['Group', 'Tier', 'Target by Wk 8'] + wk + ['Latest sentiment', 'Latest flag', 'Neutral by Wk 8?', 'Held at Wk 10?', 'Moved negative to neutral (1/0)'])
for g in range(NG):
    r = 10 + g
    put(db, f'A{r}', f'=Stakeholders!A{5+g}', Font(name=A, size=10, bold=True, color='008000'))
    put(db, f'B{r}', f'=Stakeholders!M{5+g}', f_link, al=ctr)
    put(db, f'C{r}', f'=Stakeholders!N{5+g}', f_link, fmt='+0;-0;0', al=ctr)
    for k in range(FN):
        col = 'DEFGHIJ'[k]
        ir = 5 + g * FN + k
        put(db, f'{col}{r}', f'=IF(Inputs!H{ir}="","",Inputs!H{ir})', f_link, fmt='+0.0;-0.0;0.0', al=ctr)
    put(db, f'K{r}', f'=IFERROR(LOOKUP(2,1/ISNUMBER(D{r}:J{r}),D{r}:J{r}),"")', f_bold, fmt='+0.0;-0.0;0.0', al=ctr)
    put(db, f'L{r}', f'=IFERROR(LOOKUP(2,1/ISNUMBER(D{r}:J{r}),D{23+g}:J{23+g}),"")', f_bold, al=ctr)
    put(db, f'M{r}', f'=IF(ISNUMBER(H{r}),IF(H{r}>=0,"YES","NO"),"pending")', al=ctr)
    put(db, f'N{r}', f'=IF(ISNUMBER(I{r}),IF(I{r}>=0,"YES","NO"),"pending")', al=ctr)
    put(db, f'O{r}', f'=IF(AND(ISNUMBER(D{r}),D{r}<0,M{r}="YES"),1,0)', al=ctr)
db.conditional_formatting.add('D10:K18', ColorScaleRule(start_type='num', start_value=-2, start_color='F8696B',
                                                         mid_type='num', mid_value=0, mid_color='FFEB84',
                                                         end_type='num', end_value=2, end_color='63BE7B'))
flag_cf(db, 'L10:L18')
put(db, 'A21', 'Flag by fortnight (RED / AMBER / WATCH / RECOVERING / OK)', f_bold, border=False)
header(db, 22, ['Group', '', ''] + wk)
for g in range(NG):
    r = 23 + g
    put(db, f'A{r}', f'=Stakeholders!A{5+g}', Font(name=A, size=10, bold=True, color='008000'))
    put(db, f'B{r}', None); put(db, f'C{r}', None)
    for k in range(FN):
        col = 'DEFGHIJ'[k]
        ir = 5 + g * FN + k
        put(db, f'{col}{r}', f'=IF(Inputs!M{ir}="","",Inputs!M{ir})', f_link, al=ctr)
flag_cf(db, 'D23:J31')
widths(db, {'A': 44, 'B': 8, 'C': 13, 'D': 13, 'E': 11, 'F': 11, 'G': 11, 'H': 11, 'I': 11, 'J': 11, 'K': 12, 'L': 12, 'M': 12, 'N': 12, 'O': 16})
db.row_dimensions[9].height = 42; db.row_dimensions[22].height = 30; db.row_dimensions[4].height = 28
db.freeze_panes = 'B10'

# ---------------- Pulse ----------------
pu = wb.create_sheet('Pulse')
put(pu, 'A1', 'Pulse survey and scoring rubrics', f_title, border=False, al=Alignment(vertical='center'))
put(pu, 'A2', 'Five items, scored 1 (strongly disagree) to 5 (strongly agree), plus one open comment. The Tamil version is for the shop floor and must be reviewed by a native speaker in HR before use. Add other languages if HR finds a significant share of staff speak them.', f_note, border=False)
header(pu, 4, ['#', 'English', 'Tamil (draft, for HR review)'])
qs = [
    ('I understand why the forecasting model is being introduced.', 'இந்தப் புதிய முன்கணிப்பு முறை ஏன் கொண்டுவரப்படுகிறது என்பது எனக்குப் புரிகிறது.'),
    ('I understand how it will change my work.', 'இது என் வேலையை எப்படி மாற்றும் என்பது எனக்குத் தெரியும்.'),
    ('I trust the forecast numbers enough to use them.', 'இந்த முன்கணிப்பு எண்களைப் பயன்படுத்தும் அளவுக்கு நான் நம்புகிறேன்.'),
    ('I feel my knowledge and concerns are being heard.', 'என் அனுபவமும் கவலைகளும் கேட்கப்படுகின்றன என்று நினைக்கிறேன்.'),
    ('I would support using the model more widely.', 'இந்த முறையை இன்னும் அதிகமாகப் பயன்படுத்துவதை நான் ஆதரிப்பேன்.'),
    ('Open comment or question (optional).', 'உங்கள் கருத்து அல்லது கேள்வி (விருப்பம்).'),
]
for i, (e, t) in enumerate(qs):
    rr = 5 + i
    put(pu, f'A{rr}', i + 1 if i < 5 else '', al=ctr)
    put(pu, f'B{rr}', e)
    put(pu, f'C{rr}', t)
put(pu, 'A12', 'Tamil scale: 1 = முற்றிலும் உடன்படவில்லை, 5 = முழுமையாக உடன்படுகிறேன். For shop-floor paper forms, use a tick card with five boxes.', f_note, border=False)
header(pu, 14, ['Score', 'Behaviour rubric (30%)', 'Owner judgement rubric (20%)'])
rub = [
    (5, 'Attends at least 90% of briefings; logs at least 95% of overrides with reasons; responds to requests within 2 working days.', 'Actively advocates the change to peers; raises problems constructively.'),
    (4, 'Attends most briefings; logging and responses mostly on time.', 'Supportive; asks practical questions.'),
    (3, 'Mixed attendance or logging; responds when chased.', 'Neutral, engaged in conversation.'),
    (2, 'Often absent; logging patchy; requests slow.', 'Sceptical; raises the same concerns repeatedly.'),
    (1, 'Absent or boycotting; no logging; requests unanswered.', 'Openly opposed or disengaged; discourages others.'),
]
for i, (s, b, o) in enumerate(rub):
    rr = 15 + i
    put(pu, f'A{rr}', s, f_bold, al=ctr); put(pu, f'B{rr}', b); put(pu, f'C{rr}', o)
widths(pu, {'A': 10, 'B': 70, 'C': 70})

# ---------------- KPIs ----------------
kp = wb.create_sheet('KPIs')
put(kp, 'A1', 'Engagement targets: actuals and status', f_title, border=False, al=Alignment(vertical='center'))
put(kp, 'A2', 'Enter actuals in the blue-on-yellow cells. Percentages are entered as fractions (0.92 shows as 92%). Targets match Section 9 of the plan; only #1 and #2 come from the brief, the rest are proposed starting values.', f_note, border=False)
header(kp, 4, ['#', 'Target', 'Direction', 'Target value', 'Actual', 'Status', 'Owner', 'Source'])
kpis = [
    ('Planner briefing attendance (average across the nine briefings)', '>=', 0.90, 0.93 if DEMO else None, '0%', 'Project Lead', 'Sign-in sheets'),
    ('Groups moved from negative to neutral by Week 8', '>=', 2, '=Dashboard!B4', '0', 'Project Lead', 'Dashboard'),
    ('Planners completing the hands-on session before go-live', '>=', 0.90, None, '0%', 'Project Lead', 'Training sign-in'),
    ('Pulse response rate: planners', '>=', 0.75, None, '0%', 'Project Lead', 'Survey returns'),
    ('Pulse response rate: other internal groups', '>=', 0.70, None, '0%', 'Project Lead', 'Survey returns'),
    ('Pulse response rate: shop floor', '>=', 0.60, None, '0%', 'Head of HR', 'Paper survey returns'),
    ('Feedback acknowledged within 2 working days', '>=', 1.00, None, '0%', 'Project Lead', 'Issue register'),
    ('Feedback answered within 5 working days', '>=', 0.90, None, '0%', 'Project Lead', 'Issue register'),
    ('Overrides carrying a reason code (by Week 6)', '>=', 0.95, None, '0%', 'Planning manager', 'Override log'),
    ('Shift huddles completed within 3 working days of each shop-floor message', '>=', 0.90, None, '0%', 'Plant heads', 'Supervisor checklist'),
    ('Planner pulse item 3 (trust) average at Week 12', '>=', 3.5, None, '0.0', 'Project Lead', 'Pulse survey'),
    ('Formal union grievances attributable to the rollout', '<=', 0, None, '0', 'Head of HR', 'HR log'),
]
for i, (t, d, tv, act, fm, own, src) in enumerate(kpis):
    rr = 5 + i
    put(kp, f'A{rr}', i + 1, al=ctr)
    put(kp, f'B{rr}', t)
    put(kp, f'C{rr}', d, al=ctr)
    put(kp, f'D{rr}', tv, f_input, fill_input, fmt=fm, al=ctr)
    if isinstance(act, str):
        put(kp, f'E{rr}', act, f_link, fmt=fm, al=ctr)
    else:
        put(kp, f'E{rr}', act, f_input, fill_input, fmt=fm, al=ctr)
    put(kp, f'F{rr}', f'=IF(E{rr}="","Not measured",IF(C{rr}=">=",IF(E{rr}>=D{rr},"Met","Not met"),IF(E{rr}<=D{rr},"Met","Not met")))', f_bold, al=ctr)
    put(kp, f'G{rr}', own); put(kp, f'H{rr}', src)
klast = 4 + len(kpis)
if DEMO:
    put(kp, f'A{klast + 2}', 'DEMO: the 93% attendance in row 1 is an invented example value.', f_demo, border=False)
kp.conditional_formatting.add(f'F5:F{klast}', CellIsRule(operator='equal', formula=['"Met"'], fill=grn))
kp.conditional_formatting.add(f'F5:F{klast}', CellIsRule(operator='equal', formula=['"Not met"'], fill=red))
widths(kp, {'A': 5, 'B': 62, 'C': 11, 'D': 12, 'E': 12, 'F': 14, 'G': 20, 'H': 22})

order = ['README', 'Dashboard', 'Inputs', 'Stakeholders', 'Interventions', 'Pulse', 'KPIs', 'Settings']
wb._sheets = [wb[n] for n in order]
wb.save(out)
print('saved', out)
