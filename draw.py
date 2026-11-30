"""draw.py - renders the ni29 v9.2 poster: Sunday 29 November 2026 in one page.

v9.2 = v9.1 with ONE surgical change: six ALSO stories promoted to a
pictured mini-tile band (13-18) between the card grid and the numbers
strip, so 18 of the 45 stories are pictured. Layout, fonts and colours
otherwise unchanged; the band's height is won from the bottom section
(shorter ALSO/MORE lists, smaller map and DATE CHECK box).

Rank-1 skeleton (strap / giant date / ticker / 3 heroes / 9 cards / numbers /
region bar / timeline / map+ALSO+MORE / date check / legend) in our house
broadsheet style: cream paper, navy + red, DejaVu Serif-Bold headlines.
Rendered at 2x supersample, downscaled LANCZOS. Deterministic.
"""
import os
import random
from PIL import Image, ImageDraw, ImageFont

S = 2
W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FD, "DejaVuSerif.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")

PAPER = (247, 242, 231)
CARD = (253, 251, 245)
INK = (22, 22, 28)
NAVY = (24, 38, 66)
NAVY2 = (16, 26, 46)
RED = (176, 32, 32)
GREY = (92, 92, 98)
LINE = (198, 190, 170)
WHITE = (255, 255, 255)
CREAM = (250, 246, 236)

CHIP = {
    "OFFICIAL": (28, 94, 178),
    "CONFIRMED": (21, 122, 62),
    "REPORTED": (110, 80, 160),
    "CLAIM": (176, 32, 32),
}

_cache = {}


def F(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, int(round(size * S)))
    return _cache[key]


def X(v):
    return int(round(v * S))


class P:
    def __init__(self, img):
        self.d = ImageDraw.Draw(img)

    def text(self, x, y, s, font, fill=INK, anchor="la"):
        self.d.text((X(x), X(y)), s, font=font, fill=fill, anchor=anchor)

    def tw(self, s, font):
        return self.d.textlength(s, font=font) / S

    def rect(self, x, y, w, h, fill=None, outline=None, width=1):
        self.d.rectangle([X(x), X(y), X(x + w), X(y + h)], fill=fill,
                         outline=outline, width=max(1, X(width)))

    def line(self, pts, fill=INK, width=1):
        self.d.line([(X(a), X(b)) for a, b in pts], fill=fill,
                    width=max(1, X(width)))

    def poly(self, pts, fill=None, outline=None):
        self.d.polygon([(X(a), X(b)) for a, b in pts], fill=fill,
                       outline=outline)

    def ellipse(self, x, y, w, h, fill=None, outline=None, width=1):
        self.d.ellipse([X(x), X(y), X(x + w), X(y + h)], fill=fill,
                       outline=outline, width=max(1, X(width)))

    def pie(self, x, y, w, h, a0, a1, fill):
        self.d.pieslice([X(x), X(y), X(x + w), X(y + h)], a0, a1, fill=fill)

    def rrect(self, x, y, w, h, r, fill=None, outline=None, width=1):
        self.d.rounded_rectangle([X(x), X(y), X(x + w), X(y + h)],
                                 radius=X(r), fill=fill, outline=outline,
                                 width=max(1, X(width)))


def wrap(p, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if p.tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit_font(p, text, path, size, maxw):
    while size > 8 and p.tw(text, F(path, size)) > maxw:
        size -= 1
    return F(path, size)


def chip(p, x, y, label):
    """Draw a status chip with its right edge at x; returns its width."""
    f = F(SANS_B, 8)
    w = p.tw(label, f) + 10
    p.rrect(x - w, y, w, 13, 2, fill=CHIP[label])
    p.text(x - w + 5, y + 2.5, label, f, fill=WHITE)
    return w


def stars(p, x, y, w, h, n, seed=42, col=(200, 210, 235)):
    rng = random.Random(seed)
    for _ in range(n):
        sx, sy = x + rng.uniform(0, w), y + rng.uniform(0, h)
        r = rng.uniform(0.7, 1.5)
        p.ellipse(sx - r, sy - r, 2 * r, 2 * r, fill=col)


# ---------------------------------------------------------------- scenes
def scene_spain(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(238, 240, 244))
    cx, cy = x + w / 2, y + h - 28
    rx, ry = w * 0.37, h - 40
    parts = [("VOX", 52, (60, 150, 70)), ("PP", 134, (47, 110, 180)),
             ("PSOE", 116, (200, 40, 40)), ("OTHERS", 48, (150, 150, 150))]
    a = 180.0
    for name, seats, col in parts:
        da = seats / 350.0 * 180.0
        p.pie(cx - rx, cy - ry, 2 * rx, 2 * ry, a, a + da, col)
        a += da
    irx, iry = rx * 0.55, ry * 0.55
    p.pie(cx - irx, cy - iry, 2 * irx, 2 * iry, 180, 360, (238, 240, 244))
    import math
    th = math.radians(180 + 176 / 350.0 * 180.0)
    p.line([(cx + irx * math.cos(th), cy + iry * math.sin(th)),
            (cx + rx * math.cos(th), cy + ry * math.sin(th))],
           fill=(22, 22, 28), width=2)
    p.text(cx, cy - 16, "176 = MAJORITY", F(SANS_B, 8), fill=GREY,
           anchor="ma")
    p.rect(x + w - 92, y + 2, 90, 50, fill=(238, 240, 244))
    ly = y + 5
    for name, seats, col in parts:
        p.rect(x + w - 84, ly, 8, 8, fill=col)
        p.text(x + w - 72, ly - 1, "%s %d" % (name, seats), F(SANS_B, 8.5),
               fill=INK)
        ly += 12
    # full-width overlay strip
    p.rect(x, y + h - 28, w, 28, fill=NAVY2)
    p.text(x + 9, y + h - 25, "186", F(SERIF_B, 21), fill=WHITE)
    p.text(x + 58, y + h - 21, "PP + VOX", F(SANS_B, 8.5),
           fill=(190, 205, 235))
    p.text(x + 58, y + h - 11.5, "OF 350 SEATS", F(SANS_B, 8.5),
           fill=(190, 205, 235))
    p.text(x + w - 9, y + h - 16, "TURNOUT 79.56%", F(SANS_B, 9),
           fill=WHITE, anchor="ra")


def scene_hormuz(p, x, y, w, h):
    p.rect(x, y, w, h * 0.62, fill=(18, 30, 58))
    stars(p, x + 4, y + 3, w - 8, h * 0.4, 26, seed=7)
    p.ellipse(x + w - 44, y + 8, 18, 18, fill=(225, 228, 210))
    p.rect(x, y + h * 0.62, w, h * 0.38, fill=(10, 20, 38))
    for i in range(12):
        sx = x + 10 + i * (w - 20) / 12
        p.line([(sx, y + h * 0.78), (sx + 12, y + h * 0.78)],
               fill=(70, 100, 140), width=1)
    # tanker silhouette
    ty = y + h * 0.52
    p.poly([(x + 30, ty + 14), (x + 52, ty + 26), (x + w - 60, ty + 26),
            (x + w - 38, ty + 14)], fill=(8, 10, 14))
    p.rect(x + 52, ty + 4, w - 130, 10, fill=(8, 10, 14))
    p.rect(x + w - 108, ty - 8, 26, 12, fill=(8, 10, 14))
    p.rect(x + 70, ty - 2, 14, 6, fill=(30, 34, 40))
    p.rect(x + 96, ty - 2, 14, 6, fill=(30, 34, 40))
    # fire at the bow
    fx, fy = x + w - 66, ty + 2
    for rr, col in [(16, (200, 70, 20)), (11, (235, 120, 25)),
                    (7, (250, 180, 60)), (3.5, (255, 230, 150))]:
        p.ellipse(fx - rr, fy - rr * 1.25, 2 * rr, 2 * rr * 1.25, fill=col)
    for i in range(4):
        p.ellipse(fx - 4 + i * 5, fy - 26 - i * 4, 10, 7,
                  fill=(90, 92, 100))
    p.rect(x, y + h - 17, w, 17, fill=(120, 20, 20))
    p.text(x + w / 2, y + h - 14.5, "3 TANKERS HIT, IRAN'S GUARDS CLAIM",
           F(SANS_B, 10.5), fill=WHITE, anchor="ma")


def scene_ukraine(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(13, 20, 40))
    stars(p, x + 4, y + 3, w - 8, h * 0.35, 20, seed=11)
    # drones
    rng = random.Random(5)
    for _ in range(7):
        dx = x + 18 + rng.uniform(0, w - 40)
        dy = y + 8 + rng.uniform(0, h * 0.34)
        p.line([(dx - 6, dy - 3), (dx + 6, dy + 3)], fill=(170, 180, 200),
               width=1.4)
        p.line([(dx - 6, dy + 3), (dx + 6, dy - 3)], fill=(170, 180, 200),
               width=1.4)
        p.ellipse(dx - 1.6, dy - 1.6, 3.2, 3.2, fill=(230, 120, 60))
    # skyline
    bx = x + 4
    rng2 = random.Random(3)
    while bx < x + w - 16:
        bw = rng2.uniform(14, 30)
        bh = rng2.uniform(10, 26)
        p.rect(bx, y + h * 0.62 - bh, bw, bh, fill=(5, 7, 12))
        for wy in range(int(bh) - 4, 2, -5):
            for wx in range(3, int(bw) - 3, 6):
                if rng2.random() < 0.4:
                    p.rect(bx + wx, y + h * 0.62 - bh + wy, 2.2, 2.8,
                           fill=(240, 200, 110))
        bx += bw + 3
    # bars
    by = y + h * 0.62
    p.rect(x + 8, by, (w - 90) * 1.0, 7.5, fill=(200, 45, 45))
    p.text(x + w - 76, by - 2, "140 LAUNCHED", F(SANS_B, 8), fill=WHITE)
    p.rect(x + 8, by + 10.5, (w - 90) * 101 / 140.0, 7.5, fill=(70, 130, 210))
    p.text(x + w - 76, by + 8.5, "101 DOWNED", F(SANS_B, 8), fill=WHITE)
    p.text(x + 8, by + 21.5, "HITS AT 27 SITES · DEBRIS AT 13 · MOSCOW CLAIMS 1,017",
           F(SANS_B, 7.2), fill=(170, 185, 215))


# ------------------------------------------------------------- card scenes
def sc_mine(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(216, 200, 168))
    p.poly([(x, y + h * 0.55), (x + w * 0.4, y + h * 0.2),
            (x + w * 0.75, y + h * 0.5), (x + w, y + h * 0.38),
            (x + w, y + h), (x, y + h)], fill=(146, 110, 74))
    p.poly([(x + 26, y + h), (x + 40, y + h * 0.52), (x + 62, y + h * 0.52),
            (x + 72, y + h)], fill=(30, 24, 18))
    p.rect(x + 8, y + h - 20, 26, 11, fill=(40, 40, 46))
    p.rect(x + 28, y + h - 26, 10, 7, fill=(40, 40, 46))
    p.ellipse(x + 11, y + h - 11, 7, 7, fill=(12, 12, 12))
    p.ellipse(x + 27, y + h - 11, 7, 7, fill=(12, 12, 12))


def sc_drone(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(196, 150, 110))
    p.rect(x, y + h * 0.7, w, h * 0.3, fill=(120, 84, 54))
    for hx in (10, 44, 76):
        p.poly([(x + hx, y + h * 0.72), (x + hx + 9, y + h * 0.55),
                (x + hx + 18, y + h * 0.72)], fill=(70, 48, 30))
        p.rect(x + hx + 2, y + h * 0.72, 14, 9, fill=(84, 58, 36))
    dx, dy = x + w * 0.52, y + h * 0.26
    p.line([(dx - 13, dy - 6), (dx + 13, dy + 6)], fill=(30, 30, 36), width=2)
    p.line([(dx - 13, dy + 6), (dx + 13, dy - 6)], fill=(30, 30, 36), width=2)
    p.ellipse(dx - 3, dy - 3, 6, 6, fill=(20, 20, 24))


def sc_storm(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(148, 158, 172))
    rng = random.Random(9)
    for _ in range(46):
        sx, sy = x + rng.uniform(0, w), y + rng.uniform(0, h)
        p.ellipse(sx, sy, 1.8, 1.8, fill=(240, 244, 248))
    px, py = x + w * 0.5, y + h * 0.42
    p.ellipse(px - 30, py - 6, 62, 13, fill=(228, 230, 234))
    p.poly([(px + 18, py - 5), (px + 34, py - 18), (px + 38, py - 5)],
           fill=(200, 204, 210))
    p.poly([(px - 6, py + 1), (px - 20, py + 14), (px + 2, py + 13)],
           fill=(190, 194, 200))
    p.poly([(px - 28, py - 5), (px - 38, py - 14), (px - 34, py - 2)],
           fill=(200, 204, 210))
    for i in range(6):
        p.ellipse(px - 24 + i * 9, py - 3, 3.4, 3.4, fill=(70, 110, 160))


def sc_rocket(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(16, 26, 50))
    stars(p, x + 3, y + 3, w - 6, h * 0.6, 16, seed=21)
    cx = x + w * 0.5
    p.poly([(cx - 8, y + h * 0.62), (cx, y + h * 0.14), (cx + 8, y + h * 0.62)],
           fill=(232, 234, 238))
    p.rect(cx - 8, y + h * 0.5, 16, 12, fill=(200, 60, 40))
    p.poly([(cx - 8, y + h * 0.62), (cx - 15, y + h * 0.78),
            (cx - 8, y + h * 0.72)], fill=(150, 154, 160))
    p.poly([(cx + 8, y + h * 0.62), (cx + 15, y + h * 0.78),
            (cx + 8, y + h * 0.72)], fill=(150, 154, 160))
    p.poly([(cx - 5, y + h * 0.64), (cx, y + h * 0.92), (cx + 5, y + h * 0.64)],
           fill=(250, 170, 50))
    p.poly([(cx - 2.5, y + h * 0.64), (cx, y + h * 0.8),
            (cx + 2.5, y + h * 0.64)], fill=(255, 230, 160))
    p.rect(x + 6, y + h - 8, w - 12, 3, fill=(90, 96, 108))


def sc_capsule(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(168, 200, 226))
    cx, cy = x + w * 0.5, y + h * 0.52
    p.pie(cx - 26, cy - 44, 52, 30, 180, 360, (206, 60, 44))
    p.pie(cx - 26, cy - 44, 52, 30, 180, 360, None) if False else None
    p.line([(cx - 24, cy - 29), (cx - 6, cy - 4)], fill=(60, 60, 66), width=1.2)
    p.line([(cx + 24, cy - 29), (cx + 6, cy - 4)], fill=(60, 60, 66), width=1.2)
    p.line([(cx, cy - 30), (cx, cy - 4)], fill=(60, 60, 66), width=1.2)
    p.poly([(cx - 9, cy - 4), (cx + 9, cy - 4), (cx + 6, cy + 12),
            (cx - 6, cy + 12)], fill=(120, 90, 70))
    p.rect(cx - 6, cy + 12, 12, 4, fill=(80, 62, 48))
    p.poly([(x, y + h), (x + w * 0.3, y + h * 0.8), (x + w * 0.6, y + h),
            ], fill=(110, 140, 96))
    p.poly([(x + w * 0.55, y + h), (x + w * 0.82, y + h * 0.84),
            (x + w, y + h)], fill=(96, 128, 84))


def sc_swiss(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(238, 238, 240))
    p.rect(x + 8, y + 12, 40, 40, fill=(206, 32, 40))
    p.rect(x + 24, y + 20, 8, 24, fill=WHITE)
    p.rect(x + 16, y + 28, 24, 8, fill=WHITE)
    p.rect(x + 58, y + 34, 38, 30, fill=(90, 96, 108))
    p.rect(x + 58, y + 30, 38, 6, fill=(60, 64, 74))
    p.poly([(x + 66, y + 30), (x + 72, y + 12), (x + 88, y + 14),
            (x + 86, y + 30)], fill=WHITE, outline=(150, 150, 150))
    p.text(x + 77, y + 16, "JA", F(SANS_B, 9), fill=(21, 122, 62), anchor="ma")
    p.text(x + 77, y + 68, "54.3% YES", F(SANS_B, 10), fill=INK, anchor="ma")


def sc_tennis(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(52, 122, 66))
    p.rect(x + 8, y + 8, w - 16, h - 16, outline=WHITE, width=1.4)
    p.line([(x + 8, y + h / 2), (x + w - 8, y + h / 2)], fill=WHITE, width=1.2)
    p.rect(x + 8, y + h / 2 - 3, w - 16, 6, fill=(30, 30, 34))
    p.line([(x + w / 2, y + 8), (x + w / 2, y + 26)], fill=WHITE, width=1.2)
    p.line([(x + w / 2, y + h - 26), (x + w / 2, y + h - 8)], fill=WHITE,
           width=1.2)
    p.ellipse(x + w - 30, y + 14, 8, 8, fill=(214, 230, 60))


def sc_f1(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(206, 216, 226))
    p.rect(x, y + h * 0.66, w, h * 0.34, fill=(70, 72, 78))
    p.line([(x, y + h * 0.66), (x + w, y + h * 0.66)], fill=WHITE, width=1.4)
    cy = y + h * 0.58
    p.poly([(x + 12, cy), (x + 30, cy - 4), (x + 52, cy - 5), (x + 62, cy - 13),
            (x + 74, cy - 12), (x + 78, cy - 4), (x + 94, cy)],
           fill=(24, 90, 160))
    p.rect(x + 84, cy - 16, 4, 14, fill=(20, 24, 30))
    p.rect(x + 80, cy - 18, 12, 3.4, fill=(20, 24, 30))
    p.rect(x + 8, cy - 8, 3.4, 9, fill=(20, 24, 30))
    p.ellipse(x + 58, cy - 15, 8, 8, fill=(240, 200, 60))
    p.ellipse(x + 18, cy - 3, 15, 15, fill=(14, 14, 16))
    p.ellipse(x + 68, cy - 3, 15, 15, fill=(14, 14, 16))
    p.ellipse(x + 22.5, cy + 1.5, 6, 6, fill=(120, 124, 130))
    p.ellipse(x + 72.5, cy + 1.5, 6, 6, fill=(120, 124, 130))


def sc_medal(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(240, 234, 218))
    cx = x + w / 2
    p.poly([(cx - 15, y + 4), (cx - 4, y + 4), (cx - 8, y + 34),
            (cx - 17, y + 34)], fill=(176, 32, 32))
    p.poly([(cx + 4, y + 4), (cx + 15, y + 4), (cx + 17, y + 34),
            (cx + 8, y + 34)], fill=(28, 94, 178))
    p.ellipse(cx - 17, y + 30, 34, 34, fill=(216, 168, 44),
              outline=(160, 120, 26), width=1.4)
    p.text(cx, y + 38, "★", F(SERIF_B, 17), fill=(140, 102, 20), anchor="ma")


CARD_SCENES = [sc_mine, sc_drone, sc_storm, sc_rocket, sc_capsule, sc_swiss,
              sc_tennis, sc_f1, sc_medal]


# ------------------------------------------------------------ hero / cards
def hero(p, x, y, w, h, num, scene_fn, kicker, chip_label, headline, body,
         why, sources):
    p.rect(x, y, w, h, fill=CARD, outline=LINE, width=1)
    sh = 78
    scene_fn(p, x + 1, y + 1, w - 2, sh)
    p.rect(x + 1, y + 1, w - 2, sh, outline=LINE, width=1)
    p.ellipse(x + 8, y + 8, 19, 19, fill=WHITE)
    p.text(x + 17.5, y + 12.5, str(num), F(SANS_B, 10.5), fill=NAVY,
           anchor="ma")
    ty = y + sh + 6
    p.text(x + 9, ty, kicker, F(SANS_B, 9.5), fill=RED)
    chip(p, x + w - 8, ty - 1, chip_label)
    ty += 14
    hf = fit_font(p, headline, SERIF_B, 22, w - 18)
    for ln in wrap(p, headline, hf, w - 18)[:2]:
        p.text(x + 9, ty, ln, hf, fill=INK)
        ty += 24
    ty += 1
    bf = F(SANS, 13)
    for ln in wrap(p, body, bf, w - 18)[:3]:
        p.text(x + 9, ty, ln, bf, fill=(40, 40, 46))
        ty += 15.2
    ty += 2
    wf = F(SANS, 9.8)
    wl = wrap(p, "WHY " + why, wf, w - 18)
    if wl:
        p.text(x + 9, ty, "WHY", F(SANS_B, 9.8), fill=RED)
        rest = " ".join(wl)[3:].strip()
        p.text(x + 9 + p.tw("WHY ", F(SANS_B, 9.8)), ty, rest, wf,
               fill=(40, 40, 46))
        ty += 12.5
    p.text(x + 9, ty, "SOURCES " + sources, F(SANS, 9.2), fill=GREY)


def card(p, x, y, w, h, num, scene_fn, kicker, chip_label, headline, body,
         overlay):
    p.rect(x, y, w, h, fill=CARD, outline=LINE, width=1)
    sw = 102
    scene_fn(p, x + 1, y + 1, sw, h - 2)
    ow = p.tw(overlay, F(SANS_B, 9.5)) + 9
    p.rect(x + 1, y + h - 17, ow, 16, fill=NAVY2)
    p.text(x + 5, y + h - 14.5, overlay, F(SANS_B, 9.5), fill=WHITE)
    p.ellipse(x + 5, y + 5, 16, 16, fill=WHITE)
    p.text(x + 13, y + 8.5, str(num), F(SANS_B, 9), fill=NAVY, anchor="ma")
    tx = x + sw + 9
    tw_ = w - sw - 16
    p.text(tx, y + 6, kicker, F(SANS_B, 8.2), fill=RED)
    chip(p, x + w - 6, y + 5, chip_label)
    hf = F(SERIF_B, 17)
    ty = y + 20
    for ln in wrap(p, headline, hf, tw_)[:2]:
        p.text(tx, ty, ln, hf, fill=INK)
        ty += 19.5
    ty += 1
    bf = F(SANS, 12)
    for ln in wrap(p, body, bf, tw_)[:2]:
        p.text(tx, ty, ln, bf, fill=(40, 40, 46))
        ty += 14


# ------------------------------------------------------------ mini scenes
def sc_senate(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(238, 240, 244))
    cx, cy = x + w / 2, y + h - 1
    rx, ry = w * 0.32, h - 4
    parts = [(52, (60, 150, 70)), (134, (47, 110, 180)),
             (116, (200, 40, 40)), (48, (150, 150, 150))]
    a = 180.0
    for seats, col in parts:
        da = seats / 350.0 * 180.0
        p.pie(cx - rx, cy - ry, 2 * rx, 2 * ry, a, a + da, col)
        a += da
    p.pie(cx - rx * 0.5, cy - ry * 0.5, rx, ry, 180, 360, (238, 240, 244))


def sc_talks(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(24, 38, 66))
    for fx in (x + w * 0.16, x + w * 0.66):
        p.line([(fx, y + 3), (fx, y + h - 2)], fill=(200, 205, 215), width=1.4)
        p.rect(fx, y + 3, 24, 11, fill=WHITE)
        p.rect(fx, y + 5.5, 24, 2.4, fill=(28, 94, 178))
        p.rect(fx, y + 9.6, 24, 2.4, fill=(28, 94, 178))
        p.ellipse(fx + 10.4, y + 6.4, 3.4, 3.4, fill=(28, 94, 178))
    cx = x + w * 0.5
    p.line([(cx - 6, y + 5), (cx + 6, y + h - 5)], fill=RED, width=2.4)
    p.line([(cx - 6, y + h - 5), (cx + 6, y + 5)], fill=RED, width=2.4)


def sc_f2(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(206, 216, 226))
    p.rect(x, y + h - 6, w, 6, fill=(70, 72, 78))
    cy = y + h - 8
    p.poly([(x + w * 0.3, cy), (x + w * 0.42, cy - 4), (x + w * 0.56, cy - 5),
            (x + w * 0.62, cy - 11), (x + w * 0.7, cy - 10),
            (x + w * 0.74, cy - 3), (x + w * 0.82, cy)], fill=(24, 90, 160))
    p.rect(x + w * 0.76, cy - 13, 3.4, 11, fill=(20, 24, 30))
    p.rect(x + w * 0.73, cy - 15, 10, 3, fill=(20, 24, 30))
    p.ellipse(x + w * 0.36, cy - 3, 10, 10, fill=(14, 14, 16))
    p.ellipse(x + w * 0.64, cy - 3, 10, 10, fill=(14, 14, 16))


def sc_robot(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(238, 238, 240))
    cx = x + w / 2
    p.line([(cx, y + 1.5), (cx, y + 5)], fill=INK, width=1.2)
    p.ellipse(cx - 1.6, y + 0.4, 3.2, 3.2, fill=RED)
    p.rrect(cx - 9, y + 5, 18, 10.5, 3, fill=WHITE, outline=INK, width=1.2)
    p.ellipse(cx - 5.4, y + 8.6, 3, 3, fill=NAVY)
    p.ellipse(cx + 2.4, y + 8.6, 3, 3, fill=NAVY)
    p.rect(cx - 11, y + 16.5, 22, 5.5, fill=(90, 96, 108))
    p.line([(cx - 11, y + 18), (cx - 16, y + 20.5)], fill=INK, width=1.6)
    p.line([(cx + 11, y + 18), (cx + 16, y + 20.5)], fill=INK, width=1.6)


def sc_flag(p, x, y, w, h):
    sh = h / 13.0
    for i in range(13):
        p.rect(x, y + i * sh, w, sh + 0.6,
               fill=(176, 32, 32) if i % 2 == 0 else WHITE)
    cw, chh2 = w * 0.42, sh * 7
    p.rect(x, y, cw, chh2, fill=(24, 38, 66))
    for r in range(3):
        for c in range(5):
            p.ellipse(x + 4 + c * (cw - 8) / 4 - 1.1,
                      y + 2.5 + r * (chh2 - 5) / 2 - 1.1, 2.2, 2.2, fill=WHITE)


def sc_pitch(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(52, 122, 66))
    p.rect(x + 5, y + 3, w - 10, h - 6, outline=WHITE, width=1.1)
    cx, cy = x + w / 2, y + h / 2
    p.line([(cx, y + 3), (cx, y + h - 3)], fill=WHITE, width=1)
    p.ellipse(cx - 6.5, cy - 6.5, 13, 13, outline=WHITE, width=1.1)
    p.ellipse(cx + 15, cy - 2.2, 4.4, 4.4, fill=WHITE)


TILE_SCENES = [sc_senate, sc_talks, sc_f2, sc_robot, sc_flag, sc_pitch]


def tile(p, x, y, w, h, num, scene_fn, headline, body):
    p.rect(x, y, w, h, fill=CARD, outline=LINE, width=1)
    scene_fn(p, x + 1, y + 1, w - 2, 22)
    p.rect(x + 1, y + 1, w - 2, 22, outline=LINE, width=1)
    p.ellipse(x + 5, y + 5, 16, 16, fill=WHITE)
    p.text(x + 13, y + 8.5, str(num), F(SANS_B, 9), fill=NAVY, anchor="ma")
    hf = F(SERIF_B, 15)
    ty = y + 26
    for ln in wrap(p, headline, hf, w - 12)[:2]:
        p.text(x + 6, ty, ln, hf, fill=INK)
        ty += 17
    p.text(x + 6, y + 58, body, F(SANS, 10.5), fill=(40, 40, 46))


# ------------------------------------------------------------------- map
CONTINENTS = [
    [(8, 30), (30, 15), (70, 10), (95, 16), (100, 30), (88, 44), (92, 58),
     (78, 66), (70, 60), (64, 74), (52, 79), (40, 71), (30, 63), (18, 51),
     (8, 41)],
    [(58, 75), (72, 73), (81, 85), (77, 105), (65, 111), (54, 97), (50, 85)],
    [(148, 24), (166, 15), (186, 17), (193, 29), (183, 39), (173, 35),
     (167, 43), (157, 39), (149, 33)],
    [(152, 49), (176, 43), (197, 49), (201, 67), (191, 89), (173, 97),
     (159, 81), (150, 63)],
    [(193, 17), (230, 11), (272, 15), (293, 27), (285, 41), (263, 39),
     (253, 53), (237, 51), (229, 37), (211, 31), (197, 31)],
    [(238, 59), (253, 57), (259, 67), (245, 69), (237, 65)],
    [(268, 73), (293, 71), (301, 83), (289, 95), (273, 91), (265, 83)],
]
PINS = [  # (story no, map-x, map-y)
    (1, 152, 34), (2, 199, 41), (3, 188, 24), (4, 219, 40), (5, 172, 58),
    (6, 46, 30), (7, 63, 45), (8, 257, 29), (9, 165, 26), (10, 176, 30),
    (11, 210, 48), (12, 291, 87), (13, 138, 42), (14, 200, 58),
    (15, 232, 30), (16, 268, 24), (17, 30, 18), (18, 180, 46),
]


def world_map(p, x, y, w, h):
    p.rect(x, y, w, h, fill=(196, 216, 230))
    sx, sy = w / 330.0, h / 112.0
    land = (110, 148, 96)
    for cont in CONTINENTS:
        pts = [(x + px * sx, y + py * sy) for px, py in cont]
        p.poly(pts, fill=land)
    for num, px, py in PINS:
        cx, cy = x + px * sx, y + py * sy
        p.ellipse(cx - 6.25, cy - 6.25, 12.5, 12.5, fill=RED, outline=WHITE,
                  width=1.1)
        p.text(cx, cy - 4.0, str(num), F(SANS_B, 7.5), fill=WHITE,
               anchor="ma")


# ------------------------------------------------------------------ build
def build(path):
    img = Image.new("RGB", (W * S, H * S), PAPER)
    p = P(img)
    MX, MW = 14, W - 28

    # strap
    p.rect(0, 0, W, 26, fill=NAVY)
    p.text(16, 6, "THE WORLD IN ONE DAY", F(SANS_B, 12.5), fill=WHITE)
    counts = "45 DATED STORIES · 10 REGIONS · 14 FIELDS · 18 DRAWN SCENES"
    p.text(W - 16, 7.5, counts, F(SANS, 10.5), fill=(190, 205, 235),
           anchor="ra")

    # masthead
    title = "Sunday 29 November 2026"
    mf = fit_font(p, title, SERIF_B, 63, MW)
    p.text(W / 2, 33, title, mf, fill=NAVY2, anchor="ma")
    p.line([(MX, 95), (W - MX, 95)], fill=NAVY, width=2)

    # ticker
    p.rect(0, 99, W, 24, fill=RED)
    ticks = ["Spain's right wins; Sánchez concedes",
             "Iran claims mines hit tankers",
             "Zelensky offers front-line ceasefire"]
    for i, t in enumerate(ticks):
        cx = W * (i + 0.5) / 3
        p.text(cx, 105, "● " + t, F(SANS_B, 11.5), fill=WHITE, anchor="ma")

    # heroes
    hy, hh = 129, 203
    colw, gap = 326, 9
    hero(p, MX, hy, colw, hh, 1, scene_spain, "MADRID · ELECTION RESULT",
         "OFFICIAL", "Spain's right wins majority",
         "PP 134, Vox 52, Socialists 116, nearly all counted. Sánchez "
         "concedes; turnout 79.56%, the highest since 1982.",
         "Far right nears government, a first since Franco",
         "Interior Ministry · Reuters · AP")
    hero(p, MX + colw + gap, hy, colw, hh, 2, scene_hormuz,
         "STRAIT OF HORMUZ · WAR AT SEA", "CLAIM", "Iran: mines hit tankers",
         "Guards claim a supertanker blew up off Khasab; two more burned "
         "by evening. No ship named; nothing confirmed.",
         "The strait is the Gulf's only exit to the open sea",
         "IRGC via Tasnim · IRIB · Xinhua")
    hero(p, MX + 2 * (colw + gap), hy, colw, hh, 3, scene_ukraine,
         "KYIV · WAR IN UKRAINE", "REPORTED", "Zelensky offers a ceasefire",
         "Ready to 'stop where we are… a very big compromise', he tells "
         "Al Jazeera. Kyiv: 101 of 140 drones downed.",
         "Moscow says Europe is hindering peace",
         "Al Jazeera · Ukraine Air Force · Reuters")

    # pictured cards 3x3
    cards = [
        ("KOHLU, PAKISTAN · ATTACK", "CONFIRMED", "Gunmen kill 11 coal miners",
         "Taken from a coal mine in the southwest and shot; no claim yet.",
         "11 KILLED"),
        ("W. KORDOFAN, SUDAN · WAR", "REPORTED", "Drones kill 14 civilians",
         "Eight died in a car, six at a market eatery; monitors blame the army.",
         "14 KILLED"),
        ("UNITED STATES · WEATHER", "REPORTED", "Storms hit US holiday return",
         "Snow and rain delay thousands of flights on Sunday's trip home.",
         "1,000s LATE"),
        ("CAPE CANAVERAL · SPACE", "OFFICIAL", "Cargo ship heads to ISS",
         "Falcon 9 lifts Cygnus XL, about 5 tonnes; capture 1 Dec.",
         "15:47 UTC"),
        ("INNER MONGOLIA · SPACE", "CONFIRMED", "Shenzhou-23 crew lands",
         "Down at 21:21 UTC, with Hong Kong's first astronaut aboard.",
         "21:21 UTC"),
        ("SWITZERLAND · REFERENDUM", "OFFICIAL", "Swiss ease arms exports",
         "54.3% yes on a 48% turnout; a curb on loud fireworks passes too.",
         "54.3% YES"),
        ("BOLOGNA · TENNIS", "CONFIRMED", "Italy win 4th Davis Cup",
         "Musetti and Vavassori won the deciding doubles 6–2, 7–5.",
         "ITALY 2–1"),
        ("LUSAIL · FORMULA 1", "CONFIRMED", "Antonelli wins in Qatar",
         "Debris costs Russell the lead; a 10th win of the year for him.",
         "31.476s"),
        ("SYDNEY · HONOURS", "OFFICIAL", "Bondi hero honoured",
         "Ahmed Al-Ahmed gets Australia's top civilian bravery award.",
         "TOP HONOUR"),
    ]
    cy0, chh = 338, 98
    for i, (kick, chl, head, body, ov) in enumerate(cards):
        cx = MX + (i % 3) * (colw + gap)
        cyy = cy0 + (i // 3) * (chh + 6)
        card(p, cx, cyy, colw, chh, i + 4, CARD_SCENES[i], kick, chl, head,
             body, ov)

    # pictured mini-tile band (stories 13-18, promoted from ALSO/MORE)
    tiles = [
        ("Spain's right takes the Senate", "Upper house too · El País"),
        ("Unity talks end, no deal", "Netanyahu–Eisenkot talks"),
        ("F2: Dunne wins in Qatar", "Leads the title by 6 · FIA F2"),
        ("Samsung's first humanoid robot", "First humanoid · Reuters"),
        ("Trump celebrates Sánchez's defeat", "Cheers result · The Times"),
        ("Roma 4–0 Monza; Napoli held 0–0", "Serie A on Sunday · AP"),
    ]
    tw0, th0, tgap = 161, 71, 6
    for i, (head, body) in enumerate(tiles):
        tile(p, MX + i * (tw0 + tgap), 648, tw0, th0, i + 13,
             TILE_SCENES[i], head, body)

    # numbers strip
    ny = 723
    p.rect(0, ny, W, 40, fill=NAVY2)
    stats = [("186", "OF 350 SEATS, PP + VOX"), ("79.56%", "SPAIN TURNOUT, BEST SINCE 1982"),
             ("140", "DRONES LAUNCHED AT UKRAINE"), ("101", "DOWNED, SAYS KYIV"),
             ("11", "COAL MINERS SHOT DEAD"), ("2–1", "ITALY'S 4TH DAVIS CUP IN A ROW")]
    for i, (num, lab) in enumerate(stats):
        cx = MX + i * (MW / 6)
        p.text(cx + 4, ny + 5, num, F(SERIF_B, 19), fill=WHITE)
        p.text(cx + 4, ny + 27, lab, F(SANS_B, 7.3), fill=(170, 190, 220))

    # region bar
    by = 766
    regions = [("Europe", 13, (28, 94, 178)), ("Middle East", 10, (198, 118, 28)),
               ("E. Europe", 3, (150, 60, 60)), ("E. Asia", 4, (84, 138, 88)),
               ("SE Asia", 3, (36, 148, 148)), ("Oceania", 3, (196, 156, 44)),
               ("Africa", 2, (168, 88, 138)), ("N. America", 2, (88, 88, 158)),
               ("C. Asia", 2, (118, 168, 78)), ("S. Asia", 1, (198, 78, 118)),
               ("Space", 1, (56, 56, 92)), ("Global", 1, (118, 118, 118))]
    bx = MX
    for name, n, col in regions:
        segw = MW * n / 45.0
        p.rect(bx, by, segw - 1.5, 17, fill=col)
        lab = "%s %d" % (name, n) if segw >= 62 else str(n)
        p.text(bx + segw / 2, by + 4.5, lab, F(SANS_B, 7.8), fill=WHITE,
               anchor="ma")
        bx += segw

    # timeline
    ty = 790
    p.text(MX, ty, "TIMELINE (UTC)", F(SANS_B, 9), fill=NAVY)
    tl_x0, tl_x1, tl_y = 108, W - MX, ty + 8
    p.line([(tl_x0, tl_y), (tl_x1, tl_y)], fill=GREY, width=1.2)
    points = [(2.55, "02:33 Bondi award"), (11.08, "11:05 Hormuz claim"),
              (13.0, "13:00 OPEC+ opens"), (15.78, "15:47 Cygnus off"),
              (19.0, "19:00 Spain polls close"), (21.35, "21:21 Shenzhou lands"),
              (23.43, "23:26 Sánchez concedes")]
    for i, (hr, lab) in enumerate(points):
        px = tl_x0 + (tl_x1 - tl_x0) * hr / 24.0
        p.ellipse(px - 2.6, tl_y - 2.6, 5.2, 5.2, fill=RED)
        ly = tl_y - 14 if i % 2 == 0 else tl_y + 5
        if i == len(points) - 1:
            p.text(tl_x1, ly, lab, F(SANS, 7.8), fill=INK, anchor="ra")
        elif i == 0:
            p.text(px - 30, ly, lab, F(SANS, 7.8), fill=INK, anchor="ma")
        else:
            p.text(px, ly, lab, F(SANS, 7.8), fill=INK, anchor="ma")

    # bottom section
    sy = 817
    p.line([(MX, sy - 4), (W - MX, sy - 4)], fill=LINE, width=1)
    # left: map + date check
    p.text(MX, sy, "WHERE IT HAPPENED", F(SANS_B, 10.5), fill=NAVY)
    p.text(MX + 168, sy + 1.5, "PINS = PICTURES 01–18", F(SANS, 8), fill=GREY)
    world_map(p, MX, sy + 13, 330, 68)
    dy = sy + 86
    p.rect(MX, dy, 330, 82, fill=(250, 240, 232), outline=RED, width=1.2)
    p.text(MX + 8, dy + 5, "DATE CHECK", F(SANS_B, 9.5), fill=RED)
    p.text(MX + 322, dy + 6, "ONLY 29 NOVEMBER IS ON THIS PAGE", F(SANS_B, 7.6),
           fill=GREY, anchor="ra")
    dcf = F(SANS, 8.3)
    dlines = [
        ("IN", "Every story happened, or was first reported, on Sunday 29 Nov 2026 (UTC)."),
        ("LEFT OUT", "Saturday's finals: Palmeiras' Libertadores win; Alavés 2–1 Real Madrid. Duterte's ICC trial opens Mon 30 Nov."),
        ("OUTLETS", "Every story names its outlets; figures match wherever they appear."),
    ]
    dyy = dy + 17.5
    for tag, txt in dlines:
        p.text(MX + 8, dyy, tag, F(SANS_B, 8.3), fill=RED)
        for ln in wrap(p, txt, dcf, 330 - 70):
            p.text(MX + 62, dyy, ln, dcf, fill=(40, 40, 46))
            dyy += 9.6
        dyy += 1.5

    # middle: ALSO
    ax = MX + 338
    p.text(ax, sy, "ALSO ON SUNDAY", F(SANS_B, 10.5), fill=NAVY)
    also = [
        (19, "Arsenal 2–2 Man City; late penalty row", "Guardian"),
        (20, "Everton 1–1 Liverpool in the 249th derby", "Reuters"),
        (21, "Barça rout Deportivo 5–1; Raphinha hat-trick", "AP"),
        (22, "Como 3–0 Juventus; Kolo Muani off in 5'", "Football Italia"),
        (23, "Leverkusen win 2–1 at Dortmund, a first loss", "AP"),
        (24, "OPEC+ holds output; 2027 quotas wait to June", "Reuters"),
        (25, "Gaza: 2 killed Sunday; 1,723 since ceasefire", "Xinhua"),
        (26, "Myanmar: 49 dead in Sat strikes, filed Sun", "Reuters"),
        (27, "Kunar: UNICEF speaks — 10 dead, 110 hurt", "UNICEF"),
        (28, "Beijing: reunification 'cannot be stopped'", "Reuters"),
        (29, "Victoria: Wilson's first day, 50 seats safe", "AAP"),
        (30, "Christchurch: NZ lead India by 243, day 3", "ESPNcricinfo"),
    ]
    ay = sy + 12
    for num, txt, out in also:
        p.text(ax, ay, str(num), F(SANS_B, 9.8), fill=NAVY)
        p.text(ax + 20, ay, txt, F(SANS, 9.8), fill=INK)
        ay += 11.5

    # right: MORE
    rx = MX + 676
    p.text(rx, sy, "MORE DATED STORIES", F(SANS_B, 10.5), fill=NAVY)
    p.text(rx + 158, sy + 1.5, "EACH WITH ITS OUTLET", F(SANS, 8), fill=GREY)
    more = [
        (31, "Ukraine: ≥6 killed, 20+ hurt in regions", "AP"),
        (32, "Russia claims 1,017 drones downed", "Russian MoD"),
        (33, "MSF: WHO calls clinic attacks 'outrageous'", "MSF"),
        (34, "Philippines protests China survey ship", "Reuters"),
        (35, "Indonesia: minister explains Papua stop", "detikNews"),
        (36, "Newcastle 1–0 Brighton; Spurs 2–0", "LiveScore"),
        (37, "Bournemouth 2–1 Fulham, 11th straight win", "Guardian"),
        (38, "Marseille 2–0 Auxerre; Freiburg 2–2", "LiveScore"),
        (39, "Hamas accuses Board of Peace of delay", "Xinhua"),
        (40, "EU condemns Gaza ceasefire violations", "Muslim News"),
        (41, "Israel kills 2 in S. Syria; 1 in Lebanon", "Muslim News"),
        (42, "Iran urges US timetable on Lebanon", "Muslim News"),
        (43, "Taiwan: Shen back to teaching; KMT review", "Reuters"),
        (44, "India inflation warning stands: 7.2–8.2%", "Reuters"),
        (45, "DR Congo: Ebola vaccine trials start Mon", "Reuters"),
    ]
    my = sy + 12
    for num, txt, out in more:
        p.text(rx, my, str(num), F(SANS_B, 9.1), fill=NAVY)
        line = txt + "  "
        p.text(rx + 19, my, line, F(SANS, 9.1), fill=INK)
        ox = rx + 19 + p.tw(line, F(SANS, 9.1))
        p.text(ox, my, "· " + out, F(SANS, 9.1), fill=GREY)
        my += 10.6

    # footer legend
    fy = sy + 176
    p.line([(MX, fy - 5), (W - MX, fy - 5)], fill=LINE, width=1)
    legend = [("OFFICIAL", "an authority's own word or count"),
              ("CONFIRMED", "two or more outlets"),
              ("REPORTED", "one outlet or unnamed sources"),
              ("CLAIM", "one side's word, unverified")]
    lx = MX + 26
    for tag, defin in legend:
        p.text(lx, fy + 2, tag, F(SANS_B, 8.6), fill=CHIP[tag])
        lx += p.tw(tag, F(SANS_B, 8.6)) + 4
        p.text(lx, fy + 2, defin + "   ·   ", F(SANS, 8.6), fill=GREY)
        lx += p.tw(defin + "   ·   ", F(SANS, 8.6))
    p.text(W / 2, fy + 18,
           "One page for one day: Sunday 29 Nov 2026 (UTC). Scenes are simple "
           "drawings, not photographs. Sources are named beside each story.",
           F(SANS, 8.4), fill=GREY, anchor="ma")

    img = img.resize((W, H), Image.LANCZOS)
    img.save(path, optimize=True)
    return path


if __name__ == "__main__":
    build(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png"))
    print("rendered entry.png")
