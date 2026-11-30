"""Draw the stakeholder map (influence vs interest) used in the report.

Usage:  python tools/make_stakeholder_map.py [output_png]

Ratings are the plan's working assumptions (no case pack was supplied) and
match the Stakeholders sheet of the tracker. Where two groups share the same
ratings, points are nudged apart so both stay visible.
"""
import os
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

# name, interest (x), influence (y), current attitude, priority index, plot nudge (dx, dy), label offset (pts), ha
groups = [
    ("Planners",             5, 4, -2, 80, (0.0, 0.0),    (24, 0),    'left'),
    ("Plant heads",          5, 5, -1, 75, (0.0, 0.0),    (24, 0),    'left'),
    ("Sales",                4, 4, -1, 48, (-0.22, 0.2),  (-22, 14),  'right'),
    ("Procurement",          5, 3,  0, 30, (0.0, 0.0),    (22, 0),    'left'),
    ("Shop floor\nand union", 4, 3, 0, 24, (-0.25, 0.1),  (-4, -30),  'center'),
    ("Board",                3, 5,  1, 15, (0.0, 0.0),    (18, 0),    'left'),
    ("Yarn supplier",        3, 3,  0, 18, (0.0, 0.0),    (-20, 0),   'right'),
    ("Finance",              4, 4,  1, 16, (0.22, -0.2),  (0, -22),   'center'),
    ("IT",                   4, 3,  1, 12, (0.25, -0.1),  (16, -4),   'left'),
]
colour = {-2: '#C00000', -1: '#ED7D31', 0: '#A6A6A6', 1: '#70AD47'}
label = {-2: 'Resistant (-2)', -1: 'Sceptical (-1)', 0: 'Neutral (0)', 1: 'Supportive (+1)'}

fig, ax = plt.subplots(figsize=(8.4, 6.4), dpi=170)
ax.set_xlim(1.6, 6.4); ax.set_ylim(1.7, 5.75)
ax.axvline(3.5, color='#7F7F7F', lw=1, ls='--'); ax.axhline(3.5, color='#7F7F7F', lw=1, ls='--')
qk = dict(fontsize=10, color='#1F3864', fontweight='bold', alpha=0.55)
ax.text(1.68, 5.62, 'KEEP SATISFIED', ha='left', va='top', **qk)
ax.text(6.32, 5.62, 'MANAGE CLOSELY', ha='right', va='top', **qk)
ax.text(1.68, 1.78, 'MONITOR', ha='left', va='bottom', **qk)
ax.text(6.32, 1.78, 'KEEP INFORMED', ha='right', va='bottom', **qk)

for name, x, y, att, idx, (dx, dy), (ox, oy), ha in groups:
    ax.scatter(x + dx, y + dy, s=idx * 11, color=colour[att], alpha=0.85, edgecolor='white', linewidth=1.5, zorder=3)
    ax.annotate(f"{name} ({idx})", (x + dx, y + dy), xytext=(ox, oy), textcoords='offset points',
                ha=ha, va='center', fontsize=9, color='#222222', zorder=4,
                bbox=dict(fc='white', ec='none', pad=0.6, alpha=0.9))

ax.set_xlabel('Interest in the forecasting project (1 = low, 5 = high)', fontsize=10)
ax.set_ylabel('Influence over its success (1 = low, 5 = high)', fontsize=10)
ax.set_xticks([1, 2, 3, 4, 5]); ax.set_yticks([2, 3, 4, 5])
ax.tick_params(labelsize=9)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.set_title('Stakeholder map: influence vs interest', fontsize=13, fontweight='bold', color='#1F3864', loc='left', pad=12)
handles = [Line2D([0], [0], marker='o', color='w', markerfacecolor=colour[a], markersize=10, label=label[a]) for a in (-2, -1, 0, 1)]
ax.legend(handles=handles, title='Current attitude (assumed)', loc='lower center', bbox_to_anchor=(0.5, -0.27), ncol=4, frameon=False, fontsize=9, title_fontsize=9)
fig.text(0.01, 0.005, 'Bubble area = priority index (influence x interest x attitude gap); numbers in brackets are index values.\n'
         'Groups with identical ratings are nudged apart. Ratings are working assumptions, not interview findings.', fontsize=7.5, color='#595959', ha='left', va='bottom')
fig.tight_layout(rect=(0, 0.05, 1, 1))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'assets', 'stakeholder-map.png')
fig.savefig(out)
print('saved', os.path.normpath(out))
