#!/usr/bin/env python3
"""Render entry.png for news-25 b153 (numbers variant).
50 stories from Wednesday 25 November 2026. Stdlib + Pillow only (build-time).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (246, 241, 231)
INK = (20, 20, 20)
MUTED = (90, 84, 70)
RED = (178, 34, 34)
BLUE = (31, 78, 121)
TEAL = (14, 107, 107)
GOLD = (176, 124, 24)
CARD = (255, 255, 255)
BORDER = (200, 190, 168)
SEA = (214, 230, 238)
LAND = (196, 198, 168)
CHIP_C = (31, 78, 121)
CHIP_R = (176, 124, 24)
CHIP_CL = (120, 60, 140)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, int(round(size)))


def tw(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def fit_font(draw, text, path, max_size, min_size, max_w):
    """Largest size in [min_size, max_size] whose render fits max_w. Uses the
    fitted font for drawing (never discards the fit result)."""
    size = max_size
    while size > min_size:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 0.5
    f = font(path, min_size)
    assert draw.textlength(text, font=f) <= max_w, "TEXT TOO LONG: %r" % text
    return f


def fit_wrap_font(draw, text, path, max_size, min_size, max_w, max_lines):
    """Largest size whose wrapped lines all fit max_w within max_lines.
    Returns (font, lines); the returned font is the one used to draw."""
    size = max_size
    while size >= min_size:
        f = font(path, size)
        lines = wrap(draw, text, f, max_w)
        if len(lines) <= max_lines and all(
                draw.textlength(ln, font=f) <= max_w for ln in lines):
            return f, lines
        size -= 0.5
    raise AssertionError("WRAP TOO LONG: %r" % text)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def chip_color(code):
    return {"C": CHIP_C, "R": CHIP_R, "CL": CHIP_CL}[code]


def draw_chip(d, x, y, code, h=15):
    f = font(FB, 10)
    label = "[%s]" % code
    w = d.textlength(label, font=f) + 8
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=chip_color(code))
    d.text((x + 4, y + 2), label, font=f, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- content
HEROES = [
    dict(num=1, kicker="TRADE WAR", color=RED,
         head="TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
         deck="CHINA 20% \u2014 HIGHEST OF ALL \u2014 ON TOP OF 25%, TOTAL 45%. "
              "EU, S. KOREA AT 15%. UP TO 40% IF TRUCE FAILS.",
         why="A FRESH TRADE WAR WOULD LIFT PRICES WORLDWIDE.",
         scene="tariff"),
    dict(num=2, kicker="MARKETS", color=RED,
         head="KOSPI CRASHES 6.16% AS CHIP GIANTS TUMBLE",
         deck="SAMSUNG \u22129.87% \u00b7 SK HYNIX \u221211.05% LEAD ASIAN "
              "SELL-OFF ON TARIFF FEARS.",
         why="THE AI TRADE IS UNWINDING ACROSS ASIA.",
         scene="chart"),
    dict(num=3, kicker="SPACE", color=BLUE,
         head="SHENZHOU-24 CARRIES FIRST FOREIGN ASTRONAUT",
         deck="LIFTOFF 08:18 BEIJING TIME \u00b7 DOCKS ~3.5 HRS LATER. "
              "PAKISTAN'S ALI, 40, JOINS TIANGONG CREW.",
         why="CHINA OPENS ITS SPACE STATION TO THE WORLD.",
         scene="rocket"),
]

CARDS = [
    dict(num=4, code="C", head="HAMAS SECURITY CHIEF KILLED IN SHATI",
         deck="COL. MOHAMMAD ABUELOUF, 47 \u2014 WIFE + 2 CHILDREN DIE IN SHATI",
         scene="burst"),
    dict(num=5, code="C", head="9 DEAD, 17 TRAPPED IN BOGOR GOLD MINE FLOOD",
         deck="PONGKOR / MT BUTAK \u2014 11 ESCAPE AS RIVER BURSTS ITS BANKS",
         scene="mine"),
    dict(num=6, code="C", head="SOLOMONS PICK AUSTRALIA AS TOP SECURITY PARTNER",
         deck="$490M PACT OVER A DECADE BLOCKS FOREIGN BASES",
         scene="island"),
    dict(num=7, code="C", head="ALL HOSTAGES FREED AFTER 17-HOUR SIEGE",
         deck="CARTAGENA, COLOMBIA \u2014 ONE GUNMAN KILLED IN STORMING",
         scene="store"),
    dict(num=8, code="C", head="EBOLA STILL A GLOBAL EMERGENCY, WHO WARNS",
         deck="DR CONGO OUTBREAK PASSES 11,700 CASES, 5,700 DEATHS",
         scene="virus"),
    dict(num=9, code="R", head="VENEZUELA OWES $237.5 BILLION",
         deck="DEBT TALLY LAID OUT AS RESTRUCTURING TALKS LOOM",
         scene="cash"),
    dict(num=10, code="C", head="BANGLADESH RAISES GARMENT WAGE 36%",
         deck="MINIMUM MONTHLY PAY UP TO $139 AFTER PROTESTS",
         scene="cash"),
    dict(num=11, code="C", head="SARKOZY AND WIFE TO FACE TRIAL",
         deck="EX-FRENCH PRESIDENT ACCUSED OVER WITNESS TAMPERING",
         scene="court"),
    dict(num=12, code="C", head="WALL ST TUMBLES: S&P \u22122%, NASDAQ \u22123%",
         deck="AI SELLOFF DEEPENS AS TARIFF FEARS SPREAD",
         scene="chart"),
    dict(num=13, code="R", head="COP31 TALKS PUSH INTO FINAL DAY",
         deck="DELEGATES RACE TO LAND A DEAL IN ANTALYA",
         scene="globe"),
]

ALSO = [
    (14, "C", "BEAVER SUPERMOON LIGHTS UP SKIES WORLDWIDE"),
    (15, "C", "SENEGAL REINSTATED AS AFRICAN CHAMPIONS"),
    (16, "C", "DELL LIFTS FORECAST AS AI BACKLOG HITS $132.3BN"),
    (17, "R", "BRENT CRUDE SLIPS BELOW $89 A BARREL"),
    (18, "C", "TRUMP AND NATO CHIEF RUTTE MEET IN FLORIDA"),
    (19, "C", "EU LEADERS CLASH OVER \u20ac1.58TN BUDGET"),
    (20, "C", "US HOUSE PANEL CLEARS BITCOIN RESERVE BILL"),
    (21, "C", "US NEW HOME SALES JUMP 14.2% TO 701,000"),
    (22, "C", "UKRAINE HITS RUSSIAN WARSHIP DOCKED IN LIBYA"),
    (23, "C", "S. KOREA JETS SCRAMBLE AFTER RUSSIAN INCURSION"),
    (24, "R", "EU DRAFTS \u20ac50BN SOVEREIGN TECH FUND"),
    (25, "C", "US Q3 GDP REVISED UP TO 4.3%"),
    (26, "C", "10-YEAR TREASURY YIELD FALLS TO 4.80%"),
    (27, "C", "NASDAQ 100 SLIPS TOWARD BEAR MARKET"),
    (28, "C", "US SIGNS $2.45BN TUNGSTEN SUPPLY DEALS"),
    (29, "C", "UNAIDS WARNS HIV FUNDING GAP HITS $4.3BN"),
    (30, "C", "AUTODESK RAISES OUTLOOK AFTER 17% GROWTH"),
    (31, "C", "BRITAIN RECOGNISES ROHINGYA GENOCIDE"),
    (32, "CL", "PUTIN WARNS RETALIATION FOR REFINERY STRIKES"),
    (33, "C", "ZELENSKYY URGES ALLIES TO RUSH PATRIOTS"),
    (34, "C", "MELONI REBUKES UKRAINE OVER LIBYA STRIKES"),
    (35, "C", "BRAZIL WARNS AMAZON AT RISK WITHOUT CUTS"),
    (36, "C", "VANCE, RUBIO HOLD URGENT TALKS WITH QATAR PM"),
    (37, "C", "JAPAN'S NIKKEI DROPS SHARPLY ON TARIFF FEARS"),
    (38, "C", "PENINSULA HALTS URANIUM OPS IN CYBERATTACK"),
    (39, "C", "CORE LITHIUM SENDS FIRST FINNISS CARGO OUT"),
    (40, "C", "WEBBEDS ABSORBS A$57M SPANISH TAX PROVISION"),
    (41, "C", "EMyria LANDS PTSD TRIAL SITE, A$1.5M POTENTIAL"),
    (42, "C", "TARIFF NEWS WIPES $2TN OFF US STOCKS AT OPEN"),
    (43, "R", "ANTHROPIC IPO COLLAPSE DEEPENS AI SELLOFF"),
    (44, "R", "COREWEAVE CREDIT FEARS RATTLE AI TRADE"),
    (45, "R", "FED DECEMBER HIKE NEAR-CERTAIN AFTER GDP BEAT"),
    (46, "R", "SOLOMONS TO END CHINA DEFENCE TREATY"),
    (47, "C", "DELL AUTHORISES $25BN SHARE BUYBACK"),
    (48, "C", "TRUMP, RUTTE WARN RUSSIA OVER UKRAINE WAR"),
    (49, "R", "BBC: RUSSIA HAS LOST NEARLY 500,000 IN WAR"),
    (50, "C", "WORLD COURT: MYANMAR COMMITTED GENOCIDE"),
]

STATS = [
    ("20%", "CHINA TARIFF \u2014 HIGHEST OF 14 PARTNERS"),
    ("\u22126.16%", "KOSPI \u00b7 SAMSUNG \u22129.87% \u00b7 HYNIX \u221211.05%"),
    ("08:18", "SHENZHOU LIFTS OFF \u00b7 DOCKS ~3.5 HRS LATER"),
    ("50", "STORIES \u00b7 3 HEROES \u00b7 10 CARDS \u00b7 37 MORE"),
]

TIMELINE = [
    ("00:18", "LIFTOFF"),
    ("03:48", "DOCKING"),
    ("06:00", "KOSPI \u22126.16%"),
    ("14:30", "WALL ST OPENS"),
    ("15:32", "TARIFFS UNVEILED"),
    ("21:00", "WALL ST CLOSES"),
]

# lon, lat, nudge dx,dy, label dx,dy
PINS = [
    (1, -77, 39, -14, 10, -62, -14),
    (2, 127, 37, 12, -8, 10, -14),
    (3, 99, 40, -6, -6, -58, -14),
    (4, 34, 31, 10, 8, 10, 4),
    (5, 107, -6, 0, 0, 10, -4),
    (6, 160, -9, 0, 0, -72, -14),
    (7, -75, 10, 6, -12, -70, 6),
    (8, 23, -2, 0, 0, 10, 4),
    (9, -66, 7, 8, 8, 10, 4),
    (10, 90, 24, 0, 0, 12, -4),
    (11, 2, 49, 0, 0, 10, -12),
    (12, -74, 41, 10, -6, 10, -14),
    (13, 31, 37, -10, -8, -64, -14),
]
PIN_LABELS = {1: "WASHINGTON", 2: "SEOUL", 3: "JIUQUAN", 4: "GAZA",
              5: "BOGOR", 6: "SOLOMONS", 7: "CARTAGENA", 8: "DR CONGO",
              9: "VENEZUELA", 10: "DHAKA", 11: "PARIS", 12: "NEW YORK",
              13: "ANTALYA"}

CONTINENTS = {
    "NA": [(-165, 60), (-150, 70), (-130, 71), (-115, 72), (-100, 73), (-90, 74),
           (-80, 73), (-75, 70), (-65, 62), (-55, 52), (-60, 46), (-70, 43),
           (-76, 37), (-80, 32), (-84, 30), (-89, 29), (-91, 21), (-96, 19),
           (-97, 16), (-93, 15), (-88, 13), (-83, 9), (-80, 8), (-85, 11),
           (-90, 13), (-95, 16), (-100, 18), (-105, 20), (-110, 23), (-115, 29),
           (-120, 34), (-125, 40), (-125, 49), (-130, 55), (-140, 60),
           (-155, 58)],
    "SA": [(-80, 8), (-75, 10), (-72, 12), (-64, 10), (-60, 8), (-55, 5),
           (-52, 4), (-50, 0), (-44, -3), (-38, -5), (-35, -8), (-38, -13),
           (-40, -20), (-48, -25), (-55, -30), (-60, -35), (-65, -40),
           (-68, -50), (-70, -54), (-73, -50), (-73, -40), (-72, -30),
           (-70, -20), (-77, -12), (-80, -6), (-81, 0), (-80, 6)],
    "AF": [(-17, 15), (-15, 27), (-10, 31), (-5, 35), (0, 36), (10, 37),
           (20, 32), (30, 31), (32, 31), (35, 28), (38, 22), (40, 15),
           (43, 11), (48, 11), (51, 10), (46, 5), (42, 0), (40, -5),
           (38, -10), (35, -18), (32, -26), (28, -33), (20, -35), (16, -28),
           (12, -18), (12, -8), (9, 0), (4, 6), (-8, 5), (-13, 8), (-17, 12)],
    "EU": [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-2, 48), (-5, 50),
           (0, 51), (3, 53), (8, 57), (10, 59), (18, 60), (21, 64), (25, 70),
           (30, 70), (35, 68), (40, 66), (45, 68), (48, 64), (44, 60),
           (40, 55), (35, 50), (30, 46), (28, 44), (23, 40), (20, 40),
           (15, 44), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37),
           (-6, 36), (-9, 37)],
    "AS": [(35, 36), (40, 42), (45, 44), (48, 50), (52, 55), (55, 60),
           (60, 65), (68, 70), (75, 73), (85, 75), (100, 77), (115, 76),
           (130, 72), (145, 70), (160, 69), (170, 66), (178, 64), (170, 60),
           (162, 58), (158, 53), (150, 59), (142, 55), (140, 50), (140, 43),
           (135, 40), (130, 33), (127, 35), (122, 38), (120, 32), (118, 28),
           (112, 22), (108, 18), (105, 10), (103, 8), (100, 10), (98, 14),
           (96, 16), (94, 18), (92, 21), (89, 22), (86, 20), (82, 17),
           (80, 13), (78, 8), (76, 10), (74, 15), (72, 20), (70, 23),
           (66, 25), (62, 25), (58, 26), (56, 27), (54, 27), (52, 28),
           (50, 29), (48, 30), (44, 30), (42, 33), (40, 36), (36, 36)],
    "OC": [(113, -22), (114, -30), (115, -33), (118, -35), (124, -33),
           (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
           (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
           (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
           (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
}


def scene(d, kind, x, y, w, h, color):
    """Simple flat mini-scene inside box (x, y, w, h)."""
    cx, cy = x + w / 2, y + h / 2
    if kind == "tariff":
        d.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 14], fill=BLUE)
        for i, c in enumerate([(178, 34, 34), (176, 124, 24), (31, 78, 121),
                               (14, 107, 107)]):
            bx = x + 14 + i * (w - 28) / 4
            d.rectangle([bx, y + h - 52, bx + (w - 28) / 4 - 4, y + h - 28],
                        fill=c)
        d.text((x + w - 34, y + 6), "%", font=font(FB, 26), fill=RED)
        d.line([x + 10, y + 12, x + w - 40, y + 12], fill=INK, width=3)
    elif kind == "chart":
        pts = [(x + 10 + i * (w - 20) / 5, y + 12 + (i * i) * (h - 30) / 25)
               for i in range(6)]
        d.line(pts, fill=RED, width=4, joint="curve")
        for px, py in pts:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
        for i in range(5):
            bh = 10 + i * 7
            d.rectangle([x + 14 + i * (w - 28) / 5, y + h - 8 - bh,
                         x + 14 + (i + 1) * (w - 28) / 5 - 4, y + h - 8],
                        fill=(178, 34, 34, 90) if False else (200, 80, 80))
    elif kind == "rocket":
        d.polygon([(cx, y + 6), (cx + 12, y + 34), (cx + 8, y + h - 16),
                   (cx - 8, y + h - 16), (cx - 12, y + 34)], fill=INK)
        d.ellipse([cx - 5, y + 22, cx + 5, y + 32], fill=BLUE)
        d.polygon([(cx - 8, y + h - 20), (cx - 20, y + h - 6), (cx - 8, y + h - 10)],
                  fill=RED)
        d.polygon([(cx + 8, y + h - 20), (cx + 20, y + h - 6), (cx + 8, y + h - 10)],
                  fill=RED)
        for sx, sy in [(x + 14, y + 12), (x + w - 16, y + 20), (x + 22, y + h - 12),
                       (x + w - 26, y + h - 14)]:
            d.text((sx, sy), "*", font=font(FB, 14), fill=GOLD)
        d.arc([x + w - 52, y + h - 30, x + w - 8, y + h + 14], 180, 330,
              fill=TEAL, width=3)
    elif kind == "burst":
        for ang in range(0, 360, 45):
            import math
            r1, r2 = 8, 22
            a = math.radians(ang)
            d.line([cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                    cx + r2 * math.cos(a), cy + r2 * math.sin(a)],
                   fill=GOLD, width=3)
        d.rectangle([cx - 16, cy - 6, cx + 16, cy + 10], fill=INK)
        d.rectangle([cx - 11, cy - 12, cx - 4, cy + 10], fill=(90, 84, 70))
        d.rectangle([cx + 4, cy - 12, cx + 11, cy + 10], fill=(90, 84, 70))
    elif kind == "mine":
        d.rectangle([x + 10, y + 6, x + w - 10, y + h - 6], fill=(60, 50, 40))
        d.rectangle([cx - 7, y + 6, cx + 7, y + h - 6], fill=(20, 16, 12))
        d.line([x + 10, y + 10, x + w - 10, y + 10], fill=GOLD, width=2)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=GOLD)
    elif kind == "island":
        d.ellipse([x + 8, y + h - 18, x + w - 8, y + h - 6], fill=(120, 160, 90))
        d.line([cx, y + h - 18, cx, y + 8], fill=(90, 60, 30), width=3)
        d.arc([cx - 16, y + 2, cx + 2, y + 20], 90, 270, fill=(40, 120, 60), width=3)
        d.arc([cx, y + 2, cx + 18, y + 20], 270, 90, fill=(40, 120, 60), width=3)
        d.ellipse([x + w - 26, y + 8, x + w - 14, y + 20], fill=GOLD)
    elif kind == "store":
        d.rectangle([x + 12, y + 8, x + w - 12, y + h - 8], fill=BLUE)
        d.rectangle([x + 12, y + 8, x + w - 12, y + 18], fill=RED)
        d.rectangle([cx - 10, y + 22, cx + 10, y + h - 8], fill=PAPER)
    elif kind == "virus":
        for ox, oy, r in [(-14, -6, 7), (6, -10, 6), (14, 6, 8), (-6, 8, 6)]:
            d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r],
                      outline=TEAL, width=2)
            d.ellipse([cx + ox - 2, cy + oy - 2, cx + ox + 2, cy + oy + 2],
                      fill=TEAL)
    elif kind == "cash":
        for i in range(3):
            d.rectangle([x + 14 + i * 5, y + 10 + i * 6, x + w - 14 - i * 2,
                         y + 26 + i * 6], fill=(120, 160, 90),
                        outline=(60, 100, 50))
            d.text((x + w / 2 - 4, y + 12 + i * 6), "$", font=font(FB, 11),
                   fill=(40, 80, 40))
    elif kind == "tower":
        d.rectangle([cx - 8, y + 6, cx + 8, y + h - 8], fill=INK)
        d.polygon([(cx - 12, y + 6), (cx, y - 2), (cx + 12, y + 6)], fill=RED)
        for wy in range(y + 14, y + h - 10, 8):
            d.line([cx - 6, wy, cx + 6, wy], fill=GOLD, width=2)
    elif kind == "court":
        d.polygon([(cx - 22, y + 6), (cx, y - 2), (cx + 22, y + 6)], fill=INK)
        for i in range(3):
            px = cx - 16 + i * 16
            d.line([px, y + 10, px, y + h - 10], fill=INK, width=3)
        d.line([x + 8, y + h - 8, x + w - 8, y + h - 8], fill=INK, width=3)
    elif kind == "globe":
        d.ellipse([cx - 16, y + 2, cx + 16, y + h - 4], outline=TEAL, width=3)
        d.arc([cx - 16, y + 2, cx + 16, y + h - 4], 200, 340, fill=TEAL, width=2)
        d.line([cx - 16, cy, cx + 16, cy], fill=TEAL, width=2)
        d.line([cx, y + 2, cx, y + h - 4], fill=TEAL, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 16
    CW = W - 2 * MX  # 992

    # ---- masthead (58) ----
    y = 10
    f_kick = font(FB, 12)
    d.text((MX, y), "THE WORLD IN ONE PAGE \u2014 DAILY IMAGE EDITION",
           font=f_kick, fill=INK)
    badge = "50 STORIES"
    bw = d.textlength(badge, font=f_kick) + 16
    d.rectangle([W - MX - bw, y - 2, W - MX, y + 18], fill=RED)
    d.text((W - MX - bw + 8, y), badge, font=f_kick, fill=(255, 255, 255))
    f_title = fit_font(d, "Wednesday 25 November 2026", FB, 34, 20, CW)
    d.text(((W - tw(d, "Wednesday 25 November 2026", f_title)) / 2, y + 20),
           "Wednesday 25 November 2026", font=f_title, fill=INK)
    y += 58
    d.line([MX, y - 4, W - MX, y - 4], fill=INK, width=2)

    # ---- stat strip: its OWN bar (36), value above sub, never sharing y ----
    stat_y = y
    cell = CW / 4
    for i, (val, sub) in enumerate(STATS):
        x0 = MX + i * cell
        f_val = fit_font(d, val, FB, 20, 12, cell - 12)
        d.text((x0 + 4, stat_y), val, font=f_val, fill=RED if i < 2 else BLUE)
        f_sub = fit_font(d, sub, FB, 9, 8, cell - 8)
        d.text((x0 + 4, stat_y + 23), sub, font=f_sub, fill=MUTED)
        if i:
            d.line([x0, stat_y + 2, x0, stat_y + 33], fill=BORDER, width=1)
        vb = d.textbbox((x0 + 4, stat_y), val, font=f_val)
        sb = d.textbbox((x0 + 4, stat_y + 23), sub, font=f_sub)
        assert sb[1] >= vb[3] + 2, "STAT VALUE/SUB OVERLAP cell %d" % i
        assert sb[2] <= x0 + cell - 4, "STAT SUB OVERFLOW cell %d" % i
        assert sb[3] <= stat_y + 36, "STAT SUB BELOW BAR cell %d" % i
    y = stat_y + 36
    y += 2

    # ---- timeline strip: its OWN bar below the stat bar (18) ----
    tl_y = y
    assert tl_y >= stat_y + 36, "STRIPS SHARE Y: tl %d stat %d" % (tl_y, stat_y)
    f_tl_lab = font(FB, 10)
    lab = "TIMELINE UTC"
    d.text((MX, tl_y + 3), lab, font=f_tl_lab, fill=MUTED)
    lab_w = tw(d, lab, f_tl_lab) + 12
    f_time = font(FB, 10)
    f_tl = font(FB, 10)
    items = []
    total = 0
    for t, s in TIMELINE:
        wdt = tw(d, t, f_time) + 4 + tw(d, s, f_tl) + 10
        items.append((t, s, wdt))
        total += wdt
    avail = W - MX - (MX + lab_w)
    gap = (avail - total) / max(1, len(items) - 1)
    assert gap >= 2, "TIMELINE DOES NOT FIT: gap %.1f" % gap
    x = MX + lab_w
    for t, s, wdt in items:
        d.text((x, tl_y + 3), t, font=f_time, fill=RED)
        d.text((x + tw(d, t, f_time) + 4, tl_y + 3), s, font=f_tl, fill=INK)
        tb = d.textbbox((x, tl_y + 3), t, font=f_time)
        sb = d.textbbox((x + tw(d, t, f_time) + 4, tl_y + 3), s, font=f_tl)
        assert tb[1] >= tl_y and sb[3] <= tl_y + 18, "TIMELINE OUT OF BAR"
        x += wdt + gap
    assert x - gap <= W - MX + 1, "TIMELINE OVERFLOW: right %.1f" % (x - gap)
    y = tl_y + 18
    d.line([MX, y, W - MX, y], fill=BORDER, width=1)
    y += 3

    # ---- heroes (230) ----
    hero_h = 230
    hgap = 8
    hw = (CW - 2 * hgap) / 3
    for i, hero in enumerate(HEROES):
        x0 = MX + i * (hw + hgap)
        d.rectangle([x0, y, x0 + hw, y + hero_h], fill=CARD, outline=BORDER)
        scene(d, hero["scene"], x0 + 6, y + 6, hw - 12, 84, hero["color"])
        d.ellipse([x0 + 12, y + 12, x0 + 40, y + 40], fill=hero["color"])
        f_n = font(FB, 15)
        n = str(hero["num"])
        d.text((x0 + 26 - tw(d, n, f_n) / 2, y + 19), n, font=f_n,
               fill=(255, 255, 255))
        f_k = font(FB, 11)
        d.text((x0 + 46, y + 22), hero["kicker"], font=f_k, fill=hero["color"])
        hy = y + 96
        f_head, lines = fit_wrap_font(d, hero["head"], FB, 19, 12, hw - 16, 3)
        for ln in lines:
            d.text((x0 + 8, hy), ln, font=f_head, fill=INK)
            hy += f_head.size + 2
        f_deck = font(FR, 11)
        for ln in wrap(d, hero["deck"], f_deck, hw - 16):
            d.text((x0 + 8, hy), ln, font=f_deck, fill=(50, 50, 50))
            hy += 14
        hy += 3
        f_w = font(FB, 10)
        d.text((x0 + 8, hy), "WHY IT MATTERS:", font=f_w, fill=RED)
        hy += 13
        f_wm = font(FR, 11)
        for ln in wrap(d, hero["why"], f_wm, hw - 16):
            d.text((x0 + 8, hy), ln, font=f_wm, fill=INK)
            hy += 14
        assert hy <= y + hero_h - 4, "HERO OVERFLOW #%d" % hero["num"]
    y += hero_h + 4

    # ---- cards 2 x 5 (272) ----
    card_h = 134
    cgap = 8
    cw = (CW - 4 * cgap) / 5
    for row in range(2):
        for col in range(5):
            c = CARDS[row * 5 + col]
            x0 = MX + col * (cw + cgap)
            y0 = y + row * (card_h + 4)
            d.rectangle([x0, y0, x0 + cw, y0 + card_h], fill=CARD,
                        outline=BORDER)
            # number badge (left) + chip (right), clear gap
            d.rectangle([x0 + 6, y0 + 6, x0 + 26, y0 + 24], fill=INK)
            f_n = font(FB, 11)
            n = str(c["num"])
            d.text((x0 + 16 - tw(d, n, f_n) / 2, y0 + 9), n, font=f_n,
                   fill=(255, 255, 255))
            cw_chip = draw_chip(d, x0 + cw - 6 - 34, y0 + 6, c["code"]) \
                if c["code"] != "CL" else draw_chip(d, x0 + cw - 6 - 44,
                                                    y0 + 6, c["code"])
            assert x0 + 26 + 8 <= x0 + cw - 6 - cw_chip, "BADGE/CHIP COLLIDE"
            hy = y0 + 30
            f_head, head_lines = fit_wrap_font(d, c["head"], FB, 14, 9,
                                               cw - 12, 2)
            for ln in head_lines[:2]:
                d.text((x0 + 6, hy), ln, font=f_head, fill=INK)
                hy += f_head.size + 1
            deck_size = 9.5
            deck_lines = wrap(d, c["deck"], font(FR, deck_size), cw - 12)
            while len(deck_lines) > 2 and deck_size > 8:
                deck_size -= 0.5
                deck_lines = wrap(d, c["deck"], font(FR, deck_size), cw - 12)
            assert len(deck_lines) <= 2, "CARD DECK TOO LONG #%d" % c["num"]
            f_deck = font(FR, deck_size)
            for ln in deck_lines[:2]:
                d.text((x0 + 6, hy), ln, font=f_deck, fill=(50, 50, 50))
                hy += 12
            scene(d, c["scene"], x0 + 6, y0 + card_h - 36, cw - 12, 30,
                  INK)
            assert hy <= y0 + card_h - 38, "CARD OVERFLOW #%d" % c["num"]
    y += 2 * card_h + 4 + 4

    # ---- map (124) ----
    map_h = 124
    d.rectangle([MX, y, W - MX, y + map_h], fill=SEA, outline=BORDER)
    f_map = font(FB, 12)
    d.text((MX + 8, y + 5), "WHERE IT HAPPENED", font=f_map, fill=INK)
    f_leg = font(FR, 9)
    leg = "C = CONFIRMED \u00b7 R = REPORTED \u00b7 CL = CLAIM"
    d.text((W - MX - tw(d, leg, f_leg) - 8, y + 6), leg, font=f_leg,
           fill=MUTED)
    map_top = y + 22
    map_bot = y + map_h - 4
    map_h_px = map_bot - map_top

    def proj(lon, lat):
        px = MX + (lon + 170) / 360 * CW
        py = map_top + (75 - lat) / 130 * map_h_px
        return px, py

    for pts in CONTINENTS.values():
        d.polygon([proj(lon, lat) for lon, lat in pts], fill=LAND,
                  outline=(150, 152, 120))
    # pins with nudges; assert pairwise separation
    pin_xy = {}
    for num, lon, lat, ndx, ndy, ldx, ldy in PINS:
        px, py = proj(lon, lat)
        pin_xy[num] = (px + ndx, py + ndy)
    nums = sorted(pin_xy)
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            ax, ay = pin_xy[nums[i]]
            bx, by = pin_xy[nums[j]]
            dist = ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5
            assert dist >= 14, "PINS %d/%d TOO CLOSE: %.1f" % (
                nums[i], nums[j], dist)
    f_pin = font(FB, 9)
    f_plab = font(FB, 9)
    for num, lon, lat, ndx, ndy, ldx, ldy in PINS:
        px, py = pin_xy[num]
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        s = str(num)
        d.text((px - tw(d, s, f_pin) / 2, py - 6), s, font=f_pin,
               fill=(255, 255, 255))
        lab = PIN_LABELS[num]
        lx, ly = px + ldx, py + ldy
        assert MX <= lx and lx + tw(d, lab, f_plab) <= W - MX, \
            "PIN LABEL OUT: %d" % num
        d.text((lx, ly), lab, font=f_plab, fill=INK,
               stroke_width=2, stroke_fill=(255, 255, 255))
    y += map_h + 4

    # ---- ALSO (header 20 + 13 rows x 14) ----
    # BUG FIX: avail was x0 + col_w - (tx - x0), i.e. inflated by x0, so
    # col 2/3 text was fitted against a width ~350/685px too wide and ran
    # off the canvas. True avail is the column's right edge minus tx.
    f_also_h = font(FB, 12)
    d.text((MX, y), "ALSO IN THE NEWS \u2014 37 MORE STORIES", font=f_also_h,
           fill=INK)
    d.text((W - MX - tw(d, "3 HEROES + 10 CARDS + 37 ALSO = 50", f_also_h),
            y), "3 HEROES + 10 CARDS + 37 ALSO = 50", font=f_also_h, fill=RED)
    y += 20
    col_w = (CW - 2 * 12) / 3
    rows = 13
    row_h = 14
    f_num = font(FB, 11)
    for idx, (num, code, text) in enumerate(ALSO):
        col = idx // rows
        r = idx % rows
        x0 = MX + col * (col_w + 12)
        yy = y + r * row_h
        d.text((x0, yy), str(num), font=f_num, fill=RED)
        nx = x0 + 18
        cw_chip = draw_chip(d, nx, yy, code, h=13)
        tx = nx + cw_chip + 4
        avail_w = x0 + col_w - tx
        # -2px margin: textbbox right can exceed advance width by ~1.3px
        # (last-glyph overhang, e.g. "Y"), so fit 2px inside the column.
        f_t = fit_font(d, text, FB, 12, 9, avail_w - 2)
        d.text((tx, yy + 1), text, font=f_t, fill=INK)
        tb = d.textbbox((tx, yy + 1), text, font=f_t)
        assert tb[2] <= x0 + col_w, "ALSO #%d OVERFLOWS COLUMN: right %.1f" % (
            num, tb[2])
        assert tb[2] <= W - MX, "ALSO #%d OFF CANVAS: right %.1f" % (num, tb[2])
        # Row r+1 ink starts at yy+row_h+3 at the earliest (its text is drawn
        # at yy+row_h+1 with a +2 bbox-top offset), so bottom <= yy+16 keeps
        # a real ink gap; the old yy+13 bound was stricter than the geometry.
        assert tb[3] <= yy + row_h + 2, "ALSO #%d ROW OVERLAP" % num
    y += rows * row_h + 4

    # ---- DATE CHECK (32) ----
    d.line([MX, y, W - MX, y], fill=INK, width=2)
    y += 4
    f_dc = font(FB, 12)
    dc1 = "DATE CHECK \u2014 ALL 50 STORIES ARE FROM WEDNESDAY 25 NOVEMBER 2026."
    assert tw(d, dc1, f_dc) <= CW, "DATE CHECK L1 TOO LONG"
    d.text((MX, y), dc1, font=f_dc, fill=INK)
    y += 15
    f_dc2 = font(FR, 11)
    dc2 = ("LEFT OUT \u2014 NOT 25 NOV: Huawei verdict 24 Nov \u00b7 "
           "PIF Tower strike 24 Nov \u00b7 Sudan strikes 24 Nov \u00b7 "
           "Nvidia CEO reinstated 23 Nov \u00b7 Hormuz mine claims 23-24 Nov")
    assert tw(d, dc2, f_dc2) <= CW, "DATE CHECK L2 TOO LONG"
    d.text((MX, y), dc2, font=f_dc2, fill=MUTED)
    y += 15

    # ---- footer (11) ----
    f_ft = font(FR, 9)
    ft = "SOURCES: USTR \u00b7 CNSA \u00b7 WHO \u00b7 REUTERS \u00b7 BBC \u00b7 AP \u2014 NEWS-25-B153"
    d.text((MX, y), ft, font=f_ft, fill=MUTED)
    assert y + 11 <= H, "PAGE OVERFLOW: y=%d" % y

    img.save(OUT, optimize=True)
    print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
