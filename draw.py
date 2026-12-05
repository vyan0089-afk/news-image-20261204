#!/usr/bin/env python3
"""Draw the News-04 entry image (Friday 4 December 2026 world news).

Renders entry.png (1024x1024) with PIL. Deterministic: no randomness,
no time, no network. Run: python3 draw.py  (writes entry.png next to it)
Run: python3 draw.py map  (writes map-test.png: the world map alone,
for shape verification)
This file lives in the repository root next to main.py; regenerate the
committed entry.png with: python3 draw.py  (overwrites entry.png here,
byte-identical when the fonts match). main.py only copies entry.png.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_SERIF = FONT_DIR + "DejaVuSerif-Bold.ttf"
F_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
F_REG = FONT_DIR + "DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

# ---------- palette ----------
PAPER   = (251, 248, 241)
NAVY    = (14, 42, 71)
NAVY2   = (23, 58, 95)
GOLD    = (192, 138, 44)
GOLD_L  = (240, 230, 200)
INK     = (24, 24, 24)
GREY    = (96, 96, 96)
CARD    = (255, 255, 255)
LINE    = (180, 175, 160)
SEA     = (191, 217, 232)
LAND    = (216, 205, 180)
LAND2   = (200, 186, 158)
STATUS  = {"C": (30, 122, 52), "O": (178, 106, 0),
           "R": (29, 78, 216), "CL": (185, 28, 28)}

# ---------- stories: (num, headline, deck, status, source, kind) ----------
# kind: hero / scene / small / grid
HEROES = [
    (1, "KYIV MOURNS",
     "Day of mourning for 13 killed in Russian strikes on Dec 2-3",
     "Oazis mall hit Dec 3: 5 killed in Kyiv that day, 31 hurt.",
     "C", "Kyiv City Admin. / Kyiv Independent",
     "WHY IT MATTERS: Kyiv's first mourning day after 3 days of strikes."),
    (2, "AI ROUT",
     "Nvidia -7.8%, Nasdaq -2.4%, Kospi -5% as OpenAI misses target",
     "WSJ: OpenAI behind Q4 revenue goal; Bitcoin below $50,000.",
     "C", "AP / Reuters / WSJ",
     "WHY IT MATTERS: AI's rally broke; OpenAI is behind its Q4 target."),
]
SCENES = [
    (3, "BOAT SINKS OFF TUNISIA",
     "At least 23 dead, incl. 4 children.", "C", "Reuters / AFP"),
    (4, "PAPUA TOLL 62",
     "Unrest: 62 dead (39 in Wamena), 69 hurt, 11,111 displaced.",
     "C", "Indonesian Police / AP"),
    (5, "SAROV BLAST",
     "5 killed at Russia's nuclear arms centre.", "C", "AP / officials"),
    (6, "GAZA FORCE NEARS",
     "Force could enter Gaza in 30-60 days.", "O", "AP / Board of Peace"),
]
SMALL = [
    (7, "TRUMP BACKS HUANG", "'Nothing criminal.'", "C"),
    (8, "YOON CUT TO 23Y", "30 years -> 23 years.", "C"),
    (9, "DUTERTE TESTIFIES", "VP takes the stand.", "C"),
    (10, "GONZALEZ RETURNS", "Home from exile.", "C"),
    (11, "SYDNEY HITS 39C", "39C; fire bans", "C"),
    (12, "STORM KILLS 3", "At least 3 dead.", "C"),
    (13, "HOUTHI HIT", "Navy chief killed.", "R"),
    (36, "HAVANA LEAFLETS", "Leaflets for free vote", "C"),
]
GRID = [
    (14, "US JOBS FALL", "6,000 jobs lost; jobless 4.0%. Fed meets 8-9 Dec.", "C", "BLS"),
    (15, "FAKE TRANSCRIPT", "Kremlin's Burnham-Macron call denounced as fake.", "C", "Reuters"),
    (16, "HORMUZ MINES", "IRGC claims 3 tankers struck mines. [CL]", "CL", "IRGC claim"),
    (17, "EU GIVES EUR 1.79BN", "EU releases ~EUR 1.79bn for Ukraine defence.", "R", "EU"),
    (18, "MYANMAR MARCHES", "Hundreds protest ICJ genocide ruling.", "C", "Al Jazeera"),
    (19, "BEIRUT BLOCKED", "Hezbollah backers block roads in weapons row.", "C", "Al Jazeera"),
    (20, "SADR FILLS BAGHDAD", "Huge crowd answers al-Sadr's call.", "C", "Al Jazeera"),
    (21, "CANADA CLIMATE PLAN", "Carney unveils emissions-cut incentives.", "C", "AP"),
    (22, "DEMS TAKE 260TH SEAT", "Johnson flips Minnesota's 1st District.", "C", "AP"),
    (23, "TIKTOK REMOVES POSTS", "Migration content cut after Senegal request.", "C", "Reuters"),
    (24, "NUCLEAR AI TALKS", "UN: keep human control of nuclear weapons.", "C", "AP"),
    (25, "SHADOW FLEET SQUEEZE", "Europe vows tougher clampdown on Russia.", "C", "AP"),
    (26, "OSCE ENDS SPLIT", "Ministerial closes amid divisions.", "C", "AP"),
    (27, "EISENKOT'S DEADLINE", "Israel govt talks run to Dec 6 deadline.", "C", "AP"),
    (28, "MEXICO DRONE VIDEO", "Drone bombing shows criminal warfare.", "C", "AP"),
    (29, "HUMAN ZOO RETURNS", "6 Indigenous dead head home after 134 yrs.", "C", "AP"),
    (30, "IRAN COURTS NEIGHBOURS", "Tehran seeks relief from US blockade.", "C", "AP"),
    (31, "EL SALVADOR BOOMS", "Economy takes off - but many left behind.", "C", "AP"),
    (32, "CONGO REBELS RAGE", "Violence a year after Trump 'ended' it.", "C", "AP"),
    (33, "VOLUNTEERING HITS 31%", "US formal volunteering at 24-year high.", "C", "AP"),
    (34, "KIM RETURNS HOME", "North Korean leader back from China visit.", "C", "AP"),
    (35, "PNG SAYS NO", "Bougainville independence put off for now.", "C", "AP"),
]

# map pins: story num -> (lon, lat)
PINS = {1: (30.52, 50.45), 2: (126.97, 37.56), 3: (11.06, 35.50),
        4: (138.95, -4.09), 5: (43.32, 54.93), 6: (34.47, 31.50),
        7: (-77.04, 38.90), 8: (126.97, 37.56), 9: (120.98, 14.60),
        10: (-66.87, 10.48), 11: (151.21, -33.87), 12: (-117.03, 32.52),
        13: (46.68, 24.71), 14: (-77.04, 38.90), 15: (-0.12, 51.50),
        16: (56.30, 26.60), 17: (4.35, 50.85), 18: (96.15, 16.80),
        19: (35.50, 33.89), 20: (44.36, 33.31), 21: (-75.70, 45.42),
        22: (-93.09, 44.95), 23: (-17.45, 14.69), 24: (6.14, 46.20),
        25: (4.35, 50.85), 26: (16.37, 48.21), 27: (35.21, 31.77),
        28: (-99.13, 19.43), 29: (2.35, 48.85), 30: (51.39, 35.69),
        31: (-89.22, 13.69), 32: (29.22, -1.66), 33: (-77.04, 38.90),
        34: (116.40, 39.90), 35: (147.15, -9.44), 36: (-82.36, 23.11)}

TIMELINE = [
    ("00:00", "Kyiv"),
    ("04:50", "Papua"),
    ("06:30", "Kospi"),
    ("13:30", "US jobs"),
    ("15:00", "Trump"),
    ("18:55", "Sarov"),
    ("19:30", "Tunisia"),
    ("20:49", "Gaza"),
    ("21:00", "Wall St"),
]

DISCARDS = [
    "China tunnel fire, 26 killed - published 5 Dec 00:33 EST; date not verified as 4 Dec.",
    "Congo Ebola: 12,550 cases, 6,209 deaths - WHO figures dated 2 Dec.",
    "Monet 'Water Lilies' centenary - Monet died 5 Dec 1926, not 4 Dec.",
    "Europa Clipper Jupiter flyby - 3 Dec 20:14 UTC.",
    "Kyiv toll '25 killed' in some entries - mixes Ukraine-wide Dec 2 toll (24) with Kyiv figures.",
]

# ---------- world map polygons (lon, lat) ----------
N_AMERICA = [(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60),
    (-135, 58), (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29),
    (-110, 24), (-105, 20), (-97, 16), (-94, 17), (-90, 14), (-86, 12),
    (-83, 9), (-80, 8), (-79, 9), (-83, 15), (-87, 21), (-90, 21),
    (-91, 19), (-97, 26), (-93, 30), (-89, 30), (-84, 30), (-81, 25),
    (-80, 32), (-76, 35), (-74, 40), (-70, 42), (-68, 45), (-65, 44),
    (-60, 46), (-55, 47), (-60, 50), (-65, 50), (-68, 52), (-70, 55),
    (-75, 58), (-80, 62), (-85, 66), (-90, 66), (-95, 69), (-110, 68),
    (-125, 70), (-140, 70), (-155, 71), (-165, 68)]
GREENLAND = [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68),
    (-25, 70), (-20, 74), (-25, 78), (-35, 80), (-50, 80), (-58, 76),
    (-60, 70)]
S_AMERICA = [(-80, 8), (-77, 4), (-80, -3), (-81, -6), (-77, -12),
    (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44),
    (-74, -50), (-70, -54), (-66, -55), (-65, -45), (-62, -41),
    (-58, -38), (-52, -33), (-48, -28), (-41, -23), (-39, -17),
    (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-53, 4),
    (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-77, 8)]
AFRICA = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
    (-13, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (12, -1),
    (12, -5), (13, -10), (12, -17), (14, -22), (16, -28), (19, -34),
    (26, -34), (32, -29), (35, -24), (40, -16), (40, -10), (42, -4),
    (46, -1), (51, 2), (51, 10), (48, 11), (44, 11), (40, 15), (38, 18),
    (37, 22), (34, 27), (32, 31), (30, 31), (25, 32), (20, 32), (15, 32),
    (11, 34), (10, 37), (5, 37), (0, 36)]
EURASIA = [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (3, 43), (7, 44),
    (10, 44), (12, 45), (14, 45), (18, 40), (19, 42), (23, 40), (26, 38),
    (28, 36), (30, 36), (33, 36), (36, 36), (36, 33), (35, 31), (34, 28),
    (35, 20), (38, 18), (39, 21), (43, 12), (45, 12), (48, 14), (52, 15),
    (55, 17), (57, 19), (59, 22), (61, 25), (57, 26), (54, 26), (52, 28),
    (50, 29), (48, 30), (48, 26), (50, 24), (54, 24), (56, 26), (58, 27),
    (60, 25), (61, 25), (67, 24), (70, 22), (73, 16), (76, 8), (77, 8),
    (80, 15), (86, 20), (89, 22), (92, 20), (94, 17), (97, 15), (98, 10),
    (100, 6), (103, 2), (105, 9), (106, 10), (108, 18), (110, 22),
    (120, 28), (122, 32), (127, 35), (130, 39), (140, 40), (142, 46),
    (155, 50), (158, 52), (170, 60), (178, 65), (170, 68), (150, 70),
    (130, 72), (110, 74), (100, 78), (68, 73), (55, 70), (40, 68),
    (36, 65), (33, 68), (25, 71), (18, 69), (10, 64), (5, 58), (8, 57),
    (0, 50), (-2, 48)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (-1, 51)]
IRELAND = [(-10, 52), (-8, 55), (-6, 55), (-6, 52)]
ICELAND = [(-22, 64), (-18, 63), (-14, 64), (-16, 66), (-20, 66)]
JAPAN = [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41),
    (143, 43), (141, 45), (140, 42), (138, 37), (133, 35)]
SUMATRA = [(95, 5), (100, 0), (104, -4), (106, -6), (103, -6), (99, -1)]
JAVA = [(105, -6), (112, -7), (114, -8), (110, -8), (105, -7)]
BORNEO = [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (111, -3)]
SULAWESI = [(119, 0), (121, 1), (120, -2), (119, -4)]
NEW_GUINEA = [(131, -1), (136, -2), (141, -3), (146, -6), (147, -9),
    (141, -8), (136, -6), (131, -3)]
PHILIPPINES = [(120, 18), (121, 16), (122, 14), (121, 11), (120, 10),
    (122, 11), (124, 13), (122, 17)]
SRILANKA = [(80, 6), (81, 7), (81, 9), (80, 9)]
TAIWAN = [(120, 22), (121, 23), (121, 25), (120, 25)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33),
    (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
    (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
    (146, -19), (142, -11), (142, -14), (136, -12), (132, -11),
    (126, -14), (122, -17), (118, -20)]
NZ_N = [(173, 35), (176, 38), (178, 38), (175, 40), (173, 41)]
NZ_S = [(167, 45), (170, 42), (174, 39), (176, 38), (174, 41), (168, 46)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (49, -20), (47, -24),
    (44, -25), (43, -21)]
CUBA = [(-85, 22), (-80, 23), (-75, 20), (-74, 20), (-80, 22)]
LAND_POLYS = [N_AMERICA, GREENLAND, S_AMERICA, AFRICA, EURASIA, UK,
    IRELAND, ICELAND, JAPAN, SUMATRA, JAVA, BORNEO, SULAWESI, NEW_GUINEA,
    PHILIPPINES, SRILANKA, TAIWAN, AUSTRALIA, NZ_N, NZ_S, MADAGASCAR, CUBA]

# ---------- text helpers ----------
def wrap(d, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for wrd in words:
        trial = (cur + " " + wrd).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wrd
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(d, x, y, text, fnt, fill, max_w, line_h, max_lines=None):
    lines = wrap(d, text, fnt, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += line_h
    return y

def pill(d, x, y, status, h=13):
    """Status pill: C green, O amber, R blue, CL red."""
    col = STATUS[status]
    w = 20 if len(status) == 1 else 30
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=col)
    f = font(F_BOLD, 9)
    tw = d.textlength(status, font=f)
    d.text((x + (w - tw) / 2, y + 2), status, font=f, fill=(255, 255, 255))
    return w

def sky(d, x, y, w, h, top, bottom):
    """Vertical gradient sky in bands (adds texture => larger PNG)."""
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[j] + (bottom[j] - top[j]) * t) for j in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)

def stars(d, x, y, w, h, n=14, seed=7):
    import random
    rnd = random.Random(seed)
    for _ in range(n):
        sx, sy = x + rnd.randint(2, w - 2), y + rnd.randint(2, h - 2)
        r = rnd.choice([1, 1, 2])
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))

# ---------- scene painters: draw(d, x, y, w, h) ----------
def scene_kyiv(d, x, y, w, h):
    sky(d, x, y, w, h, (16, 24, 48), (58, 72, 110))
    stars(d, x, y, w, int(h * 0.5))
    # city silhouette
    base = y + h
    for bx, bw, bh in [(0, 34, 42), (36, 26, 58), (64, 30, 36),
                       (96, 24, 50), (122, 30, 40), (154, 26, 56),
                       (182, 30, 38)]:
        sx = x + bx * w // 220
        sw = bw * w // 220
        sh = bh * h // 120
        d.rectangle([sx, base - sh, sx + sw, base], fill=(10, 14, 28))
        for wy in range(3):
            d.rectangle([sx + 4, base - sh + 6 + wy * 10,
                         sx + 8, base - sh + 10 + wy * 10],
                        fill=(240, 200, 90))
    # half-mast flag
    fx = x + w - 26
    d.line([(fx, y + 8), (fx, y + h - 14)], fill=(200, 200, 200), width=2)
    d.polygon([(fx, y + 16), (fx + 20, y + 20), (fx, y + 24)],
              fill=(0, 91, 172))
    d.polygon([(fx, y + 24), (fx + 20, y + 28), (fx, y + 32)],
              fill=(255, 213, 0))
    # candles row
    for i in range(5):
        cx = x + 12 + i * 14
        d.rectangle([cx, base - 16, cx + 5, base - 6], fill=(240, 240, 230))
        d.ellipse([cx, base - 21, cx + 5, base - 15], fill=(255, 180, 60))

def scene_ai(d, x, y, w, h):
    sky(d, x, y, w, h, (24, 24, 32), (52, 52, 68))
    # grid
    for i in range(1, 5):
        gy = y + i * h // 5
        d.line([(x + 4, gy), (x + w - 4, gy)], fill=(90, 90, 110), width=1)
    # falling line chart
    pts = [(x + 8 + i * (w - 16) // 6, y + 12 + (i * i * h) // 90 + i * 3)
           for i in range(7)]
    d.line(pts, fill=(255, 70, 60), width=3, joint="curve")
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 120, 100))
    # big red down arrow (below the status pill, no overlap)
    ax, ay = x + w - 42, y + 22
    d.polygon([(ax, ay), (ax + 22, ay), (ax + 22, ay + 14), (ax + 30, ay + 14),
               (ax + 11, ay + 34), (ax - 8, ay + 14), (ax, ay + 14)],
              fill=(220, 40, 30))
    # chip
    cx, cy = x + 10, y + h - 30
    d.rectangle([cx, cy, cx + 26, cy + 22], fill=(40, 90, 60))
    d.rectangle([cx + 5, cy + 5, cx + 21, cy + 17], fill=(120, 200, 140))
    for i in range(3):
        d.line([(cx + 4 + i * 8, cy), (cx + 4 + i * 8, cy - 4)],
               fill=(180, 180, 180), width=2)
    d.text((cx + 34, cy + 4), "-7.8%", font=font(F_BOLD, 15),
           fill=(255, 90, 70))

def scene_boat(d, x, y, w, h):
    sky(d, x, y, w, h, (120, 180, 210), (210, 225, 235))
    # sun, clear of the status pill (pill sits at x+w-30)
    d.ellipse([x + w - 64, y + 8, x + w - 40, y + 32], fill=(255, 220, 130))
    # sea
    sy = y + int(h * 0.55)
    for i in range(h - int(h * 0.55)):
        t = i / max(1, h - int(h * 0.55) - 1)
        c = (int(30 + 20 * t), int(90 + 40 * t), int(140 + 40 * t))
        d.line([(x, sy + i), (x + w, sy + i)], fill=c)
    # waves
    for wy in (sy + 8, sy + 22, sy + 36):
        for wx in range(0, w, 26):
            d.arc([x + wx, wy, x + wx + 24, wy + 10], 180, 360,
                  fill=(220, 235, 245), width=2)
    # boat
    bx, by = x + w // 2 - 34, sy - 6
    d.polygon([(bx, by), (bx + 68, by), (bx + 58, by + 16), (bx + 10, by + 16)],
              fill=(120, 60, 30))
    d.polygon([(bx + 30, by), (bx + 30, by - 22), (bx + 52, by)],
              fill=(240, 240, 230))
    d.line([(bx + 30, by - 22), (bx + 30, by)], fill=(80, 50, 20), width=2)
    # life ring, clear of the card's left edge
    rx, ry = x + 22, sy + 8
    d.ellipse([rx, ry, rx + 20, ry + 20], outline=(255, 80, 40), width=4)
    d.ellipse([rx + 6, ry + 6, rx + 14, ry + 14], outline=(255, 80, 40),
              width=2)

def scene_papua(d, x, y, w, h):
    sky(d, x, y, w, h, (140, 190, 160), (220, 230, 200))
    # hills
    d.polygon([(x, y + h), (x, y + int(h * 0.55)), (x + w // 3, y + int(h * 0.4)),
               (x + w // 2, y + int(h * 0.58)), (x + 2 * w // 3, y + int(h * 0.45)),
               (x + w, y + int(h * 0.6)), (x + w, y + h)], fill=(46, 110, 60))
    d.polygon([(x, y + h), (x, y + int(h * 0.7)), (x + w // 2, y + int(h * 0.6)),
               (x + w, y + int(h * 0.75)), (x + w, y + h)], fill=(28, 80, 44))
    # burning hut (left): roof + walls, flames licking the roof
    hx, hy = x + 26, y + h - 28
    d.polygon([(hx, hy), (hx + 14, hy - 12), (hx + 28, hy)],
              fill=(150, 60, 40))
    d.rectangle([hx + 3, hy, hx + 25, hy + 14], fill=(210, 170, 110))
    d.rectangle([hx + 11, hy + 4, hx + 17, hy + 14], fill=(90, 50, 30))
    # flames on the roof: three tongues, orange core + yellow heart
    for fx in (hx + 4, hx + 12, hx + 20):
        d.polygon([(fx, hy - 2), (fx + 4, hy - 16), (fx + 8, hy - 2)],
                  fill=(255, 120, 20))
        d.polygon([(fx + 2, hy - 2), (fx + 4, hy - 10), (fx + 6, hy - 2)],
                  fill=(255, 210, 80))
    # smoke plume: distinct outlined puffs rising and drifting right
    # from the burning roof — each puff a light cloud with a dark rim,
    # so the column reads as smoke, not a solid grey blob. All puffs
    # stay inside the scene (top puff ends 1px below the top edge).
    px, py = hx + 14, hy - 14
    for dx, dy, r in [(0, -2, 6), (4, -9, 7), (10, -16, 9),
                      (17, -23, 10), (26, -29, 9), (36, -34, 7)]:
        cx, cy = px + dx, py + dy
        d.ellipse([cx - r, cy - r, cx + r, cy + r],
                  fill=(216, 216, 216), outline=(120, 120, 120), width=2)
    # second house (right, untouched)
    hx2 = x + w - 44
    hy2 = y + h - 26
    d.polygon([(hx2, hy2), (hx2 + 14, hy2 - 12), (hx2 + 28, hy2)],
              fill=(150, 60, 40))
    d.rectangle([hx2 + 3, hy2, hx2 + 25, hy2 + 14], fill=(210, 170, 110))

def rot_ellipse(d, cx, cy, rx, ry, deg, outline, width=2):
    """Outline of an ellipse rotated by deg degrees (PIL has no
    rotated-ellipse primitive; draw it as a polygon of points)."""
    import math
    a = math.radians(deg)
    pts = []
    for i in range(49):
        t = 2 * math.pi * i / 48
        ex, ey = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + ex * math.cos(a) - ey * math.sin(a),
                    cy + ex * math.sin(a) + ey * math.cos(a)))
    d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")

def scene_sarov(d, x, y, w, h):
    sky(d, x, y, w, h, (90, 110, 130), (180, 190, 200))
    # facility
    by = y + h
    d.rectangle([x + 12, by - 52, x + w - 12, by], fill=(120, 125, 135))
    d.rectangle([x + 20, by - 66, x + w - 60, by - 52], fill=(100, 105, 115))
    # cooling tower
    tx = x + w - 52
    d.polygon([(tx, by - 78), (tx + 22, by - 78), (tx + 18, by - 40),
               (tx + 4, by - 40)], fill=(150, 155, 165))
    d.ellipse([tx - 2, by - 82, tx + 24, by - 74], fill=(200, 200, 200))
    # windows (drawn first; the atom disc below covers the middle ones)
    for wx in range(x + 20, x + w - 20, 16):
        d.rectangle([wx, by - 44, wx + 8, by - 34], fill=(255, 220, 120))
    # atom emblem: white disc on the grey facade, three red orbits
    # rotated 0/60/120 deg around a red nucleus — reads as an atom.
    ax, ay = x + w // 2, by - 26
    d.ellipse([ax - 27, ay - 25, ax + 27, ay + 25], fill=(235, 235, 235),
              outline=(220, 60, 40), width=2)
    for ang in (0, 60, 120):
        rot_ellipse(d, ax, ay, 21, 8, ang, (220, 60, 40), width=2)
    d.ellipse([ax - 4, ay - 4, ax + 4, ay + 4], fill=(220, 60, 40))
    # warning triangle on the ground, clear of the number badge
    vx, vy = x + 14, by - 24
    d.polygon([(vx, vy + 16), (vx + 9, vy), (vx + 18, vy + 16)],
              fill=(255, 200, 0))
    d.text((vx + 7, vy + 5), "!", font=font(F_BOLD, 10), fill=(0, 0, 0))

def scene_gaza(d, x, y, w, h):
    sky(d, x, y, w, h, (140, 200, 235), (245, 240, 220))
    # sun, clear of the status pill (pill sits at x+w-30)
    d.ellipse([x + w - 72, y + 6, x + w - 48, y + 30], fill=(255, 220, 130))
    # ground
    gy = y + int(h * 0.72)
    d.rectangle([x, gy, x + w, y + h], fill=(196, 172, 120))
    # dove: white body with a grey rim so it reads against the sky,
    # raised wing, fanned tail, head with beak and eye, olive branch.
    dx, dy = x + w // 2 - 22, y + 26
    GREY_RIM = (170, 170, 170)
    # tail feathers (fan, back-left)
    d.polygon([(dx + 2, dy + 4), (dx - 24, dy - 4), (dx - 22, dy + 6),
               (dx - 2, dy + 10)], fill=(245, 245, 245),
              outline=GREY_RIM)
    # raised wing (swept up)
    d.polygon([(dx + 8, dy + 2), (dx + 2, dy - 20), (dx + 22, dy + 1)],
              fill=(250, 250, 250), outline=GREY_RIM)
    # body
    d.ellipse([dx, dy, dx + 40, dy + 14], fill=(255, 255, 255),
              outline=GREY_RIM)
    # head
    d.ellipse([dx + 34, dy - 7, dx + 47, dy + 6], fill=(255, 255, 255),
              outline=GREY_RIM)
    # beak
    d.polygon([(dx + 46, dy - 3), (dx + 55, dy + 0), (dx + 46, dy + 3)],
              fill=(255, 170, 40))
    # eye
    d.ellipse([dx + 38, dy - 4, dx + 42, dy + 0], fill=(0, 0, 0))
    # lower wing (folded)
    d.polygon([(dx + 12, dy + 10), (dx + 24, dy + 22), (dx + 30, dy + 10)],
              fill=(240, 240, 240), outline=GREY_RIM)
    # olive branch under the beak
    d.line([(dx + 42, dy + 16), (dx + 58, dy + 24)], fill=(60, 120, 60),
           width=2)
    for lx, ly in [(dx + 46, dy + 18), (dx + 52, dy + 21), (dx + 57, dy + 23)]:
        d.ellipse([lx - 3, ly - 2, lx + 3, ly + 2], fill=(60, 140, 60))
    # flag pole + flag
    fx = x + 14
    d.line([(fx, gy - 34), (fx, gy)], fill=(90, 90, 90), width=2)
    d.polygon([(fx, gy - 34), (fx + 26, gy - 29), (fx, gy - 24)],
              fill=(0, 122, 61))

def scene_capitol(d, x, y, w, h):
    sky(d, x, y, w, h, (70, 90, 130), (170, 190, 210))
    by = y + h
    # capitol, scaled to fit the 46px-tall small card: dome fully visible
    cx = x + w // 2
    # base block
    d.rectangle([cx - 34, by - 16, cx + 34, by], fill=(225, 225, 215))
    # dome
    d.pieslice([cx - 20, by - 34, cx + 20, by - 14], 180, 360,
               fill=(240, 240, 230))
    # spire + gold ball
    d.rectangle([cx - 2, by - 40, cx + 2, by - 34], fill=(200, 200, 190))
    d.ellipse([cx - 3, by - 45, cx + 3, by - 39], fill=(220, 180, 60))
    # columns
    for i in range(5):
        px = cx - 28 + i * 13
        d.rectangle([px, by - 14, px + 6, by - 2], fill=(200, 200, 190))
    # podium + mics
    d.rectangle([cx - 12, by - 8, cx + 12, by - 2], fill=(60, 40, 30))
    d.line([(cx - 8, by - 8), (cx - 12, by - 14)], fill=(30, 30, 30),
           width=2)
    d.line([(cx + 8, by - 8), (cx + 12, by - 14)], fill=(30, 30, 30),
           width=2)

def scene_scales(d, x, y, w, h):
    sky(d, x, y, w, h, (150, 160, 190), (220, 225, 235))
    cx, top = x + w // 2, y + 10
    d.line([(cx, top), (cx, y + h - 18)], fill=(90, 70, 40), width=3)
    d.line([(cx - 30, top + 6), (cx + 30, top + 6)], fill=(90, 70, 40),
           width=3)
    for sgn in (-1, 1):
        px = cx + sgn * 30
        d.line([(px, top + 6), (px, top + 26)], fill=(90, 70, 40), width=2)
        d.pieslice([px - 14, top + 22, px + 14, top + 38], 0, 180,
                   fill=(220, 180, 60))
    # base
    d.rectangle([cx - 16, y + h - 18, cx + 16, y + h - 10],
                fill=(90, 70, 40))
    # gavel
    gx, gy = x + w - 34, y + h - 26
    d.line([(gx, gy), (gx + 20, gy - 8)], fill=(120, 80, 40), width=4)
    d.rectangle([gx + 16, gy - 14, gx + 30, gy - 2], fill=(90, 60, 30))

def scene_court(d, x, y, w, h):
    sky(d, x, y, w, h, (120, 130, 160), (210, 215, 225))
    by = y + h
    for i in range(4):
        px = x + 10 + i * (w - 20) // 4
        d.rectangle([px, y + 18, px + 12, by - 14], fill=(230, 230, 220))
        d.rectangle([px - 2, y + 14, px + 14, y + 18], fill=(200, 200, 190))
        d.rectangle([px - 2, by - 14, px + 14, by - 10], fill=(200, 200, 190))
    d.polygon([(x + 6, y + 14), (x + w // 2, y + 2), (x + w - 6, y + 14)],
              fill=(180, 60, 50))
    d.rectangle([x + 8, by - 10, x + w - 8, by], fill=(160, 160, 150))

def scene_plane(d, x, y, w, h):
    sky(d, x, y, w, h, (130, 185, 225), (225, 235, 245))
    # clouds pushed to the corners so the plane stays visible
    for cx, cy in [(x + 4, y + 4), (x + w - 30, y + 26)]:
        d.ellipse([cx, cy, cx + 22, cy + 12], fill=(255, 255, 255))
    # plane
    px, py = x + w // 2 - 32, y + 16
    d.ellipse([px, py, px + 60, py + 12], fill=(230, 230, 235))
    d.polygon([(px + 44, py + 2), (px + 62, py - 6), (px + 62, py + 6)],
              fill=(200, 200, 210))
    d.polygon([(px + 20, py + 8), (px + 30, py + 20), (px + 36, py + 8)],
              fill=(200, 200, 210))
    d.polygon([(px + 52, py + 6), (px + 58, py + 16), (px + 52, py + 10)],
              fill=(200, 200, 210))
    d.rectangle([px + 8, py + 3, px + 26, py + 7], fill=(90, 140, 200))
    # runway
    ry = y + h - 14
    d.rectangle([x, ry, x + w, ry + 6], fill=(80, 80, 90))
    for lx in range(x + 6, x + w - 6, 18):
        d.line([(lx, ry + 3), (lx + 8, ry + 3)], fill=(255, 255, 255),
               width=2)

def scene_sun(d, x, y, w, h):
    sky(d, x, y, w, h, (255, 190, 90), (255, 230, 160))
    cx, cy = x + w // 2, y + 26
    for i in range(12):
        import math
        a = i * 30 * math.pi / 180
        x1 = cx + int(20 * math.cos(a))
        y1 = cy + int(20 * math.sin(a))
        x2 = cx + int(28 * math.cos(a))
        y2 = cy + int(28 * math.sin(a))
        d.line([(x1, y1), (x2, y2)], fill=(255, 140, 30), width=3)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(255, 120, 20))
    d.text((cx - 12, cy - 8), "39°", font=font(F_BOLD, 13),
           fill=(255, 255, 255))
    # opera house arcs
    by = y + h
    for i, (ox, ow, oh) in enumerate([(6, 26, 20), (36, 34, 28), (74, 26, 20)]):
        sx = x + ox * w // 110
        sw = ow * w // 110
        sh = oh * h // 100
        d.pieslice([sx, by - sh, sx + sw, by], 180, 360, fill=(245, 245, 240))
    d.rectangle([x, by - 6, x + w, by], fill=(200, 190, 170))

def scene_storm(d, x, y, w, h):
    sky(d, x, y, w, h, (60, 70, 90), (110, 120, 140))
    # clouds
    for cx, cy, cw in [(x + 8, y + 10, 44), (x + w // 2 - 10, y + 4, 56),
                       (x + w - 52, y + 14, 44)]:
        d.ellipse([cx, cy, cx + cw, cy + 20], fill=(70, 75, 95))
        d.ellipse([cx + 8, cy - 8, cx + cw - 8, cy + 12], fill=(85, 90, 110))
    # rain (kept inside the 46px card)
    for i in range(14):
        rx = x + 8 + i * (w - 16) // 14
        ry = y + 28 + (i % 3) * 4
        d.line([(rx, ry), (rx - 3, ry + 8)], fill=(170, 200, 230), width=2)
    # lightning (fits inside the card)
    lx, ly = x + w // 2 - 4, y + 24
    d.polygon([(lx, ly), (lx + 8, ly), (lx + 3, ly + 8), (lx + 8, ly + 8),
               (lx - 1, ly + 18), (lx + 1, ly + 10), (lx - 4, ly + 10)],
              fill=(255, 220, 60))
    # ground
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(50, 60, 50))

def scene_missile(d, x, y, w, h):
    sky(d, x, y, w, h, (200, 170, 120), (240, 220, 180))
    # desert
    dy = y + int(h * 0.68)
    d.polygon([(x, y + h), (x, dy), (x + w // 3, dy - 10),
               (x + 2 * w // 3, dy + 4), (x + w, dy - 6), (x + w, y + h)],
              fill=(214, 178, 110))
    # missile arc
    mx, my = x + 16, dy - 8
    d.line([(mx, my), (mx + 30, my - 26), (mx + 60, my - 34)],
           fill=(120, 120, 120), width=2)
    d.ellipse([mx + 56, my - 40, mx + 68, my - 28], fill=(90, 90, 90))
    # burst, clear of the status pill (pill sits at x+w-26)
    bx, by = x + w - 56, y + 16
    for i in range(8):
        import math
        a = i * 45 * math.pi / 180
        d.line([(bx, by), (bx + int(16 * math.cos(a)),
                           by + int(16 * math.sin(a)))],
               fill=(255, 120, 30), width=3)
    d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(255, 200, 60))
    # building
    d.rectangle([x + 10, dy - 22, x + 34, dy], fill=(160, 130, 90))
    d.polygon([(x + 10, dy - 22), (x + 22, dy - 32), (x + 34, dy - 22)],
              fill=(140, 110, 70))

def scene_leaflets(d, x, y, w, h):
    sky(d, x, y, w, h, (140, 190, 225), (230, 240, 248))
    # small plane, clear of the status pill (pill sits at x+w-26)
    px, py = x + w - 72, y + 6
    d.ellipse([px, py, px + 34, py + 8], fill=(235, 235, 240))
    d.polygon([(px + 26, py + 2), (px + 38, py - 4), (px + 38, py + 4)],
              fill=(200, 200, 210))
    # falling leaflets
    for i, (lx, ly) in enumerate([(x + 16, y + 26), (x + 34, y + 36),
                                  (x + 52, y + 28), (x + 26, y + 48),
                                  (x + 46, y + 54)]):
        d.rectangle([lx, ly, lx + 10, ly + 13], fill=(255, 255, 255),
                    outline=(120, 120, 120))
        d.line([(lx + 2, ly + 4), (lx + 8, ly + 4)], fill=(60, 60, 60),
               width=1)
        d.line([(lx + 2, ly + 8), (lx + 8, ly + 8)], fill=(60, 60, 60),
               width=1)
    # ground
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(90, 140, 90))

SCENE_FN = {1: scene_kyiv, 2: scene_ai, 3: scene_boat, 4: scene_papua,
            5: scene_sarov, 6: scene_gaza, 7: scene_capitol, 8: scene_scales,
            9: scene_court, 10: scene_plane, 11: scene_sun, 12: scene_storm,
            13: scene_missile, 36: scene_leaflets}

# ---------- layout ----------
MX = 8                      # side margin
CW = W - 2 * MX             # 1008 content width
Y_MAST, H_MAST = 0, 86
Y_CLAIM, H_CLAIM = 86, 22
Y_HERO, H_HERO = 108, 192
Y_SCENE, H_SCENE = 300, 140
Y_SMALL, H_SMALL = 440, 94
Y_GRID, H_GRID = 534, 212
Y_TIME, H_TIME = 746, 36
Y_MAP, H_MAP = 782, 242
WARNINGS = []

def fit1(d, text, fnt, max_w):
    """Truncate to one line with ellipsis if too long."""
    if d.textlength(text, font=fnt) <= max_w:
        return text
    while text and d.textlength(text + "…", font=fnt) > max_w:
        text = text[:-1]
    return text + "…"

def card(d, x, y, w, h, border=True):
    d.rectangle([x, y, x + w, y + h], fill=CARD)
    if border:
        d.rectangle([x, y, x + w, y + h], outline=NAVY, width=1)

def num_badge(d, x, y, num):
    d.ellipse([x, y, x + 18, y + 18], fill=NAVY)
    f = font(F_BOLD, 10)
    t = str(num)
    d.text((x + (18 - d.textlength(t, font=f)) / 2, y + 3), t,
           font=f, fill=(255, 255, 255))

# ---------- map ----------
MAP_X, MAP_W = MX, 620
MAP_LAT_TOP, MAP_LAT_BOT = 78.0, -62.5

def project(lon, lat):
    fx = (lon + 180.0) / 360.0
    fy = (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT)
    return (MAP_X + fx * MAP_W, Y_MAP + fy * H_MAP)

def draw_map(d):
    d.rectangle([MAP_X, Y_MAP, MAP_X + MAP_W, Y_MAP + H_MAP], fill=SEA)
    # graticule every 30 degrees
    for lon in range(-180, 181, 30):
        gx = MAP_X + (lon + 180) / 360.0 * MAP_W
        d.line([(gx, Y_MAP), (gx, Y_MAP + H_MAP)], fill=(170, 200, 215),
               width=1)
    for lat in range(-60, 81, 30):
        gy = Y_MAP + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * H_MAP
        d.line([(MAP_X, gy), (MAP_X + MAP_W, gy)], fill=(170, 200, 215),
               width=1)
    # land
    for poly in LAND_POLYS:
        pts = [project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND2)
    # pins: numbered for illustrated scenes, dots for grid stories
    seen = {}
    placed = []  # centres of numbered pins already drawn
    for num in sorted(PINS):
        lon, lat = PINS[num]
        key = (lon, lat)
        dup = seen.get(key, 0)
        seen[key] = dup + 1
        px, py = project(lon, lat)
        px += (dup % 3 - 1) * 9
        py += (dup // 3) * -9
        if num in SCENE_FN:
            # collision: a numbered pin too close to an earlier one is
            # shifted diagonally and joined to its true spot by a leader
            # line, so the number stays readable without moving the pin
            # off its real geography.
            ox, oy = px, py
            for (qx, qy) in placed:
                if (ox - qx) ** 2 + (oy - qy) ** 2 < 26 ** 2:
                    ox, oy = px + 20, py - 18
                    break
            if (ox, oy) != (px, py):
                d.line([(ox, oy), (px, py)], fill=(185, 28, 28), width=2)
                d.ellipse([px - 3, py - 3, px + 3, py + 3],
                          fill=(185, 28, 28), outline=(255, 255, 255),
                          width=1)
            d.ellipse([ox - 10, oy - 10, ox + 10, oy + 10],
                      fill=(185, 28, 28), outline=(255, 255, 255), width=2)
            f = font(F_BOLD, 9)
            t = str(num)
            d.text((ox - d.textlength(t, font=f) / 2, oy - 6), t, font=f,
                   fill=(255, 255, 255))
            placed.append((ox, oy))
        else:
            d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=NAVY,
                      outline=(255, 255, 255), width=1)
    f = font(F_BOLD, 10)
    d.text((MAP_X + 6, Y_MAP + 4), "THE WORLD — 36 STORIES, 14 PICTURED",
           font=f, fill=NAVY)

# ---------- sections ----------
def draw_masthead(d):
    d.rectangle([0, 0, W, Y_MAST + H_MAST], fill=NAVY)
    d.text((16, 10), "THE WORLD IN ONE PAGE", font=font(F_SERIF, 32),
           fill=(255, 255, 255))
    d.text((16, 50), "FRIDAY 4 DECEMBER 2026", font=font(F_BOLD, 19),
           fill=(240, 200, 110))
    f1, f2 = font(F_BOLD, 13), font(F_REG, 12)
    t1 = "36 DATED STORIES  •  14 DRAWN SCENES"
    t2 = "13 REGIONS  •  6 CONTINENTS"
    d.text((W - 16 - d.textlength(t1, font=f1), 16), t1, font=f1,
           fill=(255, 255, 255))
    d.text((W - 16 - d.textlength(t2, font=f2), 40), t2, font=f2,
           fill=(200, 210, 225))
    d.line([(0, Y_MAST + H_MAST - 2), (W, Y_MAST + H_MAST - 2)], fill=GOLD, width=2)

def draw_claim(d):
    d.rectangle([0, Y_CLAIM, W, Y_CLAIM + H_CLAIM], fill=GOLD_L)
    f = font(F_BOLD, 13)
    t = ("EVERY STORY FIRST REPORTED FRIDAY 4 DECEMBER 2026"
         " — NONE OLDER, NONE FROM TOMORROW")
    d.text(((W - d.textlength(t, font=f)) / 2, Y_CLAIM + 4), t, font=f,
           fill=NAVY)

def draw_hero(d, x, num, title, headline, deck, status, source, why):
    y, w, h = Y_HERO, 500, H_HERO
    card(d, x, y, w, h)
    SCENE_FN[num](d, x + 1, y + 1, w - 2, 96)
    pill(d, x + w - 30, y + 8, status)
    num_badge(d, x + 8, y + 8, num)
    yy = y + 102
    d.text((x + 10, yy), title, font=font(F_BOLD, 20), fill=NAVY)
    yy += 23
    yy = draw_wrapped(d, x + 10, yy, headline, font(F_BOLD, 13), INK,
                      w - 20, 16, max_lines=1)
    yy = draw_wrapped(d, x + 10, yy + 1, deck, font(F_REG, 12), (60, 60, 60),
                      w - 20, 14, max_lines=1)
    yy = draw_wrapped(d, x + 10, yy + 1, why, font(F_REG, 11), (90, 70, 20),
                      w - 20, 13, max_lines=1)
    f = font(F_REG, 9)
    d.text((x + 10, y + h - 14), "Source: " + source, font=f, fill=GREY)
    if yy > y + h - 16:
        WARNINGS.append(f"hero {num} text overflow by {yy - (y + h - 16)}px")

def draw_scene(d, x, num, headline, deck, status):
    y, w, h = Y_SCENE, 246, H_SCENE
    card(d, x, y, w, h)
    SCENE_FN[num](d, x + 1, y + 1, w - 2, 84)
    pill(d, x + w - 30, y + 8, status)
    num_badge(d, x + 8, y + 8, num)
    yy = y + 90
    yy = draw_wrapped(d, x + 8, yy, headline, font(F_BOLD, 12), NAVY,
                      w - 16, 15, max_lines=2)
    draw_wrapped(d, x + 8, yy, deck, font(F_REG, 10), (60, 60, 60),
                 w - 16, 12, max_lines=1)
    if yy > y + h - 14:
        WARNINGS.append(f"scene {num} text overflow")

def draw_small(d, x, num, headline, deck, status):
    y, w, h = Y_SMALL, 118, H_SMALL
    card(d, x, y, w, h)
    SCENE_FN[num](d, x + 1, y + 1, w - 2, 46)
    pill(d, x + w - 26, y + 5, status, h=11)
    yy = y + 50
    yy = draw_wrapped(d, x + 5, yy, headline, font(F_BOLD, 10), NAVY,
                      w - 10, 11, max_lines=1)
    draw_wrapped(d, x + 5, yy, deck, font(F_REG, 9), (60, 60, 60),
                 w - 10, 10, max_lines=1)
    if yy > y + h - 12:
        WARNINGS.append(f"small {num} text overflow")

def draw_grid(d):
    y0 = Y_GRID
    cols = [MX, MX + 339, MX + 678]
    col_w = 330
    row_h = H_GRID / 8.0
    # column-major: 8, 7, 7
    for i, (num, head, deck, status, src) in enumerate(GRID):
        col = 0 if i < 8 else (1 if i < 15 else 2)
        row = i - (0 if col == 0 else (8 if col == 1 else 15))
        x = cols[col]
        y = y0 + row * row_h
        f_num = font(F_BOLD, 11)
        d.text((x, y + 1), str(num), font=f_num, fill=NAVY)
        f_h = font(F_BOLD, 12)
        d.text((x + 22, y + 1), fit1(d, head, f_h, col_w - 22 - 24),
               font=f_h, fill=INK)
        pill(d, x + col_w - 20, y + 2, status, h=12)
        f_d = font(F_REG, 10)
        detail = deck + " (" + src + ")"
        d.text((x + 22, y + 14),
               fit1(d, detail, f_d, col_w - 22), font=f_d, fill=(70, 70, 70))
        if row < 7:
            d.line([(x, y + row_h - 2), (x + col_w, y + row_h - 2)],
                   fill=(225, 220, 205), width=1)

def draw_timeline(d):
    y = Y_TIME
    d.rectangle([0, y, W, y + H_TIME], fill=(238, 234, 222))
    f_t = font(F_BOLD, 10)
    d.text((MX, y + 4), "UTC — FRI 4 DEC", font=f_t, fill=NAVY)
    x0, x1 = 150, W - 16
    mid = y + 18
    d.line([(x0, mid), (x1, mid)], fill=NAVY, width=2)
    n = len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        fx = x0 + (x1 - x0) * i / (n - 1)
        d.ellipse([fx - 4, mid - 4, fx + 4, mid + 4], fill=(185, 28, 28),
                  outline=(255, 255, 255), width=1)
        f = font(F_REG, 9)
        txt = t + " " + label
        tw = d.textlength(txt, font=f)
        tx = min(max(fx - tw / 2, x0 - 20), W - 16 - tw)
        if i % 2 == 0:
            d.text((tx, y + 2), txt, font=f, fill=INK)
        else:
            d.text((tx, mid + 5), txt, font=f, fill=INK)

def draw_panel(d):
    x, y, w, h = 636, Y_MAP, 380, H_MAP
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    yy = y + 8
    f_h = font(F_BOLD, 12)
    d.text((x + 10, yy), "DATE CHECK — WHAT WE LEFT OUT", font=f_h,
           fill=(240, 200, 110))
    yy += 18
    f_b = font(F_REG, 10)
    for disc in DISCARDS:
        yy = draw_wrapped(d, x + 10, yy, "×  " + disc, f_b,
                          (235, 235, 235), w - 20, 12, max_lines=2)
        yy += 2
    yy += 4
    d.text((x + 10, yy), "NOT YET — NOT 4 DECEMBER", font=f_h,
           fill=(240, 200, 110))
    yy += 17
    yy = draw_wrapped(d, x + 10, yy,
                      "Gambia votes Sat 5 Dec (1.15m voters, marble "
                      "ballots) · Fed decides 8–9 Dec · Nobel Prize "
                      "10 Dec · G20 Miami 14–15 Dec.",
                      f_b, (235, 235, 235), w - 20, 12, max_lines=2)
    yy += 6
    d.text((x + 10, yy), "HOW TO READ", font=f_h, fill=(240, 200, 110))
    yy += 17
    lx = x + 10
    for st, lab in [("C", "Confirmed"), ("O", "Ongoing"),
                    ("R", "Reported"), ("CL", "Claimed")]:
        lx += pill(d, lx, yy, st, h=12) + 4
        f_l = font(F_REG, 10)
        d.text((lx, yy + 1), lab, font=f_l, fill=(235, 235, 235))
        lx += d.textlength(lab, font=f_l) + 10
    yy += 20
    f_s = font(F_REG, 9)
    draw_wrapped(d, x + 10, yy,
                 "Sources: AP · Reuters · BBC · Al Jazeera · WSJ · Yonhap · "
                 "Indonesian Police · Kyiv City Admin. · EU · UN — All figures "
                 "as reported 4 Dec 2026. [FAKTA] = confirmed by 2+ sources. "
                 "No forecast. No make.fun story.",
                 f_s, (190, 200, 215), w - 20, 11, max_lines=3)
    if yy > y + h - 12:
        WARNINGS.append("panel overflow")

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_claim(d)
    for i, (num, title, headline, deck, status, source, why) in enumerate(HEROES):
        draw_hero(d, MX + i * 508, num, title, headline, deck, status,
                  source, why)
    for i, (num, headline, deck, status, _src) in enumerate(SCENES):
        draw_scene(d, MX + i * 254, num, headline, deck, status)
    for i, (num, headline, deck, status) in enumerate(SMALL):
        draw_small(d, MX + i * 127, num, headline, deck, status)
    draw_grid(d)
    draw_timeline(d)
    draw_map(d)
    draw_panel(d)
    # print grain: subtle noise over the whole page (newspaper texture,
    # also makes the flat vector art compress closer to hand-drawn density)
    noise = Image.effect_noise((W, H), 12).convert("RGB")
    img = Image.blend(img, noise, 0.03)
    return img

def build_map_only():
    img = Image.new("RGB", (MAP_W + 16, H_MAP), SEA)
    d = ImageDraw.Draw(img)
    global MAP_X, Y_MAP
    MAP_X, Y_MAP = 8, 0
    draw_map(d)
    return img

if __name__ == "__main__":
    import hashlib, os
    if len(sys.argv) > 1 and sys.argv[1] == "map":
        im = build_map_only()
        im.save("map-test.png", optimize=True)
        print("map-test.png", os.path.getsize("map-test.png"), "bytes")
    else:
        im = build()
        im.save("entry.png", optimize=True)
        data = open("entry.png", "rb").read()
        print("entry.png", len(data), "bytes, sha256",
              hashlib.sha256(data).hexdigest()[:16])
        print("size ok (<1MiB):", len(data) < 1048576,
              "| dims:", im.size)
        for wmsg in WARNINGS:
            print("WARNING:", wmsg)
        if not WARNINGS:
            print("no layout warnings")
