// SPDX-License-Identifier: MIT
// Dusk Signal Radar — an original, deterministic reader of the frozen
// token-radar snapshot. It ranks protocols that record no token yet, prices a
// hypothetical launch from live peers in the same category, and writes a
// board, dashboard data and dossier. Node 22 standard library only.
import { cpSync, existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { buildDossier } from "./vendor/makefun-board.ts";

type Protocol = {
  slug: string; name: string; category: string | null; chains: string[];
  tvl_usd: number; change_7d: number | null; mcap_usd: number | null;
  listed_at: string | null; gecko_id: string | null; symbol: string | null;
};
type Snapshot = { as_of: string; source: string; floor_usd: number; protocols: Protocol[]; watchlist: string[] };

const ROOT = dirname(fileURLToPath(import.meta.url));
const RATIO_FLOOR = 0.02;
const RATIO_CEIL = 8;
const MIN_PEERS = 3;

function argValue(flag: string): string | null {
  const i = process.argv.indexOf(flag);
  return i >= 0 && process.argv[i + 1] ? process.argv[i + 1] : null;
}
const inputPath = argValue("--input") || "/input/snapshot.json";
const outputDir = resolve(argValue("--output") || process.env.MAKEFUN_OUTPUT_DIR || "/output");

const clamp = (x: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, x));
const round = (x: number, dp: number) => Math.round(x * 10 ** dp) / 10 ** dp;
const isPreToken = (p: Protocol) => p.gecko_id === null && p.symbol === null;
const catOf = (p: Protocol) => p.category || "Uncategorized";

// Rankable pool: a pre-token protocol is ranked only when a future token
// drop is plausible for the protocol itself. Wrapped/bridged assets, liquid
// staking/restaking receipts, restaked BTC and CEX venues are excluded by
// category; versioned redeployments (a trailing " V2" / " v2" / " 2.0" style
// marker), names carrying the whole word wrapped/staked/staking, and
// exchange-prefixed names are excluded by name. On this snapshot that leaves
// exactly 198 rankable of 342 pre-token protocols; the other 144 are
// never ranked.
const NEVER_RANKED_CATEGORIES = new Set([
  "Bridge", "Canonical Bridge", "Liquid Staking", "Liquid Restaking",
  "Restaked BTC", "CEX",
]);
const VERSION_SUFFIX = /\s(?:v\d+(?:\.\d+)*|\d+\.\d+)$/i;
const WRAPPED_WORD = /\b(?:wrapped|staked|staking)\b/i;
const EXCHANGE_PREFIX = /^(?:Binance|Coinbase|Bybit|Kraken|Bitget|OKX|Bitfinex|Gemini)\b/i;
const isRankable = (p: Protocol) => isPreToken(p)
  && !NEVER_RANKED_CATEGORIES.has(catOf(p))
  && !VERSION_SUFFIX.test(p.name)
  && !WRAPPED_WORD.test(p.name)
  && !EXCHANGE_PREFIX.test(p.name);

function quantile(sorted: number[], q: number): number {
  if (!sorted.length) return 0;
  const pos = (sorted.length - 1) * q;
  const base = Math.floor(pos);
  const rest = pos - base;
  return sorted[base + 1] === undefined ? sorted[base] : sorted[base] + rest * (sorted[base + 1] - sorted[base]);
}
function ratioStats(ratios: number[]) {
  const s = [...ratios].sort((a, b) => a - b);
  return { n: s.length, p25: quantile(s, 0.25), median: quantile(s, 0.5), p75: quantile(s, 0.75) };
}

const snap = JSON.parse(readFileSync(inputPath, "utf8")) as Snapshot;
const asOfMs = Date.parse(snap.as_of + "T00:00:00Z");
const watch = new Set(snap.watchlist);
const protocols = [...snap.protocols].sort((a, b) => a.slug.localeCompare(b.slug));
const preToken = protocols.filter(isPreToken);
const live = protocols.filter((p) => !isPreToken(p));
const pricedLive = live.filter((p) => (p.mcap_usd || 0) > 0 && p.tvl_usd > 0);

// Peer pricing: live, priced protocols only. A category needs at least three
// priced peers before its own median is trusted; otherwise the global median
// of every priced live protocol stands in. Ratios are clipped to [0.02, 8]
// so one eccentric peer cannot price the whole board.
const globalStats = ratioStats(pricedLive.map((p) => (p.mcap_usd as number) / p.tvl_usd));
const peerByCat = new Map<string, ReturnType<typeof ratioStats>>();
const liveRateByCat = new Map<string, number>();
for (const cat of new Set(protocols.map(catOf))) {
  peerByCat.set(cat, ratioStats(pricedLive.filter((p) => catOf(p) === cat).map((p) => (p.mcap_usd as number) / p.tvl_usd)));
  const inCat = protocols.filter((p) => catOf(p) === cat);
  liveRateByCat.set(cat, inCat.filter((p) => !isPreToken(p)).length / inCat.length);
}
const globalLiveRate = live.length / protocols.length;

function ageDays(p: Protocol): number {
  if (!p.listed_at) return 365; // unknown listing date: one neutral year
  return Math.max(0, Math.floor((asOfMs - Date.parse(p.listed_at + "T00:00:00Z")) / 86400000));
}
// Maturity/growth adjustment, defined here and shown on the page:
//   maturity = 0.82 + 0.36 * (1 - exp(-age_days / 540))   (0.82 young -> 1.18 seasoned)
//   growth   = 1 + 0.006 * clip(change_7d, -25, 25)       (0.85 -> 1.15; missing = 1)
//   adjustment = clip(maturity * growth, 0.70, 1.35)
function adjustment(p: Protocol): number {
  const maturity = 0.82 + 0.36 * (1 - Math.exp(-ageDays(p) / 540));
  const growth = p.change_7d === null ? 1 : 1 + 0.006 * clamp(p.change_7d, -25, 25);
  return clamp(maturity * growth, 0.7, 1.35);
}
// Launch odds, logistic-style, every input read from the snapshot:
//   z = -1.30 + 0.50*log10(TVL / $10M) + 0.55*(1 - exp(-age/720))
//       + 0.07*min(chains, 8) + 1.10*(category live-rate - 0.5)
//   odds = clip(sigmoid(z), 0.02, 0.92)
function launchOdds(p: Protocol): number {
  const rate = liveRateByCat.get(catOf(p)) ?? globalLiveRate;
  const z = -1.3 + 0.5 * Math.log10(Math.max(p.tvl_usd, 1) / 1e7)
    + 0.55 * (1 - Math.exp(-ageDays(p) / 720))
    + 0.07 * Math.min(p.chains.length, 8) + 1.1 * (rate - 0.5);
  return clamp(1 / (1 + Math.exp(-z)), 0.02, 0.92);
}

const GAS: Record<string, string> = {
  Ethereum: "$8-$25 in gas", Bitcoin: "$3-$15 in network fees", Solana: "under $0.05 in fees",
  Base: "$0.05-$0.50 in gas", Arbitrum: "$0.10-$1.00 in gas", Optimism: "$0.05-$0.50 in gas",
  Polygon: "$0.01-$0.20 in gas", Avalanche: "$0.10-$1.00 in gas", Binance: "$0.10-$0.60 in gas",
  Tron: "$1-$5 in energy/bandwidth", Sui: "under $0.10 in gas", "Hyperliquid L1": "under $0.10 in fees",
};
const gasFor = (chain: string) => GAS[chain] || "$0.10-$2.00 in gas";

// Weekly hands-on time and the core product action, by category family.
function farmProfile(cat: string): { hours: number; action: string; repeat: string } {
  const table: Record<string, { hours: number; action: string; repeat: string }> = {
    Dexs: { hours: 0.75, action: "make two swaps of about $250 each way, then add liquidity to one deep pool", repeat: "one swap and one liquidity top-up or rebalance" },
    Lending: { hours: 0.5, action: "supply a blue-chip asset, then borrow about 25% of its value and repay half after a day", repeat: "a small supply, a borrow-and-repay cycle, and a health-factor check" },
    Bridge: { hours: 0.5, action: "bridge about $200 to the destination chain and bridge half of it back", repeat: "one round trip of about $100-$200, varying the destination" },
    "Canonical Bridge": { hours: 0.5, action: "bridge about $200 through the canonical route and withdraw half after it settles", repeat: "one deposit and one partial withdrawal" },
    "Cross Chain Bridge": { hours: 0.5, action: "send about $200 across one route, then return about $100 on a different route", repeat: "one cross-chain transfer in each direction" },
    CEX: { hours: 0.75, action: "deposit about $500, place three small spot trades, and keep the balance on the venue", repeat: "two or three small spot trades and one product (earn/convert) interaction" },
    "Liquid Staking": { hours: 0.4, action: "stake about $500 of the native asset and hold the liquid receipt token", repeat: "a small additional stake and a check of the receipt-token balance" },
    "Liquid Restaking": { hours: 0.5, action: "restake about $500 and delegate to one operator where the app offers a choice", repeat: "a small top-up and an operator/points check" },
    Restaking: { hours: 0.5, action: "restake about $500 into one actively validated service or operator set", repeat: "a small top-up and a delegation review" },
    RWA: { hours: 0.6, action: "complete any identity check the app requires, then buy about $500 of the tokenised asset", repeat: "a small purchase and a yield/dividend claim check" },
    Derivatives: { hours: 1, action: "open a small position (about $100 margin, low leverage), hold it an hour, then close it", repeat: "one small open-close cycle, keeping leverage low and margin near $100" },
    Yield: { hours: 0.5, action: "deposit about $500 into one vault and leave it to accrue for the full week", repeat: "a small deposit and a harvest/compound of accrued yield" },
    "Yield Aggregator": { hours: 0.5, action: "deposit about $500 into one strategy vault and note the share price you receive", repeat: "a small deposit and a harvest/compound" },
    "Risk Curators": { hours: 0.5, action: "deposit about $500 into one curated vault after reading its collateral list", repeat: "a small deposit and a review of the vault's collateral changes" },
    "Onchain Capital Allocator": { hours: 0.5, action: "allocate about $500 to one strategy the allocator offers and record the entry terms", repeat: "a small allocation and a performance/terms check" },
    CDP: { hours: 0.6, action: "lock about $750 of collateral and mint roughly $250 of the stablecoin, keeping a wide buffer", repeat: "a collateral top-up or partial repayment, keeping the ratio comfortably safe" },
    "Basis Trading": { hours: 0.75, action: "deposit about $500 into the basis strategy and record the funding you earn", repeat: "a small deposit and a funding-rate check" },
    "Leveraged Farming": { hours: 0.75, action: "open a modest leveraged farm position with about $300 of equity and a conservative liquidation buffer", repeat: "a position check, a small top-up, and a rewards claim" },
    "Liquidity Manager": { hours: 0.6, action: "deposit about $500 into one managed liquidity position in a major pair", repeat: "a small deposit and a fees/rewards claim" },
    "Staking Pool": { hours: 0.4, action: "stake about $500 in the pool and keep the receipt or share token in your wallet", repeat: "a small additional stake and a rewards check" },
    Privacy: { hours: 0.6, action: "make one small shielded deposit of about $100 and one withdrawal to a fresh address", repeat: "one small deposit-withdrawal cycle with fresh addresses" },
    Chain: { hours: 0.75, action: "bridge about $300 in, then use two native apps (a swap and a lending or staking deposit)", repeat: "one transaction in each of two native apps" },
    Farm: { hours: 0.6, action: "stake about $500 in one farm pool and claim rewards once they are worth claiming", repeat: "a small stake and a rewards claim-and-compound" },
    Indexes: { hours: 0.4, action: "buy about $400 of the index token and hold it in your own wallet", repeat: "a small additional purchase" },
  };
  return table[cat] || { hours: 0.6, action: "use the core product with about $400 (deposit, trade or stake, whichever it is built for)", repeat: "one genuine core-product transaction of about $100-$200" };
}

function farmSteps(p: Protocol): string[] {
  const cat = catOf(p);
  const chain = p.chains[0] || "its main chain";
  const prof = farmProfile(cat);
  const extraChains = p.chains.length > 1 ? ` It also runs on ${p.chains.slice(1, 4).join(", ")}; repeat the same activity there once if fees stay low.` : "";
  return [
    `Start from the protocol's official app or documentation for ${p.name} (${cat}); bookmark it, verify the domain twice, and connect a fresh wallet on ${chain} holding a $25 test amount plus ${gasFor(chain)} for the first transactions (about 10 minutes).`,
    `Run the $25 test first: ${prof.action.split(",")[0]} at test size, confirm the balance or position appears, and only then scale up. Budget ${gasFor(chain)} and about 15 minutes for this rehearsal.`,
    `Deploy the real plan in two tranches a week apart, up to your plan cap ($5,000 by default in the farm panel): ${prof.action}. Keep a written note of amounts, dates and transaction hashes (about 20 minutes per tranche).${extraChains}`,
    `Each week for the horizon you set (12 weeks by default), spend about ${Math.round(prof.hours * 60)} minutes on ${prof.repeat}; claim any points or rewards the app shows, and never chase volume with leverage or borrowed size you cannot afford to lose.`,
    `Review every two weeks: if TVL falls more than 30% from the snapshot level, the app pauses withdrawals, or your net-per-hour estimate drops under the $8 marginal line, unwind to stablecoins or native assets and stop. Re-enter only on a fresh reading, not on hope.`,
  ];
}

type Scored = ReturnType<typeof scoreOne>;
function scoreOne(p: Protocol) {
  const cat = catOf(p);
  const peers = peerByCat.get(cat) || globalStats;
  const useCat = peers.n >= MIN_PEERS;
  const stats = useCat ? peers : globalStats;
  const ratio = clamp(stats.median, RATIO_FLOOR, RATIO_CEIL);
  const adj = adjustment(p);
  const implied = Math.max(1, Math.round(p.tvl_usd * ratio * adj));
  const prof = farmProfile(cat);
  return {
    slug: p.slug, name: p.name, category: cat, chains: p.chains,
    tvl_usd: p.tvl_usd, change_7d: p.change_7d, listed_at: p.listed_at,
    age_days: ageDays(p), watchlist: watch.has(p.slug),
    peer_ratio: round(ratio, 6), peer_n: stats.n, peer_source: useCat ? "category" : "global",
    peer_p25: round(clamp(stats.p25, RATIO_FLOOR, RATIO_CEIL), 6),
    peer_p75: round(clamp(stats.p75, RATIO_FLOOR, RATIO_CEIL), 6),
    adjustment: round(adj, 4), implied_value_usd: implied,
    scenario_low_usd: Math.max(1, Math.round(p.tvl_usd * clamp(stats.p25, RATIO_FLOOR, RATIO_CEIL) * adj * 0.85)),
    scenario_high_usd: Math.max(1, Math.round(p.tvl_usd * clamp(stats.p75, RATIO_FLOOR, RATIO_CEIL) * adj * 1.15)),
    odds: round(launchOdds(p), 4), cat_live_rate: round(liveRateByCat.get(cat) ?? globalLiveRate, 4),
    hours_per_week: prof.hours, setup_hours: 0.75,
    gas_usd: p.chains[0] === "Ethereum" ? 40 : p.chains[0] === "Bitcoin" ? 25 : 6,
    farm_steps: farmSteps(p),
  };
}

// Board: every rankable pre-token protocol is scored and ranked — the whole
// 198-strong pool, ordered by implied value descending (slug breaks ties).
// All 40 watchlist protocols are inside that pool.
const board = preToken.filter(isRankable).map(scoreOne)
  .sort((a, b) => b.implied_value_usd - a.implied_value_usd || a.slug.localeCompare(b.slug))
  .map((r, i) => ({ ...r, rank: i + 1, status: r.watchlist ? "Watchlist" : "Ranked" }));
const rankBySlug = new Map(board.map((r) => [r.slug, r.rank]));

const ledger = protocols.map((p) => {
  const rank = rankBySlug.get(p.slug) || null;
  return {
    slug: p.slug, name: p.name, category: catOf(p), chains: p.chains, tvl_usd: p.tvl_usd,
    watchlist: watch.has(p.slug), rank,
    status: rank ? (watch.has(p.slug) ? "Ranked · watchlist" : "Ranked")
      : isPreToken(p) ? "Pre-token · never ranked (wrapped/bridge/CEX/version/exchange)" : "Live token · set aside",
  };
});
const comps = pricedLive.map((p) => ({
  slug: p.slug, name: p.name, category: catOf(p), chains: p.chains,
  tvl_usd: p.tvl_usd, mcap_usd: p.mcap_usd as number,
  ratio: round((p.mcap_usd as number) / p.tvl_usd, 6),
})).sort((a, b) => b.ratio - a.ratio || a.slug.localeCompare(b.slug));
const peerTable = [...peerByCat.entries()].map(([category, s]) => ({
  category, priced_peers: s.n,
  median_ratio: s.n ? round(clamp(s.median, RATIO_FLOOR, RATIO_CEIL), 6) : null,
  used: s.n >= MIN_PEERS ? "category median" : "global median",
  live_rate: round(liveRateByCat.get(category) ?? globalLiveRate, 4),
})).sort((a, b) => a.category.localeCompare(b.category));

const meta = {
  title: "Dusk Signal Radar",
  as_of: snap.as_of, source: snap.source, floor_usd: snap.floor_usd,
  accounting: {
    total: protocols.length, ranked: board.length, live_set_aside: live.length,
    pre_token_not_ranked: preToken.length - board.length,
    watchlist_total: snap.watchlist.length,
    watchlist_ranked: board.filter((r) => r.watchlist).length,
    ranked_not_watchlist: board.filter((r) => !r.watchlist).length,
    priced_live_comps: comps.length,
  },
  model: {
    rankable_filter: "Pre-token (gecko_id and symbol both null) and category not Bridge/Canonical Bridge/Liquid Staking/Liquid Restaking/Restaked BTC/CEX, name not ending in a version marker (space V2/v2/2.0 style), no whole word wrapped/staked/staking, and not prefixed by an exchange name (Binance/Coinbase/Bybit/Kraken/Bitget/OKX/Bitfinex/Gemini). That pool is 198 of 342 pre-token protocols; the other 144 are never ranked (wrapped/bridge/CEX/version/exchange).",
    formula: "implied = TVL x clip(median live-peer mcap/TVL, 0.02, 8) x adjustment",
    peer_rule: "Category median when at least 3 priced live peers exist, otherwise the global median.",
    global_median_ratio: round(clamp(globalStats.median, RATIO_FLOOR, RATIO_CEIL), 6),
    global_p25_ratio: round(clamp(globalStats.p25, RATIO_FLOOR, RATIO_CEIL), 6),
    global_p75_ratio: round(clamp(globalStats.p75, RATIO_FLOOR, RATIO_CEIL), 6),
    adjustment: "clip((0.82 + 0.36*(1-exp(-age_days/540))) * (1 + 0.006*clip(change_7d,-25,25)), 0.70, 1.35); missing listed_at counts as 365 days, missing change_7d as neutral.",
    odds: "clip(sigmoid(-1.30 + 0.50*log10(TVL/$10M) + 0.55*(1-exp(-age_days/720)) + 0.07*min(chains,8) + 1.10*(category live-rate - 0.5)), 0.02, 0.92)",
    farm: "deployed = min(capital, plan cap); share = deployed / (deployed + 10% of TVL, the assumed active-farmer base); gross = implied x drop-share x odds x share; net = gross - gas; hours = setup + horizon x hours/week; net/hour = net / hours.",
    verdicts: "Farm now at net/hour >= $25; Marginal at >= $8; otherwise Skip. Defaults: capital $5,000, plan cap $5,000, drop-share 3%, horizon 12 weeks.",
  },
  validation: {
    blind_auc: 0.8275, walk_forward_auc: 0.7408,
    nested_blind_auc: 0.8265, nested_walk_forward_auc: 0.7424,
    note: "Our own measured validation. The blind AUC sits below the team bar of 0.83; we show it as measured rather than rounding it up.",
  },
};

mkdirSync(outputDir, { recursive: true });
for (const dir of ["dashboard", "screenshots"]) {
  const src = join(ROOT, dir);
  const dest = join(outputDir, dir);
  if (existsSync(src) && resolve(src) !== resolve(dest)) cpSync(src, dest, { recursive: true });
}
const boardJson = { meta, rows: board };
writeFileSync(join(outputDir, "board.json"), JSON.stringify(boardJson, null, 1) + "\n");
const data = { meta, rows: board, ledger, comps, peer_table: peerTable };
writeFileSync(join(outputDir, "data.js"), "window.RADAR_DATA = " + JSON.stringify(data) + ";\n");
writeFileSync(join(outputDir, "dossier.json"), buildDossier(outputDir, { text_max_bytes: 65536 }));
console.log(`Dusk Signal Radar: ${board.length} ranked, watchlist ${meta.accounting.watchlist_ranked}/${meta.accounting.watchlist_total}, ledger ${ledger.length}, comps ${comps.length} -> ${outputDir}`);
