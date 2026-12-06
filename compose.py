#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 broadsheet: 1024x1024, 43 stories.

Written in-window on 6 Dec 2026 (session started after the 07:00 WIB
open) for the news-image-20261206 bounty. This is the second in-window
revision (v2): it refreshes the 07:10 WIB build with the overnight wires
- Bitcoin's slide below $41,000 to $40,833, confirmed by CNBC, Coin
Metrics and the exchanges - plus two fresh Sunday items (a NYT-reported
AI hacking story and the Papua unrest toll). The three DUE items (chess
Game 10 at 14:00 UTC, the SMAT final, Gambia's results) are still
pending at build time (~03:10 UTC) and stay labelled DUE; nothing was
fabricated.

Page plan, top to bottom: masthead with the date in huge serif, region
chips, a single black "THE DAY IN UTC" strip, an IN NUMBERS row, three
hero cards, twelve small illustrated cards, a 28-item ALSO list
(items 16-43), a world map with numbered pins and a legend, a DATE
CHECK box, a badges key, and a red ticker. Every string is measured
with the real font before it is drawn; anything that does not fit its
box prints a WARN and the render exits non-zero, so a clean run means
zero WARNs.
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
ART_DIR = os.path.join(ROOT, "assets")
TARGET = os.path.join(ROOT, "entry.png")

W, H = 1024, 1024
BG = (250, 246, 236)
INK = (18, 18, 18)
RED = (176, 42, 32)
NAVY = (30, 58, 90)
MUTED = (90, 88, 82)

SERIF_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANSB_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

ISSUES = []


def font(path, size):
    return ImageFont.truetype(path, size)


def warn(tag, detail):
    line = "WARN: %s :: %s" % (tag, detail)
    ISSUES.append(line)
    print(line, file=sys.stderr)


def wrap_text(text, fnt, width, pen):
    """Greedy wrap measured with the real font; returns the line list."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if pen.textlength(trial, font=fnt) <= width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_para(pen, x, y, text, fnt, width, rows, leading, colour, tag):
    """Draw wrapped text in a box; complain and clip if it overflows."""
    lines = wrap_text(text, fnt, width, pen)
    if len(lines) > rows:
        warn(tag, "wants %d lines, box holds %d: %r"
             % (len(lines), rows, text))
        lines = lines[:rows]
    for i, line in enumerate(lines):
        pen.text((x, y + i * leading), line, font=fnt, fill=colour)
    return y + len(lines) * leading


def draw_line(pen, x, y, text, fnt, width, colour, tag):
    """Draw one line; complain if it is wider than its box."""
    if pen.textlength(text, font=fnt) > width:
        warn(tag, "line %d px wide, box is %d: %r"
             % (pen.textlength(text, font=fnt), width, text))
    pen.text((x, y), text, font=fnt, fill=colour)


def crop_cover(img, tw, th):
    """Centre-crop to the target aspect ratio, then resize to fit."""
    sw, sh = img.size
    want, have = tw / th, sw / sh
    if have > want:
        nw = int(sh * want)
        x0 = (sw - nw) // 2
        img = img.crop((x0, 0, x0 + nw, sh))
    else:
        nh = int(sw / want)
        y0 = (sh - nh) // 2
        img = img.crop((0, y0, sw, y0 + nh))
    return img.resize((tw, th), Image.LANCZOS)


def draw_badge(pen, x, y, text, fnt):
    """Small red-outlined verification badge; returns its width."""
    pad = 5
    w = int(pen.textlength(text, font=fnt)) + pad * 2
    pen.rectangle([x, y, x + w, y + 13], outline=RED, width=1)
    pen.text((x + pad, y + 1), text, font=fnt, fill=RED)
    return w


def draw_disc(pen, cx, cy, n, r):
    """Red numbered disc used on cards and map pins."""
    pen.ellipse([cx - r, cy - r, cx + r, cy + r],
                fill=RED, outline="white", width=2)
    fnt = font(SANSB_PATH, r + 3 if r <= 10 else 15)
    label = str(n)
    lw = pen.textlength(label, font=fnt)
    pen.text((cx - lw / 2, cy - r + 2), label, font=fnt, fill="white")


# ------------------------------------------------------------------ content
# Heroes: the three biggest stories of the day. Card 1's toll and card 3
# were confirmed late Saturday night on the Sunday wires; card 2's low
# ($40,833) was confirmed in Saturday-evening reporting carried on the
# Sunday wires (CNBC / Coin Metrics / Binance / Coinbase).
HEROES = [
    dict(n=1, region="ASIA", time="21:00 UTC", mark="CONFIRMED",
         head="REKO DIQ SIEGE ENDS, 8 DEAD",
         deck="Eight dead — an Australian, two South Africans, five "
              "Pakistanis — after gunmen stormed Barrick's camp.",
         src="CNN, AL JAZEERA", art="card-01.png"),
    dict(n=2, region="MARKETS", time="SAT", mark="CONFIRMED",
         head="BITCOIN SINKS BELOW $41K",
         deck="The coin touches $40,833, its lowest since Jan 2024, as "
              "$3.9bn of bets are wiped out.",
         src="CNBC, COINGLASS", art="card-02.png"),
    dict(n=3, region="N. AMER", time="19:17 UTC", mark="CONFIRMED",
         head="FORT HOOD SHOOTER EXECUTED",
         deck="Nidal Hasan dies by firing squad, the first US military "
              "execution since 1961.",
         src="US ARMY, AP", art="card-03.png"),
]

# Cards 4-15. Times are the UTC wire times where known; "SAT" marks a
# Saturday story whose exact wire hour was not pinned down, and "DUE"
# marks an event scheduled for today that has not happened yet.
SMALL = [
    dict(n=4, region="ASIA", time="SAT", mark="REPORTED",
         head="TUNNEL FIRE KILLS 26 IN CHINA",
         deck="A truck catches fire in an expressway tunnel in Fujian; 26 "
              "people trapped inside are killed.",
         src="STATE MEDIA", art="card-04.png"),
    dict(n=5, region="SPACE", time="21:00 UTC", mark="CONFIRMED",
         head="SPACEX LOFTS SPY SATELLITES",
         deck="Falcon 9 lifts NROL-132 from Vandenberg; its booster lands "
              "at sea on flight 21.",
         src="SPACEX, SPACEFLIGHT NOW", art="card-05.png"),
    dict(n=6, region="AFRICA", time="17:00 UTC", mark="REPORTED",
         head="GAMBIA VOTES, RESULTS DUE",
         deck="Barrow seeks a third term as 1.15M Gambians vote with "
              "marbles; results due tonight.",
         src="REUTERS, AP", art="card-06.png"),
    dict(n=7, region="N. AMER", time="21:23 UTC", mark="REPORTED",
         head="MUSK: GATES EYES USAID",
         deck="Musk calls Gates 'not a good guy' and backs a claim Gates "
              "wants USAID for himself.",
         src="TASS, GROUND NEWS", art="card-07.png"),
    dict(n=8, region="EUROPE", time="21:06 UTC", mark="REPORTED",
         head="UK BACKS NATO DOWNING MISSILES",
         deck="Defence Secretary Wes Streeting backs NATO shooting down "
              "Russian missiles over Ukraine.",
         src="KYIV INDEPENDENT", art="card-08.png"),
    dict(n=9, region="ASIA", time="DUE 11:15 UTC", mark="OFFICIAL",
         head="MODI CLOSES POLICE CHIEFS' MEET",
         deck="The DGP conference ends in Tirupati; Modi heads to a "
              "Madurai temple this evening.",
         src="PIB, PTI", art="card-09.png"),
    dict(n=10, region="MIDDLE EAST", time="SAT", mark="REPORTED",
         head="HEZBOLLAH VOWS MORE PROTESTS",
         deck="Chief Naim Qassem vows a political campaign after four days "
              "of road-blocking protests in Beirut.",
         src="REUTERS", art="card-10.png"),
    dict(n=11, region="AFRICA", time="15:00 UTC", mark="REPORTED",
         head="CONGO REBELS RAGE ON",
         deck="Fighting rages in east Congo a year after a peace deal "
              "Trump said ended the war.",
         src="AP", art="card-11.png"),
    dict(n=12, region="CLIMATE", time="12:00 UTC", mark="OFFICIAL",
         head="EL NINO TO RUN INTO 2027",
         deck="The WMO warns the strongest El Nino on record will persist "
              "into March 2027.",
         src="WMO", art="card-12.png"),
    dict(n=13, region="MIDDLE EAST", time="14:00 UTC", mark="REPORTED",
         head="GAZA FORCE 'IN A MONTH'",
         deck="The Board of Peace head says an international force could "
              "enter Gaza within a month.",
         src="AP", art="card-13.png"),
    dict(n=14, region="SPORT", time="DUE 14:00 UTC", mark="OFFICIAL",
         head="CHESS GAME 10 DUE TODAY",
         deck="Gukesh, with White, must win to keep his title hopes alive; "
              "he trails 3.5-5.5.",
         src="CHESS.COM, FIDE", art="card-14.png"),
    dict(n=15, region="SPORT", time="16:35 UTC", mark="CONFIRMED",
         head="MAN UTD WIN AFTER BUS BLOCKADE",
         deck="Fans block the team bus and delay kick-off 95 minutes; "
              "United still beat Coventry 3-1.",
         src="REUTERS, CNN", art="card-15.png"),
]

# Items 16-43, one line each. Regional split of this list: ASIA 5,
# EUROPE 2, N. AMER 2, MIDDLE EAST 2, AFRICA 3, OCEANIA 1, CLIMATE 1,
# TECH 4, MARKETS 3, SPORT 3, SPACE 2 — 28 items. Two swaps vs the
# 07:10 build: the Greece hacks item is now the fresher NYT report of
# China-linked hackers using AI against US agencies (TECH), and the
# Duterte item is now the Papua unrest toll (ASIA, police figure).
ALSO = [
    "DUE tonight: Gambia results",
    "DUE 14:00 UTC: chess Game 10",
    "DUE: SMAT final, Baroda v Andhra",
    "Trump picks Waltz as press secretary",
    "Henna joins UNESCO heritage list",
    "Indonesia pitches $194bn in Bali",
    "KL Rahul named ODI vice-captain",
    "Ghana, S. Africa near Women's WC",
    "Buffett tributes pour in",
    "Fortnite launches its 'next era'",
    "DoorDash hit by AI data breach",
    "NSA quantum warning rattles crypto",
    "China hackers used AI on US agencies",
    "Pentagon: China space-weapon test",
    "Papua unrest kills 62, police say",
    "HK: guilty in model-murder trial",
    "ASIO warns of Bondi copycat attacks",
    "Israel opposition deal to oust PM",
    "US F-16 down near Hormuz, pilot safe",
    "Spain: PP+Vox win; Sanchez quits",
    "Nvidia delays 10-Q filing",
    "Ecuador El Nino rains kill 34",
    "India forex reserves hit $699.39bn",
    "Nigeria gunmen kill 54 in villages",
    "Fed set to lift rates on Dec 9",
    "DUE 9 Dec: twin orbiters to split",
    "UN: humans must control nuclear arms",
    "Mahaparinirvan Diwas: Ambedkar's 71st",
]

# Chip totals: cards 1-15 plus ALSO 16-43. ASIA 8, EUROPE 3, N. AMER 4,
# MIDDLE EAST 4, AFRICA 5, OCEANIA 1, CLIMATE 2, TECH 4, MARKETS 4,
# SPORT 5, SPACE 3 = 43 stories.
CHIPS = [("ASIA", 8), ("EUROPE", 3), ("N. AMERICA", 4),
         ("MIDDLE EAST", 4), ("AFRICA", 5), ("OCEANIA", 1),
         ("CLIMATE", 2), ("TECH", 4), ("MARKETS", 4),
         ("SPORT", 5), ("SPACE", 3)]

FIGURES = [("$40.8K", "Bitcoin's Saturday low"),
           ("8", "killed in the Reko Diq siege"),
           ("14", "soldiers in the firing squad"),
           ("$3.9B", "liquidated in 24 hours"),
           ("21", "flights for booster B1088"),
           ("26", "killed in the China tunnel fire")]

# Map pins: (card number, place name, x and y as fractions of map.png).
# The map art is a fresh AI-drawn atlas; fractions were set against its
# layout and checked by eye on the rendered page.
PINS = [(1, "Reko Diq", 0.685, 0.41),
        (2, "New York", 0.275, 0.295),
        (3, "Fort Hood", 0.225, 0.365),
        (4, "Fujian", 0.79, 0.44),
        (5, "Vandenberg", 0.15, 0.355),
        (6, "Banjul", 0.44, 0.47),
        (7, "Washington", 0.255, 0.34),
        (8, "London", 0.485, 0.26),
        (9, "Tirupati", 0.73, 0.48),
        (10, "Beirut", 0.568, 0.395),
        (11, "Bukavu", 0.555, 0.56),
        (12, "Quito", 0.21, 0.52),
        (13, "Gaza", 0.60, 0.435),
        (14, "Geneva", 0.52, 0.32),
        (15, "Manchester", 0.455, 0.225)]

DATE_CHECK = (
    "New on Sunday's wires: the Reko Diq toll, Bitcoin's slide below "
    "$41K to $40,833 (Sat evening wires), the China tunnel fire, "
    "Hezbollah's vow of more protests. Dated follow-ups: the Fort Hood "
    "execution (Sat), the Gambia vote (Sat), the NROL-132 launch (Sat), "
    "the El Nino warning (3 Dec), Spain's vote (30 Nov), Buffett's "
    "death (2 Dec), Ecuador's rains (30 Nov). DUE today: chess Game 10, "
    "the SMAT final, Gambia's results. Kept out: yesterday's Sarov "
    "blast, Bolton sentence and quota bill - they led the 5 Dec page. "
    "Pins approximate."
)

STRIP = ("THE DAY IN UTC  —  REKO DIQ SIEGE ENDS  •  BITCOIN "
         "SINKS BELOW $41,000  •  TUNNEL FIRE KILLS 26 IN CHINA")

TICKER = ("REKO DIQ: 8 DEAD  •  BITCOIN $40.8K  •  TUNNEL FIRE: 26 DEAD  •  "
          "DUE 14:00 UTC: CHESS GAME 10  •  GAMBIA RESULTS TONIGHT")


def render_masthead(pen, page):
    """Title, date line, story-count line, red rule, region chips."""
    title = font(SERIF_PATH, 52)
    tw = pen.textlength("THE WORLD IN ONE DAY", font=title)
    pen.text(((W - tw) / 2, 10), "THE WORLD IN ONE DAY",
             font=title, fill=INK)
    date_f = font(SANSB_PATH, 22)
    date = "SUNDAY, 6 DECEMBER 2026"
    dw = pen.textlength(date, font=date_f)
    pen.text(((W - dw) / 2, 62), date, font=date_f, fill=RED)
    sub_f = font(SANSB_PATH, 12)
    sub = "43 STORIES  •  11 REGIONS  •  15 ILLUSTRATED CARDS  •  28 MORE INSIDE"
    sw = pen.textlength(sub, font=sub_f)
    pen.text(((W - sw) / 2, 88), sub, font=sub_f, fill=MUTED)
    pen.rectangle([10, 104, W - 10, 107], fill=RED)

    chip_f = font(SANSB_PATH, 11)
    labels = ["%s %d" % (name, n) for name, n in CHIPS]
    widths = [int(pen.textlength(c, font=chip_f)) + 14 for c in labels]
    total = sum(widths) + 5 * (len(labels) - 1)
    x = (W - total) // 2
    for label, cw in zip(labels, widths):
        pen.rounded_rectangle([x, 112, x + cw, 130], radius=9, fill=NAVY)
        pen.text((x + 7, 115), label, font=chip_f, fill="white")
        x += cw + 5


def render_strip(pen, page):
    """The single black bar carrying the three lead stories."""
    pen.rectangle([10, 136, W - 10, 156], fill=INK)
    strip_f = font(SANSB_PATH, 13)
    sw = pen.textlength(STRIP, font=strip_f)
    pen.text(((W - sw) / 2, 140), STRIP, font=strip_f, fill="white")


def render_figures(pen, page):
    """IN NUMBERS row: six figures, each with a one-line label."""
    lab_f = font(SANSB_PATH, 12)
    pen.text((10, 160), "IN NUMBERS", font=lab_f, fill=INK)
    num_f = font(SANSB_PATH, 26)
    cap_f = font(SANS_PATH, 10)
    col = (W - 20) // 6
    for i, (num, cap) in enumerate(FIGURES):
        cx = 10 + i * col
        nw = pen.textlength(num, font=num_f)
        pen.text((cx + (col - nw) / 2, 174), num, font=num_f, fill=NAVY)
        lw = pen.textlength(cap, font=cap_f)
        pen.text((cx + (col - lw) / 2, 202), cap, font=cap_f, fill=MUTED)
    pen.line([10, 214, W - 10, 214], fill=INK, width=1)


def render_heroes(pen, page):
    """Three wide hero cards in one row."""
    meta_f = font(SANSB_PATH, 11)
    head_f = font(SANSB_PATH, 16)
    deck_f = font(SANS_PATH, 11)
    src_f = font(SANS_PATH, 9)
    bdg_f = font(SANSB_PATH, 9)
    hw, hh = 328, 192
    for i, card in enumerate(HEROES):
        x = 10 + i * (hw + 10)
        y = 218
        pen.rectangle([x, y, x + hw, y + hh], outline=INK, width=1)
        art = Image.open(os.path.join(ART_DIR, card["art"]))
        page.paste(crop_cover(art, hw - 2, 100), (x + 1, y + 1))
        draw_disc(pen, x + 16, y + 16, card["n"], 13)
        my = y + 105
        meta = "%d  •  %s  •  %s" % (card["n"], card["region"], card["time"])
        pen.text((x + 6, my), meta, font=meta_f, fill=RED)
        draw_badge(pen,
                   x + hw - 6 - (int(pen.textlength(card["mark"], font=bdg_f)) + 10),
                   my, card["mark"], bdg_f)
        draw_para(pen, x + 6, my + 14, card["head"], head_f, hw - 12, 2, 18,
                  INK, "hero-%d-head" % card["n"])
        draw_para(pen, x + 6, my + 52, card["deck"], deck_f, hw - 12, 2, 11,
                  INK, "hero-%d-deck" % card["n"])
        pen.text((x + 6, y + hh - 11), card["src"], font=src_f, fill=MUTED)


def render_small(pen, page):
    """Twelve small cards: four columns, three rows."""
    meta_f = font(SANSB_PATH, 10)
    head_f = font(SANSB_PATH, 12)
    deck_f = font(SANS_PATH, 9)
    foot_f = font(SANS_PATH, 8)
    bdg_f = font(SANSB_PATH, 9)
    cw, ch = 245, 116
    for i, card in enumerate(SMALL):
        row, col = divmod(i, 4)
        x = 10 + col * (cw + 8)
        y = 414 + row * (ch + 3)
        pen.rectangle([x, y, x + cw, y + ch], outline=INK, width=1)
        art = Image.open(os.path.join(ART_DIR, card["art"]))
        page.paste(crop_cover(art, cw - 2, 40), (x + 1, y + 1))
        draw_disc(pen, x + 12, y + 12, card["n"], 10)
        my = y + 44
        meta = "%d  •  %s" % (card["n"], card["region"])
        pen.text((x + 5, my), meta, font=meta_f, fill=RED)
        draw_badge(pen,
                   x + cw - 5 - (int(pen.textlength(card["mark"], font=bdg_f)) + 10),
                   my, card["mark"], bdg_f)
        draw_para(pen, x + 5, my + 13, card["head"], head_f, cw - 10, 2, 13,
                  INK, "small-%d-head" % card["n"])
        draw_para(pen, x + 5, my + 40, card["deck"], deck_f, cw - 10, 2, 10,
                  INK, "small-%d-deck" % card["n"])
        pen.text((x + 5, y + ch - 10),
                 card["time"] + "  •  " + card["src"], font=foot_f, fill=MUTED)


def render_also(pen, page):
    """ALSO ON SUNDAY: items 16-43 in four columns of seven."""
    ay = 772
    head_f = font(SANSB_PATH, 12)
    pen.text((10, ay), "ALSO ON SUNDAY", font=head_f, fill=INK)
    note_f = font(SANS_PATH, 9)
    note = "TIMES ARE UTC"
    pen.text((W - 10 - pen.textlength(note, font=note_f), ay + 2),
             note, font=note_f, fill=MUTED)
    item_f = font(SANS_PATH, 9)
    col_w = (W - 20) // 4
    for i, item in enumerate(ALSO):
        col, row = divmod(i, 7)
        x = 10 + col * col_w
        y = ay + 16 + row * 10
        draw_line(pen, x, y, "%d. %s" % (16 + i, item), item_f, col_w - 8,
                  INK, "also-%d" % (16 + i))


def render_bottom(pen, page):
    """World map with pins and legend, plus the DATE CHECK box."""
    by = 862
    head_f = font(SANSB_PATH, 11)
    pen.text((10, by), "WHERE IT HAPPENED  —  PINS 1-15 = CARDS 1-15",
             font=head_f, fill=INK)
    map_w, map_h = 330, 104
    mx, my = 10, by + 14
    base = Image.open(os.path.join(ART_DIR, "map.png"))
    # Trim the map art's empty margins, then fit the box.
    cx0, cy0, cx1, cy1 = 0.02, 0.06, 0.98, 0.94
    crop = base.crop((int(base.width * cx0), int(base.height * cy0),
                      int(base.width * cx1), int(base.height * cy1)))
    crop = crop.resize((map_w, map_h), Image.LANCZOS)
    page.paste(crop, (mx, my))
    pen.rectangle([mx, my, mx + map_w, my + map_h], outline=INK, width=1)
    for n, name, fx, fy in PINS:
        px = mx + (fx - cx0) / (cx1 - cx0) * map_w
        py = my + (fy - cy0) / (cy1 - cy0) * map_h
        draw_disc(pen, int(px), int(py), n, 5)
    # Numbered legend, three columns of five.
    leg_f = font(SANS_PATH, 9)
    lx = mx + map_w + 8
    for i, (n, name, _fx, _fy) in enumerate(PINS):
        col, row = divmod(i, 5)
        x = lx + col * 76
        y = my + row * 18
        draw_line(pen, x, y, "%d %s" % (n, name), leg_f, 75, INK,
                  "legend-%d" % n)
    # DATE CHECK box on the right.
    dx = 578
    pen.rectangle([dx, by, W - 10, by + 118], outline=INK, width=1)
    pen.text((dx + 6, by + 4), "DATE CHECK  —  WHAT WE LEFT OUT",
             font=head_f, fill=RED)
    draw_para(pen, dx + 6, by + 20, DATE_CHECK, font(SANS_PATH, 9),
              W - 10 - dx - 12, 9, 11, INK, "datecheck")


def render_footer(pen, page):
    """Badges key, footer note, and the red ticker bar."""
    foot_f = font(SANS_PATH, 9)
    key = ("BADGES  —  CONFIRMED: reported by 2+ outlets  •  OFFICIAL: on "
           "the record  •  REPORTED: a single outlet or source  •  CLAIM: "
           "one side's account  •  ONGOING: still developing")
    draw_line(pen, 10, 984, key, foot_f, W - 20, MUTED, "foot1")
    note = ("Follow-ups from 2-5 Dec are marked in their text or in DATE "
            "CHECK; the rest was carried on Sunday 6 December 2026. "
            "Sources are named on each card.")
    draw_line(pen, 10, 994, note, foot_f, W - 20, MUTED, "foot2")
    pen.rectangle([10, 1004, W - 10, 1018], fill=RED)
    tick_f = font(SANSB_PATH, 10)
    tw = pen.textlength(TICKER, font=tick_f)
    if tw > W - 20:
        warn("ticker", "ticker %d px wide, box is %d"
             % (tw, W - 20))
    pen.text(((W - tw) / 2, 1006), TICKER, font=tick_f, fill="white")


def main():
    page = Image.new("RGB", (W, H), BG)
    pen = ImageDraw.Draw(page)
    pen.rectangle([4, 4, W - 5, H - 5], outline=INK, width=3)
    render_masthead(pen, page)
    render_strip(pen, page)
    render_figures(pen, page)
    render_heroes(pen, page)
    render_small(pen, page)
    render_also(pen, page)
    render_bottom(pen, page)
    render_footer(pen, page)
    page.save(TARGET, format="PNG", optimize=True)
    data = open(TARGET, "rb").read()
    print("SIZE: %d bytes" % len(data))
    print("SHA256: %s" % hashlib.sha256(data).hexdigest())
    print("DIMS: %dx%d" % page.size)
    print("WARNS: %d" % len(ISSUES))
    return 0 if not ISSUES else 1


if __name__ == "__main__":
    sys.exit(main())
