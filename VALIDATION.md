# Validation notes — Dusk Signal Radar

Written for this entry, in our own words, about our own measurements.
Reproduce with `python3 tools/validate-model.py`; full per-repetition and
per-fold output is committed at `evidence/validation-results.json`, and the
locked split file at `evidence/blind-splits.json.gz` (sha256
239e8efe44042fd6ffa59a32aa68d010060f8dad48e6dbfeda8f4772f7b35a4e).

## Universes — labelled, never mixed

- **Gate universe rank614** = 198 rankable pre-token protocols + 416
  live-token protocols. The 144 never-ranked pre-token protocols
  (wrapped/bridge/CEX/version/exchange) are excluded from odds fitting and
  evaluation, and remain named in the 758 ledger.
- **Transparency universe all758** = every protocol in the snapshot. Its
  numbers are reported alongside, not hidden.
- The previous all758 model measured blind 0.8275 / WF pooled 0.7408
  (nested 0.8265 / 0.7424), labelled selection-bias exploratory. Those
  numbers belong to that model and universe; they are not rank614 claims.

## The model being validated

Rankable excludes Bridge, Canonical Bridge, Liquid Staking, Liquid
Restaking, Restaked BTC and CEX categories, version-suffixed names, names
carrying the whole word wrapped/staked/staking, and exchange-prefixed
names. Implied launch value is TVL × median live-peer market-cap/TVL
(category median with at least three priced peers, otherwise global),
clipped to [0.02, 8], times a maturity/growth adjustment. The board is the
whole 198-strong rankable pool, including all 40 watchlist names, ordered
by implied value. Bootstrap rank p10–p90 comes from 200 deterministic
resamples of priced-peer ratios.

Launch odds are a nested two-view fusion declared in advance:

- View 1: 14-feature pruned logit — log TVL, clamped 7-day growth,
  train-only shrunk category live-rate, versioned flag, eight name
  keywords (liquid/dex/sol/bridge/stake/eth/yield/perp), age and age².
- View 2: scaled relational logit retaining cohort-rank percentiles
  (all/category/primary-chain TVL), clone/family live-rate and count,
  category/chain rates, cohort size and missingness flags.
- Features are standardised on the training fold, L2 lambda = 3,
  coefficients are fitted (not hand-set), and the fusion weight is chosen
  only by inner 5-fold out-of-fold AUC (seed 777, simplex step 0.1).
- No market-cap, symbol or gecko feature is used anywhere.

Odds weight the farm economics; they never move the rank. Every farm plan
has 8 costed steps (amounts, gas planning estimates and minutes).

## Measured numbers (our own implementation)

| Universe | Blind AUC (mean ± sd) | Blind Brier | WF pooled AUC | WF Brier |
| --- | --- | --- | --- | --- |
| rank614 (gate) | 0.8573 ± 0.0112 | 0.1476 | 0.7502 | 0.2408 |
| all758 (transparency) | 0.8009 ± 0.0206 | 0.1841 | 0.7176 | 0.2248 |

Blind protocol: locked repeated stratified 60/40 ×10 splits, filtered to
each universe. Walk-forward: expanding date folds with a 10-day embargo,
pooled out-of-fold AUC; per-fold rows are in the evidence JSON (fold F2 has
a single test row by construction of the locked protocol and contributes
to the pooled figure only).

Placebo: permuting training labels on blind repetition 1 (rank614, seed
20261210) collapses AUC to 0.5027 — rejected as signal, as it should be.
Sensitivity: lambda 1 gives rank614 blind 0.8535 / WF 0.7549; lambda 10
gives 0.8622 / 0.7417, so the headline does not hinge on one penalty value.
Integrity: 198/198 ranked rows recomputed from the frozen snapshot and
ledger 758/758 named, both shown on the dashboard strip.

## Accounting and slug representation

758 = 198 ranked + 416 live-token set aside + 144 pre-token never ranked.
All 40 watchlist protocols are ranked; 158 ranked rows sit beyond the
watchlist. Representation slugs are never ranked as protocols in their own
right: `wbtc` and other bridge/wrapped names, `binance-staked-eth` and
`coinbase-wrapped-staked-eth` (liquid-staking receipts), and `usdcx`
(stablecoin wrapper) sit in the ledger with their set-aside status — the
4/5 such 1:1 USDC/BTC/ETH representation slugs are recorded here and in
the board metadata rather than silently dropped.

## What this does not claim

An implied value is a scenario priced from today's peers, not a forecast
and not a promise that a token will exist. A protocol on this board
*records* no token in the frozen snapshot; that is not proof none exists
anywhere. Farm economics assume an active-farmer base of 10% of TVL and
the reader's own capital, plan cap, drop-share and horizon.
