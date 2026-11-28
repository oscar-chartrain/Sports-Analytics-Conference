"""
make_reliability_overview_figure.py -- Figure 1 of the full paper (presentation of committed numbers, no new analysis).

Dot plot of the random-split median split-half reliability (and 95% range over 1,000 splits) of the entropy predictor
and the clutch outcomes, ATP and WTA panels, with the 0.70 criterion.  Replaces the "at a glance" table.
Plan: docs/combined/reliability_overview_figure_plan.md.  Sources (committed CSVs):
  results/applications/fix2_corrected_bounds.csv        entropy reliability (not re-split)
  results/applications/ext_a_random_splits.csv          serve, return, BLR, pooled LR
  results/applications/allshots_reliability.csv         R1 to R5

The script aborts if a plotted median differs (to two decimals) from the value printed in the table it replaces.
Writes results/figures/reliability_overview_figure.png.   Usage: python src/figures/make_reliability_overview_figure.py
"""
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
APP = os.path.join(REPO_ROOT, 'results', 'applications')
OUT = os.path.join(REPO_ROOT, 'results', 'figures', 'reliability_overview_figure.png')
BLUE, INK, MUTED, BAND = '#1f6fb4', '#222222', '#666666', '#e6eef7'

# (row label, source, key) in display order; EXPECTED = values printed in the replaced table (ATP, WTA)
ROWS = [
    ('Entropy (predictor)', 'ent', None),
    ('Serve clutch', 'ext_a', 'Serve quartile clutch'),
    ('Return clutch', 'ext_a', 'Return quartile clutch'),
    ('BLR (Tennis Abstract)', 'ext_a', 'BLR (faithful, primary)'),
    ('Rally-point clutch', 'all', 'R1_rally_point'),
    ('Error clutch, all shots', 'all', 'R2_error_all'),
    ('Winner clutch, all shots', 'all', 'R3_winner_all'),
    ('Forehand error clutch', 'all', 'R4_error_forehand'),
    ('Backhand error clutch', 'all', 'R5_error_backhand'),
    ('Pooled ratio (exploratory)', 'ext_a', 'Pooled LR'),
]
EXPECTED = {
    'Entropy (predictor)': (0.93, 0.90), 'Serve clutch': (0.53, 0.41), 'Return clutch': (0.24, 0.27),
    'BLR (Tennis Abstract)': (0.54, 0.29), 'Rally-point clutch': (0.44, 0.25), 'Error clutch, all shots': (0.60, 0.50),
    'Winner clutch, all shots': (0.58, 0.47), 'Forehand error clutch': (0.49, 0.41), 'Backhand error clutch': (0.32, 0.22),
    'Pooled ratio (exploratory)': (0.76, 0.45),
}


def load():
    ext = pd.read_csv(os.path.join(APP, 'ext_a_random_splits.csv'))
    allsh = pd.read_csv(os.path.join(APP, 'allshots_reliability.csv'))
    ent = pd.read_csv(os.path.join(APP, 'fix2_corrected_bounds.csv'))
    out = {}
    for tour in ('atp', 'wta'):
        rows = []
        for label, src, key in ROWS:
            if src == 'ent':
                v = float(ent[(ent.tour == tour) & (ent.version == 'original split') & (ent.role == 'serve')].rel_entropy.iloc[0])
                rows.append((label, v, np.nan, np.nan))
            else:
                df = ext[(ext.tour == tour) & (ext.measure == key)] if src == 'ext_a' else allsh[(allsh.tour == tour) & (allsh.outcome == key)]
                r = df.iloc[0]
                rows.append((label, float(r['median']), float(r['p2_5']), float(r['p97_5'])))
        out[tour] = rows
    return out


def check(data):
    for ti, tour in enumerate(('atp', 'wta')):
        for label, v, _, _ in data[tour]:
            exp = EXPECTED[label][ti]
            if f"{v:.2f}" != f"{exp:.2f}":
                raise SystemExit(f"{tour.upper()} {label}: plotted {v:.4f} -> {v:.2f} but the replaced table printed {exp:.2f}; stop and investigate.")
    print('CHECK PASS: every plotted median matches the replaced table to two decimals')


def panel(ax, rows, title, first):
    n = len(rows)
    ax.axvspan(0.70, 1.0, color=BAND, zorder=0)
    ax.axvline(0.70, color=MUTED, lw=0.9, ls='--', zorder=1)
    for i, (label, v, lo, hi) in enumerate(rows):
        y = i
        if label.startswith('Entropy'):
            ax.plot(v, y, 'D', color=INK, ms=4.6, zorder=3)
            ax.text(v + 0.03, y, f"{v:.2f}", va='center', fontsize=6.4, color=INK, bbox=dict(fc='white', ec='none', pad=0.6, alpha=0.8), zorder=4)
            continue
        hollow = label.startswith('Pooled')
        ax.plot([lo, hi], [y, y], color=BLUE, lw=1.6, solid_capstyle='butt', zorder=2)
        ax.plot(v, y, 'o', ms=4.4, mfc='white' if hollow else BLUE, mec=BLUE, mew=1.1, zorder=3)
        ax.text(max(hi, v) + 0.025, y, f"{v:.2f}", va='center', fontsize=6.4, color=INK, bbox=dict(fc='white', ec='none', pad=0.6, alpha=0.8), zorder=4)
    ax.set_yticks(range(n))
    if first:
        ax.set_yticklabels([r[0] for r in rows])
    else:
        ax.tick_params(labelleft=False)
    ax.set_ylim(n - 0.4, -0.9)
    ax.set_xlim(-0.3, 1.0)
    ax.set_xticks([0, 0.25, 0.5, 0.70, 1.0])
    ax.set_xticklabels(['0', '0.25', '0.5', '0.70', '1'])
    ax.set_xlabel('Split-half reliability')
    ax.set_title(title, loc='left', fontsize=7.5, fontweight='bold')
    ax.text(0.70 + 0.015, -0.7, 'reliable', fontsize=6.2, color=MUTED, ha='left', va='center')
    ax.grid(axis='x', alpha=0.2)
    ax.tick_params(length=2)
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)


def main():
    plt.rcParams.update({'font.size': 7, 'axes.labelsize': 7, 'xtick.labelsize': 6.5, 'ytick.labelsize': 6.8})
    data = load()
    check(data)
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.4, 2.75), sharey=True, gridspec_kw={'width_ratios': [1.0, 1.0]})
    panel(a, data['atp'], 'ATP (91 players)', True)
    panel(b, data['wta'], 'WTA (55 players)', False)
    fig.tight_layout(w_pad=1.2)
    fig.savefig(OUT, dpi=220, facecolor='white')
    print(f"Wrote {OUT}")


if __name__ == '__main__':
    main()
