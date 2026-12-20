import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-20-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-20-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-20-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = []
for _k, _o in CUTS:
    _cut(_k, _o)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · art. 12 TUIR · L. 207/2024 · persone di fantasia"
S_REQ = "InformazioneFiscale 2/3/2026 · Money.it 2026 · ticonsiglio 2026 · INPS msg 698/2025 (2.840,51 € · 4.000 € · 21-29 anni · ascendenti conviventi)"
S_CALC = "Money.it 2026 · InformazioneFiscale 2026 · ticonsiglio 2026 (800/690 €, 950 €, 750 €) · calcoli nostri"
S_MA = "art. 12 c. 2-bis TUIR (L. 207/2024 c. 11) · INPS msg 698 del 26/2/2025 · EC News · InformazioneFiscale · HCCH (apostille Marocco 2016)"
S_STEP = "Money.it 2026 · ticonsiglio 2026 · INPS msg 698/2025 (art. 23 DPR 600/1973: comunicare le variazioni)"
S_CASI = "InformazioneFiscale · Money.it · ticonsiglio · INPS msg 698/2025 · consigli generali: chiedere al CAF"
S_ERR = "Money.it · ticonsiglio · INPS msg 698/2025 · consigli generali"
S_QA = "Fonti dei capitoli 02-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860)

MED_BS = dict(view="med", hl=["ITA", "MAR"], route=["Khouribga", "Brescia", "plane"], pins=["Brescia", "Khouribga"], labels=False)
MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Torino", "plane"], pins=["Torino", "Casablanca"], labels=False)
MED_BO = dict(view="med", hl=["ITA", "MAR"], route=["Tanger", "Bologna", "plane"], pins=["Bologna", "Tanger"], labels=False)
MAROC_K = dict(view="maroc", hl=["MAR"], pins=["Khouribga"], labels=False)
MAROC_C = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
IT_3 = dict(view="italy", pins=["Brescia", "Torino", "Bologna"], labels=False)

DOC_ROWS = ["IMPONIBILE IRPEF", "IRPEF LORDA", "DETRAZIONI LAV. DIP.", "DETRAZIONI FAMILIARI", "IRPEF NETTA"]
DOC_TAGS = {3: "01 · DETRAZIONI FAMILIARI", 4: "02 · IRPEF NETTA"}
def DOC(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="BUSTA PAGA", rows=DOC_ROWS,
                focus=focus, tag=DOC_TAGS[focus], done=[], warn=[], doc_at=0.4)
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
 dict(audio="A.wav", text=T["A"], chapter="01 · العائلة على حسابك: الدليل", src=S_HOME, items=[
   PPL(0.2, "شوف البوستا باغا ديالك", ["man", "hijab"], [(0, "العائلة فالمغرب", 1.0, "gold"), (1, "والفلوس تقطعو؟", 4.0, "red")]),
   dict(k="head", text="العائلة على حسابك: الضريبة فالبوستا باغا", at="شوف البوستا باغا ديالك", until="إلى ما زال ما مشترك", sub="detrazioni familiari a carico"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الدليل مهم", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="calendar", at="علاش هاد الدليل مهم", until="والتبديل الكبير", box=WIDE, day=1, month=1, sub="2025 · قانون الميزانية"),
   MAPF(MED_BS, "والتبديل الكبير", "ولكن ماشي كلشي ضاع"),
   dict(k="vs", at="ولكن ماشي كلشي ضاع", until="فهاد الفيديو غادي نمشيو", box=VSB,
        right=dict(title="العائلة فالمغرب", value="0 €", sub="residenti all'estero", icon="x", color="red"),
        left=dict(title="العائلة معاك", value="الحق", sub="residenti in Italia", icon="home", color="green"), gap=3.0),
   dict(k="cards", at="فهاد الفيديو غادي نمشيو", until="وعندنا فصل خاص على المغرب", box=WIDE, cols=3,
        cards=[["users", "شكون", "chi"], ["coin-euro", "الحد", "2.840,51 €"], ["calculator", "شحال", "calcolo"],
               ["world", "المغرب", "estero"], ["file-text", "الورقة", "modulo"], ["alert-triangle", "الأخطاء", "errori"]], gap=1.8),
   MAPF(MAROC_K, "وعندنا فصل خاص على المغرب", "غادي نمشيو مع ثلاثة"),
   dict(k="map", at="غادي نمشيو مع ثلاثة", until="كريم فبريشيا", box=BIGMAP, **IT_3),
   *PAIR(N_BS, "كريم فبريشيا", "يوسف فتورينو", "worker", "كريم · بريشيا · 24.000 أورو", "gold"),
   *PAIR(N_TO, "يوسف فتورينو", "وحميد فبولونيا", "man", "يوسف · تورينو · 30.000 أورو", "blue"),
   *PAIR(N_BO, "وحميد فبولونيا", "مثلا، كريم كان كيشد", "elder", "حميد · بولونيا · 22.000 أورو", "green"),
   dict(k="vs", at="مثلا، كريم كان كيشد", until="وشي حاجة مهمة من الأول", box=VSB,
        right=dict(title="دابا", value="0 €", sub="moglie in Marocco", icon="x", color="red"),
        left=dict(title="قبل", value="690 €", sub="58 € al mese", icon="coin-euro", color="gold"), gap=3.0),
   dict(k="vs", at="وشي حاجة مهمة من الأول", until="وعلاش درنا هاد الأمثلة", box=VSB,
        right=dict(title="الأسينيو أونيكو", value="INPS", sub="sotto 21 anni", icon="building-bank", color="grey"),
        left=dict(title="الديتراتسيوني", value="IRPEF", sub="busta paga · 730", icon="receipt-tax", color="green"), gap=3.0),
   dict(k="icons", at="وعلاش درنا هاد الأمثلة", until="ونقولها من الأول", box=ICB, cols=3, items=[
     ["world", "العائلة فالمغرب", "red"], ["school", "الولد الكبير", "blue"], ["home", "الواليدين معاك", "green"]], gap=1.5),
   dict(k="warn", text="غير الضريبة · الأمثلة من الخيال", at="ونقولها من الأول", until="سيفي هاد الفيديو", y=600),
   PPL("سيفي هاد الفيديو", None, ["woman", "worker"], [(0, "سيفي الفيديو", 1.0, "green"), (1, "صيفطو للي العائلة ديالو فالمغرب", 3.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · شكون على حسابك", src=S_REQ, items=[
   dict(k="chapter", num="02", title="شكون على حسابك", at=0.1, until="أول حاجة خاصك تفهمها"),
   dict(k="bars", at="أول حاجة خاصك تفهمها", until="شكون يقدر يكون على حسابك", box=BARB, bars=[
     ["القاعدة العامة", 2840.51, "2.840,51 €", "gold"], ["الولاد تحت 24", 4000, "4.000 €", "green"]]),
   dict(k="hub", at="شكون يقدر يكون على حسابك", until="النوع اللول", box=HUBB, center=["receipt-tax", "على حسابك"],
        items=[["heart", "الزوج", "gold"], ["school", "الولاد 21-29", "blue"], ["home", "الواليدين معاك", "green"], ["x", "الخوت لا", "red"]], gap=1.5),
   PPL("النوع اللول", "النوع التاني", ["man", "hijab"], [(0, "مرتي على حسابي", 1.0, "gold"), (1, "إلى الدخل تحت الحد", 3.5, "green")]),
   dict(k="steps", at="النوع التاني", until="النوع التالت", box=MID, steps=[
     ["تحت 21", "assegno unico"], ["من 21 حتى 29", "950 €"], ["30 وكثر", "solo L. 104"]], gap=4.0, check_after=999),
   dict(k="icons", at="النوع التالت", until="وشكون تحيد من اللائحة", box=ICB, cols=2, items=[
     ["user", "الواليدين", "green"], ["users", "الجدود", "green"]], gap=2.0),
   dict(k="icons", at="وشكون تحيد من اللائحة", until="إذن نشوفو الأمثلة ديالنا", box=ICB, cols=4, items=[
     ["x", "الخو والخت", "red"], ["x", "النسيب", "red"], ["x", "الحمو", "red"], ["x", "الحفاد", "red"]], gap=1.2),
   *PAIR(N_TO, "إذن نشوفو الأمثلة ديالنا", "وإلى كان آدم عندو ستة", "student", "آدم · 23 عام · 2.500 أورو", "green"),
   dict(k="vs", at="وإلى كان آدم عندو ستة", until="حميد فبولونيا: الواليدة", box=VSB,
        right=dict(title="26 عام", value="3.500 €", sub="> 2.840,51 €", icon="x", color="red"),
        left=dict(title="23 عام", value="2.500 €", sub="< 4.000 €", icon="check", color="green"), gap=2.5),
   *PAIR(N_BO, "حميد فبولونيا: الواليدة", "وكريم؟ المرا ديالو", "elder", "الواليدة ساكنة معايا", "green"),
   *PAIR(MAROC_K, "وكريم؟ المرا ديالو", "والسؤال اللي كيطرحو بزاف", "hijab", "الدخل صفر · ولكن فالمغرب", "red"),
   dict(k="big", text="CODICE FISCALE", sub="لكل واحد على حسابك", at="والسؤال اللي كيطرحو بزاف", until="وشي حاجة أخرى مهمة"),
   dict(k="calendar", at="وشي حاجة أخرى مهمة", until="ومثال على الحفاد", box=WIDE, day=31, month=12, sub="الدخل على العام كامل"),
   dict(k="warn", text="فات الحد ولو بشوية = الديتراتسيوني كتطيح كاملة", at="وعلاش هاد الحد مهم بزاف", until="إذن الخلاصة ديال هاد الفصل", y=600),
   dict(k="rows", at="إذن الخلاصة ديال هاد الفصل", until=None, y=250, gap=120, size=44, rows=[
     ("الحد العام", "2.840,51 €", "إذن الخلاصة ديال هاد الفصل"), ("الولاد تحت 24", "4.000 €", "ربعة آلاف للولاد"),
     ("الولاد", "21-29", "الولاد من واحد وعشرين حتى تسعة وعشرين، والواليدين"), ("الواليدين", "معاك", "والواليدين غير إلى ساكنين معاك")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · شحال كتاخد", src=S_CALC, items=[
   dict(k="chapter", num="03", title="شحال كتاخد", at=0.1, until="نبداو بالزوج ولا الزوجة"),
   dict(k="bars", at="نبداو بالزوج ولا الزوجة", until="وكاين زيادة صغيرة", box=BARB, bars=[
     ["10.000 €", 726.67, "726 €", "gold"], ["15.000-40.000 €", 690, "690 €", "green"], ["55.000 €", 431.25, "431 €", "blue"], ["80.000+ €", 0, "0 €", "red"]]),
   dict(k="warn", text="زيادة صغيرة لبعض الدخول المتوسطة", at="وكاين زيادة صغيرة", until="دابا الولاد من واحد", y=600),
   dict(k="steps", at="دابا الولاد من واحد", until="نشوفو يوسف", box=MID, steps=[
     ["950 €", "base"], ["× (95.000 − الدخل)", "reddito"], ["÷ 95.000", "risultato"]], gap=3.0, check_after=999),
   *PAIR(N_TO, "نشوفو يوسف", "وإلى كان عندو جوج ولاد", "man", "650 أورو فالعام · 54 أورو فالشهر", "gold"),
   dict(k="bars", at="وإلى كان عندو جوج ولاد", until="دابا الواليدين الساكنين معاك", box=BARB, bars=[
     ["ولد واحد", 650, "650 €", "gold"], ["جوج: كل واحد", 691, "691 €", "blue"], ["جوج: المجموع", 1382, "1.382 €", "green"]]),
   dict(k="steps", at="دابا الواليدين الساكنين معاك", until="حميد: الدخل ديالو", box=MID, steps=[
     ["750 €", "base"], ["× (80.000 − الدخل)", "reddito"], ["÷ 80.000", "pro quota"]], gap=3.0, check_after=999),
   *PAIR(N_BO, "حميد: الدخل ديالو", "وكريم؟ إلى جات المرا", "elder", "543,75 أورو فالعام", "green"),
   *PAIR(N_BS, "وكريم؟ إلى جات المرا", "فين كيبانو هاد الفلوس", "worker", "690 أورو إلى ساكنة فبريشيا", "gold"),
   dict(k="vs", at="فين كيبانو هاد الفلوس", until="وحاجة مهمة: الديتراتسيوني", box=VSB,
        right=dict(title="فالتصريح", value="730", sub="una volta", icon="file-text", color="blue"),
        left=dict(title="من المعلم", value="كل شهر", sub="busta paga", icon="receipt", color="green"), gap=3.0),
   dict(k="big", text="≤ IRPEF", sub="الديتراتسيوني ما كتفوتش الضريبة", at="وحاجة مهمة: الديتراتسيوني", until="ونجمعو الأرقام"),
   dict(k="bars", at="ونجمعو الأرقام", until="إذن الخلاصة: الزوج", box=BARB, bars=[
     ["يوسف", 650, "650 €", "blue"], ["حميد", 543.75, "543 €", "green"], ["كريم", 690, "690 €", "gold"]]),
   dict(k="rows", at="إذن الخلاصة: الزوج", until=None, y=250, gap=130, size=46, rows=[
     ("الزوج", "800 €", "إذن الخلاصة: الزوج"), ("الولد 21-29", "950 €", "الولد الكبير"), ("الواليد معاك", "750 €", "والواليد الساكن معاك")]),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · العائلة اللي فالمغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="العائلة اللي فالمغرب", at=0.1, until="القاعدة الجديدة دخلات"),
   dict(k="big", text="art. 12 c. 2-bis", sub="TUIR · L. 207/2024 c. 11", at="القاعدة الجديدة دخلات", until="والمعنى ديالها بسيط"),
   dict(k="icons", at="والمعنى ديالها بسيط", until="يعني إلى كنتي مغربي", box=ICB, cols=3, items=[
     ["check", "إيطالي", "green"], ["check", "أوروبي", "green"], ["x", "مغربي", "red"]], gap=2.0),
   MAPF(MED_BS, "يعني إلى كنتي مغربي", "الإينبس دار رسالة"),
   dict(k="calendar", at="الإينبس دار رسالة", until="الحالة اللولة: كريم", box=WIDE, day=26, month=2, sub="INPS · messaggio 698 · 2025"),
   *PAIR(MAROC_K, "الحالة اللولة: كريم", "الحالة التانية: العائلة جات", "worker", "نبدل الورقة دابا", "gold"),
   dict(k="steps", at="الحالة التانية: العائلة جات", until="الحالة التالتة: ولّيتي", box=MID, steps=[
     ["التجمع العائلي", "ricongiungimento"], ["الريزيدينسا فالكوموني", "anagrafe"], ["الحق كيرجع", "detrazione"]], gap=3.0, check_after=999),
   PPL("الحالة التالتة: ولّيتي", "الحالة الرابعة: الولد", ["man", "office"], [(0, "خديت الجنسية", 1.0, "gold"), (1, "سير للكاف بالوراق", 3.5, "green")]),
   dict(k="vs", at="الحالة الرابعة: الولد", until="الحالة الخامسة: المرا", box=VSB,
        right=dict(title="المرا فالمغرب", value="0 €", sub="estero", icon="x", color="red"),
        left=dict(title="الولد فإيطاليا", value="950 €", sub="21-29 anni", icon="school", color="green"), gap=2.5),
   PPL("الحالة الخامسة: المرا", "وعلاش كنهضرو", ["hijab", "office"], [(0, "عندي البيرميسو", 1.0, "blue"), (1, "فين ساكنة فالواقع؟", 3.5, "gold")]),
   dict(k="warn", text="شرح القانون · ماشي رأي", at="وعلاش كنهضرو", until="دابا الوراق المغربية", y=600),
   dict(k="icons", at="دابا الوراق المغربية", until="هاد الوراق خاصهم الأبوستيل", box=ICB, cols=2, items=[
     ["file-text", "عقد الزواج", "gold"], ["file-certificate", "عقود الازدياد", "blue"]], gap=1.8),
   dict(k="cards", at="هاد الوراق خاصهم الأبوستيل", until="ولا تنساش: كل واحد", box=WIDE, cols=2,
        cards=[["certificate", "الأبوستيل", "dal 2016"], ["file-text", "الترجمة", "traduttore giurato"]], gap=2.0),
   dict(k="icons", at="ولا تنساش: كل واحد", until="وإلى بغيتي تجيب المرا", box=ICB, cols=2, items=[
     ["id", "الكود فيسكال", "gold"], ["home", "الريزيدينسا", "green"]], gap=1.5),
   MAPF(MED_TO, "وإلى بغيتي تجيب المرا", "ونصيحة: ما تبنيش"),
   dict(k="big", text="النيتو", sub="حسب الخلصة بلا هاد الفلوس", at="ونصيحة: ما تبنيش", until="إلى عجبك هاد الشرح"),
   dict(k="cta", at="إلى عجبك هاد الشرح", until="إذن الخلاصة ديال المغرب", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
   dict(k="rows", at="إذن الخلاصة ديال المغرب", until=None, y=250, gap=120, size=44, rows=[
     ("العائلة فالمغرب", "0 €", "إذن الخلاصة ديال المغرب"), ("جات وسجلات", "الحق", "العائلة جات وسجلات"),
     ("الوراق", "apostille", "والأبوستيل والترجمة للوراق")]),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات", src=S_STEP, items=[
   dict(k="chapter", num="05", title="الخطوات", at=0.1, until="الخطوة اللولة"),
   dict(k="icons", at="الخطوة اللولة", until="الخطوة التانية", box=ICB, cols=4, items=[
     ["users", "شكون", "gold"], ["id", "الكود فيسكال", "blue"], ["calendar", "العمر", "green"], ["coin-euro", "الدخل", "red"]], gap=1.5),
   PPL("الخطوة التانية", "الخطوة التالتة", ["worker", "office"], [(0, "الورقة ديال الديتراتسيوني", 1.0, "gold"), (1, "كل عام وكل تبديل", 4.0, "green")]),
   dict(k="hub", at="الخطوة التالتة", until="الخطوة الرابعة", box=HUBB, center=["building-factory", "المعلم"],
        items=[["calendar", "كمل 30", "gold"], ["briefcase", "بدا يخدم", "blue"], ["plane", "رجع للمغرب", "red"], ["home", "جات لإيطاليا", "green"]], gap=2.0),
   DOC(3, "الخطوة الرابعة", "الخطوة الخامسة"),
   DOC(4, "الخطوة الخامسة", "الخطوة السادسة"),
   dict(k="vs", at="الخطوة السادسة", until="الخطوة السابعة", box=VSB,
        right=dict(title="نسيتي", value="730", sub="recupero", icon="file-text", color="blue"),
        left=dict(title="ما كتضيعش", value="ترجع", sub="rimborso", icon="cash", color="green"), gap=2.5),
   PPL("الخطوة السابعة", "نشوفو يوسف", ["elder", "office"], [(0, "أنا متقاعد", 1.0, "blue"), (1, "مع الإينبس والباترونا", 3.5, "green")]),
   *PAIR(N_TO, "نشوفو يوسف", "حميد: الواليدة جات", "man", "يناير: الورقة · يونيو: الصيف", "gold"),
   *PAIR(N_BO, "حميد: الواليدة جات", "كريم: كان معمر", "elder", "الكاف + الورقة للمعلم", "green"),
   *PAIR(N_BS, "كريم: كان معمر", "شحال كيخلص؟", "worker", "ورقة جديدة بلا المرا", "red"),
   dict(k="vs", at="شحال كيخلص؟", until="وفين كيبان هادشي", box=VSB,
        right=dict(title="الكاف", value="سول قبل", sub="730", icon="building-store", color="gold"),
        left=dict(title="الورقة للمعلم", value="0 €", sub="gratis", icon="file-text", color="green"), gap=2.5),
   dict(k="big", text="730", sub="التصريح الجاي · المداخيل ديال 2026", at="وفين كيبان هادشي", until="الخطوة التامنة"),
   dict(k="calendar", at="الخطوة التامنة", until="ونصيحة صغيرة", box=WIDE, day=1, month=1, sub="عاود شوف الورقة كل عام"),
   dict(k="icons", at="ونصيحة صغيرة", until="وحاجة أخرى: الكود", box=ICB, cols=2, items=[
     ["file-text", "نسخة", "gold"], ["calendar", "التاريخ", "blue"]], gap=1.5),
   dict(k="big", text="CODICE FISCALE", sub="حرف بحرف · من الكارطا الصحية", at="وحاجة أخرى: الكود", until="إذن الخلاصة: الورقة"),
   dict(k="rows", at="إذن الخلاصة: الورقة", until=None, y=250, gap=120, size=44, rows=[
     ("الورقة للمعلم", "1", "إذن الخلاصة: الورقة"), ("كل عام", "2", "كل عام، علم"),
     ("البوستا باغا", "3", "شوف البوستا باغا، والسبعمية"), ("730", "4", "والسبعمية وتلاتين إلى نسيتي")]),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة اللولة: المرا خدامة"),
   PPL("الحالة اللولة: المرا خدامة", "الحالة التانية: الولد كمل", ["hijab", "man"], [(0, "خدمت جوج شهور", 1.0, "gold"), (1, "الدخل على العام", 3.5, "blue")]),
   dict(k="steps", at="الحالة التانية: الولد كمل", until="الحالة التالتة: الولد كمل", box=MID, steps=[
     ["قبل 21", "assegno unico"], ["عيد الميلاد 21", "comunica"], ["من بعد", "detrazione"]], gap=3.0, check_after=999),
   dict(k="big", text="30", sub="عام · الديتراتسيوني كتوقف · إلا L. 104", at="الحالة التالتة: الولد كمل", until="الحالة الرابعة: الواليدين"),
   dict(k="vs", at="الحالة الرابعة: الواليدين", until="الحالة الخامسة: الواليدين", box=VSB,
        right=dict(title="فيزا سياحية", value="لا", sub="non residenti", icon="plane", color="red"),
        left=dict(title="التجمع العائلي", value="إيه", sub="conviventi", icon="home", color="green"), gap=3.0),
   *PAIR(N_BO, "الحالة الخامسة: الواليدين", "الحالة السادسة", "elder", "ساكنة معايا فبولونيا", "green"),
   dict(k="bars", at="الحالة السادسة", until="الحالة السابعة", box=BARB, bars=[
     ["واحد", 750, "100%", "gold"], ["جوج", 375, "50%", "blue"], ["تلاتة", 250, "33%", "green"]]),
   dict(k="icons", at="الحالة السابعة", until="الحالة التامنة", box=ICB, cols=2, items=[
     ["x", "الخو", "red"], ["x", "الخت", "red"]], gap=1.5),
   PPL("الحالة التامنة", "الحالة التاسعة", ["woman", "man"], [(0, "الولد عندي", 1.0, "gold"), (1, "سول الكاف على التقسيم", 3.5, "blue")]),
   dict(k="warn", text="جوج ديال المعالم = ما تطلبش جوج مرات", at="الحالة التاسعة", until="الحالة العاشرة", y=600),
   dict(k="big", text="80.000 €", sub="من فوق: الزوج والواليدين صفر", at="الحالة العاشرة", until="الحالة الحادية عشر"),
   dict(k="big", text="≤ IRPEF", sub="ما كاينش رجوع فوق الضريبة", at="الحالة الحادية عشر", until="الحالة الثانية عشر"),
   MAPF(MAROC_C, "الحالة الثانية عشر", "نشوفو كريم مرة أخرى"),
   *PAIR(N_BS, "نشوفو كريم مرة أخرى", "ويوسف؟ آدم خدم", "worker", "سبتمبر: الريزيدينسا", "gold"),
   *PAIR(N_TO, "ويوسف؟ آدم خدم", "وحميد؟ الواليدة بغات", "student", "تحت الحد", "green"),
   MAPF(MED_BO, "وحميد؟ الواليدة بغات", "والحالة ديال الولد اللي تزاد"),
   PPL("والحالة ديال الولد اللي تزاد", "وحالة أخيرة كتعاود", ["student", "man"], [(0, "تزاديت فالمغرب", 1.0, "blue"), (1, "ساكن هنا: كيدخل", 3.5, "green")]),
   dict(k="icons", at="وحالة أخيرة كتعاود", until="إذن الخلاصة: الدخل", box=ICB, cols=2, items=[
     ["school", "القراية", "blue"], ["world", "بلاد أخرى", "gold"]], gap=1.5),
   dict(k="rows", at="إذن الخلاصة: الدخل", until=None, y=250, gap=120, size=44, rows=[
     ("الدخل على العام", "1", "إذن الخلاصة: الدخل"), ("الأسينيو أونيكو", "21", "الأسينيو أونيكو حتى"),
     ("الخوت", "0 €", "الخوت ما بقاوش"), ("السياحة", "لا", "والسياحة ماشي")]),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وإلى وقع مشكل", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء وإلى وقع مشكل", at=0.1, until="الخطأ اللول"),
   PPL("الخطأ اللول", "الخطأ التاني", ["worker", "office"], [(0, "الورقة القديمة", 1.0, "gold"), (1, "فيها المرا اللي فالمغرب", 3.5, "red")]),
   dict(k="vs", at="الخطأ التاني", until="الخطأ التالت", box=VSB,
        right=dict(title="تحت 21", value="assegno", sub="INPS", icon="building-bank", color="grey"),
        left=dict(title="21-29", value="detrazione", sub="IRPEF", icon="receipt-tax", color="green"), gap=2.0),
   dict(k="icons", at="الخطأ التالت", until="الخطأ الرابع", box=ICB, cols=3, items=[
     ["x", "الخو", "red"], ["x", "الخت", "red"], ["x", "النسيب", "red"]], gap=1.0),
   dict(k="big", text="2.840,51 €", sub="الحد · علم المعلم", at="الخطأ الرابع", until="الخطأ الخامس"),
   MAPF(MED_TO, "الخطأ الخامس", "الخطأ السادس"),
   dict(k="warn", text="تصريح ماشي صحيح = مشكل كبير", at="الخطأ السادس", until="الخطأ السابع", y=600),
   dict(k="icons", at="الخطأ السابع", until="الخطأ التامن", box=ICB, cols=2, items=[
     ["building-factory", "المعلم 1", "red"], ["building-factory", "المعلم 2", "red"]], gap=1.2),
   DOC(3, "الخطأ التامن", "الخطأ التاسع"),
   dict(k="vs", at="الخطأ التاسع", until="الخطأ العاشر", box=VSB,
        right=dict(title="السمسار", value="كذب", sub="attenzione", icon="cash", color="red"),
        left=dict(title="القانون", value="واضح", sub="art. 12 TUIR", icon="scale", color="green"), gap=2.0),
   dict(k="big", text="CODICE FISCALE", sub="بلا بيه الطلب ما كيمشيش", at="الخطأ العاشر", until="الخطأ الحادي عشر"),
   dict(k="big", text="730", sub="ما تأجلش", at="الخطأ الحادي عشر", until="الخطأ الثاني عشر"),
   dict(k="big", text="30", sub="عام بلا L. 104 · ما بقاش", at="الخطأ الثاني عشر", until="الخطأ التالت عشر"),
   dict(k="big", text="21", sub="عام · علم المعلم بالتاريخ", at="الخطأ التالت عشر", until="ودابا: شنو دير"),
   dict(k="hub", at="ودابا: شنو دير", until="إلى لقيتي فالكونكواليو", box=HUBB, center=["receipt", "الكونكواليو"],
        items=[["user", "الكونسولينطي", "gold"], ["calendar", "على الشهور؟", "blue"], ["building-store", "الكاف", "green"], ["users", "الباترونا", "red"]], gap=2.0),
   dict(k="steps", at="إلى لقيتي فالكونكواليو", until="وإلى المعلم ما حسبش", box=MID, steps=[
     ["الكونسولينطي", "spiegazione"], ["على الشهور؟", "rate"], ["الكاف", "verifica"]], gap=3.0, check_after=999),
   dict(k="vs", at="وإلى المعلم ما حسبش", until="وإلى كنتي ما متأكدش", box=VSB,
        right=dict(title="المعلم نسا", value="730", sub="recupero", icon="file-text", color="blue"),
        left=dict(title="الحق ديالك", value="كيرجع", sub="rimborso", icon="cash", color="green"), gap=2.5),
   PPL("وإلى كنتي ما متأكدش", "نشوفو كريم: فالكونكواليو", ["hijab", "office"], [(0, "جات فوسط العام", 1.0, "gold"), (1, "سول قبل ما تعمر", 3.5, "green")]),
   *PAIR(N_BS, "نشوفو كريم: فالكونكواليو", "ويوسف؟ نسا", "worker", "ناقص من الخلصة", "red"),
   *PAIR(N_TO, "ويوسف؟ نسا", "وحميد؟ الواليدة رجعات", "man", "الفلوس رجعات", "green"),
   *PAIR(N_BO, "وحميد؟ الواليدة رجعات", "إذن الخلاصة: بدل الورقة", "elder", "علم المعلم فالحين", "gold"),
   dict(k="rows", at="إذن الخلاصة: بدل الورقة", until=None, y=250, gap=120, size=44, rows=[
     ("بدل الورقة", "1", "إذن الخلاصة: بدل الورقة"), ("علم بالتبديلات", "2", "علم بالتبديلات"),
     ("غير اللي عندو الحق", "3", "ما تحطش"), ("الكاف قبل", "4", "والكاف قبل")]),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول:"),
   QA("السؤال اللول:", "السؤال التاني:", "hijab", "المرا فالمغرب؟", "لا · 0 أورو", "red"),
   QA("السؤال التاني:", "السؤال التالت:", "man", "الولد 19 عام؟", "الأسينيو أونيكو", "blue"),
   QA("السؤال التالت:", "السؤال الرابع:", "student", "بنتي 25 عام وخدامة؟", "لا · فوق الحد", "red"),
   QA("السؤال الرابع:", "السؤال الخامس:", "worker", "خويا معايا؟", "لا", "red"),
   MAPF(MED_BO, "السؤال الخامس:", "السؤال السادس:"),
   *PAIR(N_BO, "السؤال السادس:", "السؤال السابع:", "elder", "التجمع العائلي: إيه", "green"),
   QA("السؤال السابع:", "السؤال التامن:", "man", "المعلم نسا؟", "730", "blue"),
   QA("السؤال التامن:", "السؤال التاسع:", "worker", "خديتها غلط؟", "الكاف دابا", "gold"),
   QA("السؤال التاسع:", "السؤال العاشر:", "man", "ولّيت إيطالي؟", "الكاف بالوراق", "blue"),
   QA("السؤال العاشر:", "السؤال الحادي عشر:", "woman", "كتزيد فالخلصة؟", "إيه · كل شهر", "green"),
   QA("السؤال الحادي عشر:", "السؤال الثاني عشر:", "hijab", "جات فسبتمبر؟", "بالشهور · الكاف", "gold"),
   QA("السؤال الثاني عشر:", "السؤال التالت عشر:", "worker", "شحال على المرا؟", "690 €", "green"),
   QA("السؤال التالت عشر:", "السؤال الرابع عشر:", "elder", "30 عام ومعاق؟", "إيه · L. 104", "green"),
   QA("السؤال الرابع عشر:", "السؤال الخامس عشر:", "man", "النسيب؟", "لا", "red"),
   QA("السؤال الخامس عشر:", "السؤال السادس عشر:", "elder", "متقاعد؟", "الإينبس + الباترونا", "blue"),
   QA("السؤال السادس عشر:", "السؤال السابع عشر:", "worker", "الورقة كتخلص؟", "لا · 0 أورو", "green"),
   QA("السؤال السابع عشر:", "السؤال التامن عشر:", "man", "ولدي 22 عام؟", "650 €", "gold"),
   QA("السؤال التامن عشر:", "السؤال التاسع عشر:", "worker", "الدخل كبير بزاف؟", "0 €", "red"),
   QA("السؤال التاسع عشر:", "السؤال العشرين:", "student", "بنتي 23 عام وخدامة؟", "إيه · تحت الحد", "green"),
   MAPF(MAROC_C, "السؤال العشرين:", "السؤال الواحد وعشرين:"),
   QA("السؤال الواحد وعشرين:", "وإلى عندك سؤال آخر", "hijab", "البيرميسو وعايشة فالمغرب؟", "الكاف", "gold"),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك فالكومونتير", sub="ونجاوبوك فالفيديو الجاي"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: الحد"),
   dict(k="rows", at="واحد: الحد", until="ستة: العائلة فالمغرب", y=210, gap=110, size=42, rows=[
     ("الحد", "2.840,51 €", "واحد: الحد"),
     ("تحت 21", "assegno", "جوج: الولاد"),
     ("21-29", "950 €", "تلاتة: الولاد"),
     ("الزوج", "800 €", "ربعة: الزوج"),
     ("الواليدين معاك", "750 €", "خمسة: الواليدين"),
   ]),
   dict(k="rows", at="ستة: العائلة فالمغرب", until="ونرجعو للتلاتة ديالنا", y=210, gap=110, size=42, rows=[
     ("العائلة فالمغرب", "0 €", "ستة: العائلة فالمغرب"),
     ("الورقة كل عام", "7", "سبعة: الورقة"),
     ("730", "8", "تمنية: السبعمية"),
     ("الكاف قبل", "9", "تسعة: الكاف"),
   ]),
   dict(k="map", at="ونرجعو للتلاتة ديالنا", until="ونعاودو الأرقام المهمة", box=BIGMAP, **IT_3),
   dict(k="cards", at="ونعاودو الأرقام المهمة", until="وإلى كانت العائلة فالمغرب وبغيتي", box=WIDE, cols=3,
        cards=[["coin-euro", "2.840,51 €", "limite"], ["coin-euro", "4.000 €", "< 24 anni"], ["school", "950 €", "21-29"],
               ["heart", "800 €", "coniuge"], ["home", "750 €", "ascendenti"]], gap=1.6),
   MAPF(MED_BS, "وإلى كانت العائلة فالمغرب وبغيتي", "وكل واحد فيهم كان عندو"),
   dict(k="hub", at="وكل واحد فيهم كان عندو", until="وتفكر: هاد القواعد", box=HUBB, center=["check", "الوصفة"],
        items=[["scale", "القاعدة", "gold"], ["file-text", "الورقة", "blue"], ["receipt", "البوستا باغا", "green"], ["users", "سول قبل", "red"]], gap=1.8),
   dict(k="warn", text="القواعد كتبدل مع كل قانون ميزانية", at="وتفكر: هاد القواعد", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="وقول لينا", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("وقول لينا", "وصيفط هاد الفيديو", ["man", "hijab"], [(0, "العائلة فالمغرب", 1.5, "gold"), (1, "حنا هنا", 3.5, "blue")]),
   dict(k="map", at="وصيفط هاد الفيديو", until="محتوى إخباري", box=BIGMAP, **MED_TO),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة ضريبية", at="محتوى إخباري", until=None, y=600),
 ]),
]

THUMB = dict(
  title=[("العائلة فالمغرب؟", GOLD), "الديتراتسيوني فالبوستا باغا ولات صفر", "وشنو تقدر تاخد فإيطاليا"],
  num="0 €", numsub="على العائلة اللي ساكنة فالخارج · من 2025",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
