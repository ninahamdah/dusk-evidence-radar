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
- Estimates launch odds with a logistic score over size, age, chain count and
  the category's live-token rate — all counted from the snapshot itself.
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

See `VALIDATION.md` for the model write-up and our measured validation
numbers, including where they fall short.

## License

MIT — see `LICENSE`.
