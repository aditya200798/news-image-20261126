#!/usr/bin/env python3
"""Poster builder for the make.fun news-image-20261126 entry.

Draws "THE WORLD IN ONE PAGE - Thursday 26 November 2026" in the DUSK
style: a dark slate broadsheet carrying the 40 verified stories locked in
FINAL40_20261126.md (3 heroes, 12 grid cells, 25 ticker lines), a numbered
dot-grid world map, a UTC timeline, a numbers strip and a DATE CHECK box.
All artwork is original and drawn programmatically with Pillow.

Outputs poster_full.png (2048x2740 design render) and entry.png, the same
poster scaled to fit the competition's 1024x1024 / 1 MiB limits.

Pongkor lock check (build night, 26 Nov 2026): the AP wire syndicated by
the Bury Times (published 2026-11-26T08:21:47Z) still reads 16 bodies
recovered / at least 10 miners trapped / 325 personnel, quoting West Java
police spokesperson Hendra Rochmawan - the FINAL40 figures stand.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
DISPLAY_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

PAGE_W, PAGE_H = 2048, 2820
MARGIN = 56

# DUSK palette
SLATE = (21, 32, 43)          # page background #15202B
PANEL_BG = (31, 47, 61)       # hero / grid panels #1F2F3D
PANEL_EDGE = (110, 130, 145)  # panel lines #6E8291
GOLD = (217, 164, 65)         # #D9A441
IVORY = (240, 236, 224)       # headlines #F0ECE0
BODY = (198, 208, 216)        # body text #C6D0D8
FAINT = (165, 179, 190)       # attribution #A5B3BE
DIVIDER = (96, 116, 132)      # separators #607484
CORAL = (230, 120, 100)       # number tokens / strap #E67864
INK = (24, 24, 24)
WHITE = (255, 255, 255)
ALERT = (196, 70, 58)         # pins, CLAIM chip #C4463A
ALERT_DARK = (146, 32, 32)    # DATE CHECK header #922020
ALERT_EDGE = (200, 90, 80)    # DATE CHECK frame #C85A50

TAG_FILL = {
    "CONFIRMED": (38, 120, 112),   # #267870
    "OFFICIAL": (70, 110, 170),    # #466EAA
    "REPORTED": (178, 128, 44),    # #B2802C
    "CLAIM": (196, 70, 58),        # #C4463A
}

canvas = Image.new("RGB", (PAGE_W, PAGE_H), SLATE)
pen = ImageDraw.Draw(canvas)


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(txt, fnt):
    return pen.textlength(txt, font=fnt)


def wrap_lines(txt, fnt, max_w):
    """Greedy word wrap; returns the list of lines that fit max_w."""
    out, current = [], ""
    for word in txt.split():
        trial = (current + " " + word).strip()
        if text_w(trial, fnt) <= max_w:
            current = trial
        else:
            if current:
                out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def shrink_to_fit(txt, path, size, max_w, floor=12):
    """Largest font at or below size whose single line fits max_w."""
    s = size
    while s > floor and text_w(txt, font(path, s)) > max_w:
        s -= 1
    return font(path, s)


def tag_chip(x, y, label, size=21):
    fnt = font(SANS_BOLD, size)
    w = text_w(label, fnt) + 22
    pen.rounded_rectangle([x, y, x + w, y + size + 14], radius=6,
                          fill=TAG_FILL[label])
    pen.text((x + 11, y + 6), label, font=fnt, fill=WHITE)
    return w


def gold_badge(x, y, number, radius=21):
    pen.ellipse([x, y, x + 2 * radius, y + 2 * radius], fill=GOLD)
    label = str(number)
    fnt = font(SANS_BOLD, 24 if number < 10 else 20)
    pen.text((x + radius - text_w(label, fnt) / 2, y + radius - 13),
             label, font=fnt, fill=INK)


def tracked_line(cx, y, txt, fnt, fill, tracking=6):
    """Draw text centred on cx with extra space between characters."""
    widths = [text_w(ch, fnt) for ch in txt]
    total = sum(widths) + tracking * (len(txt) - 1)
    x = cx - total / 2
    for ch, w in zip(txt, widths):
        pen.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking


# ---------------------------------------------------------------- top bar
pen.rectangle([0, 0, PAGE_W, 64], fill=(10, 16, 22))
pen.rectangle([0, 64, PAGE_W, 68], fill=GOLD)
bar_f = font(SANS_BOLD, 29)
pen.text((MARGIN, 17), "THE WORLD IN ONE PAGE", font=bar_f, fill=WHITE)
centre = "40 STORIES · 6 REGIONS"
pen.text(((PAGE_W - text_w(centre, bar_f)) / 2, 17), centre,
         font=bar_f, fill=WHITE)
right = "EVERY STORY DATED THURSDAY 26 NOV"
pen.text((PAGE_W - MARGIN - text_w(right, bar_f), 17), right,
         font=bar_f, fill=WHITE)

# ---------------------------------------------------------------- masthead
masthead = "THURSDAY 26 NOVEMBER 2026"
mf = shrink_to_fit(masthead, DISPLAY_BOLD, 104,
                   PAGE_W - 2 * MARGIN - 6 * len(masthead))
tracked_line(PAGE_W / 2, 92, masthead, mf, GOLD, tracking=6)
pen.rectangle([MARGIN, 218, PAGE_W - MARGIN, 224], fill=GOLD)
pen.rectangle([MARGIN, 230, PAGE_W - MARGIN, 233], fill=PANEL_EDGE)

# ---------------------------------------------------------------- strap
strap = ("Macy's 100th parade postponed, first time ever - EU leaders "
         "clash over EUR 1.582 trillion - Pongkor toll rises to 16")
sf = shrink_to_fit(strap, SERIF, 37, PAGE_W - 2 * MARGIN)
pen.text(((PAGE_W - text_w(strap, sf)) / 2, 246), strap, font=sf, fill=CORAL)

# ---------------------------------------------------------------- region bar
region_segments = [
    ("ASIA-PACIFIC 16", (38, 110, 104)),    # teal #266E68
    ("EUROPE 8", (138, 109, 59)),           # ochre #8A6D3B
    ("AMERICAS 7", (150, 52, 46)),          # red #96342E
    ("MIDDLE EAST 4", (186, 96, 44)),       # orange #BA602C
    ("AFRICA 1", (110, 84, 140)),           # purple #6E548C
    ("MARKETS & SPORT 4", (70, 110, 170)),  # blue #466EAA
]
seg_w = (PAGE_W - 2 * MARGIN) / len(region_segments)
for i, (label, colour) in enumerate(region_segments):
    x0 = MARGIN + i * seg_w
    pen.rectangle([x0, 300, x0 + seg_w - 4, 348], fill=colour)
    rf = shrink_to_fit(label, SANS_BOLD, 28, seg_w - 24, floor=16)
    pen.text((x0 + (seg_w - 4 - text_w(label, rf)) / 2, 310), label,
             font=rf, fill=WHITE)

# ---------------------------------------------------------------- timeline
timeline_text = (
    "08:00 Kyiv counts 87 of 113 drones downed · 09:38 Long March 2D "
    "lifts Yaogan-49 from Xichang · 12:08 Progress MS-36 docks at the "
    "ISS · 22:00 Spain's four leaders debate at Tres Cantos")
pen.rectangle([MARGIN, 364, MARGIN + 232, 428], fill=GOLD)
pen.text((MARGIN + 13, 384), "THE DAY IN UTC", font=font(SANS_BOLD, 23),
         fill=INK)
tl_f = font(SANS, 23)
tl_y = 368
for line in wrap_lines(timeline_text, tl_f, PAGE_W - 2 * MARGIN - 254)[:2]:
    pen.text((MARGIN + 250, tl_y), line, font=tl_f, fill=IVORY)
    tl_y += 28

# ---------------------------------------------------------------- numbers strip
numbers = [
    ("3.25%", "BANK OF KOREA RATE"),
    ("77,000", "UK NET MIGRATION"),
    ("EUR 1.582tn", "EU BUDGET AT STAKE"),
    ("57,499.16", "NIKKEI CLOSE"),
    ("$60,600", "BITCOIN BACK OVER 60K"),
    ("$94.71", "BRENT CRUDE"),
    ("87 OF 113", "DRONES DOWNED"),
    ("31", "CAIRO TOLL CONFIRMED"),
]
NUM_Y = 448
cell_w = (PAGE_W - 2 * MARGIN) / len(numbers)
for i, (big, label) in enumerate(numbers):
    x0 = MARGIN + i * cell_w
    if i:
        pen.line([x0, NUM_Y + 6, x0, NUM_Y + 84], fill=DIVIDER, width=2)
    bf = shrink_to_fit(big, SERIF_BOLD, 50, cell_w - 16)
    pen.text((x0 + (cell_w - text_w(big, bf)) / 2, NUM_Y), big,
             font=bf, fill=IVORY)
    lf = shrink_to_fit(label, SANS_BOLD, 19, cell_w - 12, floor=13)
    pen.text((x0 + (cell_w - text_w(label, lf)) / 2, NUM_Y + 62), label,
             font=lf, fill=FAINT)
pen.line([MARGIN, NUM_Y + 100, PAGE_W - MARGIN, NUM_Y + 100],
         fill=DIVIDER, width=3)

# ---------------------------------------------------------------- heroes
HERO_Y, HERO_H = 572, 452
HERO_W = (PAGE_W - 2 * MARGIN - 2 * 20) / 3


def paint_parade(x, y, w, h):
    """Deflated parade balloon sagging over a windy street."""
    pen.rectangle([x, y, x + w, y + h], fill=(58, 74, 96))
    pen.rectangle([x, y + h - 40, x + w, y + h], fill=(38, 44, 54))
    # wind streaks
    for wy, wl in [(26, 120), (48, 80), (20, 60)]:
        pen.line([x + 24, y + wy, x + 24 + wl, y + wy],
                 fill=(170, 190, 205), width=3)
        pen.line([x + w - 40 - wl, y + wy + 14, x + w - 40, y + wy + 14],
                 fill=(170, 190, 205), width=3)
    # sagging balloon: a round balloon slumped low, half deflated
    bx, by = x + w * 0.50, y + h * 0.54
    pen.ellipse([bx - 118, by - 62, bx + 118, by + 34], fill=(196, 70, 58))
    pen.ellipse([bx - 118, by - 62, bx - 10, by + 34], fill=(214, 92, 74))
    pen.arc([bx - 118, by - 62, bx + 118, by + 34], 200, 320,
            fill=(150, 45, 36), width=4)
    pen.polygon([(bx - 12, by + 32), (bx + 12, by + 32), (bx, by + 48)],
                fill=(150, 45, 36))
    for dx in (-84, -30, 30, 84):
        pen.line([bx + dx, by + 36, bx + dx * 0.55, y + h - 40],
                 fill=(220, 220, 220), width=3)
        hx = bx + dx * 0.55
        pen.ellipse([hx - 6, y + h - 52, hx + 6, y + h - 40], fill=INK)
    pen.rectangle([x + 14, y + 10, x + 216, y + 48], fill=ALERT_DARK)
    pen.text((x + 28, y + 17), "POSTPONED", font=font(SANS_BOLD, 25),
             fill=WHITE)
    pen.text((x + w - 196, y + h - 36), "100TH PARADE",
             font=font(SANS_BOLD, 22), fill=WHITE)


def paint_eu_clash(x, y, w, h):
    """Ring of gold stars over a split budget bar."""
    pen.rectangle([x, y, x + w, y + h], fill=(24, 44, 92))
    cx, cy, r = x + w * 0.28, y + h * 0.50, 42
    for k in range(12):
        ang = math.radians(k * 30 - 90)
        sx, sy = cx + r * math.cos(ang), cy + r * math.sin(ang)
        pen.ellipse([sx - 7, sy - 7, sx + 7, sy + 7], fill=GOLD)
    pen.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], outline=GOLD, width=3)
    # split bar: budget block cracked by a lightning gap
    bx, by, bw, bh = x + w * 0.52, y + h * 0.30, w * 0.42, 58
    pen.rectangle([bx, by, bx + bw * 0.46, by + bh], fill=(70, 110, 170))
    pen.rectangle([bx + bw * 0.56, by, bx + bw, by + bh], fill=(150, 52, 46))
    pen.polygon([(bx + bw * 0.46, by), (bx + bw * 0.56, by + 16),
                 (bx + bw * 0.47, by + 30), (bx + bw * 0.57, by + 44),
                 (bx + bw * 0.46, by + bh), (bx + bw * 0.56, by + bh),
                 (bx + bw * 0.50, by + 30), (bx + bw * 0.58, by + 12)],
                fill=(24, 44, 92))
    pen.text((x + w - 150, y + 12), "BRUSSELS", font=font(SANS_BOLD, 22),
             fill=(170, 195, 230))


def paint_pongkor(x, y, w, h):
    """Flooded mine shaft cross-section with rescue ropes."""
    pen.rectangle([x, y, x + w, y + h], fill=(96, 78, 56))
    pen.rectangle([x, y, x + w, y + 34], fill=(70, 96, 64))
    # twin shafts
    for sx in (w * 0.34, w * 0.60):
        pen.rectangle([x + sx - 26, y + 34, x + sx + 26, y + h],
                      fill=(40, 32, 24))
        pen.rectangle([x + sx - 26, y + h - 44, x + sx + 26, y + h],
                      fill=(43, 84, 118))
        pen.line([x + sx, y + 40, x + sx, y + h - 50],
                 fill=(230, 200, 120), width=4)
        pen.ellipse([x + sx - 8, y + h - 66, x + sx + 8, y + h - 50],
                    fill=(255, 160, 60))
    pen.line([x + 14, y + h - 44, x + w - 14, y + h - 44],
             fill=(90, 140, 180), width=3)
    pen.rectangle([x + 14, y + 10, x + 196, y + 46], fill=INK)
    pen.text((x + 26, y + 16), "325 RESCUERS", font=font(SANS_BOLD, 22),
             fill=WHITE)
    deep_f = font(SANS_BOLD, 20)
    pen.text((x + w - 14 - text_w("+/-100 M DEEP", deep_f), y + h - 36),
             "+/-100 M DEEP", font=deep_f, fill=WHITE)


hero_painters = [paint_parade, paint_eu_clash, paint_pongkor]
hero_stories = [
    (1, "AMERICAS - THANKSGIVING", "CONFIRMED",
     "MACY'S 100TH PARADE POSTPONED - FIRST TIME EVER",
     "Coastal storm moves it to Saturday 08:30 ET; balloons deflated "
     "Wed night; gusts to 65 mph.",
     "NEW YORK - AP"),
    (2, "EUROPE - SUMMIT", "REPORTED",
     "EU LEADERS CLASH OVER EUR 1.582 TRILLION BUDGET",
     "2028-34 budget plus a EUR 45bn Ukraine loan opposed by 4 states; "
     "deal eyed 17-18 Dec.",
     "BRUSSELS - Reuters"),
    (3, "ASIA-PACIFIC - DISASTER", "CONFIRMED",
     "PONGKOR: 16 DEAD, 10 STILL TRAPPED IN FLOODED GOLD MINE",
     "325 rescuers work two shafts +/-100 m down; 37 went underground "
     "Monday, 11 escaped.",
     "PONGKOR, BOGOR - AP"),
]
for idx, (num, region, tag, headline, sub, source) in enumerate(hero_stories):
    x0 = MARGIN + idx * (HERO_W + 20)
    pen.rectangle([x0, HERO_Y, x0 + HERO_W, HERO_Y + HERO_H], fill=PANEL_BG)
    pen.rectangle([x0, HERO_Y, x0 + HERO_W, HERO_Y + HERO_H],
                  outline=PANEL_EDGE, width=3)
    hero_painters[idx](x0 + 3, HERO_Y + 3, HERO_W - 6, 148)
    badge_y = HERO_Y + 162
    gold_badge(x0 + 14, badge_y, num)
    pen.text((x0 + 66, badge_y + 7), region, font=font(SANS_BOLD, 22),
             fill=FAINT)
    chip_w = text_w(tag, font(SANS_BOLD, 21)) + 22
    tag_chip(x0 + HERO_W - 14 - chip_w, badge_y, tag)
    head_f = font(SERIF_BOLD, 34)
    yy = badge_y + 52
    for line in wrap_lines(headline, head_f, HERO_W - 28)[:3]:
        pen.text((x0 + 14, yy), line, font=head_f, fill=IVORY)
        yy += 41
    sub_f = font(SANS, 24)
    room = max(1, (HERO_Y + HERO_H - 44 - yy) // 31)
    for line in wrap_lines(sub, sub_f, HERO_W - 28)[:room]:
        pen.text((x0 + 14, yy + 2), line, font=sub_f, fill=BODY)
        yy += 31
    pen.text((x0 + 14, HERO_Y + HERO_H - 34), source, font=font(SANS, 21),
             fill=FAINT)

# ---------------------------------------------------------------- grid of 12
GRID_Y = HERO_Y + HERO_H + 24
GRID_W = (PAGE_W - 2 * MARGIN - 3 * 16) / 4
GRID_H = 232

grid_stories = [
    (4, "3.25%", "OFFICIAL",
     "BANK OF KOREA HIKES TO 3.25%, LIFTS GROWTH OUTLOOK",
     "Third 25bp hike since July, vote 5-2; 2026 growth up 3.3% to "
     "3.9% on chip exports.",
     "SEOUL - BoK - Reuters"),
    (5, "+0.86%", "CONFIRMED",
     "ASIA SHARES REBOUND FROM WEDNESDAY'S ROUT",
     "Nikkei 57,499.16 (+0.86%); KOSPI 4,711.21 (+0.29%); TAIEX +2.5%; "
     "ASX +0.82%.",
     "TOKYO - SEOUL - Kyodo - AP"),
    (6, "77,000", "OFFICIAL",
     "UK NET MIGRATION FALLS TO 77,000 - LOWEST SINCE 1997",
     "Year to June 2026, down from 204,000; lowest ex-Covid since 1997.",
     "LONDON - ONS - Reuters"),
    (7, "CCyB 2%", "OFFICIAL",
     "BANK OF ENGLAND WARNS AI VALUATIONS REMAIN STRETCHED",
     "Nov FSR: AI financing complex, circular, opaque; CCyB held 2%; "
     "capital review opens.",
     "LONDON - BoE FSR"),
    (8, "31 DEAD", "CONFIRMED",
     "CAIRO TANKER INFERNO: TOLL CONFIRMED AT 31",
     "Ring Road, Warraq: 31 dead, 21 hurt; DNA ID ordered; 2 dozen+ "
     "vehicles burnt.",
     "CAIRO - Reuters - AP"),
    (9, "87 DOWN", "REPORTED",
     "RUSSIA FIRES MISSILES AND 113 DRONES; 87 DOWNED",
     "Iskander-M, Zircon, S-400 + 113 drones overnight; hits at 20 "
     "locations.",
     "KYIV - Ukrainian Air Force"),
    (10, "65 MPH", "CONFIRMED",
     "THANKSGIVING NOR'EASTER SLAMS THE EAST COAST",
     "Gusts 62-65 mph; rain to 7 in. in N. Carolina; flooding Georgia "
     "to Long Island.",
     "US EAST COAST - NWS - AP"),
    (11, "$240BN", "REPORTED",
     "ASEAN+3 LAUNCH DIGITAL-PAYMENTS TALKS IN KYOTO",
     "Deputies agree cross-border payments group under the $240bn "
     "Chiang Mai net.",
     "KYOTO - Reuters"),
    (12, "+12.2%", "OFFICIAL",
     "AUSTRALIA BUSINESS INVESTMENT SURGES 12.2%",
     "Private capex A$59.5bn in Q3, biggest since 2011, vs +4.4% "
     "forecast.",
     "CANBERRA - ABS - Reuters"),
    (13, "UP TO 18%", "REPORTED",
     "INDONESIA REVIEWS PROPOSED US TARIFFS OF UP TO 18%",
     "Section 301 proposal, not yet in force; Jakarta seeks "
     "exemptions; Jan hearing.",
     "JAKARTA - Reuters"),
    (14, "4 LEADERS", "CONFIRMED",
     "SPAIN'S FOUR LEADERS FACE OFF IN ONLY FOUR-WAY DEBATE",
     "Sanchez, Feijoo, Abascal, Colau, 22:00; polls PP 30.9%, PSOE "
     "28.9%, Vox 18.2%.",
     "MADRID - EFE"),
    (15, "+1.2%", "CONFIRMED",
     "HANG SENG SNAPS SEVEN-SESSION SLIDE; SENSEX HIGHER",
     "Hang Seng 22,226.88; Sensex 84,328.59 (+0.46%); Nifty 25,884.50 "
     "(+0.25%).",
     "HONG KONG - MUMBAI - Xinhua"),
]
for idx, (num, token, tag, headline, sub, source) in enumerate(grid_stories):
    cx = MARGIN + (idx % 4) * (GRID_W + 16)
    cy = GRID_Y + (idx // 4) * (GRID_H + 12)
    pen.rectangle([cx, cy, cx + GRID_W, cy + GRID_H], fill=PANEL_BG)
    pen.rectangle([cx, cy, cx + GRID_W, cy + GRID_H], outline=PANEL_EDGE,
                  width=2)
    gold_badge(cx + 12, cy + 12, num, radius=19)
    token_f = shrink_to_fit(token, SERIF_BOLD, 37, GRID_W - 190)
    pen.text((cx + 62, cy + 10), token, font=token_f, fill=CORAL)
    chip_w = text_w(tag, font(SANS_BOLD, 18)) + 18
    tag_chip(cx + GRID_W - 12 - chip_w, cy + 14, tag, size=18)
    # headline: shrink until it wraps to at most two lines
    size = 28
    while size > 20:
        head_f = font(SERIF_BOLD, size)
        if len(wrap_lines(headline, head_f, GRID_W - 24)) <= 2:
            break
        size -= 2
    yy = cy + 58
    for line in wrap_lines(headline, head_f, GRID_W - 24)[:2]:
        pen.text((cx + 12, yy), line, font=head_f, fill=IVORY)
        yy += size + 6
    sub_f = font(SANS, 21)
    room = max(1, (cy + GRID_H - 36 - yy) // 27)
    for line in wrap_lines(sub, sub_f, GRID_W - 24)[:room]:
        pen.text((cx + 12, yy + 4), line, font=sub_f, fill=BODY)
        yy += 27
    src_f = shrink_to_fit(source, SANS, 18, GRID_W - 24, floor=12)
    pen.text((cx + 12, cy + GRID_H - 28), source, font=src_f, fill=FAINT)

# ---------------------------------------------------------------- map + ticker
BAND_Y = GRID_Y + 3 * GRID_H + 2 * 12 + 24
pen.text((MARGIN, BAND_Y), "WHERE IT HAPPENED", font=font(SANS_BOLD, 27),
         fill=IVORY)
pen.text((MARGIN + 330, BAND_Y + 4), "pins carry story numbers 1-15",
         font=font(SANS, 21), fill=FAINT)

WORLD_ROWS = [
    "",
    "   ###              ##   #############################################          ",
    "  ########  ##    ####  ############################################           ",
    " ##########       ##################################################  ##       ",
    "  #########  ##   ################################################             ",
    "   ########       ###  ##########################################               ",
    "    ######       ###### #######################################                ",
    "     #####        #############################################   #            ",
    "      ####   ##    ##########################################                  ",
    "      ###   #####   ########################################                   ",
    "      ###    ####    ######################################  ##                ",
    "       ##     ##  #   ####################################  ####               ",
    "       ##          ## ##################################    ##                 ",
    "       ##           ##################################                         ",
    "       ##           #################################      ##                  ",
    "                    ###############################       ###                  ",
    "                    ##############################        #####                ",
    "                     ############################          ###                 ",
    "      #               ##########################            #                  ",
    "     ###               ########################             ##                 ",
    "     ####               ######################              ###                ",
    "      ####               ####################               ####               ",
    "      #####               ##################                 ##                ",
    "       ####                ################                 #####              ",
    "       #####                ##############                ########             ",
    "        ####                 ############               ##########            ",
    "        #####                 ##########                 ########             ",
    "         ####                  ########                   ######              ",
    "         ###                    ######                     ####               ",
    "          ##                     ####                      ##                 ",
    "          #                      ##                        #####              ",
    "                                                            ###               ",
    "                                                             #                ",
]
MAP_X, MAP_Y = MARGIN, BAND_Y + 46
PITCH = 9.3
for row_i, row in enumerate(WORLD_ROWS):
    for col_i, mark in enumerate(row):
        if mark == "#":
            px = MAP_X + col_i * PITCH
            py = MAP_Y + row_i * PITCH
            pen.ellipse([px, py, px + 5, py + 5], fill=(96, 120, 138))

PIN_SPOTS = {1: (24, 10), 2: (44, 8), 3: (67, 22), 4: (69, 9), 5: (75, 10),
             6: (40, 7), 7: (42, 9), 8: (48, 15), 9: (49, 8), 10: (26, 12),
             11: (72, 13), 12: (79, 25), 13: (64, 19), 14: (40, 11),
             15: (68, 14)}
for num, (col_i, row_i) in PIN_SPOTS.items():
    px = MAP_X + col_i * PITCH
    py = MAP_Y + row_i * PITCH
    pen.ellipse([px - 13, py - 13, px + 13, py + 13], fill=ALERT,
                outline=WHITE, width=2)
    label = str(num)
    pf = font(SANS_BOLD, 15 if num < 10 else 13)
    pen.text((px - text_w(label, pf) / 2, py - 8), label, font=pf, fill=WHITE)

pin_legend = ("1 New York · 2 Brussels · 3 Pongkor · 4 Seoul · 5 Tokyo · "
              "6-7 London · 8 Cairo · 9 Kyiv · 10 US East Coast · "
              "11 Kyoto · 12 Sydney · 13 Jakarta · 14 Madrid · "
              "15 Hong Kong")
legend_f = font(SANS, 20)
ly = MAP_Y + 33 * PITCH + 16
for line in wrap_lines(pin_legend, legend_f, 800):
    pen.text((MARGIN, ly), line, font=legend_f, fill=BODY)
    ly += 26

TICK_X = MARGIN + 852
pen.rectangle([TICK_X - 22, BAND_Y + 2, TICK_X - 22, BAND_Y + 640],
              fill=DIVIDER, width=2)
pen.text((TICK_X, BAND_Y), "ALSO ON THURSDAY - 25 MORE STORIES",
         font=font(SANS_BOLD, 27), fill=IVORY)
ticker_lines = [
    (16, "CPTPP, ASEAN & EU trade chiefs meet in Hanoi (Reuters)"),
    (17, "China welcomes EU delisting of Yusha Group (Xinhua)"),
    (18, "Sen. Blyth quits Liberals for One Nation (AAP/ABC)"),
    (19, "Virgin Australia staff strike at 4 airports (ABC)"),
    (20, "Tasmania fire: 6 homes, 14,000 ha, Flinders Is. (AAP)"),
    (21, "Progress MS-36 docks at ISS, 2,427 kg (TASS)"),
    (22, "Long March 2D lifts Yaogan-49 group (Xichang)"),
    (23, "Brent crude $94.71 on Hormuz mine fears (Reuters)"),
    (24, "Projectile by tanker W of Dubai; crew safe (UKMTO)"),
    (25, "IRGC: 2 tankers hit mines - unverified (Reuters)"),
    (26, "Israeli drone strike kills 3 in Gaza City (Anadolu)"),
    (27, "Israeli strikes hit 6 sites in S. Lebanon (NNA)"),
    (28, "Bitcoin near $60,600 in thin holiday trade"),
    (29, "Gold $3,591 after plunge below $3,500 (Reuters)"),
    (30, "Ottawa unveils AI compute measures (Canada)"),
    (31, "CGT marches in Buenos Aires on health funding"),
    (32, "Chile farewells actress Delfina Guzman, 98"),
    (33, "NFL: Bears-Lions, Eagles-Cowboys, Chiefs-Bills"),
    (34, "Strasbourg: COP31 & AI-governance votes (EP)"),
    (35, "Mumbai beat Uttarakhand by 86 runs, 209-123 (IANS)"),
    (36, "ACL Two: Shenhua 7-1 Tampines; Gangwon 3-2 (AFC)"),
    (37, "Norse Atlantic halts flights, bankruptcy risk (Reuters)"),
    (38, "Norrie beats Struff; GB lead Germany (Reuters)"),
    (39, "Philadelphia parade TV-only in storm (6abc)"),
    (40, "Swiss Bitcoin ETF BBIT debuts on SIX (SIX)"),
]
COL_W = (PAGE_W - MARGIN - TICK_X - 16) / 2
for k, (num, line) in enumerate(ticker_lines):
    col = 0 if k < 13 else 1
    row_i = k if k < 13 else k - 13
    x0 = TICK_X + col * (COL_W + 16)
    y0 = BAND_Y + 52 + row_i * 44
    pen.ellipse([x0, y0 - 1, x0 + 30, y0 + 29], fill=GOLD)
    label = str(num)
    nf = font(SANS_BOLD, 15)
    pen.text((x0 + 15 - text_w(label, nf) / 2, y0 + 3), label, font=nf,
             fill=INK)
    line_f = shrink_to_fit(line, SANS, 22, COL_W - 44, floor=14)
    pen.text((x0 + 40, y0 + 1), line, font=line_f, fill=(216, 222, 226))

# ---------------------------------------------------------------- date check
CHECK_Y = BAND_Y + 684
pen.rectangle([MARGIN, CHECK_Y, PAGE_W - MARGIN, CHECK_Y + 150],
              outline=ALERT_EDGE, width=3)
pen.rectangle([MARGIN, CHECK_Y, MARGIN + 216, CHECK_Y + 46], fill=ALERT_DARK)
pen.text((MARGIN + 16, CHECK_Y + 8), "DATE CHECK", font=font(SANS_BOLD, 26),
         fill=WHITE)
pen.text((MARGIN + 234, CHECK_Y + 11),
         "Stories left out because they happened on other days - checked, "
         "not counted:",
         font=font(SANS, 22), fill=(232, 150, 135))
check_lines = [
    "Mon 2 Nov: the Sudan blackout story doing the rounds is 24 days "
    "old - not Thursday news",
    "Wed 25 Nov: Indonesia names nickel suspects · SecondStreet "
    "waiting-list deaths released · Brazil 'will not yield'",
    "Not confirmed Thu: an ECB president pick · a Sheinbaum statement - "
    "no Thursday-dated Reuters/AP source for either",
]
check_f = font(SANS, 22)
yy = CHECK_Y + 60
for line in check_lines:
    pen.text((MARGIN + 14, yy), line, font=check_f, fill=BODY)
    yy += 29

# ---------------------------------------------------------------- legend + footer
FOOT_Y = CHECK_Y + 168
legend_line = ("CONFIRMED = named source / official release   OFFICIAL = "
               "government or agency statement   REPORTED = reported, "
               "single-outlet or roundup   CLAIM = one side's account")
pen.text((MARGIN, FOOT_Y),
         legend_line,
         font=shrink_to_fit(legend_line, SANS_BOLD, 21, PAGE_W - 2 * MARGIN),
         fill=IVORY)
footer_text = ("Every story here happened, or was first reported, on "
               "Thursday 26 November 2026, as the named outlets reported "
               "it. Map pins 1-15 match the hero and grid stories. All "
               "drawings are original programmatic art, drawn in code for "
               "this entry.")
yy = FOOT_Y + 32
for line in wrap_lines(footer_text, font(SANS, 21), PAGE_W - 2 * MARGIN):
    pen.text((MARGIN, yy), line, font=font(SANS, 21), fill=BODY)
    yy += 27
signoff = "THE WORLD IN ONE PAGE · Thursday 26 November 2026 · 40 stories"
sign_f = shrink_to_fit(signoff, SANS_BOLD, 24, PAGE_W - 2 * MARGIN)
pen.text(((PAGE_W - text_w(signoff, sign_f)) / 2, yy + 8), signoff,
         font=sign_f, fill=GOLD)

# ---------------------------------------------------------------- save
full_path = os.path.join(HERE, "poster_full.png")
canvas.save(full_path)
scale = min(1024 / PAGE_W, 1024 / PAGE_H)
shipped = canvas.resize((round(PAGE_W * scale), round(PAGE_H * scale)),
                        Image.LANCZOS)
entry_path = os.path.join(HERE, "entry.png")
shipped.save(entry_path, optimize=True)
print("full:", canvas.size, os.path.getsize(full_path), "bytes")
print("entry:", shipped.size, os.path.getsize(entry_path), "bytes")
