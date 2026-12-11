import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-11-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-11-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-11-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · INPS scheda SFL (agg. 5/3/2026) · InformazioneFiscale 2/2/2026"
S_REQ = "INPS scheda SFL · InformazioneFiscale 2/2/2026 · Altroconsumo 19/2/2026 · TiConsiglio 2026 · calcoli nostri"
S_IT = "INPS scheda SFL (SPID/CIE/CNS, 803 164) · InformazioneFiscale · Min. Lavoro pagina ISEE"
S_MA = "INPS scheda SFL (patrimonio in Italia e all'estero) · InformazioneFiscale · Altroconsumo · calcoli nostri"
S_PASSI = "INPS scheda SFL (500 €, 12 + 12 mesi) · InformazioneFiscale (SIISL, PAD, 3 agenzie, 90 giorni) · Altroconsumo"
S_CASI = "INPS scheda SFL (nuclei ADI, incompatibilità) · InformazioneFiscale · Altroconsumo · TiConsiglio"
S_ERR = "INPS scheda SFL · InformazioneFiscale · TiConsiglio · Min. Lavoro ADI/SFL (sanzioni)"
S_QA = "Fonti dei capitoli 02-07 · INPS · InformazioneFiscale · Altroconsumo"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_CT = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Torino", "plane"], pins=["Casablanca", "Torino"], labels=False)
MED_NB = dict(view="med", hl=["ITA", "MAR"], route=["Nador", "Bergamo", "plane"], pins=["Nador", "Bergamo"], labels=False)
MED_FB = dict(view="med", hl=["ITA", "MAR"], route=["Fes", "Bologna", "plane"], pins=["Fes", "Bologna"], labels=False)
MED_CN = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Napoli", "plane"], pins=["Casablanca", "Napoli"], labels=False)
MAROC_N = dict(view="maroc", hl=["MAR"], pins=["Nador"], labels=False)
MAROC = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_BG = dict(view="north", pins=["Bergamo"], labels=False)
S_NA = dict(view="south", pins=["Napoli"], labels=False)
IT_4 = dict(view="italy", pins=["Torino", "Bologna", "Napoli"], labels=False)

ISEE_ROWS = ["NUCLEO FAMILIARE", "VALORE ISEE", "ISR · REDDITI", "ISP · PATRIMONIO", "SCALA DI EQUIVALENZA", "VALIDA FINO AL"]
ISEE_TAGS = ["06 · NUCLEO", "05 · ISEE", "04 · ISR", "03 · ISP", "02 · SCALA", "01 · SCADENZA"]
def ISEE(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="ATTESTAZIONE ISEE", rows=ISEE_ROWS,
                focus=focus, tag=ISEE_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · 500 أورو باش تتعلم", src=S_HOME, items=[
   PPL(0.2, "غادي نشرحو شكون", ["worker", "hijab"], [(0, "ما لقيتش الخدمة", 1.0, "blue"), (1, "كاين شي دعم؟", 4.5, "gold")]),
   dict(k="head", text="الدعم ديال الفورماسيون والخدمة", at="غادي نشرحو شكون", until="إلى ما زال ما مشترك", sub="Supporto per la formazione e il lavoro · SFL"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الموضوع", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="map", at="علاش هاد الموضوع", until="هادو بالضبط هوما", box=BIGMAP, **MED_CT),
   dict(k="big", text="500 €", sub="فالشهر · للشخص", at="هادو بالضبط هوما", until="ماشي فلوس بلا مقابل"),
   dict(k="hub", at="ماشي فلوس بلا مقابل", until="وشنو الفرق بينو", box=HUBB, center=["school", "المشاركة"],
        items=[["school", "الفورماسيون", "green"], ["building-store", "مشروع", "gold"], ["users", "الخدمة المدنية", "blue"]], gap=2.0),
   dict(k="vs", at="وشنو الفرق بينو", until="وفالفصل الرابع", box=VSB,
        right=dict(title="الأدي", value="العائلة", sub="ولد صغير · فوق 60 · إعاقة", icon="users", color="gold"),
        left=dict(title="هاد الدعم", value="الشخص", sub="18 حتى 59 عام", icon="user", color="green"), gap=5.0),
   dict(k="map", at="وفالفصل الرابع", until="وغادي نحسبو بأمثلة", box=BIGMAP, **MAROC),
   dict(k="map", at="وغادي نحسبو بأمثلة", until="الحالة الأولى: سعيد", box=BIGMAP, **IT_4),
   *PAIR(MED_CT, "الحالة الأولى: سعيد", "الحالة التانية: نادية", "worker", "سعيد · طورينو", "blue"),
   *PAIR(N_BO, "الحالة التانية: نادية", "الحالة التالتة: حسن", "hijab", "نادية · بولونيا", "green"),
   *PAIR(MED_NB, "الحالة التالتة: حسن", "والحالة الرابعة: خديجة", "man", "حسن · الربع فالناظور", "gold"),
   *PAIR(S_NA, "والحالة الرابعة: خديجة", "الطريق بالمختصر", "woman", "خديجة · نابولي", "red"),
   dict(k="steps", at="الطريق بالمختصر", until="وشي حاجة مهمة من الأول", box=MID, steps=[
     ["الإيزي", "1"], ["الطلب", "2"], ["المنصة", "3"], ["مركز التشغيل", "4"], ["الفورماسيون", "5"], ["الخلاص", "6"]], gap=2.0, check_after=999),
   dict(k="cards", at="وشي حاجة مهمة من الأول", until="وقبل ما نبداو", box=WIDE, cols=2,
        cards=[["user", "لكل واحد", "domanda individuale"], ["users", "ماشي للعائلة", "non per nucleo"]], gap=3.0),
   dict(k="cards", at="وقبل ما نبداو", until="التالتة: سيفي", box=WIDE, cols=2,
        cards=[["alert-triangle", "محتوى إخباري", "non consulenza"], ["calendar", "قواعد دابا", "possono cambiare"]], gap=3.0),
   PPL("التالتة: سيفي", None, ["girl", "man"], [(0, "سيفي الفيديو", 0.8, "green"), (1, "صيفطو للعائلة", 3.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط بالتفصيل", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط بالتفصيل", at=0.1, until="الشرط الأول هو العمر"),
   dict(k="bars", at="الشرط الأول هو العمر", until="الشرط التاني هو الإقامة", box=BARB,
        bars=[["أقل", 18, "18", "gold"], ["أكثر", 59, "59", "green"], ["ما كيدخلش", 60, "60", "red"]]),
   dict(k="cards", at="الشرط التاني هو الإقامة", until="وزيد على هادشي", box=WIDE, cols=3,
        cards=[["id", "الكارطا", "UE lungo periodo"], ["world", "الحماية الدولية", "protezione"], ["users", "عائلة أوروبي", "familiare UE"]], gap=3.0),
   *PAIR(N_TO, "وزيد على هادشي", "الشرط التالت هو الإيزي", "office", "5 سنين · آخر 2 بلا تقطاع", "blue"),
   dict(k="big", text="10.140 €", sub="الإيزي · الحد الأقصى", at="الشرط التالت هو الإيزي", until="الشرط الرابع هو الدخل"),
   dict(k="rows", at="الشرط الرابع هو الدخل", until="مثلا نادية", y=210, gap=115, size=42, rows=[
     ("بوحدك", "1", "إلى كنتي بوحدك"),
     ("جوج ديال الناس", "1,57", "جوج ديال الناس، واحد"),
     ("تلاتة ديال الناس", "2,04", "تلاتة ديال الناس، جوج"),
     ("ربعة ديال الناس", "2,46", "ربعة ديال الناس"),
   ]),
   *PAIR(N_BO, "مثلا نادية", "الشرط الخامس هو الممتلكات", "hijab", "الحد: 20.686 أورو", "green"),
   dict(k="vs", at="الشرط الخامس هو الممتلكات", until="والفلوس فالبنكا", box=VSB,
        right=dict(title="الديور والأراضي", value="30.000 €", sub="فإيطاليا وبرا", icon="home", color="gold"),
        left=dict(title="الدار اللي ساكن فيها", value="150.000 €", sub="ما كتحسبش تحت", icon="key", color="green"), gap=5.0),
   dict(k="bars", at="والفلوس فالبنكا", until="الشرط السادس هو الطوموبيل", box=BARB,
        bars=[["بوحدك", 6000, "6.000 €", "gold"], ["جوج", 8000, "8.000 €", "blue"], ["تلاتة لفوق", 10000, "10.000 €", "green"]]),
   dict(k="icons", at="الشرط السادس هو الطوموبيل", until="الشرط السابع شخصي", box=ICB, cols=4,
        items=[["car", "فوق 1.600", "red"], ["truck", "موطور فوق 250", "red"], ["ship", "بابور", "red"], ["plane", "طيارة", "red"]], gap=2.0),
   dict(k="hub", at="الشرط السابع شخصي", until="مثال صغير: يوسف", box=HUBB, center=["user", "الشروط الشخصية"],
        items=[["briefcase", "بلا استقالة", "gold"], ["scale", "بلا حكم", "blue"], ["school", "القراية الإجبارية", "green"]], gap=2.5),
   dict(k="calendar", at="مثال صغير: يوسف", until="ولكن إلى المعلم", box=WIDE, day=10, month=9, sub="2027 · من هنا يقدر يطلب"),
   PPL("ولكن إلى المعلم", None, ["man", "office"], [(0, "المعلم وقفني", 1.0, "blue"), (1, "ماشي مشكل", 3.5, "green")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق فإيطاليا", src=S_IT, items=[
   dict(k="chapter", num="03", title="الوراق فإيطاليا", at=0.1, until="الحاجة الأولى هي الهوية"),
   dict(k="cards", at="الحاجة الأولى هي الهوية", until="إلى ما عندكش، تقدر", box=WIDE, cols=3,
        cards=[["fingerprint", "السبيد", "SPID"], ["id", "الكارطا الإلكترونية", "CIE"], ["credit-card", "الكارطا الصحية", "CNS"]], gap=2.5),
   dict(k="vs", at="إلى ما عندكش، تقدر", until="الحاجة التانية هي الإيزي", box=VSB,
        right=dict(title="الباترونا", value="الكاف", sub="patronato · CAF", icon="users", color="green"),
        left=dict(title="الإينبس", value="803 164", sub="06 164164 · mobile", icon="phone", color="blue"), gap=3.0),
   dict(k="icons", at="الحاجة التانية هي الإيزي", until="الحاجة التالتة هي الكارطا", box=ICB, cols=4,
        items=[["file-text", "التصريح", "gold"], ["coin-euro", "المداخيل", "green"], ["building-bank", "الكونطوات", "blue"], ["home", "الديور", "red"]], gap=2.0),
   *PAIR(N_TO, "الحاجة التالتة هي الكارطا", "وشوف التاريخ", "office", "الكارطا + الريزيدينسا", "blue"),
   dict(k="calendar", at="وشوف التاريخ", until="الحاجة الرابعة هي السيفي", box=WIDE, day=10, month="سنين", sub="الكارطا كتجدد كل عشر سنين"),
   dict(k="hub", at="الحاجة الرابعة هي السيفي", until="الحاجة الخامسة: رقم", box=HUBB, center=["file-certificate", "السيفي"],
        items=[["briefcase", "الخدمات", "gold"], ["school", "الديبلومات", "green"], ["world", "اللغات", "blue"], ["map-pin", "فالمغرب", "red"]], gap=2.0),
   dict(k="icons", at="الحاجة الخامسة: رقم", until="دابا، كيفاش تقرا الوصل", box=ICB, cols=3,
        items=[["phone", "التيليفون", "blue"], ["mail", "الإيمايل", "gold"], ["building-bank", "الإيبان", "green"]], gap=2.5),
   dict(k="head", text="كيفاش تقرا الوصل ديال الإيزي", at="دابا، كيفاش تقرا الوصل", until="الخانة الأولى هي العائلة", sub="Attestazione ISEE · 6 voci"),
   ISEE(0, "الخانة الأولى هي العائلة", "الخانة التانية هي الرقم"),
   ISEE(1, "الخانة التانية هي الرقم", "الخانة التالتة هي المداخيل"),
   ISEE(2, "الخانة التالتة هي المداخيل", "الخانة الرابعة هي الممتلكات"),
   ISEE(3, "الخانة الرابعة هي الممتلكات", "الخانة الخامسة هي السلم"),
   ISEE(4, "الخانة الخامسة هي السلم", "والخانة السادسة هي الصلاحية"),
   ISEE(5, "والخانة السادسة هي الصلاحية", "ونصيحة: إلى شفتي"),
   PPL("ونصيحة: إلى شفتي", "وسعيد فطورينو؟", ["man", "clerk"], [(0, "شنو هاد الملاحظة؟", 1.0, "red"), (1, "صلحها قبل الطلب", 4.0, "green")]),
   *PAIR(MED_CT, "وسعيد فطورينو؟", "وفالوصل ديالو", "worker", "الإيزي: 6.000 أورو", "green"),
   dict(k="cards", at="وفالوصل ديالو", until=None, box=WIDE, cols=3,
        cards=[["user", "العائلة: 1", "nucleo"], ["scale", "السلم: 1", "scala"], ["calendar", "حتى 31/12", "validità"]], gap=2.5),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الدار والكونطو فالمغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="الدار والكونطو فالمغرب", at=0.1, until="هاد الفصل مهم بزاف"),
   dict(k="map", at="هاد الفصل مهم بزاف", until="ناخدو حسن فبيرغامو", box=BIGMAP, **MAROC),
   *PAIR(MED_NB, "ناخدو حسن فبيرغامو", "وعشرين ألف تحت", "man", "الربع ديال الدار", "gold"),
   dict(k="bars", at="وعشرين ألف تحت", until="ومن بعد، الدار اللي فالمغرب", box=BARB,
        bars=[["الربع ديال حسن", 20000, "20.000 €", "green"], ["الحد", 30000, "30.000 €", "gold"], ["الدار كاملة", 80000, "80.000 €", "red"]]),
   PPL("ومن بعد، الدار اللي فالمغرب", "دابا الوراق اللي خاصك", ["man", "office"], [(0, "الدار ديالي فالبلاد", 1.0, "blue"), (1, "ماشي الرئيسية", 4.0, "red")]),
   dict(k="icons", at="دابا الوراق اللي خاصك", until="مثال: حسن عندو", box=ICB, cols=3,
        items=[["file-text", "العقد", "gold"], ["file-certificate", "الإراثة", "blue"], ["building-bank", "كشف البنكا", "green"]], gap=4.0),
   dict(k="bars", at="مثال: حسن عندو", until="الورقة الرابعة هي الكارطا", box=BARB,
        bars=[["فإيطاليا", 4000, "4.000 €", "blue"], ["فالمغرب", 3000, "3.000 €", "gold"], ["المجموع", 7000, "7.000 €", "green"], ["الحد لجوج", 8000, "8.000 €", "red"]]),
   *PAIR(MED_CN, "الورقة الرابعة هي الكارطا", "الورقة الخامسة: الديبلومات", "woman", "خديجة: ماشي دابا", "red"),
   dict(k="cards", at="الورقة الخامسة: الديبلومات", until="ونصيحة: ما تخبيش", box=WIDE, cols=2,
        cards=[["school", "الديبلومات", "nel CV"], ["building-bank", "مركز التشغيل", "chiedi prima"]], gap=3.0),
   dict(k="warn", text="ما تخبيش الدار ولا الكونطو · فيه عقوبات", at="ونصيحة: ما تخبيش", until="والسفر للمغرب؟", y=600),
   *PAIR(MAROC_N, "والسفر للمغرب؟", "وحسن؟ جاب العقد", "worker", "تكلم قبل البييي", "gold"),
   *PAIR(MED_NB, "وحسن؟ جاب العقد", "إلى عجبك هاد الشرح", "man", "تحت الحد", "green"),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والفلوس", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والفلوس", at=0.1, until="الخطوة الأولى هي الإيزي"),
   dict(k="cards", at="الخطوة الأولى هي الإيزي", until="الخطوة التانية هي الطلب", box=WIDE, cols=2,
        cards=[["file-text", "التصريح", "DSU"], ["calculator", "الإيزي", "ISEE"]], gap=2.0),
   dict(k="cards", at="الخطوة التانية هي الطلب", until="الخطوة التالتة هي المنصة", box=WIDE, cols=3,
        cards=[["world", "السيت", "INPS online"], ["users", "الباترونا", "patronato"], ["file-text", "البروتوكول", "numero"]], gap=4.0),
   dict(k="hub", at="الخطوة التالتة هي المنصة", until="الخطوة الرابعة هي الموعد", box=HUBB, center=["world", "المنصة"],
        items=[["file-certificate", "السيفي", "gold"], ["clipboard-check", "الاتفاق", "green"], ["building-bank", "المركز", "blue"], ["briefcase", "3 وكالات", "red"]], gap=3.5),
   *PAIR(N_BO, "الخطوة الرابعة هي الموعد", "الخطوة الخامسة هي تبدا", "office", "الاتفاق الشخصي", "blue"),
   dict(k="icons", at="الخطوة الخامسة هي تبدا", until="الخطوة السادسة", box=ICB, cols=4,
        items=[["school", "الفورماسيون", "green"], ["tool", "التأهيل", "gold"], ["building-store", "الكوموني", "blue"], ["users", "الخدمة المدنية", "red"]], gap=2.0),
   dict(k="big", text="90", sub="يوم · التأكيد فالمنصة", at="الخطوة السادسة", until="مثال بالتواريخ"),
   dict(k="vs", at="مثال بالتواريخ", until="دابا الفلوس", box=VSB,
        right=dict(title="البداية", value="1/2/2027", sub="الفورماسيون", icon="calendar", color="green"),
        left=dict(title="التأكيد قبل", value="2/5/2027", sub="90 يوم", icon="clock", color="gold"), gap=4.0),
   dict(k="big", text="500 €", sub="فالشهر · بالتحويل", at="دابا الفلوس", until="المدة: حتى لطناش"),
   dict(k="bars", at="المدة: حتى لطناش", until="الحساب ديال سعيد", box=BARB,
        bars=[["المدة", 12, "12 شهر", "green"], ["مع الفورماسيون", 24, "+ 12 شهر", "gold"]]),
   *PAIR(MED_CT, "الحساب ديال سعيد", "ولكن رد البال: إلى الفورماسيون", "worker", "6.000 أورو فالعام", "green"),
   dict(k="warn", text="الفورماسيون سالات = الخلاص كيتوقف", at="ولكن رد البال: إلى الفورماسيون", until="والثمن ديال الطلب", y=600),
   dict(k="vs", at="والثمن ديال الطلب", until="وشحال كتسنى", box=VSB,
        right=dict(title="السيت", value="0 €", sub="الطلب", icon="world", color="green"),
        left=dict(title="الكاف", value="سول قبل", sub="CAF · patronato", icon="users", color="gold"), gap=3.0),
   PPL("وشحال كتسنى", "ونادية فبولونيا؟", ["man", "clerk"], [(0, "فوقاش يجيو؟", 1.0, "blue"), (1, "شوف الحالة فالسيت", 4.0, "green")]),
   *PAIR(N_BO, "ونادية فبولونيا؟", None, "hijab", "فورماسيون الخياطة", "green"),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة الأولى: العائلة"),
   PPL("الحالة الأولى: العائلة", "الحالة التانية: نادية", ["elder", "student"], [(0, "العائلة فالأدي", 1.0, "gold"), (1, "وأنا نطلب؟", 4.0, "blue")]),
   *PAIR(N_BO, "الحالة التانية: نادية", "الحالة التالتة: النازبي", "hijab", "15.000 تحت 20.686", "green"),
   dict(k="vs", at="الحالة التالتة: النازبي", until="الحالة الرابعة: لقيتي", box=VSB,
        right=dict(title="النازبي", value="NASpI", sub="ما كيتجمعوش", icon="x", color="red"),
        left=dict(title="هاد الدعم", value="SFL", sub="من بعد النازبي", icon="calendar", color="green"), gap=3.0),
   PPL("الحالة الرابعة: لقيتي", "الحالة الخامسة: خديجة", ["worker", "office"], [(0, "لقيت خدمة!", 1.0, "green"), (1, "صرح بالتغيير", 4.0, "gold")]),
   *PAIR(S_NA, "الحالة الخامسة: خديجة", "الحالة السادسة: الشباب", "woman", "الكارطا من بعد", "gold"),
   dict(k="cards", at="الحالة السادسة: الشباب", until="الحالة السابعة", box=WIDE, cols=2,
        cards=[["school", "القراية الإجبارية", "obbligo"], ["building-bank", "مدارس الكبار", "chiedi al CPI"]], gap=3.0),
   PPL("الحالة السابعة", "الحالة التامنة", ["elder", "girl"], [(0, "عندي 62 عام", 1.0, "red"), (1, "شوف الأدي", 4.0, "green")]),
   dict(k="icons", at="الحالة التامنة", until="الحالة التاسعة", box=ICB, cols=3,
        items=[["heart", "تزاد ولد", "green"], ["home", "خرج من الدار", "gold"], ["users", "تزوجتي", "blue"]], gap=2.0),
   dict(k="map", at="الحالة التاسعة", until="الحالة العاشرة", box=BIGMAP, **MED_FB),
   dict(k="calendar", at="الحالة العاشرة", until="الحالة الحادية عشر", box=WIDE, day=15, month=3, sub="2028 · من هنا يرجع الحق"),
   *PAIR(MAROC, "الحالة الحادية عشر", "الحالة التانية عشر", "worker", "سول قبل السفر", "gold"),
   dict(k="hub", at="الحالة التانية عشر", until="وسعيد؟ ساكن", box=HUBB, center=["home", "العائلة"],
        items=[["user", "الواليد", "gold"], ["user", "الواليدة", "blue"], ["users", "الخوت", "green"]], gap=2.0),
   *PAIR(MED_CT, "وسعيد؟ ساكن", None, "worker", "كلشي مزيان", "green"),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء وشنو دير", at=0.1, until="الخطأ الأول"),
   PPL("الخطأ الأول", "الخطأ التاني", ["woman", "clerk"], [(0, "عندي البيرميسو", 1.0, "blue"), (1, "خاصك الكارطا", 3.5, "red")]),
   dict(k="calendar", at="الخطأ التاني", until="الخطأ التالت", box=WIDE, day=31, month=12, sub="الإيزي كيسالي · جدد فيناير"),
   *PAIR(MED_NB, "الخطأ التالت", "الخطأ الرابع", "man", "صرح بكلشي", "red"),
   dict(k="steps", at="الخطأ الرابع", until="الخطأ الخامس", box=MID, steps=[
     ["السيفي", "1"], ["الاتفاق الرقمي", "2"], ["3 وكالات", "3"]], gap=2.0, check_after=999),
   dict(k="icons", at="الخطأ الخامس", until="الخطأ السادس", box=ICB, cols=3,
        items=[["phone", "الميساج", "blue"], ["mail", "الإيمايل", "gold"], ["alert-triangle", "السبام", "red"]], gap=2.0),
   dict(k="big", text="90", sub="يوم · دير تنبيه", at="الخطأ السادس", until="الخطأ السابع"),
   PPL("الخطأ السابع", "الخطأ التامن", ["student", "office"], [(0, "غبت أسبوع", 1.0, "red"), (1, "الخلاص على الحضور", 3.5, "gold")]),
   dict(k="warn", text="الاستقالة بلا سبب = 12 شهر بلا حق", at="الخطأ التامن", until="الخطأ التاسع", y=600),
   dict(k="icons", at="الخطأ التاسع", until="الخطأ العاشر", box=ICB, cols=2,
        items=[["car", "فوق 1.600", "red"], ["calendar", "3 سنين", "gold"]], gap=2.0),
   PPL("الخطأ العاشر", "الخطأ الحادي عشر", ["worker", "clerk"], [(0, "خدمت شهرين", 1.0, "blue"), (1, "ما صرحتيش؟", 3.5, "red")]),
   dict(k="warn", text="الطلب بلاش · اللي كيطلب الفلوس باش يسرع: رد البال", at="الخطأ الحادي عشر", until="الخطأ التاني عشر", y=600),
   dict(k="icons", at="الخطأ التاني عشر", until="الخطأ التالت عشر", box=ICB, cols=2,
        items=[["building-bank", "الإيبان", "red"], ["credit-card", "كونطو جديد", "gold"]], gap=2.0),
   dict(k="vs", at="الخطأ التالت عشر", until="دابا، شنو دير", box=VSB,
        right=dict(title="النازبي", value="NASpI", sub="", icon="x", color="red"),
        left=dict(title="هاد الدعم", value="SFL", sub="ماشي مع بعض", icon="x", color="red"), gap=2.0),
   dict(k="head", text="ما مشاتش؟ شنو دير", at="دابا، شنو دير", until="أولا، شوف الحالة", sub="Rifiuto · sospensione · cosa fare"),
   dict(k="steps", at="أولا، شوف الحالة", until="سادسا، إلى وصلاتك", box=MID, steps=[
     ["الحالة فالسيت", "1"], ["صلح الإيزي", "2"], ["الكارطا", "3"], ["مركز التشغيل", "4"], ["الباترونا", "5"]], gap=6.0, check_after=999),
   PPL("سادسا، إلى وصلاتك", "ونصيحة أخيرة", ["elder", "office"], [(0, "رسالة من الإينبس", 1.0, "red"), (1, "جيبها للباترونا", 4.0, "green")]),
   dict(k="cards", at="ونصيحة أخيرة", until="وباش تعرف مع من", box=WIDE, cols=3,
        cards=[["file-text", "الطلب", "protocollo"], ["clipboard-check", "الاتفاقات", "patti"], ["mail", "الإيمايلات", "email"]], gap=2.0),
   dict(k="hub", at="وباش تعرف مع من", until=None, box=HUBB, center=["user", "نتا"],
        items=[["coin-euro", "الإينبس", "gold"], ["school", "مركز التشغيل", "blue"], ["users", "الباترونا", "green"]], gap=2.5),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من عبد الرحيم"),
   PPL("السؤال الأول، من عبد الرحيم", "السؤال التاني، من سناء", ["man", "clerk"], [(0, "عشر سنين فإيطاليا", 1.0, "blue"), (1, "طلب الكارطا الأول", 4.0, "gold")]),
   PPL("السؤال التاني، من سناء", "السؤال التالت، من مراد", ["hijab", "office"], [(0, "العائلة فالأدي", 1.0, "blue"), (1, "إيه، بشرط", 4.0, "green")]),
   dict(k="big", text="500 €", sub="فالشهر · حتى 12 شهر، ويقدر يزيد 12", at="السؤال التالت، من مراد", until="السؤال الرابع، من فاطمة"),
   *PAIR(MED_FB, "السؤال الرابع، من فاطمة", "السؤال الخامس، من إبراهيم", "woman", "فوق 30.000: لا", "red"),
   PPL("السؤال الخامس، من إبراهيم", "السؤال السادس، من سلمى", ["worker", "clerk"], [(0, "خدام بارت تايم", 1.0, "blue"), (1, "نحسبو الدخل", 4.0, "gold")]),
   PPL("السؤال السادس، من سلمى", "السؤال السابع، من كريم", ["elder", "office"], [(0, "عندي 62 عام", 1.0, "blue"), (1, "شوفي الأدي", 3.5, "green")]),
   dict(k="cards", at="السؤال السابع، من كريم", until="السؤال التامن، من نعيمة", box=WIDE, cols=2,
        cards=[["building-bank", "التحويل", "bonifico INPS"], ["credit-card", "الإيبان صحيح", "IBAN"]], gap=2.5),
   *PAIR(MED_CT, "السؤال التامن، من نعيمة", "السؤال التاسع، من يونس", "hijab", "شهر فالصيف؟ سول قبل", "gold"),
   PPL("السؤال التاسع، من يونس", "السؤال العاشر، من زينب", ["student", "office"], [(0, "نختار الفورماسيون؟", 1.0, "blue"), (1, "فالاتفاق الشخصي", 4.0, "green")]),
   PPL("السؤال العاشر، من زينب", "السؤال الحادي عشر، من حنان", ["woman", "clerk"], [(0, "ما كانوش كيخلصوني", 1.0, "red"), (1, "سبب مقبول", 4.0, "green")]),
   dict(k="bars", at="السؤال الحادي عشر، من حنان", until="السؤال التاني عشر، من رشيد", box=BARB,
        bars=[["المدة", 12, "12 شهر", "green"], ["مع الفورماسيون", 24, "+ 12 شهر", "gold"]]),
   PPL("السؤال التاني عشر، من رشيد", "السؤال التالت عشر، من سميرة", ["man", "hijab"], [(0, "عندي الكارطا", 1.0, "green"), (1, "وأنا بيرميسو العائلة", 4.0, "blue")]),
   dict(k="vs", at="السؤال التالت عشر، من سميرة", until="وتذكير صغير", box=VSB,
        right=dict(title="الإيزي ديال سميرة", value="10.500 €", sub="فوق الحد", icon="x", color="red"),
        left=dict(title="الحد", value="10.140 €", sub="", icon="scale", color="gold"), gap=3.0),
   dict(k="warn", text="الأجوبة عامة · الحالة ديالك كيشوفها الباترونا", at="وتذكير صغير", until="وإلى عندك سؤال آخر", y=600),
   PPL("وإلى عندك سؤال آخر", None, ["girl", "man"], [(0, "كتب فالكومونتير", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: شوف العمر"),
   dict(k="rows", at="واحد: شوف العمر", until="ستة: دير الطلب", y=210, gap=110, size=42, rows=[
     ("العمر 18 حتى 59", "1", "واحد: شوف العمر"),
     ("الكارطا + 5 سنين", "2", "جوج: شوف الوراق"),
     ("الإيزي تحت الحد", "3", "تلاتة: دير الإيزي"),
     ("الدار والكونطو فالمغرب", "4", "ربعة: صرح"),
     ("الطوموبيل والاستقالة", "5", "خمسة: شوف"),
   ]),
   dict(k="rows", at="ستة: دير الطلب", until="ونعاودو الحالات", y=210, gap=110, size=42, rows=[
     ("الطلب + البروتوكول", "6", "ستة: دير الطلب"),
     ("المنصة + 3 وكالات", "7", "سبعة: تسجل"),
     ("مركز التشغيل", "8", "تمنية: مشي"),
     ("الحضور + 90 يوم", "9", "تسعة: حضر"),
     ("صرح بأي تغيير", "10", "عشرة: صرح"),
   ]),
   dict(k="map", at="ونعاودو الحالات", until="سعيد فطورينو: عندو الحق", box=BIGMAP, **IT_4),
   *PAIR(MED_CT, "سعيد فطورينو: عندو الحق", "نادية فبولونيا: عندها", "worker", "6.000 أورو فالعام", "green"),
   *PAIR(N_BO, "نادية فبولونيا: عندها", "حسن فبيرغامو", "hijab", "تحت الحد", "green"),
   *PAIR(MED_NB, "حسن فبيرغامو", "وخديجة فنابولي", "man", "20.000 تحت 30.000", "gold"),
   *PAIR(S_NA, "وخديجة فنابولي", "وربعة ديال النصائح", "woman", "من بعد الكارطا", "red"),
   dict(k="steps", at="وربعة ديال النصائح", until="ونعاودو الأرقام المهمة", box=MID, steps=[
     ["الإيزي فيناير", "1"], ["التواريخ فالتيليفون", "2"], ["سول الباترونا", "3"], ["اختار مزيان", "4"]], gap=4.0, check_after=999),
   dict(k="rows", at="ونعاودو الأرقام المهمة", until="ومنين تبدا؟", y=210, gap=110, size=42, rows=[
     ("العمر", "18 · 59", "العمر من"),
     ("الإيزي", "10.140 €", "الإيزي تحت عشرة"),
     ("الممتلكات", "30.000 €", "الممتلكات من غير"),
     ("الكونطو بوحدك", "6.000 €", "الفلوس فالبنكا"),
     ("الدعم فالشهر", "500 €", "والدعم خمس مية"),
   ]),
   dict(k="cards", at="ومنين تبدا؟", until="وتذكر بلي القواعد", box=WIDE, cols=4,
        cards=[["id", "البيرميسو العادي", "prima la carta"], ["file-text", "عندك الكارطا", "ISEE + domanda"], ["users", "العائلة فالأدي", "un adulto può"], ["calendar", "كتشد النازبي", "aspetta la fine"]], gap=3.0),
   dict(k="warn", text="القواعد كتبدل · تأكد مع الإينبس ولا الباترونا", at="وتذكر بلي القواعد", until="ونتا، واش كنتي", y=600),
   PPL("ونتا، واش كنتي", "سيفي هاد الفيديو", ["man", "hijab"], [(0, "إيه", 2.0, "green"), (1, "لا", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وإلا ما زال ما مشترك", ["girl", "woman"], [(0, "صيفطو للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وإلا ما زال ما مشترك", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("ما عندكش الخدمة؟", (236, 196, 96)), "500 أورو من الإينبس", "باش تدير الفورماسيون"],
  num="500 €", numsub="فالشهر · حتى 12 شهر",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
