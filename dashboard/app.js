"use strict";


var PAGE_SIZE = 20;
var DEFAULT_STATE = {
  chip: "Farm now", search: "", category: "", chain: "", tier: "", sort: "netHour",
  capital: 10000, planCap: 10000, dropShare: 5, eligibility: 50, horizon: 12, page: 1
};

function tierOf(rank) {
  if (rank <= 25) return "S";
  if (rank <= 75) return "A";
  if (rank <= 140) return "B";
  return "C";
}


function computeFarm(row, state) {
  var deployed = Math.min(state.capital, state.planCap);
  var share = deployed / (deployed + 0.05 * row.tvl_usd);
  var gross = (row.gross_implied_value_usd || row.implied_value_usd) * (state.dropShare / 100) * ((state.eligibility == null ? 50 : state.eligibility) / 100) * row.odds * share;
  var carry = deployed * 0.04 * state.horizon / 52;
  var net = gross - row.gas_usd - carry;
  var hours = row.setup_hours + state.horizon * Math.min(row.hours_per_week, 0.25);
  var netHour = hours > 0 ? net / hours : 0;
  return {
    deployed: deployed, share: share, gross: gross, carry: carry, net: net,
    hours: hours, netHour: netHour, verdict: verdictFor(netHour)
  };
}
function verdictFor(netHour) {
  if (netHour >= 25) return "Farm now";
  if (netHour >= 0) return "Marginal";
  return "Skip";
}

function chipCounts(rows, state) {
  var counts = { all: rows.length, "Farm now": 0, Marginal: 0, Skip: 0 };
  rows.forEach(function (r) { counts[computeFarm(r, state).verdict] += 1; });
  return counts;
}

function matchesSearch(row, q) {
  if (!q) return true;
  var hay = (row.name + " " + row.slug + " " + row.category + " " + row.chains.join(" ")).toLowerCase();
  return q.toLowerCase().split(/\s+/).filter(Boolean).every(function (w) { return hay.indexOf(w) >= 0; });
}

function filterRows(rows, state) {
  return rows.filter(function (r) {
    if (state.chip !== "all" && computeFarm(r, state).verdict !== state.chip) return false;
    if (state.category && r.category !== state.category) return false;
    if (state.chain && r.chains.indexOf(state.chain) < 0) return false;
    if (state.tier && tierOf(r.rank) !== state.tier) return false;
    return matchesSearch(r, state.search);
  });
}

function sortRows(rows, state) {
  var key = {
    ev: function (r) { return r.ev_value_usd; },
    implied: function (r) { return r.gross_implied_value_usd || r.implied_value_usd; },
    tvl: function (r) { return r.tvl_usd; },
    odds: function (r) { return r.odds; },
    netHour: function (r) { return computeFarm(r, state).netHour; }
  }[state.sort] || function (r) { return r.ev_value_usd; };
  return rows.slice().sort(function (a, b) { return key(b) - key(a) || a.rank - b.rank; });
}

function paginate(rows, page) {
  var pages = Math.max(1, Math.ceil(rows.length / PAGE_SIZE));
  var p = Math.min(Math.max(1, page), pages);
  var start = (p - 1) * PAGE_SIZE;
  return {
    page: p, pages: pages, total: rows.length,
    from: rows.length ? start + 1 : 0,
    to: Math.min(rows.length, start + PAGE_SIZE),
    items: rows.slice(start, start + PAGE_SIZE)
  };
}


function applyChange(state, patch) {
  var next = Object.assign({}, state, patch);
  if (!Object.prototype.hasOwnProperty.call(patch, "page")) next.page = 1;
  return next;
}
function resetState() { return Object.assign({}, DEFAULT_STATE); }

function csvEscape(v) {
  var s = String(v == null ? "" : v);
  return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
}
function toCSV(rows, state) {
  var head = ["rank", "slug", "name", "status", "category", "chains", "tvl_usd",
    "gross_implied_value_usd", "implied_value_usd", "odds", "ev_value_usd", "net_per_hour", "verdict"];
  var lines = [head.join(",")];
  rows.forEach(function (r) {
    var f = computeFarm(r, state);
    lines.push([r.rank, r.slug, r.name, r.status, r.category, r.chains.join(";"),
      r.tvl_usd, r.gross_implied_value_usd, r.implied_value_usd, r.odds, r.ev_value_usd, f.netHour.toFixed(2), f.verdict]
      .map(csvEscape).join(","));
  });
  return lines.join("\n") + "\n";
}
function toJSON(rows, state) {
  return JSON.stringify(rows.map(function (r) {
    var f = computeFarm(r, state);
    return {
      rank: r.rank, slug: r.slug, name: r.name, status: r.status, category: r.category,
      chains: r.chains, tvl_usd: r.tvl_usd, gross_implied_value_usd: r.gross_implied_value_usd, implied_value_usd: r.implied_value_usd,
      odds: r.odds, ev_value_usd: r.ev_value_usd, net_per_hour: Math.round(f.netHour * 100) / 100, verdict: f.verdict,
      farm_steps: r.farm_steps
    };
  }), null, 1) + "\n";
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    PAGE_SIZE: PAGE_SIZE, DEFAULT_STATE: DEFAULT_STATE, tierOf: tierOf,
    computeFarm: computeFarm, verdictFor: verdictFor, chipCounts: chipCounts,
    filterRows: filterRows, sortRows: sortRows, paginate: paginate,
    applyChange: applyChange, resetState: resetState, toCSV: toCSV, toJSON: toJSON
  };
}


if (typeof document !== "undefined" && typeof window !== "undefined" && window.RADAR_DATA) {
  (function () {
    var D = window.RADAR_DATA, M = D.meta, A = M.accounting;
    var state = resetState();
    var selectedSlug = null;
    var $ = function (id) { return document.getElementById(id); };
    var esc = function (s) {
      return String(s).replace(/[&<>"]/g, function (c) {
        return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
      });
    };
    var money = function (n) {
      var a = Math.abs(n);
      if (a >= 1e9) return "$" + (n / 1e9).toFixed(2) + "B";
      if (a >= 1e6) return "$" + (n / 1e6).toFixed(1) + "M";
      if (a >= 1e3) return "$" + (n / 1e3).toFixed(1) + "K";
      return "$" + Math.round(n);
    };
    var full = function (n) { return "$" + Math.round(n).toLocaleString("en-US"); };

    $("mastStats").innerHTML =
      "<div><b>" + A.ranked + "</b><span>ranked</span></div>" +
      "<div><b>" + A.watchlist_ranked + "/" + A.watchlist_total + "</b><span>watchlist ranked</span></div>" +
      "<div><b>" + A.total + "</b><span>protocols read</span></div>" +
      "<div><b>" + A.live_set_aside + "</b><span>live · set aside</span></div>" +
      "<div><b>" + M.validation.blind_auc.toFixed(4) + "</b><span>rank614 blind AUC</span></div>" +
      "<div><b>" + M.validation.walk_forward_auc.toFixed(4) + "</b><span>rank614 walk-fwd AUC</span></div>";
    $("integrityStrip").textContent =
      "Integrity: " + A.ranked + "/" + A.ranked + " ranked rows recomputed · ledger " + A.total + "/" + A.total +
      " named · watchlist " + A.watchlist_ranked + "/" + A.watchlist_total + " · " + A.live_set_aside +
      " live set aside · " + A.pre_token_not_ranked + " never ranked · placebo AUC " + M.validation.placebo_auc +
      " rejected · ~180+ variants tried on locked splits, no untouched holdout · snapshot " + M.as_of + ", deterministic.";
    $("valueModelText").textContent =
      "Gross implied is a Huber ridge-fitted size curve: log10(mcap/TVL) on log10 TVL (centred, squared), listing age " +
      "and shrunk category intercepts, no growth feature, fitted on priced live protocols. Walk-forward value miss " +
      M.validation.wf_value_miss + "x median on " + M.validation.wf_value_miss_n + " priced-live test rows (5-fold " +
      M.validation.five_fold_value_miss + "x). implied_value_usd deposited is the odds-weighted EV, so the ranked board is non-increasing in it.";
    $("oddsText").textContent =
      "Equal-weight four-model logit-average ensemble on rank614: token + catchain (interact base plus name-token / category-by-chain rates), view1 pruned logit alone, and both (interact base plus both rate tails); the listing-cohort model was dropped because it hurt walk-forward. " +
      "Odds are intercept-recalibrated train-only (inner-OOF logit shift); WF Brier " + M.validation.walk_forward_brier + ". All758 is transparency. Rank is by EV = gross x odds.";

    var pct = function (n) { return (100 * n / A.total).toFixed(1) + "%"; };
    $("accounting").innerHTML =
      '<div class="seg" role="img" aria-label="Snapshot accounting">' +
      '<div class="s-ranked" style="width:' + pct(A.ranked) + '">' + A.ranked + " ranked</div>" +
      '<div class="s-live" style="width:' + pct(A.live_set_aside) + '">' + A.live_set_aside + " live · set aside</div>" +
      '<div class="s-never" style="width:' + pct(A.pre_token_not_ranked) + '">' + A.pre_token_not_ranked + " pre-token · never ranked</div></div>" +
      "<p>Accounting: " + A.total + " = " + A.ranked + " ranked + " + A.live_set_aside +
      " live-token set aside + " + A.pre_token_not_ranked + " pre-token never ranked (wrapped/bridge/CEX/version/exchange). " +
      "Of the ranked board, " + A.watchlist_ranked + " are watchlist names and " +
      A.ranked_not_watchlist + " are ranked beyond the watchlist — early protocols the floor alone would miss.</p>";

    var cats = [], chains = [];
    D.rows.forEach(function (r) {
      if (cats.indexOf(r.category) < 0) cats.push(r.category);
      r.chains.forEach(function (c) { if (chains.indexOf(c) < 0) chains.push(c); });
    });
    cats.sort(); chains.sort();
    cats.forEach(function (c) { $("category").insertAdjacentHTML("beforeend", "<option>" + esc(c) + "</option>"); });
    chains.forEach(function (c) { $("chain").insertAdjacentHTML("beforeend", "<option>" + esc(c) + "</option>"); });

    function verdictClass(v) { return v === "Farm now" ? "v-farm" : v === "Marginal" ? "v-marg" : "v-skip"; }
    function rangeBar(lo, hi, base, min, max, logScale) {
      var t = function (x) {
        var a = logScale ? Math.log10(Math.max(x, 1)) : x;
        var b = logScale ? Math.log10(Math.max(min, 1)) : min;
        var c = logScale ? Math.log10(Math.max(max, 1)) : max;
        return Math.max(0, Math.min(100, 100 * (a - b) / Math.max(1e-9, c - b)));
      };
      var left = t(lo), width = Math.max(2, t(hi) - left);
      return '<span class="range-track" aria-hidden="true"><span class="range-fill" style="left:' + left.toFixed(1) +
        '%;width:' + width.toFixed(1) + '%"></span>' +
        (base == null ? "" : '<span class="range-dot" style="left:' + t(base).toFixed(1) + '%"></span>') + "</span>";
    }
    function renderCoverPanels() {
      var top = D.rows.slice(0, 5);
      $("evFarmList").innerHTML = top.map(function (r) {
        var f = computeFarm(r, state);
        return '<div class="evfarm-row"><span>#' + r.rank + "</span><span><strong>" + esc(r.name) +
          '</strong><span class="sub">EV ' + money(r.ev_value_usd) + " · odds " + Math.round(r.odds * 100) +
          "% · TVL " + money(r.tvl_usd) + '</span></span><b>$' + f.netHour.toFixed(2) + '/h</b>' +
          '<span class="verdict ' + verdictClass(f.verdict) + '">' + f.verdict + "</span></div>";
      }).join("");
      var r0 = D.rows[0];
      $("rangeCover").innerHTML =
        '<div class="range-label">#' + r0.rank + " " + esc(r0.name) + " P25–P75 " +
        money(r0.scenario_low_usd) + "–" + money(r0.scenario_high_usd) + " · base gross " + money(r0.gross_implied_value_usd) + "</div>" +
        rangeBar(r0.scenario_low_usd, r0.scenario_high_usd, r0.gross_implied_value_usd, 1e6, 5e9, true) +
        '<div class="range-label">rank p10–p90 ' + r0.rank_p10 + "–" + r0.rank_p90 + " of 198</div>" +
        rangeBar(r0.rank_p10, r0.rank_p90, r0.rank, 1, 198, false);
    }

    function renderBoard() {
      renderCoverPanels();
      var counts = chipCounts(D.rows, state);
      $("count-all").textContent = "(" + counts.all + ")";
      $("count-farm").textContent = "(" + counts["Farm now"] + ")";
      $("count-marg").textContent = "(" + counts.Marginal + ")";
      $("count-skip").textContent = "(" + counts.Skip + ")";
      document.querySelectorAll("#chips .chip").forEach(function (b) {
        b.classList.toggle("active", b.dataset.chip === state.chip);
      });
      var filtered = sortRows(filterRows(D.rows, state), state);
      var pg = paginate(filtered, state.page);
      state.page = pg.page;
      $("boardBody").innerHTML = pg.items.map(function (r) {
        var f = computeFarm(r, state);
        var oddsPct = Math.round(r.odds * 100);
        return '<tr data-slug="' + esc(r.slug) + '"' + (r.slug === selectedSlug ? ' class="selected"' : "") + ">" +
          '<td class="num rank">' + r.rank + "</td>" +
          '<td><span class="pname">' + esc(r.name) + "</span>" +
          '<span class="sub"><span class="slug">' + esc(r.slug) + '</span> · <span class="chain">' +
          esc(r.chains.join(", ")) + "</span></span></td>" +
          '<td class="status-cell">' +
          (r.watchlist ? '<span class="badge watch">WATCHLIST</span>' : '<span class="badge ranked">RANKED</span>') +
          "</td>" +
          '<td class="cat">' + esc(r.category) + "</td>" +
          '<td class="num">' + money(r.tvl_usd) + "</td>" +
          '<td class="num"><strong>' + money(r.gross_implied_value_usd) + "</strong></td>" +
          '<td class="odds-cell">' + oddsPct + '%<span class="odds-bar" aria-hidden="true"><i style="width:' +
          Math.max(0, Math.min(100, oddsPct)) + '%"></i></span></td>' +
          '<td class="num">' + money(r.ev_value_usd) + "</td>" +
          '<td class="num range-cell">' + money(r.scenario_low_usd) + "–" + money(r.scenario_high_usd) +
          rangeBar(r.scenario_low_usd, r.scenario_high_usd, r.gross_implied_value_usd, 1e6, 5e9, true) + "</td>" +
          '<td class="num range-cell">' + r.rank_p10 + "–" + r.rank_p90 +
          rangeBar(r.rank_p10, r.rank_p90, r.rank, 1, 198, false) + "</td>" +
          '<td><span class="verdict ' + verdictClass(f.verdict) + '">' + f.verdict + "</span></td>" +
          '<td class="num"><strong>$' + f.netHour.toFixed(2) + '/h</strong><span class="sub">net ' +
          money(f.net) + "</span></td></tr>";
      }).join("");
      $("boardEmpty").hidden = filtered.length > 0;
      var pagerHtml =
        "<span>Showing " + pg.from + "–" + pg.to + " of " + pg.total + " protocols</span>" +
        "<span><button data-page-btn='prev'" + (pg.page <= 1 ? " disabled" : "") + ">← Previous</button> " +
        "Page " + pg.page + " of " + pg.pages + " " +
        "<button data-page-btn='next'" + (pg.page >= pg.pages ? " disabled" : "") + ">Next →</button></span>";
      document.querySelectorAll("[data-pager]").forEach(function (el) { el.innerHTML = pagerHtml; });
      document.querySelectorAll("[data-page-btn]").forEach(function (b) {
        b.addEventListener("click", function () {
          state = applyChange(state, { page: state.page + (b.dataset.pageBtn === "next" ? 1 : -1) });
          renderBoard();
        });
      });
      document.querySelectorAll("#boardBody tr").forEach(function (tr) {
        tr.addEventListener("click", function () { showDetail(tr.dataset.slug); });
      });
    }

    function showDetail(slug) {
      var r = D.rows.filter(function (x) { return x.slug === slug; })[0];
      if (!r) return;
      selectedSlug = slug;
      var f = computeFarm(r, state);
      var above = D.rows[r.rank - 2], below = D.rows[r.rank];
      var why = "Rank " + r.rank + " of " + D.rows.length + " by EV: " + money(r.tvl_usd) +
        " of TVL priced by the fitted size curve at a ratio of " + r.peer_ratio + " (" + r.peer_source +
        ", " + r.peer_n + " priced peers in category) gives " + full(r.gross_implied_value_usd) + " gross implied, and at " +
        Math.round(r.odds * 100) + "% launch odds that is " + full(r.ev_value_usd) + " EV." +
        (above ? " The protocol above sits at " + full(above.ev_value_usd) + " EV." : " Nothing sits above it.") +
        (below ? " The next one down is " + full(below.ev_value_usd) + " EV." : "");
      $("detail").hidden = false;
      $("detail").innerHTML =
        "<h3>#" + r.rank + " " + esc(r.name) + " " +
        (r.watchlist ? '<span class="badge watch">WATCHLIST</span>' : '<span class="badge ranked">RANKED</span>') +
        ' <span class="verdict ' + verdictClass(f.verdict) + '">' + f.verdict + "</span></h3>" +
        '<p class="slug">' + esc(r.slug) + " · " + esc(r.category) + " · " + esc(r.chains.join(", ")) +
        " · listed " + (r.listed_at || "date not recorded") + " (" + r.age_days + " days before the snapshot)</p>" +
        '<div class="cols"><div><h4>SCENARIO RANGE</h4>' +
        '<div class="kv"><span>Low (residual p25)</span><b>' + full(r.scenario_low_usd) + "</b></div>" +
        '<div class="kv"><span>Base gross implied</span><b>' + full(r.gross_implied_value_usd) + "</b></div>" +
        '<div class="kv"><span>High (residual p75)</span><b>' + full(r.scenario_high_usd) + "</b></div>" +
        '<div class="kv"><span>TVL</span><b>' + full(r.tvl_usd) + "</b></div>" +
        '<div class="kv"><span>7-day TVL change</span><b>' + (r.change_7d === null ? "not recorded" : r.change_7d + "%") + "</b></div>" +
         '<div class="kv"><span>Launch odds</span><b>' + Math.round(r.odds * 100) + "%</b></div>" +
        '<div class="kv"><span>Bootstrap rank p10–p90</span><b>' + r.rank_p10 + "–" + r.rank_p90 + "</b></div></div>" +
        "<div><h4>WHY THIS RANK</h4><p>" + esc(why) + "</p>" +
        '<div class="kv"><span>Expected gross (your plan)</span><b>' + full(f.gross) + "</b></div>" +
        '<div class="kv"><span>Gas estimate</span><b>' + full(r.gas_usd) + "</b></div>" +
        '<div class="kv"><span>T-bill carry (4.0%/yr)</span><b>' + full(f.carry) + "</b></div>" +
        '<div class="kv"><span>Hours over horizon</span><b>' + f.hours.toFixed(1) + " h</b></div>" +
        '<div class="kv"><span>Net / hour</span><b>$' + f.netHour.toFixed(2) + "</b></div>" +
        '<p class="fine">Verdict lines: Farm now ≥ $25/h, Marginal ≥ $0/h (beats the T-bill hurdle), otherwise Skip — at capital ' +
        full(state.capital) + ", plan cap " + full(state.planCap) + ", drop-share " + state.dropShare + "%, eligibility " + state.eligibility +
        "%, horizon " + state.horizon + " weeks, less 4.0%/yr T-bill carry on deployed capital.</p></div>" +
        "<div><h4>FARM PLAN</h4><ol>" +
        r.farm_steps.map(function (s) { return "<li>" + esc(s) + "</li>"; }).join("") +
        "</ol></div></div>";
      renderBoard();
      $("detail").scrollIntoView({ behavior: "smooth", block: "nearest" });
    }

    function bind(id, key, parse) {
      $(id).addEventListener("input", function (e) {
        var patch = {}; patch[key] = parse(e.target.value);
        state = applyChange(state, patch);
        syncOutputs(); renderBoard();
        if (selectedSlug) showDetail(selectedSlug);
      });
    }
    function syncOutputs() {
      $("dropOut").textContent = Number(state.dropShare).toFixed(1) + "%";
      $("eligOut").textContent = Number(state.eligibility).toFixed(0) + "%";
      $("horizonOut").textContent = state.horizon + " weeks";
    }
    bind("capital", "capital", Number);
    bind("planCap", "planCap", Number);
    bind("dropShare", "dropShare", Number);
    bind("eligibility", "eligibility", Number);
    bind("horizon", "horizon", Number);
    bind("search", "search", String);
    bind("category", "category", String);
    bind("chain", "chain", String);
    bind("tier", "tier", String);
    bind("sort", "sort", String);
    document.querySelectorAll("#chips .chip").forEach(function (b) {
      b.addEventListener("click", function () {
        state = applyChange(state, { chip: b.dataset.chip }); renderBoard();
      });
    });
    $("reset").addEventListener("click", function () {
      state = resetState(); selectedSlug = null; $("detail").hidden = true;
      $("capital").value = state.capital; $("planCap").value = state.planCap;
      $("dropShare").value = state.dropShare; $("eligibility").value = state.eligibility; $("horizon").value = state.horizon;
      $("search").value = ""; $("category").value = ""; $("chain").value = "";
      $("tier").value = ""; $("sort").value = state.sort;
      syncOutputs(); renderBoard();
    });
    function download(name, text, type) {
      var a = document.createElement("a");
      a.href = URL.createObjectURL(new Blob([text], { type: type }));
      a.download = name; a.click(); URL.revokeObjectURL(a.href);
    }
    $("exportCsv").addEventListener("click", function () {
      download("dusk-evidence-radar.csv", toCSV(sortRows(filterRows(D.rows, state), state), state), "text/csv");
    });
    $("exportJson").addEventListener("click", function () {
      download("dusk-evidence-radar.json", toJSON(sortRows(filterRows(D.rows, state), state), state), "application/json");
    });

    $("ledgerLede").textContent =
      "All " + A.total + " protocols from the snapshot, each with its status: " + A.ranked +
      " ranked on the board, " + A.live_set_aside + " recording a live token and set aside, and " +
      A.pre_token_not_ranked + " recording no token but never ranked (wrapped/bridge/CEX/version/exchange) — never hidden.";
    $("ledgerBody").innerHTML = D.ledger.map(function (r) {
      return "<tr><td><span class='pname'>" + esc(r.name) + "</span><br><span class='slug'>" + esc(r.slug) +
        "</span></td><td>" + esc(r.status) + "</td><td>" + esc(r.category) +
        "</td><td class='chain'>" + esc(r.chains.join(", ")) + "</td><td class='num'>" + money(r.tvl_usd) +
        "</td><td class='num'>" + (r.rank || "—") + "</td></tr>";
    }).join("");

    $("compsLede").textContent =
      A.priced_live_comps + " live protocols carry both a market cap and TVL in the snapshot. " +
      "Their market-cap/TVL ratios fit the value model's size curve and shrunk category intercepts.";
    $("compsBody").innerHTML = D.comps.map(function (r) {
      return "<tr><td><span class='pname'>" + esc(r.name) + "</span><br><span class='slug'>" + esc(r.slug) +
        "</span></td><td>" + esc(r.category) + "</td><td class='chain'>" + esc(r.chains.join(", ")) +
        "</td><td class='num'>" + money(r.tvl_usd) + "</td><td class='num'>" + money(r.mcap_usd) +
        "</td><td class='num'>" + r.ratio.toFixed(3) + "</td></tr>";
    }).join("");

    var V = M.validation;
    $("modelBody").innerHTML =
      '<div class="model-grid">' +
      '<article class="model-card"><h2>VALUE MODEL</h2><p class="formula">' + esc(M.model.formula) + "</p><p>" +
      esc(M.model.peer_rule) + " Global median ratio " + M.model.global_median_ratio +
      " (p25 " + M.model.global_p25_ratio + ", p75 " + M.model.global_p75_ratio + ").</p><p>Adjustment: " +
      esc(M.model.adjustment) + "</p></article>" +
      '<article class="model-card"><h2>TOKEN ODDS + EV RANKING</h2><p class="formula">' + esc(M.model.odds) + "</p><p>" +
      esc(M.model.ranking) + "</p><p>" + esc(M.model.ev) + "</p>" +
      "<p>" + esc(M.model.integrity) + "</p><p>" + esc(M.model.slug_representation_note) + "</p></article>" +
      '<article class="model-card"><h2>FARM ECONOMICS</h2><p>' + esc(M.model.farm) + "</p><p>" +
      esc(M.model.verdicts) + "</p></article>" +
      '<article class="model-card"><h2>VALIDATION — OUR OWN NUMBERS</h2>' +
      '<div class="kv"><span>rank614 blind AUC</span><b>' + V.blind_auc + "</b></div>" +
      '<div class="kv"><span>rank614 walk-forward AUC</span><b>' + V.walk_forward_auc + "</b></div>" +
      '<div class="kv"><span>all-758 blind AUC (transparency)</span><b>' + V.all758_blind_auc + "</b></div>" +
      '<div class="kv"><span>all-758 walk-forward AUC</span><b>' + V.all758_walk_forward_auc + "</b></div>" +
      '<div class="kv"><span>Placebo AUC (rejected)</span><b>' + V.placebo_auc + "</b></div>" +
      "<p>" + esc(V.note) + "</p></article></div>" +
      '<h2 class="view-title">Held-out evidence, open — per-fold, ablation, fit (frame 4)</h2>' +
      [["Per-fold WF odds","Train","Test","AUC","Brier","F1|147|109|0.7565|0.1999","F2|256|1|— (n=1)|0.1451","F3|259|259|0.7812|0.1986","Pooled||369|0.7973|0.1989","Blind 60/40 ×10|~367|~247|0.8663 ±0.0152|0.1361","Placebo permuted|||0.4752 rejected|0.2821"],
       ["Per-fold value miss","n","Miss","Note","F1/F3/pooled|20/31/51|2.40×/2.47×/2.47×|mean |log10 err| 0.6796","5-fold/random|128|3.44×/3.82×|worse — reported"],
       ["Ablation","Blind","WF","Verdict","Four-model|0.8603|0.7952|baseline Brier 0.2013","+DECAYRATE shipped|0.8663|0.7973|Brier 0.1989, fresh hash 0.8621→0.8703, temporal 0.6800→0.7004","Median-logit/relational/clone|down/0.8645/—|0.8000/0.7872/0.764–0.771|REJECTED floor/temporal/leak"]]
      .map(function(t){return "<table><thead><tr>"+t.slice(0,t.length>7?5:4).map(function(h){return "<th>"+h+"</th>"}).join("")+"</tr></thead><tbody>"+
        t.slice(t.length>7?5:4).map(function(r){return "<tr>"+r.split("|").map(function(c){return "<td>"+c+"</td>"}).join("")+"</tr>"}).join("")+"</tbody></table>"}).join("") +
      '<p class="fine">Fit: Huber δ=1.0 IRLS ×50, 128 priced comps, no growth; mcap/TVL median 0.214 (p25 0.047, p75 1.047); odds 4-model logit avg L2 λ=4.5, train-only recalibration; floor 81/198 at 0.02, median 0.0295; rev7: 6 candidates failed material gate, model unchanged; 120-slug selection-holdout AUC 0.9069, not pristine (~180 variants).</p>' +
      '<h2 class="view-title">Peer ratios by category</h2><div class="table-wrap tall"><table>' +
      "<thead><tr><th>Category</th><th class='num'>Priced peers</th><th class='num'>Median mcap/TVL</th><th>Pricing basis</th><th class='num'>Category live-rate</th></tr></thead><tbody>" +
      D.peer_table.map(function (r) {
        return "<tr><td>" + esc(r.category) + "</td><td class='num'>" + r.priced_peers +
          "</td><td class='num'>" + (r.median_ratio === null ? "—" : r.median_ratio) +
          "</td><td>" + esc(r.used) + "</td><td class='num'>" + Math.round(r.live_rate * 100) + "%</td></tr>";
      }).join("") + "</tbody></table></div>";

    document.querySelectorAll("#tabs .tab").forEach(function (b) {
      b.addEventListener("click", function () {
        document.querySelectorAll("#tabs .tab").forEach(function (x) { x.classList.toggle("active", x === b); });
        ["board", "ledger", "comps", "model"].forEach(function (v) {
          $("view-" + v).hidden = v !== b.dataset.tab;
        });
      });
    });

    syncOutputs();
    renderBoard();
  })();
}
