# Shot-Selection Consistency and Clutch Performance in Tennis: A Reliability Warning for Clutch Metrics

*Code, derived data and analysis plans: [repository link supplied in the submission form].*

## 1. Introduction

When a broadcaster says a player "raises their level on the big points," a number is usually behind the claim. Leverage-weighted metrics, descended from Morris's (1977) definition of a point's importance, are the standard way to produce it: weight each point by how much it moves the probability of winning the match (a break point at 5-5 in a deciding set matters far more than 40-0 on serve at 1-0 in the first), then ask whether a player wins more of the high-leverage points than the low-leverage ones. Tennis Abstract publishes such a metric, the Balanced Leverage Ratio (BLR), which compares the importance of the points a player wins with those they lose (Sackmann, 2019), and a 2022 finalist paper at this conference (Seidl and Lucey, 2022) used leverage and momentum to find key moments in women's tennis.

**In plain terms.** A *clutch score* is how much better a player does on the most important points than on the least important. *Reliability* asks whether a score repeats: rate players from half their matches, then again from the other half; a reliability of 0.70 or more means the two rankings mostly agree, and 0 means they agree no better than chance. An *interval* is the span of values the data cannot rule out; the wider it is, the less one number can be trusted. *Entropy* is how hard a player's shot patterns are to predict: a low-entropy player hits the same wing and direction after a given shot almost every time, a high-entropy player mixes them.

**What we contribute.** Before a clutch rating is interpreted it must be shown to be reliably measurable, a prerequisite that, to our knowledge, tennis analytics has not tested. We provide the first reliability audit and stabilisation table for tennis clutch metrics, from serve to shot level, with a positive control and a deciding-set test (Table 2), plus estimates of how large real clutch differences are, how many charted matches a rating needs, and what it can say about individual players. **What we find.** In Match Charting Project data for 91 ATP and 55 WTA players, differences in clutch are small and too noisy to rate individual players.

- **No rating is reliable.** None reaches the 0.70 reliability criterion, whether built on serve points, return points, rally points or the errors and winners of every shot hit (Figure 1). Tennis Abstract's BLR is no better. The test is not the obstacle: differences of 4 points between players, added artificially to the real data, would pass it.
- **Real differences are small.** About 2 points of point-win rate on serve (one standard deviation, the typical gap between a player and the average; worth 0.5 to 5 points of match-win probability), about the size of the noise on one player's score, and at most about 1.2 points on return.
- **What is stable is specific to shots.** On ATP, errors, winners and forehand errors on high-leverage points persist from earlier to later matches beyond overall ability. But different indicators do not pick out the same players, and the scores do not predict who wins deciding sets in other matches.
- **Named players are uncertain.** A reliable return rating would need about 550 charted matches; Carlos Alcaraz, despite 222 matches, ranks 32 of 91 on return clutch (95% interval 14 to 64).
- **Entropy.** It shows no detectable relationship with clutch (on ATP a large relationship is ruled out; on WTA return nothing is).

We recommend that any clutch rating be published with its own split-half reliability.

The primary question is whether these metrics can be measured reliably; a secondary one, which the audit makes testable, is whether shot-selection predictability predicts clutch performance. Commentary contrasts flair players such as Carlos Alcaraz with metronomic ones such as Jannik Sinner, implying that unpredictability pays. A null result (no relationship found) is only as informative as the measurement behind it, so we lead with reliability.

![Split-half reliability of the entropy predictor and every clutch outcome, ATP and WTA](../results/figures/reliability_overview_figure.png)

**Figure 1.** At a glance: how reliably each measure can be measured. Dots are the median split-half reliability over 1,000 random splits of each player's matches into halves, lines the 95% range, the dashed line the 0.70 criterion (shaded: reliable). Only entropy (diamond, original split only) clears it; the pooled ratio (hollow) is exploratory.

## 2. Related work

Recursive win-probability models following Morris (1977) are standard (Klaassen and Magnus, 2003; Barnett and Clarke, 2005; Newton and Keller, 2005). Klaassen and Magnus (2001) showed that points are close enough to independent that a constant server point-win probability is a reasonable approximation, which we use and test. Cramer (1977) asked whether a baseball batter who is clutch in one season stays clutch in the next and found that largely he does not. Individual differences are untested in this literature: leverage metrics such as BLR have not been checked for reliability, break-point rates are quoted without stability analysis, and pressure studies (Cohen-Zada et al., 2017; De Paola and Scoppa, 2017) estimate average effects. We use Spearman-Brown split-half reliability and empirical-Bayes shrinkage (Efron and Morris, 1975).

## 3. Data and methods

**Data.** We use the Match Charting Project (Sackmann), crowd-sourced point-by-point data with shot-level notation (CC BY-NC-SA 4.0). The pools are every ATP player with at least 40 charted matches (n = 91; median 74 matches, 1.13 million points) and every WTA player with at least 40 (n = 55; median 64, 426,000 points). The repository (Appendix) holds the data, code and supplementary tables S1 to S24 cited below.

**Shot-selection consistency.** Conditional normalized Shannon entropy measures how unpredictable a player's shot choice is given the preceding shot, from the 6-by-6 matrix (forehand and backhand by three directions) of shot-to-shot transition probabilities, scaled to [0, 1]; lower means more predictable, higher harder to guess. It is nearly uncorrelated with net-play rate, drop-shot rate, serve direction and return depth (|r| at most 0.17).

**Leverage and clutch.** Leverage comes from a recursive win-probability engine with a constant server point-win probability (the chance the server wins any point; p = 0.65 primary; four sensitivity variants: p = 0.60, p = 0.70, a tiered p, and tour-specific empirical values of 0.644 ATP and 0.573 WTA). For each player and role (serve or return), the **quartile clutch score** is the point-win rate in the top leverage quartile minus the rate in the bottom quartile (Figure 2; a continuous leverage slope is tested in Section 4.2). The **leverage ratio** (LR) is the mean leverage of points won divided by that of points lost; the faithful **BLR** is (LR serve + LR return) / 2, as Tennis Abstract defines it, and the **pooled LR** applies the ratio to serve and return points together. We test career-aggregated BLR only, so the per-match BLR Tennis Abstract publishes can only be less reliable.

![How a high-leverage point and the clutch score are defined](../results/figures/leverage_explainer_figure.png)

**Figure 2.** What a high-leverage point is. (a) Leverage is how much winning rather than losing a point moves the server's chance of winning the match, in percentage points (pp), here for three match situations (best of three, 65% serve-point win probability; grey: break points). (b) Leverage over every ATP point in the pool; the clutch score is the win rate on the top-quarter points (blue) minus that on the bottom-quarter points (orange).

**All-shot outcomes.** Serve and return are only the first two shots of a point. We classify each point by where it ended (serve-, return- or rally-decided), attribute each shot to its hitter, and build outcomes under the same leverage quartiles: the rally-point clutch score, unforced errors and winners per shot hit, signed so that higher means better on high-leverage points, errors by forehand, backhand, slice and net-game shots, and double faults and aces per serve point (labelled R1 to R9 in the supplement), all specified before computing.

**Reliability.** A tour's matches are sorted by date and assigned alternately to halves A and B, so career drift is not mistaken for noise. The split-half correlation across players is Spearman-Brown corrected (the standard adjustment for having halved the data) to full length, with Fisher z intervals. We use 0.70, the common minimum for group-level comparisons, as the threshold; decisions about individuals are usually held to 0.90 or more (Nunnally and Bernstein, 1994), so 0.70 is lenient for the claims at issue (at 0.50, ATP serve clutch and the all-shot error and winner outcomes would pass, but return clutch fails any threshold above 0.3 and at 0.90 nothing passes). Because one split is one draw, we repeat the analysis over 1,000 random balanced splits per tour (entropy: original split only) and call an outcome reliably measured only if its median is at least 0.70 and at least 95% of splits are.

## 4. Are clutch metrics reliable?

### 4.1 Serve, return and the pooled ratio

**Table 1.** Split-half reliability (Spearman-Brown corrected), the correlation across players between two halves of their matches: the alternating-by-date original split, and the median and 95% range over 1,000 random balanced splits. Entropy is recomputed in each half, on the original split only. Bold: the one clutch measure whose random-split median exceeds 0.70 (the exploratory ATP pooled ratio).

| Measure | ATP original | ATP random splits | WTA original | WTA random splits |
|---|---|---|---|---|
| Conditional entropy | 0.925 | original split only | 0.897 | original split only |
| Serve clutch (quartile) | 0.572 | 0.532 [0.343, 0.674] | 0.578 | 0.410 [0.107, 0.611] |
| Return clutch (quartile) | 0.231 | 0.241 [−0.058, 0.462] | 0.055 | 0.267 [−0.089, 0.538] |
| BLR (faithful) | 0.460 | 0.537 [0.353, 0.664] | 0.206 | 0.294 [−0.021, 0.557] |
| Pooled LR | 0.683 | **0.761 [0.679, 0.831]** | 0.443 | 0.449 [0.209, 0.641] |

**Entropy is reliably measured on both tours; the clutch scores are not, and the problem is worst on return.** Serve, return and BLR (no better than serve) fall below 0.70 in at least 99% of random splits on both tours (Figure S3 shows the original split); Table 1 gives both the original split and the random-split medians.

![Split-half reliability against the size of a planted true difference between players](../results/figures/positive_control_figure.png)

**Figure 3.** Positive control: could the test detect real differences? Stable differences of known size (horizontal axis, in percentage points between players) are added to the real design and the test re-run; lines are the median reliability, bands the 95% range, the dotted line the 0.70 criterion, and hollow markers the real data. Noise is binomial only, so the curves are upper bounds (Table S15).

**Could the pipeline detect real clutch?** Yes, for larger differences. In the positive control (Figure 3, Table S15) the criterion is met at a true standard deviation of 4 points on ATP (WTA: 4 to 6), about twice the estimated serve spread and three times the return spread; for scale, ordinary serve-point win rates differ between players with a standard deviation of 3.0 points on ATP and 1.9 on WTA (Table S22). At the estimated spreads the simulation reproduces the observed reliabilities within 0.09.

**Pooling serve and return points into one ratio behaves differently.** On ATP it is the one typically acceptable measure (median 0.76; 93% of random splits at or above 0.70); on WTA it is 0.45 and below 0.70 in 99.6% of splits. It answers whether a player wins more of the most important points overall but cannot support role-level claims, and it is reliable but not validated: it relates to general strength (r with overall point-win rate −0.22 ATP, −0.47 WTA). We found it after seeing the other results, on one tour, so it is exploratory.

### 4.2 Attempted fixes

**No fix rescues the scores** (Tables S5, S9 to S14; summary in Table S23). A continuous leverage slope, adjustment for surface, best-of-5, match date and opponent, empirical-Bayes shrinkage and a chronological split leave serve and return reliability between 0.10 and 0.62 on both tours, none reaching 0.70.

Shrinkage (pulling each player's score toward the pool average in proportion to its noise) raises every original-split reliability (Table S23), and for rally outcomes it lifts ATP winner clutch to 0.74 and WTA unforced-error clutch to 0.71, but only 79% and 55% of splits reach 0.70, short of our 95% rule (Table S9).

**Surface, opponent, time and selection do not explain it.** Adjusting for surface, best-of-5, match date and opponent strength leaves scores almost unchanged (correlation with the raw score 0.96 to 1.00). Pools of 20 to 80 charted matches raise ATP serve reliability from 0.29 to 0.68 with the length of the record, but none meets the criterion; tournament-blocked splits and Grand Slam matches alone change nothing (Table S14).

**Break-point rates, the statistics broadcasters quote most, fare no better.** Conversion and save are the shares of break-point return and serve points won, and the clutch differential subtracts the player's rate on other points in that role. On ATP the raw rates are borderline (0.72 save, 0.73 conversion) but mostly measure general ability; the clutch-specific part is not reliable (0.34, 0.23), and on WTA even the raw rates fall below 0.70 (Table S4).

### 4.3 Beyond serve and return: every shot

**No outcome on any shot meets the criterion.** About two thirds of points are decided in the rally (Table S8), so Figure S1 applies the same test to the all-shot outcomes of Section 3 (Table S7). The best are built on every shot hit: unforced-error clutch reaches 0.60 on ATP and 0.50 on WTA, winner clutch 0.58 and 0.47, and at most 4.2% of random splits reach 0.70.

**By shot type the forehand leads.** Forehand errors are the most reliable shot-level outcome (0.49 ATP, 0.41 WTA), backhand errors less (0.32, 0.22). Forehand winners lead again and short rallies beat long ones, but none reaches the criterion (Table S20).

### 4.4 What is stable, and does it converge?

**Is the stable part more than ability? Partly, on ATP.** Holding the early overall rate fixed leaves the early-to-late correlation almost unchanged for rally points, errors, winners and forehand errors (partial correlations, i.e. after removing overall ability, 0.29 to 0.50; Table S17). Serve narrowly misses the significance bar adjusted for the number of tests (p = 0.010 against 0.007) and return is not stable. On ATP, how a player's errors and winners change on high-leverage points is a stable habit, not just ability; on WTA only winners clear the bar.

**Do different indicators pick out the same players? Largely not.** Of 21 cross-time correlations among the seven clutch scores, one passes the adjustment for many tests on ATP (all-shot errors with forehand errors, which overlap by construction) and none on WTA. Stable differences belong to a role or a shot, not to one general trait, though stabilities of 0.1 to 0.5 weaken every cross-time correlation, so a small common trait cannot be ruled out.

### 4.5 Does clutch predict winning?

**No: the scores do not predict deciding-set results.** We tested the scores against results they never saw: each player's deciding-set matches and tiebreak sets in tour-level matches outside the charted sample, against what the player's Elo rating (a running strength rating), built without those sets, predicts (Table S18). A standard deviation of serve clutch goes with +0.5 percentage points of deciding-set win probability on ATP [95% interval −0.7, +1.8] and −0.1 on WTA [−1.7, +1.5], indistinguishable from zero: a higher clutch score does not measurably make a player likelier to win a final set than their strength predicts, and the composite of all seven clutch scores does no better (+1.0 [−0.2, +2.3] on ATP).

If the serve spread we measured carried over to deciding sets, a player one standard deviation higher would win 4.6 to 9.2 percentage points more often on ATP (3.8 to 7.7 on WTA); the intervals above exclude that. A null cannot separate true absence from a smaller effect hidden by noise or by Elo and sample mismatch, but it rules out an effect of the size our measured spread implies. Deciding-set performance itself is partly stable (split-half 0.20 ATP, 0.53 WTA): some players win deciding sets more than their strength predicts, but the clutch scores do not identify them.

## 5. Does shot-selection entropy predict clutch?

### 5.1 Tests

**Entropy does not predict clutch on either tour.** Table S16 gives each correlation, the outcome's reliability and the corrected bound (Section 5.2). No correlation survives Bonferroni correction (a stricter bar when many tests are run), and the smallest nominal p, 0.056 (WTA serve), does not survive Spearman re-testing or dropping its three most influential players (p = 0.20). The null also holds across five leverage variants, era and surface confounds, four secondary style predictors and the pooled tours (n = 146; Table S3).

### 5.2 What the null can and cannot rule out

The bound (an equivalence test, TOST) is the largest true correlation the data cannot rule out with 95% confidence: 0.30 means entropy would explain at most 9% of true clutch, near 1 that nothing can be ruled out.

Pools are well powered (likely to detect a real effect) for medium effects (correlation r of 0.3 or more) but not small ones (WTA alone, 61%; Table S3). Bounds are corrected for measurement error (Figure S2, Table S2). For ATP the claim survives, loosened: bounds of 0.28 to 0.43 across serve, return, rally points, winners and errors. For WTA they are informative only for the shot-level outcomes (0.38 to 0.41) and loose for serve, rally points and return (0.61 to 0.82; Table S16).

## 6. What the unreliability means in practice

### 6.1 Data needed, true spread, and what it is worth

These are derived projections and descriptive uncertainty, not new hypothesis tests. If a measure has full-length reliability ρ, the Spearman-Brown prophecy gives the multiple of data needed to reach a target ρ\*: k = ρ\*(1 − ρ) / (ρ(1 − ρ\*)), applied to each tour's median charted matches (ATP 74, WTA 64). A variance decomposition (splitting differences between players into real differences and noise) gives the standard deviation of players' true clutch scores, to compare with the typical standard error on one player's score (Table 2).

**Table 2.** Stabilisation table. "Matches needed" is the charted matches a rating needs to reach reliability 0.70 (range from the reliability's 95% range; "unbounded": lower limit zero or negative). True SD is the standard deviation across players of true, noise-free clutch, in percentage points (pp; † the interval reaches zero); noise SE is how far one player's score typically sits from its true value; the last column is one true SD times the summed leverage per match of the bottom (low end) and top (high end) quartile (Tables S6, S9).

| Tour, role | Median reliability | Matches needed [95% range] | True SD, pp | Noise SE, pp | Match-win pp per true SD |
|---|---|---|---|---|---|
| ATP serve | 0.53 | 152 [83, 331] | 2.15 | 1.74 | 0.5 to 5 |
| ATP return | 0.24 | 544 [201, unbounded] | 1.22 | 1.74 | 0.3 to 3 |
| ATP rally points | 0.44 | 223 [116, 618] | 1.62 | 1.71 | 0.5 to 6 |
| WTA serve | 0.41 | 215 [95, 1,246] | 1.88 | 2.08 | 0.4 to 4 |
| WTA return | 0.27 | 411 [128, unbounded] | 1.31† | 2.07 | not detectable |
| WTA rally points | 0.25 | 445 [141, unbounded] | 1.06† | 1.87 | not detectable |

**Data needed.** An acceptable ATP return-clutch score needs about 550 matches (95% range 200 to unbounded, i.e. possibly far more), 7 to 8 times the median player's 74; errors and winners need 120 to 170 (Table S9).

**True spread: real but small.** On serve the true standard deviation is about 2 percentage points: a player one standard deviation above average wins about 2 points more of their most important serve points (the top quarter by leverage), relative to their least important ones (the bottom quarter), than the typical player does. That is as large as the noise on one player's score and about 70% of the spread in ordinary ATP serving ability (Table S22); on return it is at most about 1.2 points against 1.7 to 2.1 of noise, and for WTA return the interval reaches zero; for unforced-error and winner clutch it is 0.6 to 0.8 points per shot (Table S9). Three other estimators agree, against 3.6 to 4.7 points of match-to-match variation in a player's own clutch (Tables S6, S12).

**What it is worth.** In tennis terms, a typical ATP player plays about 21 top-quartile serve points per match, so one true standard deviation of serve clutch is about 0.45 of a point per match (0.26 on return). In win-probability terms, a shift of d in the win rate on a set of points changes match-win probability by d times their summed leverage; the median ATP player has about 2.4 units of top-quartile serve leverage per match (a point worth 0.1 moves match-win probability by 10 points) but only 0.2 in the bottom quartile, so one true standard deviation of serve clutch is worth from about 0.5 points of match-win probability (all from the bottom quartile) to about 5 (all from the top); 5 points would turn a 50-50 match into 55-45, while 0.5 is barely perceptible.

**How often is a label right? Far from always.** A player placed in the top quarter of ATP serve clutch (the "top-quartile label") truly belongs there about 62% of the time (25% by chance; of the 23 or so players in the top quarter of 91, about 14 belong and 9 do not, and on return about 11 of 23), and a fresh record of the same length puts half of them there again. For ATP return the figures are 48% and 35%, for all-shot errors 65% and 54%, and even at our 0.70 criterion a label would be right only 71% of the time (Figure 4b, Table S21; a projection that treats each score as true ability plus random noise). A model-free check agrees: over 1,000 random splits, 48% of the ATP players in the top quartile of serve clutch in one half were in it again in the other (35% on return, 52% for all-shot errors), at or above the projection's 41%, 31% and 44%, so the projection is if anything conservative; WTA shares are also inside its range (Table S22). The ratings sort players into broad groups but cannot name individuals.

![Rank intervals for the nine most charted ATP players and how often a top-quartile label is right](../results/figures/interpretation_figure.png)

**Figure 4.** What the unreliability means for individuals. (a) Each ATP player's clutch rank (dot; 1 = most clutch of 91) with its 95% bootstrap interval (bar), for the nine most charted players (charted matches in brackets). (b) How often a player labelled top quartile on a clutch score truly belongs there (projection; whiskers: 95% range of the reliability estimate), against 25% by chance and the cases of reliability 0.70 and 0.90 (hatched).

### 6.2 How uncertain is a named player's rank?

Because about 70% of ATP matches are between two pool players, we use a bootstrap that resamples matches (B = 2,000; each match gives the same draw count to both players), re-estimates quartile thresholds and re-ranks all players in every replicate (Figure 4a; Figure S4 shows the whole pool); interval widths differ by under 6% from a player-level bootstrap (Table S24).

The data do not support the narrative that motivated this study, and thin charting is not why: Alcaraz (222 charted matches) and Sinner (298) are among the nine most charted in the pool. Alcaraz's return-clutch rank is 32 (95% interval 14 to 64) and Sinner's is 57 (33 to 80); on serve both sit mid-pool with intervals about as wide (Figure 4a). Only Djokovic and Federer have intervals clearly below the pool mean, and even theirs span 23 to 31 ranks.

In short, these ratings can separate an extreme from the middle of the pool, not neighbours from one another. Across the pool the typical 95% rank interval spans 52 (serve) to 64 (return) of 91 ranks on ATP, and only 21 serve-clutch intervals exclude the pool mean (8 on return, close to the 4.5 chance alone would give).

## 7. Discussion

**Reliability and the null.** A reliable predictor paired with an unreliable outcome gives a null whether or not a true relationship exists. ATP's null remains informative (at most 0.3 standard deviations of true clutch per standard deviation of entropy; Section 5.2), WTA return's does not. Our predictor covers groundstroke wing and direction only. The flair narrative finds no support here; it is not refuted.

## 8. Limitations and deviations

- **Selected, observational data.** The Match Charting Project is crowd-sourced, the pool is mostly elite, and charted matches favour Grand Slams rather than sampling a career at random. A biased sample limits generalisation but does not by itself lower split-half reliability, and even the most charted players stay noisy (Section 6.2).
- **Coding and external data.** Shot-level outcomes depend on charters' coding (hitter parity 95% to 97%), and the deciding-set test on an Elo expectation and a third-party copy of the results.
- **Model assumptions.** Leverage uses a constant server point-win probability (13 of 91 players on serve and 19 of 91 on return differ in sign between p = 0.60 and p = 0.70). A clutch score is descriptive, not a causal effect of pressure.
- **Estimation.** One split is one draw; corrected bounds treat reliabilities as fixed (Table S2); many reliability comparisons carry no multiplicity correction, so the conclusion rests on the pattern; Fisher intervals and cross-player correlations treat players as independent, though about 70% of ATP matches pair two pool players.
- **Provenance and plans.** The plans are self-registered and the ATP clutch file was regenerated after its script was lost; details are in the Appendix and Table S24.

## 9. Conclusion

Our audit finds that role-specific leverage-weighted clutch scores and Tennis Abstract's BLR are too unreliable to support claims about individual players, and the problem extends to every shot. The reason is size, not absence: true differences are real on serve and, on ATP, in errors, winners and forehand errors beyond ability, but about the size of the noise on one player's score. One pooled ATP ratio is a lead, not a rating: exploratory and not validated. Separately, entropy shows no detectable relation to clutch (on ATP a large relationship is ruled out, on WTA return it is not).

**For analysts, coaches and academies.** Table 2 is a stabilisation table, like the sample-size tables baseball analysts publish: roughly 150 charted matches on serve and 550 on return before a rating reaches our 0.70 standard (two halves of a player's record then mostly agree on the ranking). (1) *Rating:* cite a named player's rank only with its interval, and only when the whole interval lies above or below the pool average; do not call a player clutch or choke from a season of numbers. (2) *Scouting:* return clutch is the least repeatable score; the most repeatable high-leverage habits are shot-level, above all forehand errors and winners on ATP, and need 120 to 200 charted matches per player and a margin of error. (3) *Monitoring:* a typical ATP player faces only about 21 top-quartile serve points a match, so a within-player tracker of error and winner rates on high-leverage points, the forehand first, needs many matches (120 to 200). These are readings of the results, not tested methods: the data say nothing about which tactics work on high-leverage points, and the next study should follow players across full careers (repeatability may owe much to data volume, Table S19).

## References

- Barnett, T., and Clarke, S. R. (2005). Combining player statistics to predict outcomes of tennis matches. *IMA Journal of Management Mathematics*, 16(2), 113-120.
- Cohen-Zada, D., Krumer, A., Rosenboim, M., and Shapir, O. M. (2017). Choking under pressure and gender: Evidence from professional tennis. *Journal of Economic Psychology*, 61, 176-190.
- Cramer, D. (1977). Do clutch hitters exist? *Baseball Research Journal* (Society for American Baseball Research).
- De Paola, M., and Scoppa, V. (2017). Gender differences in reaction to psychological pressure: Evidence from tennis players. *European Journal of Work and Organizational Psychology*, 26(3), 444-456.
- Efron, B., and Morris, C. (1975). Data analysis using Stein's estimator and its generalizations. *Journal of the American Statistical Association*, 70(350), 311-319.
- Klaassen, F. J. G. M., and Magnus, J. R. (2001). Are points in tennis independent and identically distributed? Evidence from a dynamic binary panel data model. *Journal of the American Statistical Association*, 96(454), 500-509.
- Klaassen, F. J. G. M., and Magnus, J. R. (2003). Forecasting the winner of a tennis match. *European Journal of Operational Research*, 148(2), 257-267.
- Morris, C. (1977). The most important points in tennis. In S. P. Ladany and R. E. Machol (Eds.), *Optimal Strategies in Sports* (pp. 131-140). North-Holland.
- Newton, P. K., and Keller, J. B. (2005). Probability of winning at tennis I. Theory and data. *Studies in Applied Mathematics*, 114(3), 241-269.
- Nunnally, J. C., and Bernstein, I. H. (1994). *Psychometric Theory* (3rd ed.). McGraw-Hill.
- Sackmann, J. (2019). Roger Federer wasn't clutch, but he was almost clutch enough. Tennis Abstract blog, July 2019 (defines the Balanced Leverage Ratio). tennisabstract.com/blog/?p=3666.
- Sackmann, J. et al. Match Charting Project, data pinned at commit 2c59eef (2026-05-25). github.com/JeffSackmann/tennis_MatchChartingProject (CC BY-NC-SA 4.0).
- Seidl, R., and Lucey, P. (2022). Live counter-factual analysis in women's tennis using automatic key-moment detection. MIT Sloan Sports Analytics Conference (Stats Perform).

## Appendix: Disclosures, data and reproduction

**Provenance and plans.** The self-registered plans cannot be independently ordered: the primary entropy hypothesis and the WTA replication have preserved commits dated 2026-07-07, the public history was squashed on 2026-09-23, and the November plans followed earlier results (`docs/combined/preregistration_timeline.md`). Two plans changed after a first run (Tables S12, S13), some checks were seen in validation runs first, and the player-level bootstrap missed its pre-registered bias tolerance. The script that generated the committed ATP clutch table was lost; regenerating it from raw data moves no Section 5 correlation by more than 0.005 (Table S24).

**Bugs.** Five issues are written up in `docs/` with their effects, including a shot-parsing bug that inverted hitter labels (now guarded by a parity check).

**Data.** Match Charting Project (Sackmann et al.), commit `2c59eef194967e688b69e73df344184a06322cd8` (2026-05-25), CC BY-NC-SA 4.0. Raw files are checked against `DATA_MANIFEST.csv`; the README lists the commands and dated plans are in `docs/`. Section 4.5 uses Sackmann's ATP and WTA match files (CC BY-NC-SA 4.0) from an archival mirror (`Aneeshers/tennis-sackmann-archive`, commit `83733587353df8a41f2fd4f516147d5aa83f5a8d`), because the upstream repositories were no longer reachable.
