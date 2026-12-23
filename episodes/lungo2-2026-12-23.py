import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-23-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-23-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-23-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = []
for _k, _o in CUTS:
    _cut(_k, _o)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · rimesse verso il Marocco 2026 · persone di fantasia · nessuna banca citata"
S_REQ = "L. 94/2009 art. 1 c. 20 (Normattiva · Polizia di Stato MoneyTransfer) · L. 197/2022 (5.000 €: Sky TG24 · Fiscal Focus) · Banca d'Italia VoP"
S_COST = "Bank Al-Maghrib cours de référence 9/12/2026 (≈ 11,02 DH) · esempi di fantasia · calcoli Python"
S_MAR = "Office des Changes art. 176 · guida ADII MRE (Bladi 12/6/2019) · CCME · Bladi 2025-2026 · Office des Changes FAQ"
S_EU = "Your Europe (Reg. UE 2018/1672) · Altroconsumo 31/7/2025 · ADM circ. 12/2024 (QuiFinanza) · Office des Changes · ADII"
S_CASI = "Ambasciata d'Italia a Rabat checklist visto · Office des Changes · IVAFE 34,20 € · Edotto 20/2/2019 · Eutekne 19/2/2019 (AGCM AS1562)"
S_ERR = "Fonti dei capitoli 02-06 · consigli generali"
S_QA = "Fonti dei capitoli 02-07 · calcoli Python"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860)

MED_BG = dict(view="med", hl=["ITA", "MAR"], route=["Bergamo", "Khouribga", "plane"], pins=["Bergamo", "Khouribga"], labels=False)
MED_BO = dict(view="med", hl=["ITA", "MAR"], route=["Bologna", "Fes", "plane"], pins=["Bologna", "Fes"], labels=False)
MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Torino", "Casablanca", "plane"], pins=["Torino", "Casablanca"], labels=False)
MED_SHIP = dict(view="med", hl=["ITA", "MAR"], route=["Genova", "Tanger", "ship"], pins=["Genova", "Tanger"], labels=False)
MAROC_C = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
MAROC_F = dict(view="maroc", hl=["MAR"], pins=["Fes"], labels=False)
MAROC_K = dict(view="maroc", hl=["MAR"], pins=["Khouribga"], labels=False)
N_BG = dict(view="north", pins=["Bergamo"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
IT_3 = dict(view="italy", pins=["Bergamo", "Bologna", "Torino"], labels=False)

DOC_ROWS = ["MITTENTE · DOCUMENTO", "BENEFICIARIO", "IMPORTO INVIATO", "COMMISSIONE", "TASSO DI CAMBIO", "IMPORTO IN MAD", "CODICE"]
DOC_TAGS = {0: "01 · MITTENTE", 1: "02 · BENEFICIARIO", 2: "03 · IMPORTO", 3: "04 · COMMISSIONE", 4: "05 · CAMBIO", 5: "06 · IMPORTO MAD", 6: "07 · CODICE"}
def DOC(focus, at, until, done=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="RICEVUTA · MONEY TRANSFER", rows=DOC_ROWS,
                focus=focus, tag=DOC_TAGS[focus], done=list(done), warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def MAPF(mapd, at, until):
    return dict(k="map", at=at, until=until, box=BIGMAP, **mapd)
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])
def QA(at, until, role, q, a, bg="blue"):
    return dict(k="people", at=at, until=until, box=FULL, people=[role, "office"],
                say=[dict(who=0, text=q, at=0.6, bg=bg), dict(who=1, text=a, at=3.5, bg="green")])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · الفلوس للمغرب: الدليل", src=S_HOME, items=[
   PPL(0.2, "وهنا كيبداو الأسئلة", ["man", "elder"], [(0, "كل شهر كنصيفط للواليدين", 1.0, "gold"), (1, "الله يرضي عليك", 4.0, "green")]),
   dict(k="head", text="صيفط الفلوس للمغرب بلا مشاكل", at="وهنا كيبداو الأسئلة", until="إلى ما زال ما مشترك", sub="RIMESSE · CONTANTI · DOGANA"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="فهاد الدليل غادي نشرحو", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="hub", at="فهاد الدليل غادي نشرحو", until="كل طريق عندها القواعد", box=HUBB, center=["world", "3 طرق"],
        items=[["building-bank", "البونيفيكو", "blue"], ["wallet", "الموني ترانسفير", "gold"], ["cash", "الكاش فالسفر", "red"]], gap=2.2),
   dict(k="vs", at="كل طريق عندها القواعد", until="والحد ديال المغرب", box=VSB,
        right=dict(title="أوروبا", value="10.000 €", sub="ملي تخرج", icon="world", color="gold"),
        left=dict(title="التصريح", value="الديوانة", sub="dichiarazione", icon="file-text", color="blue"), gap=3.0),
   dict(k="big", text="100.000 DH", sub="المغرب: التصريح ملي تدخل", at="والحد ديال المغرب", until="وعندنا فصل خاص"),
   MAPF(MED_TO, "وعندنا فصل خاص", "وعندنا حسابات حقيقية"),
   dict(k="vs", at="وعندنا حسابات حقيقية", until="غادي نمشيو مع تلاتة", box=VSB,
        right=dict(title="بلا عمولة", value="؟", sub="ماشي ديما أرخص", icon="alert-triangle", color="red"),
        left=dict(title="الصرف", value="DH", sub="شحال كيوصل", icon="calculator", color="green"), gap=3.0),
   dict(k="map", at="غادي نمشيو مع تلاتة", until="يوسف فبيرغامو، كيخدم", box=BIGMAP, **IT_3),
   *PAIR(MED_BG, "يوسف فبيرغامو، كيخدم", "نادية فبولونيا، جمعات", "worker", "300 أورو كل شهر للوالدة", "gold"),
   *PAIR(MED_BO, "نادية فبولونيا، جمعات", "وكريم فتورينو، غادي", "hijab", "الفلوس ديال الدار فـفاس", "blue"),
   *PAIR(MED_TO, "وكريم فتورينو، غادي", "علاش هاد الموضوع مهم؟", "man", "شحال نهز معايا؟", "green"),
   dict(k="icons", at="علاش هاد الموضوع مهم؟", until="الأرقام اللي غادي نعطيو", box=ICB, cols=3, items=[
     ["user", "سمية غالطة", "red"], ["key", "كود ضاع", "red"], ["file-text", "تصريح منسي", "red"]], gap=1.6),
   dict(k="warn", text="أمثلة باش تفهم · الصرف كيتبدل كل نهار · بلا إشهار", at="الأرقام اللي غادي نعطيو", until="والطريق ديال الفيديو", y=600),
   dict(k="cards", at="والطريق ديال الفيديو", until="سيفي هاد الفيديو", box=WIDE, cols=4,
        cards=[["file-text", "الوراق", "02"], ["calculator", "الحساب", "03"], ["map-pin", "المغرب", "04"], ["clipboard-check", "الخطوات", "05"],
               ["users", "الحالات", "06"], ["alert-triangle", "الأخطاء", "07"], ["phone", "سؤال وجواب", "08"], ["check", "اللائحة", "09"]], gap=0.9),
   PPL("سيفي هاد الفيديو", None, ["woman", "worker"], [(0, "سيفي الفيديو", 1.0, "green"), (1, "صيفطو للي مسافر", 3.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الوراق والشروط", src=S_REQ, items=[
   dict(k="chapter", num="02", title="شنو خاصك باش تصيفط؟", at=0.1, until="باش تدير بونيفيكو للمغرب"),
   dict(k="vs", at="باش تدير بونيفيكو للمغرب", until="شنو خاصك تعطي للبنك؟", box=VSB,
        right=dict(title="داخل أوروبا", value="SEPA", sub="بونيفيكو عادي", icon="building-bank", color="grey"),
        left=dict(title="للمغرب", value="SWIFT", sub="بونيفيكو دولي", icon="world", color="gold"), gap=3.0),
   DOC(1, "شنو خاصك تعطي للبنك؟", "الرقم ديال الكونطو المغربي"),
   dict(k="icons", at="الرقم ديال الكونطو المغربي", until="وردّ البال لحاجة مهمة", box=ICB, cols=4, items=[
     ["user", "السمية الكاملة", "gold"], ["credit-card", "الريب", "blue"], ["building-bank", "السويفت", "green"], ["home", "العنوان والسبب", "red"]], gap=1.2),
   dict(k="vs", at="وردّ البال لحاجة مهمة", until="دابا الموني ترانسفير", box=VSB,
        right=dict(title="للمغرب", value="لا", sub="حتى واحد ما ينبهك", icon="x", color="red"),
        left=dict(title="فأوروبا بالأورو", value="VoP", sub="من 9/10/2025", icon="shield-check", color="green"), gap=3.0),
   dict(k="steps", at="دابا الموني ترانسفير", until="ولكن القانون الإيطالي واضح", box=MID, steps=[
     ["الوكالة ولا التطبيق", "1"], ["كتعطي الفلوس", "2"], ["ريسيفو + كود", "3"], ["العائلة كتشد", "4"]], gap=3.0, check_after=999),
   DOC(0, "ولكن القانون الإيطالي واضح", "وإلى كنتي من برا الاتحاد"),
   dict(k="big", text="10 سنين", sub="المعلومات ديال البيرميسو عند الوكالة", at="وإلى كنتي من برا الاتحاد", until="وإلى ما عندكش البيرميسو"),
   PPL("وإلى ما عندكش البيرميسو", "إذن ملي تمشي للموني", ["man", "office"], [(0, "البيرميسو ما عنديش", 1.0, "red"), (1, "12 ساعة: تبليغ للشرطة", 3.5, "red")]),
   dict(k="icons", at="إذن ملي تمشي للموني", until="ومن بعد الكاش. فإيطاليا", box=ICB, cols=4, items=[
     ["e-passport", "الباسبور ولا الكارطا", "gold"], ["id", "الكود فيسكال", "blue"], ["license", "البيرميسو", "green"], ["receipt", "ريسيفو التجديد", "red"]], gap=1.2),
   dict(k="big", text="5.000 €", sub="حد الكاش بين جوج ناس فإيطاليا · 2023", at="ومن بعد الكاش. فإيطاليا", until="وفالمبالغ الكبار"),
   dict(k="hub", at="وفالمبالغ الكبار", until="ونصيحة مهمة: صيفط غير", box=HUBB, center=["file-text", "منين جات؟"],
        items=[["report-money", "البوستا باغا", "gold"], ["file-certificate", "العقد", "blue"], ["building-bank", "الكشف ديال الكونطو", "green"]], gap=2.0),
   dict(k="vs", at="ونصيحة مهمة: صيفط غير", until="نرجعو للأمثلة. يوسف", box=VSB,
        right=dict(title="بلا ريسيفو", value="خطر", sub="عطيني ونعطيها تما", icon="alert-triangle", color="red"),
        left=dict(title="مرخصة", value="بنك إيطاليا", sub="elenchi ufficiali", icon="shield-check", color="green"), gap=3.0),
   *PAIR(N_BG, "نرجعو للأمثلة. يوسف", "نادية خاصها تختار", "worker", "كونطو فالبوسطا", "blue"),
   *PAIR(N_BO, "نادية خاصها تختار", "وكريم خاصو يعرف", "hijab", "الكاش ولا البنك؟", "gold"),
   *PAIR(N_TO, "وكريم خاصو يعرف", "الخلاصة ديال هاد الفصل", "man", "عشرة آلاف قبل الباليزة", "green"),
   dict(k="rows", at="الخلاصة ديال هاد الفصل", until=None, y=260, gap=125, size=44, rows=[
     ("الوراق ديالك", "ID · CF", "الخلاصة ديال هاد الفصل"), ("السمية والريب", "OK", "والسمية والريب مكتوبين"),
     ("الشركة", "مرخصة", "والشركة مرخصة")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الحساب: العمولة والصرف", src=S_COST, items=[
   dict(k="chapter", num="03", title="شحال كيكلف بصح؟", at=0.1, until="كل تحويل فيه جوج"),
   DOC(3, "كل تحويل فيه جوج", "والتانية: الصرف، يعني", done=[0, 1, 2]),
   DOC(4, "والتانية: الصرف، يعني", "المرجع: فالتسعة", done=[0, 1, 2, 3]),
   dict(k="big", text="11,02 DH", sub="الأورو عند بنك المغرب · 9/12/2026", at="المرجع: فالتسعة", until="دابا المثال ديال يوسف"),
   *PAIR(MED_BG, "دابا المثال ديال يوسف", "العرض اللول: عمولة", "worker", "300 أورو للوالدة فخريبكة", "gold"),
   dict(k="vs", at="العرض اللول: عمولة", until="نحسبو. مع الصرف المرجعي", box=VSB,
        right=dict(title="العرض 2 · بلا عمولة", value="10,60", sub="0 €", icon="wallet", color="blue"),
        left=dict(title="العرض 1", value="10,80", sub="4 € عمولة", icon="building-bank", color="gold"), gap=3.0),
   dict(k="bars", at="نحسبو. مع الصرف المرجعي", until="شكون الأرخص؟", box=BARB, bars=[
     ["المرجع", 3306, "3.306 DH", "grey"], ["العرض 1", 3240, "3.240 DH", "gold"], ["العرض 2", 3180, "3.180 DH", "blue"]]),
   dict(k="bars", at="شكون الأرخص؟", until="وفالعام؟ يوسف", box=BARB, bars=[
     ["العرض 1", 110, "110 DH", "green"], ["العرض 2", 126, "126 DH", "red"]]),
   dict(k="big", text="×12", sub="كل شهر · العام كامل", at="وفالعام؟ يوسف", until="الفرق تقريبا مية وتسعين"),
   dict(k="big", text="190 DH", sub="الفرق فالعام", at="الفرق تقريبا مية وتسعين", until="إذن القاعدة: قبل"),
   PPL("إذن القاعدة: قبل", "وحاجة أخرى: تصيفط", ["man", "office"], [(0, "شحال العمولة؟", 1.0, "gold"), (1, "وشحال كيوصل بالدرهم؟", 3.5, "green")]),
   DOC(5, "الجواب التاني هو المهم", "وحاجة أخرى: تصيفط", done=[0, 1, 2, 3, 4]),
   dict(k="vs", at="وحاجة أخرى: تصيفط", until="والبونيفيكو من البنك؟", box=VSB,
        right=dict(title="بزاف المرات", value="×12", sub="عمولة كل مرة", icon="receipt", color="grey"),
        left=dict(title="مرة وحدة", value="×1", sub="إلى العمولة ثابتة", icon="coin-euro", color="green"), gap=3.0),
   dict(k="hub", at="والبونيفيكو من البنك؟", until="ونصيحة: خبي الريسيفو", box=HUBB, center=["building-bank", "البونيفيكو"],
        items=[["receipt", "العمولة", "gold"], ["percentage", "الصرف", "blue"], ["world", "مصاريف تما", "red"]], gap=2.0),
   dict(k="icons", at="ونصيحة: خبي الريسيفو", until="والصرف كيتبدل", box=ICB, cols=2, items=[
     ["phone", "فالتيليفون", "gold"], ["receipt", "فالكاغط", "blue"]], gap=1.6),
   dict(k="icons", at="والصرف كيتبدل", until="الخلاصة ديال هاد الفصل", box=ICB, cols=3, items=[
     ["trending-up", "نهار يطلع", "green"], ["trending-down", "نهار يهبط", "red"], ["clock", "قارن فنفس الوقت", "gold"]], gap=1.5),
   dict(k="warn", text="شوف شحال كيوصل بالدرهم · ماشي غير العمولة", at="الخلاصة ديال هاد الفصل", until=None, y=600),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · المغرب: الديوانة والكونطو", src=S_MAR, items=[
   dict(k="chapter", num="04", title="ملي توصل للمغرب", at=0.1, until="أولا، إدخال الدوفيز"),
   MAPF(MAROC_C, "أولا، إدخال الدوفيز", "ولكن كاين شرط"),
   dict(k="vs", at="ولكن كاين شرط", until="شحال هي مية ألف درهم", box=VSB,
        right=dict(title="تحت الحد", value="اختياري", sub="< 100.000 DH", icon="check", color="grey"),
        left=dict(title="من الحد وفوق", value="واجب", sub=">= 100.000 DH", icon="file-text", color="gold"), gap=3.0),
   dict(k="big", text="≈ 9.000 €", sub="= 100.000 DH", at="شحال هي مية ألف درهم", until="هاد التصريح صالح"),
   dict(k="big", text="6 شهور", sub="سفرة وحدة · ماكسيموم", at="هاد التصريح صالح", until="ثانيا، الكونطو"),
   dict(k="hub", at="ثانيا، الكونطو", until="ثالثا، ملي تخرج", box=HUBB, center=["building-bank", "البنك المغربي"],
        items=[["coin-euro", "كونطو بالدوفيز", "gold"], ["wallet", "الدرهم القابل للتحويل", "green"]], gap=2.2),
   *PAIR(MED_TO, "ثالثا، ملي تخرج", "القاعدة الرسمية ديال مكتب", "man", "بقاو ليا دراهم", "gold"),
   dict(k="big", text="50%", sub="من اللي صرفتي فالاطناش شهر · فحدود مية ألف درهم", at="القاعدة الرسمية ديال مكتب", until="وخاصك تبين البوردرو"),
   dict(k="icons", at="وخاصك تبين البوردرو", until="مثال: كريم صرف", box=ICB, cols=2, items=[
     ["receipt", "البوردرو ديال الصرف", "gold"], ["wallet", "الدرهم القابل للتحويل", "green"]], gap=1.8),
   *PAIR(MED_TO, "مثال: كريم صرف", "ملي يخرج، يقدر", "man", "6.000 € ≈ 66.120 DH", "blue"),
   dict(k="bars", at="ملي يخرج، يقدر", until="والدوفيز اللي دخلتيها", box=BARB, bars=[
     ["صرف", 6000, "6.000 €", "blue"], ["يقدر يرجع", 3000, "3.000 €", "green"]]),
   PPL("والدوفيز اللي دخلتيها", "والدرهم الورقي؟", ["man", "office"], [(0, "الأورو ما صرفتوش", 1.0, "gold"), (1, "التصريح ديال الدخول", 3.5, "green")]),
   dict(k="warn", text="الدرهم الورقي: غير حد صغير · صرفو فالبنك قبل ما تخرج", at="والدرهم الورقي؟", until="والمجموع ديال الفلوس", y=600),
   dict(k="big", text="117", sub="مليار درهم · العشرة شهور اللولين ديال 2026", at="والمجموع ديال الفلوس", until="ونصيحة: القواعد ديال الصرف"),
   MAPF(MAROC_K, "ونصيحة: القواعد ديال الصرف", "إلى عجبك هاد الشرح"),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات بالترتيب", src=S_EU, items=[
   dict(k="chapter", num="05", title="الخطوات بالترتيب", at=0.1, until="الخطوة اللولة: حسب"),
   dict(k="icons", at="الخطوة اللولة: حسب", until="الخطوة التانية: التصريح", box=ICB, cols=3, items=[
     ["cash", "الأوراق النقدية", "gold"], ["file-text", "الشيكات بلا سمية", "blue"], ["report-money", "وثائق كتسوى فلوس", "green"]], gap=1.5),
   dict(k="steps", at="الخطوة التانية: التصريح", until="وإلى ما صرحتيش؟", box=MID, steps=[
     ["المطار ولا البور", "1"], ["النموذج الأوروبي", "2"], ["التصريح بلا خلاص", "OK"]], gap=3.0, check_after=999),
   PPL("وإلى ما صرحتيش؟", "الخطوة التالتة: إلى كانت", ["man", "office"], [(0, "نفرقها على العائلة؟", 1.0, "red"), (1, "عملية وحدة", 3.5, "red")]),
   MAPF(MED_SHIP, "الخطوة التالتة: إلى كانت", "الخطوة الرابعة: الوصول"),
   *PAIR(MED_TO, "الخطوة الرابعة: الوصول", "الخطوة الخامسة: فالبنك", "office", "100.000 درهم: التصريح", "gold"),
   dict(k="steps", at="الخطوة الخامسة: فالبنك", until="دابا المثال ديال نادية", box=MID, steps=[
     ["التصريح ديال الدخول", "1"], ["الكونطو", "2"], ["البوردرو", "3"]], gap=3.0, check_after=999),
   *PAIR(MED_BO, "دابا المثال ديال نادية", "نحسبو: خمستاش ألف", "hijab", "15.000 أورو كاش", "gold"),
   dict(k="vs", at="نحسبو: خمستاش ألف", until="ولكن نادية عندها حل", box=VSB,
        right=dict(title="المغرب", value="165.300 DH", sub="فوق 100.000 DH", icon="file-text", color="red"),
        left=dict(title="إيطاليا", value="15.000 €", sub="فوق 10.000 €", icon="file-text", color="red"), gap=3.0),
   dict(k="vs", at="ولكن نادية عندها حل", until="وهادشي مهم إلى بغات", box=VSB,
        right=dict(title="الكاش فالطيارة", value="خطر", sub="سرقة · ضياع", icon="alert-triangle", color="red"),
        left=dict(title="البونيفيكو", value="دليل", sub="من كونطو لكونطو", icon="building-bank", color="green"), gap=3.0),
   MAPF(MAROC_F, "وهادشي مهم إلى بغات", "والبونيفيكو للمغرب شحال"),
   dict(k="icons", at="والبونيفيكو للمغرب شحال", until="والموني ترانسفير؟ غالبا", box=ICB, cols=2, items=[
     ["clock", "شي أيام · ماشي دقايق", "gold"], ["building-bank", "سول البنك قبل", "blue"]], gap=1.5),
   dict(k="vs", at="والموني ترانسفير؟ غالبا", until="والخطوات ديال الموني", box=VSB,
        right=dict(title="المبالغ الكبار", value="وراق", sub="", icon="file-text", color="gold"),
        left=dict(title="الموني ترانسفير", value="دغيا", sub="عمولة كل مرة", icon="clock", color="blue"), gap=3.0),
   dict(k="steps", at="والخطوات ديال الموني", until="والخطوات ديال البونيفيكو", box=MID, steps=[
     ["قارن", "1"], ["الوراق", "2"], ["السمية بحال الكارطا", "3"], ["الريسيفو", "4"], ["الكود للي غادي يشد", "5"]], gap=2.4, check_after=999),
   dict(k="steps", at="والخطوات ديال البونيفيكو", until="الخلاصة: الكاش الكبير", box=MID, steps=[
     ["الريب + السويفت", "1"], ["التطبيق ولا البنك", "2"], ["العمولة + الصرف", "3"], ["الوصل", "4"]], gap=2.4, check_after=999),
   dict(k="warn", text="الكاش الكبير: آخر اختيار · صرح فإيطاليا وفالمغرب", at="الخلاصة: الكاش الكبير", until=None, y=600),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="اللولة: البيرميسو فالتجديد"),
   *PAIR(N_TO, "اللولة: البيرميسو فالتجديد", "التانية: الريسيفوات", "man", "البيرميسو فالتجديد", "gold"),
   *PAIR(MED_BG, "التانية: الريسيفوات", "إذن يوسف، إلى بغا", "elder", "ولدي كيتكلف بيا", "green"),
   dict(k="icons", at="إذن يوسف، إلى بغا", until="التالتة: شريتي دار", box=ICB, cols=3, items=[
     ["receipt", "الريسيفوات", "gold"], ["plane", "فيزا الزيارة", "blue"], ["users", "التكفل", "green"]], gap=1.5),
   dict(k="steps", at="التالتة: شريتي دار", until="الرابعة: الكونطو فالمغرب", box=MID, steps=[
     ["البونيفيكو من إيطاليا", "1"], ["الوصل ديال البنك المغربي", "2"], ["العقد عند الموثق", "3"]], gap=3.5, check_after=999),
   dict(k="big", text="34,20 €", sub="IVAFE · المعدل فوق 5.000 €", at="الرابعة: الكونطو فالمغرب", until="الخامسة: صيفطتي الفلوس"),
   dict(k="vs", at="الخامسة: صيفطتي الفلوس", until="السادسة: سمعتي بضريبة", box=VSB,
        right=dict(title="التحويل", value="لا", sub="ما كينقصش الضريبة", icon="x", color="red"),
        left=dict(title="العائلة على حسابك", value="قواعد", sub="detrazioni", icon="users", color="blue"), gap=3.0),
   dict(k="big", text="1,5%", sub="قانون 2018 · التطبيق اليوم ما مأكدش", at="السادسة: سمعتي بضريبة", until="وهيئة المنافسة الإيطالية"),
   PPL("وهيئة المنافسة الإيطالية", "السابعة: صيفطتي مع", ["man", "office"], [(0, "كاينة ولا لا؟", 1.0, "gold"), (1, "شوف الريسيفو", 3.5, "green")]),
   dict(k="icons", at="السابعة: صيفطتي مع", until="التامنة: الفلوس اللي", box=ICB, cols=3, items=[
     ["x", "بلا ريسيفو", "red"], ["x", "بلا ضمان", "red"], ["alert-triangle", "القاعدة على اللي هاز", "red"]], gap=1.5),
   dict(k="hub", at="التامنة: الفلوس اللي", until="التاسعة: اللي غادي يشد", box=HUBB, center=["phone", "ما وصلاتش؟"],
        items=[["wallet", "الشركة + رقم الريسيفو", "gold"], ["building-bank", "البنك + الوصل", "blue"]], gap=2.2),
   *PAIR(MED_BG, "التاسعة: اللي غادي يشد", "العاشرة: المعلم كيخلصك", "elder", "الكارطا الوطنية + الكود", "gold"),
   dict(k="steps", at="العاشرة: المعلم كيخلصك", until=None, box=MID, steps=[
     ["البوستا باغا", "1"], ["الكونطو", "2"], ["البونيفيكو", "3"], ["العائلة", "4"]], gap=2.5, check_after=999),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء اللي كيكلفو", at=0.1, until="الخطأ اللول: السمية"),
   DOC(1, "الخطأ اللول: السمية", "الخطأ التاني: تعطي الكود", done=[0]),
   DOC(6, "الخطأ التاني: تعطي الكود", "الخطأ التالت: كتصدق", done=[0, 1, 2, 3, 4, 5]),
   PPL("الخطأ التالت: كتصدق", "هادي خدعة. العقد", ["woman", "man"], [(0, "صيفط دغيا!", 1.0, "red"), (1, "هادي خدعة", 3.5, "red")]),
   dict(k="warn", text="العقد ديال الديكري فلوسي ما كيتشراش", at="هادي خدعة. العقد", until="الخطأ الرابع: تصيفط بسمية", y=600),
   dict(k="icons", at="الخطأ الرابع: تصيفط بسمية", until="الخطأ الخامس: تخرج", box=ICB, cols=2, items=[
     ["user", "بسمية شي واحد آخر", "red"], ["id", "الوراق ديالك لغيرك", "red"]], gap=1.6),
   dict(k="big", text="10.000 €", sub="بلا تصريح = خطية وحجز", at="الخطأ الخامس: تخرج", until="الخطأ السادس: تفرق"),
   PPL("الخطأ السادس: تفرق", "الخطأ السابع: تدخل", ["man", "woman"], [(0, "خبي نص عندك", 1.0, "red"), (1, "عملية وحدة", 3.5, "red")]),
   *PAIR(MED_TO, "الخطأ السابع: تدخل", "الخطأ التامن: تضيع", "office", "100.000 درهم بلا تصريح", "red"),
   dict(k="icons", at="الخطأ التامن: تضيع", until="الخطأ التاسع: تصرف", box=ICB, cols=2, items=[
     ["file-text", "التصريح", "gold"], ["receipt", "البوردرو", "blue"]], gap=1.6),
   dict(k="vs", at="الخطأ التاسع: تصرف", until="الخطأ العاشر: تشوف", box=VSB,
        right=dict(title="الزنقة", value="لا", sub="بلا ريسيفو", icon="x", color="red"),
        left=dict(title="البنك · مكتب مرخص", value="إيه", sub="البوردرو", icon="building-bank", color="green"), gap=3.0),
   dict(k="bars", at="الخطأ العاشر: تشوف", until="الخطأ الحادي عشر", box=BARB, bars=[
     ["العرض 1", 110, "110 DH", "green"], ["بلا عمولة", 126, "126 DH", "red"]]),
   dict(k="icons", at="الخطأ الحادي عشر", until="الخطأ الثاني عشر", box=ICB, cols=2, items=[
     ["calendar", "ماشي النهار اللول ديال العطلة", "red"], ["clock", "صيفط قبل بأيام", "green"]], gap=1.5),
   dict(k="warn", text="ما كيطلب حتى ورقة؟ شك فيه", at="الخطأ الثاني عشر", until="دابا، شنو دير", y=600),
   dict(k="hub", at="دابا، شنو دير", until="نرجعو للأمثلة. يوسف ولا", box=HUBB, center=["key", "الحلول"],
        items=[["building-bank", "البنك فالحين", "gold"], ["phone", "عيط للشركة", "blue"], ["shield-check", "الشرطة", "red"], ["scale", "محامي · جمعية", "green"]], gap=2.0),
   *PAIR(N_BG, "نرجعو للأمثلة. يوسف ولا", "نادية دارت البونيفيكو", "worker", "كنقارن جوج عروض", "green"),
   *PAIR(MED_BO, "نادية دارت البونيفيكو", "الخلاصة ديال هاد الفصل", "hijab", "بونيفيكو · بلا كاش", "green"),
   dict(k="rows", at="الخلاصة ديال هاد الفصل", until=None, y=300, gap=130, size=46, rows=[
     ("الوراق", "1", "الخلاصة ديال هاد الفصل"), ("الكود", "2", "الكود، والتصريح"), ("التصريح", "3", "هوما اللي كيحميو")]),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول:"),
   QA("السؤال اللول:", "السؤال التاني:", "worker", "10.000 أورو لكل واحد؟", "على اللي هاز · ولا عملية وحدة", "gold"),
   QA("السؤال التاني:", "السؤال التالت:", "woman", "التصريح بالفلوس؟", "0 €", "blue"),
   *PAIR(MED_TO, "السؤال التالت:", "تسعة آلاف وخمس مية أورو كتسوى", "man", "9.500 أورو معايا", "gold"),
   dict(k="vs", at="تسعة آلاف وخمس مية أورو كتسوى", until="السؤال الرابع:", box=VSB,
        right=dict(title="المغرب", value="104.690 DH", sub="تصريح: إيه", icon="file-text", color="red"),
        left=dict(title="إيطاليا", value="9.500 €", sub="تصريح: لا", icon="check", color="green"), gap=3.0),
   QA("السؤال الرابع:", "السؤال الخامس:", "man", "البيرميسو سالا؟", "جدد · سول الوكالة", "red"),
   QA("السؤال الخامس:", "السؤال السادس:", "girl", "فوري للمغرب؟", "لا · شي أيام", "gold"),
   QA("السؤال السادس:", "السؤال السابع:", "woman", "الدراهم لإيطاليا؟", "صرف فالبنك قبل", "blue"),
   dict(k="big", text="6 شهور", sub="سفرة وحدة", at="السؤال السابع:", until="السؤال التامن:"),
   QA("السؤال التامن:", "السؤال التاسع:", "worker", "والشيك؟", "بلا سمية: إيه", "gold"),
   QA("السؤال التاسع:", "السؤال العاشر:", "man", "الضرائب غادي يسولوني؟", "خبي البوستا باغا", "blue"),
   QA("السؤال العاشر:", "السؤال الحادي عشر:", "elder", "ضريبة واحد ونص فالمية؟", "شوف الريسيفو", "gold"),
   *PAIR(MED_BO, "السؤال الحادي عشر:", "السؤال الثاني عشر:", "girl", "كنقرا فالمغرب", "blue"),
   QA("السؤال الثاني عشر:", "السؤال التالت عشر:", "hijab", "منين جات الفلوس؟", "عندهم الحق", "green"),
   QA("السؤال التالت عشر:", "السؤال الرابع عشر:", "man", "دار بالكاش؟", "التصريح + الوصلات", "gold"),
   QA("السؤال الرابع عشر:", "السؤال الخامس عشر:", "worker", "من البوسطا؟", "إيه · قارن", "blue"),
   *PAIR(MED_BG, "السؤال الخامس عشر:", None, "elder", "ما عنديش كونطو", "green"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: اختار الطريق"),
   dict(k="rows", at="واحد: اختار الطريق", until="ستة: الكود ديال", y=210, gap=110, size=42, rows=[
     ("اختار الطريق", "1", "واحد: اختار الطريق"),
     ("الوراق ديالك", "2", "جوج: الوراق ديالك"),
     ("السمية · الريب · السويفت", "3", "تلاتة: المعلومات"),
     ("قارن العروض", "4", "ربعة: قارن"),
     ("خبي الريسيفو", "5", "خمسة: خبي كل ريسيفو"),
   ]),
   dict(k="rows", at="ستة: الكود ديال", until="وإلى نسيتي شي حاجة", y=210, gap=110, size=42, rows=[
     ("الكود للي غادي يشد", "6", "ستة: الكود ديال"),
     ("الكاش فأوروبا", "10.000 €", "سبعة: عشرة آلاف"),
     ("الكاش فالمغرب", "100.000 DH", "تمنية: مية ألف"),
     ("البوردرو", "9", "تسعة: ملي تصرف"),
     ("الخدعة", "10", "عشرة: أي واحد"),
   ]),
   dict(k="cards", at="وإلى نسيتي شي حاجة", until="ونرجعو للتلاتة ديالنا", box=WIDE, cols=3,
        cards=[["file-text", "الوراق", "02"], ["calculator", "الحساب", "03"], ["map-pin", "المغرب", "04"],
               ["clipboard-check", "الخطوات", "05"], ["alert-triangle", "الأخطاء", "07"], ["clock", "الفصول", "الوصف"]], gap=1.0),
   dict(k="map", at="ونرجعو للتلاتة ديالنا", until="والأرقام المهمة", box=BIGMAP, **IT_3),
   dict(k="cards", at="والأرقام المهمة", until="وتفكر: هاد الأرقام", box=WIDE, cols=4,
        cards=[["world", "10.000 €", "UE"], ["map-pin", "100.000 DH", "Maroc"], ["cash", "5.000 €", "contanti"], ["clock", "10 سنين", "agenzia"]], gap=1.2),
   dict(k="warn", text="أرقام هاد العام · القواعد كتبدل · شوف المواقع الرسمية", at="وتفكر: هاد الأرقام", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="وقول لينا فالكومونتير", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("وقول لينا فالكومونتير", "وصيفط هاد الفيديو", ["man", "hijab"], [(0, "أنا بالبنك", 1.5, "gold"), (1, "وأنا بالوكالة", 3.5, "blue")]),
   dict(k="map", at="وصيفط هاد الفيديو", until="محتوى إخباري", box=BIGMAP, **MED_SHIP),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية ولا مالية", at="محتوى إخباري", until=None, y=600),
 ]),
]

THUMB = dict(
  title=[("صيفط الفلوس للمغرب؟", GOLD), "البنك، الوكالة ولا الكاش", "والديوانة المغربية"],
  num="100.000 DH", numsub="فالمغرب: صرح ملي تدخل",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
