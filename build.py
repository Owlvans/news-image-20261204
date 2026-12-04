#!/usr/bin/env python3
"""The World in One Day - news-image-20261204 renderer (PIL only).

Friday edition, fresh visual identity: charcoal-black masthead with a
coral accent, teal secondary, warm sand world map. Every story card
carries its own drawn scene or data chart (AI selloff chart, Yoon
courthouse, SoftBank whipsaw chart, ECO tower, gavel, scales, arch,
yen line, jobs calendar), a lead row of three, a WHERE IT HAPPENED map
rendered on its own layer, an ALSO panel (25 stories in all) and a
DATE CHECK footer. Every story is dated Friday 4 December 2026 in
SOURCES.md.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1024, 1024
CHAR = (26, 26, 30)
CHAR2 = (44, 44, 50)
CORAL = (214, 84, 48)
CORAL_D = (178, 58, 32)
TEAL = (16, 104, 104)
TEAL_D = (13, 74, 74)
PAPER = (250, 246, 236)
CARD = (255, 255, 255)
INK = (23, 25, 30)
BODY = (52, 55, 60)
MUTE = (110, 112, 116)
LINE = (206, 200, 186)
RED = (190, 44, 32)
SEA = (228, 222, 200)
LAND = (122, 148, 134)
LAND2 = (104, 132, 120)
SKY = (233, 236, 240)
CHIP = {
    "CONFIRMED": (16, 104, 104),
    "OFFICIAL": (40, 40, 46),
    "CLAIM": (158, 98, 10),
    "TODAY": (196, 60, 36),
}
FONTDIR = "/usr/share/fonts/truetype"


def _pick(cands):
    for c in cands:
        if os.path.exists(c):
            return c
    return None


def serif(sz, bold=False):
    p = _pick([
        f"{FONTDIR}/noto/NotoSerif-Bold.ttf" if bold else f"{FONTDIR}/noto/NotoSerif-Regular.ttf",
        f"{FONTDIR}/dejavu/DejaVuSerif-Bold.ttf" if bold else f"{FONTDIR}/dejavu/DejaVuSerif.ttf",
    ])
    return ImageFont.truetype(p, sz) if p else ImageFont.load_default()


def sans(sz, bold=False, italic=False):
    if italic:
        p = _pick([f"{FONTDIR}/noto/NotoSans-Italic.ttf",
                   f"{FONTDIR}/dejavu/DejaVuSans-Oblique.ttf",
                   f"{FONTDIR}/dejavu/DejaVuSans.ttf"])
    else:
        p = _pick([
            f"{FONTDIR}/noto/NotoSans-Bold.ttf" if bold else f"{FONTDIR}/noto/NotoSans-Regular.ttf",
            f"{FONTDIR}/dejavu/DejaVuSans-Bold.ttf" if bold else f"{FONTDIR}/dejavu/DejaVuSans.ttf",
        ])
    return ImageFont.truetype(p, sz) if p else ImageFont.load_default()


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")
WARN = []


def wrap(txt, fnt, width):
    words, lines, cur = txt.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit1(txt, fnt, width, label):
    if d.textlength(txt, font=fnt) > width:
        WARN.append(f"OVERFLOW {label}: {txt[:60]}")
    return txt


# ---------------- scenes ----------------
def scene(kind, w_, h_):
    s = Image.new("RGB", (w_, h_), SKY)
    g = ImageDraw.Draw(s, "RGBA")
    cx, cy = w_ / 2, h_ / 2
    if kind == "ai":
        for i, rh in enumerate([0.62, 0.8, 0.5]):
            x = 14 + i * 30
            g.rectangle([x, h_ - 6 - h_ * rh, x + 20, h_ - 6], fill=(52, 60, 76))
            for ly in range(int(h_ - 2 - h_ * rh), h_ - 10, 7):
                g.rectangle([x + 3, ly, x + 8, ly + 3], fill=(240, 200, 90))
        pts = [(w_ * 0.42, 8), (w_ * 0.58, 12), (w_ * 0.7, h_ * 0.42),
               (w_ * 0.82, h_ * 0.38), (w_ - 12, h_ - 10)]
        g.line(pts, fill=RED, width=3)
        g.polygon([(w_ - 12, h_ - 10), (w_ - 22, h_ - 12), (w_ - 13, h_ - 20)], fill=RED)
        g.text((w_ * 0.42, h_ - 13), "AI TRADE REVERSES", font=sans(7, True), fill=RED)
    elif kind == "court23":
        g.polygon([(cx - 52, cy - 12), (cx + 52, cy - 12), (cx, cy - 24)], fill=CHAR2)
        g.rectangle([cx - 52, cy - 10, cx + 52, cy - 6], fill=CHAR2)
        for i in range(5):
            x = cx - 46 + i * 23
            g.rectangle([x, cy - 4, x + 8, cy + 12], fill=(120, 128, 145))
        g.rectangle([cx - 54, cy + 12, cx + 54, cy + 16], fill=CHAR2)
        g.text((cx + 66, cy - 4), "23", font=serif(26, True), fill=CORAL_D, anchor="lm")
        g.text((cx + 66, cy + 14), "YEARS", font=sans(8, True), fill=BODY, anchor="lm")
    elif kind == "whipsaw":
        base = h_ - 10
        g.line([10, base, w_ - 8, base], fill=(150, 150, 150), width=1)
        pts = [(12, base - 6), (w_ * 0.3, 6), (w_ * 0.44, 8), (w_ * 0.6, base - 16),
               (w_ * 0.78, base - 12), (w_ - 14, base - 20)]
        g.line(pts[:3], fill=(14, 130, 90), width=3)
        g.line(pts[2:], fill=RED, width=3)
        g.text((w_ * 0.22, 2), "+15%", font=sans(9, True), fill=(14, 130, 90))
        g.text((w_ - 62, base - 32), "-10.3%", font=sans(9, True), fill=RED)
    elif kind == "btc":
        g.ellipse([16, cy - 15, 46, cy + 15], outline=(230, 160, 40), width=3)
        g.text((31, cy - 1), "B", font=sans(15, True), fill=(200, 130, 20), anchor="mm")
        pts = [(58, 8), (w_ * 0.55, h_ * 0.3), (w_ * 0.68, h_ * 0.28),
               (w_ * 0.8, h_ * 0.6), (w_ - 10, h_ - 8)]
        g.line(pts, fill=RED, width=3)
        g.text((58, h_ - 13), "$51,835 - TWO-YEAR LOW", font=sans(8, True), fill=RED)
    elif kind == "kospi":
        for i, fh in enumerate([0.85, 0.6, 0.35]):
            x = cx - 40 + i * 30
            g.rectangle([x, h_ - 8 - (h_ - 16) * fh, x + 20, h_ - 8], fill=RED)
        g.line([(cx - 46, 6), (cx + 52, h_ - 14)], fill=CHAR2, width=2)
    elif kind == "eco":
        g.polygon([(cx - 6, h_ - 6), (cx - 2, 8), (cx + 2, 8), (cx + 6, h_ - 6)], fill=(150, 130, 90))
        g.arc([cx - 16, h_ - 22, cx + 16, h_ + 4], 180, 360, fill=(150, 130, 90), width=3)
        for i, col in enumerate([(30, 130, 76), (210, 45, 40), (40, 80, 160), (240, 200, 60)]):
            x = 12 + i * 16
            g.rectangle([x, 8, x + 11, 15], fill=col)
            x2 = w_ - 12 - (4 - i) * 16
            g.rectangle([x2, 8, x2 + 11, 15], fill=col)
    elif kind == "gavel":
        g.rectangle([cx - 26, cy - 12, cx + 2, cy - 4], fill=(150, 100, 50))
        g.rectangle([cx - 30, cy - 14, cx + 6, cy - 10], fill=(120, 78, 38))
        g.rectangle([cx - 30, cy - 6, cx + 6, cy - 2], fill=(120, 78, 38))
        g.line([cx, cy - 6, cx + 24, cy + 10], fill=(120, 78, 38), width=5)
        g.rectangle([cx - 28, cy + 12, cx + 28, cy + 15], fill=CHAR2)
    elif kind == "scales":
        g.line([cx, 6, cx, h_ - 8], fill=CHAR2, width=3)
        g.line([cx - 24, 10, cx + 24, 10], fill=CHAR2, width=3)
        for sx in (cx - 24, cx + 24):
            g.line([sx, 10, sx - 7, 22], fill=CHAR2, width=1)
            g.line([sx, 10, sx + 7, 22], fill=CHAR2, width=1)
            g.arc([sx - 9, 20, sx + 9, 30], 0, 180, fill=CORAL_D, width=3)
        g.ellipse([cx - 3, 3, cx + 3, 9], fill=CORAL_D)
    elif kind == "f1":
        g.arc([8, 2, w_ - 8, h_ + 16], 200, 330, fill=(150, 150, 150), width=5)
        g.rounded_rectangle([cx - 30, cy - 2, cx + 26, cy + 8], radius=5, fill=CORAL_D)
        g.polygon([(cx + 20, cy - 2), (cx + 34, cy - 10), (cx + 36, cy - 2)], fill=CHAR2)
        g.rectangle([cx - 36, cy - 8, cx - 28, cy + 2], fill=CHAR2)
        g.ellipse([cx - 24, cy + 4, cx - 10, cy + 16], fill=CHAR)
        g.ellipse([cx + 12, cy + 4, cx + 26, cy + 16], fill=CHAR)
        g.text((10, 4), "TITLE DECIDER", font=sans(8, True), fill=CORAL_D)
    elif kind == "golf":
        g.rectangle([0, h_ - 10, w_, h_], fill=(96, 150, 90))
        g.line([cx + 18, 8, cx + 18, h_ - 12], fill=CHAR2, width=2)
        g.polygon([(cx + 18, 8), (cx + 34, 12), (cx + 18, 16)], fill=CORAL)
        g.ellipse([cx + 12, h_ - 13, cx + 24, h_ - 7], fill=(40, 40, 40))
        g.ellipse([cx - 26, h_ - 12, cx - 20, h_ - 6], fill=(255, 255, 255))
        g.text((10, 6), "8-UNDER 134", font=sans(9, True), fill=(14, 110, 70))
    elif kind == "yen":
        g.text((14, cy), "¥", font=serif(24, True), fill=CHAR2, anchor="lm")
        g.line([44, cy - 8, w_ - 10, cy - 8], fill=(170, 170, 170), width=1)
        pts = [(44, cy + 8), (w_ * 0.45, cy + 2), (w_ * 0.6, cy + 9), (w_ * 0.75, cy), (w_ - 12, cy + 6)]
        g.line(pts, fill=CORAL_D, width=3)
        g.text((w_ - 10, 4), "160 / $", font=sans(9, True), fill=CORAL_D, anchor="ra")
    elif kind == "jobs":
        g.rectangle([cx - 22, 6, cx + 22, h_ - 6], fill=(255, 255, 255), outline=CHAR2, width=2)
        g.rectangle([cx - 22, 6, cx + 22, 15], fill=CORAL)
        g.text((cx, 19), "JOBS", font=sans(10, True), fill=INK, anchor="ma")
        g.text((cx, 30), "TODAY", font=sans(7, True), fill=MUTE, anchor="ma")
    elif kind == "europe":
        for bx, bw, bh in [(8, 18, 16), (30, 14, 24), (48, 20, 13), (72, 15, 20)]:
            g.rectangle([bx, h_ - 8 - bh, bx + bw, h_ - 8], fill=(52, 60, 76))
        g.line([(w_ * 0.55, 8), (w_ - 12, h_ - 14)], fill=RED, width=3)
        g.polygon([(w_ - 12, h_ - 14), (w_ - 22, h_ - 15), (w_ - 13, h_ - 23)], fill=RED)
    return s


# ---------------- masthead ----------------
d.rectangle([0, 0, W, 86], fill=CHAR)
d.rectangle([0, 86, W, 89], fill=CORAL)
d.text((14, 7), "THE WORLD IN ONE DAY", font=sans(11, True), fill=(240, 190, 160))
r = "ONE IMAGE  ·  25 STORIES  ·  EVERY STORY DATED TO THE DAY"
d.text((W - 14, 7), r, font=sans(9, True), fill=(178, 178, 184), anchor="ra")
d.text((12, 24), "FRIDAY 4 DECEMBER 2026", font=serif(43, True), fill=(252, 249, 240))
kick = ("OpenAI miss sinks AI stocks  ·  Yoon sentence cut to 23 years  ·  "
        "SoftBank whipsaws  ·  Bitcoin at a two-year low")
d.text((14, 70), fit1(kick, sans(11, True), W - 28, "kicker"),
       font=sans(11, True), fill=(240, 190, 160))

# ---------------- FRIDAY IN NUMBERS ----------------
STATS = [
    ("-2%", "NASDAQ FUTURES FRIDAY"),
    ("23 YRS", "YOON'S CUT SENTENCE"),
    ("$51,835", "BITCOIN, TWO-YEAR LOW"),
    ("160", "YEN PER DOLLAR"),
    ("LIFE", "CHOI KILLERS JAILED FOR LIFE"),
    ("9:30 ET", "BOLTON SENTENCING TODAY"),
]
sy, sh = 89, 39
d.rectangle([0, sy, W, sy + sh], fill=(240, 234, 220))
d.line([0, sy + sh, W, sy + sh], fill=LINE, width=1)
d.rectangle([0, sy, 128, sy + sh], fill=CHAR)
d.text((64, sy + 8), "FRIDAY", font=sans(10, True), fill=(252, 249, 240), anchor="ma")
d.text((64, sy + 22), "IN NUMBERS", font=sans(10, True), fill=(240, 190, 160), anchor="ma")
sw = (W - 128) / len(STATS)
for i, (v, lab) in enumerate(STATS):
    x = 128 + i * sw
    if i:
        d.line([x, sy + 6, x, sy + sh - 6], fill=LINE, width=1)
    d.text((x + sw / 2, sy + 3), v, font=serif(17, True), fill=CHAR, anchor="ma")
    d.text((x + sw / 2, sy + 25), fit1(lab, sans(7, True), sw - 8, f"stat{i}"),
           font=sans(7, True), fill=MUTE, anchor="ma")

# ---------------- cards ----------------
def chip(x_right, y, label):
    f = sans(7, True)
    tw = d.textlength(label, font=f) + 10
    d.rounded_rectangle([x_right - tw, y, x_right, y + 12], radius=3, fill=CHIP[label])
    d.text((x_right - tw / 2, y + 1), label, font=f, fill=(255, 255, 255), anchor="ma")


def card(x, y, w_, h_, num, tag, head, deck, why, src, status, kind, big=False):
    d.rounded_rectangle([x, y, x + w_, y + h_], radius=6, fill=CARD, outline=LINE, width=1)
    d.rounded_rectangle([x, y, x + w_, y + 17], radius=6, fill=CHAR2)
    d.rectangle([x, y + 10, x + w_, y + 17], fill=CHAR2)
    d.ellipse([x + 4, y + 2, x + 16, y + 14], fill=CORAL)
    d.text((x + 10, y + 3), str(num), font=sans(8, True), fill=(255, 255, 255), anchor="ma")
    d.text((x + 21, y + 4), fit1(tag, sans(8, True), w_ - 90, f"tag{num}"),
           font=sans(8, True), fill=(255, 255, 255))
    chip(x + w_ - 5, y + 2, status)
    sch = 54 if big else 36
    img.paste(scene(kind, w_ - 2, sch), (x + 1, y + 18))
    yy = y + 20 + sch
    hf = serif(14, True) if big else sans(11, True)
    hlh = 17 if big else 13
    for ln in wrap(head, hf, w_ - 14):
        d.text((x + 7, yy), ln, font=hf, fill=INK)
        yy += hlh
    yy += 2
    bf = sans(10) if big else sans(8)
    blh = 14 if big else 10.5
    for ln in wrap(deck, bf, w_ - 14):
        d.text((x + 7, yy), ln, font=bf, fill=BODY)
        yy += blh
    yy += 2
    wf = sans(8, True, italic=True)
    wl = wrap(why, wf, w_ - 14)
    if not big and len(wl) > 1:
        WARN.append(f"WHY>1 line card {num}")
    for ln in wl:
        d.text((x + 7, yy), ln, font=wf, fill=TEAL_D)
        yy += 10.5
    d.text((x + 7, y + h_ - 12), src, font=sans(7, True), fill=MUTE)
    if yy > y + h_ - 14:
        WARN.append(f"CARD {num} vertical overflow: yy={yy:.0f} limit={y + h_ - 14}")


TOP = 136
LW, LH = 328, 206
card(12, TOP, LW, LH, 1, "WORLD · MARKETS — AI TRADE",
     "OpenAI revenue miss jolts the AI trade; futures sink",
     "A WSJ report that OpenAI is falling behind its fourth-quarter "
     "revenue targets reversed Friday's Asian session: Nasdaq futures "
     "fell nearly 2%, and AI bellwethers Taiwan and South Korea slumped "
     "sharply.",
     "WHY IT MATTERS: One revenue report now moves the whole AI market.",
     "REUTERS — FRI 4 DEC", "CONFIRMED", "ai", big=True)
card(348, TOP, LW, LH, 2, "ASIA · COURTS — SEOUL",
     "Yoon's jail sentence cut to 23 years in drone case",
     "A Seoul appeals court on Friday cut ex-President Yoon Suk Yeol's "
     "prison term to 23 years for ordering drones over North Korea to "
     "build a pretext for his failed December 2024 martial-law bid.",
     "WHY IT MATTERS: The martial-law saga still defines Korean politics.",
     "REUTERS · YONHAP — FRI 4 DEC", "OFFICIAL", "court23", big=True)
card(684, TOP, LW, LH, 3, "ASIA · MARKETS — TOKYO",
     "SoftBank's wild day: +15%, then a 10.3% slide",
     "AI barometer SoftBank vaulted 15% in Tokyo, then reversed and slid "
     "as much as 10.3% — its sharpest one-day whipsaw since March 2000 — "
     "as the OpenAI report hit the AI trade.",
     "WHY IT MATTERS: SoftBank is the market's AI mood ring.",
     "REUTERS — FRI 4 DEC", "CONFIRMED", "whipsaw", big=True)

SMALL = [
    (4, "WORLD · CRYPTO", "Bitcoin sinks to $51,835, a two-year low",
     "Down 3.5% on Friday, extending an overnight 9% plunge as "
     "AI-encryption fears hit crypto.",
     "WHY: Crypto is trading as pure tech risk.", "REUTERS — 4 DEC", "CONFIRMED", "btc"),
    (5, "ASIA · MARKETS", "Asian chip bellwethers slump sharply",
     "Taiwan and South Korea's Kospi slid sharply in Friday's session as "
     "AI stocks reversed course.",
     "WHY: Asia's chip giants carry the AI trade.", "REUTERS — 4 DEC", "CONFIRMED", "kospi"),
    (6, "ASIA · TEHRAN", "Tehran hosts ECO summit; Sharif attends",
     "Pakistan's PM Sharif joins the 18th ECO summit in Tehran and meets "
     "President Pezeshkian.",
     "WHY: Trade talks amid US-Iran tension.", "ARAB NEWS — 4 DEC", "TODAY", "eco"),
    (7, "US · COURTS", "Bolton faces sentencing in Maryland today",
     "Ex-NSA chief John Bolton, who pled guilty over classified files, "
     "is sentenced at 9:30am ET; prosecutors seek 5 years.",
     "WHY: A Trump-era insider faces prison.", "COURT DOCKET — 4 DEC", "TODAY", "gavel"),
    (8, "ASIA · HONG KONG", "Abby Choi killers guilty, jailed for life",
     "A Hong Kong jury convicted Choi's ex-husband, his father and his "
     "brother of her murder; all three got life.",
     "WHY: Verdict ends a case that gripped HK.", "REUTERS · AP — 4 DEC", "OFFICIAL", "scales"),
    (9, "SPORT · ABU DHABI", "F1 title decider opens in Abu Dhabi",
     "The 2026 season finale weekend begins today with Friday practice; "
     "the championship is settled Sunday.",
     "WHY: A whole season rides on one Sunday.", "F1 — 4 DEC", "TODAY", "f1"),
    (10, "SPORT · MELBOURNE", "Niemann takes 36-hole lead at Australian Open",
     "Joaquin Niemann shot 3-under 68 at Kingston Heath for 8-under 134, "
     "leading by two as McIlroy began round two.",
     "WHY: The winner earns a Masters invitation.", "AP — 4 DEC", "CONFIRMED", "golf"),
    (11, "ASIA · CURRENCIES", "Yen straddles 160; intervention fears simmer",
     "Rate-hike bets push the dollar up; the yen hovers at 160 per "
     "dollar, an uncomfortable level.",
     "WHY: Tokyo may step into FX markets.", "REUTERS — 4 DEC", "CONFIRMED", "yen"),
    (12, "US · ECONOMY", "US jobs day: payrolls could steer the Fed",
     "November payrolls land later today; a December Fed rate hike is "
     "already priced in by markets.",
     "WHY: One print could reset 2027 rate bets.", "REUTERS — 4 DEC", "TODAY", "jobs"),
    (13, "EUROPE · MARKETS", "European stocks braced for a dour open",
     "Europe was set to open lower after Asia's AI-led slide and the "
     "weak tone in US futures.",
     "WHY: The selloff goes global by the open.", "REUTERS — 4 DEC", "CONFIRMED", "europe"),
]
gy = TOP + LH + 8
gw, gh = 193, 168
for i, s in enumerate(SMALL):
    r, c = divmod(i, 5)
    card(12 + c * (gw + 8), gy + r * (gh + 8), gw, gh, *s)

# ---------------- bottom zone: map + ALSO ----------------
ZY = gy + 2 * gh + 24
ZH = 950 - ZY - 8
MAPW = 352
d.rounded_rectangle([12, ZY, 12 + MAPW, ZY + ZH], radius=6, fill=CARD, outline=LINE, width=1)
d.rounded_rectangle([12, ZY, 12 + MAPW, ZY + 17], radius=6, fill=CHAR2)
d.rectangle([12, ZY + 10, 12 + MAPW, ZY + 17], fill=CHAR2)
d.text((20, ZY + 4), "WHERE IT HAPPENED", font=sans(8, True), fill=(255, 255, 255))
d.text((12 + MAPW - 8, ZY + 4), "PINS = STORY NUMBERS", font=sans(7, True),
       fill=(178, 178, 184), anchor="ra")
MX, MY, MW, MH = 18, ZY + 22, MAPW - 12, ZH - 28
layer = Image.new("RGB", (MW, MH), SEA)
ld = ImageDraw.Draw(layer, "RGBA")
for gx in range(0, MW, 42):
    ld.line([gx, 0, gx, MH], fill=(205, 198, 172), width=1)
for gy_ in range(0, MH, 36):
    ld.line([0, gy_, MW, gy_], fill=(205, 198, 172), width=1)


def pt(lon, lat):
    return ((lon + 180) / 360 * MW, (84 - lat) / 142 * MH)


def poly(coords, fill=LAND):
    ld.polygon([pt(a, b) for a, b in coords], fill=fill, outline=(84, 108, 96))


poly([(-165, 68), (-145, 70), (-128, 70), (-115, 68), (-100, 73), (-90, 73), (-82, 68), (-80, 62), (-88, 56), (-84, 52), (-79, 46), (-70, 45), (-68, 40), (-74, 34), (-78, 28), (-81, 22), (-86, 19), (-90, 15), (-96, 16), (-104, 21), (-110, 24), (-114, 29), (-120, 34), (-123, 42), (-126, 49), (-133, 57), (-150, 60), (-162, 62)])
poly([(-46, 61), (-42, 66), (-32, 68), (-22, 70), (-19, 76), (-28, 80), (-45, 78), (-55, 72), (-56, 65)])
poly([(-79, 9), (-72, 12), (-64, 10), (-55, 6), (-50, 0), (-44, -3), (-38, -7), (-40, -14), (-48, -20), (-54, -26), (-58, -32), (-62, -39), (-65, -45), (-68, -52), (-73, -54), (-74, -46), (-73, -34), (-71, -24), (-70, -18), (-75, -14), (-79, -8), (-80, -3), (-79, 3)])
poly([(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-5, 48), (0, 49), (3, 51), (7, 54), (8, 57), (11, 57), (18, 56), (19, 54), (24, 58), (22, 61), (25, 66), (31, 70), (40, 68), (33, 66), (28, 62), (30, 58), (28, 52), (24, 48), (20, 45), (19, 42), (23, 38), (22, 37), (16, 38), (12, 38), (10, 44), (6, 43), (3, 42), (0, 39), (-2, 37)], fill=LAND2)
poly([(-6, 35), (0, 36), (10, 34), (11, 34), (20, 32), (30, 31), (32, 31), (35, 28), (38, 22), (43, 12), (48, 11), (51, 12), (44, 8), (42, 2), (40, -6), (39, -14), (36, -20), (33, -26), (30, -30), (26, -34), (19, -35), (17, -30), (15, -24), (13, -16), (13, -10), (9, -2), (9, 4), (-3, 5), (-8, 5), (-13, 8), (-17, 15), (-16, 21), (-13, 28), (-9, 31)])
poly([(35, 36), (36, 32), (39, 29), (43, 20), (44, 13), (48, 14), (55, 17), (58, 21), (56, 24), (51, 25), (50, 29), (54, 27), (57, 27), (62, 25), (66, 25), (72, 20), (76, 9), (80, 13), (84, 19), (88, 22), (92, 21), (95, 17), (98, 10), (100, 7), (103, 2), (104, 9), (107, 12), (109, 19), (113, 22), (118, 26), (121, 31), (122, 37), (126, 41), (128, 43), (132, 44), (137, 46), (141, 50), (142, 54), (150, 59), (156, 52), (162, 60), (170, 66), (178, 67), (170, 70), (150, 72), (130, 73), (110, 74), (90, 75), (70, 72), (55, 69), (45, 68), (40, 64), (35, 55), (32, 48), (30, 46), (28, 41), (30, 38)], fill=LAND2)
poly([(99, 3), (106, 0), (112, -2), (118, -3), (124, -1), (130, -2), (136, -3), (142, -4), (147, -6), (141, -8), (133, -6), (125, -5), (116, -5), (108, -4), (101, 0)])
poly([(113, -22), (114, -31), (117, -35), (124, -33), (130, -32), (136, -35), (139, -37), (144, -38), (148, -38), (150, -37), (153, -31), (153, -25), (150, -20), (146, -17), (143, -12), (142, -11), (137, -13), (136, -15), (133, -12), (130, -13), (126, -14), (122, -17), (117, -20)], fill=LAND2)

PINS = {
    1: (-122, 37), 4: (-74, 41), 7: (-77, 39), 12: (-77, 39),
    13: (8, 50), 2: (127, 37), 5: (127, 37),
    3: (139, 35), 11: (139, 35), 8: (114, 22), 6: (51, 35), 9: (54, 24),
    10: (145, -37),
}
PIN_OFF = {1: (-4, -6), 4: (10, -8), 7: (-11, 7), 12: (12, 9),
           13: (6, -8), 2: (-11, -4), 5: (11, 6), 10: (0, 0),
           3: (-10, -6), 11: (11, 7), 8: (0, 4), 6: (0, 0)}
for n, (lon, lat) in PINS.items():
    x, y = pt(lon, lat)
    ox, oy = PIN_OFF.get(n, (0, 0))
    x, y = x + ox, y + oy
    ld.ellipse([x - 8, y - 8, x + 8, y + 8], fill=CORAL_D, outline=(255, 255, 255), width=2)
    ld.text((x, y - 1), str(n), font=sans(9, True), fill=(255, 255, 255), anchor="mm")
img.paste(layer, (MX, MY))

# ALSO panel
AX = 12 + MAPW + 8
AW = W - 12 - AX
d.rounded_rectangle([AX, ZY, AX + AW, ZY + ZH], radius=6, fill=CHAR, outline=CHAR)
d.text((AX + 10, ZY + 7), "ALSO ON FRIDAY 4 DECEMBER", font=sans(12, True), fill=(240, 190, 160))
d.text((AX + AW - 10, ZY + 9), "12 MORE — 25 IN ALL", font=sans(9, True),
       fill=(178, 178, 184), anchor="ra")
ALSO = [
    "UN still deadlocked on next secretary-general; Dec 31 nears — AP",
    "Australian Open winner earns a Masters invitation — AP",
    "Red Wings match Kraken's $19m offer sheet for Edvinsson — Reuters",
    "Euro zone PMI + retail sales data land on Friday — Reuters",
    "NBA Cup quarter-finals tip off across Dec 4-5 — NBA",
    "Fed meets Dec 8-9; a December hike is priced in — Reuters",
    "OpenAI ~20% below internal Q4 outlook; $50bn run-rate — WSJ",
    "RBI surprises with a 50bp rate hike to 6% — reports",
    "Dollar heads for a sixth straight weekly gain — Reuters",
    "Scott 3-over, in danger of missing the Australian Open cut — AP",
    "Kyiv mourns mall victims; Zelenskyy presses for air defence — reports",
    "Spot gold -1.1% to $3,689; silver -3% before payrolls — Reuters",
]
colw = (AW - 20 - 14) / 2
for i, t in enumerate(ALSO):
    c, r = divmod(i, 6)
    x = AX + 10 + c * (colw + 14)
    y = ZY + 32 + r * 18
    d.text((x, y), "▸", font=sans(8, True), fill=CORAL)
    d.text((x + 11, y), fit1(t, sans(8), colw - 12, f"also{i}"),
           font=sans(8), fill=(238, 240, 244))
ay = ZY + ZH - 58
d.line([AX + 10, ay - 6, AX + AW - 10, ay - 6], fill=(70, 70, 78), width=1)
d.text((AX + 10, ay), "STILL TO COME TODAY", font=sans(9, True), fill=CORAL)
agenda = ("US payrolls 8:30am ET  ·  Bolton sentencing 9:30am ET  ·  ECO summit day 2 in "
          "Tehran  ·  Abu Dhabi GP first practice")
yy = ay + 14
for ln in wrap(agenda, sans(8), AW - 20):
    d.text((AX + 10, yy), ln, font=sans(8), fill=(200, 202, 208))
    yy += 11
qy = ZY + ZH - 20
d.line([AX + 10, qy - 5, AX + AW - 10, qy - 5], fill=(70, 70, 78), width=1)
q = "THE MOOD: Investors are 'quick to sell' on any hint the AI boom is losing steam — Reuters"
d.text((AX + 10, qy), fit1(q, sans(9, True, italic=True), AW - 20, "quote"),
       font=sans(9, True, italic=True), fill=(240, 190, 160))

# ---------------- DATE CHECK footer ----------------
FY = 950
d.rectangle([0, FY, W, H], fill=(240, 234, 220))
d.line([0, FY, W, FY], fill=CORAL, width=2)
d.text((14, FY + 5), "DATE CHECK — LEFT OUT, BECAUSE THE EVENT WAS NOT ON 4 DECEMBER:",
       font=sans(9, True), fill=CHAR)
excl = ("US officials met AI-accord signers — meeting was Thu 3 Dec, reported 4 Dec  ·  Huang's Senate "
        "testimony — 3 Dec  ·  Kyiv mall strike — 3 Dec  ·  Hormuz mine claim — 3 Dec  ·  Paris 'human zoo' "
        "ceremony — Thu 3 Dec (flight home 4 Dec)  ·  Moscow's journalist-release demand — Thu 3 Dec "
        "(arrest 2 Dec)  ·  Nepal dead declared — announced 2 Dec, floods in August")
yy = FY + 20
for ln in wrap(excl, sans(8), W - 28):
    d.text((14, yy), ln, font=sans(8), fill=BODY)
    yy += 11
leg = ("CHIPS:  CONFIRMED = two or more outlets / on the record   ·   OFFICIAL = government, court or UN record"
       "   ·   CLAIM = one side's account, unverified   ·   TODAY = scheduled for 4 Dec")
d.text((14, FY + 56), fit1(leg, sans(8, True), W - 28, "legend"),
       font=sans(8, True), fill=CHAR)

for w_ in WARN:
    print("WARN:", w_)
img.save("entry.png", optimize=True)
print("saved", os.path.getsize("entry.png"), "warnings:", len(WARN))
