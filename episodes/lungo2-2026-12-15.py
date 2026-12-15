import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-15-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-15-r.json"), encoding="utf-8"))
_J3 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-15-r2.json"), encoding="utf-8"))  # A, B, E, I rigenerati (anno 2027)
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-15-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"], **_J3["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
# I: anno dopo «والحساب على آخر» poco chiaro a Whisper («2017») → tagliata la frase 13,0-15,75 s dell'audio r2
CUTS = [("I", "، والحساب على آخر ألفين وسبعة وعشرين")]
for _k, _o in CUTS:
    _cut(_k, _o)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · MIM · D.Lgs. 286/1998 art. 38 · DPR 394/1999 art. 45 · famiglie di fantasia"
S_ETA = "ScuolaInforma 14/12/2026 + RegisPro 1/12/2026 (età 2027/28) · ASGI/Cestim + USR Veneto (obbligo 16 / 18 anni)"
S_DOC = "Unica (SPID, CIE, CNS, eIDAS) · OrizzonteScuola + Money.it (codice provvisorio) · ASGI/Cestim + Prefettura (iscrizione con riserva)"
S_MA = "DPR 394/1999 art. 45 (USR Veneto, Prefettura) · ASGI/Cestim: Linee guida MIUR 2014 (certificati, traduzione, consolato)"
S_PASSI = "OrizzonteScuola 17/12/2025 + ScuolaInforma + RegisPro (13/1-14/2/2026, proroga 21/2) · DPR 394/1999 art. 45 c. 1"
S_CASI = "Prefettura + USR Veneto (classe per età, L2) · Prefettura + Cestim (CM 2/2010, 30%) · D.Lgs. 62/2017 art. 5 + DPR 122/2009 art. 14 (3/4)"
S_ERR = "Brocardi art. 570-ter c.p. + Studio Cataldi (DL 123/2023) · OrizzonteScuola 9/10/2024 e 17/2/2025 (15 giorni in 3 mesi)"
S_QA = "Fonti dei capitoli 02-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_BC = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Bologna", "plane"], pins=["Bologna", "Casablanca"], labels=False)
MED_TC = dict(view="med", hl=["ITA", "MAR"], pins=["Torino", "Casablanca"], labels=False)
MAROC_CA = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
IT_2 = dict(view="italy", pins=["Torino", "Bologna"], labels=False)

DOC_ROWS = ["DATI ALUNNO", "CODICE FISCALE", "SCUOLA (CODICE)", "SCUOLE DI RISERVA", "EMAIL / TELEFONO"]
DOC_ORDER = [1, 0, 4, 2, 3]  # ordine in cui la voce le spiega
DOC_TAGS = {1: "05 · CODICE FISCALE", 0: "04 · ALUNNO", 4: "03 · EMAIL", 2: "02 · CODICE SCUOLA", 3: "01 · RISERVA"}
def DOC(focus, at, until):
    done = DOC_ORDER[:DOC_ORDER.index(focus)]
    return dict(k="doc", at=at, until=until, box=DOCB, title="DOMANDA DI ISCRIZIONE", rows=DOC_ROWS,
                focus=focus, tag=DOC_TAGS[focus], done=done, warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])
def QA(at, until, role, q, a, bg="blue"):
    return dict(k="people", at=at, until=until, box=FULL, people=[role, "office"],
                say=[dict(who=0, text=q, at=0.6, bg=bg), dict(who=1, text=a, at=4.0, bg="green")])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · الولاد والمدرسة فإيطاليا", src=S_HOME, items=[
   PPL(0.2, "عندك ولد غادي يدخل", ["woman", "child"], [(0, "فين نسجلو؟", 1.0, "gold"), (1, "المدرسة!", 3.5, "green")]),
   dict(k="head", text="التسجيل فالمدرسة 2027/28", at="عندك ولد غادي يدخل", until="ولا عندك ولد جاي من المغرب", sub="iscrizione scuola · guida"),
   *PAIR(MED_BC, "ولا عندك ولد جاي من المغرب", "واش خاصك البيرميسو", "student", "جاي فوسط العام", "blue"),
   dict(k="hub", at="واش خاصك البيرميسو", until="إلى ما زال ما مشترك", box=HUBB, center=["school", "المدرسة"],
        items=[["id", "البيرميسو؟", "red"], ["file-text", "وراق المغرب", "gold"], ["calendar", "فاش؟", "blue"], ["users", "العائلة", "green"]], gap=2.0),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الدليل مهم", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="vs", at="علاش هاد الدليل مهم", until="والمدرسة فإيطاليا ماشي", box=VSB,
        right=dict(title="التسجيل العادي", value="1", sub="مرة فالعام · أونلاين", icon="calendar", color="blue"),
        left=dict(title="جاي من المغرب", value="365", sub="أي نهار فالعام", icon="plane", color="green"), gap=6.0),
   dict(k="icons", at="والمدرسة فإيطاليا ماشي", until="غادي نمشيو بالترتيب", box=WIDE, cols=3,
        items=[["school", "الطاليانية", "blue"], ["users", "الصحاب", "green"], ["map-pin", "البلاد", "gold"]], gap=2.0),
   dict(k="cards", at="غادي نمشيو بالترتيب", until="وغادي نحسبو مع جوج", box=WIDE, cols=3,
        cards=[["calendar", "العمر", "02"], ["id", "وراق إيطاليا", "03"], ["file-text", "وراق المغرب", "04"],
               ["clipboard-check", "الخطوات", "05"], ["users", "حالات خاصة", "06"], ["alert-triangle", "الأخطاء", "07"]], gap=1.8),
   *PAIR(N_TO, "وغادي نحسبو مع جوج", "العائلة التانية", "woman", "سلمى وكريم · تورينو", "gold"),
   *PAIR(N_BO, "العائلة التانية", "يوسف دار التجمع", "worker", "يوسف · بولونيا", "blue"),
   dict(k="map", at="يوسف دار التجمع", until="وشي حاجة مهمة من الأول", box=BIGMAP, **MED_BC),
   dict(k="warn", text="المذكرة ديال 2027/28 ما زال ما خرجات", at="وشي حاجة مهمة من الأول", until="وقبل ما نبداو", y=600),
   PPL("وقبل ما نبداو", None, ["hijab", "man"], [(0, "سيفي الفيديو", 1.5, "green"), (1, "صيفطو للعائلة", 4.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · شكون خاصو يقرا وفاش", src=S_ETA, items=[
   dict(k="chapter", num="02", title="شكون خاصو يقرا وفاش", at=0.1, until="القاعدة اللولة"),
   dict(k="steps", at="القاعدة اللولة", until="القاعدة التانية", box=MID, steps=[
     ["التعليم الواجب حتى", "16"], ["القراية ولا التكوين حتى", "18"]], gap=5.0, check_after=999),
   dict(k="people", at="القاعدة التانية", until="دابا العمر", box=R_BOX, people=["hijab"], say=[dict(who=0, text="بلا بيرميسو؟", at=0.8, bg="blue")]),
   dict(k="vs", at="القاعدة التانية", until="دابا العمر", box=L_BOX,
        right=dict(title="الولد", value="إيه", sub="عندو الحق", icon="school", color="green"),
        left=dict(title="البيرميسو", value="لا", sub="ما كيطلبوهش", icon="x", color="red"), gap=5.0),
   dict(k="calendar", at="دابا العمر", until="المدرسة الابتدائية", box=WIDE, day=31, month=12, sub="2027 · الحساب ديال العمر"),
   dict(k="cards", at="المدرسة الابتدائية", until="روض الأطفال، اللي", box=WIDE, cols=2,
        cards=[["school", "2021", "obbligo · prima primaria"], ["calendar", "1/1 - 30/4/2022", "anticipo · facoltativo"]], gap=4.0),
   dict(k="cards", at="روض الأطفال، اللي", until="الإعدادي، اللي", box=WIDE, cols=2,
        cards=[["heart", "2024", "infanzia · 3 anni"], ["calendar", "1/1 - 30/4/2025", "anticipo · se c'è posto"]], gap=4.0),
   dict(k="steps", at="الإعدادي، اللي", until="نحسبو مع العائلة", box=MID, steps=[
     ["الابتدائي", "5"], ["الإعدادي", "3"], ["الثانوي", "5"]], gap=3.0, check_after=999),
   *PAIR(N_TO, "نحسبو مع العائلة", "وياسمين تزادت", "man", "آدم · القسم اللول", "green"),
   dict(k="vs", at="وياسمين تزادت", until="وأمين، الولد ديال يوسف", box=VSB,
        right=dict(title="آدم · 2021", value="6", sub="الابتدائي · أونلاين", icon="school", color="blue"),
        left=dict(title="ياسمين · 2024", value="3", sub="روض الأطفال · بالورقة", icon="heart", color="gold"), gap=4.0),
   dict(k="map", at="وأمين، الولد ديال يوسف", until="وشي ملاحظة", box=BIGMAP, **MED_BC),
   dict(k="big", text="ماشي واجب", sub="روض الأطفال · ولكن مفيد للطاليانية", at="وشي ملاحظة", until="وعندنا حتى حالة تالتة"),
   PPL("وعندنا حتى حالة تالتة", None, ["student", "man"], [(0, "حمزة · 13 عام", 1.0, "blue"), (1, "الثانوي فيناير", 4.0, "green")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق فإيطاليا", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق فإيطاليا", at=0.1, until="التسجيل فالقسم اللول"),
   dict(k="hub", at="التسجيل فالقسم اللول", until="إلى ما عندكش السبيد", box=HUBB, center=["school", "Unica"],
        items=[["id", "SPID", "blue"], ["credit-card", "CIE + PIN", "green"], ["license", "CNS", "gold"], ["world", "eIDAS", "red"]], gap=2.0),
   dict(k="big", text="دابا", sub="دير السبيد قبل التسجيل", at="إلى ما عندكش السبيد", until="شنو خاصك توجد"),
   dict(k="text", text="كيفاش تقرا الطلب ديال التسجيل", at="شنو خاصك توجد", until="واحد: الكود فيسكالي", size=60),
   DOC(1, "واحد: الكود فيسكالي", "جوج: العنوان"),
   DOC(0, "جوج: العنوان", "تلاتة: الإيميل"),
   DOC(4, "تلاتة: الإيميل", "ربعة: الكود ديال المدرسة"),
   DOC(2, "ربعة: الكود ديال المدرسة", "خمسة: المعلومات"),
   DOC(3, "خمسة: المعلومات", "وإلى الولد ما عندو كود"),
   dict(k="steps", at="وإلى الولد ما عندو كود", until="والواليدين بجوج؟", box=MID, steps=[
     ["الكود المؤقت", "provvisorio"], ["الكود الحقيقي", "definitivo"]], gap=5.0, check_after=999),
   PPL("والواليدين بجوج؟", "وروض الأطفال؟ ماشي", ["man", "woman"], [(0, "متفقين؟", 1.0, "gold"), (1, "إيه", 3.0, "green")]),
   dict(k="vs", at="وروض الأطفال؟ ماشي", until="دابا الوراق ديال الهوية", box=VSB,
        right=dict(title="من الابتدائي للثانوي", value="Unica", sub="أونلاين", icon="phone", color="blue"),
        left=dict(title="روض الأطفال", value="ورقة", sub="فالسكريتارية", icon="file-text", color="gold"), gap=4.0),
   dict(k="icons", at="دابا الوراق ديال الهوية", until="وإلى نقصو شي وراق", box=WIDE, cols=4,
        items=[["user", "الهوية", "blue"], ["license", "الكود", "gold"], ["calendar", "الولادة", "green"], ["world", "الجنسية", "red"]], gap=1.2),
   dict(k="big", text="بالتحفظ", sub="iscrizione con riserva", at="وإلى نقصو شي وراق", until="والوراق ديال الصحة"),
   dict(k="people", at="والوراق ديال الصحة", until="ونرجعو لسلمى", box=FULL, people=["doctor", "child"],
        say=[dict(who=0, text="الكارني ديال التلقيح", at=0.8, bg="green")]),
   *PAIR(N_TO, "ونرجعو لسلمى", "وشي نصيحة عملية", "woman", "3 مدارس قريبين", "gold"),
   dict(k="cards", at="وشي نصيحة عملية", until=None, box=WIDE, cols=3,
        cards=[["clock", "الوقت", "orario"], ["users", "المطعم", "mensa"], ["school", "الطاليانية", "L2"]], gap=2.0),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الوراق من المغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="الوراق من المغرب", at=0.1, until="المدرسة فإيطاليا خاصها"),
   dict(k="map", at="المدرسة فإيطاليا خاصها", until="شنو خاصك تجيب من المغرب", box=BIGMAP, **MAROC_CA),
   dict(k="icons", at="شنو خاصك تجيب من المغرب", until="ربعة: عقد الولادة", box=WIDE, cols=3,
        items=[["clipboard-check", "النقط", "blue"], ["file-certificate", "شهادة التمدرس", "gold"], ["certificate", "الديبلوم", "green"]], gap=3.5),
   dict(k="icons", at="ربعة: عقد الولادة", until="والترجمة؟", box=WIDE, cols=2,
        items=[["file-text", "عقد الولادة", "blue"], ["stethoscope", "كارني التلقيح", "green"]], gap=2.5),
   dict(k="people", at="والترجمة؟", until="وفالمصادر اللي قرينا", box=R_BOX, people=["clerk"], say=[dict(who=0, text="مترجم محلف", at=0.8, bg="green")]),
   dict(k="map", at="والترجمة؟", until="وفالمصادر اللي قرينا", box=L_BOX, **N_BO),
   dict(k="vs", at="وفالمصادر اللي قرينا", until="وإلى ما عندك حتى ورقة", box=VSB,
        right=dict(title="الترجمة", value="سول", sub="كتعاون المدرسة", icon="file-text", color="green"),
        left=dict(title="الأبوستيل", value="؟", sub="ما لقيناهش للتسجيل", icon="certificate", color="grey"), gap=4.0),
   PPL("وإلى ما عندك حتى ورقة", "ونصيحة من القلب", ["office", "man"], [(0, "فين كان كيقرا؟", 1.0, "blue"), (1, "فالدار البيضاء", 4.0, "gold")]),
   dict(k="warn", text="جيب الوراق ملي باقي الولد فالمغرب", at="ونصيحة من القلب", until="نرجعو ليوسف", y=600),
   *PAIR(MED_BC, "نرجعو ليوسف", "وشي معلومة صغيرة", "hijab", "الملف واجد", "green"),
   dict(k="cards", at="وشي معلومة صغيرة", until="وإلى كان عند الولد شي مشكل", box=WIDE, cols=3,
        cards=[["world", "العربية", "arabo"], ["world", "الفرنسية", "francese"], ["calculator", "الرياضيات", "matematica"]], gap=2.0),
   dict(k="people", at="وإلى كان عند الولد شي مشكل", until="وحافظ ديما على الأصل", box=FULL, people=["doctor", "girl"],
        say=[dict(who=0, text="الشهادة مترجمة", at=0.8, bg="green")]),
   dict(k="steps", at="وحافظ ديما على الأصل", until=None, box=MID, steps=[
     ["النسخ للمدرسة", "copie"], ["الأصل عندك", "originali"]], gap=4.0, check_after=999),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات ديال التسجيل", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات ديال التسجيل", at=0.1, until="عندنا جوج طرق"),
   dict(k="vs", at="عندنا جوج طرق", until="الطريق اللولة، التسجيل", box=VSB,
        right=dict(title="العادي", value="يناير", sub="أونلاين", icon="phone", color="blue"),
        left=dict(title="وسط العام", value="أي نهار", sub="السكريتارية", icon="school", color="green"), gap=4.0),
   dict(k="calendar", at="الطريق اللولة، التسجيل", until="هاد العام، الجرائد", box=WIDE, day=13, month=1, sub="2026 · العام اللي فات · حتى 21/2"),
   dict(k="warn", text="2027/28: التاريخ الرسمي ما زال ما خرجش", at="هاد العام، الجرائد", until="الخطوة التانية: دخل", y=600),
   dict(k="steps", at="الخطوة التانية: دخل", until="وما تخافش من الزحام", box=MID, steps=[
     ["دخل للمنصة", "Unica"], ["المدرسة والاحتياط", "codice"], ["عمر الطلب", "dati"], ["التأكيد فالإيميل", "email"]], gap=6.0, check_after=999),
   PPL("وما تخافش من الزحام", "الطريق التانية، الولد", ["woman"], [(0, "ماشي بالساعة", 1.0, "green")]),
   dict(k="big", text="أي وقت", sub="فالعام الدراسي · الولد الأجنبي", at="الطريق التانية، الولد", until="الخطوة اللولة: ملي يوصل"),
   dict(k="steps", at="الخطوة اللولة: ملي يوصل", until="نحسبو مع يوسف", box=MID, steps=[
     ["الوراق فإيطاليا", "CF"], ["السكريتارية", "segreteria"], ["الأساتذة والقسم", "classe"], ["القراية", "scuola"]], gap=5.0, check_after=999),
   *PAIR(N_BO, "نحسبو مع يوسف", "والمدرسة سجلات أمين", "worker", "11 فبراير · الإعدادية", "blue"),
   dict(k="calendar", at="والمدرسة سجلات أمين", until="يعني الفرق بين الوصول", box=WIDE, day=11, month=2, sub="2027 · أمين تسجل"),
   dict(k="big", text="1", sub="نهار بين الوصول والتسجيل", at="يعني الفرق بين الوصول", until="وإلى المدرسة قالت"),
   dict(k="people", at="وإلى المدرسة قالت", until="وسلمى؟ فيناير", box=FULL, people=["man", "office"],
        say=[dict(who=1, text="ما كايناش البلاصة", at=0.6, bg="red"), dict(who=0, text="عطيني الورقة", at=4.0, bg="gold")]),
   *PAIR(N_TO, "وسلمى؟ فيناير", "إلى عجبك هاد الشرح", "woman", "آدم + ياسمين", "green"),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة اللولة"),
   dict(k="hub", at="الحالة اللولة", until="أمين عندو تلطاش", box=HUBB, center=["school", "القسم"],
        items=[["calendar", "العمر", "blue"], ["world", "نظام المغرب", "gold"], ["clipboard-check", "المستوى", "green"], ["certificate", "الديبلومات", "red"]], gap=2.0),
   dict(k="bars", at="أمين عندو تلطاش", until="الحالة التانية", box=BARB, bars=[
     ["القسم التالت", 3, "العمر", "blue"], ["القسم التاني", 2, "ممكن", "gold"]]),
   PPL("الحالة التانية", "الحالة التالتة", ["student", "office"], [(0, "الطاليانية صعيبة", 0.8, "blue"), (1, "كاينين الدروس", 4.0, "green")]),
   dict(k="big", text="30%", sub="فالعادة · ماشي سبب للرفض", at="الحالة التالتة", until="الحالة الرابعة"),
   dict(k="cards", at="الحالة الرابعة", until="الحالة الخامسة", box=WIDE, cols=2,
        cards=[["school", "المدرسة", "età + livello"], ["users", "CPIA", "adulti · licenza media"]], gap=3.0),
   dict(k="map", at="الحالة الخامسة", until="نحسبو مثال", box=BIGMAP, **MED_TC),
   dict(k="bars", at="نحسبو مثال", until="وفهاد الأيام كيدخل", box=BARB, bars=[
     ["الساعات فالعام", 990, "990", "blue"], ["الحضور 3/4", 743, "743", "green"], ["الغياب 1/4", 247, "247", "red"]]),
   dict(k="big", text="41", sub="نهار ديال 6 ساعات · كلشي داخل", at="وفهاد الأيام كيدخل", until="إذن إلى خديتي الولد"),
   dict(k="warn", text="شهر فالمغرب فوسط العام = خطر على العام كامل", at="إذن إلى خديتي الولد", until="الحالة السادسة", y=600),
   PPL("الحالة السادسة", "الحالة السابعة", ["man", "woman"], [(0, "أنا نسجل", 1.0, "blue"), (1, "متفقين", 3.5, "green")]),
   dict(k="icons", at="الحالة السابعة", until="الحالة التامنة", box=WIDE, cols=2,
        items=[["file-certificate", "الشهادة", "blue"], ["users", "الدعم فالقسم", "green"]], gap=2.0),
   dict(k="map", at="الحالة التامنة", until="الحالة التاسعة", box=BIGMAP, **IT_2),
   *PAIR(MAROC_CA, "الحالة التاسعة", None, "elder", "رجع لإيطاليا", "gold"),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء وشنو دير", at=0.1, until="الغلطة اللولة"),
   dict(k="steps", at="الغلطة اللولة", until="الغلطة الرابعة", box=MID, bad=True, steps=[
     ["آخر نهار", "!"], ["بلا سبيد", "SPID"], ["إيميل ما كتشوفوش", "email"]], gap=6.0, check_after=999),
   dict(k="people", at="الغلطة الرابعة", until="الغلطة الخامسة", box=FULL, people=["hijab"], say=[dict(who=0, text="البيرميسو؟ لا", at=0.8, bg="red")]),
   *PAIR(N_BO, "الغلطة الخامسة", "الغلطة السادسة", "student", "سجلني دابا", "red"),
   dict(k="steps", at="الغلطة السادسة", until="الغلطة التاسعة", box=MID, bad=True, steps=[
     ["بلا وراق المغرب", "!"], ["نسيان روض الأطفال", "infanzia"], ["سفر طويل", "3/4"]], gap=5.0, check_after=999),
   dict(k="big", text="15", sub="نهار بلا مبرر فـ3 شهور", at="الغلطة التاسعة", until="المدير كيبلغ العائلة"),
   dict(k="steps", at="المدير كيبلغ العائلة", until="ماشي باش نخوفوكم", box=MID, steps=[
     ["المدير كيبلغ العائلة", "1"], ["المدير كيبلغ العمدة", "2"], ["الإنذار ديال العمدة", "3"], ["سيمانة باش تبرر", "7"]], gap=3.0, check_after=999),
   dict(k="vs", at="ماشي باش نخوفوكم", until="الغلطة العاشرة", box=VSB,
        right=dict(title="الغياب", value="1", sub="عام · حد أقصى", icon="alert-triangle", color="red"),
        left=dict(title="بلا تسجيل", value="2", sub="عامين · حد أقصى", icon="x", color="red"), gap=1.5),
   dict(k="warn", text="ما تخلص حتى واحد باش يلقى ليك البلاصة", at="الغلطة العاشرة", until="الغلطة الحادية عشر", y=600),
   PPL("الغلطة الحادية عشر", "إلى المدرسة رفضات", ["girl", "office"], [(0, "عربية وفرنسية", 1.0, "blue"), (1, "مزيان نعرفو", 4.0, "green")]),
   dict(k="hub", at="إلى المدرسة رفضات", until="إلى طلبو منك البيرميسو", box=HUBB, center=["file-text", "ورقة الرفض"],
        items=[["user", "المدير", "red"], ["school", "مدرسة أخرى", "green"], ["building-bank", "مكتب التعليم", "blue"], ["users", "الباترونا", "gold"]], gap=2.0),
   PPL("إلى طلبو منك البيرميسو", "إلى الولد تحط", ["man", "clerk"], [(0, "القانون ما كيطلبوش", 1.0, "gold"), (1, "الباترونا", 4.0, "green")]),
   dict(k="icons", at="إلى الولد تحط", until="وإلى تبدل العنوان", box=WIDE, cols=3,
        items=[["users", "الأساتذة", "blue"], ["calendar", "الموعد", "gold"], ["file-certificate", "الشهادات", "green"]], gap=3.0),
   dict(k="icons", at="وإلى تبدل العنوان", until=None, box=WIDE, cols=2,
        items=[["home", "العنوان", "blue"], ["phone", "التيليفون", "gold"]], gap=2.0),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   QA("السؤال اللول", "السؤال التاني", "hijab", "بلا بيرميسو؟", "إيه · تسجلو", "blue"),
   QA("السؤال التاني", "السؤال التالت", "man", "تزاد فيناير 2022", "ماشي واجب", "gold"),
   QA("السؤال التالت", "السؤال الرابع", "woman", "ما عندي السبيد", "ديرو دابا", "blue"),
   *PAIR(MED_BC, "السؤال الرابع", "السؤال الخامس", "worker", "جاي فأبريل", "gold"),
   QA("السؤال الخامس", "السؤال السادس", "man", "غادي يرجع للور؟", "الأساتذة كيقررو", "blue"),
   QA("السؤال السادس", "السؤال السابع", "clerk", "الأبوستيل؟", "سول السكريتارية", "gold"),
   *PAIR(MAROC_CA, "السؤال السابع", "السؤال التامن", "hijab", "شهر فالمغرب؟", "red"),
   QA("السؤال التامن", "السؤال التاسع", "student", "عندي 17 عام", "إيه · تقرا", "blue"),
   QA("السؤال التاسع", "السؤال العاشر", "woman", "مفارقين", "متفقين فالطلب", "gold"),
   QA("السؤال العاشر", "السؤال الحادي عشر", "man", "فاش؟", "تسنى المذكرة", "blue"),
   QA("السؤال الحادي عشر", "السؤال التاني عشر", "hijab", "روض الأطفال واجب؟", "لا", "gold"),
   QA("السؤال التاني عشر", "السؤال التالت عشر", "girl", "ما كنعرفش الطاليانية", "كاينين الدروس", "blue"),
   QA("السؤال التالت عشر", "السؤال الرابع عشر", "man", "ما كايناش البلاصة", "ورقة الرفض", "red"),
   *PAIR(N_TO, "السؤال الرابع عشر", "السؤال الخامس عشر", "woman", "بلا ريزيدينسا", "gold"),
   QA("السؤال الخامس عشر", "وإلى عندك سؤال آخر", "worker", "المدرسة عمرات", "الاحتياطية", "blue"),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك فالكومونتير", sub="ونجاوبوك فالفيديو الجاي"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: العمر"),
   dict(k="rows", at="واحد: العمر", until="ستة: الوراق ديال المغرب", y=210, gap=110, size=42, rows=[
     ("العمر", "6 / 3", "واحد: العمر"),
     ("الهوية الرقمية", "SPID / CIE", "جوج: الهوية"),
     ("الكود فيسكالي", "CF", "تلاتة: الكود"),
     ("المدرسة والاحتياط", "codice", "ربعة: الكود"),
     ("الإيميل", "email", "خمسة: الإيميل"),
   ]),
   dict(k="rows", at="ستة: الوراق ديال المغرب", until="ونعاودو الحالات", y=210, gap=110, size=42, rows=[
     ("وراق المغرب", "6", "ستة: الوراق"),
     ("المذكرة", "7", "سبعة: المذكرة"),
     ("جاي فوسط العام", "8", "تمنية: الولد"),
     ("الحضور", "3/4", "تسعة: الحضور"),
     ("بلا وسطاء", "10", "عشرة: ما تخلص"),
   ]),
   *PAIR(N_TO, "ونعاودو الحالات", "ويوسف فبولونيا", "woman", "آدم وياسمين", "green"),
   *PAIR(MED_BC, "ويوسف فبولونيا", "وتلاتة ديال النصائح", "worker", "أمين فالإعدادية", "blue"),
   dict(k="hub", at="وتلاتة ديال النصائح", until="ونعاودو الأرقام المهمة", box=HUBB, center=["clipboard-check", "النصائح"],
        items=[["calendar", "دجنبر", "blue"], ["file-text", "ملف واحد", "gold"], ["users", "ما تبقاش بوحدك", "green"], ["phone", "نسخة فالتيليفون", "red"]], gap=2.5),
   dict(k="cards", at="ونعاودو الأرقام المهمة", until="وتذكر بلي التواريخ", box=WIDE, cols=3,
        cards=[["school", "6", "primaria"], ["heart", "3", "infanzia"], ["calendar", "30/4", "anticipo"],
               ["certificate", "16 / 18", "obbligo"], ["clipboard-check", "3/4", "frequenza"], ["alert-triangle", "15", "giorni / 3 mesi"]], gap=1.8),
   dict(k="warn", text="التواريخ كتخرج فالمذكرة · الكلمة الأخيرة عند المدرسة", at="وتذكر بلي التواريخ", until="وشي كلمة على العائلات", y=600),
   dict(k="map", at="وشي كلمة على العائلات", until="وفالآخر، القراية", box=BIGMAP, **MED_BC),
   PPL("وفالآخر، القراية", "ونتا، واش عندك", ["child", "girl"], [(0, "المدرسة!", 1.5, "green")]),
   PPL("ونتا، واش عندك", "سيفي هاد الفيديو", ["man", "hijab"], [(0, "إيه", 2.0, "green"), (1, "عامين باقي", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وإلى ما زال ما مشترك", ["elder", "woman"], [(0, "صيفطو للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وإلى ما زال ما مشترك", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("ولدك غادي يقرا فإيطاليا؟", (236, 196, 96)), "التسجيل فالمدرسة 2027", "والولد اللي جاي من المغرب"],
  num="6", numsub="سنين · القسم اللول",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
