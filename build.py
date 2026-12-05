#!/usr/bin/env python3
"""Build the news-image-20261204 entry (Friday 4 December 2026).

Draws three 1024x1024 variants with Pillow, all flat procedural
pictograms, no photos, no network, no randomness, no clock.
The best variant becomes entry.png. The entry program (main.py)
is a separate tiny copy program; this script is the build tool.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
VAR_DIR = os.path.join(HERE, "variants")

PAPER = (247, 243, 234)
INK = (17, 17, 17)
NAVY = (27, 42, 74)
NAVY_LT = (38, 58, 102)
RED = (179, 35, 27)
GOLD = (184, 134, 11)
TEAL = (14, 107, 107)
GREEN = (31, 122, 63)
AMBER = (176, 124, 0)
OCEAN = (214, 230, 241)
LAND = (211, 204, 172)
LAND_DK = (190, 181, 143)
GREY = (90, 90, 90)
LINE = (120, 110, 95)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def wrap(d, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, f, fill=INK, leading=None):
    if leading is None:
        leading = f.size + 3
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


TAG_FILL = {"CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIMED": RED}


def tag_chip(d, x, y, tag, f):
    w = d.textlength(tag, font=f) + 12
    h = f.size + 8
    d.rounded_rectangle([x, y, x + w, y + h], radius=4,
                        fill=TAG_FILL.get(tag, GREY))
    d.text((x + 6, y + 4), tag, font=f, fill=(255, 255, 255))
    return w


def rule(d, x0, x1, y, fill=INK, width=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def masthead(d, date_big=True):
    d.rectangle([0, 0, W, 62], fill=NAVY)
    d.text((24, 8), "THE DAILY GLOBE", font=font(SERIF_B, 40), fill=(255, 255, 255))
    d.text((W - 24 - d.textlength("THE WORLD IN ONE PAGE", font=font(SANS_B, 15)),
            24), "THE WORLD IN ONE PAGE", font=font(SANS_B, 15), fill=(200, 210, 235))
    d.text((24, 74), "FRIDAY, 4 DECEMBER 2026", font=font(SANS_B, 44), fill=INK)
    d.text((W - 24 - d.textlength("16 STORIES  •  10 REGIONS",
            font=font(SANS_B, 15)), 92), "16 STORIES  •  10 REGIONS",
           font=font(SANS_B, 15), fill=RED)
    rule(d, 24, W - 24, 134, fill=INK, width=3)


def markets_strip(d, y):
    d.rectangle([0, y, W, y + 30], fill=(233, 226, 205))
    s = ("MARKETS  —  S&P 500  7,297  -1.5%    Nasdaq  24,187  -2.4%    "
         "Dow  50,761  -0.8%    Bitcoin  $45,417  -13.9%    Brent  $91.44    Gold  $3,820")
    d.text(((W - d.textlength(s, font=font(SANS_B, 12))) / 2, y + 8),
           s, font=font(SANS_B, 12), fill=INK)
    return y + 30


def footer(d, y, h=1024):
    """DATE CHECK + sources. y is the top of the footer band."""
    d.rectangle([0, y, W, h], fill=(233, 226, 205))
    f1 = font(SANS_B, 13)
    f2 = font(SANS, 12)
    s1 = ("DATE CHECK — Every story above happened or was first reported on "
          "Friday 4 Dec 2026. Not today: China tunnel fire (5 Dec), Gambia vote (5 Dec), "
          "US jobless claims (3 Dec).")
    for i, ln in enumerate(wrap(d, s1, f1, W - 48)):
        d.text((24, y + 6 + i * 17), ln, font=f1, fill=RED)
    y2 = y + 6 + len(wrap(d, s1, f1, W - 48)) * 17 + 2
    s2 = ("Sources: AP, Reuters, Just Security, GMA News, RBI, Yahoo Finance. "
          "CONFIRMED = confirmed by 2+ outlets or official statement. "
          "REPORTED = reported by a named outlet, not yet independently confirmed. "
          "CLAIMED = one side's claim.")
    for i, ln in enumerate(wrap(d, s2, f2, W - 48)):
        d.text((24, y2 + i * 15), ln, font=f2, fill=GREY)
    return h


def story_card(d, x, y, w, h, st, picto_fn, head_size=15, deck_size=12,
               deck_lines=2):
    """Compact card: pictogram left, headline + deck + tag right."""
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)
    px, py, ps = x + 8, y + 8, min(56, h - 16)
    picto_fn(d, px, py, ps)
    tx = x + 8 + ps + 8
    tw = w - (ps + 24)
    hf = font(SANS_B, head_size)
    df = font(SANS, deck_size)
    lines = wrap(d, st["head"], hf, tw)
    yy = text_block(d, tx, y + 7, lines[:2], hf, leading=head_size + 2)
    dl = wrap(d, st["deck"], df, tw)
    tag_y = y + h - 20
    avail = tag_y - 2 - yy
    fit = max(0, avail // (deck_size + 2))
    yy = text_block(d, tx, yy + 1, dl[:min(deck_lines, fit)], df,
                    leading=deck_size + 2)
    tag_chip(d, tx, y + h - 20, st["tag"], font(SANS_B, 10))
    d.text((tx + d.textlength(st["tag"], font=font(SANS_B, 10)) + 20, y + h - 19),
           st["src"], font=font(SANS, 10), fill=GREY)


STORIES = [
    dict(n=1, region="RUSSIA", head="BLAST AT RUSSIA'S NUCLEAR HEART",
         deck="Explosion at Sarov arms research centre kills 5; officials say no radiation leaked",
         tag="CONFIRMED", src="AP", pic="blast", pin=(43, 54)),
    dict(n=2, region="INDONESIA", head="PAPUA TOLL RISES TO 62",
         deck="Unrest across Papua kills 62, 39 in Wamena; 69 hurt, 11,111 displaced",
         tag="CONFIRMED", src="AP", pic="flame", pin=(141, -4)),
    dict(n=3, region="MARKETS", head="BITCOIN FLASH CRASH",
         deck="Plunges ~14% to $45,417; low near $42,000, lowest in nearly 3 years",
         tag="CONFIRMED", src="Yahoo Finance", pic="bitcoin", pin=None),
    dict(n=4, region="EUROPE", head="KREMLIN'S FAKE CALL EXPOSED",
         deck="Bogus Burnham-Macron transcript read out by Moscow; London and Paris call it fake",
         tag="CONFIRMED", src="AP", pic="doc", pin=(0, 51)),
    dict(n=5, region="MIDDLE EAST", head="HOUTHI STRIKE KILLS SYRIA NAVY CHIEF",
         deck="Missile hits Saudi base; Syria's navy commander and 3 officers dead",
         tag="REPORTED", src="AP", pic="missile", pin=(47, 24)),
    dict(n=6, region="GAZA", head="GAZA FORCE 'WITHIN A MONTH'",
         deck="International stabilisation force could enter in 30-60 days; 500 troops first",
         tag="REPORTED", src="AP", pic="helmet", pin=(34, 31)),
    dict(n=7, region="VENEZUELA", head="GONZALEZ COMES HOME",
         deck="Venezuela's recognised election winner returns from exile in Spain",
         tag="CONFIRMED", src="AP", pic="ballot", pin=(-66, 10)),
    dict(n=8, region="USA", head="SENATE GRILLS NVIDIA CHIEF",
         deck="Huang questioned over alleged AI-chip diversion to China; Trump defends him",
         tag="REPORTED", src="Reuters", pic="chip", pin=(-77, 39)),
    dict(n=9, region="USA", head="TRUMP SIGNS 63 PARDONS",
         deck="63 pardons and commutations signed in one day",
         tag="CONFIRMED", src="AP", pic="seal", pin=None),
    dict(n=10, region="USA / MEXICO", head="STORM KILLS 3 IN CALIFORNIA",
         deck="Mud, water rescues and a shut border crossing from S. California to Tijuana",
         tag="CONFIRMED", src="AP", pic="storm", pin=(-117, 32)),
    dict(n=11, region="INDIA", head="INDIA HIKES RATE TO 6%",
         deck="RBI lifts repo rate 50bp - biggest hike since Sep 2022 - as inflation tops 6%",
         tag="CONFIRMED", src="RBI", pic="arrow", pin=(77, 28)),
    dict(n=12, region="N. KOREA / CHINA", head="KIM HEADS HOME FROM CHINA",
         deck="North Korea's leader ends first state visit to Beijing after 3 days",
         tag="CONFIRMED", src="Reuters", pic="train", pin=(125, 39)),
    dict(n=13, region="PHILIPPINES", head="DUTERTE TAKES THE STAND",
         deck="Philippine VP testifies on day 49 of her impeachment trial",
         tag="CONFIRMED", src="GMA News", pic="court", pin=(121, 14)),
    dict(n=14, region="NEPAL", head="NEPAL'S FLOOD DEAD NAMED",
         deck="Thousands missing in August floods officially declared dead",
         tag="CONFIRMED", src="AP", pic="flood", pin=(85, 27)),
    dict(n=15, region="AUSTRALIA", head="SYDNEY BAKES AT 39C",
         deck="First major heatwave of summer; severe El Nino feared",
         tag="REPORTED", src="AP", pic="sun", pin=(151, -33)),
    dict(n=16, region="UNITED NATIONS", head="KEEP HUMANS IN CHARGE OF NUKES",
         deck="UN conference urges human control of all weapons as AI spreads",
         tag="CONFIRMED", src="AP", pic="atom", pin=(6, 46)),
]

MEANWHILE = [
    ("EU", "EU releases ~EUR 1.8bn for Ukrainian defence", "REPORTED"),
    ("UKRAINE", "Russian strike on Kyiv mall kills 4", "REPORTED"),
    ("SUDAN", "UN: 19m face hunger after aid site hit near Nyala", "REPORTED"),
    ("CLIMATE", "WMO: strongest El Nino on record, into 2027", "REPORTED"),
    ("AUSTRALIA", "Woolworths discloses customer data incident", "REPORTED"),
    ("CUBA", "Canadian pilot drops leaflets over Havana", "REPORTED"),
]

TIMELINE = [
    ("04:30 UTC", "RBI hikes rate to 6.00%"),
    ("15:01 UTC", "Kim's China visit"),
    ("18:55 UTC", "Sarov blast kills 5"),
    ("23:09 UTC", "Bitcoin low $41,679"),
]


# ---------------- pictograms (flat, procedural, ~square box) ----------------

def pic_blast(d, x, y, s):
    cx, cy, r = x + s / 2, y + s / 2, s / 2
    pts = []
    import math
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.55
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(255, 176, 32), outline=(179, 35, 27))
    d.ellipse([cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42],
              fill=(179, 35, 27))
    d.ellipse([cx - r * 0.18, cy - r * 0.18, cx + r * 0.18, cy + r * 0.18],
              fill=(255, 230, 120))


def pic_flame(d, x, y, s):
    d.polygon([(x + s * 0.5, y + s * 0.05), (x + s * 0.85, y + s * 0.55),
               (x + s * 0.7, y + s * 0.55), (x + s * 0.9, y + s * 0.95),
               (x + s * 0.1, y + s * 0.95), (x + s * 0.3, y + s * 0.55),
               (x + s * 0.15, y + s * 0.55)], fill=(230, 90, 20))
    d.polygon([(x + s * 0.5, y + s * 0.4), (x + s * 0.68, y + s * 0.7),
               (x + s * 0.32, y + s * 0.7)], fill=(255, 200, 60))


def pic_bitcoin(d, x, y, s):
    d.ellipse([x + 2, y + 2, x + s - 2, y + s - 2], fill=(247, 147, 26),
              outline=(150, 80, 0), width=2)
    d.text((x + s / 2 - d.textlength("B", font=font(SERIF_B, int(s * 0.62))) / 2,
            y + s * 0.14), "B", font=font(SERIF_B, int(s * 0.62)), fill=(255, 255, 255))


def pic_doc(d, x, y, s):
    d.rectangle([x + s * 0.15, y + s * 0.05, x + s * 0.85, y + s * 0.95],
                fill=(255, 255, 255), outline=INK, width=2)
    for i in range(4):
        yy = y + s * (0.2 + i * 0.16)
        d.line([(x + s * 0.25, yy), (x + s * 0.75, yy)], fill=GREY, width=2)
    f = font(SANS_B, max(10, int(s * 0.22)))
    tw = d.textlength("FAKE", font=f)
    d.rectangle([x + (s - tw) / 2 - 4, y + s * 0.62, x + (s + tw) / 2 + 4,
                 y + s * 0.62 + f.size + 6], outline=RED, width=3)
    d.text((x + (s - tw) / 2, y + s * 0.62 + 2), "FAKE", font=f, fill=RED)


def pic_missile(d, x, y, s):
    d.polygon([(x + s * 0.15, y + s * 0.55), (x + s * 0.7, y + s * 0.3),
               (x + s * 0.85, y + s * 0.45), (x + s * 0.3, y + s * 0.7)],
              fill=(120, 120, 120), outline=INK)
    d.polygon([(x + s * 0.15, y + s * 0.55), (x + s * 0.05, y + s * 0.75),
               (x + s * 0.28, y + s * 0.72)], fill=(255, 176, 32))
    d.ellipse([x + s * 0.75, y + s * 0.1, x + s * 0.95, y + s * 0.3],
              fill=(179, 35, 27))


def pic_helmet(d, x, y, s):
    d.pieslice([x + s * 0.1, y + s * 0.15, x + s * 0.9, y + s * 0.95],
               180, 360, fill=(70, 130, 200))
    d.rectangle([x + s * 0.05, y + s * 0.55, x + s * 0.95, y + s * 0.68],
                fill=(50, 100, 170))
    d.text((x + s / 2 - d.textlength("UN", font=font(SANS_B, int(s * 0.22))) / 2,
            y + s * 0.24), "UN", font=font(SANS_B, int(s * 0.22)), fill=(255, 255, 255))


def pic_ballot(d, x, y, s):
    d.rectangle([x + s * 0.2, y + s * 0.35, x + s * 0.8, y + s * 0.95],
                fill=(150, 110, 60), outline=INK, width=2)
    d.line([(x + s * 0.35, y + s * 0.35), (x + s * 0.65, y + s * 0.35)],
           fill=INK, width=3)
    d.polygon([(x + s * 0.35, y + s * 0.05), (x + s * 0.75, y + s * 0.05),
               (x + s * 0.75, y + s * 0.4), (x + s * 0.35, y + s * 0.4)],
              fill=(255, 255, 255), outline=INK)
    d.line([(x + s * 0.42, y + s * 0.22), (x + s * 0.5, y + s * 0.32),
            (x + s * 0.68, y + s * 0.12)], fill=GREEN, width=3)


def pic_chip(d, x, y, s):
    d.rectangle([x + s * 0.2, y + s * 0.2, x + s * 0.8, y + s * 0.8],
                fill=(30, 40, 60), outline=INK, width=2)
    for i in range(3):
        d.line([(x + s * (0.2 + i * 0.3), y + s * 0.05),
                (x + s * (0.2 + i * 0.3), y + s * 0.2)], fill=INK, width=2)
        d.line([(x + s * (0.2 + i * 0.3), y + s * 0.8),
                (x + s * (0.2 + i * 0.3), y + s * 0.95)], fill=INK, width=2)
        d.line([(x + s * 0.05, y + s * (0.2 + i * 0.3)),
                (x + s * 0.2, y + s * (0.2 + i * 0.3))], fill=INK, width=2)
        d.line([(x + s * 0.8, y + s * (0.2 + i * 0.3)),
                (x + s * 0.95, y + s * (0.2 + i * 0.3))], fill=INK, width=2)
    d.text((x + s / 2 - d.textlength("AI", font=font(SANS_B, int(s * 0.28))) / 2,
            y + s * 0.36), "AI", font=font(SANS_B, int(s * 0.28)), fill=(120, 200, 255))


def pic_seal(d, x, y, s):
    d.ellipse([x + s * 0.15, y + s * 0.1, x + s * 0.85, y + s * 0.8],
              fill=(179, 35, 27), outline=(120, 20, 15), width=2)
    d.text((x + s / 2 - d.textlength("63", font=font(SANS_B, int(s * 0.32))) / 2,
            y + s * 0.26), "63", font=font(SANS_B, int(s * 0.32)), fill=(255, 255, 255))
    d.polygon([(x + s * 0.35, y + s * 0.75), (x + s * 0.3, y + s * 0.95),
               (x + s * 0.5, y + s * 0.85), (x + s * 0.65, y + s * 0.75)],
              fill=(140, 25, 20))


def pic_storm(d, x, y, s):
    d.ellipse([x + s * 0.1, y + s * 0.2, x + s * 0.45, y + s * 0.55], fill=(120, 125, 135))
    d.ellipse([x + s * 0.35, y + s * 0.1, x + s * 0.7, y + s * 0.5], fill=(140, 145, 155))
    d.ellipse([x + s * 0.55, y + s * 0.25, x + s * 0.9, y + s * 0.55], fill=(120, 125, 135))
    d.polygon([(x + s * 0.5, y + s * 0.5), (x + s * 0.38, y + s * 0.75),
               (x + s * 0.5, y + s * 0.75), (x + s * 0.42, y + s * 0.95),
               (x + s * 0.62, y + s * 0.6)], fill=(255, 200, 40))
    for xx in (0.2, 0.75):
        d.line([(x + s * xx, y + s * 0.62), (x + s * xx, y + s * 0.8)],
               fill=(70, 130, 200), width=3)


def pic_arrow(d, x, y, s):
    d.polygon([(x + s * 0.5, y + s * 0.05), (x + s * 0.85, y + s * 0.45),
               (x + s * 0.62, y + s * 0.45), (x + s * 0.62, y + s * 0.9),
               (x + s * 0.38, y + s * 0.9), (x + s * 0.38, y + s * 0.45),
               (x + s * 0.15, y + s * 0.45)], fill=(31, 122, 63))
    d.text((x + s / 2 - d.textlength("6%", font=font(SANS_B, int(s * 0.24))) / 2,
            y + s * 0.62), "6%", font=font(SANS_B, int(s * 0.24)), fill=(255, 255, 255))


def pic_train(d, x, y, s):
    d.rectangle([x + s * 0.1, y + s * 0.2, x + s * 0.9, y + s * 0.75],
                fill=(27, 42, 74), outline=INK, width=2)
    for i in range(3):
        d.rectangle([x + s * (0.2 + i * 0.24), y + s * 0.32,
                     x + s * (0.36 + i * 0.24), y + s * 0.52],
                    fill=(200, 225, 255))
    for xx in (0.25, 0.75):
        d.ellipse([x + s * xx - s * 0.07, y + s * 0.72, x + s * xx + s * 0.07,
                   y + s * 0.86], fill=INK)
    d.line([(x, y + s * 0.9), (x + s, y + s * 0.9)], fill=INK, width=3)


def pic_court(d, x, y, s):
    d.polygon([(x + s * 0.1, y + s * 0.3), (x + s * 0.5, y + s * 0.05),
               (x + s * 0.9, y + s * 0.3)], fill=(150, 110, 60))
    for i in range(3):
        d.rectangle([x + s * (0.18 + i * 0.28), y + s * 0.35,
                     x + s * (0.3 + i * 0.28), y + s * 0.85],
                    fill=(210, 190, 150), outline=INK)
    d.rectangle([x + s * 0.1, y + s * 0.85, x + s * 0.9, y + s * 0.93], fill=INK)


def pic_flood(d, x, y, s):
    d.polygon([(x + s * 0.5, y + s * 0.1), (x + s * 0.9, y + s * 0.45),
               (x + s * 0.1, y + s * 0.45)], fill=(150, 110, 60))
    d.rectangle([x + s * 0.2, y + s * 0.45, x + s * 0.8, y + s * 0.6],
                fill=(210, 190, 150), outline=INK)
    for yy in (0.68, 0.8):
        d.arc([x, y + s * yy, x + s, y + s * (yy + 0.22)], 0, 180,
              fill=(40, 110, 180), width=4)


def pic_sun(d, x, y, s):
    import math
    cx, cy, r = x + s / 2, y + s * 0.42, s * 0.26
    for i in range(8):
        ang = math.pi * i / 4
        d.line([(cx + r * 1.25 * math.cos(ang), cy + r * 1.25 * math.sin(ang)),
                (cx + r * 1.6 * math.cos(ang), cy + r * 1.6 * math.sin(ang))],
               fill=(230, 150, 20), width=3)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 190, 40))
    d.rectangle([x + s * 0.72, y + s * 0.6, x + s * 0.82, y + s * 0.95],
                fill=(200, 60, 40))
    d.ellipse([x + s * 0.68, y + s * 0.55, x + s * 0.86, y + s * 0.73],
              fill=(200, 60, 40))


def pic_atom(d, x, y, s):
    cx, cy = x + s / 2, y + s / 2
    for ang in (0, 60, 120):
        d.ellipse([cx - s * 0.42, cy - s * 0.16, cx + s * 0.42, cy + s * 0.16],
                  outline=NAVY, width=2)
        # rotate by drawing a second ellipse via transform is overkill;
        # use arcs to suggest orbits
    d.ellipse([cx - s * 0.1, cy - s * 0.1, cx + s * 0.1, cy + s * 0.1],
              fill=RED)
    d.ellipse([cx + s * 0.3, cy - s * 0.28, cx + s * 0.4, cy - s * 0.18],
              fill=NAVY)
    d.ellipse([cx - s * 0.38, cy + s * 0.22, cx - s * 0.28, cy + s * 0.32],
              fill=NAVY)


PICTOS = {"blast": pic_blast, "flame": pic_flame, "bitcoin": pic_bitcoin,
          "doc": pic_doc, "missile": pic_missile, "helmet": pic_helmet,
          "ballot": pic_ballot, "chip": pic_chip, "seal": pic_seal,
          "storm": pic_storm, "arrow": pic_arrow, "train": pic_train,
          "court": pic_court, "flood": pic_flood, "sun": pic_sun,
          "atom": pic_atom}

# ---------------- world map (simplified equirectangular polygons) ----------------

CONTINENTS = [
    # North America
    [(-168, 65), (-145, 70), (-125, 71), (-110, 68), (-95, 68), (-85, 66),
     (-75, 62), (-65, 60), (-55, 52), (-60, 47), (-68, 44), (-74, 40),
     (-76, 35), (-80, 30), (-84, 30), (-90, 28), (-97, 26), (-97, 16),
     (-90, 14), (-84, 12), (-79, 9), (-83, 10), (-90, 14), (-95, 17),
     (-100, 19), (-105, 22), (-110, 24), (-114, 30), (-120, 35), (-124, 42),
     (-125, 49), (-132, 57), (-145, 60), (-155, 58), (-165, 60), (-168, 65)],
    # Greenland
    [(-45, 60), (-32, 68), (-22, 70), (-30, 76), (-45, 78), (-58, 76),
     (-58, 68), (-52, 64), (-45, 60)],
    # South America
    [(-79, 9), (-77, 4), (-80, -3), (-78, -10), (-72, -18), (-70, -24),
     (-71, -31), (-73, -38), (-72, -46), (-68, -52), (-66, -55), (-64, -48),
     (-60, -40), (-56, -34), (-50, -30), (-44, -23), (-38, -15), (-35, -8),
     (-38, -4), (-44, -2), (-50, 0), (-54, 5), (-59, 8), (-64, 10),
     (-70, 12), (-76, 10), (-79, 9)],
    # Africa
    [(-17, 15), (-16, 21), (-12, 27), (-8, 31), (-4, 35), (2, 37), (10, 37),
     (12, 33), (20, 32), (28, 31), (32, 31), (35, 28), (38, 21), (40, 16),
     (44, 12), (50, 11), (47, 5), (42, -1), (40, -8), (37, -14), (34, -19),
     (31, -25), (27, -32), (20, -35), (16, -30), (13, -22), (12, -15),
     (12, -7), (9, 4), (2, 6), (-7, 5), (-13, 8), (-17, 12), (-17, 15)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 50), (2, 51),
     (5, 53), (8, 55), (8, 57), (11, 58), (7, 60), (5, 62), (10, 64),
     (16, 68), (22, 70), (28, 71), (32, 70), (38, 68), (42, 67), (44, 66),
     (40, 63), (34, 60), (30, 59), (26, 58), (22, 56), (19, 54), (14, 54),
     (10, 54), (7, 54), (3, 53), (0, 51), (-4, 50), (-5, 48), (-2, 46),
     (-4, 44), (-6, 40), (-9, 38), (-10, 36)],
    # UK
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 55), (1, 52), (-2, 51), (-5, 50)],
    # Asia north/central (coarse block, no indentations)
    [(28, 36), (30, 40), (33, 42), (30, 45), (35, 46), (40, 47), (44, 45),
     (46, 42), (48, 40), (50, 38), (54, 37), (57, 38), (60, 40), (64, 42),
     (68, 44), (72, 46), (76, 49), (80, 52), (86, 55), (92, 58), (98, 61),
     (104, 64), (110, 66), (116, 69), (122, 72), (128, 71), (134, 71),
     (140, 72), (146, 72), (152, 70), (158, 68), (162, 66), (160, 62),
     (156, 59), (150, 59), (144, 57), (141, 52), (138, 47), (135, 44),
     (132, 42), (129, 38), (126, 36), (122, 37), (120, 34), (117, 31),
     (113, 28), (109, 24), (106, 20), (103, 16), (100, 13), (97, 10),
     (95, 12), (92, 16), (88, 20), (84, 22), (80, 24), (76, 26), (72, 27),
     (68, 26), (64, 26), (60, 26), (56, 27), (52, 28), (48, 29), (44, 30),
     (40, 31), (36, 33), (32, 34), (28, 36)],
    # India
    [(77, 8), (80, 14), (84, 18), (88, 22), (86, 24), (82, 20), (79, 14),
     (77, 10), (77, 8)],
    # Arabia
    [(43, 12), (48, 14), (52, 15), (55, 17), (58, 20), (60, 24), (56, 26),
     (52, 28), (48, 29), (44, 29), (42, 28), (40, 27), (38, 25), (36, 23),
     (35, 20), (36, 18), (39, 16), (42, 14), (43, 12)],
    # Malay peninsula
    [(100, 13), (103, 10), (105, 7), (104, 4), (101, 3), (99, 6), (98, 10),
     (100, 13)],
    # Australia
    [(114, -22), (114, -30), (115, -34), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (114, -22)],
    # Japan
    [(130, 31), (132, 33), (134, 34), (136, 35), (138, 35), (140, 36),
     (141, 39), (141, 42), (142, 44), (144, 44), (142, 42), (140, 38),
     (139, 36), (137, 34), (135, 33), (132, 32), (130, 31)],
    # Sumatra
    [(95, 5), (100, 0), (104, -3), (106, -6), (102, -5), (98, 2), (95, 5)],
    # Borneo
    [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (113, -3),
     (110, -2), (109, 1)],
    # New Guinea
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -8), (147, -8),
     (142, -8), (138, -7), (134, -4), (131, -1)],
    # Java
    [(105, -6), (110, -7), (114, -7), (114, -8), (108, -8), (105, -6)],
]


def draw_map(d, x, y, w, h, pins):
    """pins: list of (lon, lat, number). Uniform equirectangular scale,
    centred in the panel, with a light graticule."""
    d.rectangle([x, y, x + w, y + h], fill=OCEAN, outline=LINE, width=1)
    scale = min(w / 360.0, h / 150.0)
    mw, mh = 360 * scale, 150 * scale
    ox = x + (w - mw) / 2
    oy = y + (h - mh) / 2

    def px(lon, lat):
        return ox + (lon + 180) * scale
    def py(lat):
        return oy + (90 - lat) * scale
    # graticule every 30 degrees
    for lon in range(-180, 181, 30):
        d.line([(px(lon, 90), oy), (px(lon, -60), oy + mh)],
               fill=(190, 205, 220), width=1)
    for lat in range(60, -61, -30):
        d.line([(ox, py(lat)), (ox + mw, py(lat))],
               fill=(190, 205, 220), width=1)
    gf = font(SANS, 11)
    d.text((ox + 6, oy + 6), "ARCTIC OCEAN", font=gf, fill=(140, 165, 185))
    d.text((ox + 6, oy + mh - 18), "SOUTHERN OCEAN", font=gf,
           fill=(140, 165, 185))
    for poly in CONTINENTS:
        pts = [(px(lon, lat), py(lat)) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_DK)
    for lon, lat, num in pins:
        cx, cy = px(lon, lat), py(lat)
        r = 11
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                  outline=(255, 255, 255), width=2)
        t = str(num)
        f = font(SANS_B, 12)
        d.text((cx - d.textlength(t, font=f) / 2, cy - 8), t, font=f,
               fill=(255, 255, 255))


# ---------------- variants ----------------

def base():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    markets_strip(d, 140)
    return img, d


def lead_panel(d, st, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)
    # pictogram panel (navy, blast scene)
    pw = int(w * 0.34)
    d.rectangle([x + 1, y + 1, x + pw, y + h - 1], fill=NAVY)
    pic_blast(d, x + pw / 2 - 78, y + h / 2 - 78, 156)
    d.text((x + 14, y + h - 26), "SAROV, RUSSIA", font=font(SANS_B, 13),
           fill=(255, 255, 255))
    tx = x + pw + 16
    tw = w - pw - 32
    d.text((tx, y + 10), "RUSSIA  —  SAROV", font=font(SANS_B, 14), fill=RED)
    hf = font(SERIF_B, 32)
    yy = text_block(d, tx, y + 32, wrap(d, st["head"], hf, tw)[:2], hf,
                    leading=35)
    df = font(SANS, 15)
    yy = text_block(d, tx, yy + 6, wrap(d, st["deck"], df, tw)[:3], df,
                    leading=19)
    tag_chip(d, tx, y + h - 26, st["tag"], font(SANS_B, 11))
    d.text((tx + 110, y + h - 25), "Source: " + st["src"],
           font=font(SANS, 11), fill=GREY)


def variant_a():
    img, d = base()
    by = STORIES[0]
    lead_panel(d, by, 24, 178, 976, 200)
    rows = [
        [STORIES[1], STORIES[2], STORIES[3]],
        [STORIES[4], STORIES[5], STORIES[6]],
        [STORIES[7], STORIES[8], STORIES[9]],
        [STORIES[10], STORIES[11], STORIES[12]],
        [STORIES[13], STORIES[14], STORIES[15]],
    ]
    y = 384
    rh, gap = 94, 6
    for row in rows:
        cw = (976 - gap * (len(row) - 1)) // len(row)
        for i, st in enumerate(row):
            story_card(d, 24 + i * (cw + gap), y, cw, rh, st,
                       PICTOS[st["pic"]], head_size=14, deck_size=12)
        y += rh + gap
    # meanwhile strip (short form, 2 lines max)
    f = font(SANS, 12)
    s = ("MEANWHILE — EU: EUR 1.8bn for Ukraine defence  •  Kyiv mall strike kills 4  •  "
         "Sudan: 19m face hunger  •  Strongest El Nino on record  •  Woolworths data incident  •  "
         "Leaflets over Havana")
    yy = 888
    for ln in wrap(d, s, f, 976):
        d.text((24, yy), ln, font=f, fill=INK)
        yy += 15
    # UTC timeline
    f2 = font(SANS_B, 11)
    s2 = "UTC TIMELINE — " + "   ".join("%s  %s" % t for t in TIMELINE)
    d.text((24, 920), s2, font=f2, fill=NAVY)
    footer(d, 940)
    return img


def variant_b():
    img, d = base()
    d.text((24, 176), "WHERE IT HAPPENED — 10 PLACES, ONE DAY",
           font=font(SANS_B, 16), fill=NAVY)
    pins = [(st["pin"][0], st["pin"][1], st["n"])
            for st in STORIES if st["pin"] is not None][:10]
    draw_map(d, 24, 204, 556, 592, pins)
    # right list: the 10 pinned stories, numbered
    pinned = [st for st in STORIES if st["pin"] is not None][:10]
    y = 204
    rh = 58
    for st in pinned:
        x0 = 596
        d.ellipse([x0, y + 4, x0 + 20, y + 24], fill=RED)
        t = str(st["n"])
        fnum = font(SANS_B, 12)
        d.text((x0 + 10 - d.textlength(t, font=fnum) / 2, y + 7), t,
               font=fnum, fill=(255, 255, 255))
        tx = x0 + 28
        tw = 1000 - tx
        hf = font(SANS_B, 14)
        yy = text_block(d, tx, y + 2, wrap(d, st["head"], hf, tw)[:1], hf,
                        leading=16)
        df = font(SANS, 11)
        yy = text_block(d, tx, yy + 1, wrap(d, st["deck"], df, tw)[:2], df,
                        leading=13)
        tf = font(SANS_B, 10)
        d.text((tx, y + rh - 12), st["tag"], font=tf,
               fill=TAG_FILL.get(st["tag"], GREY))
        d.text((tx + d.textlength(st["tag"], font=tf) + 8, y + rh - 12),
               "•  " + st["src"], font=font(SANS, 10), fill=GREY)
        y += rh
    # bottom band: the 6 stories not in the pinned list, 2 rows x 3
    rest = [STORIES[2], STORIES[8], STORIES[12], STORIES[13], STORIES[14],
            STORIES[15]]
    y = 798
    rh2, gap = 58, 5
    for r in range(2):
        row = rest[r * 3:(r + 1) * 3]
        cw = (976 - gap * 2) // 3
        for i, st in enumerate(row):
            story_card(d, 24 + i * (cw + gap), y, cw, rh2, st,
                       PICTOS[st["pic"]], head_size=13, deck_size=11,
                       deck_lines=1)
        y += rh2 + gap
    f2 = font(SANS_B, 11)
    s2 = "UTC TIMELINE — " + "   ".join("%s  %s" % t for t in TIMELINE)
    d.text((24, 924), s2, font=f2, fill=NAVY)
    footer(d, 948)
    return img


def variant_c():
    img, d = base()
    # hero: big Sarov scene
    x, y, w, h = 24, 178, 976, 380
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    # facility silhouette
    d.rectangle([x + 40, y + h - 150, x + 220, y + h - 60], fill=(15, 25, 50))
    d.rectangle([x + 240, y + h - 190, x + 360, y + h - 60], fill=(15, 25, 50))
    d.rectangle([x + 380, y + h - 130, x + 560, y + h - 60], fill=(15, 25, 50))
    for bx in (120, 300, 460):
        for wy in range(0, 3):
            d.rectangle([x + bx, y + h - 140 + wy * 22, x + bx + 18,
                         y + h - 128 + wy * 22], fill=(255, 200, 80))
    pic_blast(d, x + w - 330, y + 30, 280)
    d.rectangle([x, y + h - 118, x + w, y + h], fill=(179, 35, 27))
    d.text((x + 16, y + h - 110), "BLAST AT RUSSIA'S NUCLEAR HEART",
           font=font(SERIF_B, 34), fill=(255, 255, 255))
    d.text((x + 16, y + h - 62),
           "Explosion at Sarov arms research centre kills 5; officials say no radiation leaked",
           font=font(SANS, 15), fill=(255, 235, 220))
    tag_chip(d, x + 16, y + h - 32, "CONFIRMED", font(SANS_B, 11))
    d.text((x + 130, y + h - 31), "Source: AP  •  Sarov, Russia",
           font=font(SANS, 11), fill=(255, 235, 220))
    # 6 compact rows
    rows = [STORIES[1], STORIES[2], STORIES[3], STORIES[6], STORIES[10],
            STORIES[8]]
    y = 570
    rh = 52
    for st in rows:
        d.rectangle([24, y, 1000, y + rh], outline=LINE, width=1)
        PICTOS[st["pic"]](d, 32, y + 6, 40)
        tx = 84
        hf = font(SANS_B, 15)
        d.text((tx, y + 5), st["head"], font=hf, fill=INK)
        df = font(SANS, 12)
        d.text((tx, y + 26), st["deck"][:95], font=df, fill=GREY)
        tag_chip(d, 1000 - 118, y + 14, st["tag"], font(SANS_B, 10))
        y += rh + 4
    f = font(SANS, 12)
    s = ("MEANWHILE — EU: EUR 1.8bn for Ukraine defence  •  Kyiv mall strike kills 4  •  "
         "Sudan: 19m face hunger  •  Strongest El Nino on record  •  Woolworths data incident  •  "
         "Leaflets over Havana")
    yy = 908
    for ln in wrap(d, s, f, 976):
        d.text((24, yy), ln, font=f, fill=INK)
        yy += 15
    footer(d, 948)
    return img


def main():
    os.makedirs(VAR_DIR, exist_ok=True)
    for name, fn in (("a", variant_a), ("b", variant_b), ("c", variant_c)):
        img = fn()
        p = os.path.join(VAR_DIR, name + ".png")
        img.save(p, optimize=True)
        print(name, p, os.path.getsize(p), "bytes", img.size)
        th = img.resize((300, 300), Image.LANCZOS)
        th.save(os.path.join(VAR_DIR, name + "_thumb.png"), optimize=True)
    print("done")


if __name__ == "__main__":
    main()
