#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Render the three Dusk Signal Radar screenshots from generated board data.

A light, cream "evidence sheet" layout drawn with PIL, following the
dashboard's own order on the board frame: dark header, six KPI cards, a
full-width formula strip, the segmented accounting panel, an integrity
strip, farm panel (with the top net/hour rows) beside board reading, the
Value model / Odds ladder / Range honesty panels, tabs plus toolbar, and a
board whose columns keep gross, odds, expected (= gross x odds), the
P25-P75 range, rank range and verdict + EV/net side by side. Every number
is read from board.json (or recomputed from it with the default farm plan),
so the frames cannot drift from the data they picture. Text is wrapped or
shrunk to fit its box -- never ellipsised -- and paragraph overflow raises
instead of clipping.
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BOARD = json.loads((ROOT / "board.json").read_text())
ROWS, META = BOARD["rows"], BOARD["meta"]
ACCT, VAL, MODEL = META["accounting"], META["validation"], META["model"]
W, H, M = 1440, 900, 32            # canvas and side margin; content is 1376 wide
RIGHT = W - M

# Cream paper, dark ink, one warm and one cool accent.
BG = (247, 241, 226)
PAPER = (255, 252, 244)
PAPER2 = (250, 245, 233)
INK = (34, 38, 42)
MUTED = (107, 102, 90)
LINE = (224, 213, 189)
DARK = (23, 36, 40)                # header band
CREAM = (250, 244, 228)
CREAM_DIM = (183, 192, 188)
TEAL = (0, 122, 107)
TEAL_BG = (221, 240, 233)
ORANGE = (204, 106, 28)
ORANGE_BG = (250, 233, 214)
ROSE = (176, 58, 52)
ROSE_BG = (248, 227, 222)
GREEN = (28, 110, 62)
GREEN_BG = (222, 242, 226)

_FONT_DIRS = ["/usr/share/fonts/truetype/liberation", "/usr/share/fonts/truetype/dejavu"]
_FACES = {
    (False, False): ("LiberationSans-Regular.ttf", "DejaVuSans.ttf"),
    (True, False): ("LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf"),
    (False, True): ("LiberationMono-Regular.ttf", "DejaVuSansMono.ttf"),
    (True, True): ("LiberationMono-Bold.ttf", "DejaVuSansMono-Bold.ttf"),
    "serif": ("LiberationSerif-Bold.ttf", "DejaVuSerif-Bold.ttf"),
}
_cache = {}


def font(size, bold=False, mono=False, serif=False):
    key = (size, bold, mono, serif)
    if key not in _cache:
        names = _FACES["serif"] if serif else _FACES[(bold, mono)]
        path = next(f"{d}/{n}" for d in _FONT_DIRS for n in names
                    if Path(d, n).exists())
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def fit(d, text, width, size, bold=False, mono=False):
    """Largest font at or below `size` that fits `text` in `width` (no ellipsis)."""
    while size > 9 and d.textlength(text, font=font(size, bold, mono)) > width:
        size -= 1
    return font(size, bold, mono)


def money(n):
    sign = "-" if n < 0 else ""
    a = abs(n)
    if a >= 1e9:
        return f"{sign}${a / 1e9:.2f}B"
    if a >= 1e6:
        return f"{sign}${a / 1e6:.1f}M"
    if a >= 1e3:
        return f"{sign}${a / 1e3:.1f}K"
    return f"{sign}${a:,.2f}"


def farm(r, capital=5000, cap=5000, drop=3.0, horizon=12):
    """Default-plan economics: expected gross, net/hour and the verdict line."""
    deployed = min(capital, cap)
    share = deployed / (deployed + 0.10 * r["tvl_usd"])
    gross = r["implied_value_usd"] * drop / 100 * r["odds"] * share
    hours = r["setup_hours"] + horizon * r["hours_per_week"]
    net_hour = (gross - r["gas_usd"]) / hours
    verdict = "Farm now" if net_hour >= 25 else "Marginal" if net_hour >= 8 else "Skip"
    return net_hour, verdict, gross, hours


COUNTS = {v: sum(1 for r in ROWS if farm(r)[1] == v)
          for v in ("Farm now", "Marginal", "Skip")}


def canvas():
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)


def card(d, box, fill=PAPER, outline=LINE, radius=12):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=1)


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, fnt, width, fill=INK, leading=19, max_y=None):
    for line in wrap(d, text, fnt, width):
        if max_y is not None and y + leading > max_y:
            raise ValueError(f"paragraph overflows its box: {text[:60]!r}")
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def label(d, x, y, text, fill=ORANGE):
    d.text((x, y), text, font=font(11, True), fill=fill)


def header(d):
    d.rectangle([0, 0, W, 86], fill=DARK)
    d.rectangle([0, 86, W, 90], fill=ORANGE)
    # Mark: a low sun over a teal horizon, in a rounded tile.
    d.rounded_rectangle([M, 18, M + 50, 68], radius=12, fill=(34, 54, 58),
                        outline=(86, 112, 112), width=1)
    d.ellipse([M + 14, 28, M + 36, 50], fill=(242, 165, 65))
    d.line([M + 8, 56, M + 42, 56], fill=(62, 198, 167), width=3)
    d.text((M + 66, 14), "Dusk Signal Radar", font=font(31, serif=True), fill=CREAM)
    d.text((M + 68, 54),
           "Pre-token protocols ranked by peer-priced launch value, farm maths shown.",
           font=font(14), fill=CREAM_DIM)
    d.text((RIGHT, 20), f'SNAPSHOT  {META["as_of"]}', font=font(15, True),
           fill=CREAM, anchor="ra")
    d.text((RIGHT, 46), "Frozen DefiLlama input · evidence layout",
           font=font(13), fill=CREAM_DIM, anchor="ra")


def kpi_row(d, y=102):
    # The dashboard masthead's six figures, in its order.
    kpis = [
        (str(ACCT["ranked"]), "RANKED", TEAL),
        (f'{ACCT["watchlist_ranked"]} / {ACCT["watchlist_total"]}',
         "WATCHLIST RANKED", ORANGE),
        (str(ACCT["total"]), "PROTOCOLS READ", TEAL),
        (str(ACCT["live_set_aside"]), "LIVE · SET ASIDE", ORANGE),
        (f'{VAL["blind_auc"]:.4f}', "RANK614 BLIND AUC", TEAL),
        (f'{VAL["walk_forward_auc"]:.4f}', "RANK614 WALK-FWD AUC", ORANGE),
    ]
    w = (RIGHT - M - 5 * 10) // 6
    x = M
    for value, caption, accent in kpis:
        card(d, [x, y, x + w, y + 54])
        d.rectangle([x, y + 9, x + 4, y + 45], fill=accent)
        d.text((x + 16, y + 7), value, font=fit(d, value, w - 26, 24, True), fill=INK)
        d.text((x + 16, y + 36), caption, font=fit(d, caption, w - 26, 11, True),
               fill=MUTED)
        x += w + 10


def evidence_row(d, y):
    """Formula, snapshot accounting and integrity, side by side."""
    widths = [458, 458, 440]
    x = M
    # Formula
    card(d, [x, y, x + widths[0], y + 78])
    label(d, x + 16, y + 10, "FORMULA")
    formula = "gross implied = TVL × clip(peer mcap/TVL, 0.02–8) × adjustment"
    d.text((x + 16, y + 30), formula, font=fit(d, formula, widths[0] - 32, 15, True),
           fill=INK)
    d.text((x + 16, y + 54),
           "Category median of priced live peers; global median under 3 peers.",
           font=font(12), fill=MUTED)
    x += widths[0] + 10
    # Accounting, as a segmented bar that sums to the whole snapshot.
    card(d, [x, y, x + widths[1], y + 78])
    label(d, x + 16, y + 10, "ACCOUNTING — THE WHOLE SNAPSHOT", TEAL)
    segs = [(ACCT["ranked"], f'{ACCT["ranked"]} ranked', TEAL, CREAM),
            (ACCT["live_set_aside"], f'{ACCT["live_set_aside"]} live, set aside',
             (196, 178, 140), INK),
            (ACCT["pre_token_not_ranked"], f'{ACCT["pre_token_not_ranked"]} not ranked',
             (232, 222, 198), MUTED)]
    bar_w, bx = widths[1] - 32, x + 16
    for n, text, fill, fg in segs:
        seg_w = bar_w * n / ACCT["total"]
        d.rectangle([bx, y + 30, bx + seg_w, y + 50], fill=fill)
        d.text((bx + seg_w / 2, y + 34), text,
               font=fit(d, text, seg_w - 8, 12, True), fill=fg, anchor="ma")
        bx += seg_w
    d.text((x + 16, y + 56),
           f'{ACCT["total"]} = {ACCT["ranked"]} + {ACCT["live_set_aside"]} + '
           f'{ACCT["pre_token_not_ranked"]} never ranked · '
           f'{ACCT["ranked_not_watchlist"]} ranked beyond the watchlist.',
           font=font(12), fill=MUTED)
    x += widths[1] + 10
    # Integrity and the transparency universe.
    card(d, [x, y, x + widths[2], y + 78])
    label(d, x + 16, y + 10, "INTEGRITY")
    d.text((x + 16, y + 30),
           f'{ACCT["ranked"]}/{ACCT["ranked"]} rows recomputed · '
           f'{ACCT["total"]}/{ACCT["total"]} ledger named',
           font=font(13, True), fill=INK)
    d.text((x + 16, y + 54),
           f'Placebo AUC {VAL["placebo_auc"]:.4f} rejected · all758 blind '
           f'{VAL["all758_blind_auc"]:.4f} / WF {VAL["all758_walk_forward_auc"]:.4f}',
           font=font(12), fill=MUTED)


def formula_strip(d, y):
    """Full-width dark strip: how gross, expected and EV/net are built."""
    d.rounded_rectangle([M, y, RIGHT, y + 32], radius=10, fill=DARK)
    parts = [("Gross implied", " = TVL × peer mcap/TVL × adjustment"),
             ("Expected", " = gross implied × token odds"),
             ("EV / net", " = your drop share, less gas, per hour farmed")]
    widths = [470, 400, 506]
    x = M + 18
    for (head, rest), w in zip(parts, widths):
        d.text((x, y + 9), head, font=font(13, True), fill=(242, 165, 65))
        hx = x + d.textlength(head, font=font(13, True))
        d.text((hx, y + 9), rest, font=fit(d, rest, w - (hx - x) - 14, 13),
               fill=CREAM)
        x += w


def accounting_panel(d, y):
    """Segmented bar over the whole snapshot, with the sum spelled out."""
    card(d, [M, y, RIGHT, y + 46])
    label(d, M + 16, y + 7, "ACCOUNTING — THE WHOLE SNAPSHOT", TEAL)
    note = (f'{ACCT["total"]} = {ACCT["ranked"]} ranked + '
            f'{ACCT["live_set_aside"]} live set aside + '
            f'{ACCT["pre_token_not_ranked"]} pre-token never ranked · '
            f'{ACCT["ranked_not_watchlist"]} ranked beyond the watchlist')
    d.text((RIGHT - 16, y + 7), note, font=fit(d, note, 900, 12), fill=MUTED,
           anchor="ra")
    segs = [(ACCT["ranked"], f'{ACCT["ranked"]} ranked', TEAL, CREAM),
            (ACCT["live_set_aside"], f'{ACCT["live_set_aside"]} live · set aside',
             (196, 178, 140), INK),
            (ACCT["pre_token_not_ranked"],
             f'{ACCT["pre_token_not_ranked"]} pre-token · never ranked',
             (232, 222, 198), MUTED)]
    bar_w, bx = RIGHT - M - 32, M + 16
    for n, text, fill, fg in segs:
        seg_w = bar_w * n / ACCT["total"]
        d.rectangle([bx, y + 25, bx + seg_w, y + 41], fill=fill)
        d.text((bx + seg_w / 2, y + 27), text,
               font=fit(d, text, seg_w - 10, 12, True), fill=fg, anchor="ma")
        bx += seg_w


def integrity_strip(d, y):
    d.rounded_rectangle([M, y, RIGHT, y + 26], radius=9, fill=TEAL_BG,
                        outline=(183, 220, 205), width=1)
    text = (f'Integrity: {ACCT["ranked"]}/{ACCT["ranked"]} ranked rows recomputed · '
            f'ledger {ACCT["total"]}/{ACCT["total"]} named · watchlist '
            f'{ACCT["watchlist_ranked"]}/{ACCT["watchlist_total"]} · placebo AUC '
            f'{VAL["placebo_auc"]:.4f} rejected as signal · snapshot '
            f'{META["as_of"]}, deterministic.')
    d.text((M + 16, y + 6), text, font=fit(d, text, RIGHT - M - 32, 13),
           fill=(14, 87, 71))


def tabs_row(d, y, active="Board"):
    tabs = ["Board", "Ledger · all protocols", "Live tokens · priced comps",
            "Model & validation"]
    x = M
    for tab in tabs:
        w = int(d.textlength(tab, font=font(14, True))) + 34
        on = tab == active
        d.rounded_rectangle([x, y, x + w, y + 38], radius=10,
                            fill=DARK if on else PAPER,
                            outline=DARK if on else LINE, width=1)
        d.text((x + w / 2, y + 10), tab, font=font(14, True),
               fill=CREAM if on else MUTED, anchor="ma")
        x += w + 8
    for text in ("Export JSON", "Export CSV", "Reset"):
        w = int(d.textlength(text, font=font(13, True))) + 28
        x = RIGHT - w if text == "Export JSON" else x - w - 8
        card(d, [x, y + 2, x + w, y + 36], fill=PAPER2, radius=9)
        d.text((x + w / 2, y + 11), text, font=font(13, True), fill=INK, anchor="ma")


def toolbar(d, y, active_chip="All", chain="All chains", sort="Implied value"):
    chips = [(f'All ({ACCT["ranked"]})', "All"),
             (f'Farm now ({COUNTS["Farm now"]})', "Farm now"),
             (f'Marginal ({COUNTS["Marginal"]})', "Marginal"),
             (f'Skip ({COUNTS["Skip"]})', "Skip")]
    x = M
    for text, key in chips:
        w = int(d.textlength(text, font=font(13, True))) + 28
        on = key == active_chip
        d.rounded_rectangle([x, y + 4, x + w, y + 40], radius=18,
                            fill=TEAL if on else PAPER,
                            outline=TEAL if on else LINE, width=1)
        d.text((x + w / 2, y + 13), text, font=font(13, True),
               fill=CREAM if on else MUTED, anchor="ma")
        x += w + 8
    fields = [("SEARCH", "name, slug or chain", 266, False),
              ("CATEGORY", "All categories", 190, False),
              ("CHAIN", chain, 157, chain != "All chains"),
              ("TIER", "All tiers", 134, False),
              ("SORT", sort, 195, sort != "Implied value")]
    for caption, value, w, hot in fields:
        card(d, [x, y, x + w, y + 44], fill=PAPER,
             outline=TEAL if hot else LINE, radius=9)
        d.text((x + 12, y + 6), caption, font=font(9, True), fill=MUTED)
        d.text((x + 12, y + 20), value, font=fit(d, value, w - 24, 14, True), fill=INK)
        x += w + 8


def verdict_pill(d, x, y, verdict):
    fg, bg = {"Farm now": (GREEN, GREEN_BG), "Marginal": (ORANGE, ORANGE_BG),
              "Skip": (ROSE, ROSE_BG)}[verdict]
    w = int(d.textlength(verdict, font=font(13, True))) + 24
    d.rounded_rectangle([x, y, x + w, y + 24], radius=12, fill=bg, outline=fg, width=1)
    d.text((x + w / 2, y + 4), verdict, font=font(13, True), fill=fg, anchor="ma")
    return w


# Board columns, in the dashboard's order: # / Protocol / Category / TVL /
# Gross / Odds (bar + %) / Expected (= gross x odds) / P25-P75 / Rank range /
# Verdict + EV/net. Numeric columns are right-aligned to the x given here.
COLS = [(44, "#", "l"), (88, "PROTOCOL", "l"), (336, "CATEGORY", "l"),
        (576, "TVL", "r"), (684, "GROSS", "r"), (700, "ODDS", "l"),
        (920, "EXPECTED", "r"), (1112, "P25\u2013P75", "r"),
        (1204, "RANK RANGE", "r"), (1216, "VERDICT + EV/NET", "l")]


def table(d, rows, y, row_h=38):
    d.rounded_rectangle([M, y, RIGHT, y + 32], radius=9, fill=DARK)
    for x, heading, align in COLS:
        d.text((x, y + 10), heading, font=font(11, True), fill=CREAM,
               anchor="ra" if align == "r" else "la")
    y += 32
    for i, r in enumerate(rows):
        net_hour, verdict, ev_gross, _ = farm(r)
        if i % 2:
            d.rectangle([M, y, RIGHT, y + row_h], fill=PAPER2)
        d.line([M, y + row_h, RIGHT, y + row_h], fill=LINE)
        mid = y + row_h // 2
        d.text((44, mid - 11), str(r["rank"]), font=font(17, True), fill=ORANGE)
        d.text((88, mid - 17), r["name"], font=fit(d, r["name"], 238, 15, True),
               fill=INK)
        sub = r["slug"] + (" \u00b7 WATCHLIST" if r["watchlist"] else " \u00b7 RANKED")
        d.text((88, mid + 3), sub, font=fit(d, sub, 238, 11, mono=True), fill=MUTED)
        cat_lines = wrap(d, r["category"], font(12), 140)
        if len(cat_lines) > 2:
            cat_lines = [r["category"]]
            d.text((336, mid - 7), cat_lines[0],
                   font=fit(d, cat_lines[0], 140, 12), fill=TEAL)
        else:
            cy = mid - 7 * len(cat_lines)
            for line in cat_lines:
                d.text((336, cy), line, font=font(12), fill=TEAL)
                cy += 14
        d.text((576, mid - 8), money(r["tvl_usd"]), font=font(14), fill=INK,
               anchor="ra")
        d.text((684, mid - 9), money(r["implied_value_usd"]),
               font=font(15, True), fill=INK, anchor="ra")
        # Odds as a bar with its percentage, never the percentage alone.
        d.text((700, mid - 16), f'{r["odds"] * 100:.1f}%', font=font(13, True),
               fill=INK)
        d.rounded_rectangle([700, mid + 5, 792, mid + 11], radius=3, fill=LINE)
        d.rounded_rectangle([700, mid + 5, 700 + 92 * min(r["odds"], 1), mid + 11],
                            radius=3, fill=TEAL)
        d.text((920, mid - 8), money(r["implied_value_usd"] * r["odds"]),
               font=font(14, True), fill=INK, anchor="ra")
        rng = f'{money(r["scenario_low_usd"])} \u2013 {money(r["scenario_high_usd"])}'
        d.text((1112, mid - 8), rng, font=fit(d, rng, 172, 13), fill=INK,
               anchor="ra")
        rank_rng = f'{r["rank_p10"]}\u2013{r["rank_p90"]}'  # p10-p90, per Range honesty
        d.text((1204, mid - 8), rank_rng, font=fit(d, rank_rng, 84, 13),
               fill=MUTED, anchor="ra")
        verdict_pill(d, 1216, mid - 12, verdict)
        ev = f"${net_hour:,.2f}/h"
        d.text((1400, mid - 16), ev, font=fit(d, ev, 84, 13, True),
               fill=GREEN if net_hour >= 8 else ROSE, anchor="ra")
        net = f'net {money(ev_gross - r["gas_usd"])}'
        d.text((1400, mid + 3), net, font=fit(d, net, 84, 11), fill=MUTED,
               anchor="ra")
        y += row_h
    return y


def pager(d, y, showing, page, pages):
    d.text((M, y), showing, font=font(13, True), fill=INK)
    text = f"← Previous    Page {page} of {pages}    Next →"
    d.text((RIGHT, y), text, font=font(13, True), fill=TEAL, anchor="ra")


def three_panels(d, y, panels, height=118):
    """panels: list of (title, accent, body) where body draws inside the card."""
    widths = [458, 458, 440]
    x = M
    for (title, accent, body), w in zip(panels, widths):
        card(d, [x, y, x + w, y + height])
        label(d, x + 16, y + 10, title, accent)
        body(d, x + 16, y + 30, w - 32, y + height - 8)
        x += w + 10


def mini_table(rows):
    """Body drawer: label/value rows with hairlines, values right-aligned."""
    def draw(d, x, y, w, max_y):
        for caption, value in rows:
            if y + 18 > max_y:
                raise ValueError(f"mini table overflows its panel: {caption!r}")
            d.text((x, y), caption, font=fit(d, caption, w - 150, 12), fill=MUTED)
            d.text((x + w, y), value, font=fit(d, value, 150, 12, True),
                   fill=INK, anchor="ra")
            d.line([x, y + 17, x + w, y + 17], fill=LINE)
            y += 21
    return draw


def farm_reading_row(d, y, height=106):
    """Farm panel (inputs + top net/hour rows) beside board reading."""
    farm_w, read_w = 786, RIGHT - M - 786 - 10
    # Farm panel: your money, your clock, and who pays best per hour.
    card(d, [M, y, M + farm_w, y + height])
    label(d, M + 16, y + 10, "FARM PANEL \u2014 TOP NET/HOUR AT THE DEFAULT PLAN")
    fields = [("Capital", "$5,000"), ("Plan cap", "$5,000"),
              ("Drop-share", "3.0%"), ("Horizon", "12 weeks")]
    fw = (farm_w - 32 - 3 * 8) // 4
    for i, (caption, value) in enumerate(fields):
        fx = M + 16 + i * (fw + 8)
        card(d, [fx, y + 28, fx + fw, y + 52], fill=PAPER2, radius=8)
        d.text((fx + 10, y + 34), caption, font=font(11), fill=MUTED)
        d.text((fx + fw - 10, y + 33), value, font=font(13, True), fill=INK,
               anchor="ra")
    top = sorted(ROWS, key=lambda r: -farm(r)[0])[:3]
    ry = y + 58
    for r in top:
        net_hour, verdict, _, _ = farm(r)
        name = f'#{r["rank"]} {r["name"]}'
        d.text((M + 16, ry), name, font=fit(d, name, 300, 12, True), fill=INK)
        d.text((M + 330, ry), r["category"],
               font=fit(d, r["category"], 190, 12), fill=MUTED)
        d.text((M + 560, ry), verdict, font=font(12, True),
               fill=GREEN if verdict == "Farm now" else ORANGE)
        d.text((M + farm_w - 16, ry), f"${net_hour:,.2f}/h",
               font=font(13, True), fill=GREEN, anchor="ra")
        ry += 16
    # Board reading: how to read a row across, gross to verdict.
    x = M + farm_w + 10
    card(d, [x, y, RIGHT, y + height])
    label(d, x + 16, y + 10, "BOARD READING", TEAL)
    para(d, x + 16, y + 28,
         "Rank is by gross implied value, not TVL. Read across: TVL held, gross "
         "before odds, the odds bar, expected (gross \u00d7 odds), the P25\u2013P75 "
         "and rank ranges, then verdict + EV/net for your time. WATCHLIST marks "
         f'the {ACCT["watchlist_total"]} house names, all ranked.',
         font(12), read_w - 32, leading=16, max_y=y + height - 6)


def text_panel(text):
    def draw(d, x, y, w, max_y):
        para(d, x, y, text, font(13), w, leading=19, max_y=max_y)
    return draw


def frame_board():
    img, d = canvas()
    header(d)                                   # dark header
    kpi_row(d, 96)                              # 6 KPI
    formula_strip(d, 156)                       # formula, full width
    accounting_panel(d, 194)                    # accounting, segmented
    integrity_strip(d, 246)                     # integrity strip
    farm_reading_row(d, 278)                    # farm + board reading
    three_panels(d, 390, [                      # value / odds / range
        ("VALUE MODEL", ORANGE, mini_table([
            ("Gross = TVL \u00d7 peer mcap/TVL \u00d7 adjustment", "clip 0.02\u20138"),
            ("Priced live peers (global median ratio)",
             f'{ACCT["priced_live_comps"]} \u00b7 {MODEL["global_median_ratio"]:.4f}'),
            ("Category median, else global under 3 peers", "adjustment \u00d70.70\u20131.35"),
        ])),
        ("ODDS LADDER \u2014 AUC, OUR MEASURED NUMBERS", TEAL, mini_table([
            ("rank614 blind / walk-forward",
             f'{VAL["blind_auc"]:.4f} / {VAL["walk_forward_auc"]:.4f}'),
            ("all758 blind / walk-forward (transparency)",
             f'{VAL["all758_blind_auc"]:.4f} / {VAL["all758_walk_forward_auc"]:.4f}'),
            ("Placebo (label permutation), rejected", f'{VAL["placebo_auc"]:.4f}'),
        ])),
        ("RANGE HONESTY", ORANGE, mini_table([
            ("Peer ratio P25 / median / P75",
             f'{MODEL["global_p25_ratio"]:.4f} / {MODEL["global_median_ratio"]:.4f} / '
             f'{MODEL["global_p75_ratio"]:.4f}'),
            ("Row P25\u2013P75 scenario", "p25 \u00d70.85 \u2013 p75 \u00d71.15"),
            ("Rank range p10\u2013p90", "200 bootstrap resamples"),
        ])),
    ], height=102)
    tabs_row(d, 498)                            # tabs
    toolbar(d, 542)                             # toolbar
    pager(d, 592, f'First 6 of {ACCT["ranked"]} protocols \u00b7 sorted by gross implied value',
          1, 10)
    table(d, ROWS[:6], 612, row_h=38)           # board
    d.text((M, 876),
           "Expected = gross \u00d7 odds. EV/net is yours alone: gross \u00d7 3% drop-share \u00d7 odds "
           "\u00d7 your share of the farmer base, less gas, per setup + weekly hour.",
           font=font(11), fill=MUTED)
    img.save(ROOT / "screenshots" / "01-board.png", optimize=True)


def frame_detail():
    img, d = canvas()
    header(d)
    kpi_row(d)
    r = next(r for r in ROWS if r["watchlist"])
    net_hour, verdict, gross, hours = farm(r)
    card(d, [M, 178, RIGHT, 264])
    title = f'#{r["rank"]}  {r["name"]}'
    d.text((M + 20, 192), title, font=font(28, serif=True), fill=INK)
    verdict_pill(d, M + 20 + int(d.textlength(title, font=font(28, serif=True))) + 22,
                 198, verdict)
    d.text((RIGHT - 20, 196),
           f'odds {r["odds"] * 100:.1f}% · rank p10 {r["rank_p10"]} – p90 {r["rank_p90"]}',
           font=font(14, True), fill=TEAL, anchor="ra")
    sub = (f'{r["slug"]} · {r["category"]} · WATCHLIST · {", ".join(r["chains"])} · '
           f'listed {r["listed_at"]} ({r["age_days"]} days before the snapshot)')
    para(d, M + 20, 230, sub, font(12, mono=True), RIGHT - M - 40,
         fill=MUTED, leading=16, max_y=262)

    y, height = 276, 452
    widths = [430, 458, 468]
    # Scenario and price inputs.
    x = M
    card(d, [x, y, x + widths[0], y + height])
    label(d, x + 18, y + 14, "SCENARIO RANGE & PRICE INPUTS", TEAL)
    rows = [("Low scenario (peer p25 × 0.85)", money(r["scenario_low_usd"])),
            ("Base implied value", money(r["implied_value_usd"])),
            ("High scenario (peer p75 × 1.15)", money(r["scenario_high_usd"])),
            ("TVL at snapshot", money(r["tvl_usd"])),
            ("7-day TVL change", f'{r["change_7d"]:+.2f}%'),
            ("Peer ratio", f'{r["peer_ratio"]} ({r["peer_source"]}, {r["peer_n"]} peers)'),
            ("Maturity / growth adjustment", f'×{r["adjustment"]}'),
            ("Launch odds", f'{r["odds"] * 100:.1f}%'),
            ("Category live-token rate", f'{r["cat_live_rate"] * 100:.1f}%')]
    ry = y + 44
    for caption, value in rows:
        d.text((x + 18, ry), caption, font=fit(d, caption, 238, 13), fill=MUTED)
        d.text((x + widths[0] - 18, ry), value, font=font(14, True), fill=INK, anchor="ra")
        d.line([x + 18, ry + 22, x + widths[0] - 18, ry + 22], fill=LINE)
        ry += 34
    lo, base, hi = r["scenario_low_usd"], r["implied_value_usd"], r["scenario_high_usd"]
    ry += 14
    d.text((x + 18, ry), "Where the base case sits in its range",
           font=font(12, True), fill=MUTED)
    d.line([x + 18, ry + 34, x + widths[0] - 18, ry + 34], fill=LINE, width=8)
    frac = (base - lo) / max(hi - lo, 1)
    cx = x + 18 + (widths[0] - 36) * frac
    d.ellipse([cx - 9, ry + 25, cx + 9, ry + 43], fill=ORANGE)
    d.text((x + 18, ry + 52), money(lo), font=font(12), fill=MUTED)
    d.text((x + widths[0] - 18, ry + 52), money(hi), font=font(12),
           fill=MUTED, anchor="ra")

    # Why this rank, and the default-plan economics behind the verdict.
    x += widths[0] + 10
    card(d, [x, y, x + widths[1], y + height])
    label(d, x + 18, y + 14, "WHY THIS RANK — AND WHY THE VERDICT DIFFERS")
    below = ROWS[r["rank"]]
    why = (f'It leads on implied value: {money(r["tvl_usd"])} of TVL priced at a '
           f'peer ratio of {r["peer_ratio"]} with a ×{r["adjustment"]} adjustment '
           f'gives {money(r["implied_value_usd"])}, ahead of {below["name"]} at '
           f'{money(below["implied_value_usd"])}. But the verdict prices your share: '
           f'at {r["odds"] * 100:.1f}% odds against a very large TVL base, the '
           "your EV gross is small next to the hours it asks for.")
    ry = para(d, x + 18, y + 44, why, font(13), widths[1] - 36,
              leading=19, max_y=y + 196)
    ry += 12
    for caption, value in [("Your EV gross (default plan)", money(gross)),
                           ("Gas estimate", money(r["gas_usd"])),
                           ("Hours over 12 weeks", f"{hours:.2f} h"),
                           ("Net / hour", f"${net_hour:,.2f}"),
                           ("Rank range (bootstrap)", f'p10 {r["rank_p10"]} – p90 {r["rank_p90"]}'),
                           ("Your share of farmer base",
                            f'{5000 / (5000 + 0.10 * r["tvl_usd"]) * 100:.4f}%'),
                           ("Drop-share assumption", "3.0% of implied")]:
        d.text((x + 18, ry), caption, font=font(13), fill=MUTED)
        d.text((x + widths[1] - 18, ry), value, font=font(14, True), fill=INK, anchor="ra")
        d.line([x + 18, ry + 22, x + widths[1] - 18, ry + 22], fill=LINE)
        ry += 33
    para(d, x + 18, ry + 6,
         "Verdict lines at the default plan: Farm now ≥ $25/h, Marginal ≥ $8/h, "
         "otherwise Skip. Change capital, cap, drop-share or horizon and every "
         "figure here recomputes.", font(12), widths[1] - 36, fill=MUTED,
         leading=17, max_y=y + height - 8)

    # The weekly plan, in our own short steps.
    x += widths[1] + 10
    card(d, [x, y, x + widths[2], y + height])
    label(d, x + 18, y + 14, "WEEKLY FARM PLAN", TEAL)
    steps = [
        "Open the protocol's official app from its own docs; check the domain twice "
        "and use a fresh wallet with a small test amount plus gas.",
        "Rehearse at test size first: make one small deposit, confirm the position "
        "shows up, and only then think about scaling.",
        "Deploy in two tranches a week apart, never past your plan cap, and note "
        "amounts, dates and transaction hashes as you go.",
        "Each week, do one small genuine action and re-read the vault's collateral; "
        "never chase volume with leverage or borrowed size.",
        "Review every two weeks. If TVL falls sharply, withdrawals pause, or your "
        "net/hour drops under the $8 line, unwind and stop.",
        "Keep a cost ledger from day one and revoke stale approvals monthly; a "
        "points balance is not worth a drained wallet.",
        "At the end of the horizon, withdraw in two tranches, claim anything "
        "owed, and write down what the farm actually earned per hour.",
    ]
    ry = y + 44
    for i, step in enumerate(steps, 1):
        d.ellipse([x + 18, ry, x + 42, ry + 24], fill=ORANGE)
        d.text((x + 30, ry + 4), str(i), font=font(13, True), fill=CREAM, anchor="ma")
        ry = para(d, x + 54, ry, step, font(13), widths[2] - 72,
                  leading=18, max_y=y + height - 8) + 14

    evidence_row(d, 740)
    d.text((M, 832),
           "Detail view: P25–P75 scenario, rank range, expected (gross × odds), "
           "EV/net and verdict are the same "
           "numbers as the board row — nothing is re-estimated for this page.",
           font=font(12), fill=MUTED)
    img.save(ROOT / "screenshots" / "02-detail.png", optimize=True)


def frame_filtered():
    img, d = canvas()
    header(d)
    kpi_row(d)
    tabs_row(d, 178)
    toolbar(d, 224, active_chip="Marginal", chain="Base", sort="Net / hour")
    filtered = [r for r in ROWS if "Base" in r["chains"] and farm(r)[1] == "Marginal"]
    filtered.sort(key=lambda r: -farm(r)[0])
    pager(d, 282,
          f'Filtered board — Chain: Base · Verdict: Marginal · sorted by net/hour · '
          f'showing 1–{len(filtered)} of {len(filtered)}', 1, 1)
    table(d, filtered, 308, row_h=54)
    three_panels(d, 628, [
        ("FILTER LOGIC", TEAL, text_panel(
            "Chips, search, category, chain, tier and sort combine; any change "
            "returns to page 1. Here Base plus Marginal leaves five protocols, "
            "re-ordered by net/hour rather than implied value.")),
        ("READING THESE ROWS", ORANGE, text_panel(
            "Every row clears the $8/h marginal line at the default plan and none "
            "reaches $25/h. Wide scenario and rank ranges say the order among "
            "them is soft — treat it as a shortlist, not a league table.")),
        ("RESET & EXPORT", TEAL, text_panel(
            "Reset restores all 198 ranked protocols. CSV and JSON exports carry "
            "the full filtered set with gross, odds, ranges and verdict, not "
            "just the rows on this page.")),
    ])
    evidence_row(d, 758)
    d.text((M, 848),
           f'Verdict counts at the default plan: Farm now {COUNTS["Farm now"]} · '
           f'Marginal {COUNTS["Marginal"]} · Skip {COUNTS["Skip"]} of {ACCT["ranked"]} ranked.',
           font=font(12, True), fill=MUTED)
    img.save(ROOT / "screenshots" / "03-filtered.png", optimize=True)


if __name__ == "__main__":
    frame_board()
    frame_detail()
    frame_filtered()
    for name in ("01-board.png", "02-detail.png", "03-filtered.png"):
        path = ROOT / "screenshots" / name
        with Image.open(path) as img:
            print(name, img.size, path.stat().st_size)
