# -*- coding: utf-8 -*-
"""قاعدة المراجع. كل مرجع ذي DOI يُبنى تلقائياً من بيانات Crossref التي جُلبت وتُحقّق منها فعلياً
(research/crossref.json و research/crossref2.json). لا يوجد في هذا الملف أي DOI لم يُتحقق منه."""
import json, os, html
HERE = os.path.dirname(__file__)
CR = {}
for f in ("crossref.json", "crossref2.json"):
    CR.update({k: v for k, v in json.load(open(os.path.join(HERE, "research", f))).items() if v})

# المفتاح -> DOI
DOI = dict(
    grinberg81="10.1016/S0140-1750(81)80036-X", lane10="10.1038/nature09486", raichle02="10.1073/pnas.172399499",
    attwell01="10.1097/00004647-200110000-00001", berger29="10.1007/BF01797193", buzsaki04="10.1126/science.1099745",
    dehaene11="10.1016/j.neuron.2011.03.018", tononi04="10.1186/1471-2202-5-42", alderson15="10.1037/bul0000021",
    cogitate25="10.1038/s41586-025-08888-1", hh52="10.1113/jphysiol.1952.sp004764", bostrom03="10.1111/1467-9213.00309",
    kramer14="10.1073/pnas.1320040111", kaptchuk10="10.1371/journal.pone.0015591", xie13="10.1126/science.1241224",
    loftus74="10.1016/S0022-5371(74)80011-3", nader00="10.1038/35021052", zaccaro18="10.3389/fnhum.2018.00353",
    lally10="10.1002/ejsp.674", calamassi19="10.1016/j.explore.2019.04.001", simons99="10.1068/p281059",
    miller56="10.1037/h0043158", cowan01="10.1017/S0140525X01003922", ioannidis05="10.1371/journal.pmed.0020124",
    standish04="10.1089/107555304323062293", wackermann03="10.1016/s0304-3940(02)01248-x",
    grinberg94="10.4006/1.3029159", schlosshauer05="10.1103/RevModPhys.76.1267", shannon48="10.1002/j.1538-7305.1948.tb01338.x",
    zatorre13="10.1073/pnas.1301228110", salimpoor11="10.1038/nn.2726", bernardi01="10.1136/bmj.323.7327.1446",
    koenig12="10.5402/2012/278730", nagel74="10.2307/2183914", jacobson32="10.2307/1414531", smith47="10.1097/00000542-194701000-00001",
    herculano09="10.3389/neuro.09.031.2009", azevedo09="10.1002/cne.21974", maguire00="10.1073/pnas.070039597",
    tononi15="10.1098/rstb.2014.0167", hobson77="10.1176/ajp.134.12.1335", eagleman08="10.1016/j.conb.2008.06.002",
    clark13="10.1017/S0140525X12000477", friston10="10.1038/nrn2787", mcgaugh04="10.1146/annurev.neuro.27.070203.144157",
    cohen17="10.1016/j.tins.2017.02.004", buzsaki12="10.1038/nrn3241", klimesch99="10.1016/S0165-0173(98)00056-3",
    chanda13="10.1016/j.tics.2013.02.007", hasson12="10.1016/j.tics.2011.12.007", muller11="10.1371/journal.pone.0024893",
    vickhoff13="10.3389/fpsyg.2013.00334", lehrer14="10.3389/fpsyg.2014.00756", fries05="10.1016/j.tics.2005.08.011",
    landauer61="10.1147/rd.53.0183", tegmark00="10.1103/PhysRevE.61.4194", anderson72="10.1126/science.177.4047.393",
    erickson11="10.1073/pnas.1015950108", vandongen03="10.1093/sleep/26.2.117", hagger16="10.1177/1745691616652873",
    gollwitzer99="10.1037/0003-066X.54.7.493", mark08="10.1145/1357054.1357072", deci00="10.1207/S15327965PLI1104_01",
    gross02="10.1017/S0048577201393198", lieberman07="10.1111/j.1467-9280.2007.01916.x", bull20="10.1136/bjsports-2020-102955",
    watson15="10.5665/sleep.4716", mehrabian67="10.1037/h0024648", decety04="10.1177/1534582304267187",
    singer04="10.1126/science.1093535", cialdini04="10.1146/annurev.psych.55.090902.142015", hatfield93="10.1111/1467-8721.ep10770953",
    dimberg00="10.1111/1467-9280.00221", hrobj10="10.1002/14651858.CD003974.pub3", tversky74="10.1126/science.185.4157.1124",
    pearson15="10.1016/j.tics.2015.08.003", oettingen02="10.1037/0022-3514.83.5.1198", kross14="10.1037/a0035173",
    tang15="10.1038/nrn3916", goyal14="10.1001/jamainternmed.2013.13018", osc15="10.1126/science.aac4716",
    vosoughi18="10.1126/science.aap9559", nickerson98="10.1037/1089-2680.2.2.175", bender21="10.1145/3442188.3445922",
    willett21="10.1038/s41586-021-03506-2", moses21="10.1056/NEJMoa2027540", owen06="10.1126/science.1130197",
    casali13="10.1126/scitranslmed.3006294", akimoto18="10.4236/health.2018.109088",
    sender16="10.1371/journal.pbio.1002533", diekelmann10="10.1038/nrn2762", holtlunstad10="10.1371/journal.pmed.1000316",
    block95="10.1017/S0140525X00038188", pennebaker97="10.1111/j.1467-9280.1997.tb00403.x", nummenmaa14="10.1073/pnas.1321664111",
    seth22="10.1038/s41583-022-00587-4", mashour20="10.1016/j.neuron.2020.01.026", koch16="10.1038/nrn.2016.22",
    hickok07="10.1038/nrn2113", tian10="10.3389/fpsyg.2010.00166", stickgold05="10.1038/nature04286", bekenstein73="10.1103/PhysRevD.7.2333",
    planck18="10.1051/0004-6361/201833910", armstrong12="10.3945/jn.111.142000", stetson07="10.1371/journal.pone.0001295",
    heavey08="10.1016/j.concog.2007.12.006",
)
# ملاحظة: المؤلفون كما أعادهم Crossref؛ القوائم الأطول من الحد تُختصر بـ et al.
AUTH_OVERRIDE = dict(
    cogitate25="Cogitate Consortium",
    osc15="Open Science Collaboration",
    hobson77="Hobson, J. A., & McCarley, R. W.",
    planck18="Planck Collaboration",
    grinberg81="Grinberg-Zylberbaum, J.",
)
CUT = {"crossref.json": 4}
TWO_AUTH = {"lane10", "raichle02", "buzsaki04", "dehaene11", "alderson15", "hh52", "zatorre13", "loftus74", "tversky74",
            "attwell01", "bostrom03", "herculano09", "lieberman07", "diekelmann10", "seth22", "hickok07", "heavey08", "stickgold05"}
NOTE = dict(
    grinberg81="(المجلد 4، العدد 3، الصفحات 201–210 بحسب Crossref؛ تُسجّل Crossref اسم الدورية «Journal of Social and Biological Systems».)",
)
TITLE_FIX = {"10.1051/0004-6361/201833910": "Planck 2018 results. VI. Cosmological parameters", "10.1097/00000542-194701000-00001": "The lack of cerebral effects of d-tubocurarine"}


def _initials(name):
    fam, _, giv = name.partition(", ")
    giv = giv.replace("\xa0", " ").strip()
    ini = " ".join(p[0] + "." for p in giv.replace("-", " ").split() if p) if giv else ""
    return f"{fam.title() if fam.isupper() else fam}, {ini}".strip().rstrip(",")


def fmt(key):
    if key in BOOKS: return BOOKS[key]
    if key in WEB: return WEB[key]
    d = DOI[key]
    m = CR[d]
    if key in AUTH_OVERRIDE:
        au = AUTH_OVERRIDE[key]
    else:
        L = [_initials(a) for a in m["au"] if a.strip(", ")]
        if len(L) == 1: au = L[0]
        elif key in TWO_AUTH and len(L) >= 2: au = f"{L[0]}, & {L[1]}"
        else: au = f"{L[0]}, et al."
    t = TITLE_FIX.get(d, m["title"]).replace("&amp;", "&").rstrip(".")
    j = m["j"].replace("&amp;", "&")
    vi = ""
    if m.get("vol"): vi = f", {m['vol']}" + (f"({m['iss']})" if m.get("iss") else "")
    pg = f", {m['pg']}" if m.get("pg") else ""
    s = f"{au} ({m['y']}). {t}. <i>{j}</i>{vi}{pg}. doi:{d}"
    if key in NOTE: s += " " + NOTE[key]
    return s


# كتب ومراجع بلا DOI (بيانات النشر من المعرفة الببليوغرافية المعروفة؛ لم تُراجَع أرقام الصفحات)
BOOKS = dict(
    kandel21="Kandel, E. R., Koester, J. D., Mack, S. H., & Siegelbaum, S. A. (eds.) (2021). <i>Principles of Neural Science</i> (6th ed.). McGraw-Hill.",
    alberts22="Alberts, B., et al. (2022). <i>Molecular Biology of the Cell</i> (7th ed.). W. W. Norton.",
    guyton20="Hall, J. E., & Hall, M. E. (2020). <i>Guyton and Hall Textbook of Medical Physiology</i> (14th ed.). Elsevier.",
    baars88="Baars, B. J. (1988). <i>A Cognitive Theory of Consciousness</i>. Cambridge University Press.",
    chalmers95="Chalmers, D. J. (1995). Facing up to the problem of consciousness. <i>Journal of Consciousness Studies</i>, 2(3), 200–219.",
    chalmers96="Chalmers, D. J. (1996). <i>The Conscious Mind</i>. Oxford University Press.",
    hatfield94="Hatfield, E., Cacioppo, J. T., & Rapson, R. L. (1994). <i>Emotional Contagion</i>. Cambridge University Press.",
    strogatz03="Strogatz, S. (2003). <i>Sync: The Emerging Science of Spontaneous Order</i>. Hyperion.",
    kahneman11="Kahneman, D. (2011). <i>Thinking, Fast and Slow</i>. Farrar, Straus and Giroux.",
    popper59="Popper, K. (1959). <i>The Logic of Scientific Discovery</i>. Hutchinson.",
    ebbinghaus85="Ebbinghaus, H. (1885). <i>Über das Gedächtnis</i>. Duncker & Humblot.",
    wheeler90="Wheeler, J. A. (1990). Information, physics, quantum: the search for links. In W. H. Zurek (ed.), <i>Complexity, Entropy, and the Physics of Information</i>. Addison-Wesley.",
    ghazali="الغزالي، أبو حامد. <i>إحياء علوم الدين</i>، «كتاب شرح عجائب القلب». (طبعات متعددة؛ لم تُراجَع أرقام الصفحات في هذا الكتاب.)",
    ibnqayyim_ruh="ابن قيّم الجوزية. <i>كتاب الروح</i>. (طبعات متعددة؛ لم تُراجَع أرقام الصفحات.)",
    ibnqayyim_madarij="ابن قيّم الجوزية. <i>مدارج السالكين بين منازل إياك نعبد وإياك نستعين</i>. (طبعات متعددة.)",
    tabari="الطبري، محمد بن جرير. <i>جامع البيان عن تأويل آي القرآن</i>، تفسير سورة الإسراء، الآية 85. (طبعات متعددة.)",
    ibnkathir="ابن كثير، إسماعيل بن عمر. <i>تفسير القرآن العظيم</i>. (طبعات متعددة.)",
    isfahani="الراغب الأصفهاني. <i>المفردات في غريب القرآن</i>، موادّ: روح، نفس، قلب، عقل. (طبعات متعددة.)",
    fathalbari="ابن حجر العسقلاني. <i>فتح الباري بشرح صحيح البخاري</i>. (طبعات متعددة.)",
    nawawi="النووي، يحيى بن شرف. <i>المنهاج شرح صحيح مسلم بن الحجاج</i>. (طبعات متعددة.)",
    bukhari="البخاري، محمد بن إسماعيل. <i>الجامع الصحيح</i>. (الترقيم المعتمد هنا: ترقيم فتح الباري. جرى التحقق من نصوص الأحاديث المقتبسة من قاعدة نصية رقمية لصحيح البخاري.)",
    muslim="مسلم بن الحجاج. <i>الصحيح</i>. (الترقيم المعتمد هنا: ترقيم محمد فؤاد عبد الباقي. جرى التحقق من نصوص الأحاديث المقتبسة من قاعدة نصية رقمية لصحيح مسلم.)",
    vygotsky86="Vygotsky, L. S. (1986). <i>Thought and Language</i> (A. Kozulin, trans. & ed.). MIT Press. (الطبعة الروسية الأصلية 1934.)",
    hebb49="Hebb, D. O. (1949). <i>The Organization of Behavior</i>. Wiley.",
    who18="World Health Organization, Regional Office for Europe (2018). <i>Environmental Noise Guidelines for the European Region</i>. WHO.",
    seth21="Seth, A. K. (2021). <i>Being You: A New Science of Consciousness</i>. Faber & Faber.",
    james98="James, W. (1898). <i>Human Immortality: Two Supposed Objections to the Doctrine</i>. Houghton, Mifflin.",
    quran="القرآن الكريم، رواية حفص عن عاصم؛ نصّ الآيات بالرسم العثماني جرى جلبه والتحقق من أرقامه عبر واجهة alquran.cloud (طبعة quran-uthmani).",
)
WEB = dict(
    sep_cons="Van Gulick, R. Consciousness. <i>Stanford Encyclopedia of Philosophy</i>. https://plato.stanford.edu/entries/consciousness/",
    sep_neuro="The Neuroscience of Consciousness. <i>Stanford Encyclopedia of Philosophy</i>. https://plato.stanford.edu/entries/consciousness-neuroscience/",
    sep_inner="Inner Speech. <i>Stanford Encyclopedia of Philosophy</i>. https://plato.stanford.edu/entries/inner-speech/",
    sep_qc="Quantum Approaches to Consciousness. <i>Stanford Encyclopedia of Philosophy</i>. https://plato.stanford.edu/entries/qt-consciousness/",
    sep_deco="The Role of Decoherence in Quantum Mechanics. <i>Stanford Encyclopedia of Philosophy</i>. https://plato.stanford.edu/entries/qm-decoherence/",
    sep_dual="Dualism. <i>Stanford Encyclopedia of Philosophy</i>. https://plato.stanford.edu/entries/dualism/",
    sep_method="Scientific Method. <i>Stanford Encyclopedia of Philosophy</i>. https://plato.stanford.edu/entries/scientific-method/",
    sep_qualia="Qualia. <i>Stanford Encyclopedia of Philosophy</i>. https://plato.stanford.edu/entries/qualia/",
    nccih="National Center for Complementary and Integrative Health (NCCIH, NIH). Meditation and Mindfulness: Effectiveness and Safety. https://www.nccih.nih.gov/health/meditation-and-mindfulness-effectiveness-and-safety",
    who_diet="World Health Organization. Healthy diet (fact sheet). https://www.who.int/news-room/fact-sheets/detail/healthy-diet",
    who_pa="World Health Organization. Physical activity (fact sheet). https://www.who.int/news-room/fact-sheets/detail/physical-activity",
    nist_si="National Institute of Standards and Technology (NIST). The International System of Units (SI). https://www.nist.gov/pml/owm/metric-si/si-units",
)
