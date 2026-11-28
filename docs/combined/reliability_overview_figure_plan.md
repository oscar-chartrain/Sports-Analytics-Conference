# Reliability overview figure: plan (self-registered, written 2026-11-27 before the script exists)

Status: written before `src/figures/make_reliability_overview_figure.py` was created. Like the other plans it is
self-registered; its order cannot be independently verified (`docs/combined/preregistration_timeline.md`). This is a
presentation change only: no new analysis, no committed number changes.

## What and why

The page-1 "at a glance" table of random-split median split-half reliabilities is replaced by a dot plot of the same
numbers (ATP and WTA panels, one row per outcome, dot = median, line = 95% range over 1,000 random splits, dashed line at
the 0.70 criterion). The table's information is unchanged; a figure shows at once that every clutch outcome sits below the
criterion and only the entropy predictor sits above it.

## Sources (committed CSVs only)

- Entropy: `results/applications/fix2_corrected_bounds.csv`, column `rel_entropy` (not re-split, so no range).
- Serve, return, BLR (faithful), pooled LR: `results/applications/ext_a_random_splits.csv` (median, p2_5, p97_5).
- Rally points (R1), errors all shots (R2), winners all shots (R3), forehand errors (R4), backhand errors (R5):
  `results/applications/allshots_reliability.csv`.

## Rows (same order as the table it replaces)

Entropy (predictor); serve clutch; return clutch; BLR; rally-point clutch; error clutch, all shots; winner clutch, all
shots; forehand error clutch; backhand error clutch; pooled ratio (exploratory, hollow marker).

## Checks before use (abort if any fails)

The figure script hard-codes the values printed in the table it replaces (to two decimals) and aborts if any plotted
median differs from them. The paper's Figure 1 to 3 become Figure 2 to 4; no figure is removed.

## Not done

No new outcomes, no re-estimation, no change to the 0.70 criterion.
