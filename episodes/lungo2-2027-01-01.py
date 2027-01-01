import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2027-01-01-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2027-01-01-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2027-01-01-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = []
for _c in CUTS:
    _cut(*_c)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · pensione di vecchiaia 2027 · persone di fantasia · calcoli nostri"
S_REQ = "INPS news 17/3/2026 (circ. 28/2026) · InformazioneFiscale 2/10/2026 · Money.it 23/12/2026 · Altroconsumo 10/12/2026"
S_AS = "Assegno sociale 2027 563,72 €: Finanza.com 30/11/2026 · InformazioneFiscale 30/12/2026 (circ. INPS 134/2026) · Money.it"
S_DOC = "Estratto conto contributivo, domanda online, 803 164 / 06 164 164: Altroconsumo · Money.it 23/12/2026 · INPS"
S_MAR = "Rimpatrio (art. 22 c. 13 TUI): INPS scheda agg. 12/6/2026 · FiscoeTasse · Avvenire · nessun accordo Italia-Marocco: Bladi 21/10/2026 · INCA · CCME"
S_CALC = "Decorrenze: Money.it 23/12/2026 · InformazioneFiscale · coefficiente 67 anni 5,514% dal 2027 (DD Lavoro-MEF 16/10/2026) · calcoli nostri"
S_CASI = "Soglia 563,72 € · minimo 631,43 € (InformazioneFiscale 30/12/2026, Finanza.com) · 71 anni: InformazioneFiscale · Money.it · calcoli nostri"
S_QA = "Fonti dei capitoli 02-07 · persone di fantasia"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860)
DOCB2 = (460, 130, 1460, 900)

MED_CA = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Torino", "plane"], pins=["Torino", "Casablanca"], labels=False)
MAROC = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
MED_BS = dict(view="med", hl=["ITA", "MAR"], route=["Brescia", "Casablanca", "plane"], pins=["Brescia", "Casablanca"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
IT_3 = dict(view="north", pins=["Torino", "Bologna", "Brescia"], labels=False)
IT_PG = dict(view="italy", pins=["Perugia"], labels=False)
IT_RM = dict(view="italy", pins=["Roma"], labels=False)

def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def MAPF(mapd, at, until):
    return dict(k="map", at=at, until=until, box=BIGMAP, **mapd)
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])
def QA(at, until, role, q, a, bg="blue"):
    return dict(k="people", at=at, until=until, box=FULL, people=[role, "clerk"],
                say=[dict(who=0, text=q, at=0.6, bg=bg), dict(who=1, text=a, at=3.5, bg="green")])
def BARS(at, until, bars):
    return dict(k="bars", at=at, until=until, box=BARB, bars=bars)
def VS(at, until, r, l, gap=2.0):
    return dict(k="vs", at=at, until=until, box=VSB, right=r, left=l, gap=gap)
def SIDE(title, value, sub, icon, color):
    return dict(title=title, value=value, sub=sub, icon=icon, color=color)
def ICONS(at, until, items, cols=None, gap=1.0):
    return dict(k="icons", at=at, until=until, box=ICB, cols=cols or len(items), items=items, gap=gap)
DOORS = [["calendar", "67 + 1", "VECCHIAIA"], ["clock", "71 + 1", "CONTRIBUTIVI"], ["trending-up", "42 · 11", "ANTICIPATA"]]
def DC(at, until, focus, gap=0.1):
    return dict(k="cards", at=at, until=until, box=WIDE, cols=3, focus=focus, focus_at=0.3, cards=DOORS, gap=gap)
E_ROWS = ["PERIODO", "TIPO CONTRIBUZIONE", "SETTIMANE / MESI", "RETRIBUZIONE", "DATORE DI LAVORO · FONDO", "TOTALE"]
def EST(at, until, focus, tag, done=(), warn=()):
    return dict(k="doc", at=at, until=until, box=DOCB2, title="ESTRATTO CONTO CONTRIBUTIVO", rows=E_ROWS,
                focus=focus, tag=tag, done=list(done), warn=list(warn), doc_at=0.4)

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · البانسيون ديال الشيخوخة 2027", src=S_HOME, items=[
   PPL(0.2, "إلى ما زال ما مشترك", ["elder", "hijab"], [(0, "إمتى نخرج للبانسيون؟", 1.0, "gold"), (1, "PENSIONE 2027", 4.0, "blue")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش اليوم بالضبط؟", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   VS("علاش اليوم بالضبط؟", "وفألفين وتمنية وعشرين غادي", SIDE("2027", "67 + 1", "عام + شهر", "calendar", "gold"), SIDE("2026", "67", "عام", "calendar", "grey"), gap=2.0),
   dict(k="big", text="67 + 3", sub="فـ2028 · عام + تلت شهور", at="وفألفين وتمنية وعشرين غادي", until="شهر واحد كيبان صغير"),
   dict(k="calendar", at="شهر واحد كيبان صغير", until="عطيني نعرفك بالناس", box=WIDE, day=1, month=1, sub="من اليوم · القاعدة الجديدة"),
   MAPF(IT_3, "عطيني نعرفك بالناس", "الحاج محمد فتورينو، تزاد"),
   *PAIR(N_TO, "الحاج محمد فتورينو، تزاد", "فاطنة فبولونيا، كتخدم", "elder", "إمتى نوقف الخدمة؟", "gold"),
   *PAIR(N_BO, "فاطنة فبولونيا، كتخدم", "وعبد القادر فبريشيا، جا", "hijab", "بديت من بعد 1996", "blue"),
   *PAIR(N_BS, "وعبد القادر فبريشيا، جا", "كل واحد فيهم عندو سؤال", "man", "باغي نرجع للمغرب", "red"),
   PPL("كل واحد فيهم عندو سؤال", "الطريق ديال الفيديو", ["elder", "man"], [(0, "ما عمري شفت الورقة", 1.0, "red"), (1, "واش عندي 20 عام؟", 3.5, "gold")]),
   dict(k="cards", at="الطريق ديال الفيديو", until="قبل ما نبداو، جوج", box=WIDE, cols=4,
        cards=[["calendar", "الشروط", "02"], ["file-text", "الورقة", "03"], ["map-pin", "المغرب", "04"], ["calculator", "الحساب", "05"],
               ["users", "الحالات", "06"], ["alert-triangle", "الأخطاء", "07"], ["phone", "سؤال وجواب", "08"], ["check", "اللائحة", "09"]], gap=0.9),
   VS("قبل ما نبداو، جوج", "والتانية: الأرقام", SIDE("الأسينيو سوسيالي", "ASSEGNO SOCIALE", "بلا مدخول · دليل آخر", "wallet", "grey"), SIDE("هاد الفيديو", "VECCHIAIA", "الكوتيزاسيون", "building-bank", "green"), gap=2.5),
   dict(k="warn", text="مصادر رسمية وجرايد متخصصة · الحساب النهائي عند الإينبس", at="والتانية: الأرقام", until="والسؤال اللي كيطرحو بزاف", y=600),
   PPL("والسؤال اللي كيطرحو بزاف", "وإلى كنتي كتعرف شي واحد", ["elder", "clerk"], [(0, "كتجي بوحدها؟", 1.0, "red"), (1, "لا · خاصك تطلبها", 3.5, "green")]),
   PPL("وإلى كنتي كتعرف شي واحد", None, ["woman", "elder"], [(0, "صيفطو للواليد", 1.0, "green"), (1, "يلاه نبداو", 3.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط بالتفصيل", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط بالتفصيل", at=0.1, until="البانسيون ديال الشيخوخة عندها"),
   dict(k="hub", at="البانسيون ديال الشيخوخة عندها", until="العمر فألفين وسبعة وعشرين", box=HUBB, center=["building-bank", "VECCHIAIA"],
        items=[["calendar", "العمر", "gold"], ["file-text", "20 عام", "green"]], gap=1.2),
   BARS("العمر فألفين وسبعة وعشرين", "السنين ديال الكوتيزاسيون: على", [["2026", 60, "67", "grey"], ["2027", 80, "67 + 1", "gold"], ["2028", 100, "67 + 3", "red"]]),
   dict(k="big", text="20", sub="عام ديال الكوتيزاسيون على الأقل", at="السنين ديال الكوتيزاسيون: على", until="والعشرين عام ماشي غير"),
   ICONS("والعشرين عام ماشي غير", "دابا القاعدة الخاصة", [["briefcase", "المعلم", "gold"], ["wallet", "بإرادتك", "blue"], ["coin-euro", "شريتيهم", "green"], ["heart", "فيغوراتيفي", "red"]], cols=4, gap=1.6),
   PPL("دابا القاعدة الخاصة", "إلى كان أول كوتيزاسيون ديالك", ["hijab", "clerk"], [(0, "بديت فـ2003", 1.0, "gold"), (1, "CONTRIBUTIVO PURO", 3.5, "blue")]),
   dict(k="calendar", at="إلى كان أول كوتيزاسيون ديالك", until="بالنسبة ليك، ماشي كافي", box=WIDE, day=1, month=1, sub="1996 · أول كوتيزاسيون من هاد التاريخ"),
   BARS("بالنسبة ليك، ماشي كافي", "يعني إلى كان الحساب", [["2026", 90, "546,24 €", "grey"], ["2027", 100, "563,72 €", "gold"]]),
   dict(k="warn", text="البانسيون تحت الأسينيو سوسيالي = ما كاينش خروج فـ67 + 1", at="يعني إلى كان الحساب", until="وشنو كيوقع إلى ما وصلتيش؟", y=600),
   DC("وشنو كيوقع إلى ما وصلتيش؟", "وللي بدا يخدم قبل ستة", 1, gap=0.6),
   *PAIR(N_TO, "وللي بدا يخدم قبل ستة", "وباش تكون الصورة كاملة", "elder", "قبل 1996 · بلا هاد الحد", "green"),
   DC("وباش تكون الصورة كاملة", "وللي «كونتريبوتيفو بورو» كاينة وحدة", 2, gap=0.6),
   VS("وللي «كونتريبوتيفو بورو» كاينة وحدة", "وسمعتي على «كوطا", SIDE("المسبقة الكونتريبوتيفا", "64 + 1", "× 3 الأسينيو", "trending-up", "red"), SIDE("الرجال · العيالات", "42·11 / 41·11", "+ 3 شهور", "clock", "blue"), gap=2.0),
   PPL("وسمعتي على «كوطا", "وعلاش العمر كيطلع؟", ["man", "clerk"], [(0, "كوطا 64؟", 1.0, "gold"), (1, "مشروع · ماشي قانون", 3.5, "red")]),
   dict(k="big", text="2", sub="كل جوج سنين كيتراجع العمر", at="وعلاش العمر كيطلع؟", until="إذن نلخصو"),

   dict(k="rows", at="إذن نلخصو", until="فالجزء الجاي نشوفو", y=240, gap=115, size=44, rows=[
     ("العمر 2027", "67 + 1", "إذن نلخصو"), ("الكوتيزاسيون", "20", "عشرين عام، وإلى"), ("من بعد 1996", "563,72 €", "البانسيون خاصها تكون فوق"), ("الباب الآخر", "71 + 1 · 5", "ومن غير هادشي")]),
   PPL("فالجزء الجاي نشوفو", None, ["elder", "hijab"], [(0, "شحال عندي بصح؟", 1.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق والإسطراطو كونطو", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق والإسطراطو كونطو", at=0.1, until="أول حاجة قبل أي طلب"),
   PPL("أول حاجة قبل أي طلب", "وكيفاش كتجبدها؟", ["elder", "clerk"], [(0, "شنو هي هاد الورقة؟", 1.0, "gold"), (1, "ESTRATTO CONTO", 3.5, "blue")]),
   dict(k="steps", at="وكيفاش كتجبدها؟", until="غادي نقراوها مع بعض", box=MID, steps=[["SPID", "1"], ["ESTRATTO CONTO", "2"], ["PDF", "3"], ["الباترونا", "4"]], gap=1.8, check_after=999),
   EST("غادي نقراوها مع بعض", "السطر اللول: الفترة", None, "06 خانات"),
   EST("السطر اللول: الفترة", "السطر التاني: الطيبو", 0, "06 · PERIODO"),
   EST("السطر التاني: الطيبو", "السطر التالت: السيمانات", 1, "05 · TIPO", done=[0]),
   EST("السطر التالت: السيمانات", "السطر الرابع: الأجرة", 2, "04 · SETTIMANE", done=[0, 1]),
   EST("السطر الرابع: الأجرة", "السطر الخامس: شكون", 3, "03 · RETRIBUZIONE", done=[0, 1, 2]),
   EST("السطر الخامس: شكون", "والسطر الأخير: المجموع", 4, "02 · DATORE", done=[0, 1, 2, 3]),
   EST("والسطر الأخير: المجموع", "إلى لقيتي شي خصاص", 5, "01 · TOTALE", done=[0, 1, 2, 3, 4]),
   PPL("إلى لقيتي شي خصاص", "دابا الوراق اللي غادي", ["hijab", "clerk"], [(0, "ناقص عام!", 1.0, "red"), (1, "البوسطا باغا القديمة", 3.5, "green")]),
   ICONS("دابا الوراق اللي غادي", "وإلى كنتي خدام عند معلم", [["id", "SPID · CIE", "gold"], ["file-certificate", "CODICE FISCALE", "blue"], ["e-passport", "البيرميسو", "green"], ["credit-card", "IBAN", "red"], ["users", "العائلة", "gold"]], cols=5, gap=1.6),
   VS("وإلى كنتي خدام عند معلم", "والطلب راه بلاش", SIDE("البارتيتا إيفا", "AUTONOMO", "يقدر يكمل", "briefcase", "green"), SIDE("خدام عند معلم", "DIPENDENTE", "خاصو يسالي الخدمة", "building-factory", "red"), gap=2.5),
   dict(k="big", text="0 €", sub="الطلب ديال البانسيون بلاش", at="والطلب راه بلاش", until="إذن، الخلاصة ديال"),
   MAPF(N_BO, "إذن، الخلاصة ديال", "فالجزء الجاي نمشيو للمغرب"),
   MAPF(MED_CA, "فالجزء الجاي نمشيو للمغرب", None),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · المغرب: السنين والرجوع", src=S_MAR, items=[
   dict(k="chapter", num="04", title="المغرب: السنين والرجوع", at=0.1, until="السؤال اللول: خدمت"),
   PPL("السؤال اللول: خدمت", "الجواب، بالقواعد ديال اليوم", ["man", "clerk"], [(0, "السنين ديال المغرب كيتحسبو؟", 1.0, "gold")]),
   MAPF(MED_CA, "الجواب، بالقواعد ديال اليوم", "كاين اتفاق توقع فروما"),
   dict(k="big", text="1994", sub="توقع فروما · إيطاليا ما صادقاتش", at="كاين اتفاق توقع فروما", until="هادشي ما كيعنيش"),
   VS("هادشي ما كيعنيش", "السؤال التاني، وهو السؤال", SIDE("المغرب", "CNSS", "القواعد ديالها", "building-bank", "red"), SIDE("إيطاليا", "INPS", "القواعد ديالها", "building-bank", "green"), gap=2.0),
   *PAIR(MED_BS, "السؤال التاني، وهو السؤال", "لا. القانون ديال الهجرة", "man", "12 عام · ضاعو؟", "red"),
   dict(k="big", text="ART. 22", sub="كيحتافظ بالحقوق فالبانسيون", at="لا. القانون ديال الهجرة", until="وحسب الصفحة ديال الإينبس"),
   VS("وحسب الصفحة ديال الإينبس", "يعني عبد القادر، اللي", SIDE("قبل 1996", "20", "عام", "calendar", "gold"), SIDE("من بعد 1996", "< 20", "حتى بأقل", "check", "green"), gap=2.0),
   MAPF(MAROC, "يعني عبد القادر، اللي", "وكيفاش كيطلبها من المغرب؟"),
   dict(k="steps", at="وكيفاش كيطلبها من المغرب؟", until="وعندك شرط مهم", box=MID, steps=[["أونلاين + القنصلية", "1"], ["القنصلية الإيطالية", "2"], ["الباترونا", "3"]], gap=3.0, check_after=999),
   dict(k="warn", text="الرجوع خاصو يكون نهائي · إلى رجعتي لإيطاليا تقدر توقف", at="وعندك شرط مهم", until="وشي حاجة أخرى: البانسيون", y=600),
   VS("وشي حاجة أخرى: البانسيون", "وشنو الوراق اللي كيطلبو", SIDE("الأسينيو سوسيالي", "ASSEGNO SOCIALE", "كيوقف برا", "x", "red"), SIDE("الشيخوخة", "VECCHIAIA", "كتخلص فالمغرب", "check", "green"), gap=2.0),
   ICONS("وشنو الوراق اللي كيطلبو", "ونصيحة: قبل ما تمشي", [["e-passport", "الباسبور", "gold"], ["file-certificate", "CODICE FISCALE", "blue"], ["home", "السكنى فالمغرب", "green"], ["credit-card", "IBAN", "red"]], cols=4, gap=1.5),
   PPL("ونصيحة: قبل ما تمشي", "إلى عجبك هاد الشرح", ["man", "elder"], [(0, "صورت الوراق كاملين", 1.0, "green")]),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="شارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والتواريخ والحساب", src=S_CALC, items=[
   dict(k="chapter", num="05", title="الخطوات والتواريخ والحساب", at=0.1, until="الخطوة اللولة: الإسطراطو"),
   dict(k="steps", at="الخطوة اللولة: الإسطراطو", until="نشوفو بالأمثلة", box=MID, steps=[["ESTRATTO", "1"], ["التاريخ", "2"], ["الخدمة", "3"], ["الطلب", "4"], ["1 ديال الشهر", "5"]], gap=1.0, check_after=999),
   dict(k="rows", at="نشوفو بالأمثلة", until="ولكن اللي تزاد فدجنبر ألف وتسعمية وستين", y=240, gap=115, size=42, rows=[
     ("12/1959", "1/1/2027", "نشوفو بالأمثلة"), ("1/1960", "1/3/2027", "الحاج محمد تزاد فيناير"), ("3/1960", "1/5/2027", "فاطنة تزادت فمارس"), ("11/1960", "1/1/2028", "واللي تزاد فنونبر")]),
   dict(k="calendar", at="ولكن اللي تزاد فدجنبر ألف وتسعمية وستين", until="الخطوة التالتة، للي خدام", box=WIDE, day=1, month=4, sub="2028 · اللي تزاد فدجنبر 1960"),
   PPL("الخطوة التالتة، للي خدام", "الخطوة الرابعة: الطلب", ["elder", "office"], [(0, "آخر نهار: 28 فبراير", 1.0, "gold"), (1, "الإشعار المسبق", 3.5, "blue")]),
   ICONS("الخطوة الرابعة: الطلب", "الخطوة الخامسة: التاريخ", [["world", "INPS ONLINE", "gold"], ["phone", "803 164 · 06 164 164", "blue"], ["users", "الباترونا", "green"]], cols=3, gap=1.6),
   dict(k="big", text="2-3", sub="شهور قبل · الطلب", at="والنصيحة: ابدا جوج", until="الخطوة الخامسة: التاريخ"),
   dict(k="calendar", at="الخطوة الخامسة: التاريخ", until="دابا الحساب", box=WIDE, day=1, month="الشهر", sub="من بعد ما تكمل الشروط"),
   dict(k="hub", at="دابا الحساب", until="مثال ديالنا: إلى كان", box=HUBB, center=["pig-money", "MONTANTE"],
        items=[["coin-euro", "الكوتيزاسيون", "gold"], ["trending-up", "الفايدة", "green"], ["percentage", "5,514%", "blue"]], gap=1.5),
   BARS("مثال ديالنا: إلى كان", "ومثال تاني: مونطانطي", [["150.000 € × 5,514%", 80, "8.271 €", "gold"], ["÷ 13", 60, "636 €", "green"]]),
   BARS("ومثال تاني: مونطانطي", "وإلى زدتي خدمتي", [["150.000 €", 60, "636 €", "gold"], ["250.000 €", 100, "1.060 €", "green"]]),
   VS("وإلى زدتي خدمتي", "والحساب ديالك بالضبط", SIDE("كتخرج معطل", "أكثر", "البانسيون أكبر", "trending-up", "gold"), SIDE("كتخرج فالوقت", "67 + 1", "الشهور ديالك", "calendar", "green"), gap=2.0),
   MAPF(IT_3, "والحساب ديالك بالضبط", None),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="فاطنة كتخدم فالديور مع"),
   *PAIR(N_BO, "فاطنة كتخدم فالديور مع", "نحسبو بمثال ديالنا", "hijab", "22 عام · واش كافيين؟", "gold"),
   BARS("نحسبو بمثال ديالنا", "الحد كيطلع كل عام", [["فاطنة", 97, "551,40 €", "red"], ["الحد 2027", 100, "563,72 €", "gold"]]),
   dict(k="warn", text="الحد كيطلع كل عام · ما تحسبش بالأرقام القديمة", at="الحد كيطلع كل عام", until="شنو تقدر تدير فاطنة؟", y=600),
   DC("شنو تقدر تدير فاطنة؟", "وحاجة خاصة بالخدامات", 1, gap=0.4),
   EST("وحاجة خاصة بالخدامات", "حاجة أخرى للي", 2, "SETTIMANE · COLF"),
   PPL("ونصيحة للخدامات فالديور", "الحالة التالتة: اللي كان", ["hijab", "woman"], [(0, "عطيني الورقة ديال الكوتيزاسيون", 1.0, "gold"), (1, "كل تلت شهور", 3.5, "green")]),
   VS("حاجة أخرى للي", "أما الحاج محمد، اللي", SIDE("من بعد 1996", "NO", "ما كاينش الحد الأدنى", "x", "red"), SIDE("قبل 1996", "631,43 €", "ممكن · بالشروط", "check", "green"), gap=3.0),
   *PAIR(N_TO, "أما الحاج محمد، اللي", "ونصيحة للخدامات فالديور", "elder", "الحد الأدنى · بالشروط", "green"),
   ICONS("الحالة التالتة: اللي كان", "الحالة الرابعة: اللي خدم", [["building-bank", "NASPI", "gold"], ["stethoscope", "المرض", "blue"], ["heart", "الولادة", "green"]], cols=3, gap=1.2),
   BARS("الحالة الرابعة: اللي خدم", "الحالة الخامسة: عبد القادر", [["نص الوقت", 55, "SETTIMANE", "red"], ["الوقت الكامل", 100, "52", "green"]]),
   *PAIR(N_BS, "الحالة الخامسة: عبد القادر", "ولكن هاد الباب حتى هو", "man", "12 عام · 71 عام", "blue"),
   BARS("ولكن هاد الباب حتى هو", "الحالة السادسة: اللي ما عندو", [["2026", 60, "71", "grey"], ["2027", 80, "71 + 1", "gold"], ["2028", 100, "71 + 3", "red"]]),
   PPL("الحالة السادسة: اللي ما عندو", None, ["elder", "clerk"], [(0, "ما عندي والو", 1.0, "red"), (1, "ASSEGNO SOCIALE · 10 سنين", 3.5, "blue")]),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير إلى رفضو", src=S_REQ, items=[
   dict(k="chapter", num="07", title="الأخطاء وشنو دير إلى رفضو", at=0.1, until="الغلطة اللولة: تحسب"),
   PPL("الغلطة اللولة: تحسب", "الغلطة التانية: تحسب", ["elder", "clerk"], [(0, "كتجي بوحدها", 1.0, "red"), (1, "بلا طلب · والو", 3.5, "red")]),
   VS("الغلطة التانية: تحسب", "الغلطة التالتة: توقف", SIDE("الصحيح", "67 + 1", "2027", "check", "green"), SIDE("الغالط", "67", "القاعدة القديمة", "x", "red"), gap=1.5),
   dict(k="steps", at="الغلطة التالتة: توقف", until="الغلطة الخامسة، للي", box=MID, steps=[["توقف الخدمة قبل", "3"], ["تنسى الخصاص", "4"]], gap=2.5, check_after=999, bad=True),
   BARS("الغلطة الخامسة، للي", "الغلطة السادسة: تبني", [["20 عام", 100, "OK", "green"], ["563,72 €", 100, "?", "red"]]),
   PPL("الغلطة السادسة: تبني", "الغلطة السابعة: تخلص", ["man", "woman"], [(0, "قانون جديد فالفيسبوك!", 1.0, "red"), (1, "تسنى الرسمي", 3.5, "green")]),
   dict(k="warn", text="الطلب بلاش · اللي طلب فلوس باش يسرع = نصبة", at="الغلطة السابعة: تخلص", until="الغلطة التامنة: الإيبان", y=600),
   dict(k="big", text="IBAN", sub="باسمك ولا مشترك معاك", at="الغلطة التامنة: الإيبان", until="الغلطة التاسعة: ترجع"),
   MAPF(MED_BS, "الغلطة التاسعة: ترجع", "الغلطة العاشرة: تقول"),
   dict(k="warn", text="الرجوع للمغرب خاصو يكون بصح", at="الغلطة العاشرة: تقول", until="الغلطة الحداش: ما تقراش", y=600),
   ICONS("الغلطة الحداش: ما تقراش", "الغلطة الزايدة، وكاينة", [["world", "السيت", "gold"], ["mail", "الإيميل", "blue"], ["mailbox", "البوسطا", "green"]], cols=3, gap=1.2),
   PPL("الغلطة الزايدة، وكاينة", "الغلطة التناش: تشد", ["elder", "man"], [(0, "السبيد عند ولدي", 1.0, "red"), (1, "السبيد ديالك ليك", 3.5, "green")]),
   dict(k="doc", at="الغلطة التناش: تشد", until="دابا شنو دير إلى", box=DOCB2, title="CEDOLINO PENSIONE", rows=["LORDO", "IRPEF", "DETRAZIONI", "NETTO"], focus=2, tag="DETRAZIONI", done=[], warn=[], doc_at=0.4),
   dict(k="steps", at="دابا شنو دير إلى", until="ومن بعد ما تبدا", box=MID, steps=[["اقرا السبب", "1"], ["ورقة ناقصة", "2"], ["التصحيح", "3"], ["الطعن · المحكمة", "4"]], gap=2.5, check_after=999),
   dict(k="calendar", at="ومن بعد ما تبدا", until=None, box=WIDE, day=1, month=1, sub="كل عام · شوف الورقة ديال الخلاص"),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   QA("السؤال اللول", "السؤال التاني", "elder", "كملت 67 فنونبر 2026", "القاعدة القديمة"),
   QA("السؤال التاني", "السؤال التالث", "hijab", "المرا بحال الراجل؟", "إيه · 67 + 1"),
   QA("السؤال التالث", "السؤال الرابع", "man", "10 المغرب + 15 إيطاليا", "15 برك", "red"),
   QA("السؤال الرابع", "السؤال الخامس", "worker", "نخدم ونشد؟", "سالي الخدمة قبل"),
   QA("السؤال الخامس", "السؤال السادس", "woman", "النازبي كتحسب؟", "إيه · فالعشرين"),
   QA("السؤال السادس", "السؤال السابع", "elder", "كتخلص فالمغرب؟", "إيه · الشيخوخة"),
   QA("السؤال السابع", "السؤال التامن", "man", "الولاد فالمغرب؟", "دليل آخر"),
   QA("السؤال التامن", "السؤال التاسع", "worker", "ترجعلي الفلوس؟", "الحق كيبقى"),
   QA("السؤال التاسع", "السؤال العاشر", "hijab", "شحال كتسنى؟", "ابدا 2-3 شهور قبل"),
   QA("السؤال العاشر", "السؤال الحداش", "man", "البيرميسو كيسالي", "جدد 90 يوم قبل"),
   QA("السؤال الحداش", "السؤال التناش", "woman", "الباترونا كيخلص؟", "فالغالب لا"),
   QA("السؤال التناش", "السؤال التلطاش", "elder", "البانسيون طلعات؟", "للي ديجا كيشد"),
   QA("السؤال التلطاش", "السؤال الربعطاش", "man", "الواليد فالمغرب", "القنصلية · الباترونا"),
   QA("السؤال الربعطاش", "وإلى عندك سؤال آخر", "hijab", "الراجل مات قبل", "بانسيون الأرملة"),
   PPL("وإلى عندك سؤال آخر", None, ["woman", "man"], [(0, "كتب سؤالك", 0.8, "gold"), (1, "فالكومونتير", 2.5, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: عرف العمر"),
   BARS("واحد: عرف العمر", "جوج: عرف واش", [["2027", 80, "67 + 1", "gold"], ["2028", 100, "67 + 3", "red"]]),
   dict(k="big", text="20", sub="عام ديال الكوتيزاسيون", at="جوج: عرف واش", until="تلاتة: عرف واش"),
   DC("تلاتة: عرف واش", "خمسة: جبد الإسطراطو", 1, gap=0.4),
   EST("خمسة: جبد الإسطراطو", "سبعة: حسب النهار", 5, "TOTALE", done=[0, 1, 2, 3, 4]),
   dict(k="calendar", at="سبعة: حسب النهار", until="تمنية: إلى كنتي خدام", box=WIDE, day=1, month="الشهر", sub="من بعد الشروط"),
   ICONS("تمنية: إلى كنتي خدام", "حداش: إلى غادي", [["building-factory", "النهاية ديال الخدمة", "gold"], ["users", "الباترونا", "green"], ["credit-card", "IBAN", "blue"], ["e-passport", "البيرميسو", "red"]], cols=4, gap=1.2),
   MAPF(MED_BS, "حداش: إلى غادي", "تناش: إلى جاك رفض"),
   dict(k="steps", at="تناش: إلى جاك رفض", until="وإلى كانت عندك دار", box=MID, steps=[["الرفض · السبب", "12"], ["SPID ليك", "13"], ["غير الرسمي", "14"]], gap=2.0, check_after=999),
   MAPF(MED_CA, "وإلى كانت عندك دار", "وتلاتة ديال الأرقام"),
   dict(k="rows", at="وتلاتة ديال الأرقام", until="ونعاودو الناس ديالنا", y=260, gap=120, size=48, rows=[
     ("العمر", "67 + 1", "وتلاتة ديال الأرقام"), ("الكوتيزاسيون", "20", "عشرين عام، وتقريبا"), ("الحد 2027", "563,72 €", "الحد ديال الأسينيو")]),
   MAPF(IT_3, "ونعاودو الناس ديالنا", "الحاج محمد فتورينو: البانسيون"),
   dict(k="rows", at="الحاج محمد فتورينو: البانسيون", until="والفكرة الكبيرة", y=250, gap=130, size=44, rows=[
     ("الحاج محمد", "1/3/2027", "الحاج محمد فتورينو: البانسيون"), ("فاطنة", "- 12,32 €", "فاطنة فبولونيا: فالمثال"), ("عبد القادر", "71 · ART. 22", "عبد القادر فبريشيا: إلى")]),
   dict(k="hub", at="والفكرة الكبيرة", until="تذكير: هادا محتوى", box=HUBB, center=["shield-check", "PENSIONE"],
        items=[["calendar", "العمر", "gold"], ["file-text", "السنين", "green"], ["clipboard-check", "الورقة", "blue"], ["clock", "الطلب", "red"]], gap=0.8),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة · الحساب النهائي عند الإينبس", at="تذكير: هادا محتوى", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="سيفي هاد الفيديو", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("سيفي هاد الفيديو", "ونتا، شحال عندك", ["woman", "elder"], [(0, "سيفي الفيديو", 0.8, "gold"), (1, "صيفطو للواليدين", 3.0, "green")]),
   PPL("ونتا، شحال عندك", "وشكرا على المتابعة", ["man", "hijab"], [(0, "شحال عندك من عام؟", 0.8, "gold"), (1, "كتب فالكومونتير", 3.0, "green")]),
   dict(k="map", at="وشكرا على المتابعة", until=None, box=BIGMAP, **MED_CA),
 ]),
]

THUMB = dict(
  title=[("البانسيون فإيطاليا 2027", GOLD), "67 عام وشهر و20 عام ديال الكوتيزاسيون", "والسنين ديال المغرب؟"],
  num="563 €", numsub="الحد للي بداو من بعد 1996",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
