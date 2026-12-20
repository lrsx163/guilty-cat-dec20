#!/usr/bin/env python3
"""Draw 'What mug?' - a guilty cat caught paw-on-mug. Deterministic PIL art.

Composition (judge criteria in order):
1. Big orange cat sitting right beside a large knocked-over mug.
2. The joke: speech bubble says WHAT MUG? while one paw is still flat
   on the mug and coffee paw-prints trail back to the cat.
3. Face reads at a glance: huge side-eye pupils glancing back at the
   viewer, flattened ears, raised brows, whistling 'o' mouth, sweat.
4. Whole story in one frame: tipped mug, spreading spill, splatter on
   the cat's chest, raised innocent shrug-paw.
5. Bold shapes, thick outlines, limited palette - clear at small size.
"""
from PIL import Image, ImageDraw, ImageFont
import math

S = 2  # supersample, downscale at the end for smooth edges
W = H = 1024
img = Image.new("RGB", (W * S, H * S), (221, 238, 230))
d = ImageDraw.Draw(img, "RGBA")

INK = (43, 32, 28)
ORANGE = (243, 145, 44)
ORANGE_D = (214, 110, 26)
CREAM = (255, 243, 222)
COFFEE = (94, 52, 28)
COFFEE_L = (140, 84, 44)
RED = (205, 52, 52)
TEAL = (38, 128, 128)
BLUE = (90, 170, 220)


def xy(points):
    return [(x * S, y * S) for x, y in points]


def ellipse(box, fill, outline=INK, width=7):
    d.ellipse([c * S for c in box], fill=fill, outline=outline, width=width * S)


def circle(cx, cy, r, fill, outline=INK, width=7):
    ellipse([cx - r, cy - r, cx + r, cy + r], fill, outline, width)


def poly(points, fill, outline=INK, width=7):
    d.polygon(xy(points), fill=fill)
    if outline:
        d.line(xy(points + [points[0]]), fill=outline, width=width * S, joint="curve")
        for x, y in points:
            d.ellipse([(x - width / 2) * S, (y - width / 2) * S,
                       (x + width / 2) * S, (y + width / 2) * S], fill=outline)


def thick_line(points, fill, width):
    d.line(xy(points), fill=fill, width=width * S, joint="curve")
    for x, y in points:
        r = width / 2
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=fill)


def arc(box, start, end, fill=INK, width=8):
    d.arc([c * S for c in box], start, end, fill=fill, width=width * S)


def blob(cx, cy, rx, ry, wobble, fill, seed=0):
    pts = []
    for i in range(36):
        a = 2 * math.pi * i / 36
        r = 1 + wobble * math.sin(3 * a + seed) + 0.5 * wobble * math.sin(7 * a + seed * 2)
        pts.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    d.polygon(xy(pts), fill=fill)


# ---------- room: wall, picture, table ----------
d.rectangle([0, 700 * S, W * S, H * S], fill=(196, 138, 92))          # table top/front
d.rectangle([0, 700 * S, W * S, 728 * S], fill=(222, 168, 118))       # table surface
thick_line([(0, 700), (W, 700)], INK, 7)
for x in range(60, W, 170):                                            # table grain
    thick_line([(x, 880), (x + 90, 880)], (172, 114, 72), 6)
# crooked wall picture (the cat bumped that too)
poly([(742, 66), (946, 92), (930, 238), (726, 210)], (255, 250, 238), width=8)
poly([(772, 196), (830, 118), (878, 168), (906, 132), (914, 206)], TEAL, outline=None)
circle(874, 118, 20, (250, 199, 84), outline=None)

# ---------- coffee spill (under everything on the table) ----------
blob(790, 842, 235, 88, 0.16, COFFEE, seed=1)
blob(700, 812, 150, 52, 0.2, COFFEE_L, seed=4)
blob(925, 905, 95, 40, 0.22, COFFEE, seed=7)
for cx, cy, r in [(590, 880, 16), (640, 925, 11), (980, 800, 13), (540, 820, 9)]:
    circle(cx, cy, r, COFFEE, outline=None)

# ---------- tail curling round the left side ----------
thick_line([(180, 790), (95, 800), (70, 720), (105, 650)], ORANGE, 64)
thick_line([(180, 790), (95, 800), (70, 720), (105, 650)], ORANGE, 64)
for p in [(82, 762), (76, 705), (94, 662)]:
    thick_line([(p[0] - 26, p[1]), (p[0] + 26, p[1] + 8)], ORANGE_D, 13)
circle(105, 650, 33, ORANGE)
arc([72, 617, 138, 683], 90, 300, INK, 7)

# ---------- body ----------
ellipse([128, 452, 572, 842], ORANGE, width=9)
ellipse([232, 560, 468, 836], CREAM, outline=None)                     # belly
for i, y in enumerate((520, 580, 640)):                                # side stripes
    thick_line([(150, y), (215, y + 16)], ORANGE_D, 15)
    thick_line([(550, y), (492, y + 16)], ORANGE_D, 15)
# coffee splatter on the chest - evidence
for cx, cy, r in [(330, 640, 17), (378, 682, 11), (300, 700, 9), (405, 628, 8)]:
    circle(cx, cy, r, COFFEE, outline=None)
# feet
ellipse([168, 788, 330, 862], ORANGE, width=8)
ellipse([392, 788, 554, 862], ORANGE, width=8)
for fx in (222, 262, 446, 486):
    thick_line([(fx, 812), (fx, 842)], INK, 6)

# ---------- left arm: innocent shrug, palm up ----------
thick_line([(190, 590), (108, 520), (96, 438)], ORANGE, 72)
circle(96, 428, 46, CREAM, width=8)
for dx in (-26, 0, 26):                                               # toe beans up
    circle(96 + dx, 398, 13, (244, 150, 160), outline=INK, width=4)
circle(96, 438, 17, (244, 150, 160), outline=INK, width=4)

# ---------- head ----------
# flattened guilty ears, splayed sideways and drooping
poly([(222, 252), (44, 288), (158, 402)], ORANGE, width=9)
poly([(208, 282), (96, 300), (156, 368)], (244, 150, 160), outline=None)
poly([(468, 252), (646, 288), (532, 402)], ORANGE, width=9)
poly([(482, 282), (594, 300), (534, 368)], (244, 150, 160), outline=None)
circle(344, 372, 216, ORANGE, width=10)
# forehead stripes
for x, tilt in [(272, -14), (344, 0), (416, 14)]:
    thick_line([(x, 176), (x + tilt, 238)], ORANGE_D, 16)
# muzzle
ellipse([228, 428, 462, 566], CREAM, outline=None)

# eyes: huge whites, pupils slammed right - side-eye at the viewer
ellipse([196, 292, 330, 446], (255, 255, 255), width=8)
ellipse([362, 292, 496, 446], (255, 255, 255), width=8)
circle(300, 378, 30, INK, outline=None)                                # pupils hard right
circle(466, 378, 30, INK, outline=None)
circle(310, 366, 10, (255, 255, 255), outline=None)
circle(476, 366, 10, (255, 255, 255), outline=None)
# raised guilty brows
arc([198, 238, 330, 330], 195, 330, INK, 11)
arc([364, 238, 496, 330], 210, 345, INK, 11)
# nose + whistling mouth, head pretending to look the other way
poly([(322, 452), (368, 452), (345, 480)], (232, 96, 110), width=6)
circle(296, 514, 19, (255, 255, 255), width=8)                         # whistling 'o'
arc([318, 486, 372, 530], 20, 130, INK, 7)                             # guilty half-grin
# whiskers, drooping
for y0, y1 in [(462, 446), (492, 492), (522, 540)]:
    thick_line([(238, y0), (118, y1)], INK, 6)
    thick_line([(452, y0), (566, y1 - 6)], INK, 6)
# coffee splatter on cheek
for cx, cy, r in [(486, 478, 12), (516, 512, 8), (462, 528, 7)]:
    circle(cx, cy, r, COFFEE, outline=None)
# sweat drops flying off
for cx, cy, s in [(150, 250, 30), (556, 214, 36), (606, 316, 26)]:
    poly([(cx, cy - s), (cx - s * 0.62, cy + s * 0.55), (cx + s * 0.62, cy + s * 0.55)],
         BLUE, width=5)
    circle(cx, cy + s * 0.42, s * 0.6, BLUE, outline=None)
# musical notes from the whistle
font_note = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 72 * S)
d.text((196 * S, 556 * S), "\u266a", font=font_note, fill=TEAL, anchor="mm")
d.text((140 * S, 606 * S), "\u266b", font=font_note, fill=TEAL, anchor="mm")

# ---------- right arm reaching to the mug, paw STILL on it ----------
thick_line([(500, 600), (612, 652), (700, 690)], ORANGE, 76)

# ---------- knocked-over mug, on its side, mouth spilling right ----------
# handle sticking up
arc([648, 566, 792, 706], 180, 360, RED, 30)
arc([648, 566, 792, 706], 180, 360, INK, 5)
# body: trapezoid lying sideways, base left, rim right
poly([(636, 640), (856, 676), (856, 806), (636, 788)], RED, width=9)
thick_line([(660, 700), (838, 724)], (255, 214, 200), 16)              # glaze stripe
# rim + dark coffee inside the mouth
ellipse([806, 664, 902, 818], (255, 240, 230), width=9)
ellipse([826, 686, 886, 796], COFFEE, outline=None)
# coffee pouring out of the mouth onto the spill
poly([(862, 760), (918, 792), (952, 856), (866, 830)], COFFEE, outline=None)
# paw planted flat on top of the mug - caught red-handed
ellipse([622, 596, 788, 694], ORANGE, width=9)
for fx in (664, 706, 748):
    thick_line([(fx, 622), (fx - 6, 664)], INK, 7)
for cx, cy, r in [(688, 662, 14), (734, 640, 10)]:                     # coffee on the paw
    circle(cx, cy, r, COFFEE, outline=None)

# ---------- paw-print trail in the coffee, mug -> cat ----------
def paw_print(cx, cy, s, angle):
    ca, sa = math.cos(angle), math.sin(angle)
    def rot(dx, dy):
        return (cx + dx * ca - dy * sa, cy + dx * sa + dy * ca)
    pts = [rot(s * math.cos(a), s * 0.82 * math.sin(a)) for a in
           [2 * math.pi * i / 20 for i in range(20)]]
    d.polygon(xy(pts), fill=COFFEE)
    for dx, dy in [(-1.15, -0.95), (-0.4, -1.25), (0.4, -1.25), (1.15, -0.95)]:
        px, py = rot(dx * s, dy * s)
        circle(px, py, s * 0.42, COFFEE, outline=None)

paw_print(492, 902, 25, -0.5)   # on bare table, where they can be seen
paw_print(404, 950, 25, 0.25)
paw_print(586, 958, 23, -0.15)

# ---------- speech bubble: the denial ----------
bubble = [592, 44, 992, 252]
d.rounded_rectangle([c * S for c in bubble], radius=52 * S,
                    fill=(255, 255, 255), outline=INK, width=9 * S)
poly([(640, 240), (560, 392), (726, 248)], (255, 255, 255), outline=None)
thick_line([(640, 238), (560, 392)], INK, 8)
thick_line([(726, 246), (560, 392)], INK, 8)
font_big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 104 * S)
d.text((792 * S, 104 * S), "WHAT", font=font_big, fill=INK, anchor="mm")
d.text((792 * S, 200 * S), "MUG?", font=font_big, fill=RED, anchor="mm")

img = img.resize((W, H), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png", img.size)
