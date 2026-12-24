# -*- coding: utf-8 -*-
"""الغلاف وصفحات افتتاح الأجزاء: رسوم فنية أصلية مولّدة برمجياً (SVG)؛ لا نصوص فيها، والعناوين تُضاف في التصميم."""
from fig_base import *
import math, random

H = 1414


def base(f, accent=GOLD, density=0.14):
    f.add(f'<rect width="1000" height="{H}" fill="url(#g_bg)"/>')
    pattern_field(f, -20, -20, 1040, H + 40, 78, accent, density, 1.0)
    f.add(f'<rect width="1000" height="{H}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-opacity=".7" transform="translate(28,28) scale(.944,.9604)"/>')


def frame(f):
    for k, (x, y) in enumerate([(28, 28), (972, 28), (28, H - 28), (972, H - 28)]):
        f.add(rosette(x, y, 34, 8, GOLD, 1.5, .9, 2))


def stars(f, n, seed, y0=0, y1=H, col=IVORY):
    r = random.Random(seed)
    for _ in range(n):
        f.add(circle(r.uniform(40, 960), r.uniform(y0, y1), r.uniform(.7, 2.2), col, None, 1, r.uniform(.2, .8)))


def fa(key, caption="", note=""):
    return fig(key, H, caption, note, bg="none")


@fa("cover_art")
def _(f):
    base(f, GOLD, .10); stars(f, 140, 1)
    cx, cy = 500, 880
    f.add(glow(cx, cy, 520), glow(cx, cy, 300, "_b"))
    for r in (390, 355, 330): f.add(circle(cx, cy, r, "none", GOLD, 1.5 if r != 355 else 3, .75))
    f.add(rosette(cx, cy, 340, 16, GOLD, 1.8, .85, 3))
    rnd = random.Random(5)
    nodes = []
    for _ in range(70):
        a = rnd.uniform(0, 2 * math.pi); r = 230 * math.sqrt(rnd.random())
        nodes.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    for i, a in enumerate(nodes):
        for b in nodes[i + 1:]:
            if math.dist(a, b) < 72: f.add(line(*a, *b, TEAL, 1.2, op=.55))
    for (x, y) in nodes: f.add(circle(x, y, 3.8, IVORY, None, 1, .9))
    f.add(glow(cx, cy, 120, ""), circle(cx, cy, 16, IVORY, None, 1, .95))
    for k in range(8):
        a = math.radians(k * 45 + 22.5)
        f.add(line(cx + 100 * math.cos(a), cy + 100 * math.sin(a), cx + 345 * math.cos(a), cy + 345 * math.sin(a), GOLD, 1, op=.35))
    for k, amp in enumerate([30, 22, 14]):
        f.add(polyline(sine_pts(60, 940, 1290 - k * 22, amp, 5 + k * 2, 300), GOLD if k == 0 else TEAL, 2, .7 - k * .15))
    frame(f)


def part_art(key, motif):
    @fa(key)
    def _(f):
        random.seed(hash(key) % 1000)
        col = {"p1": TEAL, "p2": BLUE, "p3": VIOLET, "p4": GOLD, "p5": GREEN, "p6": ORANGE, "p7": ROSE}[key[:2]]
        base(f, col, .12); stars(f, 90, hash(key) % 50 + 2)
        cx, cy = 500, 900
        f.add(glow(cx, cy, 460), glow(cx, cy, 300, {"p1": "_t", "p2": "_b", "p5": "_t", "p7": "_r"}.get(key[:2], "")))
        f.add(rosette(cx, cy, 330, 12, col, 1.6, .7, 3), circle(cx, cy, 345, "none", GOLD, 2.5, .7))
        motif(f, cx, cy, col)
        frame(f)


def m1(f, cx, cy, col):
    rnd = random.Random(2)
    for k in range(36):
        a = rnd.uniform(0, 2 * math.pi); r = 210 * math.sqrt(rnd.random())
        x, y = cx + r * math.cos(a), cy + r * math.sin(a); rr = rnd.uniform(18, 38)
        f.add(circle(x, y, rr, col, col, 1.5, .15), circle(x + 4, y + 3, rr * .35, GOLD, None, 1, .6))
    for rad, rot in ((120, 0), (190, 40)): f.add(ellipse(cx, cy, rad * 1.5, rad * .6, "none", GOLD, 1.5, 1, rot))


def m2(f, cx, cy, col):
    rnd = random.Random(4); pts = []
    for _ in range(90):
        a = rnd.uniform(0, 2 * math.pi); r = 240 * math.sqrt(rnd.random()); pts.append((cx + r * math.cos(a), cy + r * math.sin(a) * .9))
    for i, a in enumerate(pts):
        for b in pts[i + 1:]:
            if math.dist(a, b) < 62: f.add(line(*a, *b, col, 1.2, op=.5))
    for p in pts: f.add(circle(*p, 3.6, IVORY, None, 1, .85))
    for _ in range(5): f.add(glow(*rnd.choice(pts), 40, "_b"))


def m3(f, cx, cy, col):
    for k in range(9):
        f.add(polyline(sine_pts(170, 830, cy - 190 + k * 48, 20 + (k % 3) * 8, 2 + k * 1.5, 320, k), col if k % 2 else GOLD, 2.2, .85))
    f.add(circle(cx, cy, 200, "none", GOLD, 1.2, .5, "5 6"))


def m4(f, cx, cy, col):
    for i in range(14):
        for j in range(14):
            x = cx - 230 + i * 35; y = cy - 230 + j * 35
            d = math.dist((x, y), (cx, cy))
            if d < 250: f.add(rect(x - 11, y - 11, 22, 22, col, GOLD, 1, 3, max(.05, .75 - d / 340)))
    f.add(circle(cx, cy, 55, "none", IVORY, 2, .9), glow(cx, cy, 70))


def m5(f, cx, cy, col):
    for k in range(1, 8):
        f.add(circle(cx - 90, cy, k * 32, "none", TEAL, 1.5, .8), circle(cx + 90, cy, k * 32, "none", GOLD, 1.5, .8))
    f.add(circle(cx - 90, cy, 10, TEAL, None), circle(cx + 90, cy, 10, GOLD, None))


def m6(f, cx, cy, col):
    # قوس إسلامي مدبّب ونجمة وهلال
    arch = f"M{cx-170},{cy+210} L{cx-170},{cy-40} Q{cx-170},{cy-150} {cx},{cy-250} Q{cx+170},{cy-150} {cx+170},{cy-40} L{cx+170},{cy+210}"
    f.add(path(arch, stroke=GOLD, sw=4), path(arch.replace(str(cx - 170), str(cx - 140)).replace(str(cx + 170), str(cx + 140)), stroke=col, sw=2, op=.8))
    f.add(star(cx, cy - 10, 80, 46, 8, stroke=GOLD, sw=2.5, fill=GOLD, fop=.12), circle(cx, cy - 10, 32, "none", IVORY, 2))
    f.add(path(f"M{cx+25},{cy-140} A40,40 0 1,0 {cx+25},{cy-60} A32,32 0 1,1 {cx+25},{cy-140}", fill=GOLD, stroke=None, fop=.9))
    for k in range(5): f.add(polyline(sine_pts(cx - 130, cx + 130, cy + 130 + k * 14, 4, 6, 100), col, 1.2, .5))


def m7(f, cx, cy, col):
    for k in range(48):
        a = math.radians(k * 7.5)
        f.add(line(cx + 60 * math.cos(a), cy + 60 * math.sin(a), cx + (250 if k % 2 else 200) * math.cos(a), cy + (250 if k % 2 else 200) * math.sin(a), col if k % 2 else GOLD, 1.2, op=.6))
    for r in (60, 130, 200): f.add(circle(cx, cy, r, "none", GOLD, 1.5, .6))
    f.add(poly([(cx + 80 * math.cos(math.radians(60 * i)), cy + 80 * math.sin(math.radians(60 * i))) for i in range(6)], "none", IVORY, 2.5), glow(cx, cy, 70))


for i, m in enumerate([m1, m2, m3, m4, m5, m6, m7], 1):
    part_art(f"p{i}_art", m)


@fig("divider", 40, "", "", bg="none")
def _(f):
    f.add(line(80, 20, 420, 20, GOLD, 1.5, op=.7), line(580, 20, 920, 20, GOLD, 1.5, op=.7))
    f.add(star(500, 20, 18, 9, 8, stroke=GOLD, sw=2, fill=GOLD, fop=.3), circle(455, 20, 3, GOLD, None), circle(545, 20, 3, GOLD, None))


@fig("chap_orn", 110, "", "", bg="none")
def _(f):
    f.add(line(60, 55, 440, 55, GOLD, 1.5, op=.8), line(560, 55, 940, 55, GOLD, 1.5, op=.8))
    f.add(rosette(500, 55, 42, 12, GOLD, 1.6, .95, 2), circle(500, 55, 5, GOLD, None))
