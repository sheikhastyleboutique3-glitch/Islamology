# -*- coding: utf-8 -*-
import os, sys, re, html, warnings, importlib, json
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
for m in ("fig_sci1", "fig_sci2", "fig_sci3", "fig_art"): importlib.import_module(m)
import refs, mdparse
from mdparse import parse, render, inline, plain, words, CITES, FIGNUM, FIG_ORDER
from fig_base import FIGS, GOLD, NAVY, IVORY
from figrender import CSS as FIGCSS, save_svgs, ltr

TITLE = "الإنسان بين الروح والطاقة والوعي"
SUB = "رحلة في أسرار الجسد والعقل والنفس والروح والمصفوفة والكون."
AUTHOR = "BILLEL ABDESSAMAD FODIL"
COPY = "© 2026 Billel Abdessamad Fodil. جميع الحقوق محفوظة."
COPY_H = '<span dir="ltr">© 2026 Billel Abdessamad Fodil.</span> جميع الحقوق محفوظة.'

PARTS = [
    (1, "الإنسان والكون والجسد", [1, 2, 3], "#2E8F8F"),
    (2, "الدماغ والعقل والوعي", [4, 5, 6, 7], "#3F78B5"),
    (3, "الطاقة والترددات والهرتز", [8, 9, 10, 11], "#7B66BF"),
    (4, "المصفوفة والواقع والمعلومات", [12, 13, 14], "#B8923F"),
    (5, "التحكم في الذات والتأثير في الآخرين", [15, 16, 17], "#5F9A4B"),
    (6, "الروح والنفس والإيمان", [18, 19, 20], "#C8803A"),
    (7, "التجارب والتطبيقات", [21, 22, 23], "#B85A5A"),
]
CH = {1: "من هو الإنسان؟", 2: "الجسد كنظام حي متكامل", 3: "الطاقة داخل الإنسان", 4: "الدماغ، أعقد شبكة نعرفها", 5: "الصوت الداخلي",
      6: "ما هو الوعي؟", 7: "العقل والذاكرة والزمن", 8: "ما هو التردد؟", 9: "ترددات الدماغ", 10: "الموسيقى والترددات وتأثيرها في الإنسان",
      11: "الرنين والتزامن والذبذبات", 12: "مفهوم المصفوفة", 13: "جاكوبو غرينبرغ والنظرية السينترجية", 14: "الإنسان والمعلومات والكون",
      15: "كيف تتحكم في طاقتك؟", 16: "كيف تؤثر في طاقة الآخرين؟", 17: "قوة العقل والعادات", 18: "الروح في الإسلام", 19: "الأعمال والنية وأثرها في الإنسان",
      20: "الذكر والتأمل والسكينة", 21: "مختبر فهم الذات", 22: "كيف نعرف الحقيقة؟", 23: "حدود المعرفة ومستقبل الإنسان"}
ORD = ["الأول", "الثاني", "الثالث", "الرابع", "الخامس", "السادس", "السابع", "الثامن", "التاسع", "العاشر", "الحادي عشر", "الثاني عشر", "الثالث عشر",
       "الرابع عشر", "الخامس عشر", "السادس عشر", "السابع عشر", "الثامن عشر", "التاسع عشر", "العشرون", "الحادي والعشرون", "الثاني والعشرون", "الثالث والعشرون"]
PORD = ["الأول", "الثاني", "الثالث", "الرابع", "الخامس", "السادس", "السابع"]

CSS = FIGCSS + """
@page{size:A4;margin:24mm 18mm 26mm 18mm;background:#F3EEE3;
  @top-left{content:"@@TITLE@@";font-family:Plex;font-size:7.5pt;color:#8A7A52;vertical-align:bottom;padding-bottom:4mm}
  @top-right{content:string(chap);font-family:Plex;font-size:7.5pt;color:#8A7A52;vertical-align:bottom;padding-bottom:4mm}
  @bottom-center{content:counter(page);font-family:Plex;font-size:9pt;color:#8A6D2B;vertical-align:top;padding-top:6mm}}
@page :right{margin-right:23mm;margin-left:16mm}
@page :left{margin-left:23mm;margin-right:16mm}
@page cover{margin:0;background:#0B0D12;@top-left{content:none}@top-right{content:none}@bottom-center{content:none}}
@page part{margin:0;background:#0B0D12;@top-left{content:none}@top-right{content:none}@bottom-center{content:none}}
@page opener{@top-left{content:none}@top-right{content:none}}
@page plain{@top-left{content:none}@top-right{content:none}@bottom-center{content:none}}
html{direction:rtl;font-family:Naskh;font-size:10.4pt;line-height:1.95;color:#1B1E27}
body{margin:0}
p{margin:0 0 2.6mm;text-align:justify;orphans:3;widows:3}
b{font-weight:700;color:#0F1B30}
sup.cite{font-family:Plex;font-size:6.3pt;color:#8A6D2B;vertical-align:super;line-height:0;margin:0 .3mm;direction:ltr;unicode-bidi:isolate}
span[dir=ltr]{unicode-bidi:isolate}
ul,ol{margin:0 0 3mm;padding:0 6mm 0 0}
li{margin-bottom:1.4mm;text-align:justify}
h1,h2,h3{font-weight:700;page-break-after:avoid;break-after:avoid}
h1{font-family:Amiri;string-set:chap content()}
h2{font-family:Amiri;font-size:17pt;color:#7A5C1C;margin:7mm 0 3mm;line-height:1.5;bookmark-level:2;bookmark-label:content()}
h3{font-family:Plex;font-size:10.6pt;color:#14315A;margin:4mm 0 1.5mm;line-height:1.6}
section.chapter{page:auto}
.chap-open{page-break-before:always;break-before:page;text-align:center;margin:6mm 0 10mm;padding-bottom:6mm;border-bottom:1.2pt solid var(--pc)}
.chap-open .cn{font-family:Plex;font-size:10.5pt;letter-spacing:.5pt;color:var(--pc);font-weight:500}
.chap-open h1{font-size:30pt;line-height:1.35;color:#0E1A30;margin:2mm 0 3mm;bookmark-level:1;bookmark-label:content()}
.chap-open .orn{width:70mm;height:12mm;margin:1mm auto 3mm;display:block}
.chap-open .lead{font-family:Amiri;font-size:13.2pt;line-height:1.9;color:#4A4332;text-align:center;margin:0 10mm}
.bx{margin:4.5mm 0;padding:3mm 4.5mm 2mm;border-radius:2.2mm;border-right:1.6mm solid var(--c);background:var(--bg);page-break-inside:auto;break-inside:auto}
.bx-head{break-after:avoid;page-break-after:avoid;margin-bottom:1.6mm;font-family:Plex;font-size:8.6pt;font-weight:700}
.bx-chip{background:var(--c);color:#fff;padding:.6mm 3mm;border-radius:6mm;font-size:8pt}
.bx-title{color:var(--c);margin-right:2.5mm;font-size:9.4pt}
.bx-body>*:first-child{break-before:avoid;page-break-before:avoid}.bx p{font-size:9.9pt;line-height:1.9;margin-bottom:1.8mm}
.bx li{font-size:9.9pt;line-height:1.85}
.bx-fact{--c:#1F7F7F;--bg:#E2EEEA}.bx-islam{--c:#2F6B4F;--bg:#E4EEDD}.bx-hypo{--c:#6A55B0;--bg:#E9E5F3}
.bx-phil{--c:#3B5C92;--bg:#E4E9F3}.bx-note{--c:#6B6B75;--bg:#E9E6DE}.bx-myth{--c:#B04A44;--bg:#F6E3DF}.bx-practice{--c:#A9741F;--bg:#F5E8CC}
blockquote{margin:2.5mm 3mm;padding:0;text-align:center;page-break-inside:avoid}
.atext{font-family:Amiri;font-size:16.5pt;line-height:2.15;color:#10241C}
.hadith .atext{font-size:14.5pt;line-height:2.0}
.aref{font-family:Plex;font-size:8pt;color:#6B5A2E;margin-top:.5mm}
.tblwrap{margin:4mm 0;page-break-inside:avoid}.tblwrap.long{page-break-inside:auto}tr{page-break-inside:avoid}
.tcap{font-family:Plex;font-size:8.4pt;color:#14315A;margin-bottom:1.5mm;line-height:1.7}
table{width:100%;border-collapse:collapse;font-family:Plex;font-size:8.1pt;line-height:1.65}
th{background:#101D32;color:#F3EEE3;padding:2mm 2mm;text-align:right;font-weight:500;border:.3pt solid #101D32}
td{padding:1.7mm 2mm;border:.3pt solid #C9BC98;vertical-align:top;text-align:right}
tbody tr:nth-child(even) td{background:#EBE4D2}
figure.fig{margin:4mm 0 5mm;page-break-inside:avoid;break-inside:avoid}
figcaption{font-family:Plex;font-size:8.2pt;line-height:1.75;color:#33384A;margin-top:2mm;text-align:right}
.fnote{color:#7A6A40}
/* غلاف */
.cover{page:cover;position:relative;width:210mm;height:296.6mm;overflow:hidden}
.cover img{position:absolute;left:0;top:0;width:210mm;height:297mm}
.cover .t{position:absolute;left:0;right:0;top:34mm;text-align:center}
.cover .k{font-family:Plex;font-size:9pt;letter-spacing:3pt;color:#D6B46A;direction:ltr}
.cover h1{bookmark-label:"الغلاف";font-family:Amiri;font-size:50pt;line-height:1.35;color:#D6B46A;margin:8mm 12mm 0}
.cover h1 small{display:block;font-size:34pt;color:#F3EEE3}
.cover .s{font-family:Amiri;font-size:15pt;line-height:1.9;color:#F3EEE3;margin:8mm 24mm 0}
.cover .a{position:absolute;left:0;right:0;bottom:24mm;text-align:center;font-family:Plex;font-size:13pt;letter-spacing:4pt;color:#D6B46A;direction:ltr}
.cover .c{position:absolute;left:0;right:0;bottom:15mm;text-align:center;font-family:Plex;font-size:7.5pt;color:#A9AFBD}
.part-page{page:part;position:relative;width:210mm;height:296.6mm;overflow:hidden;page-break-before:always;break-before:page}
.part-page img{position:absolute;left:0;top:0;width:210mm;height:297mm}
.part-page .t{position:absolute;left:0;right:0;top:40mm;text-align:center}
.part-page .pn{font-family:Plex;font-size:12pt;color:#D6B46A;letter-spacing:1pt}
.part-page h1{font-family:Amiri;font-size:38pt;line-height:1.45;color:#F3EEE3;margin:5mm 18mm 0;string-set:chap content();bookmark-level:1;bookmark-label:content()}
.part-page .chs{position:absolute;left:0;right:0;bottom:30mm;text-align:center;font-family:Plex;font-size:9pt;line-height:2.1;color:#D6B46A}
.titlepage{page:plain;page-break-before:always;break-before:page;text-align:center;padding-top:55mm}
.titlepage h1{font-size:34pt;color:#0E1A30;line-height:1.5;margin:0}
.titlepage .sub{font-family:Amiri;font-size:14pt;color:#4A4332;margin:6mm 14mm 0}
.titlepage .au{font-family:Plex;font-size:12pt;letter-spacing:3pt;color:#7A5C1C;margin-top:30mm;direction:ltr}
.titlepage .cp{font-family:Plex;font-size:8pt;color:#6B6B6B;margin-top:100mm}
.sect-open{page-break-before:always;break-before:page;margin-bottom:8mm;text-align:center;padding-bottom:5mm;border-bottom:1.2pt solid #B8923F}
.sect-open h1{font-size:28pt;color:#0E1A30;margin:0 0 2mm;bookmark-level:1;bookmark-label:content()}
.sect-open .orn{width:60mm;height:10mm;display:block;margin:0 auto}
.toc a{color:inherit;text-decoration:none}
.toc .row{display:block;font-family:Plex;line-height:1.75;margin:0}
.toc .row .pg{float:left;color:#8A6D2B}
.toc .l0{font-weight:700;font-size:10.4pt;color:#0E1A30;margin-top:3.2mm;padding-top:1.5mm;border-top:.4pt solid #C9BC98}
.toc .l1{font-size:9.2pt;margin-right:6mm;color:#1B1E27;font-weight:500}
.toc .l2{font-size:7.9pt;margin-right:13mm;color:#4A4A55}
.toc a::after{content:leader('.') target-counter(attr(href), page);font-family:Plex;color:#8A6D2B}
.refs ol{padding:0 7mm 0 0;font-family:Plex;font-size:7.6pt;line-height:1.7}
.refs li{margin-bottom:1.1mm}
.refs li .tag{font-family:Plex;font-size:6.5pt;color:#fff;background:#8A6D2B;border-radius:3mm;padding:0 1.6mm;margin-left:1mm;direction:rtl;unicode-bidi:isolate}
.qpage{page-break-before:always;break-before:page}
.copyp p{font-family:Plex;font-size:8.8pt;line-height:1.9;text-align:right}
""".replace("@@TITLE@@", TITLE)


def read(path):
    return open(path, encoding="utf-8").read()


def meta(src):
    m = {}
    body = []
    for ln in src.split("\n"):
        mm = re.match(r"^@(\w+):\s*(.*)$", ln)
        if mm and not body: m[mm.group(1)] = mm.group(2).strip()
        else: body.append(ln)
    return m, "\n".join(body)


TOC = []   # (level, title, id)


def sect_html(sid, title, body_html, lvl0=True, orn=True):
    TOC.append((0, title, sid))
    return f'<section id="{sid}" class="sect"><div class="sect-open"><h1>{inline(title)}</h1><img class="orn" src="images/divider.svg"/></div>{body_html}</section>'


def chapter_html(n, part_color):
    p = f"content/c{n:02d}.txt"
    title = CH[n]
    sid = f"c{n}"
    if not os.path.exists(p): return f'<section id="{sid}" class="chapter" style="--pc:{part_color}"><div class="chap-open"><div class="cn">الفصل {ORD[n-1]}</div><h1>{title}</h1></div><p>(قيد الكتابة)</p></section>', 0
    m, src = meta(read(p))
    blocks = parse(src)
    for b in blocks:
        if b["t"] == "h2": pass
    TOC.append((1, f"الفصل {ORD[n-1]}: {title}", sid))
    # h2 ids
    body = []
    for b in blocks:
        if b["t"] == "h2":
            hid = f"c{n}h{len([t for t in TOC if t[2].startswith(f'c{n}h')]) + 1}"
            TOC.append((2, plain(b["text"]), hid))
            body.append(f'<h2 id="{hid}">{inline(b["text"])}</h2>')
        else:
            body.append(render([b]))
    lead = f'<p class="lead">{inline(m["lead"])}</p>' if m.get("lead") else ""
    h = (f'<section id="{sid}" class="chapter" style="--pc:{part_color}"><div class="chap-open"><div class="cn">الفصل {ORD[n-1]}</div>'
         f'<h1>{title}</h1><img class="orn" src="images/chap_orn.svg"/>{lead}</div>' + "\n".join(body) + "</section>")
    return h, words(blocks)


def part_html(pi, ptitle, chs, color, wc):
    sid = f"p{pi}"
    TOC.append((0, f"الجزء {PORD[pi-1]}: {ptitle}", sid))
    chl = " &nbsp;·&nbsp; ".join(f"{CH[c]}" for c in chs)
    h = (f'<section id="{sid}" class="part-page"><img src="images/p{pi}_art.svg"/><div class="t"><div class="pn">الجزء {PORD[pi-1]}</div><h1>{ptitle}</h1></div>'
         f'<div class="chs">{chl}</div></section>')
    return h


def questions_html(pi):
    p = f"content/q{pi}.txt"
    if not os.path.exists(p): return ""
    blocks = parse(read(p))
    return f'<section class="qpage" id="q{pi}"><div class="sect-open" style="page-break-before:avoid;break-before:avoid"><h1 style="font-size:22pt">أسئلة للتفكير بعد الجزء {PORD[pi-1]}</h1></div>' + render(blocks) + "</section>"


def render_back(fname, sid, title):
    p = f"content/{fname}.txt"
    if not os.path.exists(p): return ""
    m, src = meta(read(p))
    blocks = parse(src)
    body = []
    for b in blocks:
        if b["t"] == "h2":
            hid = f"{sid}h{len([t for t in TOC if t[2].startswith(sid + 'h')]) + 1}"
            TOC.append((2, plain(b["text"]), hid))
            body.append(f'<h2 id="{hid}">{inline(b["text"])}</h2>')
        else: body.append(render([b]))
    return sect_html(sid, title, "\n".join(body))


TAGS = {}


def ref_tag(k):
    if k in refs.WEB: return "فلسفة/مرجع إلكتروني" if k.startswith("sep_") else "مؤسسة علمية"
    if k in refs.BOOKS:
        return "إسلامي" if k in ("ghazali", "ibnqayyim_ruh", "ibnqayyim_madarij", "tabari", "ibnkathir", "isfahani", "fathalbari", "nawawi", "bukhari", "muslim", "quran") else "كتاب"
    return "بحث محكَّم"


def build(only=None, out="book.pdf"):
    importlib.reload(mdparse) if False else None
    save_svgs("images")
    TOC.clear(); CITES.clear(); FIGNUM.clear(); FIG_ORDER.clear(); mdparse.TABNUM[0] = 0
    body = []
    wtotal = 0
    # ----- مقدمة
    intro = ""
    if os.path.exists("content/intro.txt"):
        m, src = meta(read("content/intro.txt")); blocks = parse(src)
        parts_ = []
        for b in blocks:
            if b["t"] == "h2":
                hid = f"ih{len([t for t in TOC if t[2].startswith('ih')]) + 1}"; TOC.append((2, plain(b['text']), hid)); parts_.append(f'<h2 id="{hid}">{inline(b["text"])}</h2>')
            else: parts_.append(render([b]))
        wtotal += words(blocks)
        TOC.insert(0, (0, "مدخل: كيف نقرأ هذا الكتاب", "intro"))
        # ضمان ترتيب TOC: نعيد إدراج h2 بعد العنوان
        intro_tocs = [t for t in TOC if t[2].startswith("ih")]
        for t in intro_tocs: TOC.remove(t)
        TOC[0:1] = [TOC[0]] + intro_tocs
        intro = f'<section id="intro" class="sect"><div class="sect-open"><h1>مدخل: كيف نقرأ هذا الكتاب</h1><img class="orn" src="images/divider.svg"/></div>' + "\n".join(parts_) + "</section>"
    # ----- الأجزاء والفصول
    main = []
    for (pi, pt, chs, col) in PARTS:
        if only and not any(c in only for c in chs): continue
        main.append(part_html(pi, pt, chs, col, 0))
        for c in chs:
            if only and c not in only: continue
            h, w = chapter_html(c, col); wtotal += w; main.append(h)
        main.append(questions_html(pi))
    back = ""
    if not only:
        back += render_back("back_conclusion", "concl", "خاتمة: بين العلم والحيرة والإيمان")
        back += render_back("back_glossary", "gloss", "قاموس المصطلحات العلمية")
        back += render_back("back_units", "units", "جدول الوحدات الفيزيائية المستخدمة")
        back += render_back("back_scientists", "sci", "أهم العلماء والباحثين المذكورين")
        back += render_back("back_theories", "theo", "أهم النظريات العلمية والفلسفية")
        back += render_back("back_experiments", "expg", "دليل التجارب العملية")
        TOC.append((0, "الملخص البصري الشامل", "vsum"))
        FIGNUM_ = mdparse.FIGNUM
        if "summary" not in FIGNUM_: FIGNUM_["summary"] = len(FIGNUM_) + 1; FIG_ORDER.append("summary")
        from figrender import figure_html
        back += (f'<section id="vsum" class="sect"><div class="sect-open"><h1>الملخص البصري الشامل</h1><img class="orn" src="images/divider.svg"/></div>'
                 + figure_html("summary", FIGNUM_["summary"]) + "</section>")
    # ----- المراجع
    import unicodedata
    def _isar(s):
        t = re.sub(r"<[^>]+>", "", s).strip()
        return bool(t) and "\u0600" <= t[0] <= "\u06FF"
    def _li(k, n):
        f = refs.fmt(k)
        if _isar(f): return f'<li dir="rtl" style="text-align:right"><span class="tag">{ref_tag(k)}</span> [{n}] {f}</li>'
        return f'<li dir="ltr" style="text-align:left"><span class="tag">{ref_tag(k)}</span> [{n}] {f}</li>'
    reflist = "".join(_li(k, n) for k, n in sorted(CITES.items(), key=lambda x: x[1]))
    refsec = ""
    if CITES:
        TOC.append((0, "قائمة المراجع", "refs"))
        note = ("<p style='font-family:Plex;font-size:8.4pt;line-height:1.8;text-align:right'><b>ملاحظة منهجية.</b> جرى التحقق من بيانات كل مرجع يحمل رقم DOI (العنوان والمؤلفون والدورية والسنة) "
                "عبر قاعدة Crossref، ومن نصوص الآيات والأحاديث عبر قواعد نصية رقمية مع مطابقة أرقامها. لم يُتح للمؤلف نصّ كلّ بحث كاملاً، فالاستشهاد بالنتائج هنا بحسب ما هو معروف في الأدبيات عن كل بحث؛ "
                "ويُنصح القارئ المتخصص بالرجوع إلى النص الأصلي. أما الكتب والمراجع الإسلامية فلم تُراجَع أرقام صفحاتها، ولذلك لم تُذكر.</p>")
        refsec = f'<section id="refs" class="sect refs"><div class="sect-open"><h1>قائمة المراجع العلمية والإسلامية</h1><img class="orn" src="images/divider.svg"/></div>{note}<ol style="list-style:none;padding:0">{reflist}</ol></section>'
    # ----- صفحة المؤلف وحقوق النشر
    tail = ""
    if not only:
        TOC.append((0, "عن المؤلف", "author")); TOC.append((0, "صفحة حقوق النشر", "copy"))
        tail = (f'<section id="author" class="sect"><div class="sect-open"><h1>عن المؤلف</h1><img class="orn" src="images/divider.svg"/></div>'
                f'<p style="text-align:center;font-family:Plex;font-size:15pt;letter-spacing:3pt;margin-top:25mm;direction:ltr;color:#0E1A30">{AUTHOR}</p>'
                f'<p style="text-align:center;margin-top:8mm">مؤلف هذا الكتاب.</p></section>'
                f'<section id="copy" class="sect copyp"><div class="sect-open"><h1>حقوق النشر</h1><img class="orn" src="images/divider.svg"/></div>'
                f'<p><b>{AUTHOR}</b></p><p>{TITLE}. {SUB}</p><p>{COPY_H}</p>'
                f'<p>لا يجوز نسخ هذا الكتاب أو تخزينه أو نقله أو إعادة نشره كلّياً أو جزئياً بأي وسيلة دون إذن كتابي من المؤلف، إلا في حدود الاقتباس العلمي المشروع مع ذكر المصدر.</p>'
                f'<p><b>إخلاء مسؤولية.</b> هذا الكتاب مؤلَّف للتثقيف والتأمل ولا يُغني عن الاستشارة الطبية أو النفسية المتخصصة. التجارب الواردة في الفصل 21 آمنة بطبيعتها لكنها ليست تشخيصاً ولا علاجاً، ومن يعاني أعراضاً مقلقة فعليه مراجعة مختص.</p>'
                f'<p>الخطوط المستخدمة في التصميم (Amiri، Noto Naskh Arabic، IBM Plex Sans Arabic) مرخّصة بترخيص SIL Open Font License 1.1. الرسوم والمخططات رسمها المشروع برمجياً بصورة أصلية (SVG)، ولا تستند إلى صور فوتوغرافية أو مواد مرخّصة من الغير.</p></section>')
    # ----- الفهرس
    def toc_row(lv, t, i): return f'<a class="row l{lv}" href="#{i}">{inline(t) if lv < 2 else html.escape(t)}</a>'
    tochtml = '<section class="toc sect" id="toc"><div class="sect-open"><h1>الفهرس</h1><img class="orn" src="images/divider.svg"/></div>' + "".join(toc_row(*t) for t in TOC) + "</section>"
    lof = '<section class="toc sect" id="lof"><div class="sect-open"><h1>قائمة الأشكال</h1><img class="orn" src="images/divider.svg"/></div>' + "".join(
        f'<a class="row l1" href="#fig-{k}">الشكل {FIGNUM[k]}. {html.escape(FIGS[k].caption.split(":")[0].split("،")[0][:90])}</a>' for k in FIG_ORDER) + "</section>"
    cover = (f'<section class="cover"><img src="images/cover_art.svg"/><div class="t"><div class="k">AN ENCYCLOPEDIC JOURNEY</div>'
             f'<h1>الإنسان <small>بين الروح والطاقة والوعي</small></h1><div class="s">{SUB}</div></div>'
             f'<div class="a">{AUTHOR}</div><div class="c">{COPY_H}</div></section>')
    tp = (f'<section class="titlepage"><h1>{TITLE}</h1><div class="sub">{SUB}</div><div class="au">{AUTHOR}</div><div class="cp">{COPY_H}</div></section>')
    doc = f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{TITLE}</title><meta name="author" content="{AUTHOR}"><style>{CSS}</style></head><body>{cover}{tp}{tochtml}{lof}{intro}{"".join(main)}{back}{refsec}{tail}</body></html>'
    # الفهرس يُبنى قبل معرفة أرقام الأشكال/المراجع؛ نكرر البناء مرة ثانية لتثبيت القوائم
    return doc, wtotal


if __name__ == "__main__":
    only = [int(x) for x in sys.argv[1:]] if len(sys.argv) > 1 else None
    # تمريرة أولى لجمع الفهرس وأرقام الأشكال، ثم ثانية لإنتاج الوثيقة النهائية
    doc, w = build(only)
    doc, w = build(only)
    open("book.html", "w", encoding="utf-8").write(doc)
    from weasyprint import HTML
    HTML(string=doc, base_url=HERE).write_pdf("book.pdf")
    import pymupdf
    d = pymupdf.open("book.pdf")
    print("pages:", len(d), "| words:", w, "| refs:", len(CITES), "| figs:", len(FIGNUM))
