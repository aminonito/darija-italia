import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-19-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-19-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-19-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = []
for _k, _o in CUTS:
    _cut(_k, _o)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · DPR 1124/1965 · Ministero del Lavoro · persone di fantasia"
S_REQ = "Ministero del Lavoro (agg. 22/9/2026) · Studio Cataldi · LeggeInChiaro · Centro Fiscale (colf 2026) · Money.it"
S_DOC = "Ministero del Lavoro «Indicazioni su tempi e modalità» · dipendenti.it 14/11/2026 · Centro Fiscale 2026 (2 giorni, 24 ore, 1.290-7.745 €)"
S_MA = "HCCH (Marocco apostille 14/8/2016) · PensioniOggi + deQuo (rendita superstiti, pagamento all'estero) · consigli generali"
S_SOLDI = "LeggeInChiaro + dipendenti.it + Centro Fiscale + Studio Cataldi (60% / 75%, 15 giorni, 6-15-16%) · Edotto + PMI.it (+1,4% dal 1/7/2026) · calcoli nostri"
S_CASI = "Centro Fiscale + Money.it (colf) · PensioniOggi + deQuo (superstiti) · Edotto + MySolution · InformazioneFiscale + PMI.it"
S_ERR = "Ministero del Lavoro · Money.it 4/12/2026 (opposizione, patronato gratuito) · Studio Cataldi · Centro Fiscale"
S_QA = "Fonti dei capitoli 02-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860)

MED_BG = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Bergamo", "plane"], pins=["Bergamo", "Casablanca"], labels=False)
MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Khouribga", "Torino", "plane"], pins=["Torino", "Khouribga"], labels=False)
MED_GE = dict(view="med", hl=["ITA", "MAR"], route=["Tanger", "Genova", "ship"], pins=["Genova", "Tanger"], labels=False)
MAROC_K = dict(view="maroc", hl=["MAR"], pins=["Khouribga"], labels=False)
MAROC_C = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_BG = dict(view="north", pins=["Bergamo"], labels=False)
N_GE = dict(view="north", pins=["Genova"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
IT_3 = dict(view="italy", pins=["Bergamo", "Genova", "Torino"], labels=False)

DOC_ROWS = ["NUMERO IDENTIFICATIVO", "DATA DI RILASCIO", "DIAGNOSI", "PROGNOSI (GIORNI)"]
DOC_TAGS = {0: "04 · NUMERO", 1: "03 · DATA", 2: "02 · DIAGNOSI", 3: "01 · PROGNOSI"}
def DOC(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="CERTIFICATO MEDICO DI INFORTUNIO", rows=DOC_ROWS,
                focus=focus, tag=DOC_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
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
 dict(audio="A.wav", text=T["A"], chapter="01 · الحادثة فالخدمة: الدليل", src=S_HOME, items=[
   PPL(0.2, "تضريتي فالخدمة؟", ["worker", "hijab"], [(0, "تضريت فالشانطي", 1.0, "red"), (1, "وشنو ندير دابا؟", 4.0, "blue")]),
   dict(k="head", text="تضريتي فالخدمة؟ الإينايل خطوة بخطوة", at="تضريتي فالخدمة؟", until="إلى ما زال ما مشترك", sub="infortunio sul lavoro · INAIL"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الدليل مهم", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="hub", at="علاش هاد الدليل مهم", until="المؤسسة اللي كتأمن", box=HUBB, center=["building-factory", "الخدمة"],
        items=[["home", "البني", "gold"], ["tractor", "الفلاحة", "green"], ["truck", "الترانسبور", "blue"], ["users", "الديور", "red"]], gap=2.0),
   dict(k="vs", at="المؤسسة اللي كتأمن", until="فهاد الفيديو غادي نمشيو", box=VSB,
        right=dict(title="المرض العادي", value="INPS", sub="malattia", icon="stethoscope", color="grey"),
        left=dict(title="الحادثة فالخدمة", value="INAIL", sub="infortunio", icon="building-hospital", color="green"), gap=3.0),
   dict(k="cards", at="فهاد الفيديو غادي نمشيو", until="وعندنا فصل خاص على المغرب", box=WIDE, cols=3,
        cards=[["users", "شكون محمي", "chi"], ["file-certificate", "الشهادة", "certificato"], ["clock", "جوج أيام", "denuncia"],
               ["coin-euro", "الفلوس", "60% · 75%"], ["alert-triangle", "الأخطاء", "errori"], ["scale", "الرفض", "patronato"]], gap=1.8),
   MAPF(MED_TO, "وعندنا فصل خاص على المغرب", "ومن بعد الأخطاء"),
   dict(k="map", at="غادي نمشيو مع ثلاثة", until="يوسف فبرغامو", box=BIGMAP, **IT_3),
   *PAIR(N_BG, "يوسف فبرغامو", "خديجة فجينوفا", "worker", "يوسف · برغامو · 40 يوم", "gold"),
   *PAIR(N_GE, "خديجة فجينوفا", "وحميد فتورينو", "hijab", "خديجة · جينوفا · 10 أيام", "blue"),
   *PAIR(N_TO, "وحميد فتورينو", "كل واحد فيهم", "man", "حميد · تورينو · 120 يوم", "red"),
   dict(k="big", text="1.776 €", sub="مثال يوسف · من الإينايل · الفصل الخامس", at="مثلا، فالفصل الخامس", until="وخاصك تعرف حاجة من الأول"),
   dict(k="vs", at="وخاصك تعرف حاجة من الأول", until="وشي حاجة مهمة من الأول", box=VSB,
        right=dict(title="الخدام", value="0 €", sub="lavoratore", icon="user", color="grey"),
        left=dict(title="المعلم", value="كيخلص", sub="premio INAIL", icon="building-bank", color="gold"), gap=3.0),
   dict(k="warn", text="الكونطرا الوطنية تقدر تزيد · الأمثلة من الخيال", at="وشي حاجة مهمة من الأول", until="وعلاش درنا هاد الأمثلة", y=600),
   dict(k="icons", at="وعلاش درنا هاد الأمثلة", until="سيفي هاد الفيديو", box=ICB, cols=3, items=[
     ["building-factory", "الشانطي", "gold"], ["home", "الدار", "blue"], ["car", "الطريق", "red"]], gap=1.5),
   PPL("سيفي هاد الفيديو", None, ["woman", "elder"], [(0, "سيفي الفيديو", 1.0, "green"), (1, "صيفطو للي خدام فالبني", 3.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · شكون محمي وشنو كتحسب", src=S_REQ, items=[
   dict(k="chapter", num="02", title="شكون محمي", at=0.1, until="أول حاجة خاصك تفهمها"),
   dict(k="steps", at="أول حاجة خاصك تفهمها", until="شكون محمي؟", box=MID, steps=[
     ["سبب عنيف ومفاجئ", "causa violenta"], ["بسبب الخدمة", "lavoro"], ["أكثر من تلت أيام", "> 3 giorni"]], gap=3.5, check_after=999),
   dict(k="hub", at="شكون محمي؟", until="إذن خديجة، البادانتي", box=HUBB, center=["building-hospital", "الإينايل"],
        items=[["building-factory", "المعمل", "gold"], ["home", "البني", "blue"], ["tractor", "الفلاحة", "green"], ["users", "الكولف", "red"]], gap=2.0),
   *PAIR(N_GE, "إذن خديجة، البادانتي", "ودابا الحالة ديال الطريق", "hijab", "محمية · INPS + INAIL", "green"),
   dict(k="map", at="ودابا الحالة ديال الطريق", until="هاد الحادثة محمية، ولكن بشروط", box=BIGMAP, **N_TO),
   dict(k="icons", at="هاد الحادثة محمية، ولكن بشروط", until="وإلى كنتي سايق", box=ICB, cols=3, items=[
     ["map-pin", "الطريق العادي", "green"], ["school", "الولاد للمدرسة", "blue"], ["car", "ضروري", "gold"]], gap=2.5),
   dict(k="warn", text="الشراب · المخدرات · بلا بيرمي = الحماية كتطيح", at="وإلى كنتي سايق", until="نشوفو الأمثلة ديالنا", y=600),
   PPL("نشوفو الأمثلة ديالنا", "نشوفو حميد", ["worker", "hijab"], [(0, "طحت من السقالة", 1.0, "gold"), (1, "زلقت فالدوش", 4.5, "blue")]),
   *PAIR(N_TO, "نشوفو حميد", "وكاين حتى المرض", "man", "الطريق العادي · بكري", "green"),
   dict(k="cards", at="وكاين حتى المرض", until="والسؤال اللي كيطرحو بزاف", box=WIDE, cols=2,
        cards=[["tool", "الضهر", "carichi"], ["droplet", "الصدر", "polveri"]], gap=1.5),
   PPL("والسؤال اللي كيطرحو بزاف", "وشي حاجة أخرى مهمة", ["worker", "office"], [(0, "بلا كونطرا؟", 1.0, "red"), (1, "قول الحقيقة والباترونا", 4.5, "green")]),
   dict(k="vs", at="وشي حاجة أخرى مهمة", until="وعلاش هاد الفرق مهم", box=VSB,
        right=dict(title="تعطلتي", value="كتخسر", sub="in ritardo", icon="x", color="red"),
        left=dict(title="فالحين", value="الحق كامل", sub="subito", icon="check", color="green"), gap=2.5),
   dict(k="vs", at="وعلاش هاد الفرق مهم", until="إذن الخلاصة ديال هاد الفصل", box=VSB,
        right=dict(title="مرض عادي", value="INPS", sub="malattia", icon="stethoscope", color="grey"),
        left=dict(title="فالخدمة", value="INAIL", sub="infortunio", icon="building-hospital", color="green"), gap=2.5),
   dict(k="rows", at="إذن الخلاصة ديال هاد الفصل", until=None, y=250, gap=120, size=44, rows=[
     ("سبب عنيف والخدمة", "1", "سبب عنيف، بسبب"), ("أكثر من تلت أيام", "2", "وأكثر من تلت أيام."),
     ("الطريق بشروط", "3", "والطريق محمي"), ("علم المعلم فالحين", "4", "وعلم المعلم فالحين")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الشهادة والتصريح", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الشهادة والتصريح", at=0.1, until="نبداو بنهار الحادثة"),
   *PAIR(N_BG, "نبداو بنهار الحادثة", "علاش هادي مهمة؟", "doctor", "قول: وقعت فالخدمة", "gold"),
   dict(k="vs", at="علاش هادي مهمة؟", until="ودابا نقراو الشهادة", box=VSB,
        right=dict(title="شهادة المرض", value="INPS", sub="malattia", icon="file-text", color="grey"),
        left=dict(title="شهادة الحادثة", value="INAIL", sub="online", icon="file-certificate", color="green"), gap=3.0),
   DOC(0, "ودابا نقراو الشهادة", "التانية: التاريخ ديال الشهادة"),
   DOC(1, "التانية: التاريخ ديال الشهادة", "التالتة: التشخيص"),
   DOC(2, "التالتة: التشخيص", "والرابعة: الأيام ديال الراحة"),
   DOC(3, "والرابعة: الأيام ديال الراحة", "شنو خاصك دير بهاد الورقة"),
   dict(k="icons", at="شنو خاصك دير بهاد الورقة", until="ودابا الدور ديال المعلم", box=ICB, cols=3, items=[
     ["file-certificate", "الرقم", "gold"], ["calendar", "التاريخ", "blue"], ["clock", "الأيام", "green"]], gap=1.5),
   dict(k="big", text="2", sub="أيام للمعلم باش يصرح · prognosi > 3 giorni", at="ودابا الدور ديال المعلم", until="وإلى كانت الراحة نهار واحد"),
   dict(k="cards", at="وإلى كانت الراحة نهار واحد", until="والمعلم اللي ما داروش", box=WIDE, cols=3,
        cards=[["chart-bar", "نهار واحد", "statistica"], ["clock", "أكثر من 3", "2 giorni"], ["alert-triangle", "خطر الموت", "24 ore"]], gap=2.0),
   dict(k="bars", at="والمعلم اللي ما داروش", until="نشوفو يوسف", box=BARB, bars=[
     ["الأقل", 1290, "1.290 €", "gold"], ["الأكثر", 7745, "7.745 €", "red"]]),
   dict(k="big", text="40", sub="يوم ديال الراحة · يوسف · التصريح فجوج أيام", at="نشوفو يوسف", until="وخديجة؟ المعلم ديالها"),
   PPL("وخديجة؟ المعلم ديالها", "وإلى المعلم ما بغاش يصرح", ["hijab", "elder"], [(0, "خاصكم تصرحو", 1.0, "blue"), (1, "نمشيو للباترونا", 4.5, "green")]),
   PPL("وإلى المعلم ما بغاش يصرح", "وشنو تقول فالبرونطو", ["office", "worker"], [(0, "قول طحت فالدار", 1.0, "red"), (1, "لا، فالخدمة", 3.5, "green")]),
   dict(k="steps", at="وشنو تقول فالبرونطو", until="ووراق أخرى خاصك تجمعهم", box=MID, steps=[
     ["فين", "dove"], ["فشمن ساعة", "ora"], ["كيفاش وقعت", "come"]], gap=2.0, check_after=999),
   dict(k="icons", at="ووراق أخرى خاصك تجمعهم", until="إذن الخلاصة: شهادة الحادثة", box=ICB, cols=4, items=[
     ["receipt", "البوستا باغا", "gold"], ["file-text", "الكونطرا", "blue"], ["users", "الشهود", "green"], ["camera", "التصاور", "red"]], gap=1.5),
   dict(k="rows", at="إذن الخلاصة: شهادة الحادثة", until=None, y=250, gap=130, size=44, rows=[
     ("شهادة الحادثة", "1", "شهادة الحادثة ماشي"), ("الرقم والتاريخ والأيام", "2", "الرقم والتاريخ والأيام"),
     ("المعلم: 2 أيام", "3", "والمعلم عندو جوج")]),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · المغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="المغرب", at=0.1, until="الحالة اللولة: تضريتي فإيطاليا"),
   MAPF(MED_BG, "الحالة اللولة: تضريتي فإيطاليا", "المشكل هو هذا"),
   PPL("المشكل هو هذا", "إذن قبل ما تحجز", ["office", "worker"], [(0, "الفيزيطا نهار 10", 1.0, "blue"), (1, "أنا فالمغرب…", 4.0, "red")]),
   dict(k="steps", at="إذن قبل ما تحجز", until="الحالة التانية: الحادثة وقعت", box=MID, steps=[
     ["سول الطبيب", "medico"], ["سول الإينايل", "INAIL"], ["الجواب مكتوب", "per iscritto"]], gap=2.0, check_after=999),
   MAPF(MAROC_C, "الحالة التانية: الحادثة وقعت", "وما تنساش: التأمين الإيطالي"),
   dict(k="warn", text="العطلة = ماشي حادثة فالخدمة", at="وما تنساش: التأمين الإيطالي", until="الحالة التالتة", y=600),
   dict(k="hub", at="الحالة التالتة", until="الحالة الرابعة، وهي الأصعب", box=HUBB, center=["building-hospital", "الإينايل"],
        items=[["map-pin", "العنوان الجديد", "gold"], ["building-bank", "الحساب", "blue"], ["stethoscope", "المراجعة", "green"], ["mail", "الرسائل", "red"]], gap=2.5),
   *PAIR(MAROC_K, "الحالة الرابعة، وهي الأصعب", "وهنا كيجيو الوراق المغربية", "woman", "الباترونا فإيطاليا", "blue"),
   dict(k="icons", at="وهنا كيجيو الوراق المغربية", until="هاد الوراق خاصهم يكونو", box=ICB, cols=3, items=[
     ["file-text", "عقد الزواج", "gold"], ["file-certificate", "عقود الازدياد", "blue"], ["users", "الحالة العائلية", "green"]], gap=1.8),
   dict(k="cards", at="هاد الوراق خاصهم يكونو", until="ولا تنساش: إلى كان الزواج", box=WIDE, cols=2,
        cards=[["certificate", "الأبوستيل", "dal 2016"], ["file-text", "الترجمة", "traduttore giurato"]], gap=2.0),
   PPL("ولا تنساش: إلى كان الزواج", "وإلى كان شي ولد كبير", ["hijab", "office"], [(0, "الزواج فالمغرب", 1.0, "gold"), (1, "بالأبوستيل والترجمة", 3.5, "green")]),
   dict(k="icons", at="وإلى كان شي ولد كبير", until="نصيحة: سولو الباترونا", box=ICB, cols=2, items=[
     ["school", "شهادة القراية", "blue"], ["building-bank", "الحساب البنكي", "gold"]], gap=2.0),
   MAPF(MED_TO, "ونرجعو لحميد ديالنا", "إلى عجبك هاد الشرح"),
   dict(k="cta", at="إلى عجبك هاد الشرح", until="إذن الخلاصة ديال المغرب", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
   dict(k="rows", at="إذن الخلاصة ديال المغرب", until=None, y=250, gap=120, size=44, rows=[
     ("الراحة ماشي عطلة", "1", "الراحة ماشي عطلة"), ("سول قبل السفر", "2", "سول قبل ما تسافر"),
     ("العنوان الجديد", "3", "عطي العنوان"), ("الأبوستيل والترجمة", "4", "والوراق المغربية")]),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والفلوس", src=S_SOLDI, items=[
   dict(k="chapter", num="05", title="الخطوات والفلوس", at=0.1, until="نعاودو الخطوات بالترتيب"),
   dict(k="steps", at="نعاودو الخطوات بالترتيب", until="ربعة: المعلم كيصرح", box=MID, steps=[
     ["علم المعلم", "subito"], ["الطبيب", "certificato"], ["الشهادة للمعلم", "numero"]], gap=3.0, check_after=999),
   dict(k="steps", at="ربعة: المعلم كيصرح", until="دابا شكون كيخلص؟", box=MID, steps=[
     ["التصريح", "2 giorni"], ["الملف", "INAIL"], ["الفلوس", "dal 4° giorno"]], gap=2.5, check_after=999),
   dict(k="vs", at="دابا شكون كيخلص؟", until="ومن النهار الرابع، كتبدا", box=VSB,
        right=dict(title="نهار الحادثة", value="المعلم", sub="giorno evento", icon="building-bank", color="gold"),
        left=dict(title="3 أيام", value="المعلم", sub="carenza · CCNL", icon="calendar", color="gold"), gap=3.0),
   dict(k="bars", at="ومن النهار الرابع، كتبدا", until="والخلصة اليومية المتوسطة كيحسبوها", box=BARB, bars=[
     ["النهار 4 حتى 90", 60, "60%", "gold"], ["من 91", 75, "75%", "green"]]),
   dict(k="big", text="15", sub="يوم قبل الحادثة · الخلصة اليومية المتوسطة", at="والخلصة اليومية المتوسطة كيحسبوها", until="وبزاف ديال الكونطرات الوطنية"),
   PPL("وبزاف ديال الكونطرات الوطنية", "دابا الأمثلة. يوسف", ["worker", "office"], [(0, "شحال كيكمل المعلم؟", 1.0, "blue"), (1, "شوف الكونطرا", 4.0, "green")]),
   *PAIR(N_BG, "دابا الأمثلة. يوسف", "ستين فالمية ديال تمانين", "worker", "80 أورو فالنهار · 40 يوم", "gold"),
   dict(k="rows", at="ستين فالمية ديال تمانين", until="حميد: الخلصة اليومية", y=260, gap=130, size=46, rows=[
     ("فالنهار", "48 €", "ستين فالمية ديال"), ("الأيام", "37", "سبعة وتلاتين ضرب"), ("المجموع", "1.776 €", "هادي ألف وسبع مية")]),
   *PAIR(N_TO, "حميد: الخلصة اليومية", "ومن النهار الواحد وتسعين حتى المية", "man", "70 أورو فالنهار · 120 يوم", "red"),
   dict(k="bars", at="ومن النهار الواحد وتسعين حتى المية", until="مثال تالت صغير", box=BARB, bars=[
     ["87 يوم", 3654, "3.654 €", "gold"], ["30 يوم", 1575, "1.575 €", "green"], ["المجموع", 5229, "5.229 €", "blue"]]),
   dict(k="big", text="720 €", sub="مثال: 100 € فالنهار · 12 يوم من الإينايل", at="مثال تالت صغير", until="وشحال كتخلص نتا"),
   dict(k="big", text="0 €", sub="الطبيب · الشهادة · الباترونا", at="وشحال كتخلص نتا", until="والأجل؟ باش تطلب"),
   dict(k="big", text="3", sub="سنين و150 يوم · القاعدة العامة", at="والأجل؟ باش تطلب", until="وشي حاجة أخرى: من بعد"),
   dict(k="cards", at="إلى بقا الضرر أقل من ستة", until="والرونديتا ديال الإينايل", box=WIDE, cols=3,
        cards=[["x", "صغير", "< 6% · niente"], ["cash", "متوسط", "6-15% · capitale"], ["calendar", "كبير", "16%+ · rendita"]], gap=2.5),
   dict(k="big", text="+1,4%", sub="الأرقام ديال الإينايل من 1/7/2026", at="والأرقام ديال الإينايل كتطلع", until="إذن الخلاصة: المعلم"),
   dict(k="rows", at="إذن الخلاصة: المعلم", until=None, y=250, gap=130, size=44, rows=[
     ("المعلم: الأيام اللولة", "1", "المعلم الأيام اللولة"), ("من النهار الرابع", "60%", "الإينايل ستين"),
     ("من النهار 91", "75%", "خمسة وسبعين من الواحد"), ("كلشي بلاش", "4", "وكلشي بلاش")]),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة اللولة: الكولف"),
   *PAIR(N_GE, "الحالة اللولة: الكولف", "شكون كيخلص التلت أيام", "hijab", "الكولف محمية", "green"),
   dict(k="vs", at="شكون كيخلص التلت أيام", until="والسؤال اللي كيخوف بزاف", box=VSB,
        right=dict(title="3 أيام", value="العائلة", sub="CCNL domestico", icon="home", color="gold"),
        left=dict(title="من النهار 4", value="INAIL", sub="60% · 75%", icon="building-hospital", color="green"), gap=3.0),
   dict(k="bars", at="عشرة أيام إلى كان عندك", until="خديجة عندها تلت سنين", box=BARB, bars=[
     ["أقل من ستة شهور", 10, "10", "red"], ["حتى عامين", 45, "45", "gold"], ["أكثر من عامين", 180, "180", "green"]]),
   PPL("خديجة عندها تلت سنين", "وإلى كانت خديجة كتخدم عند جوج", ["hijab", "elder"], [(0, "10 أيام برك", 1.0, "blue"), (1, "الخدمة ديالك محفوظة", 3.5, "green")]),
   dict(k="map", at="وإلى كانت خديجة كتخدم عند جوج", until="الحالة التانية: الخدام العادي", box=BIGMAP, **N_GE),
   dict(k="hub", at="الحالة التانية: الخدام العادي", until="الحالة التالتة: الحادثة كانت", box=HUBB, center=["id", "البيرميسو"],
        items=[["file-text", "الكونطرا", "green"], ["receipt", "البوستا باغا", "gold"], ["calendar", "التجديد", "blue"], ["building-factory", "الخدمة", "red"]], gap=2.5),
   *PAIR(N_BG, "الحالة التالتة: الحادثة كانت", "هادي خدمة ديال محامي", "worker", "سقالة بلا حماية", "red"),
   dict(k="warn", text="الفرق من المعلم = محامي مختص", at="هادي خدمة ديال محامي", until="الحالة الرابعة: الضرر الدايم", y=600),
   dict(k="cards", at="الحالة الرابعة: الضرر الدايم", until="إلى بقا ليوسف", box=WIDE, cols=3,
        cards=[["x", "صغير", "< 6% · 0 €"], ["cash", "متوسط", "6-15% · capitale"], ["calendar", "كبير", "16%+ · rendita"]], gap=1.5),
   PPL("إلى بقا ليوسف", "الحالة الخامسة: الله يحفظ", ["worker", "doctor"], [(0, "المعصم ضعيف", 1.0, "gold"), (1, "نقيسو النسبة", 3.5, "blue")]),
   dict(k="bars", at="الحالة الخامسة: الله يحفظ", until="الولاد كيشدو حتى", box=BARB, bars=[
     ["الزوج", 50, "50%", "gold"], ["كل ولد", 20, "20%", "blue"], ["بلا الواليدين", 40, "40%", "green"], ["المجموع", 100, "100% max", "red"]]),
   dict(k="rows", at="الولاد كيشدو حتى", until="وإلى ما كانش زوج", y=260, gap=130, size=46, rows=[
     ("الولاد", "18", "الولاد كيشدو حتى"), ("الثانوي", "21", "وحتى واحد وعشرين"), ("الجامعة", "26", "وحتى ستة وعشرين")]),
   dict(k="big", text="12.515,64 €", sub="مرة وحدة فحالة الموت · من 1/7/2026", at="وكاين حتى مبلغ مرة وحدة", until="والعائلة تقدر تطلب تسبيق"),
   dict(k="big", text="3", sub="شهور تسبيق ديال الرونديتا", at="والعائلة تقدر تطلب تسبيق", until="وزيد على هادشي، كاين صندوق"),
   dict(k="big", text="128.938 €", sub="حتى · الصندوق ديال الحوادث الخطيرة · حسب العائلة", at="وزيد على هادشي، كاين صندوق", until="إذن الخلاصة: الكولف"),
   dict(k="rows", at="إذن الخلاصة: الكولف", until=None, y=250, gap=120, size=44, rows=[
     ("الكولف محمية", "1", "الكولف عندها"), ("الخدمة محفوظة", "2", "الخدمة محفوظة"),
     ("غلطة المعلم", "3", "الغلطة ديال المعلم"), ("حق العائلة", "4", "والعائلة عندها")]),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وإلى رفضو", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء وإلى رفضو", at=0.1, until="الخطأ اللول"),
   PPL("الخطأ اللول", "الخطأ التاني", ["worker", "man"], [(0, "غير ضربة صغيرة", 1.0, "gold"), (1, "قولها دابا", 3.5, "red")]),
   PPL("الخطأ التاني", "الخطأ التالت", ["doctor", "worker"], [(0, "فين تضريتي؟", 1.0, "blue"), (1, "فالدار…", 3.5, "red")]),
   dict(k="icons", at="الخطأ التالت", until="الخطأ الرابع", box=ICB, cols=3, items=[
     ["file-certificate", "الرقم", "red"], ["calendar", "التاريخ", "red"], ["clock", "الأيام", "red"]], gap=1.2),
   MAPF(MED_TO, "الخطأ الرابع", "الخطأ الخامس"),
   dict(k="warn", text="الشراب · بلا بيرمي · دورة طويلة", at="الخطأ الخامس", until="الخطأ السادس", y=600),
   PPL("الخطأ السادس", "الخطأ السابع", ["office", "woman"], [(0, "وقعي هنا", 1.0, "gold"), (1, "نسول قبل", 3.5, "green")]),
   dict(k="icons", at="الخطأ السابع", until="الخطأ التامن", box=ICB, cols=2, items=[
     ["receipt", "البوستا باغا", "gold"], ["check", "التكملة", "green"]], gap=1.5),
   dict(k="vs", at="الخطأ التامن", until="الخطأ التاسع", box=VSB,
        right=dict(title="السمسار", value="كتخلص", sub="attenzione", icon="cash", color="red"),
        left=dict(title="الباترونا", value="0 €", sub="gratis", icon="users", color="green"), gap=2.0),
   MAPF(MAROC_K, "الخطأ التاسع", "والخطأ العاشر"),
   dict(k="big", text="الوقت", sub="الآجال والأدلة كتضيع", at="والخطأ العاشر", until="الخطأ الحادي عشر"),
   dict(k="icons", at="الخطأ الحادي عشر", until="والخطأ الثاني عشر", box=ICB, cols=3, items=[
     ["file-certificate", "الشهادات", "gold"], ["mail", "الرسائل", "blue"], ["camera", "التصاور", "green"]], gap=1.5),
   PPL("والخطأ الثاني عشر", "ودابا: شنو دير إلى رفضو", ["worker", "doctor"], [(0, "نرجع للخدمة؟", 1.0, "gold"), (1, "أنا اللي نقرر", 3.5, "blue")]),
   dict(k="hub", at="ودابا: شنو دير إلى رفضو", until="أول حاجة: اقرا الرسالة", box=HUBB, center=["building-hospital", "الإينايل"],
        items=[["x", "ماشي فالخدمة", "red"], ["percentage", "النسبة صغيرة", "gold"], ["mail", "الرسالة", "blue"], ["users", "الباترونا", "green"]], gap=2.0),
   dict(k="steps", at="أول حاجة: اقرا الرسالة", until="تلاتة: إلى ما تحلش", box=MID, steps=[
     ["اقرا الرسالة", "data"], ["الباترونا فالحين", "gratis"], ["الاعتراض", "opposizione"]], gap=3.0, check_after=999),
   dict(k="vs", at="تلاتة: إلى ما تحلش", until="نشوفو حميد: الإينايل", box=VSB,
        right=dict(title="المشكل مع المعلم", value="السانديكا", sub="ispettorato", icon="building-factory", color="gold"),
        left=dict(title="المشكل مع الإينايل", value="القاضي", sub="tribunale del lavoro", icon="scale", color="blue"), gap=2.5),
   *PAIR(N_TO, "نشوفو حميد: الإينايل", "إذن الخلاصة: قول الحقيقة", "man", "الخريطة والطوبيس", "green"),
   dict(k="rows", at="إذن الخلاصة: قول الحقيقة", until=None, y=250, gap=120, size=44, rows=[
     ("قول الحقيقة", "1", "قول الحقيقة"), ("علم فالحين", "2", "علم فالحين"),
     ("ما توقعش بلا ما تفهم", "3", "ما توقعش"), ("الباترونا فالحين", "4", "وإلى رفضو")]),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول:"),
   QA("السؤال اللول:", "السؤال التاني:", "worker", "تضريت شوية", "علم المعلم ديما", "blue"),
   QA("السؤال التاني:", "السؤال التالت:", "man", "أنا فالتجربة", "محمي", "gold"),
   QA("السؤال التالت:", "السؤال الرابع:", "woman", "الإينايل ولا الإينبس؟", "الحادثة: الإينايل", "blue"),
   QA("السؤال الرابع:", "السؤال الخامس:", "worker", "شحال كنشد؟", "60 ثم 75 فالمية", "gold"),
   QA("السؤال الخامس:", "السؤال السادس:", "man", "التلت أيام؟", "المعلم", "green"),
   *PAIR(N_GE, "السؤال السادس:", "السؤال السابع:", "hijab", "العائلة تصرح؟ إيه", "blue"),
   *PAIR(N_TO, "السؤال السابع:", "السؤال التامن:", "man", "الموطور؟ بشروط", "gold"),
   QA("السؤال التامن:", "السؤال التاسع:", "worker", "بلا كونطرا؟", "الحقيقة والباترونا", "red"),
   MAPF(MED_BG, "السؤال التاسع:", "السؤال العاشر:"),
   QA("السؤال العاشر:", "السؤال الحادي عشر:", "worker", "قال ليا قول فالدار", "ما تقبلش", "red"),
   QA("السؤال الحادي عشر:", "السؤال الثاني عشر:", "man", "يجري عليا؟", "ما يقدرش بسبب الغياب", "green"),
   QA("السؤال الثاني عشر:", "السؤال التالت عشر:", "elder", "الضريبة؟", "لا", "green"),
   MAPF(MAROC_C, "السؤال التالت عشر:", "السؤال الرابع عشر:"),
   QA("السؤال الرابع عشر:", "السؤال الخامس عشر:", "woman", "شحال عندي؟", "3 سنين و150 يوم", "gold"),
   QA("السؤال الخامس عشر:", "السؤال السادس عشر:", "student", "الباترونا كيخلص؟", "بلاش", "green"),
   QA("السؤال السادس عشر:", "السؤال السابع عشر:", "hijab", "وراق العائلة؟", "أبوستيل وترجمة", "blue"),
   QA("السؤال السابع عشر:", "السؤال الثامن عشر:", "farmer", "الضهر من الخدمة؟", "ممكن مرض مهني", "gold"),
   QA("السؤال الثامن عشر:", "وزيد سؤال كيتعاود", "man", "رفضو ليا", "الباترونا فالحين", "red"),
   QA("وزيد سؤال كيتعاود", "وسؤال آخر: واش خاصني", "worker", "والرجوع من الخدمة؟", "محمي", "green"),
   QA("وسؤال آخر: واش خاصني", "السؤال التاسع عشر:", "woman", "نخلص التأمين؟", "لا، المعلم", "green"),
   QA("السؤال التاسع عشر:", "السؤال العشرين:", "worker", "زادوني أيام", "الرقم الجديد للمعلم", "blue"),
   QA("السؤال العشرين:", "السؤال الواحد وعشرين:", "hijab", "جوج عائلات؟", "كل وحدة كتأمن", "gold"),
   QA("السؤال الواحد وعشرين:", "وإلى عندك سؤال آخر", "man", "الخطية ديال المعلم؟", "من 1.290 أورو", "red"),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك فالكومونتير", sub="ونجاوبوك فالفيديو الجاي"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: الحادثة"),
   dict(k="rows", at="واحد: الحادثة", until="ستة: البوستا باغا", y=210, gap=110, size=42, rows=[
     ("علم المعلم", "1", "واحد: الحادثة"),
     ("الطبيب: فالخدمة", "2", "جوج: الطبيب"),
     ("الرقم · التاريخ · الأيام", "3", "تلاتة: الشهادة"),
     ("التصريح: 2 أيام", "4", "ربعة: التصريح"),
     ("الفلوس", "5", "خمسة: الفلوس"),
   ]),
   dict(k="rows", at="ستة: البوستا باغا", until="ونرجعو للتلاتة ديالنا", y=210, gap=110, size=42, rows=[
     ("البوستا باغا", "6", "ستة: البوستا باغا"),
     ("المغرب: سول قبل", "7", "سبعة: المغرب"),
     ("الضرر الدايم", "8", "تمنية: الضرر الدايم"),
     ("الرفض: الباترونا", "9", "تسعة: الرفض"),
   ]),
   dict(k="map", at="ونرجعو للتلاتة ديالنا", until="وكل واحد فيهم كان عندو", box=BIGMAP, **IT_3),
   dict(k="hub", at="وكل واحد فيهم كان عندو", until="ونعاودو الأرقام المهمة", box=HUBB, center=["check", "الوصفة"],
        items=[["clock", "فالحين", "gold"], ["scale", "الحقيقة", "blue"], ["file-text", "النسخ", "green"], ["users", "الباترونا", "red"]], gap=1.8),
   dict(k="cards", at="ونعاودو الأرقام المهمة", until="وتفكر: الحادثة فالخدمة", box=WIDE, cols=3,
        cards=[["clock", "2 أيام", "denuncia"], ["percentage", "60% · 75%", "indennità"], ["chart-bar", "6% · 16%", "permanente"],
               ["calendar", "3 سنين", "+150 giorni"], ["users", "0 €", "patronato"]], gap=1.6),
   dict(k="warn", text="حق مكتوب فالقانون · ماشي عيب", at="وتفكر: الحادثة فالخدمة", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="وقول لينا", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("وقول لينا", "وصيفط هاد الفيديو", ["worker", "hijab"], [(0, "تضريت مرة", 1.5, "gold"), (1, "ما كنتش عارفة", 3.5, "blue")]),
   dict(k="map", at="وصيفط هاد الفيديو", until="محتوى إخباري", box=BIGMAP, **MED_GE),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية ولا طبية", at="محتوى إخباري", until=None, y=600),
 ]),
]

THUMB = dict(
  title=[("تضريتي فالخدمة؟", GOLD), "الإينايل كتخلصك من النهار الرابع", "الوراق والأجل والمغرب"],
  num="60%", numsub="من الخلصة · ومن بعد 75 فالمية",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
