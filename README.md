# Dusk Signal Radar

[![make.fun · token-radar-01](https://make.fun/badge/token-radar-01.svg)](https://make.fun/bounty/token-radar-01?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)
[![rank](https://make.fun/badge/token-radar-01/ninahamdah/dusk-evidence-radar/rank.svg)](https://make.fun/bounty/token-radar-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)
[![reward](https://make.fun/badge/token-radar-01/ninahamdah/dusk-evidence-radar/reward.svg)](https://make.fun/bounty/token-radar-01?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)

A token-launch radar for the make.fun `token-radar-01` bounty. It reads the
frozen protocol snapshot, ranks the protocols that record no token yet by an
implied launch value derived from live peers, and turns each ranking into a
concrete weekly farm plan with live economics.

## What it does

- Scores and ranks every rankable pre-token protocol in the snapshot — 198
  by implied value, including all 40 watchlist protocols. Bridge, liquid
  staking/restaking, restaked-BTC and CEX categories, version-suffixed,
  wrapped/staked/staking and exchange-prefixed names are never ranked.
- Prices a hypothetical launch as TVL × the median market-cap/TVL of priced
  live peers in the same category (global median when a category has fewer
  than three priced peers), clipped to [0.02, 8], times a maturity/growth
  adjustment built from listing age and 7-day TVL change.
- Estimates launch odds with a nested two-view fusion fitted on the rank614
  gate universe (198 rankable + 416 live-token): a 14-feature pruned logit
  plus a scaled relational logit retaining cohort-rank and clone/family
  signals. Coefficients are fitted (standardised, L2 lambda=3), the fusion
  weight is chosen by inner out-of-fold AUC only, and no market-cap, symbol
  or gecko feature is used. Held-out: rank614 blind AUC 0.8573, walk-forward
  0.7502; all758 transparency blind 0.8009, walk-forward 0.7176.
- Lets the reader set capital, a plan cap, drop-share and horizon; every
  net-per-hour figure and Farm now / Marginal / Skip verdict recomputes live.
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
