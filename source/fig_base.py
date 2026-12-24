# -*- coding: utf-8 -*-
"""أدوات رسم موحّدة. كل شكل: خلفية SVG بلا نصوص + تسميات HTML عربية تُركَّب لاحقاً في التصميم
(حتى يصحّ اتصال الحروف العربية واتجاه النص)."""
import math, re

BLACK = "#0B0D12"; NAVY = "#101D32"; NAVY2 = "#1A2D4D"; GOLD = "#D6B46A"; IVORY = "#F3EEE3"; GREY = "#A9AFBD"
TEAL = "#5FB3B3"; ROSE = "#D07A72"; BLUE = "#6FA3D8"; GREEN = "#8DB87A"; VIOLET = "#9B8AD0"; ORANGE = "#E0A060"
W = 1000
MM_PER_UNIT = 0.17      # العرض 170 مم = 1000 وحدة
PT_UNITS = 0.3528 / MM_PER_UNIT   # كم وحدة تساوي 1 pt

FIGS = {}


class Fig:
    def __init__(s, key, h, caption, note="رسم توضيحي", bg="panel", w=W):
        s.key, s.h, s.caption, s.note, s.bg, s.w = key, h, caption, note, bg, w
        s.parts, s.labels = [], []

    def add(s, *frags):
        s.parts.extend(frags); return s

    def label(s, x, y, text, w=200, size=8.5, color=IVORY, align="c", bold=False, font="sans", bg=None):
        s.labels.append(dict(x=x, y=y, t=text, w=w, size=size, color=color, align=align, bold=bold, font=font, bg=bg))
        return s

    def svg(s, with_bg=True):
        d = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}">
<defs>
<linearGradient id="g_bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{BLACK}"/></linearGradient>
<radialGradient id="g_glow"><stop offset="0" stop-color="{GOLD}" stop-opacity=".55"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
<radialGradient id="g_glow_t"><stop offset="0" stop-color="{TEAL}" stop-opacity=".5"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
<radialGradient id="g_glow_b"><stop offset="0" stop-color="{BLUE}" stop-opacity=".5"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
<radialGradient id="g_glow_r"><stop offset="0" stop-color="{ROSE}" stop-opacity=".5"/><stop offset="1" stop-color="{ROSE}" stop-opacity="0"/></radialGradient>
<linearGradient id="g_gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F0D590"/><stop offset="1" stop-color="#A8832F"/></linearGradient>
</defs>'''
        if with_bg and s.bg == "panel":
            d += f'<rect width="{s.w}" height="{s.h}" rx="14" fill="url(#g_bg)"/>'
            d += f'<rect x="6" y="6" width="{s.w-12}" height="{s.h-12}" rx="10" fill="none" stroke="{GOLD}" stroke-opacity=".35" stroke-width="1.5"/>'
        d += "".join(s.parts) + "</svg>"
        return d


def fig(key, h, caption, note="رسم توضيحي", bg="panel", w=W):
    def deco(fn):
        f = Fig(key, h, caption, note, bg, w)
        fn(f)
        FIGS[key] = f
        return fn
    return deco


# ---------- عناصر أولية ----------
def f2(v): return f"{v:.1f}"

def rect(x, y, w, h, fill="none", stroke=None, sw=1.5, rx=0, op=1, dash=None):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{f2(x)}" y="{f2(y)}" width="{f2(w)}" height="{f2(h)}" rx="{rx}" fill="{fill}" fill-opacity="{op}"{st}{da}/>'

def circle(x, y, r, fill="none", stroke=None, sw=1.5, op=1, dash=None):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<circle cx="{f2(x)}" cy="{f2(y)}" r="{f2(r)}" fill="{fill}" fill-opacity="{op}"{st}{da}/>'

def ellipse(x, y, rx, ry, fill="none", stroke=None, sw=1.5, op=1, rot=0):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    tr = f' transform="rotate({rot} {f2(x)} {f2(y)})"' if rot else ""
    return f'<ellipse cx="{f2(x)}" cy="{f2(y)}" rx="{f2(rx)}" ry="{f2(ry)}" fill="{fill}" fill-opacity="{op}"{st}{tr}/>'

def line(x1, y1, x2, y2, stroke=GOLD, sw=2, dash=None, op=1, cap="round"):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{f2(x1)}" y1="{f2(y1)}" x2="{f2(x2)}" y2="{f2(y2)}" stroke="{stroke}" stroke-width="{sw}" stroke-opacity="{op}" stroke-linecap="{cap}"{da}/>'

def path(d, fill="none", stroke=GOLD, sw=2, op=1, fop=1, dash=None, join="round"):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-opacity="{op}" stroke-linejoin="{join}" stroke-linecap="round"' if stroke else ""
    return f'<path d="{d}" fill="{fill}" fill-opacity="{fop}"{s}{da}/>'

def poly(pts, fill="none", stroke=None, sw=1.5, op=1, fop=1):
    p = " ".join(f"{f2(x)},{f2(y)}" for x, y in pts)
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-opacity="{op}" stroke-linejoin="round"' if stroke else ""
    return f'<polygon points="{p}" fill="{fill}" fill-opacity="{fop}"{st}/>'

def polyline(pts, stroke=GOLD, sw=2, op=1, dash=None):
    p = " ".join(f"{f2(x)},{f2(y)}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-opacity="{op}" stroke-linejoin="round" stroke-linecap="round"{da}/>'

def arrow(x1, y1, x2, y2, stroke=GOLD, sw=2.5, head=14, dash=None, op=1):
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * 0.8 * math.cos(a), y2 - head * 0.8 * math.sin(a)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    return line(x1, y1, bx, by, stroke, sw, dash, op) + poly([(x2, y2), p1, p2], fill=stroke, fop=op)

def curve_arrow(x1, y1, cx, cy, x2, y2, stroke=GOLD, sw=2.5, head=14, dash=None):
    a = math.atan2(y2 - cy, x2 - cx)
    bx, by = x2 - head * 0.8 * math.cos(a), y2 - head * 0.8 * math.sin(a)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    return path(f"M{f2(x1)},{f2(y1)} Q{f2(cx)},{f2(cy)} {f2(bx)},{f2(by)}", stroke=stroke, sw=sw, dash=dash) + poly([(x2, y2), p1, p2], fill=stroke)

def glow(x, y, r, kind=""):
    return f'<circle cx="{f2(x)}" cy="{f2(y)}" r="{f2(r)}" fill="url(#g_glow{kind})"/>'

def star(cx, cy, r1, r2, n, rot=-90, fill="none", stroke=GOLD, sw=1.5, op=1, fop=1):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return poly(pts, fill, stroke, sw, op, fop)

def sine_pts(x0, x1, y0, amp, cycles, n=240, phase=0.0, decay=None):
    pts = []
    for i in range(n + 1):
        t = i / n
        a = amp * (decay(t) if decay else 1)
        pts.append((x0 + (x1 - x0) * t, y0 - a * math.sin(2 * math.pi * cycles * t + phase)))
    return pts

def smooth(pts, tension=0.5):
    """مسار سلس عبر نقاط (Catmull-Rom → Bezier)"""
    d = f"M{f2(pts[0][0])},{f2(pts[0][1])}"
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 3 * 2 / 2, p1[1] + (p2[1] - p0[1]) * tension / 3 * 2 / 2)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 3 * 2 / 2, p2[1] - (p3[1] - p1[1]) * tension / 3 * 2 / 2)
        d += f" C{f2(c1[0])},{f2(c1[1])} {f2(c2[0])},{f2(c2[1])} {f2(p2[0])},{f2(p2[1])}"
    return d

def box(f, x, y, w, h, color=GOLD, fill=NAVY2, rx=10, sw=2):
    f.add(rect(x, y, w, h, fill=fill, stroke=color, sw=sw, rx=rx))

def axes(f, x0, y0, x1, y1, color=GREY, sw=2, ticks=0):
    f.add(arrow(x0, y0, x1, y0, color, sw, 12), arrow(x0, y0, x0, y1, color, sw, 12))

def islamic_tile(cx, cy, r, stroke=GOLD, sw=1.2, op=0.8):
    """نجمة ثمانية متداخلة (مربعان متراكبان) + دائرة"""
    s = ""
    for rot in (0, 45):
        a = [(cx + r * math.cos(math.radians(rot + 90 * i + 45)), cy + r * math.sin(math.radians(rot + 90 * i + 45))) for i in range(4)]
        s += poly(a, "none", stroke, sw, op)
    s += circle(cx, cy, r * 0.38, "none", stroke, sw, op)
    return s

def rosette(cx, cy, r, n=12, stroke=GOLD, sw=1.2, op=0.9, layers=3):
    s = ""
    for L in range(layers):
        rr = r * (1 - L * 0.28)
        s += star(cx, cy, rr, rr * 0.55, n, rot=-90 + L * (180 / n), stroke=stroke, sw=sw, op=op)
    s += circle(cx, cy, r * 0.12, "none", stroke, sw, op)
    return s

def pattern_field(f, x, y, w, h, step=70, stroke=GOLD, op=0.22, sw=1.0):
    ny = int(h / step) + 2; nx = int(w / step) + 2
    for j in range(ny):
        for i in range(nx):
            f.add(islamic_tile(x + i * step, y + j * step, step * 0.5, stroke, sw, op))

def esc(t): return t
