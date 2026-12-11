# Dusk Evidence Radar

[![make.fun · token-radar-01](https://make.fun/badge/token-radar-01.svg)](https://make.fun/bounty/token-radar-01?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)
[![rank](https://make.fun/badge/token-radar-01/ninahamdah/dusk-evidence-radar/rank.svg)](https://make.fun/bounty/token-radar-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)
[![reward](https://make.fun/badge/token-radar-01/ninahamdah/dusk-evidence-radar/reward.svg)](https://make.fun/bounty/token-radar-01?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)

A token-launch radar for the make.fun `token-radar-01` bounty. It reads the
frozen protocol snapshot, ranks the protocols that record no token yet by EV
(gross implied launch value × launch odds), and turns each ranking into a
concrete weekly farm plan with live economics.

## What it does

- Scores and ranks every rankable pre-token protocol in the snapshot — 198
  by EV (`ev_value_usd = round(gross_implied_value_usd × odds)`, deposited also as `implied_value_usd`); odds from the
  rank614 ensemble below, horizon = probability of recording a live token,
  undiscounted at launch), including all 40 watchlist protocols. Bridge, liquid
  staking/restaking, restaked-BTC and CEX categories, version-suffixed,
  wrapped/staked/staking and exchange-prefixed names are never ranked.
- Prices a hypothetical launch with a Huber ridge-fitted size curve:
  log10(mcap/TVL) on log10 TVL (centred, squared), listing age and shrunk
  category intercepts, no growth feature, fitted on 128 priced live
  protocols. Walk-forward value miss is 2.47x median symmetric ratio on 51
  priced-live test rows (F1 2.40x, F3 2.47x, 5-fold 3.44x, random-5-fold
  3.82x — worse than before; the previous category-median price missed by
  5.26x).
  `implied_value_usd` deposited is the odds-weighted EV (gross is
  `gross_implied_value_usd`), so the ranked board is non-increasing in it.
- Estimates launch odds with a logit-averaged four-model ensemble on
  rank614 (198 rankable + 416 live-token): token and catchain models share
  an interact base (14-feature pruned logit + scaled relational logit + era
  interactions) and add name-token / category-by-chain live-rates plus
  recency-decayed category/chain live-rates (DECAYRATE, half-life
  365/1095d, leave-self-out, revision6); view1 is the pruned logit alone;
  both is interact base plus both rate tails and the decay tail.
  Standardised, L2 lambda=4.5, rate prior weight 16, logit-averaged, no
  market-cap/symbol/gecko feature. Held-out: rank614 blind AUC 0.8663,
  walk-forward AUC 0.7973 (still under the ~0.80 class) with WF Brier
  0.1989 after train-only intercept recalibration; all758 transparency
  0.7968 / 0.7550; placebo 0.4752. DECAYRATE was the only one of 6
  pre-declared revision6 candidates that rose on official blind/WF and
  both fresh partitions (fresh hash 0.8703, fresh temporal 0.7004) while
  still missing WF ~0.80 (see VALIDATION.md).
- Lets the reader set capital, a plan cap, drop-share, eligibility and horizon
  (defaults re-based: $10,000 / $10,000 / 12 weeks, less 4.0%/yr T-bill carry
  on deployed capital); every net-per-hour figure and Farm now / Marginal /
  Skip verdict recomputes live. Verdict lines: Marginal ≥ $0/h is the
  break-even hurdle (net already deducts gas + T-bill carry, so ≥ $0 beats
  parking the capital in T-bills); Farm now ≥ $25/h is the wage hurdle for
  the active time (setup + 15-minute weekly check) and odds uncertainty —
  roughly $100–$150 net over 12 weeks at the defaults, ~1–1.5% above the
  carry already charged. Sensitivity: pre-re-base counts 11/29/158, old $8
  line history is in `VALIDATION.md`; current defaults give 15 Farm now /
  25 Marginal / 158 Skip, collapsing to 6/8/184 under halved drop-share or eligibility.
- Opens receipt-first: hero Farm now 15 (10 strong, best #20 MetalX Swap
  $250/h), four KPI cards, and the Aura band (value 2.47x INSIDE
  x2.08-x2.81, WF AUC 0.7973 INSIDE but under class ~0.80, Brier 0.1989
  INSIDE). The board opens action-first sorted by farm net/hour
  (15 Farm now + 5 Marginal; # is the EV rank, EV sort stays in the menu;
  Skip 158 is one line on the cover and reachable via Next/Skip chip).
- Accounts for the whole snapshot: 758 = 198 ranked + 416 live-token set
  aside + 144 pre-token never ranked (wrapped/bridge/CEX/version/exchange),
  with a ledger naming every protocol.

## Run it

Node 22 or newer, standard library only:

```sh
node main.ts --input /path/to/snapshot.json --output out
```

With no flags it reads `/input/snapshot.json` and writes `/output`, as the
grader runs it. Output: `board.json`, `data.js`, `dashboard/`,
`screenshots/` and `dossier.json`. Open `dashboard/index.html` in a browser
(it loads `../data.js`, so keep the folder layout intact).

## Check it

```sh
node tools/test-features.mjs
```

That reruns the program twice and demands byte-identical output, gates the
board (rows, ranks, watchlist, farm steps), and exercises the dashboard's
filter, search, chain, chip, tier, sort, pagination, reset, export and
slider logic directly.

See `VALIDATION.md` and `evidence/validation-results.json` for the model
write-up, per-repetition/per-fold numbers, placebo and sensitivity.
`python3 tools/validate-model.py` reproduces the validation numbers;
`evidence/blind-splits.json.gz` is the locked split file (file sha256
495b35f42083e386014d33a4330cc3a78dbed6e861fe1d30452b826feb2a04dc;
decompressed JSON sha256
239e8efe44042fd6ffa59a32aa68d010060f8dad48e6dbfeda8f4772f7b35a4e).
Board, data, dossier and transcript deliverables are committed in this repo.

## License

MIT — see `LICENSE`.
