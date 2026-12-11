// SPDX-License-Identifier: MIT
// Evidence tests for Dusk Evidence Radar: reruns main.ts twice and demands
// byte-identical output, gates the board, then exercises every dashboard
// feature through the pure functions exported by dashboard/app.js.
import { execFileSync } from "node:child_process";
import { createRequire } from "node:module";
import { mkdtempSync, readFileSync, readdirSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const SNAPSHOT = process.env.RADAR_SNAPSHOT ||
  join(ROOT, "..", "token-radar-01-kit", "input", "snapshot.json");
const app = createRequire(import.meta.url)(join(ROOT, "dashboard", "app.js"));

let passed = 0, failed = 0;
function check(name, cond, detail = "") {
  if (cond) { passed++; console.log(`PASS ${name}${detail ? " — " + detail : ""}`); }
  else { failed++; console.log(`FAIL ${name}${detail ? " — " + detail : ""}`); }
}

// --- two runs, byte-identical ---
const outA = mkdtempSync(join(tmpdir(), "dusk-a-"));
const outB = mkdtempSync(join(tmpdir(), "dusk-b-"));
for (const out of [outA, outB]) {
  execFileSync(process.execPath, [join(ROOT, "main.ts"), "--input", SNAPSHOT, "--output", out],
    { stdio: "pipe" });
}
for (const f of ["board.json", "data.js", "dossier.json"]) {
  check(`deterministic ${f}`,
    readFileSync(join(outA, f)).equals(readFileSync(join(outB, f))),
    `${statSync(join(outA, f)).size} bytes`);
}

const snap = JSON.parse(readFileSync(SNAPSHOT, "utf8"));
const board = JSON.parse(readFileSync(join(outA, "board.json"), "utf8"));
const rows = board.rows;
const data = JSON.parse(readFileSync(join(outA, "data.js"), "utf8")
  .replace(/^window\.RADAR_DATA = /, "").replace(/;\n$/, ""));

// --- board gate ---
check("board has 198 rows", rows.length === 198, `${rows.length}`);
check("ranks are exactly 1..198",
  rows.every((r, i) => r.rank === i + 1));
check("implied values positive integers",
  rows.every((r) => Number.isInteger(r.implied_value_usd) && r.implied_value_usd > 0));
check("EV = round(gross x odds) = implied_value_usd, non-increasing (gate sorted_by_value)",
  rows.every((r, i) => r.ev_value_usd === Math.round(r.gross_implied_value_usd * r.odds) &&
    r.implied_value_usd === r.ev_value_usd &&
    (i === 0 || rows[i - 1].implied_value_usd >= r.implied_value_usd)));
const snapBySlug = new Map(snap.protocols.map((p) => [p.slug, p]));
check("every row is a pre-token snapshot protocol",
  rows.every((r) => { const p = snapBySlug.get(r.slug); return p && p.gecko_id === null && p.symbol === null; }));
check("slugs unique", new Set(rows.map((r) => r.slug)).size === rows.length);
const NEVER_CATS = new Set(["Bridge", "Canonical Bridge", "Liquid Staking",
  "Liquid Restaking", "Restaked BTC", "CEX"]);
const isRankableSnap = (p) => p.gecko_id === null && p.symbol === null &&
  !NEVER_CATS.has(p.category || "Uncategorized") &&
  !/\s(?:v\d+(?:\.\d+)*|\d+\.\d+)$/i.test(p.name) &&
  !/\b(?:wrapped|staked|staking)\b/i.test(p.name) &&
  !/^(?:Binance|Coinbase|Bybit|Kraken|Bitget|OKX|Bitfinex|Gemini)\b/i.test(p.name);
const rankableSlugs = new Set(snap.protocols.filter(isRankableSnap).map((p) => p.slug));
check("board is exactly the rankable pool (198 of 342 pre-token)",
  rankableSlugs.size === 198 && rows.length === rankableSlugs.size &&
  rows.every((r) => rankableSlugs.has(r.slug)),
  `rankable ${rankableSlugs.size}`);
check("no wrapped/bridge/CEX/version/exchange row ranked",
  rows.every((r) => isRankableSnap(snapBySlug.get(r.slug))));
const rankedSlugs = new Set(rows.map((r) => r.slug));
check("watchlist 40/40 ranked", snap.watchlist.every((s) => rankedSlugs.has(s)),
  `${snap.watchlist.filter((s) => rankedSlugs.has(s)).length}/${snap.watchlist.length}`);
check("farm steps 3-12 per row, 20-600 chars",
  rows.every((r) => r.farm_steps.length >= 3 && r.farm_steps.length <= 12 &&
    r.farm_steps.every((s) => s.trim().length >= 20 && s.trim().length <= 600)),
  `steps/row ${rows[0].farm_steps.length}, chars ${Math.min(...rows.flatMap((r) => r.farm_steps.map((s) => s.length)))}-${Math.max(...rows.flatMap((r) => r.farm_steps.map((s) => s.length)))}`);
const A = board.meta.accounting;
check("accounting 758 = 198 + 416 + 144",
  A.total === 758 && A.ranked === 198 && A.live_set_aside === 416 && A.pre_token_not_ranked === 144 &&
  A.ranked + A.live_set_aside + A.pre_token_not_ranked === A.total, JSON.stringify(A));
check("ranked-not-watchlist = 158", A.ranked_not_watchlist === 158);
check("ledger covers all 758 with statuses",
  data.ledger.length === 758 && data.ledger.every((r) => r.status.length > 0));
check("live priced comps present with ratios",
  data.comps.length > 100 && data.comps.every((c) => c.ratio > 0), `${data.comps.length} comps`);
check("validation numbers are ours (rank614 gate + all758 transparency)",
  board.meta.validation.gate_universe === "rank614" &&
  board.meta.validation.blind_auc === 0.8663 && board.meta.validation.walk_forward_auc === 0.7973 &&
  board.meta.validation.walk_forward_brier === 0.1989 && board.meta.validation.wf_value_miss === 2.4688 &&
  board.meta.validation.all758_blind_auc === 0.7968 && board.meta.validation.all758_walk_forward_auc === 0.7550 &&
  board.meta.validation.placebo_auc === 0.4752);
check("farm plan 8-10 costed steps", rows.every((r) => r.farm_steps.length >= 8 && r.farm_steps.length <= 10));
check("bootstrap rank ranges present", rows.every((r) => r.rank_p10 >= 1 && r.rank_p90 >= r.rank_p10 && r.rank_p90 <= 198 && r.bootstrap_replicates === 200));
check("integrity + slug representation notes in meta",
  board.meta.model.integrity.includes("198/198") && board.meta.model.integrity.includes("758/758") &&
  board.meta.model.slug_representation_note.includes("wbtc"));

// --- dashboard files ---
const dashFiles = ["index.html", "app.css", "app.js"];
const dashBytes = dashFiles.reduce((n, f) => n + statSync(join(ROOT, "dashboard", f)).size, 0);
check("dashboard source under 60KB", dashBytes < 60000, `${dashBytes} bytes`);
const dashText = dashFiles.map((f) => readFileSync(join(ROOT, "dashboard", f), "utf8")).join("\n");
check("no http/https in dashboard attrs/css/imports", !/https?:\/\//.test(dashText));
check("aura band literal on cover (markup + css + drawn scales)",
  dashText.includes('id="auraBar"') && dashText.includes("AURA BAND") &&
  dashText.includes(".aura-bar{") && dashText.includes("aura-band-fill") &&
  dashText.includes("pooled/F3") && dashText.includes("class ~0.80") &&
  (dashText.match(/INSIDE/g) || []).length >= 3 &&
  dashText.includes("HELD-OUT, PER FOLD") && dashText.includes("FARM NOW 15"));
const shots = readdirSync(join(ROOT, "screenshots")).filter((f) => f.endsWith(".png")).sort();
check("4 screenshots, each <=512KiB", shots.length === 4 &&
  shots.every((f) => statSync(join(ROOT, "screenshots", f)).size <= 512 * 1024),
  shots.map((f) => `${f}:${statSync(join(ROOT, "screenshots", f)).size}`).join(" "));

// --- feature logic (16-feature checklist) ---
const S = app.resetState();
check("1 tabs present in markup", ["Board", "Ledger · all protocols", "Live tokens · priced comps", "Model &amp; validation"]
  .every((t) => dashText.includes(t)));
const counts = app.chipCounts(rows, S);
check("2 chips counts sum to board", counts.all === 198 &&
  counts["Farm now"] + counts.Marginal + counts.Skip === 198, JSON.stringify(counts));
for (const chip of ["Farm now", "Marginal", "Skip"]) {
  const got = app.filterRows(rows, { ...S, chip });
  check(`2 chip filter ${chip}`, got.length === counts[chip] &&
    got.every((r) => app.computeFarm(r, S).verdict === chip), `${got.length}`);
}
for (const [tier, lo, hi] of [["S", 1, 25], ["A", 26, 75], ["B", 76, 140], ["C", 141, 198]]) {
  const got = app.filterRows(rows, { ...S, chip: "all", tier });
  check(`3 tier ${tier} = ranks ${lo}-${hi}`, got.length === hi - lo + 1 &&
    got.every((r) => r.rank >= lo && r.rank <= hi), `${got.length}`);
}
const capped = app.computeFarm(rows[0], { ...S, capital: 50000, planCap: 1000 });
check("4 plan cap limits deployed capital", capped.deployed === 1000, `deployed ${capped.deployed}`);
const baseFarm = app.computeFarm(rows[10], S);
const richer = app.computeFarm(rows[10], { ...S, dropShare: 6 });
const longer = app.computeFarm(rows[10], { ...S, horizon: 24 });
check("5 sliders recompute live", richer.gross > baseFarm.gross && longer.hours > baseFarm.hours &&
  richer.netHour !== baseFarm.netHour,
  `net/h ${baseFarm.netHour.toFixed(2)} -> drop6% ${richer.netHour.toFixed(2)}, horizon24 ${longer.netHour.toFixed(2)}`);
const searched = app.filterRows(rows, { ...S, chip: "all", search: rows[0].slug });
check("6 search finds by slug", searched.length >= 1 && searched[0].slug === rows[0].slug);
const cat = rows[0].category;
const byCat = app.filterRows(rows, { ...S, chip: "all", category: cat });
check("7 category filter", byCat.length > 0 && byCat.every((r) => r.category === cat), `${cat}: ${byCat.length}`);
const chain = "Base";
const byChain = app.filterRows(rows, { ...S, chip: "all", chain });
check("8 chain filter + All chains restore", byChain.length > 0 &&
  byChain.every((r) => r.chains.includes(chain)) &&
  app.filterRows(rows, { ...S, chip: "all", chain: "" }).length === 198, `${chain}: ${byChain.length}`);
for (const sort of ["ev", "implied", "netHour", "tvl", "odds"]) {
  const sorted = app.sortRows(rows, { ...S, sort });
  const key = { ev: (r) => r.ev_value_usd, implied: (r) => r.gross_implied_value_usd, tvl: (r) => r.tvl_usd,
    odds: (r) => r.odds, netHour: (r) => app.computeFarm(r, S).netHour }[sort];
  check(`9 sort by ${sort}`, sorted.every((r, i) => i === 0 || key(sorted[i - 1]) >= key(r)));
}
const dirty = { ...S, chip: "Skip", search: "x", chain: "Base", page: 7, dropShare: 9 };
check("10 reset restores defaults incl. page 1",
  JSON.stringify(app.resetState()) === JSON.stringify(app.DEFAULT_STATE) &&
  app.resetState().page === 1 && dirty.page === 7);
const filtered = app.sortRows(app.filterRows(rows, { ...S, chain }), S);
const csv = app.toCSV(filtered, S);
check("11 export CSV = full filtered set", csv.trim().split("\n").length === filtered.length + 1,
  `${filtered.length} rows + header`);
check("11 export JSON = full filtered set",
  JSON.parse(app.toJSON(filtered, S)).length === filtered.length);
const pg1 = app.paginate(rows, 1), pg2 = app.paginate(rows, 2), pgLast = app.paginate(rows, 999);
check("12 pagination 20/page with range + clamping",
  pg1.items.length === 20 && pg1.from === 1 && pg1.to === 20 && pg1.pages === 10 &&
  pg2.from === 21 && pgLast.page === 10 && pgLast.to === 198,
  `page1 ${pg1.from}-${pg1.to}, pages ${pg1.pages}, last ${pgLast.from}-${pgLast.to}`);
// All means the whole board is reachable: walking Next through every page
// of each chip must visit every filtered row exactly once (198 = 9x20 + 18).
for (const chip of ["all", "Farm now", "Marginal", "Skip"]) {
  const set = app.sortRows(app.filterRows(rows, { ...S, chip }), S);
  const seen = [];
  const pages = app.paginate(set, 1).pages;
  for (let p = 1; p <= pages; p++) seen.push(...app.paginate(set, p).items.map((r) => r.rank));
  check(`12 chip ${chip}: all ${set.length} rows reachable via Next/Previous`,
    seen.length === set.length && new Set(seen).size === set.length &&
    (chip !== "all" || (pages === 10 && app.paginate(set, 10).items.length === 18)),
    `${set.length} rows, ${pages} pages, last ${app.paginate(set, pages).items.length}`);
}
check("12 pager markup top+bottom, Previous/Next + Page X of Y",
  dashText.includes('data-pager="top"') && dashText.includes('data-pager="bottom"') &&
  dashText.includes("Previous") && dashText.includes("Next") && dashText.includes("Page "));
for (const patch of [{ search: "a" }, { chip: "Skip" }, { chain: "Base" }, { sort: "odds" },
                     { dropShare: 5 }, { tier: "S" }, { category: cat }]) {
  check(`12 change ${Object.keys(patch)[0]} returns to page 1`,
    app.applyChange({ ...S, page: 5 }, patch).page === 1);
}
check("12 explicit page change keeps page", app.applyChange(S, { page: 3 }).page === 3);
check("13 five panels above board in markup",
  ["FARM PANEL", "BOARD READING", "VALUE MODEL", "TOKEN ODDS", "RANGE HONESTY"]
    .every((t) => dashText.indexOf(t) >= 0 && dashText.indexOf(t) < dashText.indexOf('id="boardTable"')));
check("14 accounting segmented + never-ranked + ranked-not-watchlist text",
  dashText.includes("never ranked") && dashText.includes("ranked beyond the watchlist"));
check("15 integrity strip wired to accounting",
  dashText.includes("integrityStrip") && dashText.includes("Integrity:"));
check("16 detail scenario/why-this-rank/farm steps wired",
  dashText.includes("SCENARIO RANGE") && dashText.includes("WHY THIS RANK") &&
  dashText.includes("FARM PLAN") && rows.every((r) => r.scenario_low_usd < r.scenario_high_usd));
check("status column separate in markup",
  dashText.includes("<th>Status</th>") && rows.every((r) => r.status === "Watchlist" || r.status === "Ranked"));
check("verdict thresholds 25/0 (T-bill hurdle)",
  app.verdictFor(25) === "Farm now" && app.verdictFor(24.99) === "Marginal" &&
  app.verdictFor(0) === "Marginal" && app.verdictFor(-0.01) === "Skip");
check("default capital $10,000 (farm re-base)", S.capital === 10000 && S.planCap === 10000 && S.horizon === 12);
check("A-D iteration (Yuko 10734): validation frame open, detail MetalX, pagination, footer",
  shots.includes("04-validation.png") && dashText.includes("Held-out evidence, open") &&
  dashText.includes("frame 4 / VALIDATION") && !dashText.includes("158 tokens"));
check("receipt-first cover + action-first default sort (Yuko 10428)",
  dashText.includes("01 · RECEIPT") && dashText.includes("FARM NOW") &&
  dashText.includes("03 · COVER") && S.sort === "netHour" &&
  app.sortRows(rows, { ...S, chip: "all" }).slice(0, 15).every((r) => app.computeFarm(r, S).verdict === "Farm now") && S.chip === "Farm now");

// --- verdict-revision gap tests (TOLAK 49/100) ---
check("gap: implied_value_usd non-increasing in rank (sorted_by_value)",
  rows.every((r, i) => i === 0 || rows[i - 1].implied_value_usd >= r.implied_value_usd));
const pngDims = (f) => { const b = readFileSync(join(ROOT, "screenshots", f));
  return [b.readUInt32BE(16), b.readUInt32BE(20)]; };
check("gap: every screenshot long side <= 1440",
  shots.every((f) => Math.max(...pngDims(f)) <= 1440),
  shots.map((f) => `${f}:${pngDims(f).join("x")}`).join(" "));
const dossier = JSON.parse(readFileSync(join(ROOT, "dossier.json"), "utf8"));
check("gap: dossier images are the committed screenshots (sha256)",
  dossier.images.length === shots.length && dossier.images.every((im) =>
    im.sha256 === createHash("sha256")
      .update(readFileSync(join(ROOT, "screenshots", im.name))).digest("hex")),
  dossier.images.map((im) => im.name).join(" "));
const nameTexts = ["README.md", "VALIDATION.md", "main.ts", "dashboard/index.html",
  "dashboard/app.js", "tools/render-screenshots.py"]
  .map((f) => readFileSync(join(ROOT, f), "utf8")).join("\n");
check("gap: entry name is Dusk Evidence Radar everywhere, no old name",
  nameTexts.includes("Dusk Evidence Radar") && !nameTexts.includes("Dusk Signal Radar"));

console.log(`\n${passed} passed, ${failed} failed`);
process.exit(failed ? 1 : 0);
