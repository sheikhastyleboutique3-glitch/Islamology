# -*- coding: utf-8 -*-
from fig_base import *
import math


@fig("body_systems", 760, "أجهزة الجسم الرئيسية: لكلٍّ منها وظيفة، لكنها تعمل معاً بوصفها منظومة واحدة.", "رسم توضيحي مبسّط، وليس مرجعاً تشريحياً")
def _(f):
    cx = 500
    f.add(glow(cx, 380, 330, "_b"))
    body = f"{NAVY2}"
    f.add(circle(cx, 105, 58, body, GOLD, 2, 0.9))
    f.add(rect(cx - 22, 150, 44, 40, body, None))
    f.add(path("M400,195 Q500,170 600,195 L618,330 Q612,420 588,480 L412,480 Q388,420 382,330 Z", fill=body, stroke=GOLD, sw=2, fop=0.9))
    f.add(line(395, 205, 330, 380, NAVY2, 40), line(605, 205, 670, 380, NAVY2, 40))
    f.add(line(330, 380, 310, 470, NAVY2, 36), line(670, 380, 690, 470, NAVY2, 36))
    f.add(line(440, 470, 430, 690, NAVY2, 50), line(560, 470, 570, 690, NAVY2, 50))
    f.add(path("M395,205 L330,380 L310,470", stroke=GOLD, sw=1.5, op=.5), path("M605,205 L670,380 L690,470", stroke=GOLD, sw=1.5, op=.5))
    # الدماغ
    f.add(ellipse(cx, 98, 40, 30, TEAL, TEAL, 1.5, .55))
    f.add(path("M470,98 Q485,80 500,98 T530,98", stroke=IVORY, sw=1.5, op=.7))
    # الغدد الصماء
    f.add(ellipse(cx - 12, 188, 12, 7, VIOLET, None, 1, .95), ellipse(cx + 12, 188, 12, 7, VIOLET, None, 1, .95))
    f.add(ellipse(450, 345, 14, 8, VIOLET, None, 1, .95, 25), ellipse(550, 345, 14, 8, VIOLET, None, 1, .95, -25))
    # الرئتان
    f.add(path("M488,215 Q430,225 425,310 Q430,335 480,320 Z", fill=BLUE, stroke=BLUE, sw=1.5, fop=.55))
    f.add(path("M512,215 Q570,225 575,310 Q570,335 520,320 Z", fill=BLUE, stroke=BLUE, sw=1.5, fop=.55))
    # القلب
    f.add(path("M500,300 C455,270 470,240 500,262 C530,240 545,270 500,300 Z", fill=ROSE, stroke=ROSE, sw=1.5, fop=.9))
    # الهضمي
    f.add(path("M530,330 Q585,335 570,375 Q545,395 520,365 Z", fill=ORANGE, stroke=ORANGE, fop=.6))
    f.add(path("M440,400 Q500,380 560,400 Q570,430 540,440 Q500,420 460,440 Q430,430 440,400 Z", fill="none", stroke=ORANGE, sw=3, op=.9))
    f.add(path("M455,418 Q500,405 545,418", stroke=ORANGE, sw=2.5, op=.9))
    # المناعي: عقد وطحال
    for (x, y) in [(470, 182), (532, 182), (420, 215), (580, 215), (455, 470), (545, 470)]:
        f.add(circle(x, y, 6, GREEN, None, 1, .95))
    f.add(ellipse(580, 350, 11, 20, GREEN, None, 1, .8))
    # قيادات وتسميات
    L = [  # (label, side, y, ox, oy, color)
        ("الدماغ والجهاز العصبي", "r", 90, 540, 98, TEAL),
        ("الغدد الصماء (الهرمونات)", "r", 180, 515, 188, VIOLET),
        ("القلب والدورة الدموية", "r", 270, 530, 275, ROSE),
        ("الجهاز المناعي\n(العقد والطحال)", "r", 355, 580, 350, GREEN),
        ("الجهاز الهضمي", "r", 430, 560, 425, ORANGE),
        ("الرئتان والجهاز التنفسي", "l", 270, 440, 280, BLUE),
        ("الغدد الكظرية (فوق الكليتين)", "l", 345, 440, 345, VIOLET),
        ("العقد اللمفية", "l", 215, 425, 215, GREEN),
    ]
    for (t, side, y, ox, oy, col) in L:
        if side == "r":
            f.add(line(ox, oy, 735, y, col, 1.4, op=.8), circle(ox, oy, 3.5, col, None))
            f.label(860, y, t, 250, 9, IVORY, "c")
        else:
            f.add(line(ox, oy, 265, y, col, 1.4, op=.8), circle(ox, oy, 3.5, col, None))
            f.label(140, y, t, 250, 9, IVORY, "c")
    f.label(500, 735, "الاتزان الداخلي يعتمد على تواصل هذه الأجهزة بالإشارات الكهربائية والكيميائية", 800, 8.5, GOLD)


@fig("hierarchy", 330, "من الخلية إلى الكائن الحي: مستويات متدرجة من التنظيم، وكل مستوى يظهر فيه ما لا يظهر في المستوى الذي قبله.", "رسم توضيحي")
def _(f):
    names = ["خلية", "نسيج", "عضو", "جهاز", "كائن حي"]
    bw, gap = 150, 52; x0 = 1000 - 21 - bw
    cols = [TEAL, BLUE, ROSE, ORANGE, GOLD]
    for i, n in enumerate(names):
        x = x0 - i * (bw + gap)
        box(f, x, 70, bw, 170, cols[i], NAVY2)
        cx, cy = x + bw / 2, 150
        if i == 0:
            f.add(circle(cx, cy, 48, TEAL, TEAL, 2, .25), circle(cx - 5, cy + 3, 18, GOLD, GOLD, 1, .6))
        elif i == 1:
            for r in range(3):
                for c in range(4): f.add(circle(x + 30 + c * 30, 118 + r * 30, 12, BLUE, BLUE, 1, .35))
        elif i == 2:
            f.add(path(f"M{cx},{cy+40} C{cx-60},{cy} {cx-40},{cy-50} {cx},{cy-18} C{cx+40},{cy-50} {cx+60},{cy} {cx},{cy+40} Z", fill=ROSE, stroke=ROSE, fop=.6))
        elif i == 3:
            pts = [(cx - 45, cy - 20), (cx, cy - 40), (cx + 45, cy - 15), (cx + 20, cy + 35), (cx - 35, cy + 30)]
            for a in pts:
                for b in pts: f.add(line(a[0], a[1], b[0], b[1], ORANGE, 1, op=.5))
            for a in pts: f.add(circle(a[0], a[1], 8, ORANGE, None))
        else:
            f.add(circle(cx, cy - 32, 14, GOLD, None), line(cx, cy - 16, cx, cy + 22, GOLD, 5), line(cx - 24, cy - 6, cx + 24, cy - 6, GOLD, 5), line(cx, cy + 22, cx - 18, cy + 52, GOLD, 5), line(cx, cy + 22, cx + 18, cy + 52, GOLD, 5))
        f.label(cx, 265, n, bw, 11, cols[i], bold=True)
        if i < 4: f.add(arrow(x - 8, 155, x - gap + 8, 155, GOLD, 2.5, 12))
    f.label(500, 25, "كلما ارتقينا مستوى ظهرت خصائص جديدة لا تُرى في الأجزاء منفردة", 700, 9, GREY)
    f.label(500, 310, "المستويات التالية في الكتاب: الدماغ والوعي ثم الإنسان في مجتمعه وكونه", 700, 8.5, GREY)


@fig("homeostasis", 520, "حلقة التغذية الراجعة السالبة: الجسم يقيس المتغيّر ويقارنه بالقيمة المرجعية ثم يصحّح الانحراف.", "رسم توضيحي")
def _(f):
    f.add(glow(500, 260, 300))
    nodes = {"var": (500, 430, "المتغيّر المضبوط", "مثال: حرارة الجسم ≈ 37 °م", TEAL),
             "sen": (170, 250, "المستقبِلات (الحسّاسات)", "خلايا عصبية في الجلد وما تحت المهاد", BLUE),
             "ctl": (500, 90, "مركز التحكم", "الدماغ (ما تحت المهاد) يقارن بالقيمة المرجعية", GOLD),
             "eff": (830, 250, "المنفِّذات", "غدد عرقية، أوعية دموية، عضلات", ROSE)}
    for k, (x, y, t, s, c) in nodes.items():
        box(f, x - 150, y - 45, 300, 90, c, NAVY2, 14)
        f.label(x, y - 17, t, 290, 10.5, c, bold=True)
        f.label(x, y + 14, s, 280, 8, IVORY)
    f.add(curve_arrow(250, 395, 160, 340, 170, 300, GOLD), curve_arrow(160, 205, 200, 130, 350, 110, GOLD))
    f.add(curve_arrow(650, 110, 800, 130, 830, 205, GOLD), curve_arrow(830, 300, 820, 390, 660, 425, GOLD))
    f.label(500, 255, "تغذية راجعة سالبة", 220, 12, GOLD, bold=True)
    f.label(500, 285, "الانحراف يُصحَّح فيعود المتغيّر إلى نطاقه", 330, 8.5, GREY)
    f.label(500, 490, "ارتفاع الحرارة ← تعرّق وتوسّع الأوعية ← انخفاض الحرارة.   انخفاضها ← قشعريرة وتضيّق الأوعية ← ارتفاعها.", 940, 8.5, GREY)


@fig("energy_flow", 560, "رحلة الطاقة: من الرابطة الكيميائية في الطعام إلى ATP داخل الخلية، ثم إلى الحركة والإشارات العصبية والحرارة.", "رسم توضيحي؛ النسب تقريبية")
def _(f):
    steps = [("الطعام", "كربوهيدرات، دهون، بروتينات", ORANGE), ("الهضم والامتصاص", "تفكيك إلى غلوكوز وأحماض دهنية وأمينية", GREEN),
             ("الدم", "ينقل الوقود والأكسجين", ROSE), ("الميتوكوندريا", "أكسدة الوقود بالأكسجين", TEAL), ("جزيء ATP", "عملة الطاقة داخل الخلية", GOLD)]
    bw = 160; gap = 35; x0 = 1000 - 30 - bw
    for i, (t, s, c) in enumerate(steps):
        x = x0 - i * (bw + gap)
        box(f, x, 60, bw, 120, c, NAVY2, 12)
        f.label(x + bw / 2, 92, t, bw - 10, 10.5, c, bold=True)
        f.label(x + bw / 2, 140, s, bw - 16, 7.8, IVORY)
        if i < 4: f.add(arrow(x - 4, 120, x - gap + 4, 120, GOLD, 2.5, 12))
    f.add(arrow(210, 185, 210, 260, GOLD, 2.5), arrow(210, 185, 440, 260, GOLD, 2.5), arrow(210, 185, 670, 260, GOLD, 2.5))
    uses = [("الانقباض العضلي والحركة", 670, BLUE), ("الإشارات العصبية ومضخات الأيونات", 440, TEAL), ("البناء الحيوي وإصلاح الخلايا", 210, GREEN)]
    for t, x, c in uses:
        box(f, x - 105, 265, 210, 70, c, NAVY2, 10)
        f.label(x, 300, t, 195, 8.8, IVORY)
    f.add(arrow(795, 185, 880, 270, ROSE, 2.5, 12, dash="6 5"))
    box(f, 800, 270, 185, 66, ROSE, NAVY2, 10); f.label(892, 303, "حرارة الجسم\n(ناتج حتمي)", 170, 9, ROSE)
    # شريط التوزيع
    f.label(500, 385, "توزيع تقريبي لطاقة الغلوكوز عند أكسدته في الخلية", 700, 10, GOLD, bold=True)
    f.add(rect(150, 410, 700, 44, NAVY2, GOLD, 1.5, 6))
    f.add(rect(450, 410, 400, 44, TEAL, None, 0, 6, .75), rect(150, 410, 300, 44, ROSE, None, 0, 6, .7))
    f.label(650, 432, "≈ 40% يُحفَظ في ATP", 380, 9.5, BLACK, bold=True)
    f.label(300, 432, "≈ 60% يتحوّل إلى حرارة", 280, 9.5, BLACK, bold=True)
    f.label(500, 495, "القيم تقريبية وتختلف بحسب الظروف ونوع الوقود؛ الحرارة الناتجة هي ما يحفظ حرارة الجسم قرب 37 °م.", 900, 8.3, GREY)
    f.label(500, 530, "الغلوكوز + الأكسجين ← ثاني أكسيد الكربون + ماء + طاقة (جزء منها في ATP)", 800, 8.8, IVORY)


@fig("mitochondria", 630, "قطاع تخطيطي في الميتوكوندريا: سلسلة نقل الإلكترونات تضخّ البروتونات عبر الغشاء الداخلي، وعودتها عبر إنزيم ATP synthase تُصنّع ATP.", "رسم توضيحي مبسّط وليس صورة مجهرية")
def _(f):
    cx, cy, rx, ry = 500, 310, 340, 195
    f.add(glow(cx, cy, 380, "_t"))
    f.add(ellipse(cx, cy, rx, ry, "#14304A", TEAL, 4, .95))
    ix, iy = 295, 140
    def yt(x): return cy - iy * math.sqrt(max(0, 1 - ((x - cx) / ix) ** 2))
    def yb(x): return cy + iy * math.sqrt(max(0, 1 - ((x - cx) / ix) ** 2))
    d = f"M{cx-ix},{cy}"
    xs = [285, 365, 445, 525, 605, 685]
    pts_top = []
    d_top = ""
    cur = cx - ix
    d = f"M{cur},{cy} "
    for x in range(int(cx - ix), int(cx + ix) + 1, 20):
        d += f"L{x},{yt(x):.1f} "
    # شقوق علوية
    d2 = f"M{cx-ix+10},{yt(cx-ix+10):.1f} "
    segs = ""
    base = []
    for k, x in enumerate([330, 410, 490, 570, 650]):
        pass
    inner = f"M{cx-ix},{cy} "
    xt = [330, 410, 490, 570, 650]
    px = cx - ix
    for x in xt:
        inner += f"L{x-16},{yt(x-16):.1f} L{x-16},{yt(x)+95:.1f} Q{x},{yt(x)+115:.1f} {x+16},{yt(x)+95:.1f} L{x+16},{yt(x+16):.1f} "
    inner += f"L{cx+ix},{cy} "
    xb = [370, 450, 530, 610]
    for x in reversed(xb):
        inner += f"L{x+16},{yb(x+16):.1f} L{x+16},{yb(x)-95:.1f} Q{x},{yb(x)-115:.1f} {x-16},{yb(x)-95:.1f} L{x-16},{yb(x-16):.1f} "
    inner += "Z"
    f.add(path(inner, fill="#1C5A66", stroke=GOLD, sw=3.5, fop=.55))
    # مركبات السلسلة وATP synthase على الأغشية
    for x in [330, 410, 490, 570, 650]:
        y = yt(x) + 5
        f.add(rect(x - 22, y - 8, 14, 22, ORANGE, None, 0, 3, .95), rect(x - 3, y - 8, 14, 22, VIOLET, None, 0, 3, .95), rect(x + 16, y - 8, 14, 22, BLUE, None, 0, 3, .95))
    for x in [350, 430, 510, 590]:
        y = yb(x) - 3
        f.add(circle(x, y - 22, 13, GOLD, None, 1, .95), rect(x - 3, y - 12, 6, 14, GOLD, None, 0, 1, .9))
        f.add(arrow(x + 30, y + 45, x + 4, y + 8, GREEN, 1.8, 8))
    for x in [345, 425, 505, 585, 665]:
        f.add(arrow(x - 20, yt(x) - 22, x - 20, yt(x) + 24, ROSE, 1.8, 8))
    # عمق
    f.add(circle(cx, cy + 5, 7, GOLD, None, 1, .0))
    f.label(cx, 312, "المصفوفة (Matrix): دورة كريبس وأكسدة الأحماض الدهنية", 420, 8.5, IVORY)
    f.label(cx, 88, "الحيّز بين الغشاءين: تتراكم فيه البروتونات (H⁺)", 440, 8.5, ROSE)
    f.label(cx, 262, "الغشاء الداخلي ذو الطيّات (Cristae)", 340, 8.5, GOLD)
    # مفاتيح
    f.label(150, 560, "إنزيم ATP synthase", 220, 8.5, GOLD); f.add(circle(150, 530, 8, GOLD, None))
    f.label(500, 560, "مركبات سلسلة نقل الإلكترونات", 280, 8.5, IVORY)
    f.add(rect(465, 520, 12, 18, ORANGE, None, 0, 2), rect(483, 520, 12, 18, VIOLET, None, 0, 2), rect(501, 520, 12, 18, BLUE, None, 0, 2))
    f.label(840, 560, "اتجاه تدفّق البروتونات", 220, 8.5, ROSE); f.add(arrow(845, 515, 845, 543, ROSE, 2, 9))
    # مدخلات ومخرجات
    f.add(arrow(60, 310, 150, 310, GREEN, 3, 14), arrow(850, 310, 940, 310, GOLD, 3, 14))
    f.label(95, 275, "داخل: غلوكوز + أكسجين", 190, 8.5, GREEN, "c")
    f.label(905, 275, "خارج: ATP + CO₂ + ماء", 190, 8.5, GOLD, "c")
    f.label(500, 605, "نحو 30–32 جزيء ATP لكل جزيء غلوكوز مؤكسَد بالكامل (تقدير الكتب الدراسية)", 880, 8.5, GREY)


@fig("neuron", 520, "الخلية العصبية: الشجيرات تستقبل، والجسم الخلوي يدمج، والمحور ينقل الإشارة إلى نهايات تتصل بخلايا أخرى.", "رسم توضيحي مبسّط؛ الأبعاد غير متناسبة")
def _(f):
    f.add(glow(740, 260, 190, "_b"))
    sx, sy = 740, 260
    # شجيرات
    br = [(840, 160), (870, 230), (860, 300), (835, 370), (800, 120), (810, 410)]
    for (x, y) in br:
        f.add(path(f"M{sx+30},{sy} Q{(sx+x)/2+20},{(sy+y)/2} {x},{y}", stroke=BLUE, sw=4, op=.95))
        f.add(path(f"M{x},{y} l{28},{-24}", stroke=BLUE, sw=2.5), path(f"M{x},{y} l{30},{12}", stroke=BLUE, sw=2.5))
    f.add(circle(sx, sy, 62, "#24456E", BLUE, 3, .95), circle(sx - 3, sy, 24, GOLD, GOLD, 1, .55))
    # المحور
    f.add(line(sx - 62, sy, 240, sy, GREY, 5))
    f.add(poly([(sx - 62, sy - 14), (sx - 100, sy), (sx - 62, sy + 14)], fill="#24456E", stroke=BLUE, sw=2))
    for i, x in enumerate(range(600, 260, -80)):
        f.add(rect(x - 55, sy - 20, 60, 40, GOLD, None, 0, 18, .85))
    # نهايات
    for (dy, yy) in [(-70, 190), (-30, 235), (30, 290), (70, 335)]:
        f.add(path(f"M240,{sy} Q190,{sy+dy*0.5} 140,{sy+dy}", stroke=GREY, sw=3))
        f.add(circle(130, sy + dy, 13, TEAL, TEAL, 1.5, .5))
    f.add(arrow(780, 450, 200, 450, GOLD, 3, 14))
    f.label(500, 480, "اتجاه انتقال الإشارة", 300, 9.5, GOLD)
    f.label(860, 85, "الشجيرات (Dendrites)", 220, 9.5, BLUE)
    f.label(745, 345, "الجسم الخلوي (Soma)\nوفيه النواة", 200, 9, IVORY)
    f.label(430, 205, "الغمد الميليني (Myelin)", 240, 9, GOLD)
    f.label(480, 322, "عقدة رانفييه (Node of Ranvier)", 250, 8.5, IVORY)
    f.add(line(480, 302, 520, 270, GREY, 1.2, op=.8), line(430, 220, 430, 242, GOLD, 1.2, op=.8))
    f.label(120, 140, "النهايات المحورية (Axon terminals)", 230, 9, TEAL)
    f.label(405, 295, "المحور (Axon)", 180, 9.5, IVORY)
    f.label(500, 25, "بنحو 86 مليار خلية عصبية في دماغ الإنسان البالغ (تقدير)", 700, 9, GREY)


@fig("synapse", 560, "المشبك الكيميائي: وصول الجهد الكهربائي يحرّر ناقلاً عصبياً يعبر الشق ويرتبط بمستقبلاته في الخلية التالية.", "رسم توضيحي مبسّط")
def _(f):
    f.add(path("M180,60 Q180,40 220,40 L780,40 Q820,40 820,60 L820,190 Q810,255 700,255 L300,255 Q190,255 180,190 Z", fill="#1B3C5C", stroke=TEAL, sw=3, fop=.9))
    for (x, y) in [(300, 100), (380, 150), (470, 100), (540, 175), (620, 110), (700, 170), (430, 200), (600, 200)]:
        f.add(circle(x, y, 22, NAVY2, GOLD, 2), *[circle(x + dx, y + dy, 3.5, GOLD) for dx, dy in [(-8, -4), (6, -8), (2, 8), (9, 4)]])
    f.add(rect(250, 255, 500, 40, "none", None))
    f.add(rect(180, 335, 640, 175, "#2A3C5A", BLUE, 3, 12, .95))
    for x in [270, 370, 470, 570, 670]:
        f.add(path(f"M{x-22},335 Q{x},375 {x+22},335", stroke=ROSE, sw=4), circle(x, 372, 0))
    for (x, y) in [(300, 290), (350, 310), (385, 280), (470, 305), (520, 285), (565, 312), (610, 290), (660, 300), (680, 285)]:
        f.add(circle(x, y, 4.5, GOLD, None))
    f.add(arrow(340, 270, 345, 325, GOLD, 2.5, 11, dash="5 4"), arrow(520, 265, 520, 325, GOLD, 2.5, 11, dash="5 4"))
    f.add(rect(240, 235, 22, 30, ORANGE, None, 0, 4), rect(740, 235, 22, 30, ORANGE, None, 0, 4))
    f.add(arrow(150, 20, 150, 62, GOLD, 3, 13))
    f.label(150, 85, "وصول جهد\nالفعل", 120, 8.5, GOLD)
    f.label(845, 140, "النهاية قبل المشبكية\n(Presynaptic terminal)", 190, 9, TEAL)
    f.label(500, 275, "الشق المشبكي (Synaptic cleft) ≈ 20–40 نانومتراً", 460, 8.5, IVORY)
    f.label(845, 420, "الخلية بعد المشبكية\n(Postsynaptic cell)", 190, 9, BLUE)
    f.label(500, 395, "مستقبلات (Receptors)", 200, 9, ROSE)
    f.label(150, 190, "حويصلات تحمل\nالناقل العصبي", 130, 8.5, GOLD)
    f.label(130, 285, "قنوات الكالسيوم", 130, 8, ORANGE)
    f.add(line(190, 190, 250, 160, GOLD, 1.2, op=.7))
    f.label(500, 465, "ارتباط الناقل بالمستقبِل يفتح قنوات أيونية فيتغيّر جهد الخلية التالية: تنبيه أو تثبيط", 700, 8.8, IVORY)
    f.label(500, 495, "ثم يُزال الناقل بإعادة الامتصاص أو التحلّل الإنزيمي فتنتهي الإشارة", 700, 8.5, GREY)


@fig("action_potential", 540, "جهد الفعل: تغيّر كهربائي سريع عبر غشاء الخلية العصبية، يستمر نحو جزء من الألف من الثانية.", "رسم توضيحي؛ القيم تقريبية")
def _(f):
    x0, x1, y0, y1 = 150, 940, 40, 440
    def Y(mv): return y0 + (50 - mv) / 130 * (y1 - y0)
    def X(t): return x0 + t * (x1 - x0)
    f.add(arrow(x0, y1, x1 + 10, y1, GREY, 2), arrow(x0, y1, x0, y0 - 10, GREY, 2))
    f.add(line(x0, Y(0), x1, Y(0), GREY, 1, dash="3 6", op=.6))
    f.add(line(x0, Y(-70), x1, Y(-70), TEAL, 1.5, dash="7 6"), line(x0, Y(-55), x1, Y(-55), ROSE, 1.5, dash="7 6"))
    pts = [(0, -70), (.1, -70), (.18, -66), (.25, -56), (.29, -30), (.32, 20), (.345, 40), (.37, 20), (.42, -30), (.47, -65), (.52, -78), (.6, -75), (.7, -71), (.8, -70), (1, -70)]
    P = [(X(t), Y(v)) for t, v in pts]
    f.add(path(smooth(P, 1.0), stroke=GOLD, sw=5))
    f.add(circle(X(.25), Y(-56), 7, ROSE, None), circle(X(.345), Y(40), 7, GOLD, None), circle(X(.52), Y(-78), 7, BLUE, None))
    for v in (50, 0, -70):
        f.label(100, Y(v), f"{v:+d}".replace("-", "−").replace("+", "+") if v else "0", 70, 9, GREY)
    f.label(110, 20, "الجهد (mV)", 110, 9, GREY)
    f.label(880, 470, "الزمن (ms) ←", 200, 9, GREY)
    f.label(300, Y(-70) + 24, "جهد الراحة ≈ −70 mV", 230, 8.5, TEAL)
    f.label(250, Y(-55) - 22, "العتبة ≈ −55 mV", 200, 8.5, ROSE)
    f.label(X(.15), Y(30), "1) الإزالة السريعة\nللاستقطاب: دخول Na⁺", 210, 8.5, IVORY)
    f.label(X(.58), Y(40), "2) عودة الاستقطاب:\nخروج K⁺", 200, 8.5, IVORY)
    f.label(X(.70), Y(-78) + 12, "3) فرط الاستقطاب\nثم العودة للراحة", 200, 8.5, IVORY)
    f.label(500, 520, "قاعدة الكل أو لا شيء: إذا بلغ التنبيه العتبة نشأ جهد الفعل بمقدار ثابت تقريباً", 800, 8.5, GREY)


@fig("brain_energy", 390, "الدماغ عضو صغير الكتلة كبير الاستهلاك: يشكّل نحو 2% من كتلة الجسم ويستهلك نحو 20% من طاقته أثناء الراحة.", "رسم بياني توضيحي؛ القيم تقديرية (Raichle & Gusnard, 2002)")
def _(f):
    f.add(rect(160, 70, 760, 56, NAVY2, GREY, 1.5, 8), rect(160, 70, 760 * 0.02, 56, TEAL, None, 0, 4))
    f.add(rect(160, 200, 760, 56, NAVY2, GREY, 1.5, 8), rect(160, 200, 760 * 0.20, 56, GOLD, None, 0, 4))
    f.label(540, 45, "نسبة كتلة الدماغ من كتلة الجسم", 500, 10.5, TEAL, bold=True)
    f.label(540, 175, "نسبة استهلاك الدماغ من طاقة الجسم أثناء الراحة", 560, 10.5, GOLD, bold=True)
    f.label(200, 98, "≈ 2%", 80, 11, IVORY, bold=True); f.label(340, 228, "≈ 20%", 100, 11, BLACK, bold=True)
    f.label(500, 335, "ويُعتقد أن الجزء الأكبر من هذه الطاقة يُنفَق على الإشارات بين الخلايا العصبية والحفاظ على جاهزيتها (Attwell & Laughlin, 2001)", 880, 8.8, GREY)
    f.add(line(160, 150, 920, 150, GREY, 1, op=.0))
    for i in range(0, 101, 25):
        f.add(line(160 + 7.6 * i, 262, 160 + 7.6 * i, 272, GREY, 1.5)); f.label(160 + 7.6 * i, 285, f"{i}%", 60, 7.5, GREY)
