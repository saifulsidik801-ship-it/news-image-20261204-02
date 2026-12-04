#!/usr/bin/env python3
"""Friday 4 December 2026 — The World in One Day.
A one-image front page: 34 stories, every one dated Friday 4 December
2026 (UTC), verified against the primary wire or outlet that first
reported it. Hero scenes are generated illustration, composited from
assets in this repo; the world map is a real equirectangular map.
Renders 1024x1024 entry.png to $MAKEFUN_OUTPUT_DIR (or /output).
No top-level PIL import: Pillow is imported lazily inside build(), and
if it is missing the pre-rendered entry.png is copied instead.
"""
import os

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")


def out_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


# ---------------------------------------------------------------- stories
# chip: OFFICIAL = announced by an authority; CONFIRMED = 2+ outlets;
# REPORTED = one outlet; CLAIM = one side, unverified.
HERO1 = {
    "n": 1, "loc": "GLOBAL MARKETS", "chip": "OFFICIAL",
    "head": "BITCOIN CRASHES TO A TWO-YEAR LOW",
    "body": ("Bitcoin fell 2.5% to $52,358 on Friday, extending an overnight "
             "plunge of 9% to its lowest in two years. The whole crypto "
             "market slid below $2 trillion after big tech firms warned "
             "that AI is outrunning encryption, and traders fled risk as "
             "the Fed's December hike looked locked in."),
    "why": ("WHY IT MATTERS: the crash wipes out the year's crypto gains "
            "and puts the Fed's December meeting at the centre of every market."),
    "src": "Reuters · AP · BBC", "img": "hero-bitcoin.png",
}
HERO2 = {
    "n": 2, "loc": "MUMBAI", "chip": "OFFICIAL",
    "head": "COURT CLEARS ADANI REBUILD",
    "body": ("India's top court rejected a challenge to Gautam Adani's bid "
             "to redevelop Dharavi, one of Asia's largest slums."),
    "why": "",
    "src": "Reuters", "img": "hero-adani.png",
}
HERO3 = {
    "n": 3, "loc": "ODISHA, INDIA", "chip": "CONFIRMED",
    "head": "15 DEAD IN ODISHA'S FAKE-LIQUOR TRAGEDY",
    "body": ("At least 15 people died in Odisha after drinking suspected "
             "fake liquor, officials said on Friday; local media put the "
             "toll at 24. Police are tracing the source of the brew."),
    "why": ("WHY IT MATTERS: India's deadliest hooch tragedies keep "
            "recurring in its poorest districts."),
    "src": "Reuters", "img": "hero-odisha.png",
}
TRUMP = {
    "n": 4, "loc": "WASHINGTON", "chip": "REPORTED",
    "head": "TRUMP'S FRIDAY: CHIPS, THEN DEFENSE",
    "body": ("President Trump speaks at the TSMC groundbreaking in Arizona "
             "and later at the Reagan National Defense Forum in California."),
    "why": "WHY IT MATTERS: chips and defense are the twin fronts.",
    "src": "Reuters", "img": "strip-trump.png",
}
# one unique strip image per pictured card — NEVER reuse a hero image
# across cards (that was the duplicate-art defect: % 3 cycling).
# FIX 2 (2026-12-04): strips are BOLD + SIMPLE art (one big object, high
# contrast) shown at 60px tall — detailed scenes turned to mud at 26px.
# FIX 3 (2026-12-04): "BOLD + SIMPLE" FAILED — Sidik: "Gambarnya masih
# jelek goblok", "Ganti". The bold-minimal strips read as FLAT ICONS
# (orange abstract, chart bars, dark gavel, purple play button). Grid art
# must be PHOTOGRAPHIC, rich and detailed, the SAME style as heroes 1-3:
# real AI-generated photo scenes, never icons, never flat, never abstract.
# FIX 4 (2026-12-04): DATA FIX — grid 8/9/10/12 were dated 3 Dec
# (Brand, DoorDash, Twitch, Johnson), replaced with verified 4 Dec
# stories (Abby Choi, AI stages, Radio 1, Tyler Perry). New
# photographic strips strip3-abby/ai-stage/radio1/perry.png.
# FIX 5 (2026-12-04, FINAL): parent re-audit found 12 of the 20 round-2
# replacements wrong-dated AGAIN (Sam Fender, Tyler Perry, Carney, UK
# migration, EU Made in Europe, Rosebank, Texas crash, NESO boss,
# Red Wings, Swift, Scotland tax, Alstom, licence petition). Grid 10/12
# are now González (BBC 4 Dec, promoted from ALSO ON) + Niemann (AP
# 4 Dec, promoted from ALSO ON), with NEW photographic strips
# strip3-gonzalez.png (Caracas airport crowd) + strip3-niemann.png
# (golfer at Kingston Heath). No other story was added — the edition
# is now 34 stories, every one parent-verified 4 Dec.
STRIPS = {4: "strip3-trump.png", 5: "strip3-softbank.png",
         6: "strip3-monash.png", 7: "strip3-duterte.png",
         8: "strip3-abby.png", 9: "strip3-ai-stage.png",
         10: "strip3-gonzalez.png", 11: "strip3-kaliningrad.png",
         12: "strip3-niemann.png"}
GRID = [
    {"n": 5, "loc": "MARKETS", "chip": "CONFIRMED",
     "head": "SOFTBANK WHIPSAWS AS OPENAI MISSES ITS MARK",
     "body": ("SoftBank vaulted 15% then slid 10.3% in a day after a report "
              "said OpenAI is behind its Q4 revenue targets; Nasdaq futures "
              "fell nearly 2%."),
     "src": "Reuters · WSJ"},
    {"n": 6, "loc": "AUSTRALIA", "chip": "OFFICIAL",
     "head": "MONASH IVF BREACH EXPOSES PATIENT DATA",
     "body": ("Monash IVF said a data breach exposed sensitive health and "
              "treatment information, the latest in a string of attacks on "
              "Australian firms."),
     "src": "Reuters"},
    {"n": 7, "loc": "MANILA", "chip": "REPORTED",
     "head": "DUTERTE FACES SENATE TRIAL ON FRIDAY",
     "body": ("Vice President Sara Duterte testifies in her impeachment "
              "trial as she seeks to counter unexplained-wealth charges."),
     "src": "Reuters"},
    {"n": 8, "loc": "HONG KONG", "chip": "CONFIRMED",
     "head": "ABBY CHOI VERDICT: THREE GUILTY OF MURDER",
     "body": ("Hong Kong jury convicts Abby Choi's ex-husband and two "
              "in-laws of murder; all three get life."),
     "src": "Reuters \u00b7 AP"},
    {"n": 9, "loc": "CHINA", "chip": "REPORTED",
     "head": "AI STARS TAKE OVER CHINA'S STAGES",
     "body": ("From stand-up to virtual singers, AI is reshaping "
              "entertainment in China, with digital idols drawing real "
              "crowds."),
     "src": "AP"},
    {"n": 10, "loc": "CARACAS", "chip": "REPORTED",
     "head": "GONZ\u00c1LEZ RETURNS TO VENEZUELA",
     "body": ("Exiled opposition leader Edmundo Gonz\u00e1lez returns to "
              "Venezuela, greeted at Caracas airport by Machado and "
              "cheering crowds."),
     "src": "BBC"},
    {"n": 11, "loc": "MOSCOW", "chip": "CLAIM",
     "head": "RUSSIA ACCUSES FRANCE, BRITAIN OF WAR PLOT",
     "body": ("Moscow accused London and Paris of plotting to seize "
              "Kaliningrad and trigger war, as Rubio told NATO Russia is "
              "not serious about peace."),
     "src": "Sydney Morning Herald"},
    {"n": 12, "loc": "MELBOURNE", "chip": "REPORTED",
     "head": "NIEMANN LEADS AUSTRALIAN OPEN",
     "body": ("Joaquin Niemann takes the 36-hole lead at the Australian "
              "Open with a 3-under 68 at Kingston Heath."),
     "src": "AP"},
]
# (number, one line, outlet) — all dated 4 Dec 2026, UTC.
# FIX 3 (2026-12-04): headlines shortened so each fits ONE line at 11pt
# bold next to its badge + right-aligned source; facts unchanged.
ALSO = [
    (13, "Dollar at Mar 2025 high", "Reuters"),
    (14, "Brent $93.13, WTI $84.47", "Reuters"),
    (15, "Harden: 9,000 assists", "Reuters"),
    (16, "Heat 125-121 Wizards", "Sportradar"),
    (17, "Blazers 118-109 Jazz", "Sportradar"),
    (18, "Chiefs 17-10 Rams", "NFL"),
    (19, "Nansen Award: Libyan wins", "UNHCR"),
    (20, "Seoul mayor tours Asia", "Sedaily"),
    (21, "Korea-China-Japan AI care", "AJP"),
    (22, "Yonezu tops Japan chart", "Billboard"),
    (23, "India marks Navy Day", "Nation Press"),
    (24, "Kim flies home Friday", "Arirang"),
    (25, "BTS tops Japan chart", "Arirang"),
    (26, "260+ animals drown", "Guardian"),
    (27, "Billionaire wealth ~$20tn", "BBC"),
    (28, "Woolworths faked discounts", "BBC"),
    (29, "NYC bans e-bikes; 19 dead", "BBC"),
    (30, "Ex-NASA stole moon wheel", "BBC"),
    (31, "Paraguay bank refunds", "France 24"),
    (32, "RBI hikes repo to 6%", "Reuters"),
    (33, "ASML -4.4%, STOXX slips", "Reuters"),
    (34, "Yen 160.94, dollar 105.16", "Reuters"),
]
DATA_BAR = [
    ("$52,358", "BITCOIN, \u22129% OVERNIGHT"),
    ("15", "DEAD, ODISHA FAKE LIQUOR"),
    ("$20tn", "BILLIONAIRE WEALTH (UBS)"),
    ("105.11", "DOLLAR INDEX, MAR 2025 HIGH"),
    ("$93.13", "BRENT CRUDE"),
    ("260+", "ANIMALS DROWNED, CALIF. FLOODS"),
]
TIMELINE = ("00:19 NYC bans fast e-bikes  \u00b7  00:22 Woolworths ruling  "
            "\u00b7  01:41 NASA moon-wheel theft  \u00b7  01:50 Monash breach  "
            "\u00b7  01:51 UBS billionaires  \u00b7  04:48 Odisha deaths  "
            "\u00b7  05:15 Adani ruling")
# (pin number, name, lon, lat) — lon/lat mapped onto the map image below.
PINS = [
    (1, "New York", -74.0, 40.7),
    (2, "Washington", -77.0, 38.9),
    (3, "Melbourne", 145.0, -37.8),
    (4, "Caracas", -66.9, 10.5),
    (5, "Asunci\u00f3n", -57.6, -25.3),
    (6, "Hong Kong", 114.2, 22.3),
    (7, "Moscow", 37.6, 55.75),
    (8, "Mumbai", 72.9, 19.1),
    (9, "Odisha", 85.8, 20.3),
    (10, "Delhi", 77.2, 28.6),
    (11, "Seoul", 127.0, 37.5),
    (12, "Manila", 121.0, 14.6),
    (13, "Melbourne", 145.0, -37.8),
]
DATE_CHECK = (
    "DATE CHECK \u2014 Every story above is dated Friday 4 December 2026 "
    "(UTC). LEFT OUT, with their real dates: 1 Dec \u2014 Vodafone, Tyler "
    "Perry, US soldiers, Dan; 2 Dec \u2014 Texas crash, Swift, Alstom, "
    "licence petition, USFK, Epstein Senate; 3 Dec \u2014 Twitch, DoorDash, "
    "Brand, Johnson, Paris zoo, 28 colleges, Co-op Live, Moscow/ICE, "
    "Seattle ICE, Guardians, Princeton, Korea forum, T. Rowe, BBC fee, "
    "Sam Fender, Carney, Rosebank, NESO boss, Red Wings, Scotland tax, "
    "BAAJA, Huang, Kyiv, pardons; 25 Nov \u2014 EU 'Made in Europe'; "
    "26 Nov \u2014 UK migration; 12 Nov \u2014 Romania clinics; "
    "8 Nov \u2014 Beltrán murder (no IACHR condemnation 4 Dec); "
    "1 Dec \u2014 Epstein House vote, Buffett.")

# ---------------------------------------------------------------- drawing
CREAM = (246, 239, 221)
PAPER = (250, 246, 232)
NAVY = (22, 38, 79)
NAVY_LT = (38, 58, 110)
RED = (168, 30, 35)
GOLD = (201, 162, 39)
INK = (26, 26, 26)
MUTED = (90, 90, 82)
LINE = (200, 190, 165)
WHITE = (255, 255, 255)
CHIP_FILL = {"OFFICIAL": NAVY, "CONFIRMED": (31, 107, 58),
             "REPORTED": (138, 109, 0), "CLAIM": RED}

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def build():
    from PIL import Image, ImageDraw, ImageFont

    fonts = {}

    def F(path, size):
        key = (path, size)
        if key not in fonts:
            fonts[key] = ImageFont.truetype(path, size)
        return fonts[key]

    def wrap(draw, text, font, width):
        words, lines, cur = text.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=font) <= width:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    def text(draw, xy, s, font, fill=INK, anchor="la"):
        draw.text(xy, s, font=font, fill=fill, anchor=anchor)

    def chip(draw, x, y, label):
        f = F(SANS_B, 9)
        w = draw.textlength(label, font=f) + 10
        draw.rounded_rectangle([x, y, x + w, y + 13], radius=6,
                               fill=CHIP_FILL[label])
        draw.text((x + 5, y + 2), label, font=f, fill=WHITE)
        return w

    def cover(img, w, h, fy=0.5):
        """Scale img to cover (w, h); crop a band centred at fraction fy."""
        iw, ih = img.size
        s = max(w / iw, h / ih)
        nw, nh = int(iw * s + 0.5), int(ih * s + 0.5)
        r = img.resize((nw, nh))
        cy = int(nh * fy)
        top = max(0, min(nh - h, cy - h // 2))
        left = max(0, (nw - w) // 2)
        return r.crop((left, top, left + w, top + h))

    def strip_from(img, w, h, fy):
        return cover(img, w, h, fy)

    W, H = 1024, 1024
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    heroes = {n: Image.open(os.path.join(ASSETS, n)).convert("RGB")
              for n in ("hero-bitcoin.png", "hero-adani.png",
                        "hero-odisha.png")}
    strips = {n: Image.open(os.path.join(ASSETS, n)).convert("RGB")
              for n in set(STRIPS.values())}
    world = Image.open(os.path.join(ASSETS, "world-map.png")).convert("RGB")

    # ---- masthead
    d.rectangle([0, 0, W, 6], fill=NAVY)
    text(d, (16, 12), "Friday 4 December 2026", F(SERIF_B, 30), NAVY)
    text(d, (16, 48), "THE WORLD IN ONE DAY", F(SANS_B, 12), NAVY)
    sub = ("Bitcoin crashes to a two-year low  \u00b7  India's top court clears "
           "Adani's Dharavi rebuild  \u00b7  15 dead in Odisha's fake-liquor tragedy")
    text(d, (300, 50), sub, F(SERIF_I, 12), RED)
    d.line([16, 66, W - 16, 66], fill=NAVY, width=2)

    # ---- stat strip
    d.rectangle([0, 70, W, 90], fill=NAVY)
    stat = "34 DATED STORIES  \u00b7  8 REGIONS  \u00b7  6 FIGURES  \u00b7  3 HEROES  \u00b7  EVERY ONE FROM 4 DEC, UTC"
    text(d, (W // 2, 76), stat, F(SANS_B, 11), WHITE, anchor="ma")

    # ---- data bar
    cw = (W - 32) // 6
    for i, (fig, lab) in enumerate(DATA_BAR):
        x = 16 + i * cw
        if i:
            d.line([x - 6, 100, x - 6, 124], fill=LINE, width=1)
        text(d, (x + cw // 2, 96), fig, F(SERIF_B, 21), NAVY, anchor="ma")
        text(d, (x + cw // 2, 120), lab, F(SANS_B, 8), MUTED, anchor="ma")
    d.line([16, 132, W - 16, 132], fill=LINE, width=1)

    # ---- UTC timeline
    text(d, (16, 138), "UTC", F(SANS_B, 9), RED)
    text(d, (48, 138), TIMELINE, F(SANS, 9), INK)
    d.line([16, 152, W - 16, 152], fill=NAVY, width=1)

    # ---- hero 1 (XL, left)
    x0, y0, w1, h1 = 16, 158, 620, 246
    d.rectangle([x0, y0, x0 + w1, y0 + h1], outline=NAVY, width=2)
    art = cover(heroes["hero-bitcoin.png"], w1 - 4, 88, fy=0.52)
    img.paste(art, (x0 + 2, y0 + 2))
    d.rectangle([x0 + 2, y0 + 2, x0 + 2 + 22, y0 + 2 + 22], fill=RED)
    text(d, (x0 + 13, y0 + 5), "1", F(SANS_B, 15), WHITE, anchor="ma")
    hy = y0 + 96
    text(d, (x0 + 8, hy), HERO1["loc"], F(SANS_B, 9), RED)
    chip(d, x0 + w1 - 72, hy - 1, HERO1["chip"])
    hy += 14
    for ln in wrap(d, HERO1["head"], F(SERIF_B, 23), w1 - 16):
        text(d, (x0 + 8, hy), ln, F(SERIF_B, 23), NAVY)
        hy += 26
    hy += 2
    for ln in wrap(d, HERO1["body"], F(SANS, 11), w1 - 16):
        text(d, (x0 + 8, hy), ln, F(SANS, 11), INK)
        hy += 14
    hy += 3
    for ln in wrap(d, HERO1["why"], F(SANS_B, 10), w1 - 16):
        text(d, (x0 + 8, hy), ln, F(SANS_B, 10), RED)
        hy += 13
    text(d, (x0 + 8, y0 + h1 - 14), "Sources: " + HERO1["src"],
         F(SANS, 9), MUTED)

    # ---- map (top-right)
    mx, my, mw = 652, 158, 356
    d.rectangle([mx, my, mx + mw, my + 135], outline=NAVY, width=2)
    text(d, (mx + 8, my + 4), "WHERE IT HAPPENED", F(SANS_B, 10), NAVY)
    map_w, map_h = mw - 4, 88
    # cover-crop the 2:1 map into the panel; band fy 0.244-0.744 keeps
    # Moscow (top pin) and Melbourne (bottom pin) inside the frame.
    mw_img, mh_img = world.size
    s = map_w / mw_img
    scaled = world.resize((map_w, int(mh_img * s + 0.5)))
    band_top = int(scaled.size[1] * 0.244)
    band = scaled.crop((0, band_top, map_w, band_top + map_h))
    img.paste(band, (mx + 2, my + 20))

    def pin_xy(lon, lat):
        # calibrated on two visible reference points (London, Sydney).
        fx = 0.002647 * lon + 0.4753
        fy = -0.005152 * lat + 0.5453
        px = mx + 2 + fx * map_w
        py = my + 20 + (fy * scaled.size[1] - band_top)
        return px, py

    nudges = {1: (10, -6), 2: (-8, 6), 3: (18, -12), 6: (-14, -12),
              7: (0, 6), 8: (-8, 6), 9: (8, 4), 10: (0, -8), 13: (0, -8)}
    # FIX 5: pin 3 is now Melbourne #2 (Niemann) — same true spot as pin
    # 13 (Monash, Melbourne), so it needs a nudge + leader line: (18, -12)
    # puts it ~18.4px from pin 13's drawn spot, clear of Odisha/Hong Kong.
    # Pin 4 is now Caracas (González): ~28px from New York, ~34px from
    # Asunción, no nudge needed. Pin 6 (Hong Kong) keeps (-14, -12) +
    # leader: Hong Kong sits only ~9.4px from Manila at its true spot;
    # (-14, -12) moves it up-left, clear of Manila, Odisha, Delhi and
    # Seoul (min ~18px). The old (-18, 12) pushed it into Odisha, 6.2px.
    leaders = {3, 6}
    for n, name, lon, lat in PINS:
        px, py = pin_xy(lon, lat)
        dx, dy = nudges.get(n, (0, 0))
        if n in leaders:
            d.line([px, py, px + dx, py + dy], fill=NAVY, width=1)
        px, py = px + dx, py + dy
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED,
                  outline=WHITE, width=1)
        text(d, (px, py - 5), str(n), F(SANS_B, 8), WHITE, anchor="ma")
    key = "  \u00b7  ".join("%d %s" % (n, nm) for n, nm, _, _ in PINS)
    for i, ln in enumerate(wrap(d, key, F(SANS, 8), mw - 12)):
        text(d, (mx + 6, my + 114 + i * 9), ln, F(SANS, 8), MUTED)

    # ---- hero 2 (Adani, right column under map)
    x0, y0, w2, h2 = 652, 301, 356, 103
    d.rectangle([x0, y0, x0 + w2, y0 + h2], outline=NAVY, width=2)
    art = cover(heroes["hero-adani.png"], w2 - 4, 34, fy=0.28)
    img.paste(art, (x0 + 2, y0 + 2))
    d.rectangle([x0 + 2, y0 + 2, x0 + 2 + 20, y0 + 2 + 20], fill=RED)
    text(d, (x0 + 12, y0 + 4), "2", F(SANS_B, 13), WHITE, anchor="ma")
    hy = y0 + 38
    text(d, (x0 + 8, hy), HERO2["loc"], F(SANS_B, 9), RED)
    chip(d, x0 + w2 - 72, hy - 1, HERO2["chip"])
    hy += 13
    for ln in wrap(d, HERO2["head"], F(SERIF_B, 13), w2 - 16):
        text(d, (x0 + 8, hy), ln, F(SERIF_B, 13), NAVY)
        hy += 15
    for ln in wrap(d, HERO2["body"], F(SANS, 10), w2 - 16):
        text(d, (x0 + 8, hy), ln, F(SANS, 10), INK)
        hy += 12
    text(d, (x0 + 8, y0 + h2 - 11), "Sources: " + HERO2["src"],
         F(SANS, 9), MUTED)

    # ---- hero 3 (Odisha, left) + Trump card (right)
    x0, y0, w1, h3 = 16, 412, 620, 128
    d.rectangle([x0, y0, x0 + w1, y0 + h3], outline=NAVY, width=2)
    art = cover(heroes["hero-odisha.png"], w1 - 4, 48, fy=0.82)
    img.paste(art, (x0 + 2, y0 + 2))
    d.rectangle([x0 + 2, y0 + 2, x0 + 2 + 20, y0 + 2 + 20], fill=RED)
    text(d, (x0 + 12, y0 + 4), "3", F(SANS_B, 13), WHITE, anchor="ma")
    hy = y0 + 54
    text(d, (x0 + 8, hy), HERO3["loc"], F(SANS_B, 9), RED)
    chip(d, x0 + w1 - 72, hy - 1, HERO3["chip"])
    hy += 14
    text(d, (x0 + 8, hy), HERO3["head"], F(SERIF_B, 15), NAVY)
    hy += 18
    for ln in wrap(d, HERO3["body"], F(SANS, 11), w1 - 16):
        text(d, (x0 + 8, hy), ln, F(SANS, 11), INK)
        hy += 14
    why_lines = wrap(d, HERO3["why"], F(SANS_B, 10), w1 - 16)
    text(d, (x0 + 8, hy), why_lines[0], F(SANS_B, 10), RED)
    wx = x0 + 8 + d.textlength(why_lines[0], font=F(SANS_B, 10)) + 10
    text(d, (wx, hy), "Sources: " + HERO3["src"], F(SANS, 9), MUTED)

    x0, y0, w2 = 652, 412, 356
    d.rectangle([x0, y0, x0 + w2, y0 + h3], outline=NAVY, width=2)
    # FIX 2: strip 28 -> 60px, bold single-object art; the WHY line is
    # dropped on this card (no room under a 60px strip + 2-line body).
    art = cover(strips[STRIPS[4]], w2 - 4, 60, fy=0.5)
    img.paste(art, (x0 + 2, y0 + 2))
    d.rectangle([x0 + 2, y0 + 2, x0 + 2 + 20, y0 + 2 + 20], fill=RED)
    text(d, (x0 + 12, y0 + 4), "4", F(SANS_B, 13), WHITE, anchor="ma")
    hy = y0 + 66
    text(d, (x0 + 8, hy), TRUMP["loc"], F(SANS_B, 9), RED)
    chip(d, x0 + w2 - 72, hy - 1, TRUMP["chip"])
    hy += 13
    for ln in wrap(d, TRUMP["head"], F(SERIF_B, 13), w2 - 16):
        text(d, (x0 + 8, hy), ln, F(SERIF_B, 13), NAVY)
        hy += 15
    for ln in wrap(d, TRUMP["body"], F(SANS, 10), w2 - 16):
        text(d, (x0 + 8, hy), ln, F(SANS, 10), INK)
        hy += 11
    text(d, (x0 + 8, y0 + h3 - 12), "Sources: " + TRUMP["src"],
         F(SANS, 9), MUTED)

    # ---- grid rows (stories 5-12) — each card gets its OWN strip image
    # FIX 2: strip 26 -> 60px with bold single-object art; body capped at
    # 2 lines (truncated with ellipsis) so text never collides with the
    # Sources line at the card bottom.
    def take2(lines, font, width):
        if len(lines) <= 2:
            return lines
        out = lines[:2]
        while out[1] and d.textlength(out[1] + " \u2026", font=font) > width:
            out[1] = out[1].rsplit(" ", 1)[0] if " " in out[1] else ""
        out[1] = (out[1] + " \u2026").strip()
        return out

    gw, gh, gap = 240, 136, 12
    for row in range(2):
        for col in range(4):
            st = GRID[row * 4 + col]
            x0 = 16 + col * (gw + gap)
            # FIX 3: grid starts 544 (was 548), row gap 8 -> 4, to harvest
            # room for the taller ALSO ON rows below; cards unchanged.
            y0 = 544 + row * (gh + 4)
            d.rectangle([x0, y0, x0 + gw, y0 + gh], outline=NAVY, width=1)
            art = strip_from(strips[STRIPS[st["n"]]], gw - 2, 60, 0.5)
            img.paste(art, (x0 + 1, y0 + 1))
            d.rectangle([x0 + 1, y0 + 1, x0 + 1 + 18, y0 + 1 + 18], fill=RED)
            text(d, (x0 + 10, y0 + 3), str(st["n"]), F(SANS_B, 11), WHITE,
                 anchor="ma")
            hy = y0 + 64
            text(d, (x0 + 6, hy), st["loc"], F(SANS_B, 8), RED)
            chip(d, x0 + gw - 66, hy - 1, st["chip"])
            hy += 11
            for ln in take2(wrap(d, st["head"], F(SERIF_B, 12), gw - 12),
                            F(SERIF_B, 12), gw - 12):
                text(d, (x0 + 6, hy), ln, F(SERIF_B, 12), NAVY)
                hy += 13
            for ln in take2(wrap(d, st["body"], F(SANS, 10), gw - 12),
                            F(SANS, 10), gw - 12):
                text(d, (x0 + 6, hy), ln, F(SANS, 10), INK)
                hy += 11
            text(d, (x0 + 6, y0 + gh - 11), "Sources: " + st["src"],
                 F(SANS, 8), MUTED)

    # ---- ALSO ON (stories 13-34), 4 columns, 6/6/5/5
    # FIX 5: 22 items (was 32) — even distribution so no column is empty;
    # rows = 6 max, which frees room below for the longer DATE CHECK.
    y0 = 824
    text(d, (16, y0), "ALSO ON FRIDAY 4 DECEMBER \u2014 22 MORE DATED STORIES",
         F(SANS_B, 11), NAVY)
    d.line([16, y0 + 14, W - 16, y0 + 14], fill=NAVY, width=1)
    colw = (W - 32 - 3 * 12) // 4
    row_h = 17
    counts = [6, 6, 5, 5]
    cols, idx = [], 0
    for c in counts:
        cols.append(ALSO[idx:idx + c])
        idx += c
    also_rows = max(len(c) for c in cols)
    for ci in range(4):
        cx = 16 + ci * (colw + 12)
        cy = y0 + 19
        for n, item, src in cols[ci]:
            d.ellipse([cx, cy, cx + 17, cy + 17], fill=RED, outline=WHITE,
                      width=1)
            text(d, (cx + 8, cy + 3), str(n), F(SANS_B, 10), WHITE,
                 anchor="ma")
            sf = F(SANS_B, 8)
            sw = d.textlength(src, font=sf)
            sx = cx + colw - sw
            text(d, (sx, cy + 4), src, sf, NAVY)
            hf = F(SANS_B, 11)
            maxw = (sx - 8) - (cx + 22)
            ht = item
            while d.textlength(ht, font=hf) > maxw and " " in ht:
                ht = ht.rsplit(" ", 1)[0] + "\u2026"
            text(d, (cx + 22, cy + 2), ht, hf, INK)
            cy += row_h

    # ---- DATE CHECK (full paragraph, top-1 style)
    # FIX 5: rows end at 824+19+6*17 = 945, so the box starts at 949 and
    # runs to 1008 (59px) — room for the 4-line paragraph naming all
    # 33 removed stories (20 round 1 + 13 round 2) + the 6 earlier
    # exclusions, grouped by real date.
    y0 = 824 + 19 + also_rows * row_h + 4
    d.rectangle([16, y0, W - 16, 1008], outline=RED, width=1)
    for i, ln in enumerate(wrap(d, DATE_CHECK, F(SANS, 9), W - 48)):
        text(d, (24, y0 + 3 + i * 11), ln, F(SANS, 9), INK)

    # ---- footer legend
    y0 = 1012
    foot = ("OFFICIAL = announced by an authority  \u00b7  CONFIRMED = 2+ outlets  "
            "\u00b7  REPORTED = one outlet  \u00b7  CLAIM = one side, unverified  "
            "\u00b7  Times UTC  \u00b7  Hero scenes: generated illustration  \u00b7  "
            "34 stories, all dated 4 Dec 2026")
    for i, ln in enumerate(wrap(d, foot, F(SANS, 8), W - 32)):
        text(d, (16, y0 + i * 10), ln, F(SANS, 8), MUTED)

    od = out_dir()
    os.makedirs(od, exist_ok=True)
    img.save(os.path.join(od, "entry.png"))


def main():
    try:
        build()
    except ImportError:
        # Pillow is not installed in this environment: serve the
        # pre-rendered entry.png shipped in the repo instead.
        import shutil
        src = os.path.join(BASE, "entry.png")
        dst = os.path.join(out_dir(), "entry.png")
        os.makedirs(out_dir(), exist_ok=True)
        shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
