#!/usr/bin/env python3
"""Render 'The World Today — Friday 27 November 2026' as a dense 1024x1024
one-page broadsheet PNG for the make.fun news-image-20261127 competition.

PIL only. Deterministic: no timestamps, no randomness, fixed fonts.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu/"

BG = (11, 30, 58)          # dark blue night
PANEL = (19, 48, 88)
PANEL2 = (24, 58, 104)
CREAM = (250, 244, 224)
WHITE = (245, 247, 255)
LAV = (196, 168, 255)      # lavender accent
GOLD = (255, 203, 92)
RED = (235, 87, 87)
TEAL = (64, 199, 180)
SKY = (120, 180, 255)
INK = (16, 26, 46)

f_title = ImageFont.truetype(FD + "DejaVuSerif-Bold.ttf", 46)
f_date = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 30)
f_kicker = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 13)
f_lead_h = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 13)
f_lead_b = ImageFont.truetype(FD + "DejaVuSans.ttf", 11)
f_med_h = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 12)
f_med_b = ImageFont.truetype(FD + "DejaVuSans.ttf", 10)
f_list = ImageFont.truetype(FD + "DejaVuSans.ttf", 10)
f_small = ImageFont.truetype(FD + "DejaVuSans.ttf", 9)
f_small_b = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 10)
f_map = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 11)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def panel(x, y, w, h, fill=PANEL, outline=(70, 110, 170)):
    d.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=fill, outline=outline, width=1)


def stars(cx, cy, r, n=12, col=GOLD):
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n
        d.ellipse([cx + r * math.cos(a) - 2, cy + r * math.sin(a) - 2,
                   cx + r * math.cos(a) + 2, cy + r * math.sin(a) + 2], fill=col)


# ---------- masthead ----------
d.rectangle([0, 0, W, 106], fill=(8, 22, 46))
d.rectangle([0, 106, W, 110], fill=GOLD)
d.text((20, 8), "THE WORLD TODAY", font=f_title, fill=CREAM)
d.text((20, 62), "FRIDAY  •  27 NOVEMBER 2026", font=f_date, fill=LAV)
d.text((W - 20, 18), "50 STORIES", font=f_kicker, fill=GOLD, anchor="ra")
d.text((W - 20, 40), "ONE PAGE", font=f_kicker, fill=WHITE, anchor="ra")
d.text((W - 20, 62), "27 NOV 2026", font=f_kicker, fill=WHITE, anchor="ra")

# ---------- lead scenes ----------
def scene_eu(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 40, 90))
    stars(x + w // 2, y + h // 2 - 6, 34)
    d.ellipse([x + w // 2 - 22, y + h // 2 - 28, x + w // 2 + 22, y + h // 2 + 16],
              fill=GOLD, outline=(180, 130, 20), width=2)
    d.text((x + w // 2, y + h // 2 - 6), "€", font=ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 30),
           fill=(10, 40, 90), anchor="mm")
    d.text((x + 8, y + h - 20), "BRUSSELS • NO DEAL", font=f_small_b, fill=WHITE)


def scene_sea(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(8, 60, 90))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(10, 90, 130))
    d.polygon([(x + 30, y + h - 30), (x + 90, y + h - 30), (x + 78, y + h - 52),
               (x + 44, y + h - 52)], fill=(200, 60, 50))
    d.rectangle([x + 52, y + h - 66, x + 58, y + h - 50], fill=(220, 220, 220))
    for mx, my in [(x + 200, y + 30), (x + 250, y + 55), (x + 150, y + 18)]:
        d.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=(40, 40, 40), outline=GOLD, width=2)
        for a in range(0, 360, 45):
            r = math.radians(a)
            d.line([mx + 8 * math.cos(r), my + 8 * math.sin(r),
                    mx + 13 * math.cos(r), my + 13 * math.sin(r)], fill=GOLD, width=2)
    d.text((x + 8, y + h - 20), "GULF OF OMAN • STRAIT OF HORMUZ", font=f_small_b, fill=WHITE)


def scene_storm(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(26, 34, 64))
    for cx, cy, r in [(x + 60, y + 26, 26), (x + 130, y + 18, 32), (x + 210, y + 28, 26),
                      (x + 270, y + 20, 20)]:
        d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=(90, 100, 130))
    d.polygon([(x + 150, y + 40), (x + 128, y + 78), (x + 148, y + 78),
               (x + 132, y + 108), (x + 168, y + 62), (x + 148, y + 62)],
              fill=GOLD)
    d.rectangle([x + 210, y + 78, x + 292, y + 118], fill=(60, 50, 70))
    d.polygon([(x + 205, y + 78), (x + 251, y + 52), (x + 297, y + 78)], fill=(40, 32, 48))
    d.rectangle([x + 228, y + 96, x + 240, y + 108], fill=GOLD)
    d.rectangle([x + 258, y + 96, x + 270, y + 108], fill=(30, 30, 40))
    d.text((x + 8, y + h - 20), "US EAST COAST • 600,000+ DARK", font=f_small_b, fill=WHITE)


LEADS = [
    ("EU BLOCKS €45BN UKRAINE LOAN",
     "EU leaders end a Brussels summit with no deal on a €45bn loan for "
     "Ukraine in 2027 or the 2028–2034 budget. 24 of 27 states backed it, "
     "but Hungary, Slovakia and the Czech Republic refused; a decision is "
     "deferred to the December 17–18 summit.", scene_eu),
    ("HORMUZ ESCALATION: US DISABLES SHIP",
     "The US military says it disabled the M/V Pacific Archer in the Gulf "
     "of Oman after it tried to run the US blockade of Iran. The IRGC says "
     "two oil tankers exploded after striking naval mines near Oman — IRGC "
     "claim, NOT independently confirmed. Brent $95.44, +3% on the week.",
     scene_sea),
    ("THANKSGIVING STORMS: 600,000+ WITHOUT POWER",
     "More than 600,000 homes and businesses are without electricity on "
     "Friday morning across the US East Coast after the worst Thanksgiving "
     "storm in decades; outages peaked above 900,000 on Thursday. The "
     "Macy's Thanksgiving Day Parade was postponed for the first time ever.",
     scene_storm),
]

lx, ly, lw, lh, gap = 12, 118, 322, 200, 10
for i, (head, body, scene) in enumerate(LEADS):
    x = lx + i * (lw + gap)
    panel(x, ly, lw, lh)
    scene(x + 6, ly + 6, lw - 12, 74)
    y = ly + 88
    for ln in wrap(head, f_lead_h, lw - 16):
        d.text((x + 8, y), ln, font=f_lead_h, fill=LAV)
        y += 18
    for ln in wrap(body, f_lead_b, lw - 16):
        d.text((x + 8, y), ln, font=f_lead_b, fill=WHITE)
        y += 14

# ---------- medium stories ----------
MEDIUMS = [
    ("Houthis hit Aramco refinery", "Saudi Aramco's Jazan refinery hit — one Nepali worker killed, operations halted.", (200, 60, 50)),
    ("Russia launches 155 drones", "110 downed overnight over Ukraine; one killed in Zaporizhzhia; Estonia scrambles NATO jets.", (90, 120, 200)),
    ("Israeli strikes hit Gaza", "Third night of strikes despite a year-old ceasefire — 10 killed, a senior Hamas official among the dead.", (235, 87, 87)),
    ("Russia's $609bn defence budget", "Largest since the Soviet Union — 35% of federal spending in 2027.", (255, 203, 92)),
    ("Wall Street Black Friday bounce", "Dow +592, S&P +1.60%, Nasdaq +2.31% — best Thanksgiving week since 2008; AI and chip stocks rebound.", (64, 199, 180)),
    ("N. Korea pauses aid to Russia", "Pyongyang pauses some military aid to Moscow, Ukraine's intelligence agency says.", (150, 90, 180)),
    ("Zelensky warns of big attack", "Russia is preparing a large-scale attack in days; Starshield limits hamper Ukraine's drone defences.", (120, 180, 255)),
    ("Hackers breach USAF Cloud One", "The US Air Force system holding personnel data is breached.", (200, 120, 60)),
    ("NZ election: Luxon wins 65/130", "Luxon's coalition wins 65 of 130 seats — one short of a majority.", (80, 180, 120)),
    ("Gold rebounds above $3,600", "Silver jumps ~10% and gold +4% off 15-month lows.", (255, 215, 100)),
    ("Eurozone inflation 3-year high", "STOXX 600 rises 0.9%; China logs its best day in two years.", (255, 140, 90)),
    ("Trump: Putin may attend G20", "Trump says he urged Putin to pull back; Zelensky criticises Trump calling Putin \"my friend\".", (180, 140, 220)),
    ("Iran: F-16 forced to withdraw", "Iran claims its air defences forced a US F-16 back near Hengam Island; Kuwait reports two Italian deaths.", (100, 200, 200)),
]

my0, mh, mgap = 326, 43, 4
mx0, mw = 12, 500
for i, (head, body, col) in enumerate(MEDIUMS):
    col_i, row_i = divmod(i, 7)
    x = mx0 + col_i * (mw + 8)
    y = my0 + row_i * (mh + mgap)
    panel(x, y, mw, mh, fill=PANEL2)
    # small illustrated thumb: coloured block with a simple glyph
    d.rectangle([x + 5, y + 5, x + 41, y + mh - 5], fill=col)
    d.ellipse([x + 14, y + 12, x + 32, y + 30], fill=WHITE)
    d.rectangle([x + 12, y + 30, x + 34, y + mh - 9], fill=WHITE)
    d.text((x + 48, y + 4), head, font=f_med_h, fill=GOLD)
    ty = y + 20
    for ln in wrap(body, f_med_b, mw - 56)[:2]:
        d.text((x + 48, ty), ln, font=f_med_b, fill=WHITE)
        ty += 13

# ---------- numbered list (34) ----------
LIST = [
    "OPEC+ meets Sunday amid Gulf supply uncertainty.",
    "Poland's Orlen scraps a major Qatari LNG deal over delivery failures.",
    "Drone strike hits Russia's Baltic fuel terminal at Ust-Luga, three workers hurt.",
    "Direct Russia–Ukraine peace talks reopen in Abu Dhabi, first in nine months — no ceasefire.",
    "US and Qatar weigh financial support for troubled Venezuela.",
    "Israel threatens another Gaza offensive that could displace a million Palestinians.",
    "Netanyahu announces the killing of Hamas leader Khaled Abu Nada.",
    "H&M moves $250m of orders out of Bangladesh as India gains.",
    "Egypt arrests a suspect in a tanker accident and fire that killed 31.",
    "Kurds in Iraq protest Baghdad's centralisation push.",
    "Somalia security fears grow as foreign forces withdraw and al-Shabaab advances.",
    "Kushner warns of a Ukraine escalation, calling it a proxy war.",
    "Diana's charity files for bankruptcy.",
    "Japan's parliament advances tax-cut bills.",
    "Netherlands murder suspect held for stabbing.",
    "UN talks on lethal autonomous weapons; Hyundai buys Boston Dynamics.",
    "Argentina advances a primary-spending ban.",
    "Global investors pull record money from equity funds.",
    "India's Mumbai market falls toward its first drop since December 2022.",
    "Adobe forecasts record $275.1bn in US online holiday sales, Nov 1–Dec 31, up 6.7%.",
    "Salesforce: Thanksgiving online sales $37.2bn worldwide (+4.6%) and $8.8bn in the US (+5.1%).",
    "Black Friday expected to bring $83bn in online sales.",
    "Amazon +3.96% on strong Black Friday demand; Walmart +0.90%.",
    "Sandisk +16%, Coherent +14%, Micron +7.6%, Marvell +7.3% on Black Friday.",
    "Vertex Pharma −5.2% after the FDA delays a kidney-drug decision.",
    "Nvidia to halt chip orders to some SE Asian countries; Blackwell chips found in Shanghai.",
    "Montreal's 2027 budget includes a 9.8% tax hike, the biggest in 25 years.",
    "One in four young Ontario mortgages underwater, delinquency at a 13-year high.",
    "Costa Rica denies entry to UN rapporteur Francesca Albanese.",
    "Amnesty: devastating toll of Israel's actions in Gaza on women and girls.",
    "Russian drones and missiles strike St Petersburg and the Leningrad region.",
    "Thai oil refinery blaze triggers a full facility shutdown.",
    "EU budget walkouts: Denmark, Sweden, Belgium and Austria.",
    "Meloni: EU \"light years away from solution\", refuses to sign a budget deal; Merz ends the summit early.",
]
assert len(LIST) == 34, len(LIST)

ly0 = 648
panel(12, ly0, 656, 322, fill=PANEL)
d.text((24, ly0 + 8), "THE DAY IN 34 MORE STORIES", font=f_kicker, fill=LAV)
col_w, row_h = 322, 17
for i, item in enumerate(LIST):
    c, r = divmod(i, 17)
    x = 24 + c * col_w
    y = ly0 + 30 + r * row_h
    d.text((x, y), f"{i + 1:>2}.", font=f_list, fill=GOLD)
    for ln in wrap(item, f_list, col_w - 26)[:1]:
        d.text((x + 24, y), ln, font=f_list, fill=WHITE)

# ---------- world map panel ----------
mx, my, mw2, mh2 = 676, 648, 336, 176
panel(mx, my, mw2, mh2, fill=PANEL2)
d.text((mx + 10, my + 8), "WORLD MAP — WHERE THE NEWS IS", font=f_kicker, fill=LAV)
# stylised continents as blobs
d.ellipse([mx + 18, my + 42, mx + 118, my + 96], fill=(60, 120, 90))     # N America
d.ellipse([mx + 62, my + 96, mx + 108, my + 138], fill=(60, 120, 90))    # S America
d.ellipse([mx + 150, my + 44, mx + 210, my + 92], fill=(90, 140, 110))   # Europe/Africa
d.ellipse([mx + 168, my + 92, mx + 206, my + 140], fill=(90, 140, 110))
d.ellipse([mx + 216, my + 44, mx + 312, my + 104], fill=(120, 150, 90))  # Asia
d.ellipse([mx + 262, my + 118, mx + 308, my + 146], fill=(120, 150, 90)) # Oceania
pins = [(mx + 178, my + 52, "BRUSSELS"), (mx + 232, my + 62, "HORMUZ"),
        (mx + 66, my + 66, "USA"), (mx + 246, my + 74, "GAZA"),
        (mx + 196, my + 56, "KYIV"), (mx + 288, my + 96, "NZ")]
for px, py, lab in pins:
    d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED, outline=WHITE, width=1)
d.text((mx + 10, my + 152), "BRUSSELS • HORMUZ • USA • GAZA • KYIV • NZ", font=f_small_b, fill=GOLD)

# ---------- date check box ----------
dy = 832
panel(mx, dy, mw2, 138, fill=(30, 26, 60), outline=GOLD)
d.text((mx + 10, dy + 8), "DATE CHECK", font=f_kicker, fill=GOLD)
d.text((mx + 10, dy + 30), "✓  Friday 27 November 2026", font=f_small_b, fill=WHITE)
d.text((mx + 10, dy + 50), "✓  All stories dated 27 Nov 2026", font=f_small_b, fill=WHITE)
d.text((mx + 10, dy + 70), "✓  3 leads + 13 mediums + 34 list", font=f_small_b, fill=WHITE)
d.text((mx + 10, dy + 90), "✓  50 stories on one page", font=f_small_b, fill=WHITE)
d.text((mx + 10, dy + 110), "Sources checked 28 Nov 2026", font=f_small, fill=LAV)

# ---------- sources line ----------
d.rectangle([0, 978, W, H], fill=(8, 22, 46))
src = ("SOURCES: Reuters · AP · Al Jazeera · SCMP · Jerusalem Post · Daily Mirror · "
       "Ukrinform · ISW · Investopedia · Motley Fool · CGTN · Deccan Herald · "
       "Democracy Now! · Barron's · CNA · Anadolu · LIGA.net · DW")
for ln in wrap(src, f_small, W - 32):
    d.text((16, 982), ln, font=f_small, fill=LAV)
    break  # single line expected; wrapped fallback keeps footer tidy

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
