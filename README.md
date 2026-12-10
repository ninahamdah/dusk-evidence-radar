# Dusk Signal Radar

[![make.fun · token-radar-01](https://make.fun/badge/token-radar-01.svg)](https://make.fun/bounty/token-radar-01?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)
[![rank](https://make.fun/badge/token-radar-01/ninahamdah/dusk-evidence-radar/rank.svg)](https://make.fun/bounty/token-radar-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)
[![reward](https://make.fun/badge/token-radar-01/ninahamdah/dusk-evidence-radar/reward.svg)](https://make.fun/bounty/token-radar-01?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)

A token-launch radar for the make.fun `token-radar-01` bounty. It reads the
frozen protocol snapshot, ranks the protocols that record no token yet by EV
(gross implied launch value × launch odds), and turns each ranking into a
concrete weekly farm plan with live economics.

## What it does

- Scores and ranks every rankable pre-token protocol in the snapshot — 198
  by EV (`ev_value_usd = round(implied_value_usd × odds)`; odds from the
  rank614 ensemble below, horizon = probability of recording a live token,
  undiscounted at launch), including all 40 watchlist protocols. Bridge, liquid
  staking/restaking, restaked-BTC and CEX categories, version-suffixed,
  wrapped/staked/staking and exchange-prefixed names are never ranked.
- Prices a hypothetical launch as TVL × the median market-cap/TVL of priced
  live peers in the same category (global median when a category has fewer
  than three priced peers), clipped to [0.02, 8], times a maturity/growth
  adjustment built from listing age and 7-day TVL change.
- Estimates launch odds with an logit-averaged two-model ensemble on rank614
  (198 rankable + 416 live-token): a shared interact base (14-feature pruned
  logit + scaled relational logit + era interactions), plus name-token
  live-rates in model B and
  category-by-chain live-rates in model C. Standardised, L2 lambda=4.5, rate prior weight 16, logit-averaged, no market-cap/symbol/gecko feature. Held-out: rank614 blind
  AUC 0.8548, walk-forward 0.7912; all758 transparency 0.7900 / 0.7565.
- Lets the reader set capital, a plan cap, drop-share, eligibility and horizon
  (defaults re-based: $10,000 / $10,000 / 12 weeks, less 4.0%/yr T-bill carry
  on deployed capital); every net-per-hour figure and Farm now / Marginal /
  Skip verdict recomputes live. Verdict lines: Marginal ≥ $0/h is the
  break-even hurdle (net already deducts gas + T-bill carry, so ≥ $0 beats
  parking the capital in T-bills); Farm now ≥ $25/h is the wage hurdle for
  the active time (setup + 15-minute weekly check) and odds uncertainty —
  roughly $100–$150 net over 12 weeks at the defaults, ~1–1.5% above the
  carry already charged. Sensitivity: pre-re-base counts 11/29/158, old $8
  line with carry collapses Marginal to 4, re-based lines give 11/14/173
  (see `VALIDATION.md`).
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
`evidence/blind-splits.json.gz` is the locked split file (sha256
239e8efe44042fd6ffa59a32aa68d010060f8dad48e6dbfeda8f4772f7b35a4e).
Board, data, dossier and transcript deliverables are committed in this repo.

## License

MIT — see `LICENSE`.
