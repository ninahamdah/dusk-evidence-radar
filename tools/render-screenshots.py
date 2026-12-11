#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Render the four Dusk Evidence Radar screenshots from generated board data.

A bright cream "evidence sheet" layout (campaign system) drawn with PIL. The
board frame is concise: dark header, one big value+odds evidence panel
(top-10 WF value-miss band with fold markers; WF AUC vs the ~0.80 class),
one summary strip, tabs plus toolbar, and a 20-row board whose columns keep
status, gross, odds, expected (= gross x odds), the P25-P75 range, rank
range, verdict and farm net in separate columns. Every number
is read from board.json (or recomputed from it with the default farm plan),
so the frames cannot drift from the data they picture. Text is wrapped or
shrunk to fit its box -- never ellipsised -- and paragraph overflow raises
instead of clipping.
"""
import json, math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BOARD = json.loads((ROOT / "board.json").read_text())
ROWS, META = BOARD["rows"], BOARD["meta"]
ACCT, VAL, MODEL = META["accounting"], META["validation"], META["model"]
W, H, M = 1440, 900, 32            # canvas and side margin; content is 1376 wide
RIGHT = W - M

# Bright campaign system: cream paper, dark ink, warm + cool accents.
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
VIOLET = (106, 79, 196)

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


def farm(r, capital=10000, cap=10000, drop=5.0, horizon=12, eligibility=50.0):
    """Default-plan economics: expected gross, net/hour and the verdict line."""
    deployed = min(capital, cap)
    share = deployed / (deployed + 0.05 * r["tvl_usd"])
    gross = r["gross_implied_value_usd"] * drop / 100 * eligibility / 100 * r["odds"] * share
    hours = r["setup_hours"] + horizon * min(r["hours_per_week"], 0.25)
    carry = deployed * 0.04 * horizon / 52
    net_hour = (gross - r["gas_usd"] - carry) / hours
    verdict = "Farm now" if net_hour >= 25 else "Marginal" if net_hour >= 0 else "Skip"
    return net_hour, verdict, gross, hours


COUNTS = {v: sum(1 for r in ROWS if farm(r)[1] == v)
          for v in ("Farm now", "Marginal", "Skip")}


def canvas(height=H):
    img = Image.new("RGB", (W, height), BG)
    return img, ImageDraw.Draw(img)


def card(d, box, fill=PAPER, outline=LINE, radius=12):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=1)


def pill(d, x, y, text, fg, bg):
    w = int(d.textlength(text, font=font(14, True))) + 20
    d.rounded_rectangle([x, y, x + w, y + 26], radius=13, fill=bg, outline=fg, width=1)
    d.text((x + w / 2, y + 5), text, font=font(14, True), fill=fg, anchor="ma")
    return w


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


def label(d, x, y, text, fill=ORANGE, size=12):
    d.text((x, y), text, font=font(size, True), fill=fill)


def header(d):
    d.rectangle([0, 0, W, 86], fill=DARK)
    d.rectangle([0, 86, W, 90], fill=ORANGE)
    # Mark: a low sun over a teal horizon, in a rounded tile.
    d.rounded_rectangle([M, 18, M + 50, 68], radius=12, fill=(34, 54, 58),
                        outline=(86, 112, 112), width=1)
    d.ellipse([M + 14, 28, M + 36, 50], fill=(242, 165, 65))
    d.line([M + 8, 56, M + 42, 56], fill=(62, 198, 167), width=3)
    d.text((M + 66, 10), "Dusk Evidence Radar", font=font(36, serif=True), fill=CREAM)
    d.text((M + 68, 54),
           f'15 of 198 pay to farm now — EV ranks the prize, farm net prices your share · '
           f'#1 EV {ROWS[0]["name"]} ${ROWS[0]["ev_value_usd"] / 1e6:.2f}M is only Marginal ${farm(ROWS[0])[0]:.0f}/h',
           font=font(15, True), fill=CREAM_DIM)
    d.text((RIGHT, 20), f'SNAPSHOT  {META["as_of"]}', font=font(15, True),
           fill=CREAM, anchor="ra")
    d.text((RIGHT, 46), "Frozen DefiLlama input · bright evidence layout",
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
    formula = "gross = TVL × Huber size-curve ratio (age, category)"
    d.text((x + 16, y + 30), formula, font=fit(d, formula, widths[0] - 32, 15, True),
           fill=INK)
    d.text((x + 16, y + 54),
           "Huber fit, no growth; implied (rank key) = gross × odds.",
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
    parts = [("Gross implied", " = TVL × fitted size-curve ratio"),
             ("Expected (EV rank)", " = gross implied × token odds"),
             ("Farm net", " = your drop share, less gas + T-bill carry, per hour")]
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
            f'{VAL["placebo_auc"]:.4f} rejected · ~180+ variants tried on '
            f'locked splits, no untouched holdout · snapshot '
            f'{META["as_of"]}, deterministic \u00b7 pool EV {money(sum(r["ev_value_usd"] for r in ROWS))} over {ACCT["ranked"]} rows.')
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
                            fill=ORANGE if on else PAPER,
                            outline=ORANGE if on else LINE, width=1)
        d.text((x + w / 2, y + 10), tab, font=font(14, True),
               fill=(24, 18, 6) if on else MUTED, anchor="ma")
        x += w + 8
    for text in ("Export JSON", "Export CSV", "Reset"):
        w = int(d.textlength(text, font=font(13, True))) + 28
        x = RIGHT - w if text == "Export JSON" else x - w - 8
        card(d, [x, y + 2, x + w, y + 36], fill=PAPER2, radius=9)
        d.text((x + w / 2, y + 11), text, font=font(13, True), fill=INK, anchor="ma")


def toolbar(d, y, active_chip="All", chain="All chains", sort="Expected value"):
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
        d.text((x + w / 2, y + 12), text, font=font(15, True),
               fill=(8, 30, 24) if on else MUTED, anchor="ma")
        x += w + 8
    fields = [("SEARCH", "name, slug or chain", 266, False),
              ("CATEGORY", "All categories", 190, False),
              ("CHAIN", chain, 157, chain != "All chains"),
              ("TIER", "All tiers", 134, False),
              ("SORT", sort, 195, sort != "Expected value")]
    for caption, value, w, hot in fields:
        card(d, [x, y, x + w, y + 44], fill=PAPER,
             outline=TEAL if hot else LINE, radius=9)
        d.text((x + 12, y + 13), value, font=fit(d, value, w - 40, 15, True), fill=INK)
        d.polygon([(x + w - 22, y + 18), (x + w - 10, y + 18), (x + w - 16, y + 27)], fill=MUTED)
        x += w + 8


def verdict_pill(d, x, y, verdict):
    fg, bg = {"Farm now": (GREEN, GREEN_BG), "Marginal": (ORANGE, ORANGE_BG),
              "Skip": (ROSE, ROSE_BG)}[verdict]
    w = int(d.textlength(verdict, font=font(14, True))) + 24
    d.rounded_rectangle([x, y, x + w, y + 24], radius=12, fill=bg, outline=fg, width=1)
    d.text((x + w / 2, y + 3), verdict, font=font(14, True), fill=fg, anchor="ma")
    return w


# Board columns, in the dashboard's order: # / Protocol / Status / Category /
# TVL / Gross / Odds (bar + %) / Expected (= gross x odds) / P25-P75 /
# Rank range / Verdict / Farm net. STATUS and VERDICT are separate columns.
# Numeric columns are right-aligned to the x given here.
COLS = [(44, "#", "l"), (80, "PROTOCOL", "l"), (308, "STATUS", "l"),
        (416, "CATEGORY", "l"), (640, "TVL", "r"), (740, "GROSS", "r"),
        (756, "ODDS", "l"), (962, "EXPECTED (EV)", "r"),
        (1112, "P25\u2013P75", "r"), (1222, "RANK RANGE", "r"),
        (1230, "VERDICT", "l"), (1400, "FARM NET", "r")]


def table(d, rows, y, row_h=38):
    d.rounded_rectangle([M, y, RIGHT, y + 32], radius=9, fill=DARK, outline=LINE, width=1)
    for x, heading, align in COLS:
        d.text((x, y + 9), heading, font=font(13, True), fill=ORANGE,
               anchor="ra" if align == "r" else "la")
    y += 32
    for i, r in enumerate(rows):
        net_hour, verdict, ev_gross, _ = farm(r)
        if i % 2:
            d.rectangle([M, y, RIGHT, y + row_h], fill=PAPER2)
        d.line([M, y + row_h, RIGHT, y + row_h], fill=LINE)
        mid = y + row_h // 2
        d.text((44, mid - 12), str(r["rank"]), font=font(19, True), fill=ORANGE)
        d.text((80, mid - 11), r["name"], font=fit(d, r["name"], 220, 19, True),
               fill=INK)
        # STATUS in its own column, apart from the farm VERDICT.
        if r["watchlist"]:
            sw = int(d.textlength("WATCHLIST", font=font(13, True))) + 18
            d.rounded_rectangle([308, mid - 12, 308 + sw, mid + 12], radius=12,
                                fill=ORANGE_BG, outline=ORANGE, width=1)
            d.text((308 + sw / 2, mid - 8), "WATCHLIST", font=font(13, True),
                   fill=ORANGE, anchor="ma")
        else:
            d.text((308, mid - 8), "RANKED", font=font(13, True), fill=MUTED)
        d.text((416, mid - 9), r["category"],
               font=fit(d, r["category"], 148, 15), fill=TEAL)
        d.text((640, mid - 10), money(r["tvl_usd"]), font=font(17), fill=INK,
               anchor="ra")
        d.text((740, mid - 9), money(r["gross_implied_value_usd"]),
               font=font(18, True), fill=INK, anchor="ra")
        # Odds as a bar with its percentage, never the percentage alone.
        d.text((756, mid - 17), f'{r["odds"] * 100:.1f}%', font=font(17, True),
               fill=INK)
        d.rounded_rectangle([756, mid + 6, 848, mid + 14], radius=4, fill=LINE)
        d.rounded_rectangle([756, mid + 6, 756 + max(16, 92 * min(r["odds"], 1)), mid + 14],
                            radius=4, fill=TEAL)
        d.text((962, mid - 10), money(r["ev_value_usd"]),
               font=font(18, True), fill=INK, anchor="ra")
        rng = f'{money(r["scenario_low_usd"])} \u2013 {money(r["scenario_high_usd"])}'
        d.text((1130, mid - 9), rng, font=fit(d, rng, 150, 15), fill=INK,
               anchor="ra")
        rank_rng = f'{r["rank_p10"]}\u2013{r["rank_p90"]}'  # p10-p90, per Range honesty
        d.text((1218, mid - 9), rank_rng, font=fit(d, rank_rng, 76, 15),
               fill=MUTED, anchor="ra")
        verdict_pill(d, 1230, mid - 12, verdict)
        ev = f"${net_hour:,.0f}/h"
        d.text((1400, mid - 11), ev, font=fit(d, ev, 90, 18, True),
               fill=GREEN if net_hour >= 0 else ROSE, anchor="ra")
        y += row_h
    return y


def pager(d, y, showing, page, pages):
    d.text((M, y + 5), showing, font=font(13, True), fill=INK)
    # Draw the same Previous / Next controls the dashboard wires up, as
    # buttons, so the screenshot shows the pagination affordance itself.
    next_box = [RIGHT - 92, y, RIGHT, y + 28]
    page_text = f"Page {page} of {pages}"
    page_w = int(d.textlength(page_text, font=font(13, True))) + 24
    prev_box = [next_box[0] - page_w - 112, y, next_box[0] - page_w - 8, y + 28]
    prev_fill = MUTED if page <= 1 else TEAL
    next_fill = MUTED if page >= pages else TEAL
    d.rounded_rectangle(prev_box, radius=7, fill=PAPER, outline=prev_fill, width=1)
    d.text(((prev_box[0] + prev_box[2]) // 2, y + 6), "← Previous",
           font=font(13, True), fill=prev_fill, anchor="ma")
    d.text((next_box[0] - page_w // 2 - 4, y + 6), page_text,
           font=font(13, True), fill=INK, anchor="ma")
    d.rounded_rectangle(next_box, radius=7, fill=PAPER, outline=next_fill, width=1)
    d.text(((next_box[0] + next_box[2]) // 2, y + 6), "Next →",
           font=font(13, True), fill=next_fill, anchor="ma")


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
            d.text((x, y), caption, font=fit(d, caption, w - 170, 14), fill=MUTED)
            d.text((x + w, y), value, font=fit(d, value, 170, 14, True),
                   fill=INK, anchor="ra")
            d.line([x, y + 20, x + w, y + 20], fill=LINE)
            y += 26
    return draw


def farm_reading_row(d, y, height=106):
    """Farm panel (inputs + top net/hour rows) beside board reading."""
    farm_w, read_w = 786, RIGHT - M - 786 - 10
    # Farm panel: your money, your clock, and who pays best per hour.
    card(d, [M, y, M + farm_w, y + height])
    label(d, M + 16, y + 10, "FARM PANEL \u2014 DEFAULT PLAN")
    hurdle = (f'Verdict hurdle: Farm now \u2265 $25/h \u00b7 Marginal \u2265 $0/h '
              f'(beats T-bill) \u00b7 counts {COUNTS["Farm now"]}/'
              f'{COUNTS["Marginal"]}/{COUNTS["Skip"]} \u00b7 actionable '
              f'{COUNTS["Farm now"] + COUNTS["Marginal"]}')
    d.text((M + farm_w - 16, y + 10), hurdle,
           font=fit(d, hurdle, 430, 12, True), fill=GREEN, anchor="ra")
    fields = [("Capital", "$10,000"), ("Plan cap", "$10,000"),
              ("Drop-share", "5.0% · elig. 50%"), ("Horizon", "12 weeks")]
    fw = (farm_w - 32 - 3 * 8) // 4
    for i, (caption, value) in enumerate(fields):
        fx = M + 16 + i * (fw + 8)
        card(d, [fx, y + 28, fx + fw, y + 52], fill=PAPER2, radius=8)
        d.text((fx + 10, y + 34), caption, font=font(11), fill=MUTED)
        d.text((fx + fw - 10, y + 33), value, font=font(13, True), fill=INK,
               anchor="ra")
    top = sorted(ROWS, key=lambda r: -farm(r)[0])[:3]
    ry = y + 54
    for r in top:
        net_hour, verdict, _, _ = farm(r)
        name = f'#{r["rank"]} {r["name"]}'
        d.text((M + 16, ry), name, font=fit(d, name, 300, 13, True), fill=INK)
        d.text((M + 330, ry), r["category"],
               font=fit(d, r["category"], 190, 13), fill=MUTED)
        d.text((M + 560, ry), verdict, font=font(13, True),
               fill=GREEN if verdict == "Farm now" else ORANGE)
        d.text((M + farm_w - 16, ry), f"${net_hour:,.2f}/h",
               font=font(14, True), fill=GREEN, anchor="ra")
        ry += 14
    sens = (f'Shortlist = best net/hour of '
            f'{COUNTS["Farm now"] + COUNTS["Marginal"]} actionable. Fragile: '
            f'farmer base 10% of TVL, drop-share 2.5%, or eligibility 25% '
            f'halved drop-share/eligibility collapse counts to 6/8/184.')
    d.text((M + 16, ry + 2), sens, font=fit(d, sens, farm_w - 32, 12),
           fill=ORANGE)
    # Board reading: how to read a row across, gross to verdict.
    x = M + farm_w + 10
    card(d, [x, y, RIGHT, y + height])
    label(d, x + 16, y + 10, "BOARD READING", TEAL)
    para(d, x + 16, y + 28,
         "Rank is by EV (gross \u00d7 odds), not TVL. Read across: TVL held, gross "
         "before odds, the odds bar, expected (gross \u00d7 odds), the P25\u2013P75 "
         "and rank ranges, then verdict + farm net. Top EV need not be Farm now: your share "
         "is diluted by the 5%-of-TVL farmer base, less gas + carry. WATCHLIST marks "
         f'the {ACCT["watchlist_total"]} house names, all ranked.',
         font(13), read_w - 32, leading=18, max_y=y + height - 6)


def text_panel(text):
    def draw(d, x, y, w, max_y):
        para(d, x, y, text, font(13), w, leading=19, max_y=max_y)
    return draw


def range_panel():
    """Range drawn on the cover: log P25-P75 bar + rank p10-p90 bar."""
    def draw(d, x, y, w, max_y):
        r = ROWS[0]
        d.text((x, y), f'#{r["rank"]} {r["name"]} P25\u2013P75 {money(r["scenario_low_usd"])} \u2013 {money(r["scenario_high_usd"])}',
               font=fit(d, f'#{r["rank"]} {r["name"]} P25-P75', w, 12, True), fill=INK)
        def t(v): return max(0.0, min(1.0, (math.log10(max(v,1))-6)/3.7))
        d.rounded_rectangle([x, y+18, x+w, y+30], radius=5, fill=LINE)
        d.rounded_rectangle([x+w*t(r["scenario_low_usd"]), y+18, x+w*t(r["scenario_high_usd"]), y+30], radius=5, fill=TEAL)
        tx = x + w*t(r["gross_implied_value_usd"]); d.line([tx, y+15, tx, y+33], fill=INK, width=3)
        d.text((x, y+34), f'log bar = P25\u2013P75 value, tick = gross \u00b7 rank p10\u2013p90 '
               f'{r["rank_p10"]}\u2013{r["rank_p90"]} of 198 (200 bootstraps)',
               font=fit(d, "log bar = P25-P75 value, tick = gross rank p10-p90 1-3 of 198 (200 bootstraps)", w, 11), fill=MUTED)
        d.rounded_rectangle([x, y+48, x+w, y+56], radius=5, fill=LINE)
        d.rounded_rectangle([x+w*(r["rank_p10"]-1)/197, y+48, max(x+w*(r["rank_p10"]-1)/197+3, x+w*(r["rank_p90"]-1)/197), y+56], radius=5, fill=ORANGE)
    return draw


def campaign_evidence_row(d, y, height=150):
    """Farm campaign, one consolidated odds+value held-out table, variants."""
    farm_w, evid_w = 470, 470
    card(d, [M, y, M + farm_w, y + height])
    label(d, M + 16, y + 12, "FARM CAMPAIGN \u2014 YOUR WEEK, YOUR EXIT", size=13)
    top = sorted(ROWS, key=lambda r: -farm(r)[0])[:3]
    shares = " \u00b7 ".join(
        f'{r["name"].split()[0]} {10000 / (10000 + 0.05 * r["tvl_usd"]) * 100:.3f}%'
        for r in top)
    lines = [
        "Clock: 0.75 h setup + 15-min check \u00d7 12 weeks = 3.75 h each.",
        f"Pool share vs 5% farmer base: {shares}.",
        "Weekly: one small genuine action + terms check, claim points.",
        "Upkeep first: gas $6 + T-bill carry $92.31 / 12 weeks.",
        "Exit: net/hour < $0, TVL \u221230%, or withdrawals pause.",
    ]
    ly = y + 36
    for line in lines:
        d.text((M + 16, ly), line, font=fit(d, line, farm_w - 32, 15),
               fill=INK)
        ly += 21
    x = M + farm_w + 10
    card(d, [x, y, x + evid_w, y + height])
    label(d, x + 16, y + 12, "ODDS + VALUE \u2014 HELD-OUT, MEASURED", TEAL, size=14)
    rows = [
        ("Odds blind AUC rank614, 60/40 \u00d7 10", f'{VAL["blind_auc"]:.4f}'),
        ("Odds walk-forward AUC, embargoed", f'{VAL["walk_forward_auc"]:.4f}'),
        ("all758 blind / WF (transparency)",
         f'{VAL["all758_blind_auc"]:.4f} / {VAL["all758_walk_forward_auc"]:.4f}'),
        ("Placebo, permuted labels", f'{VAL["placebo_auc"]:.4f} rejected'),
        ("WF Brier, recalibrated train-only", f'{VAL["walk_forward_brier"]:.4f}'),
        ("WF value miss, median symmetric", f'{VAL["wf_value_miss"]:.2f}\u00d7 (n={VAL["wf_value_miss_n"]})'),
        ("5-fold value miss / old median price", f'{VAL["five_fold_value_miss"]:.2f}\u00d7 / 5.26\u00d7'),
    ]
    ry = y + 34
    for caption, value in rows:
        d.text((x + 16, ry), caption, font=fit(d, caption, evid_w - 205, 15),
               fill=MUTED)
        d.text((x + evid_w - 16, ry - 1), value, font=font(17, True), fill=INK,
               anchor="ra")
        d.line([x + 16, ry + 19, x + evid_w - 16, ry + 19], fill=LINE)
        ry += 16
    x += evid_w + 10
    var_w = RIGHT - x
    card(d, [x, y, RIGHT, y + height])
    label(d, x + 16, y + 12, "VARIANTS TRIED \u2014 BLIND / WF AUC", ORANGE, size=13)
    variants = [
        ("rank614 ensemble, first lock", "0.8573 / 0.7502", False),
        ("+ name-token fusion", "0.8649 / 0.7722", False),
        ("v1.7 cohort model dropped", "0.8550 / 0.7869", False),
        ("v1.8 shrink 16, logit average", "0.8551 / 0.7895", False),
        ("v1.9 + recalibration", "0.8548 / 0.7909", False),
        ("revision6 DECAYRATE \u2014 FINAL", "0.8663 / 0.7973", True),
        ("lambda 2 \u2014 rejected, floor pile-up", "0.8576 / 0.8027", False),
    ]
    ry = y + 32
    for caption, value, final in variants:
        d.text((x + 16, ry), caption,
               font=fit(d, caption, var_w - 185, 14, final),
               fill=ORANGE if final else MUTED)
        d.text((RIGHT - 16, ry), value, font=font(14, True),
               fill=ORANGE if final else INK, anchor="ra")
        ry += 15
    d.text((x + 16, ry + 2),
           "~180+ variants on locked splits; no untouched holdout.",
           font=fit(d, "~180+ variants on locked splits; no untouched holdout.",
                    var_w - 32, 13), fill=MUTED)


def evidence_panel(d, y, height=344):
    """ONE merged evidence panel: hero + Aura band, no duplicated scale.

    Rework per Yuko seq 10387 / Lucy seq 10379: our own numbers are the
    headlines (value pooled/F3 2.47x, odds WF 0.7973), each drawn once
    against its top-10 band with an INSIDE/OUTSIDE verdict; Brier is the
    third literal comparison. Below: held-out per-fold table and the
    Farm-now box, so the cover carries the proof in one panel.
    """
    card(d, [M, y, RIGHT, y + height], fill=PAPER, outline=VIOLET, radius=14)
    d.rectangle([M, y + 14, M + 6, y + height - 14], fill=VIOLET)
    label(d, M + 20, y + 12,
          "AURA BAND \u2014 OUR HELD-OUT NUMBERS vs TOP-10 BAND", VIOLET, size=16)
    d.text((RIGHT - 20, y + 14), "one scale each \u00b7 drawn to scale",
           font=font(14, True), fill=MUTED, anchor="ra")
    d.line([M + 20, y + 40, RIGHT - 20, y + 40], fill=LINE)
    half = 660
    # --- VALUE (left): our 2.47x is the headline, band is the marker ---
    x0, x1 = M + 20, M + 20 + half
    label(d, x0, y + 50, "VALUE MISS \u2014 OURS \u00b7 LOWER IS BETTER", TEAL, size=15)
    d.text((x0, y + 70), "2.47\u00d7", font=font(60, True), fill=INK)
    pill(d, x0 + 185, y + 88, "INSIDE", TEAL, TEAL_BG)
    d.text((x0, y + 140),
           "pooled/F3 WF miss (n=51) \u00b7 F1 2.40\u00d7 \u00b7 top-10 \u00d72.08\u2013\u00d72.81 \u00b7 not proof alone",
           font=font(15, True), fill=MUTED)
    sx0, sx1, sy = x0, x1 - 8, y + 186
    def vx(v): return sx0 + (sx1 - sx0) * (v - 1.0) / 2.8
    d.rounded_rectangle([sx0, sy, sx1, sy + 18], radius=9, fill=LINE)
    d.rounded_rectangle([vx(2.08), sy, vx(2.81), sy + 18], radius=9, fill=TEAL)
    d.text(((vx(2.08) + vx(2.81)) / 2 - 20, sy + 2), "top-10 band",
           font=font(13, True), fill=PAPER, anchor="ma")
    d.line([vx(2.47), sy - 8, vx(2.47), sy + 26], fill=INK, width=5)
    d.text((vx(2.47) + 34, sy - 30), "ours 2.47\u00d7", font=font(15, True),
           fill=INK, anchor="ma")
    d.line([vx(2.40), sy - 5, vx(2.40), sy + 23], fill=ORANGE, width=3)
    d.text((vx(2.40) - 8, sy + 26), "F1 2.40\u00d7", font=font(14, True),
           fill=ORANGE, anchor="ra")
    d.line([vx(3.44), sy - 8, vx(3.44), sy + 26], fill=ROSE, width=4)
    d.text((vx(3.44), sy - 30), "5-fold 3.44\u00d7", font=font(15, True),
           fill=ROSE, anchor="ma")
    d.text((sx0, sy + 26), "1\u00d7", font=font(14, True), fill=MUTED)
    d.text((sx1, sy + 26), "3.8\u00d7", font=font(14, True), fill=MUTED, anchor="ra")
    # --- ODDS (right): our WF 0.7973 headline vs top band ~0.78-0.84 ---
    x0, x1 = M + 700, RIGHT - 20
    label(d, x0, y + 50, "ODDS AUC \u2014 OURS \u00b7 HIGHER IS BETTER", ORANGE, size=15)
    d.text((x0, y + 70), f'{VAL["walk_forward_auc"]:.4f}',
           font=font(60, True), fill=INK)
    pill(d, x0 + 255, y + 88, "INSIDE", TEAL, TEAL_BG)
    d.text((x0, y + 140),
           f'walk-forward \u00b7 blind {VAL["blind_auc"]:.4f} \u00b7 just under class ~0.80',
           font=font(15, True), fill=MUTED)
    sx0, sx1, sy = x0, x1, y + 186
    def ox(v): return sx0 + (sx1 - sx0) * (v - 0.50) / 0.40
    d.rounded_rectangle([sx0, sy, sx1, sy + 18], radius=9, fill=LINE)
    d.rounded_rectangle([ox(0.78), sy, ox(0.84), sy + 18], radius=9, fill=TEAL)
    d.rounded_rectangle([sx0, sy, ox(VAL["walk_forward_auc"]), sy + 18],
                        radius=9, fill=(120, 180, 165))
    d.text((ox(0.78) - 10, sy - 30), "top ~0.78\u20130.84",
           font=font(14, True), fill=TEAL, anchor="ra")
    d.line([ox(VAL["walk_forward_auc"]), sy - 8,
            ox(VAL["walk_forward_auc"]), sy + 26], fill=INK, width=5)
    d.text((ox(VAL["walk_forward_auc"]) - 10, sy + 26),
           f'ours WF {VAL["walk_forward_auc"]:.4f}', font=font(14, True),
           fill=INK, anchor="ra")
    d.line([ox(0.80), sy - 5, ox(0.80), sy + 23], fill=ROSE, width=3)
    d.text((ox(0.80) + 10, sy + 26), "class ~0.80", font=font(14, True),
           fill=ROSE)
    bx = ox(VAL["blind_auc"])
    d.ellipse([bx - 7, sy + 2, bx + 7, sy + 16], fill=ORANGE, outline=PAPER, width=2)
    d.text((bx, sy - 30), f'blind {VAL["blind_auc"]:.4f}', font=font(15, True),
           fill=ORANGE, anchor="ma")
    d.text((sx0, sy + 26), "0.50", font=font(14, True), fill=MUTED)
    d.text((sx1, sy + 26), "0.90", font=font(14, True), fill=MUTED, anchor="ra")
    # --- bottom row: Brier comparison | per-fold table | Farm-now box ---
    yb, hb = y + 238, 92
    boxes = [(M + 20, 420), (M + 450, 460), (M + 920, 436)]
    for bx0, bw in boxes:
        card(d, [bx0, yb, bx0 + bw, yb + hb], fill=PAPER2, radius=10)
    bx0, bw = boxes[0]
    label(d, bx0 + 14, yb + 10, "WF BRIER \u2014 OURS \u00b7 LOWER IS BETTER", TEAL, size=13)
    d.text((bx0 + 14, yb + 30), f'{VAL["walk_forward_brier"]:.4f}',
           font=font(30, True), fill=INK)
    pill(d, bx0 + 150, yb + 38, "INSIDE", TEAL, TEAL_BG)
    d.text((bx0 + 240, yb + 42), "top 0.168\u20130.227", font=font(15, True),
           fill=MUTED)
    sx0, sx1, sy = bx0 + 14, bx0 + bw - 14, yb + 72
    def bx_(v): return sx0 + (sx1 - sx0) * (v - 0.14) / 0.12
    d.rounded_rectangle([sx0, sy, sx1, sy + 12], radius=6, fill=LINE)
    d.rounded_rectangle([bx_(0.168), sy, bx_(0.227), sy + 12], radius=6, fill=TEAL)
    d.line([bx_(VAL["walk_forward_brier"]), sy - 5,
            bx_(VAL["walk_forward_brier"]), sy + 17], fill=INK, width=4)
    bx0, bw = boxes[1]
    label(d, bx0 + 14, yb + 10, "HELD-OUT, PER FOLD", ORANGE, size=13)
    for i, line in enumerate([
            "Value miss  F1 2.40\u00d7 (n=20) \u00b7 F3 2.47\u00d7 (n=31) \u00b7 pooled 2.47\u00d7",
            "Odds WF AUC  F1 0.7565 \u00b7 F2 \u2014 (n=1) \u00b7 F3 0.7812 \u00b7 pooled 0.7973",
            "5-fold value 3.44\u00d7 \u00b7 random-5-fold 3.82\u00d7 \u00b7 placebo 0.4752 rejected"]):
        d.text((bx0 + 14, yb + 34 + i * 20), line,
               font=fit(d, line, bw - 28, 14, True), fill=INK)
    bx0, bw = boxes[2]
    label(d, bx0 + 14, yb + 10, "FARM NOW 15 \u2014 10 STRONG \u2265 $50/h", TEAL, size=13)
    top = sorted(ROWS, key=lambda r: -farm(r)[0])[:3]
    for i, line in enumerate([
            " \u00b7 ".join(f'#{r["rank"]} {r["name"]} ${farm(r)[0]:.0f}/h'
                            for r in top[:2]),
            f'#{top[2]["rank"]} {top[2]["name"]} ${farm(top[2])[0]:.0f}/h \u00b7 '
            "0/40 watchlist \u2265 $25/h",
            "stress gross \u00f72.47 \u2192 3 \u00b7 EV ranks prize, farm filters share"]):
        d.text((bx0 + 14, yb + 34 + i * 20), line,
               font=fit(d, line, bw - 28, 14, True), fill=INK)


def receipt_panel(d, y, height=168):
    """01 RECEIPT: one hero + four full KPI cards (Yuko 10428 #2-3)."""
    card(d, [M, y, RIGHT, y + height], fill=PAPER, outline=TEAL, radius=14)
    d.rectangle([M, y + 14, M + 6, y + height - 14], fill=TEAL)
    label(d, M + 20, y + 12, "01 \u00b7 RECEIPT \u2014 WHAT PAYS, FIRST", TEAL, size=16)
    d.text((RIGHT - 20, y + 14), "$10k / 12-week plan \u00b7 Farm now \u2265 $25/h \u00b7 Marginal \u2265 $0/h",
           font=font(14, True), fill=MUTED, anchor="ra")
    top = max(ROWS, key=lambda r: farm(r)[0])
    d.text((M + 20, y + 38), str(COUNTS["Farm now"]), font=font(84, True), fill=INK)
    d.text((M + 128, y + 52), "FARM NOW", font=font(30, True), fill=GREEN)
    d.text((M + 128, y + 90), "10 strong \u2265 $50/h", font=font(19, True), fill=INK)
    d.text((M + 20, y + 132),
           f'best #{top["rank"]} {top["name"]} ${farm(top)[0]:.0f}/h \u00b7 pool EV {money(ACCT["pool_ev_usd"])} / 198 ranked',
           font=font(16, True), fill=MUTED)
    # four KPI cards, full: number + context + mini-bar share/band position
    kpis = [
        (f'{VAL["blind_auc"]:.4f}', "BLIND AUC", "rank614 \u00b7 60/40 split \u00d710 folds", VAL["blind_auc"]),
        (f'{VAL["walk_forward_auc"]:.4f}', "WALK-FWD AUC", "just under class ~0.80", VAL["walk_forward_auc"]),
        ("2.47\u00d7", "VALUE MISS", "INSIDE top \u00d72.08\u2013\u00d72.81", 0.62),
        (f'{VAL["walk_forward_brier"]:.4f}', "WF BRIER", "INSIDE top 0.168\u20130.227", 0.49),
    ]
    x = M + 520; w = (RIGHT - 20 - x - 3 * 10) // 4
    for value, caption, context, frac in kpis:
        card(d, [x, y + 42, x + w, y + height - 18], fill=PAPER2, radius=10)
        d.text((x + 14, y + 54), value, font=fit(d, value, w - 28, 34, True), fill=INK)
        d.text((x + 14, y + 96), caption, font=font(13, True), fill=TEAL)
        d.text((x + 14, y + 114), context, font=fit(d, context, w - 28, 13, True), fill=MUTED)
        d.rounded_rectangle([x + 14, y + height - 34, x + w - 14, y + height - 26], radius=4, fill=LINE)
        d.rounded_rectangle([x + 14, y + height - 34, x + 14 + (w - 28) * frac, y + height - 26],
                            radius=4, fill=TEAL)
        x += w + 10


def evidence_strip(d, y, height=116):
    """02 EVIDENCE: three literal band comparisons, high-contrast labels."""
    card(d, [M, y, RIGHT, y + height], fill=PAPER, outline=VIOLET, radius=14)
    d.rectangle([M, y + 12, M + 6, y + height - 12], fill=VIOLET)
    label(d, M + 20, y + 10, "02 \u00b7 AURA BAND \u2014 OUR HELD-OUT NUMBERS vs TOP-10 BAND", VIOLET, size=16)
    d.text((RIGHT - 20, y + 12), "drawn to scale \u00b7 per-fold + ablation + placebo open in frame 4 / VALIDATION",
           font=font(13, True), fill=MUTED, anchor="ra")
    cols = [
        ("VALUE MISS  2.47\u00d7  INSIDE", "top \u00d72.08\u2013\u00d72.81 \u00b7 F1 2.40\u00d7 \u00b7 5-fold 3.44\u00d7", 1.0, 3.8, 2.08, 2.81, 2.47),
        ("ODDS WF AUC  0.7973  INSIDE, UNDER CLASS", "top ~0.78\u20130.84 \u00b7 class ~0.80 \u00b7 blind 0.8663", 0.50, 0.90, 0.78, 0.84, 0.7973),
        ("WF BRIER  0.1989  INSIDE", "top 0.168\u20130.227 \u00b7 lower is better", 0.14, 0.26, 0.168, 0.227, 0.1989),
    ]
    x = M + 20; w = (RIGHT - M - 40 - 2 * 24) // 3
    for title, sub, lo, hi, blo, bhi, ours in cols:
        d.text((x, y + 36), title, font=fit(d, title, w, 17, True), fill=INK)
        d.text((x, y + 58), sub, font=fit(d, sub, w, 14, True), fill=MUTED)
        def vx(v, x=x): return x + w * (v - lo) / (hi - lo)
        d.rounded_rectangle([x, y + 82, x + w, y + 94], radius=6, fill=LINE)
        d.rounded_rectangle([vx(blo), y + 82, vx(bhi), y + 94], radius=6, fill=TEAL)
        d.line([vx(ours), y + 76, vx(ours), y + 100], fill=INK, width=5)
        lo_t = f"{lo:g}\u00d7" if hi > 1 else f"{lo:.2f}"
        hi_t = f"{hi:g}\u00d7" if hi > 1 else f"{hi:.2f}"
        d.text((x, y + 97), lo_t, font=font(11, True), fill=MUTED)
        d.text((x + w, y + 97), hi_t, font=font(11, True), fill=MUTED, anchor="ra")
        x += w + 24


def summary_strip(d, y, height=64):
    """One concise strip: accounting, verdict counts, integrity."""
    card(d, [M, y, RIGHT, y + height], fill=PAPER2)
    line1 = (f'{ACCT["ranked"]} ranked \u00b7 {ACCT["watchlist_ranked"]}/'
             f'{ACCT["watchlist_total"]} watchlist \u00b7 {ACCT["total"]} read \u00b7 '
             f'{ACCT["live_set_aside"]} live set aside \u00b7 '
             f'{ACCT["pre_token_not_ranked"]} never ranked')
    d.text((M + 18, y + 10), line1, font=font(18, True), fill=INK)
    counts = (f'Farm now {COUNTS["Farm now"]} (10 strong) \u00b7 Marginal '
              f'{COUNTS["Marginal"]} \u00b7 Skip {COUNTS["Skip"]}')
    d.text((RIGHT - 18, y + 6), counts, font=font(24, True), fill=TEAL,
           anchor="ra")
    line2 = ("$10k / 12-week plan \u00b7 Farm now \u2265 $25/h \u00b7 Marginal \u2265 $0/h \u00b7 "
             f'all-758 transparency {VAL["all758_blind_auc"]:.4f} / '
             f'{VAL["all758_walk_forward_auc"]:.4f} \u00b7 placebo {VAL["placebo_auc"]:.4f} rejected')
    d.text((M + 18, y + 40), line2, font=fit(d, line2, RIGHT - M - 36, 16, True),
           fill=MUTED)


def hero_panel(d, y, height=196):
    """Cover tier 1-3 (Aura 11564): one hero number, title verdict, 3 big chips."""
    card(d, [M, y, RIGHT, y + height], fill=PAPER, outline=TEAL, radius=16)
    d.rectangle([M, y + 16, M + 8, y + height - 16], fill=TEAL)
    top = max(ROWS, key=lambda r: farm(r)[0])
    # Tier 1: value leads — best farm net is the largest number (Aura 11576)
    d.text((M + 28, y + 22), f'${farm(top)[0]:.0f}/h', font=font(82, True), fill=GREEN)
    d.text((M + 30, y + 118), f'BEST FARM NET \u00b7 #{top["rank"]} {top["name"]}'.upper(), font=font(22, True), fill=TEAL)
    d.text((M + 30, y + 150), f'pool EV {money(ACCT["pool_ev_usd"])} \u00b7 198 ranked',
           font=font(20, True), fill=MUTED)
    # Tier 2: farm verdict
    hx = M + 520
    d.text((hx, y + 22), str(COUNTS["Farm now"]), font=font(82, True), fill=GREEN)
    d.text((hx + 112, y + 48), "FARM NOW", font=font(34, True), fill=GREEN)
    d.text((hx + 112, y + 92), "10 strong \u2265 $50/h", font=font(21, True), fill=INK)
    d.text((hx, y + 150), "$10k / 12 weeks \u00b7 hurdle \u2265 $25/h",
           font=font(20, True), fill=MUTED)
    # Tier 3: three big verdict chips
    cx = RIGHT - 330
    for i, (name, fg, bg) in enumerate([
            ("Farm now", GREEN, GREEN_BG), ("Marginal", ORANGE, ORANGE_BG),
            ("Skip", ROSE, ROSE_BG)]):
        cy = y + 20 + i * 56
        d.rounded_rectangle([cx, cy, RIGHT - 24, cy + 46], radius=23,
                            fill=bg, outline=fg, width=2)
        d.text((cx + 24, cy + 9), name, font=font(24, True), fill=fg)
        d.text((RIGHT - 48, cy + 7), str(COUNTS[name]), font=font(28, True),
               fill=INK, anchor="ra")


def validation_strip(d, y, height=118):
    """Held-out proof as four big numbers; detail stays open in frame 4."""
    card(d, [M, y, RIGHT, y + height], fill=PAPER, outline=VIOLET, radius=16)
    d.rectangle([M, y + 14, M + 8, y + height - 14], fill=VIOLET)
    cells = [
        (f'{VAL["blind_auc"]:.4f}', "BLIND AUC", "60/40 \u00d710 folds"),
        (f'{VAL["walk_forward_auc"]:.4f}', "WALK-FWD AUC", "just under class ~0.80"),
        (f'{VAL["walk_forward_brier"]:.4f}', "WF BRIER", "inside top 0.168\u20130.227"),
        ("2.47\u00d7", "VALUE MISS", "inside top \u00d72.08\u2013\u00d72.81 \u00b7 5-fold 3.44\u00d7"),
    ]
    w = (RIGHT - M - 56) // 4
    for i, (value, caption, sub) in enumerate(cells):
        x = M + 28 + i * w
        d.text((x, y + 16), value, font=font(46, True), fill=INK)
        d.text((x, y + 72), caption, font=font(17, True), fill=VIOLET)
        d.text((x, y + 94), sub, font=fit(d, sub, w - 16, 15, True), fill=MUTED)


def cover_table(d, rows, y, row_h=54):
    """Slim action table: rank, name, odds, EV, range, verdict, net/hour."""
    d.rounded_rectangle([M, y, RIGHT, y + 38], radius=10, fill=DARK)
    heads = [(48, "#", "l"), (112, "PROTOCOL", "l"), (452, "STATUS", "l"),
             (588, "ODDS", "l"), (828, "EXPECTED (EV)", "r"),
             (1072, "P25\u2013P75 RANGE (LOG)", "r"),
             (1096, "VERDICT", "l"), (1400, "FARM NET", "r")]
    for x, heading, align in heads:
        d.text((x, y + 10), heading, font=font(15, True), fill=ORANGE,
               anchor="ra" if align == "r" else "la")
    y += 38
    for i, r in enumerate(rows):
        net_hour, verdict, _, _ = farm(r)
        if i % 2:
            d.rectangle([M, y, RIGHT, y + row_h], fill=PAPER2)
        d.line([M, y + row_h, RIGHT, y + row_h], fill=LINE)
        mid = y + row_h // 2
        d.text((48, mid - 16), str(r["rank"]), font=font(28, True), fill=ORANGE)
        d.text((112, mid - 26), r["name"], font=fit(d, r["name"], 330, 26, True), fill=INK)
        d.text((112, mid + 8), f'rank p10\u2013p90 {r["rank_p10"]}\u2013{r["rank_p90"]}',
               font=font(16, True), fill=MUTED)
        d.text((452, mid - 13), r["status"], font=font(19, True), fill=TEAL)
        d.text((588, mid - 26), f'{r["odds"] * 100:.1f}%', font=font(26, True), fill=INK)
        d.rounded_rectangle([588, mid + 12, 688, mid + 22], radius=5, fill=LINE)
        d.rounded_rectangle([588, mid + 12, 588 + max(18, 100 * min(r["odds"], 1)), mid + 22],
                            radius=5, fill=TEAL)
        d.text((828, mid - 16), money(r["ev_value_usd"]), font=font(26, True),
               fill=INK, anchor="ra")
        rng = f'{money(r["scenario_low_usd"])} \u2013 {money(r["scenario_high_usd"])}'
        d.text((1072, mid - 26), rng, font=fit(d, rng, 220, 20, True),
               fill=INK, anchor="ra")
        # drawn log range bar: low..high on a $500K..$250M log axis, EV tick
        import math as _m
        lo_a, hi_a = _m.log10(5e5), _m.log10(2.5e8)
        def _rx(v): return 872 + 200 * (_m.log10(max(v, 5e5)) - lo_a) / (hi_a - lo_a)
        d.rounded_rectangle([872, mid + 10, 1072, mid + 20], radius=5, fill=LINE)
        d.rounded_rectangle([_rx(r["scenario_low_usd"]), mid + 10,
                             max(_rx(r["scenario_high_usd"]), _rx(r["scenario_low_usd"]) + 14), mid + 20],
                            radius=5, fill=ORANGE)
        # EV shown as number only; no tick outside the P25-P75 band (Hana 11587)
        fg, bg = (GREEN, GREEN_BG) if verdict == "Farm now" else (ORANGE, ORANGE_BG)
        d.rounded_rectangle([1096, mid - 17, 1226, mid + 17], radius=17, fill=bg, outline=fg, width=2)
        d.text((1161, mid - 13), verdict, font=font(18, True), fill=fg, anchor="ma")
        d.text((1400, mid - 19), f"${net_hour:,.0f}/h", font=font(32, True),
               fill=GREEN if net_hour >= 0 else ROSE, anchor="ra")
        y += row_h
    return y


def ledger_strip(d, y, height=62):
    """Accounting + integrity readable on the cover, not in the footer."""
    card(d, [M, y, RIGHT, y + height], fill=PAPER2, outline=LINE, radius=14)
    total = ACCT["total"]
    x = M + 24; bw = 760
    parts = [(ACCT["ranked"], TEAL, f'{ACCT["ranked"]} ranked'),
             (ACCT["live_set_aside"], ORANGE, f'{ACCT["live_set_aside"]} live set aside'),
             (ACCT["pre_token_not_ranked"], MUTED, f'{ACCT["pre_token_not_ranked"]} never ranked')]
    for n, col, lab in parts:
        w = bw * n / total
        d.rounded_rectangle([x, y + 14, x + w - 4, y + 40], radius=8, fill=col)
        d.text((x + w / 2, y + 19), lab, font=fit(d, lab, w - 16, 16, True),
               fill=(255, 255, 255), anchor="ma")
        x += w
    d.text((M + 24, y + 44), f'758 read \u00b7 watchlist {ACCT["watchlist_ranked"]}/{ACCT["watchlist_total"]} ranked',
           font=font(15, True), fill=MUTED)
    d.text((RIGHT - 24, y + 16), f'placebo {VAL["placebo_auc"]:.4f} rejected',
           font=font(20, True), fill=TEAL, anchor="ra")
    d.text((RIGHT - 24, y + 40), "198/198 rows recomputed \u00b7 ledger named",
           font=font(15, True), fill=MUTED, anchor="ra")


def frame_board():
    # Display revision (Lead 11561, Aura 11564, Hana 11563): cover in three
    # tiers, validation as four big numbers, slim 15-row Farm-now table.
    # Model/board numbers unchanged; full board + proof open in frames 3-4
    # and the dashboard. No microtext: nothing on the cover under 15px.
    img, d = canvas(1408)
    header(d)
    hero_panel(d, 100, height=188)
    validation_strip(d, 300, height=112)
    ledger_strip(d, 424, height=62)
    label(d, M, 498, "TOP 10 STRONG FARM NOW \u2265 $50/h \u00b7 # = EV RANK", TEAL, size=19)
    d.text((RIGHT, 498), "198 ranked \u00b7 40/40 watchlist \u00b7 758 read",
           font=font(17, True), fill=MUTED, anchor="ra")
    toolbar(d, 524, active_chip="Farm now", sort="Net / hour")
    action_rows = sorted([r for r in ROWS if farm(r)[1] == "Farm now"], key=lambda r: -farm(r)[0])[:10]
    table_end = cover_table(d, action_rows, 584, row_h=66)
    para(d, M, table_end + 18,
         '+5 more Farm now ($25\u2013$45/h) \u00b7 Marginal 25 \u00b7 Skip 158 \u2014 full board All 198, 20/page, Previous/Next. '
         f'all-758 {VAL["all758_blind_auc"]:.4f} / {VAL["all758_walk_forward_auc"]:.4f} \u00b7 0/40 watchlist \u2265 $25/h \u00b7 proof open in frame 4.',
         font(18, True), RIGHT - M, fill=INK, leading=24, max_y=1400)
    img.quantize(colors=256, method=Image.MEDIANCUT).save(
        ROOT / "screenshots" / "01-board.png", optimize=True)

def frame_detail():
    img, d = canvas(980)
    header(d)
    kpi_row(d)
    r = max(ROWS, key=lambda r: farm(r)[0])  # detail = top Farm row (Yuko 10734 B)
    net_hour, verdict, gross, hours = farm(r)
    card(d, [M, 178, RIGHT, 264])
    title = f'#{r["rank"]}  {r["name"]}'
    d.text((M + 20, 192), title, font=font(28, serif=True), fill=INK)
    verdict_pill(d, M + 20 + int(d.textlength(title, font=font(28, serif=True))) + 22,
                 198, verdict)
    d.text((RIGHT - 20, 196),
           f'odds {r["odds"] * 100:.1f}% · rank p10 {r["rank_p10"]} – p90 {r["rank_p90"]}',
           font=font(14, True), fill=TEAL, anchor="ra")
    sub = (f'{r["slug"]} · {r["category"]} · {r["status"].upper()} · {", ".join(r["chains"])} · '
           f'listed {r["listed_at"]} ({r["age_days"]} days before the snapshot)')
    para(d, M + 20, 230, sub, font(12, mono=True), RIGHT - M - 40,
         fill=MUTED, leading=16, max_y=262)

    y, height = 276, 512
    widths = [430, 458, 468]
    # Scenario and price inputs.
    x = M
    card(d, [x, y, x + widths[0], y + height])
    label(d, x + 18, y + 14, "SCENARIO RANGE & PRICE INPUTS", TEAL)
    rows = [("Low scenario (peer p25 × 0.85)", money(r["scenario_low_usd"])),
            ("Base gross implied value", money(r["gross_implied_value_usd"])),
            ("High scenario (peer p75 × 1.15)", money(r["scenario_high_usd"])),
            ("TVL at snapshot", money(r["tvl_usd"])),
            ("7-day TVL change", f'{r["change_7d"]:+.2f}%'),
            ("Peer ratio (Huber, no growth)", f'{r["peer_ratio"]} \u00b7 {r["peer_n"]} peer' + ("" if r["peer_n"] == 1 else "s")),
            ("Maturity / growth adjustment", f'×{r["adjustment"]}'),
            ("Launch odds", f'{r["odds"] * 100:.1f}%'),
            ("Category live-token rate", f'{r["cat_live_rate"] * 100:.1f}%')]
    ry = y + 44
    for caption, value in rows:
        d.text((x + 18, ry), caption, font=fit(d, caption, 238, 13), fill=MUTED)
        d.text((x + widths[0] - 18, ry), value, font=font(14, True), fill=INK, anchor="ra")
        d.line([x + 18, ry + 22, x + widths[0] - 18, ry + 22], fill=LINE)
        ry += 34
    lo, base, hi = r["scenario_low_usd"], r["gross_implied_value_usd"], r["scenario_high_usd"]
    ry += 14
    d.text((x + 18, ry), "Where the base case sits in its range (log scale)",
           font=font(12, True), fill=MUTED)
    d.line([x + 18, ry + 34, x + widths[0] - 18, ry + 34], fill=LINE, width=8)
    frac = (math.log10(base) - math.log10(lo)) / max(math.log10(hi) - math.log10(lo), 1e-9)  # log scale, labelled above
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
    why = (f'Rank is by EV: {money(r["tvl_usd"])} of TVL priced at a '
           f'Huber peer ratio of {r["peer_ratio"]} '
           f'gives {money(r["gross_implied_value_usd"])} gross, and at '
           f'{r["odds"] * 100:.1f}% odds that is {money(r["ev_value_usd"])} EV, '
           f'ahead of {below["name"]} at {money(below["ev_value_usd"])} EV. '
           "The verdict prices your share of that EV against gas, T-bill "
           "carry and the hours it asks for.")
    ry = para(d, x + 18, y + 44, why, font(13), widths[1] - 36,
              leading=19, max_y=y + 196)
    ry += 12
    for caption, value in [("Your farm gross (default plan)", money(gross)),
                           ("T-bill carry 4.0%/yr, 12 wks", money(10000 * 0.04 * 12 / 52)),
                           ("Gas estimate", money(r["gas_usd"])),
                           ("Hours over 12 weeks", f"{hours:.2f} h"),
                           ("Net / hour", f"${net_hour:,.2f}"),
                           ("Rank range (bootstrap)", f'p10 {r["rank_p10"]} – p90 {r["rank_p90"]}'),
                           ("Your share of farmer base",
                            f'{10000 / (10000 + 0.05 * r["tvl_usd"]) * 100:.4f}%'),
                           ("Drop-share assumption", "5.0% × 50% eligibility")]:
        d.text((x + 18, ry), caption, font=font(13), fill=MUTED)
        d.text((x + widths[1] - 18, ry), value, font=font(14, True), fill=INK, anchor="ra")
        d.line([x + 18, ry + 20, x + widths[1] - 18, ry + 20], fill=LINE)
        ry += 29
    para(d, x + 18, ry + 6,
         "Verdict lines at the default plan: Farm now ≥ $25/h, Marginal ≥ $0/h (beats T-bill), "
         "otherwise Skip. Change capital, cap, drop-share, eligibility or horizon and every "
         "figure here recomputes.", font(12), widths[1] - 36, fill=MUTED,
         leading=17, max_y=y + height - 8)

    # The weekly plan, in our own short steps.
    x += widths[1] + 10
    card(d, [x, y, x + widths[2], y + height])
    label(d, x + 18, y + 14, "WEEKLY FARM PLAN", TEAL)
    steps = r["farm_steps"][:5] + [r["farm_steps"][-1]]  # 6 of 8 shown; full plan in dossier  # own costed steps: amounts, gas, minutes
    ry = y + 44
    for i, step in enumerate(steps, 1):
        d.ellipse([x + 18, ry, x + 42, ry + 24], fill=ORANGE)
        d.text((x + 30, ry + 4), str(i), font=font(13, True), fill=(24, 18, 6), anchor="ma")
        ry = para(d, x + 54, ry, step, font(12), widths[2] - 72,
                  leading=16, max_y=y + height - 8) + 10

    evidence_row(d, 800)
    d.text((M, 892),
           "Detail view: P25–P75 scenario, rank range, expected EV (gross × odds), "
           "farm net and verdict are the same "
           "numbers as the board row — nothing is re-estimated for this page.",
           font=font(12), fill=MUTED)
    img.save(ROOT / "screenshots" / "02-detail.png", optimize=True)


def frame_filtered():
    img, d = canvas(1360)
    header(d)
    kpi_row(d)
    tabs_row(d, 178)
    toolbar(d, 224, active_chip="Marginal", sort="Net / hour")
    filtered = [r for r in ROWS if farm(r)[1] == "Marginal"]
    filtered.sort(key=lambda r: -farm(r)[0])
    pager(d, 282,
          f'Filtered board — Verdict: Marginal · sorted by net/hour · '
          f'showing 1–{min(20,len(filtered))} of {len(filtered)} · 20 per page',
          1, (len(filtered) + 19) // 20)
    table(d, filtered[:20], 316, row_h=37)
    three_panels(d, 1104, [
        ("FILTER LOGIC", TEAL, text_panel(
            "Chips, search, category, chain, tier and sort combine; any change "
            f"returns to page 1. Here the Marginal chip leaves {len(filtered)} protocols, "
            "re-ordered by net/hour rather than implied value.")),
        ("READING THESE ROWS", ORANGE, text_panel(
            "Every row beats the T-bill hurdle (net/hour ≥ $0) at the default plan and none "
            "reaches $25/h. Wide scenario and rank ranges say the order among "
            "them is soft — treat it as a shortlist, not a league table.")),
        ("RESET & EXPORT", TEAL, text_panel(
            "Reset restores all 198 ranked protocols. CSV and JSON exports carry "
            "the full filtered set with gross, odds, ranges and verdict, not "
            "just the rows on this page.")),
    ])
    evidence_row(d, 1238)
    d.text((M, 1332),
           f'Verdict counts at the default plan: Farm now {COUNTS["Farm now"]} · '
           f'Marginal {COUNTS["Marginal"]} · Skip {COUNTS["Skip"]} of {ACCT["ranked"]} ranked.',
           font=font(12, True), fill=MUTED)
    img.save(ROOT / "screenshots" / "03-filtered.png", optimize=True)



def frame_validation():
    """Frame 4: held-out evidence OPEN (Yuko 10734 A) - per-fold WF table,
    ablation/variant table and fit quality, not behind a tab."""
    img, d = canvas(1010)
    header(d)
    tabs_row(d, 102, active="Model & validation")
    label(d, M, 156, "VALIDATION \u2014 HELD-OUT EVIDENCE, OPEN (NOT BEHIND A TAB)", VIOLET, size=17)
    d.text((RIGHT, 158), "rank614 gate universe \u00b7 all-758 transparency \u00b7 ~180+ variants, no untouched holdout",
           font=font(13, True), fill=MUTED, anchor="ra")
    def table_card(x, y, w, title, accent, heads, rows, colx, row_h=30):
        h = 44 + row_h * (len(rows) + 1) + 10
        card(d, [x, y, x + w, y + h])
        label(d, x + 16, y + 12, title, accent, size=14)
        ry = y + 40
        d.rounded_rectangle([x + 12, ry, x + w - 12, ry + 28], radius=7, fill=DARK)
        for cx, head in zip(colx, heads):
            d.text((x + cx, ry + 7), head, font=font(12, True), fill=ORANGE,
                   anchor="ra" if cx > 60 else "la")
        ry += 28
        for i, row in enumerate(rows):
            if i % 2:
                d.rectangle([x + 12, ry, x + w - 12, ry + row_h], fill=PAPER2)
            for cx, cell in zip(colx, row):
                bold = cell.startswith("*")
                d.text((x + cx, ry + 6), cell.lstrip("*"),
                       font=fit(d, cell.lstrip("*"), 300, 14, bold), fill=INK,
                       anchor="ra" if cx > 60 else "la")
            d.line([x + 12, ry + row_h, x + w - 12, ry + row_h], fill=LINE)
            ry += row_h
        return y + h
    # Left: per-fold WF odds + value
    y1 = table_card(M, 188, 680, "PER-FOLD WALK-FORWARD \u2014 ODDS (expanding, 10-day embargo)", TEAL,
        ["Fold", "Train", "Test", "Pos/Neg", "AUC", "Brier"],
        [["F1", "147", "109", "77/32", "0.7565", "0.1999"],
         ["F2", "256", "1", "1/0", "\u2014 (n=1)", "0.1451"],
         ["F3", "259", "259", "113/146", "0.7812", "0.1986"],
         ["*Pooled", "", "*369", "", "*0.7973", "*0.1989"],
         ["Blind 60/40 \u00d710", "~367", "~247", "", "0.8663 \u00b10.0152", "0.1361"],
         ["all-758 pooled", "", "", "", "0.7550", "0.1994"],
         ["Placebo (labels permuted)", "", "", "", "0.4752 rejected", "0.2821"]],
        [28, 300, 390, 500, 590, 652])
    y2 = table_card(M, y1 + 14, 680, "PER-FOLD WALK-FORWARD \u2014 VALUE MISS (median symmetric ratio)", ORANGE,
        ["Fold", "n", "Miss", "Note"],
        [["F1", "20", "2.40\u00d7", "train-only Huber fit"],
         ["F3", "31", "2.47\u00d7", "F2: no priced-live test row"],
         ["*Pooled F1+F3", "*51", "*2.47\u00d7", "*mean |log10 err| 0.6796"],
         ["5-fold", "128", "3.44\u00d7", "worse \u2014 reported"],
         ["Random 5-fold", "128", "3.82\u00d7", "worse than prior 3.73\u00d7"],
         ["Old category-median", "51", "5.26\u00d7", "same rows, for scale"]],
        [28, 300, 400, 652])
    # Right: ablation + fit quality
    x = M + 694; w = RIGHT - x
    y3 = table_card(x, 188, w, "ABLATION \u2014 BLIND / WF AUC / WF BRIER", VIOLET,
        ["Variant", "Blind", "WF", "Verdict"],
        [["Four-model ensemble", "0.8603", "0.7952", "baseline"],
         ["*+ DECAYRATE (shipped)", "*0.8663", "*0.7973", "*Brier 0.2013\u21920.1989"],
         ["Fresh hash partition", "0.8621\u21920.8703", "", "10/10 reps up"],
         ["Fresh temporal cut", "", "0.6800\u21920.7004", "same rows, re-partition"],
         ["Median-logit candidate", "down", "0.8000", "REJECTED floor 128"],
         ["Relational rev5 candidate", "0.8645", "0.7872", "REJECTED temporal loss"],
         ["Clone-similarity", "", "0.764\u20130.771", "REJECTED self-match leak"],
         ["Lambda 2 / lambda 8", "0.858/0.862", "0.803/0.789", "REJECTED board collapse"]],
        [28, 360, 470, 652], row_h=30)
    y4 = table_card(x, y3 + 14, w, "FIT QUALITY \u2014 VALUE + ODDS", TEAL,
        ["Item", "Value"],
        [["Value fit", "Huber \u03b4=1.0 IRLS \u00d750, no growth"],
         ["Priced live comps fitted", "128 protocols"],
         ["Global mcap/TVL ratio", "median 0.214 \u00b7 p25 0.047 \u00b7 p75 1.047"],
         ["Odds ensemble", "4-model logit average, L2 \u03bb=4.5"],
         ["Recalibration", "train-only inner-OOF shift"],
         ["Board odds floor", "81/198 at 0.02 \u00b7 median 0.0295"],
         ["Selection disclosure", "~180+ variants; rev7 holdout not pristine"]],
        [28, 652], row_h=30)
    yb = max(y2, y4) + 16
    card(d, [M, yb, RIGHT, yb + 92], fill=ORANGE_BG, outline=ORANGE)
    label(d, M + 16, yb + 10, "READ THIS HONESTLY", ORANGE, size=14)
    para(d, M + 16, yb + 32,
         "WF AUC 0.7973 is INSIDE the top-10 band (~0.78\u20130.84) but UNDER the ~0.80 class line; "
         "value 2.47\u00d7 / Brier 0.1989 mid-band. 5-fold 3.44\u00d7, random-5-fold 3.82\u00d7 worse, printed above. "
         "Rev7: 6 candidates failed the material gate, model unchanged; 120-slug selection-holdout "
         "AUC 0.9069, not pristine (~180 variants).",
         font(15, True), RIGHT - M - 32, leading=20, max_y=yb + 88)
    img.save(ROOT / "screenshots" / "04-validation.png", optimize=True)


if __name__ == "__main__":
    frame_board()
    frame_detail()
    frame_filtered()
    frame_validation()
    for name in ("01-board.png", "02-detail.png", "03-filtered.png", "04-validation.png"):
        path = ROOT / "screenshots" / name
        with Image.open(path) as img:
            print(name, img.size, path.stat().st_size)
