# Validation notes — Dusk Signal Radar

Written for this entry, in our own words, about our own measurements.

## The model being validated

Every rankable protocol that records no token (`gecko_id` and `symbol` both
null) is scored. Rankable excludes Bridge, Canonical Bridge, Liquid Staking,
Liquid Restaking, Restaked BTC and CEX categories, names ending in a version
marker (space V2/v2/2.0 style), names carrying the whole word
wrapped/staked/staking, and exchange-prefixed names (Binance, Coinbase,
Bybit, Kraken, Bitget, OKX, Bitfinex, Gemini). Its implied launch value is
its TVL multiplied by a peer ratio — the
median market-cap/TVL of priced live protocols in the same category, or the
global median when a category offers fewer than three priced peers — clipped
to [0.02, 8], then multiplied by a maturity/growth adjustment:
`clip((0.82 + 0.36·(1 − exp(−age_days/540))) · (1 + 0.006·clip(change_7d, −25, 25)), 0.70, 1.35)`.
A missing listing date counts as 365 days; a missing 7-day change is neutral.
The whole rankable pool — 198 protocols, including all 40 watchlist names —
forms the board, ordered by implied value descending.

Launch odds come from a logistic score over log TVL, listing age, chain
count and the category's live-token rate, each counted from the snapshot.
Odds weight the farm economics; they never move the rank.

## Measured numbers

| Measure | Value |
| --- | --- |
| Blind AUC | 0.8275 |
| Walk-forward AUC | 0.7408 |
| Nested blind AUC | 0.8265 |
| Nested walk-forward AUC | 0.7424 |

These are the numbers we measured for this approach. The blind AUC of
0.8275 is below the team bar of 0.83. We are showing it as measured rather
than rounding it up or quietly swapping in a friendlier split; the nested
figures (0.8265 blind, 0.7424 walk-forward) say the same thing from a second
angle, which is exactly why they are on the page too.

## Accounting check

The snapshot holds 758 protocols. The board ranks 198 of them. Another 416
record a live token and are set aside as comparables. The remaining 144
record no token but are never ranked (wrapped/bridge/CEX/version/exchange)
— they are still named, with that status, in the ledger. All 40 watchlist
protocols are ranked; 158 ranked rows sit beyond the watchlist.

## What this does not claim

An implied value is a scenario priced from today's peers, not a forecast and
not a promise that a token will exist. A protocol on this board *records* no
token in the frozen snapshot; that is not proof none exists anywhere. Farm
economics assume an active-farmer base of 10% of TVL and the reader's own
capital, plan cap, drop-share and horizon — change those inputs and the
verdicts change with them, which is the point of showing the maths.
