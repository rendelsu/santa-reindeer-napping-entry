#!/usr/bin/env python3
"""Render the wordless napping-reindeer picture locally with Pillow.

The committed PNG is what main.py ships; this script is kept in the repo
so the picture can be regenerated. Run: python3 draw.py
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2  # supersample factor; final image is 1024x1024
W = H = 1024 * S
img = Image.new("RGB", (W, H), (16, 24, 64))
d = ImageDraw.Draw(img, "RGBA")

INK = (38, 26, 34, 255)
BROWN = (146, 92, 58, 255)
BROWN_D = (110, 64, 40, 255)
CREAM = (246, 222, 190, 255)
RED = (196, 38, 44, 255)
RED_D = (150, 26, 34, 255)
GOLD = (244, 183, 64, 255)
SNOW = (238, 245, 255, 255)
SNOW_SH = (196, 216, 242, 255)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x, y, rx, ry, **kw):
    d.ellipse(box(x - rx, y - ry, x + rx, y + ry), **kw)


def line(pts, fill, width, joint="curve"):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(width), joint=joint)


def poly(pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


def arc(x, y, rx, ry, a0, a1, fill, width):
    d.arc(box(x - rx, y - ry, x + rx, y + ry), a0, a1, fill=fill, width=sc(width))


# ---------- sky ----------
for y in range(H):
    t = y / H
    r = int(13 + 46 * t)
    g = int(22 + 44 * t)
    b = int(66 + 66 * t)
    d.line([(0, y), (W, y)], fill=(r, g, b, 255))

rng = random.Random(20261220)
for _ in range(260):
    x, y = rng.uniform(0, 1024), rng.uniform(0, 640)
    r = rng.choice([1.2, 1.8, 2.6, 3.4])
    a = rng.randint(90, 255)
    ell(x, y, r, r, fill=(255, 250, 220, a))
for _ in range(26):  # sparkle crosses
    x, y = rng.uniform(20, 1000), rng.uniform(20, 520)
    r = rng.uniform(6, 13)
    line([(x - r, y), (x + r, y)], (255, 246, 200, 170), 2)
    line([(x, y - r), (x, y + r)], (255, 246, 200, 170), 2)

# moon with glow
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(box(820 - 170, 150 - 170, 820 + 170, 150 + 170), fill=(255, 240, 190, 90))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(sc(45)))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
ell(820, 150, 96, 96, fill=(252, 240, 205, 255), outline=(226, 205, 160, 255), width=sc(4))
for cx, cy, cr in [(782, 116, 17), (848, 188, 13), (862, 104, 10), (796, 196, 9)]:
    ell(cx, cy, cr, cr, fill=(238, 222, 180, 255))

# distant rooftops
poly([(0, 700), (120, 636), (250, 700), (250, 840), (0, 840)], fill=(30, 40, 86, 255))
poly([(700, 716), (850, 646), (1024, 716), (1024, 850), (700, 850)], fill=(30, 40, 86, 255))
poly([(240, 730), (420, 668), (600, 730), (600, 850), (240, 850)], fill=(24, 33, 74, 255))
for wx, wy in [(70, 730), (160, 756), (330, 748), (470, 736), (790, 740), (920, 762), (120, 790), (880, 800)]:
    d.rounded_rectangle(box(wx, wy, wx + 34, wy + 44), radius=sc(5), fill=(255, 196, 92, 255))
    line([(wx + 17, wy), (wx + 17, wy + 44)], (120, 70, 30, 255), 3)
    line([(wx, wy + 22), (wx + 34, wy + 22)], (120, 70, 30, 255), 3)

# ---------- main snowy roof ----------
poly([(0, 792), (1024, 700), (1024, 1024), (0, 1024)], fill=SNOW)
poly([(0, 792), (1024, 700), (1024, 752), (0, 852)], fill=(255, 255, 255, 255))
for i in range(9):  # soft drifts
    x = 60 + i * 118
    y = 856 - i * 9 + (14 if i % 2 else -6)
    ell(x, y + 90, 130, 34, fill=(222, 234, 252, 160))
line([(0, 792), (1024, 700)], SNOW_SH, 7)

# chimney with smoke, back left
d.rounded_rectangle(box(52, 566, 138, 792), radius=sc(8), fill=(148, 74, 64, 255), outline=INK, width=sc(5))
for yy in (616, 662, 708, 754):
    line([(56, yy), (134, yy)], (110, 50, 44, 255), 5)
d.rounded_rectangle(box(40, 540, 150, 584), radius=sc(14), fill=SNOW, outline=SNOW_SH, width=sc(4))
for i, (sx, sy, sr) in enumerate([(96, 506, 20), (116, 462, 27), (104, 408, 35), (132, 348, 44)]):
    ell(sx, sy, sr, sr * 0.82, fill=(235, 240, 252, 150 - i * 18))

# ---------- sleigh (right, waiting) ----------
# runners
arc(812, 724, 196, 62, 8, 176, GOLD, 13)
line([(628, 716), (1002, 700)], GOLD, 12)
line([(700, 668), (686, 716)], GOLD, 11)
line([(920, 656), (936, 706)], GOLD, 11)
arc(1002, 676, 34, 34, 270, 90, GOLD, 12)  # curled front
# body
poly([(646, 552), (982, 536), (956, 664), (700, 680), (650, 620)], fill=RED, outline=INK, width=sc(6))
poly([(646, 560), (982, 540), (972, 584), (654, 604)], fill=RED_D)
line([(654, 604), (972, 584)], GOLD, 9)
# gold swirl trim
for cx in (726, 816, 906):
    arc(cx, 626, 34, 24, 300, 210, GOLD, 7)
# gift sack overflowing
ell(856, 528, 98, 82, fill=(44, 128, 84, 255), outline=INK, width=sc(6))
ell(856, 468, 62, 36, fill=(58, 150, 98, 255), outline=INK, width=sc(5))
# presents poking out
for (px, py, pw, ph, col, rib) in [
    (772, 436, 62, 52, (66, 110, 200, 255), GOLD),
    (852, 412, 72, 62, (232, 120, 60, 255), (255, 240, 200, 255)),
    (928, 452, 54, 48, (150, 80, 190, 255), GOLD),
]:
    d.rounded_rectangle(box(px, py, px + pw, py + ph), radius=sc(8), fill=col, outline=INK, width=sc(5))
    line([(px + pw / 2, py), (px + pw / 2, py + ph)], rib, 9)
    line([(px, py + ph / 2), (px + pw, py + ph / 2)], rib, 9)
# teddy bear head peeking from sack
ell(806, 482, 27, 25, fill=(196, 140, 92, 255), outline=INK, width=sc(4))
ell(784, 460, 11, 11, fill=(196, 140, 92, 255), outline=INK, width=sc(4))
ell(828, 460, 11, 11, fill=(196, 140, 92, 255), outline=INK, width=sc(4))
ell(797, 480, 4, 5, fill=INK)
ell(815, 480, 4, 5, fill=INK)
ell(806, 493, 10, 7, fill=CREAM)
line([(806, 500), (792, 586)], (34, 104, 66, 255), 7)
line([(900, 496), (918, 580)], (34, 104, 66, 255), 7)
arc(856, 492, 58, 30, 20, 160, (34, 104, 66, 255), 8)
# sleigh lantern, lit, waiting
line([(664, 560), (640, 512)], INK, 7)
d.rounded_rectangle(box(618, 470, 664, 528), radius=sc(10), fill=(255, 214, 110, 255), outline=INK, width=sc(5))
ell(641, 499, 13, 17, fill=(255, 150, 50, 255))

# ---------- reindeer shadow ----------
ell(372, 806, 300, 46, fill=(168, 196, 232, 170))
ell(812, 742, 210, 32, fill=(168, 196, 232, 150))

# loose reins sagging from harness to sleigh, dragging in snow
line([(470, 640), (560, 724), (648, 736), (706, 640)], (120, 60, 34, 255), 10)
line([(478, 618), (580, 700), (664, 700), (716, 618)], (150, 82, 44, 255), 8)

# ---------- reindeer body (hero, lying curled) ----------
# tail
ell(640, 612, 44, 34, fill=CREAM, outline=INK, width=sc(5))
# hind leg tucked
ell(566, 726, 104, 58, fill=BROWN_D, outline=INK, width=sc(6))
d.rounded_rectangle(box(596, 744, 676, 788), radius=sc(18), fill=BROWN_D, outline=INK, width=sc(6))
d.rounded_rectangle(box(650, 742, 700, 790), radius=sc(12), fill=(60, 42, 38, 255), outline=INK, width=sc(5))
# body
ell(398, 646, 262, 152, fill=BROWN, outline=INK, width=sc(7))
ell(372, 712, 190, 82, fill=(164, 108, 70, 140))  # belly light
# front legs stretched forward under the head
d.rounded_rectangle(box(196, 712, 420, 762), radius=sc(24), fill=BROWN_D, outline=INK, width=sc(6))
d.rounded_rectangle(box(150, 706, 216, 758), radius=sc(14), fill=(60, 42, 38, 255), outline=INK, width=sc(5))
d.rounded_rectangle(box(236, 752, 448, 798), radius=sc(22), fill=BROWN, outline=INK, width=sc(6))
d.rounded_rectangle(box(196, 748, 258, 798), radius=sc(14), fill=(60, 42, 38, 255), outline=INK, width=sc(5))

# blanket over the rear half, white trim + dots, one hoof poking out
poly([(402, 566), (470, 528), (552, 548), (592, 640), (562, 758), (434, 764), (398, 660)], fill=RED, outline=INK, width=sc(6))
line([(430, 764), (560, 760), (596, 656)], (255, 244, 226, 255), 20)
for dx, dy in [(466, 586), (532, 614), (486, 672), (548, 706), (444, 720)]:
    ell(dx, dy, 15, 15, fill=(255, 244, 226, 235))
# snow piled on the blanket: he has been out a while
ell(482, 540, 66, 15, fill=SNOW)
ell(436, 554, 30, 11, fill=SNOW)
ell(538, 554, 28, 11, fill=SNOW)

# harness half on: chest strap with bells...
arc(356, 646, 112, 146, 96, 268, RED_D, 30)
arc(356, 646, 112, 146, 96, 268, GOLD, 6)
for bx, by in [(262, 584), (246, 656), (264, 728)]:
    ell(bx, by, 19, 19, fill=GOLD, outline=INK, width=sc(4))
    line([(bx - 12, by + 6), (bx + 12, by + 6)], INK, 4)
# ...and the second strap unbuckled, dangling into the snow
line([(392, 530), (452, 640), (438, 762), (486, 806)], RED_D, 24)
d.rounded_rectangle(box(462, 786, 512, 830), radius=sc(8), outline=GOLD, width=sc(10))
ell(438, 700, 17, 17, fill=GOLD, outline=INK, width=sc(4))

# neck + head resting low on a gift-box pillow
poly([(250, 540), (360, 560), (330, 720), (216, 700)], fill=BROWN, outline=INK, width=sc(6))
d.rounded_rectangle(box(96, 688, 268, 782), radius=sc(12), fill=(66, 110, 200, 255), outline=INK, width=sc(6))
line([(182, 688), (182, 782)], GOLD, 13)
line([(96, 735), (268, 735)], GOLD, 13)
ell(182, 688, 26, 15, fill=GOLD, outline=INK, width=sc(4))  # bow squashed flat
# head
ell(238, 596, 118, 102, fill=BROWN, outline=INK, width=sc(7))
# muzzle
ell(158, 648, 74, 56, fill=CREAM, outline=INK, width=sc(6))
# glowing red nose, dim like a night-light
nose_glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ng = ImageDraw.Draw(nose_glow)
ng.ellipse(box(104 - 66, 628 - 66, 104 + 66, 628 + 66), fill=(255, 70, 60, 110))
img.paste(Image.alpha_composite(img.convert("RGBA"), nose_glow.filter(ImageFilter.GaussianBlur(sc(26)))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
ell(104, 628, 30, 26, fill=(232, 44, 48, 255), outline=INK, width=sc(5))
ell(94, 618, 10, 8, fill=(255, 170, 160, 255))
# sleepy smile + breath puff
arc(150, 656, 34, 24, 18, 128, INK, 6)
for bx, by, br in [(66, 676, 13), (42, 700, 18), (30, 732, 24)]:
    ell(bx, by, br, br * 0.8, fill=(240, 247, 255, 150))
# closed eye, relaxed brow, blush
arc(232, 596, 34, 26, 12, 168, INK, 9)
arc(232, 566, 36, 22, 196, 330, BROWN_D, 8)
ell(282, 642, 26, 16, fill=(240, 140, 120, 170))
# flopped ear
ell(338, 526, 38, 22, fill=BROWN_D, outline=INK, width=sc(6))
ell(342, 528, 22, 12, fill=(226, 160, 140, 255))
# sleep mask pushed up on the forehead
arc(238, 548, 96, 74, 188, 352, (52, 84, 160, 255), 34)
ell(238, 484, 52, 30, fill=(66, 110, 200, 255), outline=INK, width=sc(5))
ell(220, 476, 7, 7, fill=(255, 240, 190, 255))
ell(256, 490, 6, 6, fill=(255, 240, 190, 255))
# antlers
for sgn, ox in [(-1, 196), (1, 292)]:
    base = [(ox, 512), (ox + sgn * 26, 420), (ox + sgn * 44, 330), (ox + sgn * 40, 252)]
    line(base, (222, 196, 158, 255), 21)
    line(base, INK, 3)
    for t, bl in [(0.32, 74), (0.58, 88), (0.82, 70)]:
        bx = ox + sgn * (26 + 18 * t)
        by = 512 - 260 * t
        line([(bx, by), (bx + sgn * bl, by - 58)], (222, 196, 158, 255), 15)
        line([(bx + sgn * bl * 0.55, by - 32), (bx + sgn * bl * 0.62, by - 92)], (222, 196, 158, 255), 12)
# snow cap + icicle on the far antler, robin asleep on the near one
ell(150, 252, 44, 18, fill=SNOW)
poly([(118, 262), (132, 262), (125, 316)], fill=(190, 226, 250, 235))
ell(392, 238, 34, 26, fill=(120, 90, 70, 255), outline=INK, width=sc(4))
ell(378, 252, 20, 17, fill=(216, 84, 64, 255))
poly([(358, 240), (336, 248), (358, 254)], fill=GOLD, outline=INK, width=sc(3))
arc(384, 234, 12, 9, 10, 170, INK, 4)
line([(416, 226), (448, 206)], (90, 64, 48, 255), 10)
ell(392, 216, 30, 12, fill=SNOW)

# alarm clock snoozed beside the pillow
ell(300, 838, 44, 44, fill=(255, 250, 238, 255), outline=RED_D, width=sc(13))
ell(268, 794, 19, 14, fill=GOLD, outline=INK, width=sc(4))
ell(332, 794, 19, 14, fill=GOLD, outline=INK, width=sc(4))
line([(300, 838), (300, 810)], INK, 7)
line([(300, 838), (323, 851)], INK, 7)
ell(300, 838, 6, 6, fill=RED)

# ---------- Santa, waiting, tapping his watch ----------
sx = 648
ell(sx, 816, 92, 20, fill=(168, 196, 232, 160))
# legs + boots, one toe tapping
d.rounded_rectangle(box(sx - 52, 700, sx - 6, 788), radius=sc(16), fill=RED_D, outline=INK, width=sc(5))
d.rounded_rectangle(box(sx + 8, 700, sx + 54, 780), radius=sc(16), fill=RED_D, outline=INK, width=sc(5))
poly([(sx - 58, 780), (sx + 2, 780), (sx + 8, 812), (sx - 66, 812)], fill=(46, 34, 34, 255), outline=INK, width=sc(5))
poly([(sx + 4, 772), (sx + 62, 764), (sx + 88, 792), (sx + 10, 800)], fill=(46, 34, 34, 255), outline=INK, width=sc(5))
for tx, ty in [(sx + 104, 764), (sx + 118, 790)]:
    arc(tx, ty, 16, 12, 300, 80, (120, 150, 200, 255), 5)
# coat
poly([(sx - 66, 540), (sx + 66, 540), (sx + 78, 716), (sx - 78, 716)], fill=RED, outline=INK, width=sc(6))
line([(sx, 548), (sx, 716)], (255, 244, 226, 255), 16)
d.rounded_rectangle(box(sx - 78, 688, sx + 78, 720), radius=sc(10), fill=(255, 244, 226, 255), outline=INK, width=sc(4))
d.rounded_rectangle(box(sx - 70, 640, sx + 70, 676), radius=sc(8), fill=(46, 34, 34, 255), outline=INK, width=sc(4))
d.rounded_rectangle(box(sx - 22, 642, sx + 22, 674), radius=sc(6), outline=GOLD, width=sc(9))
# arm holding the endless list
line([(sx - 58, 566), (sx - 116, 626)], RED, 40)
ell(sx - 120, 632, 21, 21, fill=(250, 205, 170, 255), outline=INK, width=sc(5))
# list scroll unrolling to the snow and curling away
poly([(sx - 166, 614), (sx - 82, 602), (sx - 76, 800), (sx - 158, 812)], fill=(255, 250, 236, 255), outline=INK, width=sc(5))
arc(sx - 118, 806, 42, 16, 0, 180, (170, 160, 140, 255), 6)
for i in range(7):
    yy = 640 + i * 24
    line([(sx - 148, yy), (sx - 98 - (i % 3) * 10, yy - 4)], (150, 150, 170, 255), 5)
ell(sx - 124, 606, 46, 16, fill=(240, 232, 210, 255), outline=INK, width=sc(4))
# other arm bent, pointing at the wristwatch
line([(sx + 58, 566), (sx + 122, 624)], RED, 40)
line([(sx + 122, 624), (sx + 66, 664)], RED, 36)
ell(sx + 60, 668, 20, 20, fill=(250, 205, 170, 255), outline=INK, width=sc(5))
ell(sx + 96, 646, 21, 21, fill=(255, 250, 238, 255), outline=GOLD, width=sc(8))
line([(sx + 96, 646), (sx + 96, 632)], INK, 5)
line([(sx + 96, 646), (sx + 108, 652)], INK, 5)
# head, beard, hat
ell(sx, 470, 56, 54, fill=(250, 205, 170, 255), outline=INK, width=sc(6))
poly([(sx - 58, 478), (sx + 58, 478), (sx + 40, 592), (sx, 622), (sx - 40, 592)],
     fill=(252, 250, 246, 255), outline=INK, width=sc(5))
ell(sx, 492, 17, 14, fill=(244, 170, 150, 255), outline=INK, width=sc(4))
arc(sx, 522, 20, 13, 24, 156, (150, 90, 80, 255), 6)  # flat, fondly exasperated mouth
for ex in (sx - 26, sx + 26):  # half-lidded eyes glancing at the reindeer
    ell(ex, 462, 11, 12, fill=(255, 255, 255, 255), outline=INK, width=sc(3))
    ell(ex - 5, 464, 5, 6, fill=INK)
    line([(ex - 13, 452), (ex + 13, 452)], INK, 6)
line([(sx - 42, 434), (sx - 12, 428)], (252, 250, 246, 255), 11)
line([(sx + 12, 424), (sx + 42, 432)], (252, 250, 246, 255), 11)
ell(sx - 44, 488, 15, 11, fill=(240, 140, 120, 160))
ell(sx + 44, 488, 15, 11, fill=(240, 140, 120, 160))
poly([(sx - 62, 438), (sx + 58, 438), (sx + 98, 312)], fill=RED, outline=INK, width=sc(6))
d.rounded_rectangle(box(sx - 64, 416, sx + 64, 452), radius=sc(16), fill=(252, 250, 246, 255), outline=INK, width=sc(5))
ell(sx + 102, 316, 26, 26, fill=(252, 250, 246, 255), outline=INK, width=sc(5))

# loose reins dragging in the snow, in front of Santa's boots
rein = []
for i in range(25):
    t = i / 24
    rein.append(((1-t)**2*472 + 2*(1-t)*t*612 + t*t*742, (1-t)**2*748 + 2*(1-t)*t*872 + t*t*664))
line(rein, (120, 60, 34, 255), 9)
ell(742, 664, 14, 14, fill=GOLD, outline=INK, width=sc(4))
# garland of warm lights along the roof edge
bulb_cols = [(255, 92, 80, 255), (255, 196, 92, 255), (110, 220, 150, 255), (110, 180, 255, 255)]
pts = [(x, 936 + 26 * math.sin(x / 150.0)) for x in range(-10, 1035, 26)]
line(pts, (40, 90, 60, 255), 5)
for i, (bx, by) in enumerate(pts[::2]):
    ell(bx, by + 14, 10, 13, fill=bulb_cols[i % 4], outline=INK, width=sc(3))
    ell(bx - 3, by + 9, 3, 4, fill=(255, 255, 255, 220))

# ---------- big Zzz drifting up from the reindeer ----------
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sc(120))
    font2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sc(84))
    font3 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sc(56))
except OSError:
    font = font2 = font3 = ImageFont.load_default()
for (zx, zy, f, a) in [(300, 430, font3, 200), (366, 330, font2, 230), (452, 196, font, 255)]:
    d.text((sc(zx) + sc(4), sc(zy) + sc(5)), "Z", font=f, fill=(30, 44, 96, a))
    d.text((sc(zx), sc(zy)), "Z", font=f, fill=(226, 240, 255, a))

# falling snow in front
for _ in range(180):
    x, y = rng.uniform(0, 1024), rng.uniform(0, 1024)
    r = rng.uniform(2, 5.5)
    ell(x, y, r, r, fill=(255, 255, 255, rng.randint(90, 210)))

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("entry.png written")
