#!/usr/bin/env python3
"""Render entry.png for news-image-20261205 r5.

One-page newspaper front page: THE WORLD TODAY, Saturday 5 December 2026.
Pillow only, no network, no clock, no randomness, deterministic.
Run: python3 render.py  -> writes entry.png next to this script.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (246, 241, 227)
NAVY = (18, 38, 74)
DARKNAVY = (12, 26, 54)
RED = (178, 34, 34)
BRIGHTRED = (198, 40, 40)
GOLD = (201, 162, 39)
PALEGOLD = (238, 226, 188)
GREY = (90, 90, 90)
LIGHTGREY = (120, 120, 120)
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
OCEAN = (168, 208, 226)
TAN = (208, 178, 138)
TANEDGE = (170, 140, 100)
GREEN = (34, 139, 34)
AMBER = (160, 110, 20)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill, lh):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def circle_num(d, cx, cy, r, n, fill=BRIGHTRED, txt=WHITE, size=12):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=WHITE, width=1)
    f = font(SANS_B, size)
    tw = f.getlength(str(n))
    d.text((cx - tw / 2, cy - size / 2 - 1), str(n), font=f, fill=txt)


def badge(d, x_right, y, text, fill):
    f = font(SANS_B, 10)
    tw = f.getlength(text)
    bw, bh = int(tw) + 14, 18
    x0 = x_right - bw
    d.rounded_rectangle([x0, y, x_right, y + bh], radius=4, fill=fill)
    d.text((x0 + 7, y + 3), text, font=f, fill=WHITE)
    return x0


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 52))
    # stars
    for sx, sy in [(18, 14), (52, 8), (96, 20), (150, 10), (210, 16), (260, 8),
                   (300, 22), (40, 34), (180, 30), (240, 34)]:
        d.ellipse([x + sx - 1, y + sy - 1, x + sx + 1, y + sy + 1], fill=(220, 220, 240))
    # skyline silhouettes
    import math as _m
    buildings = [(0, 62, 46, 132), (48, 48, 40, 132), (90, 70, 52, 132),
                 (144, 44, 44, 132), (190, 66, 48, 132), (240, 52, 40, 132),
                 (282, 74, 36, 132)]
    for bx, by, bw, bh in buildings:
        d.rectangle([x + bx, y + by, x + bx + bw, y + h], fill=(26, 38, 74))
        for wy in range(y + by + 8, y + h - 6, 12):
            for wx in range(bx + 6, bx + bw - 6, 12):
                if (wx * 7 + wy * 3) % 5 != 0:
                    d.rectangle([x + wx, wy, x + wx + 5, wy + 6], fill=(255, 214, 90))
    # golden dome
    d.ellipse([x + 138, y + 28, x + 196, y + 62], fill=(212, 175, 55))
    d.rectangle([x + 165, y + 12, x + 169, y + 30], fill=(212, 175, 55))
    d.ellipse([x + 163, y + 8, x + 171, y + 16], fill=(212, 175, 55))
    # missile trails: three diagonal white-gold lines with red dots
    for (x1, y1, x2, y2) in [(30, 96, 120, 18), (110, 108, 210, 26), (190, 100, 290, 30)]:
        d.line([x + x1, y + y1, x + x2, y + y2], fill=(255, 240, 180), width=3)
        d.ellipse([x + x2 - 4, y + y2 - 4, x + x2 + 4, y + y2 + 4], fill=(220, 50, 50))
    # orange impact glow at base
    for r, col in [(46, (255, 140, 40)), (34, (255, 170, 60)), (22, (255, 200, 90))]:
        d.ellipse([x + 60 - r, y + h - 18 - r // 2, x + 60 + r, y + h - 18 + r // 2], fill=col)
    d.rectangle([x, y + h - 4, x + w, y + h], fill=(10, 16, 36))


def scene_beijing(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(178, 214, 235))
    # orange sun
    d.ellipse([x + w - 62, y + 10, x + w - 22, y + 50], fill=(240, 140, 40))
    # clouds
    for cx, cy, cw in [(20, 16, 70), (120, 26, 90), (220, 12, 60)]:
        d.ellipse([x + cx, y + cy, x + cx + cw, y + cy + 18], fill=WHITE)
        d.ellipse([x + cx + 12, y + cy - 8, x + cx + cw - 12, y + cy + 10], fill=WHITE)
    # Great Hall: red building, golden roof, white columns
    d.polygon([(x + 70, y + 62), (x + 248, y + 62), (x + 232, y + 44), (x + 86, y + 44)],
              fill=(212, 175, 55))
    d.rectangle([x + 76, y + 62, x + 242, y + 104], fill=(178, 34, 34))
    d.rectangle([x + 76, y + 62, x + 242, y + 68], fill=(150, 26, 26))
    for cx in range(92, 240, 22):
        d.rectangle([x + cx, y + 70, x + cx + 8, y + 102], fill=WHITE)
    d.rectangle([x + 150, y + 82, x + 168, y + 104], fill=(90, 20, 20))
    # green armoured train along the bottom
    d.rectangle([x, y + h - 24, x + w, y + h - 6], fill=(34, 110, 60))
    d.rectangle([x, y + h - 24, x + w, y + h - 20], fill=(60, 150, 85))
    for wx in range(10, w - 14, 26):
        d.rectangle([x + wx, y + h - 18, x + wx + 14, y + h - 10], fill=(220, 235, 255))
    for wx in range(24, w - 10, 52):
        d.ellipse([x + wx - 5, y + h - 6, x + wx + 5, y + h + 2], fill=(30, 30, 30))


def scene_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 28, 58))
    # falling candlestick chart
    tops = [18, 30, 44, 58, 74, 90]
    bw = 22
    for i, top in enumerate(tops):
        cx = x + 18 + i * 42
        col = (60, 180, 90) if i % 3 == 0 else (220, 60, 60)
        d.line([cx + bw // 2, y + top - 8, cx + bw // 2, y + top + 34], fill=col, width=2)
        d.rectangle([cx, y + top, cx + bw, y + top + 26], fill=col)
    # red downward arrow
    d.line([x + 20, y + 14, x + 210, y + 92], fill=(230, 60, 60), width=4)
    d.polygon([(x + 210, y + 92), (x + 186, y + 84), (x + 200, y + 108)], fill=(230, 60, 60))
    # large gold coin with white B at top right
    d.ellipse([x + w - 92, y + 8, x + w - 16, y + 84], fill=(212, 175, 55), outline=(150, 115, 30), width=3)
    d.ellipse([x + w - 84, y + 16, x + w - 24, y + 76], fill=(232, 196, 80))
    bf = font(SANS_B, 44)
    d.text((x + w - 66, y + 20), "B", font=bf, fill=WHITE)
    # labels
    d.text((x + 16, y + h - 46), "$45,600", font=font(SANS_B, 22), fill=WHITE)
    d.text((x + 16, y + h - 20), "-13.6%", font=font(SANS_B, 16), fill=(240, 90, 90))


def hero(d, x, y, w, num, kicker, scene_fn, headline, deck, source, badge_text, badge_fill, why):
    # scene
    scene_fn(d, x, y, w, 132)
    # numbered circle + kicker
    circle_num(d, x + 12, y + 148, 10, num, size=11)
    d.text((x + 28, y + 140), kicker, font=font(SANS_B, 13), fill=NAVY)
    # headline (max 3 lines)
    hf = font(SERIF_B, 16)
    hlines = wrap(headline, hf, w - 8)[:3]
    yy = draw_lines(d, hlines, x + 4, y + 162, hf, BLACK, 19)
    # deck (2 lines)
    df = font(SANS, 12)
    dlines = wrap(deck, df, w - 8)[:2]
    draw_lines(d, dlines, x + 4, yy + 4, df, (50, 50, 50), 15)
    # source bottom left, badge bottom right
    sy = y + 244
    d.text((x + 4, sy), "Source: " + source, font=font(SANS, 10), fill=GREY)
    badge(d, x + w - 4, sy - 2, badge_text, badge_fill)
    # WHY IT MATTERS box below panel
    wy = y + 266
    d.rectangle([x, wy, x + w, wy + 42], fill=PALEGOLD)
    d.rectangle([x, wy, x + 5, wy + 42], fill=BRIGHTRED)
    wf = font(SANS_B, 10)
    d.text((x + 12, wy + 4), "WHY IT MATTERS", font=wf, fill=RED)
    wlines = wrap(why, font(SANS, 10), w - 20)[:2]
    draw_lines(d, wlines, x + 12, wy + 18, font(SANS, 10), (40, 40, 40), 12)
    return wy + 42


def card(d, x, y, w, h, num, kicker, headline, deck, source):
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=(200, 195, 180), width=1)
    circle_num(d, x + 13, y + 14, 9, num, size=10)
    d.text((x + 26, y + 7), kicker, font=font(SANS_B, 11), fill=RED)
    hf = font(SERIF_B, 11)
    hlines = wrap(headline, hf, w - 16)[:3]
    yy = draw_lines(d, hlines, x + 8, y + 28, hf, BLACK, 13)
    df = font(SANS, 10)
    dlines = wrap(deck, df, w - 16)[:2]
    draw_lines(d, dlines, x + 8, yy + 2, df, (60, 60, 60), 12)
    d.text((x + 8, y + h - 14), "Source: " + source, font=font(SANS, 9), fill=GREY)


def map_lonlat(lon, lat, mx, my, mw, mh):
    px = mx + (lon + 180.0) / 360.0 * mw
    py = my + (90.0 - lat) / 180.0 * mh
    return (px, py)


def draw_map(d, mx, my, mw, mh):
    d.rectangle([mx, my, mx + mw, my + mh], fill=OCEAN, outline=NAVY, width=1)
    # faint gridlines
    for lon in range(-150, 181, 30):
        gx = mx + (lon + 180.0) / 360.0 * mw
        d.line([gx, my, gx, my + mh], fill=(150, 190, 210), width=1)
    for lat in range(-60, 61, 30):
        gy = my + (90.0 - lat) / 180.0 * mh
        d.line([mx, gy, mx + mw, gy], fill=(150, 190, 210), width=1)
    # simplified continents (lon/lat polygons)
    continents = [
        [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
         (-80, 60), (-75, 45), (-70, 42), (-75, 35), (-80, 32), (-84, 30),
         (-90, 21), (-97, 26), (-105, 22), (-110, 24), (-117, 33), (-125, 40),
         (-125, 49), (-135, 58), (-155, 58), (-165, 60)],
        [(-80, 10), (-75, 7), (-65, 10), (-55, 5), (-50, 0), (-45, -5),
         (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-65, -40), (-70, -50),
         (-73, -40), (-70, -25), (-78, -15), (-81, -5), (-80, 5)],
        [(-18, 35), (-10, 37), (-5, 36), (0, 36), (10, 37), (20, 32),
         (30, 36), (35, 36), (43, 12), (51, 12), (48, 15), (40, 15),
         (35, 5), (30, -5), (35, -15), (32, -28), (25, -33), (18, -30),
         (12, -18), (8, 0), (9, 4), (-8, 4), (-15, 12), (-17, 15), (-17, 25)],
        [(-10, 36), (0, 39), (3, 43), (-2, 48), (-5, 50), (0, 51),
         (8, 55), (10, 57), (18, 56), (20, 54), (28, 59), (30, 70),
         (40, 68), (50, 69), (60, 70), (70, 72), (90, 75), (110, 74),
         (130, 72), (150, 70), (160, 66), (170, 66), (178, 65),
         (162, 60), (158, 53), (142, 50), (140, 40), (135, 35), (130, 33),
         (122, 30), (120, 22), (110, 20), (105, 10), (100, 8), (98, 15),
         (95, 22), (90, 22), (85, 18), (80, 8), (77, 8), (72, 20),
         (66, 25), (60, 25), (57, 26), (52, 26), (48, 29), (44, 29),
         (40, 32), (36, 36), (30, 36), (26, 38), (22, 36), (18, 40),
         (12, 44), (8, 44), (0, 40), (-5, 36), (-9, 35)],
        [(113, -22), (114, -30), (115, -35), (125, -33), (130, -32), (135, -35),
         (140, -38), (145, -38), (150, -37), (153, -27), (150, -22), (146, -19),
         (142, -11), (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
        [(130, -2), (136, -2), (141, -3), (141, -8), (136, -9), (131, -6)],
    ]
    for poly in continents:
        pts = [map_lonlat(lon, lat, mx, my, mw, mh) for lon, lat in poly]
        d.polygon(pts, fill=TAN, outline=TANEDGE)
    # pins 1-11 in story order
    pins = [
        (30.5, 50.4), (116.4, 39.9), (-74.0, 40.7), (56.3, 26.6), (37.6, 55.7),
        (140.7, -2.5), (-77.0, 38.9), (139.7, 35.7), (30.5, 50.4), (125.8, 39.0),
        (21.0, 52.2),
    ]
    for i, (lon, lat) in enumerate(pins, start=1):
        px, py = map_lonlat(lon, lat, mx, my, mw, mh)
        if i == 3:
            px -= 2
            py -= 9
        if i == 7:
            py += 13
        if i == 9:
            px += 14
            py += 4
        if i == 10:
            py += 12
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=BRIGHTRED, outline=WHITE, width=1)
        f = font(SANS_B, 9)
        tw = f.getlength(str(i))
        d.text((px - tw / 2, py - 5), str(i), font=f, fill=WHITE)
    d.text((mx + 6, my + mh - 14), "EQUIRECTANGULAR PROJECTION",
           font=font(SANS, 8), fill=(60, 90, 110))


def section_head(d, x, y, w, title, note=None):
    d.text((x, y), title, font=font(SERIF_B, 16), fill=NAVY)
    d.line([x, y + 22, x + w, y + 22], fill=NAVY, width=1)
    if note:
        nf = font(SANS, 10)
        d.text((x + w - nf.getlength(note), y + 4), note, font=nf, fill=GREY)
    return y + 28


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24
    CW = W - 2 * M

    # --- masthead ---
    d.line([M, 12, W - M, 12], fill=NAVY, width=2)
    tf = font(SERIF_B, 52)
    title = "THE WORLD TODAY"
    d.text(((W - tf.getlength(title)) / 2, 18), title, font=tf, fill=NAVY)
    d.line([M, 78, W - M, 78], fill=NAVY, width=2)
    df2 = font(SANS_B, 15)
    date = "SATURDAY 5 DECEMBER 2026"
    d.text(((W - df2.getlength(date)) / 2, 84), date, font=df2, fill=RED)

    # --- numbers strip ---
    ny, nh = 106, 54
    d.rectangle([M, ny, W - M, ny + nh], fill=DARKNAVY)
    label_w = 168
    lf = font(SANS_B, 11)
    d.text((M + 10, ny + 20), "SATURDAY IN", font=lf, fill=GOLD)
    d.text((M + 10, ny + 33), "NUMBERS", font=lf, fill=GOLD)
    numbers = [
        ("2", "KILLED IN KYIV"),
        ("62", "DEAD IN PAPUA"),
        ("$45,600", "BITCOIN PRICE"),
        ("-13.6%", "BITCOIN DAY MOVE"),
        ("72.66tn", "WON DEFENCE BUDGET"),
        ("3", "TANKERS HIT, HORMUZ"),
    ]
    cell_w = (CW - label_w) / 6.0
    for i, (val, lab) in enumerate(numbers):
        cx = M + label_w + i * cell_w
        if i:
            d.line([cx, ny + 8, cx, ny + nh - 8], fill=(60, 80, 120), width=1)
        vf = font(SANS_B, 17)
        d.text((cx + (cell_w - vf.getlength(val)) / 2, ny + 7), val, font=vf, fill=WHITE)
        l2 = font(SANS, 8)
        d.text((cx + (cell_w - l2.getlength(lab)) / 2, ny + 30), lab, font=l2, fill=(190, 200, 220))

    # --- heroes ---
    hy = 170
    pw, gap = 318, 11
    heroes = [
        (1, "UKRAINE WAR", scene_kyiv,
         "RUSSIAN STRIKE HITS KYIV: 2 KILLED, 11 WOUNDED",
         "A Russian strike hit Kyiv on Friday night; the German embassy was also damaged in the attack.",
         "REUTERS", "CONFIRMED", GREEN,
         "Embassy damage draws Germany in: Berlin said it will summon Russia's ambassador over the incident."),
        (2, "ASIA", scene_beijing,
         "KIM JONG UN ENDS FIRST STATE VISIT TO CHINA",
         "North Korea's leader wrapped up a three-day state visit to Beijing after a summit on 1 December.",
         "AP", "OFFICIAL", NAVY,
         "The visit was Kim's first state visit to China, a rare trip abroad for the North Korean leader."),
        (3, "MARKETS", scene_bitcoin,
         "BITCOIN CRASHES 13.6% TO $45,600, BELOW $50,000",
         "Bitcoin slid 13.6% to $45,600, falling below the $50,000 mark as investors braced for a US rate rise.",
         "REPORTS", "REPORTED", AMBER,
         "The slide came as stocks also stumbled and traders priced a US rate rise at the Fed meeting next week."),
    ]
    for j, h in enumerate(heroes):
        hero(d, M + j * (pw + gap), hy, pw, *h)

    # --- MORE WORLD NEWS ---
    y = section_head(d, M, 482, CW, "MORE WORLD NEWS",
                     "Stories 4-11, numbered to match the map below")
    cards = [
        (4, "SEOUL", "SEOUL PASSES RECORD 72.66 TRILLION WON DEFENCE BUDGET",
         "Up 7.3%, the 2027 budget tops 70 trillion won for the first time.", "YONHAP"),
        (5, "PAPUA", "62 DEAD IN PAPUA UNREST, POLICE SAY",
         "Unrest after the 1 December anniversary left 62 dead; 39 died in Wamena.", "REUTERS"),
        (6, "HORMUZ", "IRAN SAYS 3 TANKERS HIT MINES IN STRAIT OF HORMUZ",
         "Iran's Guards say three tankers struck mines since Thursday night.", "REUTERS"),
        (7, "SYRIA", "ISRAEL SAYS IT STRUCK ARMED SUSPECTS IN SOUTHERN SYRIA",
         "Israel's military said it struck six armed suspects near the border on Friday.", "REUTERS"),
        (8, "LEBANON", "HEZBOLLAH CALLS 'DAY OF RAGE' AS PROTESTS SPREAD",
         "Protests spread across Lebanon on Friday against a cabinet move on Hezbollah's...", "REUTERS"),
        (9, "FORT HOOD", "FORT HOOD SHOOTER EXECUTION SET FOR TODAY",
         "Hasan is due to die by firing squad at 1 p.m. CST, the Army's first execution in 65 years.", "REUTERS"),
        (10, "CLIMATE", "STRONGEST EL NINO SINCE 1950 TO PERSIST INTO 2027",
         "The WMO warns it could push 49 million more people into acute food insecurity.", "REUTERS / WMO"),
        (11, "WASHINGTON", "NVIDIA CHIEF HUANG TO FACE HOUSE PANEL ON 10 DECEMBER",
         "Huang will appear before the House Intelligence Committee for a classified...", "REUTERS"),
    ]
    cw2, gap2, ch2 = 238, 8, 100
    for i, c in enumerate(cards):
        row, col = divmod(i, 4)
        card(d, M + col * (cw2 + gap2), y + row * (ch2 + 6), cw2, ch2, *c)

    # --- MAP ---
    y = section_head(d, M, 726, CW, "THE WORLD IN ONE MAP",
                     "Pins 1-11 match the stories above")
    draw_map(d, M, y, CW, 108)

    # --- IN BRIEF ---
    y = section_head(d, M, 868, CW, "IN BRIEF")
    brief = [
        "1 KYIV: Ballistic missiles hit the capital on Friday. (Reuters)",
        "2 BEIJING: Kim travelled by armoured train to China. (Reuters)",
        "3 BITCOIN: Bitcoin fell 13.6% to $45,600. (Reports)",
        "4 SEOUL: Defence budget up 7.3% to record 72.66tn won. (Yonhap)",
        "5 PAPUA: 62 dead, 69 injured, 11,111 displaced. (Reuters)",
        "6 HORMUZ: Iran says 3 tankers hit mines; unverified. (Reuters)",
        "7 SYRIA: Israel struck six armed suspects in south. (Reuters)",
        "8 LEBANON: Hezbollah supporters protested nationwide. (Reuters)",
        "9 FORT HOOD: Hasan execution set for 1 p.m. CST today. (Reuters)",
        "10 CLIMATE: El Nino, strongest since 1950, to persist. (WMO)",
        "11 WASHINGTON: Fed seen raising rates 25bp on 9 Dec. (CME)",
        "12 LONDON: Channel 4 board shake-up; three out. (Sky News)",
    ]
    bf = font(SANS, 10)
    col_w = CW // 2
    for i, line in enumerate(brief):
        col, row = divmod(i, 6)
        d.text((M + col * col_w, y + row * 12), line, font=bf, fill=(30, 30, 30))

    # --- markets strip ---
    my = 970
    d.rectangle([M, my, W - M, my + 24], fill=BRIGHTRED)
    mf = font(SANS_B, 12)
    mtext = ("MARKETS  BTC $45,600 -13.6%   BRENT $95.33 +0.6%   S&P 500 FLAT   "
             "NASDAQ -0.5%   DOW +0.6%   YEN 160.67/USD   10-YR 5.068%")
    d.text(((W - mf.getlength(mtext)) / 2, my + 5), mtext, font=mf, fill=WHITE)

    # --- footer ---
    ff = font(SANS, 10)
    d.text((M, 998), "Sources: Reuters, AP, Yonhap, WMO, CME FedWatch, Sky News. All figures as reported on 5 December 2026.",
           font=ff, fill=GREY)
    d.text((M, 1010), "THE WORLD TODAY is a hand-drawn news summary. No photograph, no wire image.",
           font=ff, fill=GREY)

    img.save(OUT, format="PNG")


if __name__ == "__main__":
    main()
