# -*- coding: utf-8 -*-
"""يُنتج: صور PNG للأشكال (بتسمياتها العربية)، ملف DOCX قابل للتحرير، وملف Markdown للمحتوى الكامل."""
import os, re, sys, html, warnings
warnings.filterwarnings("ignore")
import build as B
from mdparse import parse, CITES, FIGNUM, FIG_ORDER, BOX_TITLES, plain
import mdparse, refs, texts
from fig_base import FIGS
from figrender import label_html, CSS as FIGCSS
from weasyprint import HTML
import pymupdf

HERE = B.HERE
os.makedirs("images/png", exist_ok=True)


def render_fig_pngs():
    for k, f in FIGS.items():
        if f.bg == "none" and k.endswith("_art"):
            continue
        hmm = f.h / f.w * 170 if f.bg != "none" else f.h / f.w * 170
        if f.bg == "none": continue
        doc = (f'<html dir="rtl"><head><meta charset="utf-8"><style>{FIGCSS} @page{{size:170mm {hmm:.2f}mm;margin:0}} body{{margin:0}}</style></head>'
               f'<body><div class="figbox" style="height:{hmm:.2f}mm"><img src="images/{k}.svg"/>{label_html(f)}</div></body></html>')
        HTML(string=doc, base_url=HERE).write_pdf("/tmp/_f.pdf") if False else HTML(string=doc, base_url=HERE).write_pdf(f"images/png/_{k}.pdf")
        d = pymupdf.open(f"images/png/_{k}.pdf")
        d[0].get_pixmap(dpi=200).save(f"images/png/{k}.png")
        d.close(); os.remove(f"images/png/_{k}.pdf")
    import cairosvg
    for k in FIGS:
        if k.endswith("_art"):
            cairosvg.svg2png(url=f"images/{k}.svg", write_to=f"images/png/{k}.png", output_width=1400)


# ---------- نص بلا HTML ----------
def txt(t):
    t = re.sub(r"\[@([a-z0-9_,;@ ]+)\]", lambda m: "[" + ",".join(str(n) for n in sorted({CITES[k] for k in re.split(r"[;,@ ]+", m.group(1)) if k})) + "]", t)
    return t


def all_chapters():
    """يعيد قائمة (نوع، عنوان، blocks) بترتيب الكتاب."""
    out = []
    def rd(p):
        m, src = B.meta(B.read(p)); return m, parse(src)
    m, bl = rd("content/intro.txt"); out.append(("sect", "مدخل: كيف نقرأ هذا الكتاب", bl, {}))
    for (pi, pt, chs, col) in B.PARTS:
        out.append(("part", f"الجزء {B.PORD[pi-1]}: {pt}", [], {"pi": pi}))
        for c in chs:
            m, bl = rd(f"content/c{c:02d}.txt")
            out.append(("chapter", f"الفصل {B.ORD[c-1]}: {B.CH[c]}", bl, m))
        out.append(("sect", f"أسئلة للتفكير بعد الجزء {B.PORD[pi-1]}", parse(B.read(f"content/q{pi}.txt")), {}))
    for fn, title in [("back_conclusion", "خاتمة: بين العلم والحيرة والإيمان"), ("back_glossary", "قاموس المصطلحات العلمية"), ("back_units", "جدول الوحدات الفيزيائية المستخدمة"),
                      ("back_scientists", "أهم العلماء والباحثين المذكورين"), ("back_theories", "أهم النظريات العلمية والفلسفية"), ("back_experiments", "دليل التجارب العملية")]:
        m, bl = rd(f"content/{fn}.txt"); out.append(("sect", title, bl, {}))
    return out


# ---------- Markdown ----------
def to_md():
    L = [f"# {B.TITLE}", "", f"**{B.SUB}**", "", f"**{B.AUTHOR}**", "", B.COPY, ""]
    def blocks_md(bl, quote=False):
        pre = "> " if quote else ""
        o = []
        for b in bl:
            t = b["t"]
            if t == "p": o.append(pre + txt(b["text"]) + "\n")
            elif t == "h2": o.append(f"\n### {plain(b['text'])}\n")
            elif t == "h3": o.append(f"\n#### {plain(b['text'])}\n")
            elif t in ("ul", "ol"):
                for i, x in enumerate(b["items"], 1): o.append(f"{pre}{'-' if t=='ul' else str(i)+'.'} {txt(x)}")
                o.append("")
            elif t == "ayah":
                p = [x.strip() for x in b["arg"].split("|")]
                tx, rf = texts.ayah_part(p[0], p[1]) if len(p) > 1 else texts.ayah(p[0])
                o.append(f"{pre}﴿ {tx} ﴾ — *{rf}*\n")
            elif t == "hadith":
                tx, sr = texts.HADITH[b["arg"]]; o.append(f"{pre}« {tx} » — *{sr}*\n")
            elif t == "fig":
                k = b["arg"]; f = FIGS[k]
                o.append(f"{pre}![الشكل {FIGNUM[k]}: {f.caption}](images/png/{k}.png)\n\n{pre}*الشكل {FIGNUM[k]}. {f.caption} ({f.note})*\n")
            elif t == "table":
                rows = b["rows"]
                if b["cap"]: o.append(f"**{plain(b['cap'])}**\n")
                o.append("| " + " | ".join(plain(c) for c in rows[0]) + " |"); o.append("|" + "---|" * len(rows[0]))
                for r in rows[1:]: o.append("| " + " | ".join(txt(c) for c in r) + " |")
                o.append("")
            elif t == "box":
                o.append(f"> **{BOX_TITLES[b['kind']]}**" + (f" — {plain(b['title'])}" if b["title"] else "") + "\n>")
                o.append(blocks_md(b["blocks"], True))
        return "\n".join(o)
    for kind, title, bl, m in all_chapters():
        if kind == "part": L.append(f"\n---\n\n## {title}\n")
        elif kind == "chapter":
            L.append(f"\n# {title}\n")
            if m.get("lead"): L.append(f"*{txt(m['lead'])}*\n")
            L.append(blocks_md(bl))
        else:
            L.append(f"\n# {title}\n"); L.append(blocks_md(bl))
    L.append("\n# الملخص البصري الشامل\n\n![الملخص البصري](images/png/summary.png)\n")
    L.append("\n# قائمة المراجع\n")
    for k, n in sorted(CITES.items(), key=lambda x: x[1]):
        L.append(f"{n}. {re.sub(r'</?i>', '*', refs.fmt(k))}")
    L.append(f"\n# عن المؤلف\n\n**{B.AUTHOR}**\n\n# حقوق النشر\n\n{B.COPY}\n")
    open("book.md", "w", encoding="utf-8").write("\n".join(L))


# ---------- DOCX ----------
def to_docx():
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    doc = Document()
    sec = doc.sections[0]; sec.page_width = Cm(21); sec.page_height = Cm(29.7)
    for a in ("left_margin", "right_margin"): setattr(sec, a, Cm(2.2))
    sec.top_margin = Cm(2.4); sec.bottom_margin = Cm(2.4)
    st = doc.styles["Normal"]; st.font.name = "Noto Naskh Arabic"; st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn("w:cs"), "Noto Naskh Arabic"); st.element.rPr.rFonts.set(qn("w:eastAsia"), "Noto Naskh Arabic")
    def rtl(p, align=WD_ALIGN_PARAGRAPH.RIGHT):
        pPr = p._p.get_or_add_pPr(); b = OxmlElement("w:bidi"); pPr.append(b); p.alignment = align
        return p
    def run(p, text, bold=False, size=None, color=None, font=None, italic=False):
        r = p.add_run(text); r.bold = bold; r.italic = italic
        rPr = r._r.get_or_add_rPr(); rt = OxmlElement("w:rtl"); rPr.append(rt)
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = RGBColor.from_string(color)
        if font:
            r.font.name = font; rPr.rFonts.set(qn("w:cs"), font)
        if bold: rPr.append(OxmlElement("w:bCs"))
        return r
    def para(text, bold=False, size=None, color=None, font=None, align=WD_ALIGN_PARAGRAPH.RIGHT, space=6, container=None, italic=False):
        p = (container or doc).add_paragraph(); rtl(p, align); p.paragraph_format.space_after = Pt(space)
        parts = re.split(r"(\*\*.+?\*\*)", txt(text))
        for s in parts:
            if s.startswith("**") and s.endswith("**"): run(p, s[2:-2], True, size, color, font, italic)
            elif s: run(p, s, bold, size, color, font, italic)
        return p
    def heading(text, lvl, color="7A5C1C"):
        sizes = {1: 26, 2: 20, 3: 16, 4: 13}
        p = para(text, True, sizes[lvl], color, "Amiri", space=10)
        p.paragraph_format.keep_with_next = True
        # مستوى المخطط التفصيلي للفهرس
        pPr = p._p.get_or_add_pPr(); ol = OxmlElement("w:outlineLvl"); ol.set(qn("w:val"), str(lvl - 1)); pPr.append(ol)
        return p
    def shade(cell, hexcol):
        tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcol); tcPr.append(sh)
    BOXCOL = dict(fact="E2EEEA", islam="E4EEDD", hypo="E9E5F3", phil="E4E9F3", myth="F6E3DF", practice="F5E8CC", note="E9E6DE")
    def emit(bl, container=None):
        for b in bl:
            t = b["t"]
            if t == "p": para(b["text"], container=container)
            elif t == "h2": heading(plain(b["text"]), 3, "7A5C1C")
            elif t == "h3": heading(plain(b["text"]), 4, "14315A")
            elif t in ("ul", "ol"):
                for i, x in enumerate(b["items"], 1): para(("• " if t == "ul" else f"{i}. ") + x, container=container, space=3)
            elif t == "ayah":
                p = [x.strip() for x in b["arg"].split("|")]
                tx, rf = texts.ayah_part(p[0], p[1]) if len(p) > 1 else texts.ayah(p[0])
                para("﴿ " + tx + " ﴾", size=18, font="Amiri", align=WD_ALIGN_PARAGRAPH.CENTER, container=container, space=0)
                para(rf, size=9, color="6B5A2E", align=WD_ALIGN_PARAGRAPH.CENTER, container=container)
            elif t == "hadith":
                tx, sr = texts.HADITH[b["arg"]]
                para("« " + tx + " »", size=16, font="Amiri", align=WD_ALIGN_PARAGRAPH.CENTER, container=container, space=0)
                para(sr, size=9, color="6B5A2E", align=WD_ALIGN_PARAGRAPH.CENTER, container=container)
            elif t == "fig":
                k = b["arg"]; f = FIGS[k]
                pp = (container or doc).add_paragraph(); rtl(pp, WD_ALIGN_PARAGRAPH.CENTER)
                pp.add_run().add_picture(f"images/png/{k}.png", width=Cm(16.2))
                para(f"الشكل {FIGNUM[k]}. {f.caption} ({f.note})", size=9, align=WD_ALIGN_PARAGRAPH.RIGHT)
            elif t == "table":
                rows = b["rows"]
                if b["cap"]: para(plain(b["cap"]), True, 10, "14315A")
                tb = doc.add_table(rows=len(rows), cols=len(rows[0])); tb.style = "Table Grid"
                tblPr = tb._tbl.tblPr; bi = OxmlElement("w:bidiVisual"); tblPr.append(bi)
                for ri, r in enumerate(rows):
                    for ci, c in enumerate(r):
                        cell = tb.cell(ri, ci); cell.text = ""
                        pp = cell.paragraphs[0]; rtl(pp)
                        run(pp, txt(plain(c) if ri == 0 else re.sub(r"\*\*", "", c)), ri == 0, 9, "F3EEE3" if ri == 0 else None)
                        if ri == 0: shade(cell, "101D32")
                        elif ri % 2 == 0: shade(cell, "EBE4D2")
                doc.add_paragraph()
            elif t == "box":
                tb = doc.add_table(rows=1, cols=1); tb.style = "Table Grid"; tb._tbl.tblPr.append(OxmlElement("w:bidiVisual"))
                cell = tb.cell(0, 0); shade(cell, BOXCOL[b["kind"]]); cell.text = ""
                p0 = cell.paragraphs[0]; rtl(p0)
                run(p0, BOX_TITLES[b["kind"]] + (" — " + plain(b["title"]) if b["title"] else ""), True, 10)
                emit_box(b["blocks"], cell)
                doc.add_paragraph()
    def emit_box(bl, cell):
        for b in bl:
            t = b["t"]
            if t == "p": para(b["text"], size=11, container=cell, space=3)
            elif t in ("ul", "ol"):
                for i, x in enumerate(b["items"], 1): para(("• " if t == "ul" else f"{i}. ") + x, size=11, container=cell, space=2)
            elif t == "ayah":
                p = [x.strip() for x in b["arg"].split("|")]
                tx, rf = texts.ayah_part(p[0], p[1]) if len(p) > 1 else texts.ayah(p[0])
                para("﴿ " + tx + " ﴾", size=16, font="Amiri", align=WD_ALIGN_PARAGRAPH.CENTER, container=cell, space=0); para(rf, size=9, color="6B5A2E", align=WD_ALIGN_PARAGRAPH.CENTER, container=cell)
            elif t == "hadith":
                tx, sr = texts.HADITH[b["arg"]]
                para("« " + tx + " »", size=14, font="Amiri", align=WD_ALIGN_PARAGRAPH.CENTER, container=cell, space=0); para(sr, size=9, color="6B5A2E", align=WD_ALIGN_PARAGRAPH.CENTER, container=cell)
    # الغلاف
    pp = doc.add_paragraph(); rtl(pp, WD_ALIGN_PARAGRAPH.CENTER); pp.add_run().add_picture("images/png/cover_art.png", width=Cm(14))
    para(B.TITLE, True, 34, "7A5C1C", "Amiri", WD_ALIGN_PARAGRAPH.CENTER); para(B.SUB, size=15, align=WD_ALIGN_PARAGRAPH.CENTER, font="Amiri")
    para(B.AUTHOR, True, 14, "0E1A30", None, WD_ALIGN_PARAGRAPH.CENTER); para(B.COPY, size=9, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_page_break()
    para("للفهرس: استعمل «المراجع ← جدول المحتويات» في Word بعد فتح الملف؛ فالعناوين مضبوطة على مستويات المخطط التفصيلي.", size=9, color="6B6B6B")
    for kind, title, bl, m in all_chapters():
        doc.add_page_break()
        if kind == "part": heading(title, 1, "0E1A30")
        elif kind == "chapter":
            heading(title, 2)
            if m.get("lead"): para(m["lead"], size=13, font="Amiri", color="4A4332")
            emit(bl)
        else:
            heading(title, 2); emit(bl)
    doc.add_page_break(); heading("الملخص البصري الشامل", 2)
    pp = doc.add_paragraph(); rtl(pp, WD_ALIGN_PARAGRAPH.CENTER); pp.add_run().add_picture("images/png/summary.png", width=Cm(14))
    doc.add_page_break(); heading("قائمة المراجع العلمية والإسلامية", 2)
    for k, n in sorted(CITES.items(), key=lambda x: x[1]):
        f = re.sub(r"</?i>", "", refs.fmt(k))
        p = doc.add_paragraph(); isar = "\u0600" <= f.strip()[0] <= "\u06FF"
        if isar: rtl(p)
        else: p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(f"[{n}] {f}"); r.font.size = Pt(9)
    doc.add_page_break(); heading("عن المؤلف", 2); para(B.AUTHOR, True, 15, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_page_break(); heading("حقوق النشر", 2); para(B.COPY); para("لا يجوز نسخ هذا الكتاب أو تخزينه أو نقله أو إعادة نشره كلياً أو جزئياً بأي وسيلة دون إذن كتابي من المؤلف، إلا في حدود الاقتباس العلمي المشروع مع ذكر المصدر.")
    doc.core_properties.author = B.AUTHOR; doc.core_properties.title = B.TITLE
    doc.save("book.docx")


if __name__ == "__main__":
    B.build()  # يملأ CITES وFIGNUM
    render_fig_pngs(); to_md(); to_docx()
    print("exports done")
