#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Render the three Dusk Signal Radar screenshots from generated board data.

PIL drawing in the dashboard's own plum/amber/teal language: frame 1 is the
board with its five panels, frame 2 a protocol detail, frame 3 a filtered
board with pagination. Data comes from board.json beside this repo's root.
"""
import json
import random
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BOARD = json.loads((ROOT / "board.json").read_text())
ROWS, META, ACCT = BOARD["rows"], BOARD["meta"], BOARD["meta"]["accounting"]
W, H = 1440, 900
INK, MUTED = (243, 234, 217), (184, 168, 143)
CARD, PANEL, LINE = (37, 24, 56), (32, 21, 46), (61, 42, 85)
AMBER, AMBER2, TEAL, ROSE, VIOLET = (242, 165, 65), (255, 208, 138), (62, 198, 167), (229, 107, 122), (154, 123, 255)
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def font(size, bold=False, mono=False):
    return ImageFont.truetype(MONO if mono else BOLD if bold else SANS, size)


def money(n):
    a = abs(n)
    if a >= 1e9:
        return f"${n/1e9:.2f}B"
    if a >= 1e6:
        return f"${n/1e6:.1f}M"
    if a >= 1e3:
        return f"${n/1e3:.1f}K"
    return f"${round(n)}"


def farm(r, capital=5000, cap=5000, drop=3.0, horizon=12):
    deployed = min(capital, cap)
    share = deployed / (deployed + 0.10 * r["tvl_usd"])
    gross = r["implied_value_usd"] * drop / 100 * r["odds"] * share
    hours = r["setup_hours"] + horizon * r["hours_per_week"]
    net_hour = (gross - r["gas_usd"]) / hours
    verdict = "Farm now" if net_hour >= 25 else "Marginal" if net_hour >= 8 else "Skip"
    return net_hour, verdict, gross, hours


def canvas():
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        t = y / H
        top, bot = (35, 20, 52), (18, 11, 28)
        row = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        for x in range(W):
            glow = max(0, 1 - ((x - 1180) ** 2 + (y - 60) ** 2) / 520000)
            px[x, y] = tuple(min(255, row[i] + int(glow * (46, 24, 4)[i])) for i in range(3))
    rng = random.Random(20261210)
    noise = Image.new("L", (W, H))
    noise.putdata([rng.randint(0, 3) for _ in range(W * H)])
    img = Image.composite(Image.new("RGB", (W, H), (255, 226, 190)), img, noise.point(lambda v: v))
    return img, ImageDraw.Draw(img, "RGBA")


def rrect(d, box, fill, outline=LINE, width=1, radius=14):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def wrap(d, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, fnt, width, fill=INK, leading=19, max_lines=99):
    for line in wrap(d, text, fnt, width)[:max_lines]:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def header(d, active="Board"):
    # sigil: dusk sun over a teal horizon
    d.ellipse([36, 26, 92, 82], fill=(122, 59, 105), outline=AMBER, width=2)
    d.ellipse([50, 44, 78, 72], fill=AMBER)
    d.line([42, 68, 86, 68], fill=TEAL, width=3)
    d.text((108, 24), "Dusk Signal Radar", font=font(34, True), fill=INK)
    d.text((110, 66), "Which protocols that record no token yet are worth farming — and what to do each week.",
           font=font(15), fill=MUTED)
    stats = [(str(ACCT["ranked"]), "RANKED"), (f'{ACCT["watchlist_ranked"]}/{ACCT["watchlist_total"]}', "WATCHLIST"),
             (str(ACCT["total"]), "PROTOCOLS"), (META["as_of"], "SNAPSHOT")]
    x = 884
    for value, label in stats:
        rrect(d, [x, 26, x + 122, 84], CARD)
        d.text((x + 61, 36), value, font=font(17 if len(value)>6 else 19, True), fill=AMBER2, anchor="ma")
        d.text((x + 61, 60), label, font=font(10, True), fill=MUTED, anchor="ma")
        x += 128
    rrect(d, [36, 98, 1404, 130], (18, 39, 31), outline=(31, 74, 58), radius=9)
    d.text((50, 106),
           f'Integrity: {ACCT["ranked"]}/{ACCT["ranked"]} ranked recomputed · ledger {ACCT["total"]}/{ACCT["total"]} named · '
           f'watchlist {ACCT["watchlist_ranked"]}/{ACCT["watchlist_total"]} · placebo AUC {META["validation"]["placebo_auc"]} rejected · snapshot {META["as_of"]}.',
           font=font(13), fill=(191, 233, 216))
    tabs = ["Board", "Ledger · all protocols", "Live tokens · priced comps", "Model & validation"]
    x = 36
    for tab in tabs:
        w = int(d.textlength(tab, font=font(14, True))) + 36
        on = tab == active
        d.rounded_rectangle([x, 142, x + w, 182], radius=11, fill=CARD if on else PANEL,
                            outline=AMBER if on else LINE, width=1)
        d.rectangle([x, 168, x + w, 182], fill=CARD if on else PANEL)
        d.text((x + 18, 152), tab, font=font(14, True), fill=AMBER2 if on else MUTED)
        x += w + 8
    rrect(d, [36, 182, 1404, 864], CARD, radius=14)


def verdict_pill(d, x, y, verdict):
    color = TEAL if verdict == "Farm now" else AMBER2 if verdict == "Marginal" else ROSE
    w = int(d.textlength(verdict, font=font(12, True))) + 20
    d.rounded_rectangle([x, y, x + w, y + 24], radius=12, fill=(20, 14, 32), outline=color, width=1)
    d.text((x + 10, y + 4), verdict, font=font(12, True), fill=color)


def table(d, rows, y, max_rows=9, row_h=44):
    cols = [(58, "RANK"), (118, "PROTOCOL"), (372, "STATUS"), (512, "CATEGORY"), (692, "CHAIN"),
            (872, "TVL"), (978, "IMPLIED"), (1112, "ODDS"), (1186, "NET/HOUR"), (1296, "VERDICT")]
    rrect(d, [52, y, 1388, y + 34], (28, 17, 41), radius=8)
    for x, label in cols:
        d.text((x, y + 9), label, font=font(11, True), fill=AMBER2)
    y += 34
    for i, r in enumerate(rows[:max_rows]):
        net_hour, verdict, _, _ = farm(r)
        if i % 2:
            d.rectangle([52, y, 1388, y + row_h], fill=(42, 28, 64))
        d.line([52, y + row_h, 1388, y + row_h], fill=(46, 31, 69))
        d.text((58, y + 10), str(r["rank"]), font=font(17, True), fill=AMBER2)
        d.text((118, y + 4), r["name"][:26], font=font(15, True), fill=INK)
        d.text((118, y + 24), r["slug"][:30], font=font(11, mono=True), fill=MUTED)
        badge = "WATCHLIST" if r["watchlist"] else "RANKED"
        bw = int(d.textlength(badge, font=font(10, True))) + 16
        d.rounded_rectangle([372, y + 10, 372 + bw, y + 32], radius=11,
                            fill=AMBER if r["watchlist"] else (51, 32, 77))
        d.text((380, y + 14), badge, font=font(10, True), fill=(42, 23, 0) if r["watchlist"] else VIOLET)
        d.text((512, y + 12), r["category"], font=font(13), fill=INK)
        chains = (["Base"] + [c for c in r["chains"] if c != "Base"]) if "Base" in r["chains"] else r["chains"]
        chain_label = chains[0] + (f' +{len(chains)-1}' if len(chains) > 1 else "")
        d.text((692, y + 12), chain_label[:22], font=font(13, True), fill=TEAL)
        d.text((872, y + 12), money(r["tvl_usd"]), font=font(14), fill=INK)
        d.text((978, y + 11), money(r["implied_value_usd"]), font=font(15, True), fill=INK)
        d.text((1112, y + 12), f'{round(r["odds"]*100)}%', font=font(14), fill=INK)
        d.text((1186, y + 12), f"${net_hour:.2f}", font=font(14), fill=INK)
        verdict_pill(d, 1296, y + 10, verdict)
        y += row_h
    return y


def pager(d, y, showing, page, pages):
    d.text((52, y), showing, font=font(13), fill=MUTED)
    label = f"← Previous   Page {page} of {pages}   Next →"
    d.text((1388 - d.textlength(label, font=font(13, True)), y), label, font=font(13, True), fill=AMBER2)


def frame_board():
    img, d = canvas()
    header(d)
    panels = [
        ("FARM PANEL", None), ("BOARD READING", None), ("VALUE MODEL", None),
        ("TOKEN ODDS", None), ("RANGE HONESTY", None),
    ]
    widths = [372, 232, 232, 232, 232]
    x = 52
    bodies = [
        None,
        "Rank is by implied launch value, not TVL. WATCHLIST marks the 40 house names; the rest is early protocols below that floor. Click a row for scenario, why-this-rank and the farm plan.",
        "implied = TVL × peer mcap/TVL × adjustment. Category median of priced live peers (global when <3), clipped [0.02, 8].",
        "Nested two-view fusion fitted on rank614: 14-feature logit + scaled relational logit (cohort-rank + clone/family).",
        "Implied value is a scenario, not a promise. rank614 blind AUC 0.8573, WF 0.7502; all758 blind 0.8009 transparency.",
    ]
    for (title, _), w, body in zip(panels, widths, bodies):
        rrect(d, [x, 198, x + w, 356], PANEL, outline=AMBER if title == "FARM PANEL" else LINE)
        d.text((x + 14, 210), title, font=font(12, True), fill=AMBER2)
        if title == "FARM PANEL":
            fields = [("Capital", "$5,000"), ("Plan cap", "$5,000")]
            fx = x + 14
            for label, value in fields:
                d.text((fx, 234), label.upper(), font=font(10, True), fill=MUTED)
                rrect(d, [fx, 252, fx + 164, 284], (21, 13, 32), radius=8)
                d.text((fx + 12, 259), value, font=font(15, True), fill=INK)
                fx += 176
            for j, (label, val, frac) in enumerate([("Drop-share", "3.0%", 0.26), ("Horizon", "12 weeks", 0.2)]):
                sx = x + 14 + j * 176
                d.text((sx, 294), label.upper(), font=font(10, True), fill=MUTED)
                d.text((sx + 164, 290), val, font=font(14, True), fill=AMBER2, anchor="ra")
                d.line([sx, 322, sx + 164, 322], fill=LINE, width=5)
                d.line([sx, 322, sx + 164 * frac, 322], fill=AMBER, width=5)
                d.ellipse([sx + 164 * frac - 7, 315, sx + 164 * frac + 7, 329], fill=AMBER2)
            d.text((x + 14, 334), "Farm now ≥ $25/h · Marginal ≥ $8/h · else Skip", font=font(12, True), fill=TEAL)
        else:
            para(d, x + 14, 234, body, font(12), w - 28, fill=INK, leading=17)
        x += w + 8
    # accounting segmented bar
    y = 370
    total_w = 1336
    segs = [(ACCT["ranked"], f'{ACCT["ranked"]} ranked', AMBER, (42, 23, 0)),
            (ACCT["live_set_aside"], f'{ACCT["live_set_aside"]} live · set aside', (74, 53, 104), INK),
            (ACCT["pre_token_not_ranked"], f'{ACCT["pre_token_not_ranked"]} pre-token · never ranked', (44, 30, 66), MUTED)]
    x = 52
    for n, label, fill, fg in segs:
        w = total_w * n / ACCT["total"]
        d.rectangle([x, y, x + w, y + 26], fill=fill)
        d.text((x + w / 2, y + 5), label, font=font(12, True), fill=fg, anchor="ma")
        x += w
    d.text((52, y + 32),
           f'Accounting: {ACCT["total"]} = {ACCT["ranked"]} ranked + {ACCT["live_set_aside"]} live set aside + '
           f'{ACCT["pre_token_not_ranked"]} pre-token never ranked (wrapped/bridge/CEX/version/exchange) · '
           f'{ACCT["ranked_not_watchlist"]} ranked beyond the watchlist.',
           font=font(12), fill=MUTED)
    # chips + controls
    counts = {"Farm now": 0, "Marginal": 0, "Skip": 0}
    for r in ROWS:
        counts[farm(r)[1]] += 1
    x, y = 52, 452
    for label, on in [(f'All ({len(ROWS)})', True), (f'Farm now ({counts["Farm now"]})', False),
                      (f'Marginal ({counts["Marginal"]})', False), (f'Skip ({counts["Skip"]})', False)]:
        w = int(d.textlength(label, font=font(12, True))) + 24
        d.rounded_rectangle([x, y + 6, x + w, y + 42], radius=18, fill=AMBER if on else (21, 13, 32),
                            outline=AMBER if on else LINE)
        d.text((x + 12, y + 15), label, font=font(12, True), fill=(42, 23, 0) if on else MUTED)
        x += w + 6
    x += 2
    for (label, value), w in zip([("Search", "name, slug, chain…"), ("Category", "All categories"),
                                  ("Chain", "All chains"), ("Tier", "All tiers"),
                                  ("Sort", "Implied value")],
                                 [146, 112, 92, 80, 110]):
        d.text((x, y - 2), label.upper(), font=font(9, True), fill=MUTED)
        rrect(d, [x, y + 12, x + w, y + 42], (21, 13, 32), radius=8)
        d.text((x + 10, y + 18), value, font=font(12), fill=INK)
        x += w + 8
    for label in ["Reset", "Export CSV", "Export JSON"]:
        w = int(d.textlength(label, font=font(12, True))) + 20
        rrect(d, [x, y + 12, x + w, y + 42], (51, 32, 77), radius=8)
        d.text((x + 10, y + 18), label, font=font(12, True), fill=INK)
        x += w + 6
    pager(d, 508, "Showing 1–20 of 198 protocols", 1, 10)
    table(d, ROWS, 534, max_rows=7, row_h=42)
    img.save(ROOT / "screenshots" / "01-board.png", optimize=True)


def frame_detail():
    img, d = canvas()
    header(d)
    r = next(r for r in ROWS if r["watchlist"])
    net_hour, verdict, gross, hours = farm(r)
    rrect(d, [52, 204, 1388, 842], PANEL, outline=AMBER)
    d.text((76, 224), f'#{r["rank"]} {r["name"]}', font=font(30, True), fill=INK)
    verdict_pill(d, 76 + int(d.textlength(f'#{r["rank"]} {r["name"]}', font=font(30, True))) + 24, 230, verdict)
    chain_label = ", ".join(r["chains"][:4]) + (f' +{len(r["chains"])-4} more' if len(r["chains"]) > 4 else "")
    d.text((76, 266), f'{r["slug"]} · {r["category"]} · {chain_label} · listed {r["listed_at"]} '
                      f'({r["age_days"]} days before the snapshot) · WATCHLIST', font=font(14, mono=True), fill=MUTED)
    # scenario column
    d.text((76, 306), "SCENARIO RANGE", font=font(12, True), fill=AMBER2)
    rows = [("Low (peer p25 × 0.85)", money(r["scenario_low_usd"])),
            ("Base implied value", money(r["implied_value_usd"])),
            ("High (peer p75 × 1.15)", money(r["scenario_high_usd"])),
            ("TVL", money(r["tvl_usd"])),
            ("7-day TVL change", f'{r["change_7d"]}%'),
            ("Launch odds", f'{round(r["odds"]*100)}%'),
            ("Bootstrap rank p10–p90", f'{r["rank_p10"]}–{r["rank_p90"]}'),
            ("Peer ratio (source)", f'{r["peer_ratio"]} ({r["peer_source"]}, {r["peer_n"]} peers)'),
            ("Adjustment", f'×{r["adjustment"]}')]
    y = 334
    for label, value in rows:
        d.text((76, y), label, font=font(14), fill=MUTED)
        d.text((470, y), value, font=font(14, True), fill=INK, anchor="ra")
        d.line([76, y + 24, 470, y + 24], fill=(46, 31, 69))
        y += 34
    # range bar
    lo, base, hi = r["scenario_low_usd"], r["implied_value_usd"], r["scenario_high_usd"]
    d.line([76, y + 26, 470, y + 26], fill=LINE, width=8)
    frac = (base - lo) / max(hi - lo, 1)
    d.ellipse([76 + 394 * frac - 9, y + 17, 76 + 394 * frac + 9, y + 35], fill=AMBER)
    d.text((76, y + 44), money(lo), font=font(12), fill=MUTED)
    d.text((470, y + 44), money(hi), font=font(12), fill=MUTED, anchor="ra")
    # why column
    d.text((510, 306), "WHY THIS RANK", font=font(12, True), fill=AMBER2)
    above = ROWS[r["rank"] - 2] if r["rank"] > 1 else None
    below = ROWS[r["rank"]] if r["rank"] < len(ROWS) else None
    why = (f'Rank {r["rank"]} of 198 because {money(r["tvl_usd"])} of TVL priced at a peer ratio of '
           f'{r["peer_ratio"]} ({r["peer_source"]} median, {r["peer_n"]} priced peers) with an adjustment of '
           f'×{r["adjustment"]} gives {money(r["implied_value_usd"])} implied. '
           + (f'Above: {above["name"]} at {money(above["implied_value_usd"])}. ' if above else "Nothing sits above it. ")
           + (f'Below: {below["name"]} at {money(below["implied_value_usd"])}.' if below else ""))
    y2 = para(d, 510, 334, why, font(14), 360, leading=21)
    for label, value in [("Expected gross (your plan)", money(gross)),
                         ("Gas estimate", money(r["gas_usd"])),
                         ("Hours over horizon", f"{hours:.1f} h"),
                         ("Net / hour", f"${net_hour:.2f}")]:
        y2 += 8
        d.text((510, y2), label, font=font(14), fill=MUTED)
        d.text((870, y2), value, font=font(14, True), fill=INK, anchor="ra")
        y2 += 26
    para(d, 510, y2 + 10, "Verdict lines: Farm now ≥ $25/h, Marginal ≥ $8/h, otherwise Skip — at capital $5,000, "
                          "plan cap $5,000, drop-share 3%, horizon 12 weeks.", font(12), 360, fill=MUTED, leading=18)
    # farm plan column
    d.text((910, 306), "FARM PLAN", font=font(12, True), fill=AMBER2)
    y3 = 334
    for i, step in enumerate(r["farm_steps"], 1):
        d.ellipse([910, y3, 934, y3 + 24], fill=AMBER)
        d.text((922, y3 + 3), str(i), font=font(13, True), fill=(42, 23, 0), anchor="ma")
        y3 = para(d, 946, y3, step if len(step) <= 190 else step[:187].rsplit(" ",1)[0] + "…", font(11), 418, leading=14) + 8
    img.save(ROOT / "screenshots" / "02-detail.png", optimize=True)


def frame_filtered():
    img, d = canvas()
    header(d)
    filtered = [r for r in ROWS if "Base" in r["chains"] and farm(r)[1] == "Marginal"]
    filtered.sort(key=lambda r: -farm(r)[0])
    counts = {"Farm now": 0, "Marginal": 0, "Skip": 0}
    for r in ROWS:
        counts[farm(r)[1]] += 1
    d.text((52, 206), "Filtered board — Chain: Base · Verdict: Marginal · Sort: Net / hour",
           font=font(20, True), fill=INK)
    x, y = 52, 248
    for label, on, color in [(f'All ({len(ROWS)})', False, AMBER),
                             (f'Farm now ({counts["Farm now"]})', False, TEAL),
                             (f'Marginal ({counts["Marginal"]})', True, AMBER2),
                             (f'Skip ({counts["Skip"]})', False, ROSE)]:
        w = int(d.textlength(label, font=font(13, True))) + 30
        d.rounded_rectangle([x, y, x + w, y + 36], radius=18, fill=color if on else (21, 13, 32),
                            outline=color if on else LINE)
        d.text((x + 15, y + 9), label, font=font(13, True), fill=(20, 14, 32) if on else MUTED)
        x += w + 8
    for (label, value), w in zip([("Search", ""), ("Category", "All categories"), ("Chain", "Base"),
                                  ("Tier", "All tiers"), ("Sort by", "Net / hour")],
                                 [72, 124, 64, 84, 96]):
        d.text((x, y - 4), label.upper(), font=font(9, True), fill=MUTED)
        rrect(d, [x, y + 12, x + w, y + 44], (21, 13, 32),
              outline=TEAL if label in ("Chain", "Sort by") else LINE, radius=8)
        d.text((x + 10, y + 19), value, font=font(13, True), fill=INK)
        x += w + 6
    for label in ["Reset", "Export CSV", "Export JSON"]:
        w = int(d.textlength(label, font=font(12, True))) + 24
        rrect(d, [x, y + 4, x + w, y + 40], (51, 32, 77), radius=8)
        d.text((x + 12, y + 13), label, font=font(12, True), fill=INK)
        x += w + 6
    pages = max(1, (len(filtered) + 19) // 20)
    pager(d, 306, f"Showing 1–{min(20, len(filtered))} of {len(filtered)} protocols", 1, pages)
    y_end = table(d, filtered, 334, max_rows=10, row_h=42)
    pager(d, y_end + 14, f"Showing 1–{min(20, len(filtered))} of {len(filtered)} protocols", 1, pages)
    d.text((52, y_end + 48),
           "All chains restores the full board; any filter, search, sort, chip or slider change returns to page 1. "
           "Export carries the full filtered set, not just this page.",
           font=font(13), fill=MUTED)
    img.save(ROOT / "screenshots" / "03-filtered.png", optimize=True)


if __name__ == "__main__":
    frame_board()
    frame_detail()
    frame_filtered()
    for name in ["01-board.png", "02-detail.png", "03-filtered.png"]:
        p = ROOT / "screenshots" / name
        print(name, p.stat().st_size)
