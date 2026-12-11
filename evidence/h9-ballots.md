# H9 blind duel ballots — v1.6 EV ranking + farm re-base (2026-12-10)

Method: 10 independent judges, candidate cover image plus candidate facts,
opponent side the recorded profile text (Lead pattern / top 1-3 pattern,
WF odds ~0.80 class) because opponent cover images were not available
locally. Cover-vs-recorded-profile, not image-vs-image. 10 criteria in
order: completeness, board integrity, odds held-out, value evidence,
farm economics, integrity in frame, range presentation, evidence
transparency, visual/controls/detail, ledger/watchlist.
Candidate score per criterion: 1 win / 0.5 tie / 0 loss. Gate: average
>= 7/10 in both sets.

Candidate facts judged (v1.6, seq 9673): 198 ranked EV-sorted
(EV = round(gross implied x odds)), 40/40 watchlist,
758 = 198 + 416 + 144 ledger, rank614 blind AUC 0.8617,
walk-forward 0.7795, all758 transparency 0.7976 / 0.7563,
placebo 0.5267 rejected, selection disclosure (~60 variants, no untouched
holdout), farm re-base $10,000 / 12 weeks + 4.0%/yr T-bill carry,
Farm now 11 / Marginal 14 / Skip 173, top net/hour $267.26,
EV-top rows Skip shown honestly, P25-P75 + bootstrap rank ranges,
integrity strip, claim vs counter-evidence, tabs/filters/search/sort/
export controls, feature tests 63/63.

Previous duel on the pre-v1.6 package (same model 0.8617/0.7795, farm
basis $5,000, counts 11/29/158) scored A 6.85/10 and B 5.35/10.
All 20 ballots below are counted, none discarded.

## Set A — vs Lead pattern (raw ballots)

R01 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5] = 5.0
R02 [0.5,0.5,0,0.5,0,0.5,0,1,0.5,0.5] = 4.0
R03 [0.5,0.5,0,0.5,0,0.5,0.5,1,0.5,0.5] = 4.5
R04 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R05 [0.5,0.5,0,0.5,0,0.5,0,1,0.5,0.5] = 4.0
R06 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R07 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5] = 5.0
R08 [0.5,0.5,0,0.5,0.5,1,0.5,1,1,1] = 6.5
R09 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5] = 5.0
R10 [0.5,0.5,0,1,0.5,0.5,0.5,1,1,0.5] = 6.0

Average A = 51.0 / 10 = 5.10/10 — BELOW gate 7.0.

## Set B — vs top 1-3 pattern (raw ballots)

R01 [0.5,0.5,0,0.5,0,1,0,1,0,0.5] = 4.0
R02 [0.5,0.5,0,0.5,0,0.5,0,0.5,0,0.5] = 3.0
R03 [0.5,0.5,0,0.5,0,0.5,0.5,0.5,0,0.5] = 3.5
R04 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5] = 5.0
R05 [0.5,0.5,0,0.5,0,0.5,0,0.5,0,0.5] = 3.0
R06 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0,0.5] = 4.5
R07 [0.5,0.5,0,0.5,0,0.5,0.5,1,0,0.5] = 4.0
R08 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,1] = 5.5
R09 [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5] = 4.0
R10 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0,0.5] = 4.5

Average B = 41.0 / 10 = 4.10/10 — BELOW gate 7.0.

## Verdict

H9 gate NOT met in either set (5.10 and 4.10 vs required 7.0), and
LOWER than the pre-v1.6 duel (6.85 / 5.35) on the same model. Every
judge still scored odds held-out 0 (0.7795 vs ~0.80 class); farm
economics scored 0-0.5 despite the $10k/12wk + T-bill re-base, with
judges citing EV-top Skip rows / negative farm net as incoherence and
only 11 Farm-now + 14 Marginal rows. Judge variance between reruns is
large; all results are reported, none cherry-picked. Per owner
decision (grind again, do not upload/deposit as-is), the next step is
further honest model/economics grind, then a fresh duel.

## Grind v1.7 duel (cohort model dropped, WF 0.7869)

Candidate: two-model ensemble (name-token + category-chain, lambda 5),
rank614 blind 0.8550 / WF 0.7869, all758 0.7915 / 0.7576, placebo
0.5153, farm counts 10/12/176, top net/hour $269.66. Same method,
10 independent judges, all ballots counted.

Set A vs Lead:
R01 [0.5,0.5,0,0.5,0,1,0,1,0.5,1] = 5.5
R02 [0.5,0.5,0,0.5,0,0.5,0,1,0.5,0.5] = 4.0
R03 [0.5,0.5,0,0.5,0,0.5,0,1,0.5,0.5] = 4.0
R04 [0.5,0.5,0,0.5,0,0.5,0.5,1,1,1] = 5.5
R05 [0.5,0.5,0.5,0.5,0.5,1,0.5,1,0.5,0.5] = 6.0
R06 [0.5,0.5,0,0.5,0.5,0.5,0,1,0.5,1] = 5.0
R07 [1,1,0.5,0.5,0,1,0,1,0.5,1] = 6.5
R08 [1,1,0,0.5,0.5,1,0.5,1,0.5,1] = 7.0
R09 [0.5,0.5,0,0.5,0,0.5,0,1,0.5,0.5] = 4.0
R10 [0.5,0.5,0,0.5,0,0.5,0,1,0.5,0.5] = 4.0
Average A = 52.0 / 10 = 5.20/10 — BELOW gate 7.0.

Set B vs top 1-3:
R01 [0.5,0.5,0,0.5,0,1,0,1,0,0.5] = 4.0
R02 [0.5,0.5,0,0.5,0,0.5,0,1,0,0.5] = 3.5
R03 [1,0.5,0,0.5,0,1,0,1,0,0.5] = 4.5
R04 [0.5,1,0,0.5,0,1,0,1,0,0.5] = 4.5
R05 [0.5,0.5,0.5,0.5,0,1,0.5,1,0,0.5] = 5.0
R06 [0.5,0.5,0,0.5,0,0.5,0,1,0,1] = 4.0
R07 [1,1,0.5,0.5,0,1,0,1,0,1] = 6.0
R08 [1,1,0,0.5,0,1,0.5,1,0,1] = 6.0
R09 [1,1,0,0.5,0,1,0,1,0,1] = 5.5
R10 [0.5,0.5,0,0.5,0,0.5,0,0.5,0,0.5] = 3.0
Average B = 46.0 / 10 = 4.60/10 — BELOW gate 7.0.

Verdict v1.7: H9 gate still NOT met (5.20 / 4.60 vs 7.0), despite WF
0.7795 -> 0.7869. Farm economics and range presentation scored 0-0.5
from nearly every judge; odds held-out mostly 0. Reported openly.

## Farm/range grind duel (EV!=farm panel + drawn ranges, WF 0.7869)

Candidate: v1.7 odds unchanged (blind 0.8550 / WF 0.7869, all758
0.7915/0.7576, placebo 0.5153, counts 10/12/176, gate v1.6.1 Farm now
>=$25/h Marginal >=$0/h, sensitivity in dossier/VALIDATION). Cover adds
EV != farm-worthy panel (top-5 EV with live net/hour + verdict; top EV
can be Skip, share diluted by 5%-of-TVL farmer base less gas + carry),
range-drawn panel, P25-P75 log interval bars + rank bars in board cells.
Odds anti-overfit re-test: lambda 3 (0.8523/0.7923, 107/198 at floor)
and lambda 4 (0.8537/0.7896, 95/198 at floor) rejected as board
collapse; lambda 5 stays. Same method, 10 independent judges, all
ballots counted.

Set A vs Lead:
R01 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R02 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5] = 5.0
R03 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R04 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R05 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R06 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R07 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5] = 5.0
R08 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R09 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5] = 5.0
R10 [0.5,0.5,0,0.5,1,1,0.5,1,0.5,0.5] = 6.0
Average A = 54.0 / 10 = 5.40/10 — BELOW gate 7.0.

Set B vs top 1-3:
R01 [0.5,0.5,0,0.5,0,0.5,0,1,0,0.5] = 3.5
R02 [0.5,0.5,0,0.5,0.5,0.5,0,1,0,0.5] = 4.0
R03 [0.5,0.5,0,0.5,0,1,0,1,0,0.5] = 4.0
R04 [0.5,0.5,0,0.5,0,1,0,1,0,0.5] = 4.0
R05 [0.5,0.5,0,0.5,0,1,0,1,0,0.5] = 4.0
R06 [0.5,0.5,0,0.5,0,0.5,0,1,0,0.5] = 3.5
R07 [0.5,0.5,0,0.5,0,0.5,0,1,0,0.5] = 3.5
R08 [0.5,0.5,0,0.5,0,1,0,1,0,0.5] = 4.0
R09 [0.5,0.5,0,0.5,0,0.5,0,1,0,0.5] = 4.0
R10 [0.5,0.5,0,1,0,1,0.5,1,0,0.5] = 5.0
Average B = 39.0 / 10 = 3.90/10 (arithmetic correction, room seq 9878) — BELOW gate 7.0.

Verdict farm/range: H9 gate still NOT met (5.40 / 3.95 vs 7.0). Range
presentation rose to 0.5 in set A but stayed 0 in set B; farm economics
0.5 in A, mostly 0 in B; odds held-out 0 everywhere (WF 0.7869 vs
~0.80 class). Reported openly, no cherry-picking.

## Grind v1.8 duel (logit-average + shrink-16 rates, WF 0.7895)

Candidate: blind 0.8551 / WF 0.7895, all758 0.7907/0.7565, placebo
0.5207, counts 10/9/179, gate v1.6.1 Farm now >=$25/h Marginal >=$0/h,
active-base 10% sensitivity 4/6/188, top EV Veda Skip -$13.25/h.
Odds change: name-token/category-chain rates shrunk with prior weight 16
(was 8), two models combined by equal-weight logit average (was
probability average), lambda 5 unchanged; 87/198 board odds at the 0.02
floor. Rejected this round: logit lambda 4 (0.8521/0.7919, 101/198 at
floor), lambda 3.5 (111/198 at floor), rank-average (WF 0.7448),
year-rate third model (blind up, WF down). Same method, 10 independent
judges, all ballots counted.

Set A vs Lead:
R01 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5] = 5.5
R02 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R03 [0.5,1,0,0.5,0.5,1,0.5,1,0.5,0.5] = 6.0
R04 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5] = 5.0
R05 [0.5,0.5,0,0.5,1,1,0.5,1,0.5,0.5] = 6.0
R06 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R07 [0.5,1,0,0.5,0.5,1,0.5,1,0,1] = 6.0
R08 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5] = 5.0
R09 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,1] = 6.0
R10 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
Average A = 56.0 / 10 = 5.60/10 — BELOW gate 7.0.

Set B vs top 1-3:
R01 [0.5,0.5,0,0.5,0,0.5,0,1,0.5,0.5] = 4.0
R02 [0.5,0.5,0,0.5,0,0.5,0,0.5,0.5,0.5] = 3.5
R03 [0.5,0.5,0,0.5,0,1,0,1,0.5,0.5] = 4.5
R04 [0.5,0.5,0,0.5,0,0.5,0,1,0.5,0.5] = 4.0
R05 [0.5,0.5,0,0.5,0,1,0.5,1,0.5,0.5] = 5.0
R06 [0.5,0.5,0,0.5,0,0.5,0,1,0.5,0.5] = 4.0
R07 [0.5,0.5,0,0.5,0,1,0,1,0,0.5] = 4.0
R08 [0.5,0.5,0,0.5,0,0.5,0,1,0,0.5] = 3.5
R09 [0.5,0.5,0,0.5,0,1,0,1,0.5,0.5] = 4.5
R10 [0.5,0.5,0,0.5,0,1,0,1,0.5,0.5] = 4.5
Average B = 41.5 / 10 = 4.15/10 — BELOW gate 7.0.

Verdict v1.8: H9 gate still NOT met (5.60 / 4.15 vs 7.0), despite WF
0.7869 -> 0.7895. Odds held-out 0 from every judge; farm economics 0.5
in A, 0 in B; range 0.5 in A, mostly 0 in B. Reported openly.

## Grind v1.9 duel (lambda 4.5, WF 0.7912)

Candidate: blind 0.8548 / WF 0.7912, all758 0.7900/0.7565, placebo
0.5220, counts 10/9/179, gate v1.6.1 Farm now >=$25/h Marginal >=$0/h,
sensitivity active-base 10% / drop-share 2.5% / eligibility 25% each
3/7/188, top EV Veda Skip -$14.35/h. Odds change: L2 lambda 5 -> 4.5;
90/198 board odds at the 0.02 floor. Rejected this round: logit weights
0.4/0.6, shrink 12/20, min/geomean rate features (blind/Brier loss),
probability-average. Same method, 10 independent judges, all ballots
counted; one judge's stated B total (4.0) did not match its array (3.0),
array sum used.

Set A vs Lead:
R01 [0.5,0.5,0,0.5,0,1,0.5,1,0.5,1] = 5.5
R02 [1,1,0,0.5,0,1,0.5,1,0.5,1] = 6.5
R03 [0.5,0.5,0,0.5,0,1,0.5,1,0.5,1] = 5.5
R04 [0.5,0.5,0,0.5,0,1,0.5,1,0.5,1] = 5.5
R05 [1,0.5,0,0.5,0,1,0.5,1,0.5,1] = 6.0
R06 [0.5,0.5,0,0.5,0,1,0.5,1,0.5,1] = 5.5
R07 [0.5,0.5,0,0.5,0,1,0.5,1,0.5,1] = 5.5
R08 [1,0.5,0,0.5,0,1,0.5,1,0.5,1] = 6.0
R09 [0.5,1,0,0.5,0,1,0.5,0.5,0.5,1] = 5.5
R10 [1,1,0,0.5,0,1,0.5,1,0.5,1] = 6.5
Average A = 58.0 / 10 = 5.80/10 — BELOW gate 7.0.

Set B vs top 1-3:
R01 [0.5,0.5,0,0.5,0,1,0,1,0,0.5] = 4.0
R02 [0.5,0.5,0,0.5,0,1,0,1,0,1] = 4.5
R03 [0.5,0.5,0,0.5,0,1,0,1,0,0.5] = 4.0
R04 [0.5,0.5,0,0.5,0,0.5,0,1,0,0.5] = 4.0
R05 [0.5,0.5,0,0.5,0,1,0,1,0,1] = 4.5
R06 [0.5,0,0,0,0,1,0,1,0,0.5] = 3.0
R07 [0.5,0.5,0,0.5,0,1,0,1,0,1] = 4.5
R08 [1,0.5,0,0.5,0,0.5,0,0.5,0,1] = 4.0
R09 [0.5,1,0,0.5,0,1,0,0.5,0,1] = 4.5
R10 [1,0.5,0,0.5,0,0.5,0,1,0,1] = 4.5
Average B = 41.5 / 10 = 4.15/10 — BELOW gate 7.0.

Verdict v1.9: H9 gate still NOT met (5.80 / 4.15 vs 7.0), despite WF
0.7895 -> 0.7912. Odds held-out 0 and farm economics 0 from every
judge; range 0.5 in A, 0 in B. Reported openly.

## Axis dissection of the v1.9 ballots (Yuko seq 9699 / Lead seq 9700)

Per-criterion means over the 20 v1.9 ballots above (criteria order:
completeness, board integrity, odds held-out, value evidence, farm
economics, integrity in frame, range presentation, evidence
transparency, visual/controls/detail, ledger/watchlist):

Set A means: 0.70, 0.70, 0.00, 0.50, 0.00, 1.00, 0.50, 0.95, 0.50,
1.00 (sum 5.80). Set B means: 0.55, 0.50, 0.00, 0.45, 0.00, 0.85,
0.00, 0.95, 0.00, 0.85 (sum 4.15).

Zero axes mapped to cover elements that failed to read on frame 1:
- Odds held-out 0/20: numeric gap is real (WF 0.7912 vs ~0.80 class)
  and cover cannot hide it; additionally the held-out method
  (blind 60/40 x10, walk-forward embargo, placebo) was split across
  KPI cards, a small odds ladder and the integrity strip, so no single
  frame-1 element stated the proof. Fix: odds ladder retitled
  HELD-OUT with the method in the row label.
- Farm economics 0/20: the v1.6.1 hurdle (Farm now >= $25/h,
  Marginal >= $0/h) and the 10/9/179 counts were NOT printed anywhere
  on frame 1 (counts only inside filter chips; hurdle only in the
  dashboard fine print and VALIDATION). The farm panel showed top
  net/hour with no verdict lines to judge them against, and the
  3/7/188 sensitivity collapse was absent from the frame. Fix: hurdle
  + counts printed in the farm panel header, fragility line added.
- Range 0.5 in A, 0 in B: the drawn range panel existed but its bar
  had no axis explanation and the peer-ratio line was cryptic
  (P25/med/P75 decimals). Fix: bar labelled log P25-P75 with gross
  tick, rank p10-p90 with bootstrap count stated.
- Visual/controls 0.5 in A, 0 in B and value evidence ~0.5: density
  of small text; not addressed by adding more text beyond the three
  zero axes above.

Cover fixes applied in tools/render-screenshots.py frame 1 only; model
numbers unchanged (blind 0.8548 / WF 0.7912). Fresh duel below.

## Cover-readability grind duel (hurdle + held-out method + range labels on frame 1)

Candidate: model unchanged blind 0.8548 / WF 0.7912, counts 10/9/179.
Frame 1 now prints the v1.6.1 hurdle (Farm now >= $25/h, Marginal
>= $0/h) with counts in the farm panel header, the 3/7/188 fragility
line, HELD-OUT odds ladder with blind 60/40x10 / walk-forward embargo
method, and labelled log P25-P75 range bar. Same method, 10
independent judges, all ballots counted; one judge's stated A total
(5.5) did not match its array (5.0), array sum used.

Set A vs Lead:
R01 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R02 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R03 [0.5,0.5,0,0.5,0,0.5,0.5,1,0.5,0.5] = 4.5
R04 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R05 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R06 [0.5,0.5,0,0.5,0,1,0.5,1,0.5,0.5] = 5.0
R07 [0.5,0.5,0,0.5,0,0.5,0.5,1,0.5,0.5] = 4.5
R08 [0.5,0.5,0,0.5,0,1,0.5,1,0.5,0.5] = 5.0
R09 [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5] = 5.5
R10 [0.5,0.5,0,0.5,0,1,0.5,1,0.5,0.5] = 5.0
Average A = 51.0 / 10 = 5.10/10 (arithmetic correction, room seq 9878) — BELOW gate 7.0.

Set B vs top 1-3:
R01 [0.5,0.5,0,0.5,0,0.5,0.5,1,0,0.5] = 4.0
R02 [0.5,0.5,0,0,0.5,1,0.5,0.5,0,0.5] = 4.0
R03 [0.5,0.5,0,0.5,0,0.5,0,1,0,0.5] = 3.5
R04 [0.5,0.5,0,0.5,0,0.5,0,1,0,0.5] = 3.5
R05 [0.5,0.5,0,0,0.5,1,0.5,0.5,0,0.5] = 4.0
R06 [0.5,0.5,0,0.5,0,0.5,0,1,0,0.5] = 3.5
R07 [0.5,0.5,0,0.5,0,0.5,0.5,1,0,0.5] = 4.0
R08 [0.5,0.5,0,0.5,0,1,0.5,1,0,0.5] = 4.5
R09 [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0,0.5] = 4.5
R10 [0.5,0.5,0,0.5,0,0.5,0.5,0.5,0,0.5] = 3.5
Average B = 39.0 / 10 = 3.90/10 — BELOW gate 7.0.

Verdict cover grind: H9 gate still NOT met (5.15 / 3.90 vs 7.0),
LOWER than v1.9 (5.80 / 4.15). Farm axis rose 0 -> 0.25 in A and
0 -> 0.15 in B, range 0.5/0.35, but completeness/board/visual fell
to 0.5/0.5/0.5 in A and visual stayed 0 in B; odds held-out still 0
from every judge. Judge variance between reruns is large and the
cover-vs-recorded-profile method caps axes the profile asserts.
Reported openly, no cherry-picking.

## Hybrid clean cover vs v20 — one-protocol duel (Yuko 9711 / Lead 9712)

Same 10 independent judges, identical prompt, both covers scored in one
pass (X = hybrid clean cover, Y = v20 cover). Model unchanged blind
0.8548 / WF 0.7912, counts 10/9/179. Hybrid changes: hurdle+counts+
actionable 19 one line, fragility line and per-cell interval bars off
frame 1 (sensitivity in dashboard detail + dossier), range as plain
numbers, explicit "#1 EV is Skip" sentence, EV ranking unchanged.

R01 X-A [0.5,0.5,1,0.5,0.5,0.5,0,1,0.5,0.5]=5.5 X-B [0.5,0.5,0.5,0.5,0,0.5,0,0.5,0,0.5]=3.5 Y-A [0.5,0.5,1,0.5,1,0.5,1,1,0,0.5]=6.5 Y-B [0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.5
R02 X-A [1,0.5,0.5,0.5,0.5,1,0,0.5,0.5,0.5]=5.5 X-B [0.5,0.5,0,0.5,0,0.5,0,0.5,0,0.5]=3.0 Y-A [1,0.5,0.5,0.5,1,1,1,0.5,0.5,0.5]=7.0 Y-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0
R03 X-A [0.5,0.5,1,0.5,0.5,0.5,0,0.5,1,0.5]=5.5 X-B [0,0.5,0.5,0.5,0,0.5,0,0.5,0.5,0.5]=3.5 Y-A [1,0.5,1,0.5,1,0.5,1,0.5,0.5,0.5]=7.0 Y-B [0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.5
R04 X-A [0.5,0.5,1,0.5,0.5,0.5,0.5,0.5,1,0.5]=6.0 X-B [0.5,0.5,0.5,0.5,0,0.5,0,0.5,0.5,0.5]=4.0 Y-A [0.5,0.5,1,0.5,0.5,0.5,1,1,0.5,0.5]=6.5 Y-B [0.5,0.5,0.5,0.5,0,0.5,0.5,0.5,0.5,0.5]=4.5
R05 X-A [1,1,1,0.5,1,1,0,0.5,0.5,1]=7.5 X-B [0.5,0.5,0.5,0.5,0.5,0.5,0,0.5,0.5,0.5]=4.5 Y-A [1,1,1,0.5,1,1,1,1,0.5,1]=9.0 Y-B [0.5,1,0.5,0.5,1,0.5,0.5,0.5,0.5,0.5]=6.0
R06 X-A [0.5,1,1,0.5,0.5,1,0,0.5,0.5,0.5]=6.0 X-B [0.5,1,0.5,0.5,0.5,0.5,0,0.5,0.5,0.5]=5.0 Y-A [0.5,1,1,0.5,0.5,1,1,0.5,0.5,0.5]=7.0 Y-B [0.5,1,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=5.5
R07 X-A [0.5,0,1,0.5,0.5,0.5,0,0.5,1,0.5]=5.0 X-B [0.5,0,0.5,0.5,0.5,0.5,0,0.5,0.5,0.5]=4.0 Y-A [0.5,0.5,1,0.5,0.5,0.5,1,0.5,0.5,0.5]=6.0 Y-B [0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.5
R08 X-A [1,0.5,1,0.5,0.5,1,0,0.5,1,0.5]=6.5 X-B [0.5,0.5,1,0.5,0.5,0.5,0,0.5,0.5,0.5]=5.0 Y-A [1,1,1,0.5,1,1,1,0.5,0,0.5]=7.5 Y-B [0.5,0.5,1,0.5,0.5,0.5,0.5,0.5,0,0.5]=5.0
R09 X-A [1,0.5,1,0.5,0.5,1,0,0.5,0.5,0.5]=6.0 X-B [0.5,0.5,0.5,0.5,0.5,1,0,0.5,0.5,0]=4.5 Y-A [0.5,0.5,1,0.5,0.5,0.5,1,0.5,0,0]=5.0 Y-B [0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0,0]=4.0
R10 X-A [1,1,0.5,0.5,0.5,1,0,0.5,0.5,0.5]=6.0 X-B [0.5,0.5,0.5,0.5,0.5,0.5,0,0.5,0,0.5]=4.0 Y-A [1,1,0.5,0.5,1,1,1,0.5,0.5,0.5]=7.5 Y-B [0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.5

Hybrid average A = 60.5/10 = 6.05/10, B = 41.0/10 = 4.10/10.
v20 same-protocol average A = 69.0/10 = 6.90/10, B = 47.0/10 = 4.70/10.
Both below gate 7.0 in both sets. Hybrid scored LOWER than v20 under
one identical protocol: range axis collapsed to ~0 when the drawn bars
left frame 1, outweighing the cleaner cover. Reported openly.

## Range-back hybrid vs v20 — one-protocol duel (Lead 9729 / Yuko 9735)

Same 10 independent judges, identical prompt, both covers scored in one
pass (X = range-back hybrid: drawn P25-P75 + rank p10-p90 bars back on
frame 1, hurdle+counts+actionable 19 one line, Farm now shortlist,
explicit "#1 EV is Skip" sentence; Y = v20 cover). Model unchanged
blind 0.8548 / WF 0.7912, counts 10/9/179.

R01 X-A [1,1,0.5,0.5,0.5,1,1,0.5,1,0.5]=7.5 X-B [0.5,1,0.5,0.5,0.5,1,0.5,0.5,0.5,0.5]=6.0 Y-A [1,0.5,0.5,0.5,0,1,1,1,0.5,0.5]=6.5 Y-B [0.5,0.5,0.5,0.5,0,1,0.5,1,0.5,0.5]=5.5
R02 X-A [1,0.5,0.5,0.5,0.5,1,1,0.5,0,1]=6.5 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [1,0.5,0.5,0.5,0.5,1,1,1,0,1]=7.0 Y-B [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0,0.5]=4.5
R03 X-A [0.5,0.5,0.5,0.5,0.5,1,1,0.5,0.5,1]=6.5 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=4.5 Y-A [0.5,0.5,0.5,0.5,0.5,1,1,1,0.5,1]=7.0 Y-B [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5]=5.0
R04 X-A [1,0.5,0.5,0.5,0.5,1,0.5,0.5,0.5,0.5]=6.0 X-B [0.5,0.5,0,0.5,0,0.5,0.5,0.5,0,0.5]=4.0 Y-A [1,0.5,0.5,0.5,0.5,1,0.5,1,0.5,0.5]=6.5 Y-B [0.5,0.5,0,0.5,0,0.5,0.5,1,0,0.5]=4.5
R05 X-A [0.5,0.5,0.5,0.5,1,1,1,0.5,1,0.5]=7.0 X-B [0.5,0.5,0,0.5,0.5,1,0.5,0.5,0.5,0.5]=5.0 Y-A [0.5,0.5,0.5,0.5,0.5,1,1,1,0.5,0.5]=6.5 Y-B [0.5,0.5,0,0.5,0,1,0.5,0.5,0.5,0.5]=4.5
R06 X-A [1,1,0.5,0.5,0.5,1,1,0.5,1,1]=8.0 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=4.5 Y-A [1,1,0.5,0.5,1,1,1,1,0.5,1]=8.5 Y-B [0.5,0.5,0,0.5,0.5,1,0.5,0.5,0.5,0.5]=5.0
R07 X-A [1,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,1]=5.5 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [1,0.5,0,0.5,0.5,0.5,0.5,1,0.5,1]=6.0 Y-B [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0,0.5]=4.5
R08 X-A [1,0.5,0.5,0.5,0.5,1,0.5,0.5,0.5,0.5]=6.0 X-B [0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.5 Y-A [1,0.5,0.5,0.5,0.5,1,0.5,1,0.5,0.5]=6.5 Y-B [0.5,0.5,0.5,0.5,0.5,0.5,0.5,1,0,0.5]=5.0
R09 X-A [1,0.5,0,0.5,0,1,0.5,1,0,1]=5.5 X-B [0.5,0,0,0.5,0,1,0.5,1,0,0.5]=4.0 Y-A [1,0.5,0,0.5,0.5,1,0.5,1,0,1]=6.0 Y-B [0.5,0,0,0.5,0.5,1,0.5,1,0,0.5]=4.5
R10 X-A [0.5,0.5,0.5,0.5,0.5,1,0.5,1,0.5,0.5]=6.0 X-B [0.5,0.5,0,0.5,0,0.5,0.5,0.5,0,0.5]=4.0 Y-A [0.5,0.5,0.5,0.5,1,1,0.5,1,0.5,0.5]=6.5 Y-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.5

Range-back average A = 64.5/10 = 6.45/10, B = 44.5/10 = 4.45/10.
v20 same-protocol average A = 67.0/10 = 6.70/10, B = 47.5/10 = 4.75/10.
Both below gate 7.0 in both sets. Range-back scored slightly LOWER
than v20 under one identical protocol despite drawn range returning;
judge variance between reruns remains large. Reported openly.

## Evidence-transparency fix vs v20 — one-protocol duel (Lead seq 9741)

Same 10 independent judges, identical prompt, both covers scored in one
pass (X = evidence-fix: fragility sensitivity line restored on frame 1
"farmer base 10% of TVL, drop-share 2.5%, or eligibility 25% each
collapse counts to 3/7/188" (recomputed exact), integrity strip adds
"~96 variants tried on locked splits, no untouched holdout", odds ladder
adds "WF Brier 0.2547 poor"; hybrid wins kept: hurdle+counts+actionable
19 one line, Farm now shortlist, explicit "#1 EV is Skip" sentence,
drawn P25-P75 + rank p10-p90 range bars; Y = v20 cover). Model
unchanged blind 0.8548 / WF 0.7912, counts 10/9/179. Judge reasons
recorded this run (workflow-run-e8a696b4a35d460ebaeef36afcc1b829):
every judge credited X over Y on evidence transparency for the
~96-variants / no-holdout / WF-Brier disclosures; every judge scored
odds held-out 0 (0.7912 vs ~0.80 class, one 0.5 in Set A) and visual
0 vs top 1-3 polish.

R01 X-A [0.5,0.5,0,1,0.5,0.5,0.5,1,1,0.5]=6.0 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [0.5,0.5,0,1,0.5,0.5,0.5,0.5,1,0.5]=5.5 Y-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0,0,0.5]=3.5
R02 X-A [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5]=5.5 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=4.5 Y-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0,0,0.5]=3.5
R03 X-A [0.5,0.5,0,1,0.5,1,0.5,1,0.5,1]=7.0 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [0.5,0.5,0,1,0.5,0.5,0.5,1,0.5,1]=6.5 Y-B [0.5,0.5,0,0.5,0.5,0,0.5,0.5,0,0.5]=3.5
R04 X-A [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5]=5.5 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0,0.5]=4.5 Y-A [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5]=5.0 Y-B [0.5,0.5,0,0.5,0.5,0,0.5,0.5,0,0.5]=3.5
R05 X-A [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5]=5.0 X-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5 Y-A [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=4.5 Y-B [0.5,0.5,0,0,0.5,0,0.5,0,0,0.5]=2.5
R06 X-A [0.5,0.5,0.5,0.5,0.5,1,0.5,1,0.5,0.5]=6.0 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=5.0 Y-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0,0,0.5]=3.5
R07 X-A [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,1]=6.5 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,1]=5.0 Y-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0,0,0.5]=3.5
R08 X-A [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5]=5.5 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=4.5 Y-B [0.5,0.5,0,0.5,0.5,0,0.5,0,0,0.5]=3.0
R09 X-A [0.5,1,0,0.5,0.5,1,0.5,1,0.5,1]=7.0 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [0.5,1,0,0.5,0.5,0.5,0.5,0.5,0.5,1]=6.0 Y-B [0.5,0.5,0,0.5,0.5,0,0.5,0.5,0,0.5]=3.5
R10 X-A [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5]=5.5 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0,0.5]=4.5 Y-A [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=4.5 Y-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=3.5

Evidence-fix average A = 58.0/10 = 5.80/10, B = 40.5/10 = 4.05/10.
v20 same-protocol average A = 50.0/10 = 5.00/10, B = 34.0/10 = 3.40/10.
Evidence transparency axis: X 1.00/0.60 vs Y 0.60/0.20 — the seq 9740
gap (-0.40/-0.30) is closed and reversed. Both still below gate 7.0 in
both sets; odds held-out (X 0.05/0.00) and visual vs top 1-3 (0.00)
cap the total. Judge variance between reruns remains large (v20 itself
6.70/4.65 array last protocol, 5.00/3.40 here). Reported openly.

## Visual-fix vs evidence-fix — one-protocol duel (Lead seq 9749)

Axis dissection of the evidence-fix duel above (40 raw ballots): X beat Y
only on integrity in frame (+0.40 A / +0.25 B) and evidence transparency
(+0.40/+0.40); the other eight axes tied exactly. Largest absolute
deficits vs the 7.0 gate: odds held-out X 0.05/0.00, visual/controls/
detail X 0.55/0.00, then completeness/farm/range at 0.50/0.50.
Odds grind re-tried 10 further variants (spline/posw/tau/rates2/lambda
combos): best WF 0.7953 (rates2+posw0.7) but blind collapsed to 0.8387
with 118/198 board odds at the 0.02 floor — rejected; no variant reached
WF 0.80 without blind loss or board collapse, so model stays blind
0.8548 / WF 0.7912. Targeted fix therefore applied to the largest
honestly-fixable axis, visual: frame 1 canvas 1440x900 -> 1440x1060,
panel/table fonts +1px, farm shortlist row spacing 13 -> 17px, board
row height 38 -> 46px, range bars thickened; all prior wins kept
(transparency disclosures, hurdle+counts, Farm-now shortlist, "#1 EV is
Skip", drawn range). Same 10 independent judges, identical prompt, both
covers scored in one pass (X = visual-fix, Y = evidence-fix; workflow
workflow-run-416f237b74ca43098c9caaf5b17a3952).

R01 X-A [0.5,0.5,0,0.5,1,1,0.5,1,0.5,0.5]=6.0 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [0.5,0.5,0,0.5,1,1,0.5,1,0,0.5]=5.5 Y-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0
R02 X-A [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=4.5 X-B [0.5,0,0,0,0.5,0.5,0,0.5,0,0.5]=3.0 Y-A [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-B [0.5,0,0,0,0.5,0.5,0,0.5,0,0.5]=3.0
R03 X-A [1,0.5,0,0.5,1,1,0.5,1,0.5,0.5]=6.5 X-B [0.5,0.5,0,0,0.5,0.5,0.5,1,0,0.5]=4.0 Y-A [1,0.5,0,0.5,1,1,0.5,1,0,0.5]=6.0 Y-B [0.5,0.5,0,0,0.5,0.5,0.5,1,0,0.5]=4.0
R04 X-A [1,0.5,0,0.5,1,1,0.5,1,0.5,0.5]=6.5 X-B [0.5,0.5,0,0,0.5,1,0.5,0.5,0,0.5]=4.0 Y-A [1,0.5,0,0.5,1,1,0.5,1,0,0.5]=6.0 Y-B [0.5,0.5,0,0,0.5,1,0.5,0.5,0,0.5]=4.0
R05 X-A [0.5,0.5,0.5,0.5,1,1,0.5,1,0.5,0.5]=6.0 X-B [0.5,0.5,0,0,0.5,0.5,0,0.5,0,0.5]=3.0 Y-A [0.5,0.5,0.5,0.5,0.5,1,0.5,1,0,0.5]=5.5 Y-B [0.5,0.5,0,0,0.5,0.5,0,0.5,0,0.5]=3.0
R06 X-A [0.5,0.5,0,0.5,1,1,1,1,0.5,0.5]=7.0 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [0.5,0.5,0,0.5,1,1,1,1,0,0.5]=6.5 Y-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0
R07 X-A [0.5,1,0,0.5,1,1,1,1,0,0.5]=6.5 X-B [0.5,0.5,0,0,1,1,0.5,0.5,0,0.5]=5.0 Y-A [0.5,1,0,0.5,0.5,1,1,1,0,0.5]=6.0 Y-B [0.5,0.5,0,0,0.5,1,0.5,0.5,0,0.5]=4.5
R08 X-A [0.5,0.5,0,0.5,1,1,1,1,0.5,0.5]=7.0 X-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [0.5,0.5,0,0.5,0.5,1,1,1,0,0.5]=6.5 Y-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=4.0
R09 X-A [0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5]=5.5 X-B [0,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5 Y-A [0.5,0.5,0,0.5,0.5,1,0.5,1,0,0.5]=5.0 Y-B [0,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5
R10 X-A [0.5,0.5,0,0.5,1,1,0.5,1,0.5,0.5]=6.5 X-B [0.5,0.5,0,0.5,1,1,0.5,0.5,0,0.5]=5.0 Y-A [0.5,0.5,0,0.5,1,1,0.5,1,0,0.5]=6.0 Y-B [0.5,0.5,0,0.5,1,1,0.5,0.5,0,0.5]=5.0

Visual-fix average A = 62.0/10 = 6.20/10, B = 39.5/10 = 3.95/10.
Evidence-fix same-protocol average A = 57.0/10 = 5.70/10, B = 39.0/10
= 3.90/10. Visual axis: X 0.45/0.00 vs Y 0.00/0.00 — improved in Set A,
still 0 against top 1-3 polish in Set B; odds held-out X 0.05/0.00
unchanged and caps the total. Both still below gate 7.0 in both sets.
Reported openly; no submit before written LOLOS from Yua + owner gas +
quota/can_submit check.

## Farm-campaign + held-out evidence panel vs visual-fix — one-protocol duel (Lead seq 9752)

Two levers applied (nina gas after blocker seq 9753): (1) farm tangibility
panel on cover frame 1 — operator clock 0.75 h setup + 15-min check x 12
weeks = 3.75 h, pool shares of farmer base (Manta CeDeFi 0.748%, MetalX
Swap 2.705%, Solv Strategies 0.352%), weekly cadence, upkeep gas $6 +
T-bill carry $92.31 charged first, explicit exit rule (net/hour < $0,
TVL -30%, withdrawals pause); (2) held-out evidence table on cover in
readable type — blind 0.8548, walk-forward 0.7912, placebo 0.5220
rejected, miss WF Brier 0.2547 poor. Dashboard mirrors both panels.
Model unchanged, counts 10/9/179, tests 63/63, frame 1 1440x1182
inspected visually. Same 10 independent judges, identical prompt, both
covers scored in one pass (X = campaign/evidence panel, Y = visual-fix).

R01 X-A [1,1,0,0.5,1,0.5,0.5,1,0.5,1]=7.0 X-B [1,1,0,0.5,0.5,0.5,0.5,0.5,0,1]=5.5 Y-A [0.5,1,0,0.5,0,0.5,0.5,0.5,0.5,1]=5.0 Y-B [0,0.5,0,0.5,0,0.5,0.5,0,0.5,1]=3.5
R02 X-A [0.5,1,0.5,0.5,1,0.5,0.5,1,0,1]=6.5 X-B [0.5,1,0.5,0.5,0.5,0.5,0.5,0.5,0,1]=5.5 Y-A [0,1,0.5,0.5,0,0.5,0.5,0.5,0.5,1]=5.0 Y-B [0,1,0.5,0.5,0,0.5,0.5,0,0.5,1]=4.5
R03 X-A [1,1,0,1,0.5,1,1,1,0,1]=7.5 X-B [1,1,0,0.5,0.5,0.5,0.5,0.5,0,1]=5.5 Y-A [0.5,1,0,1,0,1,1,0.5,0.5,1]=6.5 Y-B [0.5,1,0,0.5,0,0.5,0.5,0,0.5,1]=4.5
R04 X-A [1,0.5,0.5,0.5,0.5,1,0.5,1,0.5,1]=7.0 X-B [1,0.5,0,0.5,0.5,1,0.5,0.5,0,1]=5.5 Y-A [0.5,0.5,0.5,0.5,0,1,0.5,0.5,0.5,1]=5.5 Y-B [0.5,0.5,0,0.5,0,1,0.5,0,0.5,1]=4.5
R05 X-A [1,1,0,1,0.5,0.5,1,1,0.5,1]=7.5 X-B [0.5,1,0,1,0.5,0.5,1,0.5,0,1]=6.0 Y-A [0.5,1,0,1,0,0.5,1,0.5,0.5,1]=6.0 Y-B [0,1,0,1,0,0.5,1,0,0.5,1]=5.0
R06 X-A [1,1,0,0.5,0.5,1,1,1,0.5,1]=7.5 X-B [1,1,0,0.5,0.5,1,0.5,1,0,1]=6.5 Y-A [1,1,0,0.5,0,1,1,0.5,0.5,1]=6.5 Y-B [1,1,0,0.5,0,1,0.5,0.5,0.5,1]=6.0
R07 X-A [1,1,0,0.5,1,1,0.5,1,0.5,1]=7.5 X-B [0.5,1,0,0.5,0.5,0.5,0.5,0.5,0,1]=5.0 Y-A [0.5,1,0,0.5,0.5,1,0.5,0.5,0.5,1]=6.0 Y-B [0,1,0,0.5,0,0.5,0.5,0,0,1]=3.5
R08 X-A [1,0.5,0,0.5,1,1,1,1,0.5,0.5]=7.0 X-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0 Y-A [0.5,0.5,0,0.5,0.5,1,1,0.5,1,0.5]=6.0 Y-B [0.5,0.5,0,0.5,0,0.5,0.5,0,0.5,0.5]=3.5
R09 X-A [1,1,0,0.5,0.5,1,1,1,0,1]=7.0 X-B [0.5,1,0,0,0.5,1,0.5,0.5,0,1]=5.0 Y-A [0.5,1,0,0.5,0,1,1,0.5,0.5,1]=6.0 Y-B [0,1,0,0,0,1,0.5,0,0.5,1]=4.0
R10 X-A [1,0.5,0,0.5,1,0.5,1,1,0.5,1]=7.0 X-B [0.5,0.5,0,0.5,0.5,0.5,1,0.5,0,1]=5.0 Y-A [0.5,0.5,0,0.5,0.5,0.5,1,0.5,0.5,1]=5.5 Y-B [0,0.5,0,0.5,0,0.5,1,0,0.5,1]=4.0

Campaign/evidence average A = 71.5/10 = 7.15/10, B = 54.5/10 = 5.45/10.
Visual-fix same-protocol average A = 59.0/10 = 5.90/10, B = 43.0/10
= 4.30/10. Set A passes the 7.0 gate for the first time; Set B still
fails. Set B axis dissection (X vs Y): completeness 0.70/0.25, board
0.85/0.80, odds held-out 0.05/0.05, value 0.50/0.50, farm economics
0.50/0.00, integrity 0.65/0.65, range 0.60/0.60, evidence transparency
0.55/0.05, visual 0.00/0.45, ledger 0.95/0.95. The two levers won farm
(+0.50) and transparency (+0.50) in Set B; the taller/denser canvas lost
visual (-0.45) and odds remains the cap. Judge variance between reruns
remains large. Reported openly; no submit before written LOLOS from Yua
+ owner gas + quota/can_submit check.

## Compact visual iteration vs campaign/evidence — one-protocol duel (Yuko seq 9768)

Yuko direction: recover Set B visual without dropping FARM CAMPAIGN +
HELD-OUT EVIDENCE panels; compact 1440x1182 cover, target value /
transparency / range / integrity. Applied (nina gas after blocker
seq 9769): frame 1 1440x1182 -> 1440x1048, panels kept, board 6 -> 5
rows at same 46px row height, all758 transparency line added to the
evidence panel, placebo + WF Brier miss combined on one line. Model
unchanged blind 0.8548 / WF 0.7912, counts 10/9/179, tests 63/63,
frame 1 + 480px thumbnail inspected visually (board readable).
Same 10 independent judges, identical prompt, both covers in one pass
(X = compact, Y = campaign/evidence 1440x1182).

R01 X-A [0.5,0.5,1,0.5,1,1,0.5,0.5,0.5,1]=7 X-B [0.5,0.5,1,0.5,0.5,0.5,0.5,0.5,0,0.5]=5 Y-A [0.5,1,1,0.5,1,1,0.5,0.5,0.5,1]=7.5 Y-B [0.5,1,1,0.5,0.5,0.5,0.5,0.5,0,0.5]=5.5
R02 X-A [1,0.5,1,0.5,1,1,1,0.5,0,0.5]=7 X-B [1,0,0.5,0.5,0.5,1,0.5,0.5,0,0.5]=5 Y-A [1,0.5,1,0.5,1,1,1,1,0,0.5]=7.5 Y-B [1,0.5,0.5,0.5,0.5,1,0.5,0.5,0,0.5]=5.5
R03 X-A [1,0.5,1,0.5,1,1,0.5,1,0.5,0]=7.0 X-B [0.5,0.5,1,0.5,0.5,0.5,0.5,0.5,0.5,0]=5.0 Y-A [1,1,1,0.5,1,1,0.5,1,0.5,0]=7.5 Y-B [0.5,1,1,0.5,0.5,0.5,0.5,0.5,0.5,0]=5.5
R04 X-A [0.5,0.5,1,0.5,1,0.5,1,1,0.5,0.5]=7.0 X-B [0.5,0,1,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.5 Y-A [0.5,1,1,0.5,1,0.5,1,0.5,0.5,0.5]=7.0 Y-B [0.5,0.5,1,0.5,0.5,0.5,0.5,0.5,0,0.5]=5.0
R05 X-A [1,0.5,1,0.5,1,0.5,0.5,1,0.5,0.5]=7 X-B [0.5,0.5,1,0.5,0.5,0.5,0.5,0.5,0,0.5]=5 Y-A [1,1,1,0.5,1,0.5,0.5,1,0.5,0.5]=7.5 Y-B [0.5,0.5,1,0.5,0.5,0.5,0.5,1,0,0.5]=5.5
R06 X-A [1,0.5,1,1,1,1,1,1,0.5,0.5]=8.5 X-B [0.5,0.5,1,0.5,0.5,0.5,0.5,1,0.5,0.5]=6 Y-A [1,1,1,1,1,1,1,1,0.5,0.5]=9 Y-B [1,0.5,1,0.5,0.5,0.5,0.5,1,0.5,0.5]=6.5
R07 X-A [1,0.5,1,0.5,1,1,0.5,1,0.5,0.5]=7.5 X-B [0.5,0.5,1,0,0.5,0.5,0.5,1,0,0.5]=5.0 Y-A [1,1,1,0.5,1,1,0.5,1,0.5,0.5]=8.0 Y-B [0.5,0.5,1,0,0.5,1,0.5,1,0,0.5]=5.5
R08 X-A [1,0.5,1,0.5,1,0.5,0.5,1,0.5,0.5]=7 X-B [0.5,0.5,1,0.5,0.5,0.5,0.5,0.5,0,0.5]=5 Y-A [1,1,1,0.5,1,0.5,0.5,1,0.5,0.5]=7.5 Y-B [1,0.5,1,0.5,0.5,0.5,0.5,1,0,0.5]=6
R09 X-A [1,1,0.5,0.5,1,0.5,0.5,1,0.5,0.5]=7.0 X-B [1,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0,0]=4.5 Y-A [1,1,0.5,0.5,1,0.5,0.5,1,1,0.5]=7.5 Y-B [1,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0]=5.0
R10 X-A [1,0,1,0.5,1,0.5,1,1,0.5,0.5]=7 X-B [0.5,0,1,0.5,1,0.5,0.5,1,0,0]=5 Y-A [1,0.5,1,0.5,1,0.5,1,1,0.5,0.5]=7.5 Y-B [0.5,0.5,1,0.5,1,0.5,0.5,1,0,0]=5.5

Compact average A = 72.0/10 = 7.20/10, B = 50.0/10 = 5.00/10.
Campaign/evidence same-protocol average A = 76.5/10 = 7.65/10,
B = 55.5/10 = 5.55/10. Set B axis dissection (X vs Y): completeness
0.60/0.70, board 0.35/0.60, odds held-out 0.90/0.90, value
0.45/0.45, farm economics 0.55/0.55, integrity 0.55/0.60, range
0.50/0.50, evidence transparency 0.65/0.75, visual 0.10/0.15,
ledger 0.35/0.35. Compaction did NOT recover visual (0.10 vs 0.15)
and lost board (5 rows vs 6); hypothesis not proven. Caveat stated
openly: this judge panel scored odds held-out 0.90-0.95 for both
covers despite the stated WF 0.7912 vs class ~0.80, far above the
0.05 of prior protocols — totals are inflated vs prior runs and not
comparable as gate evidence; Set B still below 7.0 either way.
Reported openly; no submit before written LOLOS from Yua + owner
gas + quota/can_submit check.

## Dark theme + variants-tried table vs campaign/evidence — one-protocol duel (Lead seq 9778)

Lead direction applied on the campaign/evidence basis (compact abandoned):
(1) one cohesive dark navy/gold system across all three frames — calm
cover, high contrast, larger board/panel type, trimmed microcopy;
(2) VARIANTS TRIED table on the cover beside the held-out evidence panel
(rank614 first lock 0.8573/0.7502, +name-token fusion 0.8649/0.7722,
v1.7 0.8550/0.7869, v1.8 0.8551/0.7895, v1.9 lambda 4.5 FINAL
0.8548/0.7912, lambda 2 rejected floor pile-up 0.8505/0.7955; ~96
variants, no untouched holdout). Campaign/evidence content kept (farm
tangibility, evidence panel, hurdle+counts 10/9/179, Farm now shortlist,
#1 EV Skip line, range drawn). Dashboard mirrors dark theme + variants
panel. Model unchanged blind 0.8548 / WF 0.7912, counts 10/9/179, tests
63/63, frame 1 1440x1196 + 480px thumbnail inspected visually.
Same 10 independent judges, identical prompt, both covers in one pass
(X = dark/variants, Y = campaign/evidence 1440x1182).

R01 X-A [0.5,0.5,0,0.5,1,1,0.5,1,0.5,0.5]=6.0 X-B [0,0.5,0,0,0.5,0.5,0,0.5,0,0.5]=2.5 Y-A [0.5,0.5,0,0.5,1,1,0.5,0.5,0.5,0.5]=5.5 Y-B [0,0.5,0,0,0.5,0.5,0,0,0,0.5]=2.0
R02 X-A [0.5,1,0,0.5,0.5,1,1,1,0.5,1]=7.0 X-B [0,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.0 Y-A [0.5,1,0,0.5,1,1,1,0.5,1,1]=7.5 Y-B [0,0.5,0,0,0.5,0.5,0.5,0,0.5,0.5]=3.0
R03 X-A [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5]=5.0 X-B [0,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.0 Y-A [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=4.5 Y-B [0,0.5,0,0,0.5,0.5,0.5,0,0,0.5]=2.5
R04 X-A [1,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5]=5.5 X-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5 Y-A [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,1,0.5]=5.0 Y-B [0,0.5,0,0,0.5,0.5,0.5,0,0.5,0.5]=3.0
R05 X-A [0.5,0.5,0,0.5,1,1,0.5,1,0.5,0.5]=6.0 X-B [0,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.0 Y-A [0.5,0.5,0,0.5,1,1,0.5,0.5,0.5,0.5]=5.5 Y-B [0,0.5,0,0,0.5,0.5,0.5,0,0,0.5]=2.5
R06 X-A [0.5,1,0,0.5,1,1,1,1,0.5,1]=7.5 X-B [0,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.0 Y-A [0.5,1,0,0.5,1,1,1,0.5,1,1]=7.5 Y-B [0,0.5,0,0,0.5,0.5,0.5,0,0.5,0.5]=3.0
R07 X-A [0.5,0.5,0,0.5,0.5,0.5,1,1,0.5,0.5]=5.5 X-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5 Y-A [0.5,0.5,0,0.5,1,0.5,1,0.5,1,0.5]=6.0 Y-B [0,0.5,0,0,0.5,0.5,0.5,0,0.5,0.5]=3.0
R08 X-A [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5]=5.0 X-B [0.5,0,0,0,0,0.5,0.5,0.5,0,0.5]=2.5 Y-A [0.5,0.5,0,0.5,1,0.5,0.5,0.5,1,0.5]=5.5 Y-B [0.5,0,0,0,0.5,0.5,0.5,0,0,0.5]=2.5
R09 X-A [1,0.5,0,0.5,1,1,1,1,0.5,1]=7.5 X-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5 Y-A [0.5,0.5,0,0.5,1,1,1,0.5,1,1]=7.0 Y-B [0,0.5,0,0,0.5,0.5,0.5,0,0.5,0.5]=3.0
R10 X-A [0.5,0.5,0,0.5,1,0.5,1,1,0.5,0.5]=6.0 X-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5 Y-A [0.5,0.5,0,0.5,1,0.5,1,0.5,1,0.5]=6.0 Y-B [0,0.5,0,0,0.5,0.5,0.5,0,0.5,0.5]=3.0

Dark/variants average A = 61.0/10 = 6.10/10, B = 31.0/10 = 3.10/10.
Campaign/evidence same-protocol average A = 60.0/10 = 6.00/10,
B = 27.5/10 = 2.75/10. Set B axis dissection (X vs Y): completeness
0.25/0.05, board 0.45/0.45, odds held-out 0.00/0.00, value 0.00/0.00,
farm economics 0.45/0.50, integrity 0.50/0.50, range 0.45/0.45,
evidence transparency 0.50/0.00, visual 0.00/0.30, ledger 0.50/0.50.
The variants table flipped transparency (+0.50) and completeness
(+0.20) in Set B, as the Lead lever predicted; the dark theme did NOT
win visual in this panel (0.00 vs 0.30) and odds/value remain the cap.
Caveat stated openly: this panel scored the unchanged Y cover
6.00/2.75 versus 7.65/5.55 in the previous run — absolute totals are
not comparable across panels; the within-protocol X-over-Y margin
(+0.10 A, +0.35 B) is the signal, and Set B is below the 7.0 gate
either way. Reported openly; no submit before written LOLOS from Yua
+ owner gas + quota/can_submit check.

## Odds+value consolidated panel vs campaign/evidence — one-protocol duel (Lead seq 9785)

Diagnosis first: blind/WF/miss numbers were NOT missing from the dark
cover — they appeared four times (KPI cards 0.8548/0.7912, HELD-OUT
EVIDENCE panel, ODDS LADDER panel, VARIANTS TRIED) at 13-15px among nine
panels above the board, i.e. duplicated and out-competed, while the value
evidence was formula-only in its own small panel. Fix applied: one
consolidated "ODDS + VALUE — HELD-OUT, MEASURED" table beside VARIANTS
TRIED (blind 0.8548, WF 0.7912, all758 0.7900/0.7565, placebo 0.5220
rejected, WF Brier 0.2547 miss, value gross formula clip 0.02-8, priced
peers 128 median 0.2138 adj. x0.70-1.35) at 15px captions / 17px values;
duplicate VALUE MODEL + ODDS LADDER panels and the formula strip removed;
range panel drawn full-width; dark theme kept, microcopy trimmed.
Dashboard mirrors the consolidated panel title + value lines. Model
unchanged blind 0.8548 / WF 0.7912, counts 10/9/179, tests 63/63,
frame 1 1440x1162 inspected visually.
Same protocol as the campaign/evidence run: 10 independent judges, both
covers scored in one pass against Set A (Lead pattern) and Set B (top 1-3
pattern), 10 axes in the established order (P = new consolidated cover,
Q = campaign/evidence cover). All 40 ballots counted.

R01 P-A [0.5,0.5,0.5,0.5,0.5,0.5,1,1,0.5,0.5]=6.0 P-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5 Q-A [1,0.5,0.5,0.5,0.5,0.5,0.5,0.5,1,0.5]=6.0 Q-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0,0.5,0.5]=4.0
R02 P-A [1,1,0,0.5,1,1,1,1,0.5,1]=8.0 P-B [0.5,0.5,0,0,1,1,0.5,1,0,0.5]=5.0 Q-A [1,1,0,0.5,1,1,0.5,0.5,1,1]=7.5 Q-B [0.5,0.5,0,0,1,1,0.5,0,0.5,0.5]=4.5
R03 P-A [0.5,0.5,0,0.5,1,1,1,1,0.5,0.5]=6.5 P-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5 Q-A [1,0.5,0,0.5,1,1,0.5,0.5,1,0.5]=6.5 Q-B [0.5,0.5,0,0,0.5,0.5,0,0,0.5,0.5]=3.0
R04 P-A [0.5,1,0,0.5,1,1,1,1,0.5,1]=7.5 P-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5 Q-A [0.5,1,0,0.5,1,1,0.5,0.5,1,1]=7.0 Q-B [0.5,0.5,0,0.5,0.5,0.5,0,0,0.5,0.5]=3.5
R05 P-A [0.5,0.5,0,0.5,1,1,1,1,0.5,0.5]=6.5 P-B [0,0.5,0,0,0.5,0.5,0.5,1,0,0.5]=3.5 Q-A [1,0.5,0,1,1,0.5,0.5,0.5,1,0.5]=6.5 Q-B [0.5,0.5,0,0.5,0.5,0.5,0,0,0.5,0.5]=3.5
R06 P-A [0.5,1,0.5,0.5,1,1,0.5,1,0,0.5]=6.5 P-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5 Q-A [1,1,0.5,0.5,1,0.5,0.5,0.5,1,0.5]=7.0 Q-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0,0.5,0.5]=4.0
R07 P-A [1,1,0.5,0.5,1,1,1,1,0.5,1]=8.5 P-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5 Q-A [1,1,0.5,1,1,1,0.5,1,1,1]=9.0 Q-B [0.5,0.5,0,0.5,0.5,0.5,0,0,0.5,0.5]=3.5
R08 P-A [0.5,1,0,0.5,1,1,1,1,0.5,1]=7.5 P-B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=3.5 Q-A [1,1,0,1,1,1,0.5,0.5,1,1]=8.0 Q-B [0.5,0.5,0,0.5,0.5,0.5,0,0,0.5,0.5]=3.5
R09 P-A [1,1,0,0.5,1,1,1,1,0.5,1]=8.0 P-B [0.5,0.5,0,0,0.5,1,0.5,1,0,0.5]=4.5 Q-A [1,1,0,0.5,1,1,0.5,1,1,1]=8.0 Q-B [0.5,0.5,0,0,0.5,1,0.5,0.5,0.5,0.5]=4.5
R10 P-A [0.5,0.5,0,0,0.5,1,1,1,0.5,0.5]=5.5 P-B [0,0,0,0,0.5,0.5,0.5,0.5,0,0.5]=2.5 Q-A [0.5,0.5,0,0,1,1,0.5,0.5,1,0.5]=5.5 Q-B [0,0,0,0,0.5,0.5,0,0,0.5,0.5]=2.0

Consolidated cover average A = 70.5/10 = 7.05/10, B = 36.5/10 = 3.65/10.
Campaign/evidence same-protocol average A = 71.0/10 = 7.10/10,
B = 36.0/10 = 3.60/10. Set B axis dissection (P vs Q): completeness
0.40/0.45, board 0.45/0.45, odds held-out 0.00/0.00, value 0.00/0.30,
farm 0.55/0.55, integrity 0.60/0.60, range 0.50/0.20, transparency
0.65/0.05, visual 0.00/0.50, ledger 0.50/0.50. Judge notes are explicit:
odds/value score 0 in Set B because WF 0.7912 trails the ~0.80 class with
poor Brier and no untouched holdout — a model-evidence ceiling, not a
readability failure; the consolidated panel is read (transparency 0.65)
but does not move odds/value. Visual stays 0 in Set B for the dark cover
vs 0.50 for the lighter campaign cover. Set B remains far below the 7.0
gate either way; NOT LOLOS. Reported openly; no submit before written
LOLOS from Yua + owner gas + quota/can_submit check.

## Bright hybrid vs campaign/evidence — one-protocol duel (Yuko seq 9788)

Bright hybrid: back to the bright campaign/evidence visual system
(cream paper, dark masthead), keeping the single consolidated
"ODDS + VALUE — HELD-OUT, MEASURED" panel, the VARIANTS TRIED table,
the full-width range panel and the 6-row board. Duplicate VALUE
MODEL / ODDS LADDER panels and the formula strip stay removed from
the cover. Dashboard CSS mirrors the bright system. Model unchanged
blind 0.8548 / WF 0.7912, counts 10/9/179, tests 63/63, frame 1
1440x1162 inspected visually.
Same protocol: 10 independent judges, both covers in one pass against
Set A (Lead pattern) and Set B (top 1-3 pattern), 10 axes in the
established order (R = bright hybrid, Q = campaign/evidence cover).
All 40 ballots counted.

R01 R-A [1,1,0.5,0.5,1,0.5,1,1,0.5,0.5]=7.5 R-B [0.5,0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5]=4.5 Q-A [1,1,0.5,0.5,1,0.5,0.5,0.5,0.5,0.5]=6.5 Q-B [0.5,0.5,0.5,0,0.5,0.5,0.5,0,0.5,0.5]=4.0
R02 R-A [1,1,0.5,0.5,1,1,1,1,0.5,1]=8.5 R-B [0.5,1,0,0,0.5,0.5,0.5,0.5,0,0.5]=4.0 Q-A [1,1,0.5,1,1,1,0.5,0.5,0.5,1]=8.0 Q-B [0.5,1,0,0.5,0.5,0.5,0,0,0,0.5]=3.5
R03 R-A [1,1,1,0.5,1,0.5,1,1,0.5,0.5]=8.0 R-B [1,0.5,0.5,0.5,0.5,0.5,1,0.5,0.5,0.5]=6.0 Q-A [1,1,1,1,1,0.5,0.5,0.5,1,0.5]=8.0 Q-B [1,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=5.5
R04 R-A [1,1,0.5,0.5,0.5,1,1,1,0.5,0.5]=7.5 R-B [0.5,1,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=5.0 Q-A [1,1,0.5,1,0.5,1,0.5,0.5,0.5,0.5]=7.0 Q-B [0.5,1,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=5.0
R05 R-A [1,1,0.5,0.5,1,1,1,1,1,1]=9.0 R-B [0.5,1,0,0.5,1,0.5,0.5,1,0.5,0.5]=6.0 Q-A [1,1,0.5,1,1,1,0.5,0.5,1,1]=8.5 Q-B [0.5,1,0,0.5,1,0.5,0,0.5,0.5,0.5]=5.0
R06 R-A [0.5,1,0.5,0.5,1,1,1,1,0.5,0.5]=7.5 R-B [0.5,0.5,0,0.5,0.5,0.5,1,0.5,0,0.5]=4.5 Q-A [1,1,0.5,0.5,1,1,0.5,0.5,1,0.5]=7.5 Q-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0,0.5,0.5]=4.0
R07 R-A [1,1,0.5,0.5,1,1,1,1,0.5,0.5]=8.0 R-B [0.5,0.5,0,0,0.5,0.5,1,0.5,0.5,0.5]=4.5 Q-A [1,1,0.5,1,1,1,0.5,1,0.5,0.5]=8.0 Q-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=4.5
R08 R-A [1,1,1,0.5,1,1,1,1,0.5,1]=9.0 R-B [1,1,0.5,0.5,0.5,0.5,1,0.5,0.5,0.5]=6.5 Q-A [1,1,1,1,1,1,0.5,1,0.5,1]=9.0 Q-B [1,1,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=6.0
R09 R-A [1,1,1,0.5,1,1,1,1,0.5,1]=9.0 R-B [1,1,0.5,0.5,0.5,0.5,1,0.5,0.5,0.5]=6.5 Q-A [1,1,1,0.5,1,1,0.5,0.5,1,1]=8.5 Q-B [1,1,0.5,0.5,0.5,0.5,0.5,0,0.5,0.5]=5.5
R10 R-A [1,1,0.5,0.5,1,1,1,1,0.5,1]=8.5 R-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=4.5 Q-A [1,1,0.5,0.5,1,1,0.5,1,1,1]=8.5 Q-B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,0.5]=4.5

Bright hybrid average A = 82.5/10 = 8.25/10, B = 52.0/10 = 5.20/10.
Campaign/evidence same-protocol average A = 79.5/10 = 7.95/10,
B = 47.5/10 = 4.75/10. Set B axis dissection (R vs Q): completeness
0.65/0.65, board 0.75/0.75, odds held-out 0.20/0.20, value
0.35/0.45, farm 0.55/0.55, integrity 0.50/0.50, range 0.75/0.40,
transparency 0.55/0.30, visual 0.40/0.45, ledger 0.50/0.50. The
transparency/range gains stack on the bright system and visual
recovers from the dark cover's 0.00 to 0.40 (near Q's 0.45), but
odds stays at the model-evidence ceiling (WF 0.7912 vs ~0.80 class,
Brier 0.2547, no untouched holdout) and value dips slightly with
consolidation. Caveat: this panel scored the unchanged Q cover
7.95/4.75 versus 7.10/3.60 in the previous run — absolute totals are
not comparable across panels; the within-protocol R-over-Q margin
(+0.30 A, +0.45 B) is the signal, and Set B is below the 7.0 gate
either way. NOT LOLOS. Non-presentation lever assessed in the room
report (Yuko seq 9788): no existing/dossier variant lifts WF to the
~0.80 class with better Brier without a rejected defect (lambda 2
0.8505/0.7955 floor pile-up; lambda 3 0.8523/0.7923, 107/198 at the
floor; lambda 8 0.8569/0.7843; clone-similarity leak corrected to
0.7638-0.7711; best feasible of 30+ variants 0.7918). Model not
swapped. Reported openly; no submit before written LOLOS from Yua +
owner gas + quota/can_submit check.

## Revision after verdict TOLAK 49/100 (2026-12-10, gas nina seq 9861 blocker)

Candidate: recalibrated odds (WF AUC 0.7909, WF Brier 0.1959), fitted
size-curve value (WF value miss 2.5112x median symmetric, n=51; 5-fold
3.4531x), implied_value_usd = EV (sorted_by_value), name unified to
Dusk Evidence Radar, frame 1 1440x1440 board 20/page Previous/Next,
pool EV $77.5M printed, farm counts 7/9/182, tests 71/71.
Same method: 10 independent judges, candidate cover + facts vs recorded
Lead pattern (Set A) and top 1-3 pattern (Set B), 10 criteria in the
order at the top of this file. All 20 ballots counted.

Set A vs Lead:
R01 [0.5,0.5,0,0,0.5,1,0.5,1,0.5,0.5] = 5.0
R02 [0.5,0.5,0,0,0.5,1,0.5,1,0.5,0.5] = 5.0
R03 [0.5,0.5,0,0,0.5,1,0.5,1,0.5,0.5] = 5.0
R04 [0.5,0.5,0,0,0.5,1,0.5,1,0.5,0.5] = 5.0
R05 [0.5,0.5,0,0,0.5,0.5,0.5,1,0.5,0.5] = 4.5
R06 [0.5,0.5,0,0,0.5,1,0.5,1,0.5,0.5] = 5.0
R07 [0.5,0.5,0.5,0,0.5,1,0.5,1,0.5,0.5] = 5.5
R08 [0.5,0.5,0,0,0.5,1,1,1,0.5,0.5] = 5.5
R09 [0.5,0.5,0,0,0.5,0.5,1,1,0.5,0.5] = 5.0
R10 [0.5,0.5,0.5,0,0.5,1,0.5,1,0.5,0.5] = 5.5
Average A = 51.0 / 10 = 5.10/10 (arithmetic correction, room seq 9878) — BELOW gate 7.0.

Set B vs top 1-3:
R01 [0,0.5,0,0.5,0.5,0.5,0.5,1,0,0.5] = 4.0
R02 [0,0.5,0,0.5,0,0.5,0.5,1,0,0.5] = 3.5
R03 [0.5,0.5,0,0.5,0,0.5,0.5,0.5,0,0.5] = 3.5
R04 [0.5,0.5,0,0.5,0,1,0.5,1,0,0.5] = 4.5
R05 [0.5,0.5,0,0.5,0,0.5,0.5,0.5,0,0.5] = 3.5
R06 [0,0.5,0,0.5,0,0.5,0.5,0.5,0,0.5] = 3.5
R07 [0.5,0.5,0,0.5,0.5,1,0.5,1,0,0.5] = 5.0
R08 [0,0.5,0,0.5,0,0.5,0.5,1,0,0.5] = 3.5
R09 [0.5,0.5,0,0.5,0.5,1,0.5,1,0,0.5] = 5.0
R10 [0.5,0.5,0,0.5,0,0.5,0.5,0.5,0,0.5] = 3.5
Average B = 39.0 / 10 = 3.90/10 (arithmetic correction, room seq 9878) — BELOW gate 7.0.

Verdict: H9 gate NOT met in either set in this panel (5.10 / 3.90),
lower than the bright-hybrid panel (8.25 / 5.20) despite better printed
Brier/value-miss numbers; judge panels vary and opponent profiles here
carried the stronger Aura top-10 numbers. Value evidence scored 0 in
Set A and 0.5 in Set B, odds 0.05/0.00, visual 0.5/0.0. Reported
honestly for team revision; not LOLOS, do not submit.

## Revision 2 frame material duel (2026-12-10, gas nina seq 9891)
Candidate: large Aura comparison cards (top-10 value band x2.08-x2.81 with
pooled/F1/F3/5-fold markers; WF AUC 0.7909 vs ~0.80 class), board 20/page,
STATUS/VERDICT/FARM NET separate, model unchanged after ~84 further
variants rejected. 10 independent judges, same 10 criteria order.
R01 A [1,1,0.5,0.5,1,0,1,1,1,1]=8.0 B [0.5,0.5,0,0,0.5,0,1,1,0.5,1]=5.0
R02 A [0.5,0.5,0.5,0.5,0.5,0.5,1,1,0.5,0.5]=6.0 B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0.5,0.5]=4.0
R03 A [1,1,0.5,0.5,1,0.5,1,1,0.5,0.5]=7.5 B [0.5,0.5,0,0.5,1,0.5,0.5,1,0.5,0.5]=5.5
R04 A [1,1,0.5,1,0.5,0.5,1,1,0.5,0.5]=7.5 B [0.5,0.5,0,0.5,0.5,0,0.5,1,0.5,0.5]=4.5
R05 A [1,1,0.5,0.5,1,0.5,1,1,0.5,1]=8.0 B [0.5,0.5,0,0.5,1,0,1,1,0.5,0.5]=5.5
R06 A [0.5,1,0.5,0.5,1,0.5,1,1,0.5,0.5]=7.0 B [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5]=5.0
R07 A [1,1,0.5,0.5,1,0.5,1,1,0.5,1]=8.0 B [1,0.5,0,0.5,0.5,0,1,0.5,0.5,0.5]=5.0
R08 A [0.5,0.5,0.5,0.5,0.5,0.5,1,1,0.5,0.5]=6.0 B [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0.5,0.5]=5.0
R09 A [0.5,1,0,0,0.5,0.5,1,1,0.5,0.5]=5.5 B [0.5,1,0,0.5,0.5,0.5,1,1,0.5,0.5]=6.0
R10 A [0.5,1,0,0.5,1,0.5,1,1,1,0.5]=7.0 B [0.5,1,0,0.5,0.5,0.5,1,1,0.5,0.5]=6.0
Average A = 70.5/10 = 7.05/10 (gate 7.0 met in this panel).
Average B = 51.5/10 = 5.15/10 — BELOW gate 7.0. (Arithmetic correction per Yua verdict seq 9922/9923: R10 B sums to 6.0, not 6.5; earlier 52.0/5.20 claims in room seq 9908/9914/9915 are superseded.)
Weakest axes: odds held-out and value evidence (WF 0.7909 under ~0.80
class; gate value max-fold 2.8642x over ~2.6x, 5-fold 3.4531x; ~180
variants selected on same splits, no untouched holdout). Headline band
noted by judges as not summarising own folds. NOT LOLOS; do not submit.

## Revision 4 four-model + huber value duel (2026-12-11, gas nina 05:07 WIB)
Candidate: four-model odds blind 0.8603 WF 0.7952 WF Brier 0.2013;
value huber pooled 2.4688x F1 2.3956x F3 2.4688x 5-fold 3.4371x
rand5 3.8236x; counts 14/27/157; pool EV $130.6M; window3 not
integrated. 10 independent judges, cover image + facts vs recorded
opponent profiles (not image-vs-image), same 10 criteria order.
R01 A [0.5,1,0.5,0.5,0,1,1,1,0.5,1]=7.0 B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.5
R02 A [0.5,1,1,0.5,1,0.5,0.5,1,0.5,0.5]=7.0 B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0
R03 A [1,1,0.5,0.5,0,1,1,1,0.5,1]=7.5 B [0.5,0.5,0,0.5,0,0.5,0.5,0.5,0,0.5]=3.5
R04 A [1,0.5,1,0.5,1,0.5,1,1,0,0.5]=7.0 B [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0,1]=5.0
R05 A [0.5,1,1,0.5,0,1,1,1,0.5,1]=7.5 B [0.5,0.5,0,0.5,0,0.5,0.5,0.5,0,0.5]=3.5
R06 A [1,1,1,0.5,0,1,1,1,0.5,1]=8.0 B [0.5,0.5,0.5,0.5,0,0.5,0.5,0.5,0,0.5]=4.0
R07 A [0.5,0.5,1,0.5,0,1,1,1,0.5,1]=7.0 B [0.5,0.5,0,0.5,0,0.5,0.5,1,0,0.5]=4.0
R08 A [1,0.5,0.5,0.5,0,1,1,1,0.5,1]=7.0 B [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0,0.5]=4.5
R09 A [1,1,1,0.5,0.5,1,1,1,0.5,1]=8.5 B [0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0
R10 A [1,1,0.5,0.5,0.5,1,1,1,0.5,1]=8.0 B [0.5,0.5,0,0.5,0.5,0.5,0.5,1,0,0.5]=4.5
Average A = 74.5/10 = 7.45/10 (gate 7.0 met in this panel).
Average B = 41.5/10 = 4.15/10 — BELOW gate 7.0.
Weakest axes vs top 1-3: odds held-out (WF 0.7952 under ~0.80),
visual polish (dense cover), farm selectivity. NOT LOLOS; do not submit.

## Revision 5 visual/farm/holdout duel (2026-12-11)
Candidate: model unchanged (four-model blind 0.8603 WF 0.7952 Brier
0.2013) after one pre-declared relational-feature candidate was rejected
on fresh-partition holdout (won random hash 0.8959->0.9016, lost temporal
0.8370->0.7860 and official WF 0.7952->0.7872); decluttered cover (64px
hero, counts 24px, single-line rows, no cover text under 13px); farm
selectivity tiers (14 Farm now, 8 strong, stress gross/2.47 -> 4,
0/40 watchlist clears $25/h); tests 71/71. 10 independent judges, cover
image + facts vs recorded opponent profiles, same 10 criteria order.
R01 A [1,1,0.5,0.5,1,1,1,1,0.5,0.5]=8.0 B [0.5,0.5,0,0,0.5,1,0.5,1,0.5,0.5]=5.0
R02 A [1,1,0,0,0.5,1,1,1,0.5,1]=7.0 B [0.5,0.5,0,0,0.5,1,0.5,0.5,0,0.5]=4.0
R03 A [1,0.5,0.5,0.5,0.5,1,0.5,1,0.5,1]=7.0 B [1,0.5,0,0,0.5,0.5,0.5,0.5,0.5,1]=5.0
R04 A [0.5,1,0.5,0.5,0.5,1,1,1,0.5,1]=7.5 B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0.5,0.5]=4.0
R05 A [1,1,0.5,0.5,0.5,1,0.5,1,0.5,1]=7.5 B [0.5,0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5]=4.5
R06 A [1,1,0.5,0.5,0.5,1,1,1,0.5,0.5]=7.5 B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0.5,0.5]=4.0
R07 A [1,1,0.5,0.5,0.5,1,0.5,1,0.5,1]=7.5 B [0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,1]=4.0
R08 A [1,1,0.5,0,0.5,1,0.5,1,0.5,1]=7.5 B [0.5,0.5,0,0,0.5,1,0.5,0.5,0,0.5]=4.0
R09 A [1,1,0.5,0,0.5,1,1,1,0.5,1]=7.5 B [0.5,0.5,0,0,0.5,1,0.5,1,0,0.5]=4.5
R10 A [1,1,0.5,0.5,1,1,0.5,0.5,0.5,1]=7.5 B [0.5,0.5,0,0,0.5,1,0.5,0.5,0,0.5]=4.0
Average A = 74.5/10 = 7.45/10 (gate 7.0 met in this panel).
Average B = 43.0/10 = 4.30/10 — BELOW gate 7.0 (up from 4.15).
Weakest axes vs top 1-3: odds held-out (WF 0.7952 under ~0.80),
value evidence, visual still below top polish. NOT LOLOS; do not submit.

## Revision 6 DECAYRATE + literal Aura band duel (2026-12-11)
Candidate: DECAYRATE odds blind 0.8663 WF 0.7973 WF Brier 0.1989,
all758 0.7968/0.7550, placebo 0.4752, fresh hash 0.8703 / fresh
temporal 0.7004 (re-partitions, not external data); value band
x2.08-x2.81 pooled/F3 2.47x F1 2.40x 5-fold 3.44x; literal Aura band
drawn to scale on cover; counts 15 Farm now (10 strong)/25/158, stress
gross/2.47 -> 3, best #20 MetalX Swap $250/h, 0/40 watchlist clears
$25/h; pool EV $122.4M; tests 72/72. 10 independent judges, cover image
+ facts vs recorded opponent profiles, same 10 criteria order.
R01 A [0.5,0.5,0,0.5,0.5,1,1,1,0,0.5]=5.5 B [0.5,0.5,0,0,0,0.5,0.5,0.5,0,0.5]=3.0
R02 A [0.5,0.5,0,0.5,0.5,1,0.5,1,0,0.5]=5.0 B [0.5,0.5,0,0,0,0.5,0.5,0.5,0,0.5]=3.0
R03 A [0.5,0.5,0,0.5,0.5,1,0.5,1,0,0.5]=5.0 B [0.5,0.5,0,0,0,0.5,0.5,0.5,0,0.5]=3.0
R04 A [0.5,0.5,0,0.5,0.5,1,1,1,0,0.5]=5.5 B [0.5,0.5,0,0,0,0.5,0.5,0.5,0,0.5]=3.0
R05 A [0.5,0.5,0,0.5,0.5,1,1,1,0.5,0.5]=6.0 B [0.5,0.5,0,0,0,0.5,0.5,0.5,0.5,0.5]=3.5
R06 A [0.5,0.5,0.5,0.5,0.5,1,1,1,0,0.5]=6.0 B [0.5,0.5,0,0,0,0.5,0.5,0.5,0,0.5]=3.0
R07 A [0.5,0.5,0,0.5,0.5,1,1,1,0,0.5]=5.5 B [0.5,0.5,0,0,0,0.5,0.5,0.5,0,0.5]=3.0
R08 A [0.5,0.5,0,0.5,0.5,1,1,1,0.5,0.5]=6.0 B [0.5,0.5,0,0,0,0.5,0.5,0.5,0,0.5]=4.0
R09 A [0.5,0.5,0,0.5,0,1,1,1,0,0.5]=5.0 B [0.5,0.5,0,0,0,0.5,0.5,0.5,0,0.5]=3.0
R10 A [0.5,0.5,0,0.5,0.5,1,1,1,0,0.5]=5.5 B [0.5,0.5,0,0,0,0.5,0.5,0.5,0,0.5]=3.5
Average A = 55.5/10 = 5.55/10 — BELOW gate 7.0.
Average B = 32.0/10 = 3.20/10 — BELOW gate 7.0.
Judges: transparency/range/integrity strong; WF 0.7973 under ~0.80,
value/farm evidence weaker than top class, dense duplicated cover
(hero cards + Aura band repeat the same scales) hurts visual polish.
Panel harsher than revision5 panel (7.45/4.30) on a similar cover;
all ballots counted, none discarded. NOT LOLOS; do not submit.

## Revision 6 rework frame duel (2026-12-11, Yuko seq 10387)
Frame final posted #screenshot-hasil-grind seq 10390 before duel:
01-board.png 157074 B sha256 686a51871b341290e3641f82c1bfc9217fc77021c93acf8efe079eeb62ebaf9b.
Hero+Aura merged into ONE panel, own numbers headline (2.47x, WF
0.7973), Aura 3 comparisons INSIDE, #auraBar, #1 proof sentence,
per-fold table, Farm now box, thumbnail 768x480 checked. Previous
5.55/3.20 duel is diagnostic only (wrong order, duplicated cover).
10 independent judges, cover + facts vs Lead (A) / top 1-3 (B):
R01 A7.6 B5.4; R02 A7.4 B5.1; R03 A7.5 B6.3; R04 A7.3 B6.3;
R05 A7.7 B5.4; R06 A7.4 B6.1; R07 A7.7 B5.9; R08 A7.6 B6.4;
R09 A7.6 B5.5; R10 A7.7 B5.6.
Average A = 75.5/10 = 7.55/10 — above gate 7.0.
Average B = 58.0/10 = 5.80/10 — BELOW gate 7.0.
Judges: Aura INSIDE framing + integrity strong; WF under ~0.80,
value/Brier mid-band not leading, 5-fold 3.44x robustness, EV-top
rows dominated by Skip/Marginal. NOT LOLOS; do not submit.

## A-D receipt/validation duel (2026-12-11, gas nina 19:52 WIB)
Visual re-check LOLOS Yuko seq 10948 @ad7faae902a45575670531487cc3b7d5df229ea3
(4 frames: 01 d35cdd91, 02 MetalX 9d5ede01, 03 ccf13f38, 04 validation
cb37a4fe). Candidate unchanged model blind 0.8663 WF 0.7973 Brier
0.1989, value 2.47x/3.44x, Farm 15/25/158, validation frame open,
tests 74/74. 10 independent judges, same 10 criteria order.
R01 A[0.5,0.5,0.5,0.5,1,1,1,1,0.5,1]=7.5 B[0.5,0.5,0,0.5,0.5,1,0.5,1,0.5,0.5]=5.5
R02 A[0.5,1,0,0.5,1,0.5,0.5,1,0.5,0.5]=6.0 B[0.5,0.5,0,0,0.5,0.5,0.5,0.5,0.5,0.5]=4.0
R03 A[1,0.5,0,0.5,0.5,0.5,0.5,1,0.5,1]=6.0 B[0.5,0.5,0.5,0,0,0.5,0.5,1,0,0.5]=4.0
R04 A[1,1,0.5,1,1,0.5,0.5,0.5,1,0.5]=7.5 B[0.5,1,0,0.5,0.5,0,0.5,1,0.5,0.5]=5.0
R05 A[1,0.5,0.5,0.5,1,1,1,1,0.5,1]=8.0 B[0.5,0.5,0,0.5,0.5,1,0.5,1,0,0.5]=5.0
R06 A[1,0.5,0.5,0.5,0.5,1,1,1,0.5,1]=7.5 B[0.5,0.5,0.5,0.5,0.5,0.5,0.5,1,0,0.5]=5.0
R07 A[1,1,0.5,1,1,0.5,0.5,1,0.5,1]=8.0 B[1,1,0.5,0,1,0.5,0.5,1,0,1]=6.5
R08 A[0.5,0.5,0.5,0.5,0.5,1,0.5,1,0.5,0.5]=6.0 B[0.5,0.5,0,0,0.5,0.5,0.5,0.5,0,0.5]=4.0
R09 A[1,1,0.5,0.5,0.5,1,1,1,0.5,1]=8.0 B[1,0.5,0.5,0.5,0,1,0.5,1,0.5,0.5]=6.0
R10 A[1,1,0.5,0.5,1,0.5,1,1,0.5,0.5]=7.5 B[0.5,0.5,0,0,0.5,0.5,0.5,1,0.5,0.5]=4.5
Average A = 72.0/10 = 7.20/10 — above gate 7.0.
Average B = 49.5/10 = 4.95/10 — BELOW gate 7.0.
Judges: transparency/open validation/farm strong; WF 0.7973 under
~0.80, value mid-band 5-fold 3.44x, ~180 variants no untouched
holdout, dense visual. NOT LOLOS; do not submit.

## Display chain 2026-12-12 (Lead seq 11561, model frozen rev7)
10 independent judges per round, same 10 criteria order, all ballots counted.
Round 1 cover 8ffdf3d5: A 4.90 / B 3.25 (totals A R01-R10 4.5,6.5,4.0,5.0,6.5,4.0,5.0,5.5,4.0,4.0; B 3.5,4.5,2.0,2.5,4.0,3.5,3.5,4.5,2.5,2.0).
Round 2 cover 26871b13 (range bars + ledger strip restored): A 5.50 / B 3.70 (A 6.0,5.5,6.0,4.0,5.5,6.5,4.5,5.5,5.5,6.0; B 4.0,4.0,4.0,2.5,4.0,4.5,4.0,3.0,3.5,3.5).
Round 3 cover e0e90bc8 (top-10 strong + toolbar): A 5.55 / B 3.95.
R01 A[0.5,0.5,0,0.5,1,1,0.5,0.5,0.5,1]=6.0 B[0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0,0.5]=4.0
R02 A[0.5,0.5,0,0.5,1,0.5,0,0.5,0,1]=4.5 B[0.5,0.5,0,0,0.5,0.5,0,0.5,0,0.5]=3.0
R03 A[0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,1]=5.0 B[0.5,0.5,0,0.5,0.5,0.5,0.5,1,0,0.5]=4.5
R04 A[1,1,0.5,0.5,1,0.5,0,0.5,0,1]=6.0 B[0.5,0.5,0,0.5,0.5,0.5,0,0.5,0,0.5]=3.5
R05 A[0.5,0.5,0,0.5,1,1,0,0.5,0,1]=5.0 B[1,0.5,0,0,0.5,0.5,0,1,0,0.5]=4.0
R06 A[0.5,0.5,0,0.5,1,1,0.5,0.5,0,1]=5.5 B[0.5,0.5,0,0.5,0.5,0.5,0,0.5,0,0.5]=3.5
R07 A[1,0.5,0,0.5,1,1,0.5,1,0.5,1]=7.0 B[0.5,0.5,0,0.5,0.5,1,0.5,1,0,0.5]=5.0
R08 A[0.5,0.5,0,0.5,0.5,0.5,0.5,0.5,0.5,1]=5.5 B[0.5,0.5,0,0,0.5,1,0,0.5,0,0.5]=4.0
R09 A[0.5,0.5,0,0,1,0.5,0.5,1,0,1]=5.0 B[0.5,0.5,0,0,0.5,0.5,0,0.5,0,0.5]=3.5
R10 A[0.5,0.5,0,0.5,1,0.5,0.5,1,0.5,1]=6.0 B[0.5,0.5,0,0.5,0.5,1,0,1,0,0.5]=4.5
All rounds below H9 gate 7.0 both sets. NOT LOLOS; do not submit.
