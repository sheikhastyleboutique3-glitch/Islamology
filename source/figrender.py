# -*- coding: utf-8 -*-
import re, os, html
from fig_base import FIGS, MM_PER_UNIT, PT_UNITS

_T = r"[A-Za-z0-9λπ][A-Za-z0-9⁺⁻₂₃⁰¹²³⁴⁵⁶⁷⁸⁹\.\-/'’,%°\^]*"
LAT = re.compile(r"(?:[≈<>~+−-]\s?)?" + _T + r"(?:\s?[≈–−×=+/<>]?\s?" + _T + r")*(?:[⁺⁻%°])?")


def ltr(t):
    return LAT.sub(lambda m: f'<span dir="ltr">{m.group(0)}</span>', t)


def label_html(f):
    out = []
    for L in f.labels:
        lines = L["t"].split("\n")
        est = max(len(x) for x in lines) * L["size"] * PT_UNITS * 0.52
        wrap = est > L["w"] * 1.25
        left = L["x"] / f.w * 100
        top = L["y"] / f.h * 100
        txt = ltr(html.escape(L["t"])).replace("\n", "<br>")
        fam = "Plex" if L["font"] == "sans" else "Amiri"
        wgt = "700" if L["bold"] else "400"
        if wrap:
            wst = f"width:{L['w']/f.w*100:.2f}%;white-space:normal;"
        else:
            wst = "white-space:nowrap;"
        bg = f"background:{L['bg']};padding:0 1mm;" if L.get("bg") else ""
        out.append(f'<div class="fl" style="left:{left:.2f}%;top:{top:.2f}%;{wst}{bg}font-size:{L["size"]}pt;color:{L["color"]};font-weight:{wgt};font-family:{fam}">{txt}</div>')
    return "".join(out)


def figure_html(key, num, imgdir="images"):
    f = FIGS[key]
    hmm = f.h * f.w and (f.h / f.w) * 170
    return (f'<figure class="fig" id="fig-{key}"><div class="figbox" style="height:{hmm:.1f}mm"><img src="{imgdir}/{key}.svg"/>{label_html(f)}</div>'
            f'<figcaption><b>الشكل {num}.</b> {html.escape(f.caption)} <span class="fnote">({html.escape(f.note)})</span></figcaption></figure>')


CSS = """
@font-face{font-family:Amiri;src:url(fonts/Amiri-Regular.ttf)}
@font-face{font-family:Amiri;font-weight:bold;src:url(fonts/Amiri-Bold.ttf)}
@font-face{font-family:Amiri;font-style:italic;src:url(fonts/Amiri-Italic.ttf)}
@font-face{font-family:Naskh;src:url(fonts/NotoNaskhArabic.ttf);font-weight:400 700}
@font-face{font-family:Plex;src:url(fonts/IBMPlexSansArabic-Regular.ttf)}
@font-face{font-family:Plex;font-weight:500;src:url(fonts/IBMPlexSansArabic-Medium.ttf)}
@font-face{font-family:Plex;font-weight:bold;src:url(fonts/IBMPlexSansArabic-Bold.ttf)}
.figbox{position:relative;width:170mm;direction:ltr}
.figbox img{position:absolute;left:0;top:0;width:100%;height:100%}
.fl{position:absolute;direction:rtl;text-align:center;line-height:1.3;transform:translate(-50%,-50%)}
"""


def save_svgs(outdir):
    os.makedirs(outdir, exist_ok=True)
    for k, f in FIGS.items():
        open(os.path.join(outdir, k + ".svg"), "w", encoding="utf-8").write(f.svg())
