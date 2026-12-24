# -*- coding: utf-8 -*-
"""محلّل مبسّط لصيغة المحتوى → كتل منظّمة، ثم HTML. يحتفظ بنفس الكتل لتوليد DOCX وMarkdown."""
import re, html
import refs, texts
from figrender import ltr, figure_html
from fig_base import FIGS

BOX_TITLES = {
    "fact": "حقيقة علمية", "islam": "من منظور إسلامي", "hypo": "فرضية علمية",
    "phil": "تأمل فلسفي", "myth": "مفهوم شائع يحتاج إلى تصحيح", "practice": "تطبيق عملي", "note": "ملاحظة منهجية",
}
CITES = {}      # key -> number (بترتيب أول ظهور)
FIGNUM = {}     # key -> number
TABNUM = [0]
FIG_ORDER = []


def cite_num(k):
    if k not in refs.DOI and k not in refs.BOOKS and k not in refs.WEB:
        raise KeyError("مرجع غير معرَّف: " + k)
    if k not in CITES: CITES[k] = len(CITES) + 1
    return CITES[k]


def _ltr_ph(t):
    from figrender import LAT
    return LAT.sub(lambda m: "\x03" + m.group(0) + "\x04", t)


def inline(t):
    """نص خام → HTML مضمَّن (غامق، مراجع، اتجاه لاتيني)."""
    t = re.sub(r"\[@([a-z0-9_,;@ ]+)\]", lambda m: "\x05" + ",".join(str(n) for n in sorted({cite_num(k) for k in re.split(r"[;,@ ]+", m.group(1)) if k})) + "\x06", t)
    t = re.sub(r"\*\*(.+?)\*\*", lambda m: "\x01" + m.group(1) + "\x02", t)
    t = re.sub(r"(?<![\w*])_(.+?)_(?![\w])", lambda m: "\x07" + m.group(1) + "\x08", t) if False else t
    t = _ltr_ph(t)
    t = html.escape(t, quote=False)
    t = (t.replace("\x01", "<b>").replace("\x02", "</b>").replace("\x03", '<span dir="ltr">').replace("\x04", "</span>")
          .replace("\x05", '<sup class="cite">[').replace("\x06", "]</sup>"))
    return t


def plain(t):
    t = re.sub(r"\[@([a-z0-9_,;@ ]+)\]", "", t)
    return re.sub(r"\*\*(.+?)\*\*", r"\1", t)


def parse(src):
    """يعيد قائمة كتل: dict(type=...)."""
    lines = src.split("\n")
    blocks, i = [], 0

    def para_buf(buf):
        if buf: blocks.append(dict(t="p", text=" ".join(buf).strip()))
    buf = []
    stack = []  # للصناديق
    def target():
        return stack[-1]["blocks"] if stack else blocks
    out_blocks = blocks
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            if buf: target().append(dict(t="p", text=" ".join(buf).strip())); buf = []
            i += 1; continue
        m = re.match(r"^:::\s*(\w+)?\s*(?:\|\s*(.*))?$", ln)
        if m and (m.group(1) or ln.strip() == ":::"):
            if buf: target().append(dict(t="p", text=" ".join(buf).strip())); buf = []
            if m.group(1):
                box = dict(t="box", kind=m.group(1), title=(m.group(2) or "").strip(), blocks=[])
                stack.append(box)
            else:
                box = stack.pop(); target().append(box)
            i += 1; continue
        if ln.startswith("## "):
            if buf: target().append(dict(t="p", text=" ".join(buf).strip())); buf = []
            target().append(dict(t="h2", text=ln[3:].strip())); i += 1; continue
        if ln.startswith("### "):
            if buf: target().append(dict(t="p", text=" ".join(buf).strip())); buf = []
            target().append(dict(t="h3", text=ln[4:].strip())); i += 1; continue
        m = re.match(r"^\{\{(ayah|hadith|fig)\s+([^}]+)\}\}$", ln.strip())
        if m:
            if buf: target().append(dict(t="p", text=" ".join(buf).strip())); buf = []
            target().append(dict(t=m.group(1), arg=m.group(2).strip())); i += 1; continue
        if ln.startswith("- ") or re.match(r"^\d+\.\s", ln):
            if buf: target().append(dict(t="p", text=" ".join(buf).strip())); buf = []
            ordered = not ln.startswith("- ")
            items = []
            while i < len(lines) and (lines[i].startswith("- ") or re.match(r"^\d+\.\s", lines[i])):
                items.append(re.sub(r"^(- |\d+\.\s)", "", lines[i].rstrip())); i += 1
            target().append(dict(t="ol" if ordered else "ul", items=items)); continue
        if ln.startswith("|") or ln.startswith("^ "):
            if buf: target().append(dict(t="p", text=" ".join(buf).strip())); buf = []
            cap = ""
            if ln.startswith("^ "): cap = ln[2:].strip(); i += 1
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            target().append(dict(t="table", cap=cap, rows=rows)); continue
        buf.append(ln.strip()); i += 1
    if buf: target().append(dict(t="p", text=" ".join(buf).strip()))
    assert not stack, "صندوق غير مغلق"
    return blocks


def render(blocks, in_box=False):
    out = []
    for b in blocks:
        t = b["t"]
        if t == "p": out.append(f"<p>{inline(b['text'])}</p>")
        elif t == "h2": out.append(f'<h2>{inline(b["text"])}</h2>')
        elif t == "h3": out.append(f'<h3>{inline(b["text"])}</h3>')
        elif t in ("ul", "ol"):
            out.append(f"<{t}>" + "".join(f"<li>{inline(x)}</li>" for x in b["items"]) + f"</{t}>")
        elif t == "ayah":
            parts = [p.strip() for p in b["arg"].split("|")]
            txt, ref = texts.ayah_part(parts[0], parts[1]) if len(parts) > 1 else texts.ayah(parts[0])
            out.append(f'<blockquote class="ayah"><div class="atext">﴿ {html.escape(txt)} ﴾</div><div class="aref">{html.escape(ref)}</div></blockquote>')
        elif t == "hadith":
            txt, src = texts.HADITH[b["arg"]]
            out.append(f'<blockquote class="hadith"><div class="atext">« {html.escape(txt)} »</div><div class="aref">{html.escape(src)}</div></blockquote>')
        elif t == "fig":
            k = b["arg"]
            if k not in FIGS: raise KeyError("شكل غير موجود: " + k)
            if k not in FIGNUM: FIGNUM[k] = len(FIGNUM) + 1; FIG_ORDER.append(k)
            out.append(figure_html(k, FIGNUM[k]))
        elif t == "table":
            TABNUM[0] += 1
            n = TABNUM[0]
            rows = b["rows"]
            h = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
            cap = f'<div class="tcap"><b>الجدول {n}.</b> {inline(b["cap"])}</div>' if b["cap"] else ""
            cls = " long" if len(rows) > 12 else ""
            out.append(f'<div class="tblwrap{cls}">{cap}<table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table></div>')
        elif t == "box":
            k = b["kind"]; title = b["title"]
            lab = BOX_TITLES[k]
            head = f'<div class="bx-head"><span class="bx-chip">{lab}</span>' + (f'<span class="bx-title">{inline(title)}</span>' if title else "") + "</div>"
            out.append(f'<div class="bx bx-{k}">{head}<div class="bx-body">{render(b["blocks"], True)}</div></div>')
    return "\n".join(out)


def words(blocks):
    n = 0
    for b in blocks:
        if b["t"] == "p": n += len(plain(b["text"]).split())
        elif b["t"] in ("ul", "ol"): n += sum(len(plain(x).split()) for x in b["items"])
        elif b["t"] == "box": n += words(b["blocks"])
        elif b["t"] == "table": n += sum(len(c.split()) for r in b["rows"] for c in r)
    return n
