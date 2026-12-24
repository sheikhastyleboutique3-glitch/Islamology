# -*- coding: utf-8 -*-
from fig_base import *
import math, random


def leader(f, ox, oy, lx, ly, col, dot=True):
    f.add(line(ox, oy, lx, ly, col, 1.4, op=.85))
    if dot: f.add(circle(ox, oy, 4, col, None))


@fig("inner_speech", 590, "الكلام الداخلي: مناطق اللغة والحركة والسمع تتعاون من دون صوت مسموع. المخطط تبسيطي، والمناطق متداخلة وظيفياً.", "رسم تخطيطي لنصف الكرة الأيسر؛ وليس صورة تصويرية للدماغ")
def _(f):
    f.add(glow(500, 240, 300, "_t"))
    brain = "M215,270 C195,190 270,100 380,95 C470,70 600,80 665,130 C760,160 805,250 765,310 C745,340 715,345 690,335 C680,375 640,395 600,380 C575,415 520,420 485,385 C445,400 395,395 380,355 C330,350 290,340 270,320 C240,320 222,300 215,270 Z"
    f.add(path(brain, fill="#1F4A58", stroke=TEAL, sw=3.5, fop=.8))
    f.add(path("M600,380 C640,420 690,415 705,395 L690,335", fill="#1B3F4D", stroke=TEAL, sw=2.5, fop=.8))   # مخيخ
    f.add(path("M440,395 L430,470 Q470,490 510,470 L505,398", fill="#1B3F4D", stroke=TEAL, sw=2.5, fop=.8))   # جذع
    f.add(path("M430,100 C440,170 450,250 440,330", stroke=GOLD, sw=2, op=.6, dash="4 5"))
    f.add(path("M300,310 C380,300 420,350 560,340", stroke=GREY, sw=2, op=.6))
    # المناطق
    f.add(ellipse(335, 280, 36, 28, ROSE, ROSE, 2, .55))                     # بروكا
    f.add(ellipse(445, 190, 18, 68, GOLD, GOLD, 2, .5, 10))                  # القشرة الحركية
    f.add(ellipse(500, 335, 34, 24, BLUE, BLUE, 2, .55))                     # السمعية
    f.add(ellipse(590, 300, 38, 30, VIOLET, VIOLET, 2, .55))                 # فيرنيكه
    f.add(curve_arrow(595, 268, 460, 140, 345, 252, GOLD, 3.5, 14, "7 5"))
    # التسميات
    leader(f, 320, 262, 200, 150, ROSE); f.label(170, 125, "منطقة بروكا (Broca)", 200, 8.8, ROSE, bold=True); f.label(170, 150, "تخطيط الكلام وصياغته", 200, 8, IVORY)
    leader(f, 445, 135, 440, 55, GOLD); f.label(440, 38, "القشرة الحركية وما قبل الحركية", 300, 8.8, GOLD, bold=True)
    leader(f, 500, 355, 410, 520, BLUE); f.label(310, 520, "القشرة السمعية: «سماع» الصوت الداخلي", 330, 8.8, BLUE, bold=True)
    leader(f, 600, 318, 760, 450, VIOLET); f.label(830, 450, "منطقة فيرنيكه (Wernicke)", 230, 8.8, VIOLET, bold=True); f.label(830, 475, "فهم المعنى", 200, 8, IVORY)
    f.label(500, 205, "الحزمة المقوّسة (Arcuate fasciculus)", 330, 8, GOLD)
    # سلسلة
    f.label(850, 120, "نية التفكير", 130, 8.5, IVORY)
    f.label(500, 560, "نية ← صياغة لغوية ← أمر حركي شديد الكفّ + نسخة تنبؤية (Corollary discharge) ← إحساس سمعي داخلي", 900, 8.8, GOLD)


@fig("eeg_waves", 700, "نطاقات الموجات الدماغية الشائعة كما يسجّلها تخطيط الدماغ (EEG): كلّ تسجيل حقيقي مزيج من عدة ترددات في وقت واحد.", "رسم توضيحي؛ الأشكال مبسّطة وليست تسجيلاً حقيقياً")
def _(f):
    random.seed(7)
    rows = [("دلتا (Delta)", "≈ 0.5–4 Hz", 1.5, 34, BLUE), ("ثيتا (Theta)", "≈ 4–8 Hz", 3.5, 26, TEAL), ("ألفا (Alpha)", "≈ 8–13 Hz", 6, 22, GREEN),
            ("بيتا (Beta)", "≈ 13–30 Hz", 13, 14, ORANGE), ("غاما (Gamma)", "≈ 30–100 Hz", 30, 9, ROSE)]
    for i, (n, hz, cyc, amp, col) in enumerate(rows):
        y = 85 + i * 92
        f.add(line(190, y + amp + 12, 760, y + amp + 12, GREY, 1, op=.18))
        pts = []
        for k in range(0, 561):
            t = k / 560
            v = amp * math.sin(2 * math.pi * cyc * t) + amp * .25 * math.sin(2 * math.pi * cyc * 2.7 * t + 1) + random.uniform(-1, 1) * amp * .08
            pts.append((200 + k, y - v))
        f.add(polyline(pts, col, 2.4))
        f.label(880, y - 8, n, 200, 10, col, bold=True)
        f.label(880, y + 18, hz, 200, 8.8, IVORY)
        f.label(95, y, "1 ثانية →", 120, 7.5, GREY) if i == 0 else None
    # قناع الرأس
    cx, cy, r = 220, 585, 60
    f.add(circle(cx, cy, r, NAVY2, GOLD, 2.5), poly([(cx - 9, cy - r + 1), (cx, cy - r - 14), (cx + 9, cy - r + 1)], NAVY2, GOLD, 2))
    for dx, dy in [(-35, -30), (0, -38), (35, -30), (-42, 0), (-18, 0), (18, 0), (42, 0), (-35, 32), (0, 40), (35, 32)]:
        f.add(circle(cx + dx, cy + dy, 6, ROSE, None, 1, .9))
    f.label(cx, 660, "أقطاب على فروة الرأس", 200, 8.5, IVORY)
    f.add(arrow(300, 585, 400, 585, GOLD, 3, 13))
    f.add(rect(400, 545, 120, 80, NAVY2, GOLD, 1.5, 8)); f.label(460, 585, "مضخِّم\nورقمنة", 110, 8.5, GOLD)
    f.add(arrow(520, 585, 590, 585, GOLD, 3, 13))
    mix = []
    for k in range(0, 321):
        t = k / 320
        v = 16 * math.sin(2 * math.pi * 2 * t) + 10 * math.sin(2 * math.pi * 6 * t + .6) + 8 * math.sin(2 * math.pi * 10 * t) + 5 * math.sin(2 * math.pi * 22 * t) + random.uniform(-3, 3)
        mix.append((595 + k * .8, 585 - v))
    f.add(polyline(mix, GOLD, 2))
    f.label(730, 660, "التسجيل الفعلي: مزيج من النطاقات", 330, 8.5, GOLD)
    f.label(500, 36, "الفروق في السعة والتردد بين النطاقات", 400, 9, GREY)


@fig("wave_anatomy", 520, "تشريح الموجة: السعة والطول الموجي والزمن الدوري والتردد والطور.", "رسم توضيحي")
def _(f):
    y0, amp = 230, 105
    x0, x1 = 130, 880
    cycles = 2.5
    f.add(arrow(100, y0, 930, y0, GREY, 2, 12), arrow(x0, 400, x0, 50, GREY, 2, 12))
    f.add(polyline(sine_pts(x0, x1, y0, amp, cycles, 320), GOLD, 4.5))
    lam = (x1 - x0) / cycles
    f.add(line(x0 + lam / 4, y0 - amp - 25, x0 + lam / 4 + lam, y0 - amp - 25, TEAL, 2.5), line(x0 + lam / 4, y0 - amp - 36, x0 + lam / 4, y0 - amp - 14, TEAL, 2), line(x0 + lam / 4 + lam, y0 - amp - 36, x0 + lam / 4 + lam, y0 - amp - 14, TEAL, 2))
    f.add(arrow(x0 + lam / 4 + 2 * lam - 5, y0, x0 + lam / 4 + 2 * lam - 5, y0 - amp + 3, ROSE, 3, 12), arrow(x0 + lam / 4 + 2 * lam - 5, y0, x0 + lam / 4 + 2 * lam - 5, y0 - 2, ROSE, 0.1, 1))
    f.add(circle(x0 + lam / 4, y0 - amp, 6, GOLD, None), circle(x0 + lam / 4 + lam, y0 - amp, 6, GOLD, None), circle(x0 + 3 * lam / 4, y0 + amp, 6, BLUE, None))
    f.label(x0 + lam / 4 + lam / 2, y0 - amp - 55, "الطول الموجي λ", 250, 10, TEAL, bold=True)
    f.label(x0 + lam / 4 + 2 * lam + 48, y0 - amp / 2, "السعة", 120, 10, ROSE, bold=True)
    f.label(x0 + 3 * lam / 4, y0 + amp + 28, "قاع الموجة", 150, 8.5, BLUE)
    f.label(x0 + lam / 4 + lam, y0 - amp - 6, "", 10, 8, IVORY)
    f.label(860, y0 + 30, "الزمن أو المسافة", 160, 8.5, GREY)
    f.label(70, 60, "الإزاحة", 100, 8.5, GREY)
    # معادلات
    f.add(rect(130, 420, 740, 70, NAVY2, GOLD, 1.5, 10))
    f.label(255, 455, "f = 1 / T", 200, 12, GOLD, font="serif"); f.label(500, 455, "v = f × λ", 200, 12, GOLD, font="serif")
    f.label(745, 442, "التردد f بالهرتز: دورات في الثانية", 220, 8.3, IVORY); f.label(745, 466, "الزمن الدوري T بالثانية", 220, 8.3, IVORY)


@fig("spectrum", 600, "ظواهر مختلفة الطبيعة قد تُقاس كلها بالهرتز: التردد وحده لا يحدّد نوع الظاهرة.", "رسم توضيحي؛ المحور لوغاريتمي")
def _(f):
    lo, hi = -1, 15
    def X(fr): return 190 + (math.log10(fr) - lo) / (hi - lo) * 750
    items = [("إيقاع القلب (≈ 1–2 Hz)", 1, 2, "mech"), ("موجات الدماغ في EEG (≈ 0.5–100 Hz)", 0.5, 100, "bio"), ("الصوت المسموع للإنسان (≈ 20–20,000 Hz)", 20, 20000, "mech"),
             ("الموجات فوق الصوتية الطبية (≈ 2–15 MHz)", 2e6, 1.5e7, "mech"), ("إذاعة FM (≈ 88–108 MHz)", 8.8e7, 1.08e8, "em"), ("شبكة Wi-Fi (≈ 2.4 GHz)", 2.4e9, 2.5e9, "em"), ("الضوء المرئي (≈ 4–7.5 × 10¹⁴ Hz)", 4e14, 7.5e14, "em")]
    col = dict(mech=GOLD, bio=TEAL, em=VIOLET)
    for i, (n, a, b, k) in enumerate(items):
        y = 85 + i * 62
        f.add(line(190, y + 18, 940, y + 18, GREY, 1, op=.15))
        f.add(rect(X(a), y, max(X(b) - X(a), 8), 36, col[k], None, 0, 6, .85))
        f.label(X(a) + (X(b) - X(a)) / 2 if X(a) > 560 else X(b) + 5, y - 14 if X(a) > 560 else y + 18, n, 330, 8.3, IVORY, "c") if False else None
        f.label(560 if X(a) < 560 else 330, y - 12, n, 520, 8.5, col[k], bold=True)
    f.add(arrow(190, 535, 950, 535, GREY, 2, 12))
    for e in range(0, 16, 3):
        f.add(line(X(10 ** e), 530, X(10 ** e), 542, GREY, 2)); f.label(X(10 ** e), 558, f"10^{e}", 70, 7.5, GREY)
    f.label(560, 585, "التردد (Hz) على مقياس لوغاريتمي ←", 360, 8.5, GREY)
    for j, (t, c) in enumerate([("اهتزازات ميكانيكية في وسط مادي", GOLD), ("جهود كهربائية حيوية", TEAL), ("موجات كهرومغناطيسية", VIOLET)]):
        f.add(rect(780, 32 + j * 0, 0, 0)); f.add(rect(55 + 0, 30 + j * 22, 14, 14, c, None, 0, 3))
        f.label(190, 37 + j * 22, t, 230, 8.5, c, "c")


@fig("resonance", 480, "الرنين: يكبر الاهتزاز كثيراً عندما يوافق تردد الدفع التردد الطبيعي للنظام، ويبقى صغيراً عند غيره.", "رسم توضيحي")
def _(f):
    f.add(arrow(100, 400, 520, 400, GREY, 2), arrow(100, 400, 100, 60, GREY, 2))
    pts = []
    for k in range(0, 401):
        w = k / 400 * 2
        a = 1 / math.sqrt((1 - w * w) ** 2 + (0.12 * w) ** 2)
        pts.append((110 + k, 400 - min(a, 7.5) * 42))
    f.add(polyline(pts, GOLD, 4))
    f.add(line(110 + 200, 400, 110 + 200, 80, ROSE, 1.8, dash="6 5"))
    f.label(310, 430, "التردد الطبيعي f₀", 200, 9, ROSE); f.label(310, 455, "تردد الدفع ←", 200, 8.5, GREY); f.label(70, 70, "السعة", 80, 8.5, GREY)
    f.label(310, 40, "منحنى الاستجابة", 240, 10, GOLD, bold=True)
    for (yy, amp, col, t, t2) in [(130, 38, GREEN, "دفع متوافق مع f₀", "السعة تتراكم وتكبر"), (320, 9, GREY, "دفع غير متوافق", "السعة تبقى صغيرة")]:
        f.add(polyline(sine_pts(590, 930, yy, amp, 5, 240, 0, (lambda t: .15 + .85 * t) if amp > 20 else None), col, 3))
        f.add(line(590, yy, 930, yy, GREY, 1, op=.3))
        f.label(760, yy - 62 if amp > 20 else yy - 42, t, 300, 9.5, col, bold=True); f.label(760, yy + 62 if amp > 20 else yy + 40, t2, 300, 8.5, IVORY)
    f.label(500, 25, "", 10, 8, IVORY)


@fig("sync", 590, "التزامن: مجموعة من المذبذبات المستقلة قد تنتقل من أطوار متفرقة إلى طور متقارب عند وجود اقتران بينها.", "رسم توضيحي مبسّط (فكرة نموذج كوراموتو)")
def _(f):
    random.seed(3)
    states = [("لا اقتران", 0, ROSE), ("اقتران جزئي", 1, ORANGE), ("تزامن كامل", 2, GREEN)]
    for i, (t, m, c) in enumerate(states):
        cx = 835 - i * 335; cy = 175
        f.add(circle(cx, cy, 95, NAVY2, GREY, 1.5), circle(cx, cy, 2, GREY, None))
        for k in range(14):
            if m == 0: ang = random.uniform(0, 360)
            elif m == 1: ang = random.gauss(70, 38)
            else: ang = 70 + random.uniform(-4, 4)
            x = cx + 95 * math.cos(math.radians(ang)); y = cy - 95 * math.sin(math.radians(ang))
            f.add(circle(x, y, 8, c, None, 1, .95))
        f.label(cx, 55, t, 200, 10, c, bold=True)
        f.label(cx, 305, ["r ≈ 0.1", "r ≈ 0.6", "r ≈ 1"][m], 100, 8.5, IVORY)
    f.label(500, 335, "كل نقطة تمثل طور مذبذب على الدائرة؛ r مقياس التماسك من 0 إلى 1", 700, 8.3, GREY)
    # آثار زمنية
    for k, (col) in enumerate([BLUE, TEAL, ROSE]):
        y = 410 + k * 48
        ph = [0, 1.9, 3.8][k]
        pts = []
        for j in range(0, 761):
            t = j / 760
            lock = min(max((t - .35) / .3, 0), 1)
            p = ph * (1 - lock)
            pts.append((120 + j, y - 15 * math.sin(2 * math.pi * 7 * t + p)))
        f.add(polyline(pts, col, 2.2))
    f.add(line(120 + 760 * .65, 385, 120 + 760 * .65, 550, GOLD, 1.5, dash="5 5"))
    f.label(280, 560, "قبل الاقتران: أطوار مختلفة", 250, 8.3, IVORY); f.label(740, 560, "بعد الاقتران: تتطابق القمم", 250, 8.3, GOLD)


@fig("interference", 570, "التداخل: جمع موجتين متطابقتين التردد. عند توافق الطور تتقوّى الموجة، وعند تعاكسه تتلاشى.", "رسم توضيحي")
def _(f):
    for c, (cx, title, ph, col) in enumerate([(730, "تداخل بنّاء (الطوران متوافقان)", 0, GREEN), (270, "تداخل هدّام (الطوران متعاكسان)", math.pi, ROSE)]):
        f.label(cx, 40, title, 400, 10, col, bold=True)
        for r, (name, a, p, color) in enumerate([("الموجة الأولى", 1, 0, BLUE), ("الموجة الثانية", 1, ph, TEAL), ("المجموع", None, None, GOLD)]):
            y = 150 + r * 130
            xs = cx - 200; xe = cx + 200
            f.add(line(xs, y, xe, y, GREY, 1, op=.3))
            pts = []
            for j in range(0, 241):
                t = j / 240
                if a is not None: v = 40 * math.sin(2 * math.pi * 3 * t + p)
                else: v = 40 * math.sin(2 * math.pi * 3 * t) + 40 * math.sin(2 * math.pi * 3 * t + ph)
                pts.append((xs + 400 * t, y - v))
            f.add(polyline(pts, color, 3.5 if a is None else 2.5))
            f.label(cx, y + (62 if a is not None else 100), name, 200, 8.5, color)


@fig("hrv", 520, "التنفس وإيقاع القلب: يتسارع القلب قليلاً مع الشهيق ويتباطأ مع الزفير (اضطراب الجيب التنفسي)، وهو إيقاع طبيعي لا مرضي.", "رسم توضيحي؛ المقاييس مبالغ فيها للتوضيح")
def _(f):
    x0, x1 = 160, 940
    f.add(line(x0, 130, x1, 130, GREY, 1, op=.2), line(x0, 280, x1, 280, GREY, 1, op=.2))
    f.add(polyline(sine_pts(x0, x1, 130, 48, 3.5, 300), BLUE, 3.5))
    f.add(polyline(sine_pts(x0, x1, 280, 36, 3.5, 300, 0.6), ROSE, 3.5))
    # قمم R
    t, x, ticks = 0, x0, []
    while x < x1:
        ticks.append(x)
        phase = (x - x0) / (x1 - x0) * 3.5 * 2 * math.pi
        rate = 1 + 0.35 * math.sin(phase + 0.6)
        x += 34 / rate
    for x in ticks:
        f.add(polyline([(x, 440), (x + 4, 400), (x + 8, 470), (x + 11, 440)], GOLD, 2.2))
    f.add(line(x0, 440, x1, 440, GOLD, 1, op=.25))
    f.label(60, 130, "التنفس", 100, 9.5, BLUE, bold=True); f.label(60, 280, "معدل\nالقلب", 100, 9.5, ROSE, bold=True); f.label(60, 440, "نبضات\nالقلب", 100, 9.5, GOLD, bold=True)
    f.label(x0 + 38, 70, "شهيق", 80, 8.3, IVORY); f.label(x0 + 38 + 111, 190, "زفير", 80, 8.3, IVORY)
    f.label(560, 500, "تقارب النبضات عند الشهيق وتباعدها عند الزفير؛ والتنفس البطيء المنتظم يُبرز هذا التذبذب (HRV)", 880, 8.5, GREY)


@fig("stress_nervous", 640, "التوتر والتنفس والجهاز العصبي: الجهاز الودّي يهيّئ للمواجهة، والجهاز نظير الودّي (العصب المبهم) يهيّئ للراحة، والتنفس البطيء أحد المداخل الإرادية للتأثير في هذا التوازن.", "رسم توضيحي مبسّط")
def _(f):
    box(f, 380, 40, 240, 80, GOLD, NAVY2, 14); f.label(500, 70, "الدماغ", 220, 12, GOLD, bold=True); f.label(500, 98, "اللوزة، ما تحت المهاد، جذع الدماغ", 230, 7.8, IVORY)
    box(f, 640, 190, 320, 280, ROSE, NAVY2, 14); box(f, 40, 190, 320, 280, TEAL, NAVY2, 14)
    f.add(arrow(420, 125, 250, 190, TEAL, 3), arrow(580, 125, 750, 190, ROSE, 3))
    f.label(800, 215, "الجهاز الودّي (Sympathetic)", 300, 11, ROSE, bold=True)
    f.label(200, 215, "نظير الودّي (Parasympathetic)", 300, 11, TEAL, bold=True)
    for i, t in enumerate(["تسارع القلب وارتفاع الضغط", "توسّع الشعب الهوائية", "إفراز الأدرينالين من الكظر", "تقليل نشاط الهضم", "يقظة وتأهّب"]):
        f.label(800, 262 + i * 40, "• " + t, 290, 9, IVORY)
    for i, t in enumerate(["إبطاء القلب (العصب المبهم)", "تنشيط الهضم", "استرخاء العضلات", "استعادة وإصلاح", "هدوء وتركيز"]):
        f.label(200, 262 + i * 40, "• " + t, 290, 9, IVORY)
    # محور HPA
    f.add(rect(380, 190, 240, 280, NAVY2, VIOLET, 2, 14))
    f.label(500, 213, "محور الكورتيزول (HPA)", 230, 9.5, VIOLET, bold=True)
    for i, (t, y) in enumerate([("ما تحت المهاد: CRH", 255), ("الغدة النخامية: ACTH", 330), ("قشرة الكظر: كورتيزول", 405)]):
        f.add(rect(400, y - 23, 200, 46, "#2A2547", VIOLET, 1.5, 8)); f.label(500, y, t, 195, 8.3, IVORY)
        if i < 2: f.add(arrow(500, y + 25, 500, y + 50, VIOLET, 2.2, 9))
    f.add(curve_arrow(612, 405, 640, 330, 612, 270, GOLD, 1.6, 8, "3 4"))
    # التنفس
    f.add(rect(140, 520, 720, 90, "#1C3A3A", TEAL, 2, 14))
    f.label(500, 548, "الزفير الطويل والتنفس البطيء المنتظم ← زيادة نشاط العصب المبهم ← تباطؤ القلب وزيادة تقلّب إيقاعه (HRV)", 700, 9, TEAL, bold=True)
    f.label(500, 585, "تأثير معتدل وموثّق في الاسترخاء وتخفيف التوتر، وليس علاجاً للأمراض", 700, 8.5, IVORY)
    f.add(arrow(200, 472, 200, 518, TEAL, 2.5, 11), arrow(800, 472, 800, 518, ROSE, 2.5, 11, dash="5 4"))
