#!/usr/bin/env python3
"""Render entry.png: Saturday 5 December 2026 world news, one page."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
INK = (16, 22, 34); CREAM = (246, 238, 219); PAPER = (255, 252, 244)
RED = (178, 32, 40); GOLD = (232, 184, 75); TEAL = (18, 92, 102)
NAVY = (24, 48, 84); GREY = (92, 88, 80); GREEN = (34, 120, 70)
AMBER = (176, 106, 18); SKY = (150, 196, 222); SAND = (238, 214, 160)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SERIF = lambda s: F("DejaVuSerif-Bold.ttf", s)
SANSB = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def pill(x, y, s, color):
    w = d.textlength(s, font=SANSB(10)) + 12
    d.rounded_rectangle([x, y, x + w, y + 16], 8, fill=color)
    text(x + w / 2, y + 8, s, SANSB(10), (255, 255, 255), "mm")
    return w

def num_badge(x, y, n, color=RED):
    d.ellipse([x, y, x + 26, y + 26], fill=color, outline=(255, 255, 255), width=2)
    text(x + 13, y + 13, str(n), SANSB(13), (255, 255, 255), "mm")

# ---------- scenes (flat, drawn) ----------
def scene(kind, x, y, w, h):
    sky = {"night": (26, 34, 58), "dawn": (246, 196, 130), "day": SKY,
           "fire": (70, 34, 30), "sea": (120, 190, 214), "hall": (226, 216, 192)}
    bg = sky.get(kind[1], SKY)
    d.rectangle([x, y, x + w, y + h], fill=bg)
    cx, cy = x + w // 2, y + h // 2
    k = kind[0]
    if k == "blast":
        s = min(1.0, h / 110)
        for r, c in [(46 * s, (240, 120, 40)), (34 * s, (248, 176, 60)), (22 * s, (252, 224, 130))]:
            pts = []
            for i in range(16):
                a = i * math.pi / 8; rr = r if i % 2 == 0 else r * 0.55
                pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.8))
            d.polygon(pts, fill=c)
        for dx in (-70, -40, 45, 75):
            d.rectangle([cx + dx, y + h - 34, cx + dx + 22, y + h], fill=(30, 30, 40))
            for wy in range(3):
                d.rectangle([cx + dx + 4, y + h - 28 + wy * 9, cx + dx + 9, y + h - 24 + wy * 9], fill=GOLD)
    elif k == "ballot":
        d.rectangle([x, y + h - 18, x + w, y + h], fill=(120, 90, 50))
        d.rectangle([cx - 52, cy - 6, cx + 52, cy + 40], fill=PAPER, outline=INK, width=2)
        d.rectangle([cx - 30, cy - 12, cx + 30, cy - 4], fill=INK)
        for i, c in enumerate([RED, GREEN, NAVY, GOLD, TEAL]):
            d.ellipse([cx - 44 + i * 20, cy + 12, cx - 30 + i * 20, cy + 26], fill=c)
        d.line([cx + 8, y + 8, cx + 8, cy - 14], fill=INK, width=3)
        d.ellipse([cx - 2, y + 2, cx + 18, y + 22], fill=RED, outline=INK)
    elif k == "jet":
        d.rectangle([x, y + h - 16, x + w, y + h], fill=(40, 110, 160))
        for i in range(6):
            d.arc([x + 8 + i * (w // 6), y + h - 22, x + 34 + i * (w // 6), y + h - 6], 180, 360, fill=(255, 255, 255), width=2)
        d.polygon([(cx - 70, cy + 6), (cx + 40, cy - 14), (cx + 78, cy - 2), (cx + 30, cy + 12), (cx - 40, cy + 16)], fill=(210, 216, 224), outline=INK)
        d.polygon([(cx - 6, cy - 4), (cx - 34, cy + 26), (cx + 8, cy + 12)], fill=(150, 160, 175), outline=INK)
        d.polygon([(cx - 58, cy + 2), (cx - 82, cy - 22), (cx - 44, cy - 6)], fill=RED)
        d.ellipse([cx + 34, cy - 12, cx + 56, cy - 2], fill=NAVY)
        d.line([cx - 20, cy - 34, cx - 34, cy - 8], fill=(255, 255, 255), width=2)
        d.arc([cx - 44, cy - 52, cx - 8, cy - 28], 180, 360, fill=(255, 255, 255), width=3)
    elif k == "tunnel":
        d.rectangle([x, y, x + w, y + h], fill=(88, 78, 70))
        tw = min(78, w // 3); th = h - 6
        d.pieslice([cx - tw, y + h - th, cx + tw, y + h + th // 2], 180, 360, fill=(20, 16, 14))
        d.rectangle([cx - tw, cy + 4, cx + tw, y + h], fill=(20, 16, 14))
        for r, c in [(min(24, h // 3), (240, 110, 36)), (min(15, h // 4), (248, 176, 60))]:
            d.ellipse([cx - r, y + h - 8 - r, cx + r, y + h - 8 + r], fill=c)
    elif k == "mine":
        pts = [(x, y + h), (x + w * 0.3, y + 14), (x + w * 0.55, y + h * 0.45), (x + w * 0.78, y + 20), (x + w, y + h)]
        d.polygon(pts, fill=(150, 118, 86))
        d.polygon([(x + w * 0.3, y + 14), (x + w * 0.38, y + 34), (x + w * 0.24, y + 34)], fill=(255, 255, 255))
        d.rectangle([cx - 26, y + h - 34, cx + 26, y + h], fill=(40, 32, 26))
        d.arc([cx - 26, y + h - 58, cx + 26, y + h - 10], 180, 360, fill=(40, 32, 26))
        d.line([cx, y + h - 58, cx, y + h - 30], fill=GOLD, width=3)
    elif k == "missile":
        for i in range(24):
            d.ellipse([x + (i * 37) % w, y + (i * 23) % (h // 2), x + (i * 37) % w + 3, y + (i * 23) % (h // 2) + 3], fill=(255, 255, 255))
        d.line([x + 16, y + h - 8, cx + 30, cy - 26], fill=(200, 200, 210), width=3)
        d.polygon([(cx + 30, cy - 40), (cx + 52, cy - 18), (cx + 22, cy - 14)], fill=(230, 230, 236), outline=INK)
        for r, c in [(26, (240, 130, 44)), (16, (252, 210, 110))]:
            d.ellipse([cx + 36 - r, cy - 26 - r, cx + 36 + r, cy - 26 + r], fill=c)
        for dx in (-80, -46, 30, 66):
            d.rectangle([cx + dx, y + h - 30, cx + dx + 20, y + h], fill=(18, 22, 36))
    elif k == "court":
        for i in range(5):
            px = x + 18 + i * (w - 36) // 4
            d.rectangle([px - 7, cy - 6, px + 7, y + h - 14], fill=PAPER, outline=GREY)
        d.polygon([(x + 8, cy - 8), (cx, y + 8), (x + w - 8, cy - 8)], fill=PAPER, outline=GREY)
        d.rectangle([x + 8, y + h - 14, x + w - 8, y + h - 6], fill=GREY)
        d.ellipse([cx - 6, y + 22, cx + 6, y + 34], fill=GOLD)
    elif k == "coin":
        for i in range(7):
            bx = x + 14 + i * (w - 28) // 6; bh = 14 + (i * 29) % 40
            d.rectangle([bx, y + h - 12 - bh, bx + 12, y + h - 12], fill=(70, 90, 120))
        d.line([(x + 12, y + 10), (cx - 20, cy), (cx + 16, cy - 6), (x + w - 16, y + h - 14)], fill=RED, width=4)
        r = min(26, h // 2 - 3)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=AMBER, width=3)
        text(cx, cy, "B", SERIF(int(r * 1.3)), (120, 80, 10), "mm")
    elif k == "pylon":
        d.line([cx - 34, y + h, cx, y + 12], fill=INK, width=4)
        d.line([cx + 34, y + h, cx, y + 12], fill=INK, width=4)
        for yy in (26, 48, 70):
            d.line([cx - 44 + yy // 4, y + yy, cx + 44 - yy // 4, y + yy], fill=INK, width=3)
        d.line([x, y + 30, cx - 34, y + 26], fill=INK, width=2)
        d.line([cx + 34, y + 26, x + w, y + 38], fill=INK, width=2)
        text(x + w - 26, y + 8, "OFF", SANSB(15), RED, "ma")
    elif k == "tanker":
        d.rectangle([x, y + h - 20, x + w, y + h], fill=(36, 104, 156))
        d.polygon([(x + 14, y + h - 20), (x + 30, y + h - 38), (x + w - 34, y + h - 38), (x + w - 14, y + h - 20)], fill=(52, 58, 68))
        d.rectangle([x + w - 52, y + h - 62, x + w - 30, y + h - 38], fill=PAPER, outline=INK)
        for i in range(4):
            d.rectangle([x + 40 + i * 26, y + h - 46, x + 58 + i * 26, y + h - 38], fill=(120, 130, 140))
        for r, c in [(24, (240, 116, 40)), (14, (252, 206, 104))]:
            d.ellipse([cx - r, cy - 18 - r, cx + r, cy - 18 + r], fill=c)
    elif k == "dam":
        d.rectangle([x, y + h - 26, x + w, y + h], fill=(52, 130, 180))
        d.polygon([(x + 10, y + h - 26), (x + 34, y + 26), (x + w - 34, y + 26), (x + w - 10, y + h - 26)], fill=(168, 170, 172), outline=GREY)
        for i in range(5):
            px = x + 44 + i * (w - 88) // 4
            d.line([px, y + 30, px - 6, y + h - 28], fill=GREY, width=3)
        d.line([cx - 16, y + 28, cx + 4, cy + 8], fill=RED, width=3)
        d.line([cx + 4, cy + 8, cx - 8, y + h - 30], fill=RED, width=3)
    elif k == "forum":
        bh = max(18, h // 3)
        d.rectangle([x + 12, y + 4, x + w - 12, y + 4 + bh], fill=NAVY)
        text(cx, y + 4 + bh // 2, "DOHA FORUM", SANSB(12 if h < 70 else 19), (255, 255, 255), "mm")
        for i in range(6):
            px = x + 24 + i * (w - 48) // 5
            hy = y + 8 + bh
            d.ellipse([px - 7, hy, px + 7, hy + 14], fill=(232, 196, 160), outline=INK)
            d.rectangle([px - 10, hy + 14, px + 10, y + h], fill=[NAVY, RED, TEAL, INK, GREY, AMBER][i])

# ---------- masthead ----------
d.rectangle([0, 0, W, 108], fill=INK)
d.rectangle([0, 104, W, 108], fill=GOLD)
text(18, 10, "THE DAY IN ONE PAGE  ·  WORLD NEWS, SUMMED UP", SANSB(15), GOLD)
text(16, 32, "Saturday 5 December 2026", SERIF(52), (255, 255, 255))
d.rectangle([806, 14, 1006, 94], outline=GOLD, width=2)
text(906, 24, "30 STORIES", SANSB(24), (255, 255, 255), "ma")
text(906, 56, "13 PICTURED · 1 MAP", SANSB(15), GOLD, "ma")

# ticker
d.rectangle([0, 108, W, 136], fill=RED)
text(512, 113, "KYIV BARRAGE  ·  GAMBIA VOTES  ·  F-16 DOWN NEAR HORMUZ  ·  BITCOIN BELOW $50K  ·  DOHA FORUM OPENS",
     SANSB(16), (255, 255, 255), "ma")

# KPI strip
kpis = [("1.15M", "Gambia voters"), ("123", "drones on Kyiv"), ("25", "cruise missiles"),
        ("26", "dead, Fujian tunnel"), ("5 + ~30", "Reko Diq dead/hostages"),
        ("1961", "last US military execution"), ("3rd", "night over Riyadh")]
d.rectangle([0, 136, W, 192], fill=(250, 232, 190))
for i, (v, lab) in enumerate(kpis):
    x = 8 + i * 145
    if i: d.line([x - 4, 144, x - 4, 184], fill=(206, 178, 120), width=2)
    text(x + 66, 140, v, SERIF(27), RED, "ma")
    for j, ln in enumerate(wrap(lab, SANSB(11), 136)):
        text(x + 66, 168 + j * 12, ln, SANSB(11), INK, "ma")

# ---------- heroes ----------
heroes = [
    (1, ("blast", "night"), "EUROPE · WAR", "Russian barrage hits Kyiv and Kaniv overnight",
     "123 drones and 25 cruise missiles; 4 killed. WHY: the war's air campaign widens again.", "CONFIRMED", GREEN),
    (2, ("ballot", "dawn"), "AFRICA · ELECTION", "Gambia votes as Barrow seeks a third term",
     "1.15M voters, 7 candidates, marbles in drums. WHY: a test of Gambian democracy.", "CONFIRMED", GREEN),
    (3, ("jet", "sea"), "MIDDLE EAST · HORMUZ", "US F-16 down near Hormuz, pilot rescued",
     "Ejected off Oman, picked up by drone boat; cause disputed. WHY: Hormuz tensions spike.", "CLAIM", AMBER),
]
for i, (n, sc, kick, head, why, st, col) in enumerate(heroes):
    x = 12 + i * 336; y = 200; w = 324; h = 252
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=(196, 184, 156), width=2)
    scene(sc, x + 4, y + 4, w - 8, 118)
    num_badge(x + 10, y + 10, n)
    text(x + 12, y + 128, kick, SANSB(12), RED)
    pill(x + w - 12 - (d.textlength(st, font=SANSB(10)) + 12), y + 126, st, col)
    yy = y + 146
    for ln in wrap(head, SERIF(21), w - 24):
        text(x + 12, yy, ln, SERIF(21)); yy += 25
    for ln in wrap(why, SANS(13), w - 24):
        text(x + 12, yy + 2, ln, SANS(13), (60, 56, 48)); yy += 16

# ---------- map + also ----------
my = 460
d.rectangle([12, my, 512, my + 208], fill=(20, 42, 72))
text(24, my + 8, "WHERE IT HAPPENED", SANSB(14), GOLD)
# stylised continents (dots)
blobs = [(70, 70, 90, 52), (120, 140, 52, 62), (255, 62, 58, 44), (268, 122, 62, 66),
         (350, 66, 110, 58), (408, 140, 58, 40)]
for bx, by, bw, bh in blobs:
    for gx in range(bx, bx + bw, 11):
        for gy in range(by, by + bh, 11):
            if ((gx - bx - bw / 2) / (bw / 2)) ** 2 + ((gy - by - bh / 2) / (bh / 2)) ** 2 < 0.92:
                d.ellipse([12 + gx, my + gy, 12 + gx + 5, my + gy + 5], fill=(96, 140, 178))
pins = [(1, 292, 58), (2, 232, 116), (3, 366, 88), (4, 424, 104), (5, 388, 118),
        (6, 336, 104), (7, 96, 96), (8, 150, 62), (10, 358, 128), (11, 322, 72),
        (12, 344, 116), (13, 306, 80)]
for n, px, py in pins:
    d.ellipse([12 + px - 10, my + py - 10, 12 + px + 10, my + py + 10], fill=RED, outline=(255, 255, 255), width=2)
    text(12 + px, my + py, str(n), SANSB(11), (255, 255, 255), "mm")
text(24, my + 186, "Pins match story numbers. 8 = markets (global).", SANS(11), (190, 208, 230))

also = [
    (14, "Waltz named WH press secretary", "REPORTED"),
    (15, "Qassem protest campaign", "REPORTED"),
    (16, "Artex hackers claim; China denies", "CLAIM"),
    (17, "Gambia votes with marbles", "CONFIRMED"),
    (18, "Seven candidates in Gambia", "CONFIRMED"),
    (19, "1.15M Gambian voters", "CONFIRMED"),
    (20, "Pilot rescued by drone boat", "REPORTED"),
    (21, "F-16 cause disputed", "CLAIM"),
    (22, "123 drones overnight", "CONFIRMED"),
    (23, "25 cruise missiles fired", "CONFIRMED"),
    (24, "Reko Diq: 950+ secured", "REPORTED"),
    (25, "Hostages incl. foreigners", "REPORTED"),
    (26, "Sarov radiation normal", "REPORTED"),
    (27, "Araghchi at Doha Forum", "REPORTED"),
    (28, "Farasan pier: limited damage", "REPORTED"),
    (29, "Quantum/AI fears hit Bitcoin", "REPORTED"),
    (30, "Iran-US stalemate at Doha", "REPORTED"),
]
d.rectangle([520, my, 1012, my + 208], fill=PAPER, outline=(196, 184, 156), width=2)
d.rectangle([520, my, 1012, my + 30], fill=TEAL)
text(532, my + 6, "ALSO TODAY — THE REST OF THE DAY, NUMBERED", SANSB(15), (255, 255, 255))
for i, (n, s, st) in enumerate(also):
    colx = 532 if i < 9 else 776
    yy = my + 34 + (i % 9) * 17.6
    d.ellipse([colx, yy, colx + 17, yy + 17], fill=NAVY)
    text(colx + 8.5, yy + 8.5, str(n), SANSB(9), (255, 255, 255), "mm")
    text(colx + 22, yy + 2, s, SANS(12))

# ---------- small cards ----------
cards = [
    (4, ("tunnel", "fire"), "ASIA · CHINA", "Fujian tunnel truck fire kills 26", "CONFIRMED", GREEN),
    (5, ("mine", "dawn"), "ASIA · PAKISTAN", "Reko Diq attack: 5 dead, ~30 hostages", "REPORTED", AMBER),
    (6, ("missile", "night"), "MIDDLE EAST", "Missile downed over Riyadh, 3rd night", "REPORTED", AMBER),
    (7, ("court", "hall"), "AMERICAS · USA", "Fort Hood: Hasan firing squad set 1pm CST", "CONFIRMED", GREEN),
    (8, ("coin", "night"), "MARKETS · CRYPTO", "Bitcoin below $50k, ~$41-45k intraday", "REPORTED", AMBER),
    (9, ("pylon", "night"), "EUROPE · UKRAINE", "All-day power cuts after grid strikes", "CONFIRMED", GREEN),
    (10, ("tanker", "sea"), "MIDDLE EAST · UAE", "Tankers hit, on fire off Fujairah", "REPORTED", AMBER),
    (11, ("blast", "dawn"), "EUROPE · RUSSIA", "Sarov explosion: 5 dead, radiation normal", "REPORTED", AMBER),
    (12, ("forum", "hall"), "MIDDLE EAST · QATAR", "Doha Forum opens amid Iran-US stalemate", "REPORTED", AMBER),
    (13, ("dam", "day"), "EUROPE · UKRAINE", "Kaniv dam hit claim; traffic closed", "CLAIM", RED),
]
for i, (n, sc, kick, head, st, col) in enumerate(cards):
    x = 12 + (i % 5) * 202; y = 676 + (i // 5) * 122; w = 194; h = 114
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=(196, 184, 156), width=2)
    scene(sc, x + 3, y + 3, w - 6, 46)
    num_badge(x + 6, y + 6, n, NAVY)
    text(x + 8, y + 52, kick, SANSB(9.5), RED)
    yy = y + 65
    for ln in wrap(head, SANSB(12.5), w - 16)[:2]:
        text(x + 8, yy, ln, SANSB(12.5)); yy += 15
    pill(x + w - 8 - (d.textlength(st, font=SANSB(10)) + 12), y + h - 20, st, col)

# ---------- footer / date check ----------
d.rectangle([0, 928, W, H], fill=INK)
text(16, 936, "DATE CHECK", SANSB(15), GOLD)
text(16, 958, "Bolton's 6-month sentence, US jobs -6,000 (Nov) and 23 migrant deaths off Tunisia were 4 December finals — left out of today's leads.",
     SANS(13.5), (255, 255, 255))
text(16, 978, "Fort Hood execution was scheduled for 1pm CST, not yet carried out. Hormuz cause and the Kaniv dam hit are claims, labelled as such.",
     SANS(13.5), (255, 255, 255))
text(16, 1000, "Status pills: CONFIRMED = cross-checked wires  ·  REPORTED = single-source reports  ·  CLAIM = disputed.  Saturday 5 December 2026, summed up.",
     SANSB(12), GOLD)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, img.size, os.path.getsize(out))
