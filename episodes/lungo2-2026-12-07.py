import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-07-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-07-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-07-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
# G: tolto dall'audio l'esempio di Youssef al 60% (incoerente con il 75% dei capitoli 02 e 06)
_YS = T["G"][T["G"].find("مثال: يوسف فـميلانو، الفيربالي"):T["G"].find("ومثال آخر: فاطمة")]
assert _YS.startswith("مثال: يوسف") and len(_YS) < 250
T["G"] = T["G"].replace(_YS, "")

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · INPS schede invalidità civile 2026 · Money.it · LentePubblica"
S_REQ = "INPS assegno mensile e pensione di inabilità (2026) · Money.it 1/3/2026 · Disabili.com · Fiscomania (art. 41 TUI) · calcoli nostri"
S_DOC = "INPS scheda domanda invalidità e accertamento sanitario · TiConsiglio 12/1/2026 · Fiscoetasse"
S_MA = "INPS (residenza stabile, permesso ≥ 1 anno) · Fiscomania · Money.it · registro guida genitori 30/11"
S_PASSI = "INPS scheda accertamento · INPS news 25/3/2026 (riforma, 40 province) · Fiscoetasse · TiConsiglio · Fiscomania"
S_CASI = "INPS · Money.it (maggiorazione 768,29 €) · Fiscomania (ricovero) · INPS news 27/5/2026 (over 70) · calcoli nostri"
S_ERR = "INPS scheda accertamento · Fiscoetasse (ATP) · TiConsiglio · registro 21/11 (rinnovo 90 giorni)"
S_QA = "Fonti dei capitoli 02-07 · INPS · Money.it · Fiscomania · TiConsiglio"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_CA = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Torino", "plane"], pins=["Casablanca", "Torino"], labels=False)
MED_NA = dict(view="med", hl=["ITA", "MAR"], route=["Bologna", "Nador", "plane"], pins=["Nador", "Bologna"], labels=False)
MED_BS = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Brescia", "plane"], pins=["Casablanca", "Brescia"], labels=False)
MED_MI = dict(view="med", hl=["ITA", "MAR"], route=["Milano", "Casablanca", "plane"], pins=["Casablanca", "Milano"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_BG = dict(view="north", pins=["Bergamo"], labels=False)
N_5 = dict(view="north", pins=["Torino", "Milano", "Bologna", "Brescia"], labels=False)
IT_RIF = dict(view="italy", pins=["Milano", "Roma", "Palermo"], labels=False)

VER_ROWS = ["DATI ANAGRAFICI", "GIUDIZIO FINALE", "PERCENTUALE", "INDENNITA DI ACCOMPAGNAMENTO", "DATA DI REVISIONE"]
VER_TAGS = ["05 · DATI", "04 · GIUDIZIO", "03 · PERCENTUALE", "02 · ACCOMPAGNAMENTO", "01 · REVISIONE"]
def VER(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="VERBALE INVALIDITA CIVILE", rows=VER_ROWS,
                focus=focus, tag=VER_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · شكون عندو الحق", src=S_HOME, items=[
   dict(k="head", text="الإنفاليديتا تشيفيلي", at=0.2, until="إلى عندك مرض طويل", sub="Invalidità civile 2026"),
   PPL("إلى عندك مرض طويل", "إلى ما زال ما مشترك", ["elder", "man"], [(0, "ما بقيتش نقدر بوحدي", 0.8, "blue"), (1, "عندك حق؟", 4.0, "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو هي الإنفاليديتا", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="hub", at="شنو هي الإنفاليديتا", until="شحال ديال الفلوس", box=HUBB, center=["building-bank", "الإينبس"],
        items=[["stethoscope", "الطبيب", "green"], ["users", "الكوميسيون", "blue"], ["file-text", "الفيربالي", "gold"], ["coin-euro", "الحقوق", "red"]], gap=1.2),
   dict(k="cards", at="شحال ديال الفلوس", until="فالعام، الأسينيو", box=WIDE, cols=3,
        cards=[["wallet", "الأسينيو الجزئي", "340,71 € · 74-99%"], ["coin-euro", "البانسيون الكامل", "340,71 € · 100%"], ["users", "المرافقة", "≈ 550 €"]], gap=6.0),
   dict(k="big", text="4.429 €", sub="فالعام · 13 مرة", at="فالعام، الأسينيو", until="يعني فعشر سنين"),
   dict(k="big", text="44.292 €", sub="فـ10 سنين · الحساب ديالنا", at="يعني فعشر سنين", until="شكون اللي كيطلب"),
   PPL("شكون اللي كيطلب", "وباش يكون الشرح", ["worker", "farmer"], [(0, "الضهر ديالي", 1.0, "red"), (1, "سنين فالفلاحة", 4.0, "gold")]),
   dict(k="map", at="وباش يكون الشرح", until="الحالة الأولى: فاطمة", box=BIGMAP, **N_5),
   *PAIR(N_TO, "الحالة الأولى: فاطمة", "الحالة التانية: حميد", "hijab", "فاطمة · طورينو", "green"),
   *PAIR(N_BO, "الحالة التانية: حميد", "الحالة التالتة: يوسف", "man", "حميد · بولونيا", "blue"),
   *PAIR(N_MI, "الحالة التالتة: يوسف", "الحالة الرابعة: الحاجة", "worker", "يوسف · ميلانو", "gold"),
   *PAIR(MED_BS, "الحالة الرابعة: الحاجة", "والحالة الخامسة: سعيد", "hijab", "زهرة · بريشا", "green"),
   *PAIR(N_BG, "والحالة الخامسة: سعيد", "فهاد الدليل غادي", "student", "سعيد · بيرغامو", "blue"),
   dict(k="steps", at="فهاد الدليل غادي", until="وقبل ما نبداو", box=MID, steps=[
     ["الحق والشروط", "01-02"], ["الوراق والمغرب", "03-04"], ["الخطوات والحالات", "05-06"], ["الأخطاء والأسئلة", "07-08"], ["اللائحة", "09"]], gap=2.0, check_after=999),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة طبية ولا قانونية", at="وقبل ما نبداو", until="التانية: سيفي", y=600),
   PPL("التانية: سيفي", None, ["girl", "hijab"], [(0, "سيفي الفيديو", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط بالتفصيل", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط بالتفصيل", at=0.1, until="الشرط الأول: النسبة"),
   dict(k="bars", at="الشرط الأول: النسبة", until="ومثال: إلى الكوميسيون", box=BARB,
        bars=[["جزئي · أسينيو", 74, "74-99%", "gold"], ["كامل · بانسيون", 100, "100%", "green"]]),
   PPL("ومثال: إلى الكوميسيون", "الشرط التاني: العمر", ["man", "doctor"], [(0, "سبعين فالمية؟", 0.8, "blue"), (1, "ما كاينش أسينيو", 3.0, "red")]),
   dict(k="vs", at="الشرط التاني: العمر", until="وعلاش العمر مهم", box=VSB,
        right=dict(title="الأسينيو والبانسيون", value="18 - 67", sub="عام", icon="calendar", color="gold"),
        left=dict(title="المرافقة", value="بلا عمر", sub="accompagnamento", icon="users", color="green"), gap=4.0),
   PPL("وعلاش العمر مهم", "الشرط التالت: الدخل", ["elder", "student"], [(0, "عندي ستين عام", 0.8, "blue"), (1, "عندي تمنطاش", 5.0, "green")]),
   dict(k="bars", at="الشرط التالت: الدخل", until="الشرط الرابع: البيرميسو", box=BARB,
        bars=[["العتبة · جزئي", 5852.21, "5.852,21 €", "gold"], ["العتبة · كامل", 20029.55, "20.029,55 €", "green"], ["المرافقة", 0, "بلا عتبة", "blue"]]),
   dict(k="cards", at="الشرط الرابع: البيرميسو", until="الشرط الخامس: السكنة", box=WIDE, cols=3,
        cards=[["briefcase", "بيرميسو الخدمة", "≥ 1 anno"], ["users", "بيرميسو العائلة", "≥ 1 anno"], ["certificate", "الكارطا", "ماشي ضروري"]], gap=3.0),
   dict(k="map", at="الشرط الخامس: السكنة", until="والشرط السادس", box=BIGMAP, **MED_CA),
   PPL("والشرط السادس", "نشوفو الأمثلة", ["worker", "office"], [(0, "خدمة صغيرة؟", 0.8, "blue"), (1, "سول الباترونا", 4.0, "gold")]),
   *PAIR(N_TO, "نشوفو الأمثلة", "يوسف فـميلانو: عندو", "hijab", "340,71 أورو", "green"),
   dict(k="vs", at="يوسف فـميلانو: عندو", until="وحميد فـبولونيا", box=VSB,
        right=dict(title="العتبة", value="5.852 €", sub="فالعام", icon="scale", color="gold"),
        left=dict(title="يوسف", value="7.000 €", sub="ما كاينش أسينيو", icon="x", color="red"), gap=3.0),
   *PAIR(N_BO, "وحميد فـبولونيا", "إذن هادو هوما الشروط", "man", "البانسيون + الخلصة", "green"),
   dict(k="hub", at="إذن هادو هوما الشروط", until=None, box=HUBB, center=["clipboard-check", "الشروط"],
        items=[["percentage", "النسبة", "red"], ["calendar", "العمر", "green"], ["wallet", "الدخل", "gold"], ["certificate", "البيرميسو", "blue"], ["home", "السكنة", "green"]], gap=0.5),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق والشهادة الطبية", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق والشهادة", at=0.1, until="كلشي كيبدا بورقة"),
   dict(k="head", text="الشهادة الطبية الأولى", at="كلشي كيبدا بورقة", until="من بعد كيعطيك وصل", sub="Certificato medico introduttivo"),
   PPL("من بعد كيعطيك وصل", "شحال كتبقى صالحة", ["doctor", "hijab"], [(0, "ها الرقم", 0.8, "green"), (1, "نحضيه", 3.5, "gold")]),
   dict(k="big", text="90", sub="يوم · الشهادة صالحة", at="شحال كتبقى صالحة", until="مثال ديالنا"),
   dict(k="calendar", at="مثال ديالنا", until="وشنو خاصك تجيب", box=WIDE, day=10, month=3, sub="شهادة 10 دجنبر · صالحة حتى"),
   dict(k="icons", at="وشنو خاصك تجيب", until="وإلى عندك شي ورقة", box=ICB, cols=4,
        items=[["building-hospital", "السبيطار", "blue"], ["file-text", "الأناليز", "gold"], ["camera", "الراديوات", "green"], ["pill", "الدوا", "red"]], gap=1.5),
   PPL("وإلى عندك شي ورقة", "وتذكر: الكوميسيون", ["worker", "doctor"], [(0, "جيت على الإنفاليديتا", 1.0, "blue")]),
   dict(k="warn", text="الورقة اللي ما جبتيهاش بحال إلى ما كايناش", at="وتذكر: الكوميسيون", until="والوراق الإدارية", y=600),
   dict(k="cards", at="والوراق الإدارية", until="ودابا نقراو الورقة", box=WIDE, cols=4,
        cards=[["e-passport", "الهوية", "passaporto"], ["id", "الكودتشي", "codice fiscale"], ["certificate", "البيرميسو", "permesso"], ["receipt", "الوصل", "n. certificato"]], gap=2.0),
   dict(k="head", text="كيفاش تقرا الفيربالي", at="ودابا نقراو الورقة", until="الجزء الأول", sub="Verbale di accertamento"),
   VER(0, "الجزء الأول", "الجزء التاني"),
   VER(1, "الجزء التاني", "الجزء التالت"),
   VER(2, "الجزء التالت", "الجزء الرابع"),
   VER(3, "الجزء الرابع", "والجزء الخامس"),
   VER(4, "والجزء الخامس", "الفيربالي كيجي بجوج"),
   dict(k="vs", at="الفيربالي كيجي بجوج", until="ونصيحة عملية", box=VSB,
        right=dict(title="النسخة الكاملة", value="ليك", sub="فيها المرض", icon="file-text", color="gold"),
        left=dict(title="الحكم النهائي", value="للخدمة", sub="بلا مرض", icon="briefcase", color="green"), gap=3.0),
   dict(k="icons", at="ونصيحة عملية", until="وإلى ما كتعرفش تقرا", box=ICB, cols=3,
        items=[["clipboard-check", "ملف بالترتيب", "blue"], ["camera", "صور كلشي", "gold"], ["users", "نسخة للعائلة", "green"]], gap=2.0),
   PPL("وإلى ما كتعرفش تقرا", None, ["hijab", "office"], [(0, "عاوني نقرا", 0.8, "gold"), (1, "مرحبا", 3.0, "green")]),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · المغرب والسفر", src=S_MA, items=[
   dict(k="chapter", num="04", title="المغرب والسفر", at=0.1, until="الحاجة الأولى"),
   *PAIR(MED_CA, "الحاجة الأولى", "ومن الأحسن تكون", "man", "ملف من الدار البيضاء", "gold"),
   dict(k="vs", at="ومن الأحسن تكون", until="وحتى إلى كانت عندك شهادة", box=VSB,
        right=dict(title="ملف قديم", value="كيعاون", sub="مترجم", icon="file-text", color="gold"),
        left=dict(title="فحوصات جداد", value="ضروري", sub="فإيطاليا", icon="stethoscope", color="green"), gap=3.0),
   dict(k="warn", text="الشهادة المغربية ما كتعوضش الفيربالي", at="وحتى إلى كانت عندك شهادة", until="الحاجة التانية", y=600),
   dict(k="map", at="الحاجة التانية", until="الحاجة التالتة", box=BIGMAP, **MED_MI),
   dict(k="vs", at="الحاجة التالتة", until="ومثال: حميد كيمشي", box=VSB,
        right=dict(title="عطلة ديال أسابيع", value="عادي", sub="", icon="plane", color="green"),
        left=dict(title="شهور برا", value="سول قبل", sub="INPS · patronato", icon="alert-triangle", color="red"), gap=3.0),
   *PAIR(MED_NA, "ومثال: حميد كيمشي", "الحاجة الرابعة", "man", "3 سيمانات فالصيف", "green"),
   *PAIR(MED_BS, "الحاجة الرابعة", "واش عندها الحق", "hijab", "جيت عند ولدي", "blue"),
   dict(k="hub", at="واش عندها الحق", until="تقريبا خمس مية", box=HUBB, center=["users", "المرافقة"],
        items=[["home", "ساكنة فإيطاليا", "green"], ["certificate", "بيرميسو عام وكتر", "blue"], ["stethoscope", "الكوميسيون", "gold"], ["calendar", "بلا عمر", "red"]], gap=1.2),
   dict(k="bars", at="تقريبا خمس مية", until="ولكن رد البال", box=BARB,
        bars=[["فالشهر", 550, "≈ 550 €", "blue"], ["فالعام · 12", 6600, "≈ 6.600 €", "green"]]),
   dict(k="vs", at="ولكن رد البال", until="الحاجة الخامسة", box=VSB,
        right=dict(title="بيرميسو", value="عندها الحق", sub="", icon="certificate", color="green"),
        left=dict(title="فيزا الزيارة", value="لا", sub="90 يوم", icon="x", color="red"), gap=3.0),
   PPL("الحاجة الخامسة", "الحاجة السادسة", ["elder", "doctor"], [(1, "طبيب العائلة", 1.0, "green")]),
   dict(k="cards", at="الحاجة السادسة", until="وخلاصة هاد الفصل", box=WIDE, cols=2,
        cards=[["home-dollar", "الكرا فالمغرب", "reddito"], ["wallet", "بانسيون مغربية", "reddito"]], gap=3.0),
   dict(k="steps", at="وخلاصة هاد الفصل", until="إلى عجبك هاد الشرح", box=MID, steps=[
     ["ترجم إلى طلبوها", "1"], ["السكنة فإيطاليا", "2"], ["السفر الطويل: سول", "3"], ["الواليدين بالبيرميسو", "4"], ["صرح بالدخل", "5"]], gap=2.5, check_after=999),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والوقت والفلوس", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والوقت", at=0.1, until="الخطوة الأولى"),
   PPL("الخطوة الأولى", "الخطوة التانية", ["doctor", "man"], [(0, "صيفطت الشهادة", 1.0, "green")]),
   dict(k="vs", at="الخطوة التانية", until="شكون هاد البروفينشات", box=VSB,
        right=dict(title="الطريقة القديمة", value="الطلب فـ90 يوم", sub="SPID · CIE · patronato", icon="world", color="gold"),
        left=dict(title="الطريقة الجديدة", value="الشهادة = الطلب", sub="province della riforma", icon="file-certificate", color="green"), gap=5.0),
   dict(k="map", at="شكون هاد البروفينشات", until="والإصلاح غادي يتعمم", box=BIGMAP, **IT_RIF),
   dict(k="big", text="60", sub="بروفينشا فالإصلاح · من مارس", at="والإصلاح غادي يتعمم", until="الخطوة التالتة"),
   dict(k="icons", at="الخطوة التالتة", until="الخطوة الرابعة", box=ICB, cols=3,
        items=[["mail", "البرية", "blue"], ["phone", "رسالة فالتطبيق", "gold"], ["clock", "النهار والساعة", "green"]], gap=1.8),
   dict(k="cards", at="الخطوة الرابعة", until="الخطوة الخامسة", box=WIDE, cols=3,
        cards=[["id", "الهوية", "documento"], ["certificate", "الشهادة", "originale"], ["home", "فيزيطا فالدار", "visita domiciliare"]], gap=3.0),
   dict(k="big", text="الفيربالي", sub="فالحساب ديالك · MyINPS", at="الخطوة الخامسة", until="الخطوة السادسة"),
   PPL("الخطوة السادسة", "الخطوة السابعة", ["hijab", "office"], [(1, "الإيبان باسمك", 1.0, "gold")]),
   dict(k="calendar", at="الخطوة السابعة", until="والوقت؟", box=WIDE, day=1, month=1, sub="طلبتي فدجنبر · الحق من يناير"),
   dict(k="warn", text="الملف كياخد شهور · ابدا بكري", at="والوقت؟", until="وشنو كتدير فالأيام", y=600),
   dict(k="icons", at="وشنو كتدير فالأيام", until="وأي واحد طلب منك", box=ICB, cols=3,
        items=[["mailbox", "البريد", "blue"], ["world", "السيت", "gold"], ["phone", "التيليفون", "green"]], gap=1.8),
   PPL("وأي واحد طلب منك", "مثال كامل مع فاطمة", ["office", "man"], [(0, "خلص ونزربك", 0.8, "red"), (1, "لا", 3.5, "green")]),
   *PAIR(MED_CA, "مثال كامل مع فاطمة", "والفيربالي جا بتمانين", "hijab", "ملف من الدار البيضاء", "gold"),
   *PAIR(N_TO, "والفيربالي جا بتمانين", "ونعاودو الخطوات", "hijab", "80% · 340,71 أورو", "green"),
   dict(k="steps", at="ونعاودو الخطوات", until=None, box=MID, steps=[
     ["الطبيب", "1"], ["الطلب", "2"], ["الاستدعاء", "3"], ["الفيزيطا", "4"], ["الفيربالي", "5"], ["الإيبان", "6"], ["الفلوس", "7"]], gap=1.2, check_after=999),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="الحالة الأولى: حميد"),
   *PAIR(N_BO, "الحالة الأولى: حميد", "ولكن رد البال للحيط", "man", "15.000 أورو · خدام", "green"),
   dict(k="bars", at="ولكن رد البال للحيط", until="الحالة التانية: سعيد", box=BARB,
        bars=[["حميد · 15.000", 15000, "+ 4.429 €", "green"], ["العتبة", 20029.55, "20.029,55 €", "gold"], ["حميد · 20.100", 20100, "0 €", "red"]]),
   *PAIR(N_BG, "الحالة التانية: سعيد", "هادي كتسمى الماجوراتسيوني", "student", "عجز كامل · بلا دخل", "blue"),
   dict(k="bars", at="هادي كتسمى الماجوراتسيوني", until="الحالة التالتة: يوسف", box=BARB,
        bars=[["البانسيون", 340.71, "340,71 €", "blue"], ["مع الزيادة", 768.29, "768,29 €", "green"]]),
   *PAIR(N_MI, "الحالة التالتة: يوسف", "الحالة الرابعة: الحاجة", "worker", "حقوق بلا فلوس", "gold"),
   dict(k="vs", at="الحالة الرابعة: الحاجة", until="الحالة الخامسة", box=VSB,
        right=dict(title="فالدار", value="المرافقة", sub="كتخلص", icon="home", color="green"),
        left=dict(title="سبيطار عمومي مدة طويلة", value="تقدر تتوقف", sub="علم الإينبس", icon="building-hospital", color="red"), gap=4.0),
   dict(k="steps", at="الحالة الخامسة", until="الحالة السادسة", box=MID, steps=[
     ["الأسينيو حتى 67", "1"], ["الأسينيو سوسيالي البديل", "2"], ["المرافقة كتبقى", "3"]], gap=3.0, check_after=999),
   dict(k="cards", at="الحالة السادسة", until="الحالة السابعة", box=WIDE, cols=2,
        cards=[["certificate", "الإنفاليديتا", "invalidità civile"], ["scale", "القانون 104", "legge 104"]], gap=3.0),
   PPL("الحالة السابعة", "الحالة التامنة", ["elder", "doctor"], [(0, "عندي 75 عام", 0.8, "blue"), (1, "أسئلة زايدة", 3.5, "gold")]),
   PPL("الحالة التامنة", "والحالة التاسعة", ["girl", "child"], [(0, "تعويض آخر", 1.0, "green")]),
   dict(k="icons", at="والحالة التاسعة", until="إذن كل حالة", box=ICB, cols=2,
        items=[["briefcase", "العجز من الخدمة", "gold"], ["calculator", "أشمن وحدة أحسن؟", "blue"]], gap=2.5),
   dict(k="hub", at="إذن كل حالة", until=None, box=HUBB, center=["calculator", "الدخل"],
        items=[["briefcase", "حميد", "green"], ["user", "سعيد", "blue"], ["wallet", "يوسف", "gold"], ["users", "زهرة", "red"]], gap=0.6),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو تدير", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء", at=0.1, until="الخطأ الأول"),
   dict(k="big", text="90", sub="يوم · ما تخليش الشهادة تموت", at="الخطأ الأول", until="الخطأ التاني"),
   dict(k="icons", at="الخطأ التاني", until="الخطأ التالت", box=ICB, cols=3,
        items=[["file-text", "التقارير", "blue"], ["chart-bar", "الأناليز", "gold"], ["pill", "لائحة الدوا", "green"]], gap=1.5),
   PPL("الخطأ التالت", "الخطأ الرابع", ["worker", "doctor"], [(0, "لاباس، الحمد لله", 0.8, "red"), (1, "قول الحقيقة", 4.0, "green")]),
   dict(k="icons", at="الخطأ الرابع", until="الخطأ الخامس", box=ICB, cols=2,
        items=[["x", "بيرميسو سالا", "red"], ["receipt", "الوصل ديال البوسطة", "green"]], gap=2.5),
   PPL("الخطأ الخامس", "الخطأ السادس", ["man", "hijab"], [(0, "الكونطو ديال ولدي", 0.8, "red"), (1, "خاصو باسمك", 3.0, "green")]),
   dict(k="calendar", at="الخطأ السادس", until="الخطأ السابع", box=WIDE, day=15, month=6, sub="تاريخ المراجعة · مثال"),
   dict(k="map", at="الخطأ السابع", until="الخطأ التامن", box=BIGMAP, **MED_NA),
   dict(k="warn", text="السكنة المستقرة فإيطاليا شرط", at="الخطأ التامن", until="الخطأ التاسع", y=600),
   PPL("الخطأ التاسع", "الخطأ العاشر", ["office", "man"], [(0, "نبيع ليك نسبة", 0.8, "red"), (1, "لا", 3.0, "green")]),
   dict(k="cards", at="الخطأ العاشر", until="الخطأ الحداش", box=WIDE, cols=2,
        cards=[["certificate", "الإنفاليديتا", "invalidità"], ["scale", "القانون 104", "legge 104"]], gap=2.0),
   dict(k="icons", at="الخطأ الحداش", until="الخطأ الطناش", box=ICB, cols=2,
        items=[["mailbox", "البوسطة", "blue"], ["phone", "التطبيق", "gold"]], gap=2.0),
   dict(k="warn", text="زيادة صغيرة فوق العتبة = بلا بانسيون", at="الخطأ الطناش", until="الخطأ التلطاش", y=600),
   PPL("الخطأ التلطاش", "الخطأ الربعطاش", ["elder", "girl"], [(1, "نجي معاك", 1.0, "green")]),
   dict(k="icons", at="الخطأ الربعطاش", until="ودابا، شنو تدير", box=ICB, cols=2,
        items=[["pill", "الدوا من المغرب", "gold"], ["clipboard-check", "اللائحة", "green"]], gap=2.0),
   dict(k="steps", at="ودابا، شنو تدير", until="ومثال آخر: فاطمة", box=MID, steps=[
     ["ما تسكتش", "1"], ["الباترونا ولا محامي بالزربة", "2"], ["شهادة جديدة إلى تزادت", "3"], ["شوف الإيبان والدخل", "4"]], gap=7.0, check_after=999),
   *PAIR(N_TO, "ومثال آخر: فاطمة", "وتذكر: هاد الفلوس", "hijab", "نسيت التاريخ", "red"),
   dict(k="big", text="حق ديالك", sub="ماشي صدقة · ماشي عيب", at="وتذكر: هاد الفلوس", until=None),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من نادية"),
   PPL("السؤال الأول، من نادية", "السؤال التاني، من رشيد", ["hijab", "clerk"], [(0, "بيرميسو العائلة؟", 1.0, "blue"), (1, "إيه، عام ولا كتر", 5.0, "green")]),
   PPL("السؤال التاني، من رشيد", "السؤال التالت، من خديجة", ["worker", "office"], [(0, "سبعين فالمية؟", 1.0, "blue"), (1, "حقوق أخرى", 5.0, "gold")]),
   dict(k="vs", at="السؤال التالت، من خديجة", until="السؤال الرابع، من عبد الله", box=VSB,
        right=dict(title="الأسينيو والبانسيون", value="الدخل ديالك", sub="", icon="user", color="green"),
        left=dict(title="الزيادة", value="+ الراجل", sub="maggiorazione", icon="users", color="gold"), gap=4.0),
   PPL("السؤال الرابع، من عبد الله", "السؤال الخامس، من سعاد", ["man", "elder"], [(0, "الواليد كبير؟", 1.0, "blue"), (1, "بلا عمر", 5.0, "green")]),
   dict(k="map", at="السؤال الخامس، من سعاد", until="السؤال السادس، من كريم", box=BIGMAP, **MED_CA),
   dict(k="calendar", at="السؤال السادس، من كريم", until="السؤال السابع، من إكرام", box=WIDE, day=1, month=1, sub="من الشهر اللي من بعد الطلب"),
   PPL("السؤال السابع، من إكرام", "السؤال التامن، من حسن", ["hijab", "doctor"], [(0, "ما بغاش", 1.0, "red"), (1, "طبيب معتمد", 5.0, "gold")]),
   dict(k="vs", at="السؤال التامن، من حسن", until="السؤال التاسع، من زينب", box=VSB,
        right=dict(title="عجز كامل", value="إيه", sub="< 20.029,55 €", icon="briefcase", color="green"),
        left=dict(title="عجز جزئي", value="سول", sub="patronato", icon="alert-triangle", color="gold"), gap=4.0),
   dict(k="bars", at="السؤال التاسع، من زينب", until="السؤال العاشر، من مصطفى", box=BARB,
        bars=[["زينب", 6000, "6.000 €", "red"], ["العتبة", 5852.21, "5.852,21 €", "gold"]]),
   PPL("السؤال العاشر، من مصطفى", "السؤال الحداش، من لبنى", ["elder", "office"], [(0, "سبعة وستين عام", 1.0, "blue"), (1, "المرافقة ممكنة", 5.0, "green")]),
   PPL("السؤال الحداش، من لبنى", "السؤال الطناش، من عمر", ["hijab", "office"], [(0, "عطاوني أقل", 1.0, "red"), (1, "بالزربة", 4.0, "gold")]),
   dict(k="cards", at="السؤال الطناش، من عمر", until="السؤال التلطاش، من فوزية", box=WIDE, cols=2,
        cards=[["users", "الباترونا", "patronato"], ["world", "السبيد", "SPID"]], gap=2.5),
   *PAIR(MED_BS, "السؤال التلطاش، من فوزية", "السؤال الربعطاش، من إدريس", "hijab", "فيزا الزيارة؟ لا", "red"),
   PPL("السؤال الربعطاش، من إدريس", "وإلى عندك سؤال آخر", ["man", "clerk"], [(0, "الضريبة؟", 1.0, "blue"), (1, "سول الكاف", 4.0, "gold")]),
   PPL("وإلى عندك سؤال آخر", None, ["man", "hijab"], [(0, "كتب فالكومونتير", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: شوف النسبة"),
   dict(k="rows", at="واحد: شوف النسبة", until="ستة: الشهادة عند", y=210, gap=110, size=42, rows=[
     ("النسبة", "1", "واحد: شوف النسبة"),
     ("العمر", "2", "جوج: شوف العمر"),
     ("الدخل ديال العام", "3", "تلاتة: حسب الدخل"),
     ("البيرميسو عام ولا كتر", "4", "ربعة: تأكد"),
     ("الوراق الطبية", "5", "خمسة: جمع"),
   ]),
   dict(k="rows", at="ستة: الشهادة عند", until="وزيد نقطة", y=210, gap=110, size=42, rows=[
     ("الشهادة والرقم", "6", "ستة: الشهادة عند"),
     ("الطلب فـ90 يوم", "7", "سبعة: الطلب"),
     ("الفيزيطا والحقيقة", "8", "تمنية: الفيزيطا"),
     ("الإيبان باسمك", "9", "تسعة: الإيبان"),
     ("المراجعة والسفر", "10", "وعشرة: تاريخ"),
   ]),
   PPL("وزيد نقطة", "ونعاودو الحالات", ["man", "elder"], [(0, "كنعاون الواليد", 1.0, "green")]),
   dict(k="map", at="ونعاودو الحالات", until="فاطمة فـطورينو: تمانين", box=BIGMAP, **N_5),
   *PAIR(N_TO, "فاطمة فـطورينو: تمانين", "حميد فـبولونيا: عجز", "hijab", "340,71 أورو", "green"),
   *PAIR(N_BO, "حميد فـبولونيا: عجز", "يوسف فـميلانو: الدخل", "man", "رد البال للعتبة", "gold"),
   *PAIR(N_MI, "يوسف فـميلانو: الدخل", "الحاجة زهرة فـبريشا: الأكومبانيامينطو", "worker", "حقوق بلا فلوس", "blue"),
   *PAIR(N_BS, "الحاجة زهرة فـبريشا: الأكومبانيامينطو", "وسعيد فـبيرغامو", "hijab", "المرافقة", "green"),
   *PAIR(N_BG, "وسعيد فـبيرغامو", "والأرقام المهمة", "student", "768,29 أورو", "gold"),
   dict(k="cards", at="والأرقام المهمة", until="وتلاتة ديال النصائح", box=WIDE, cols=4,
        cards=[["wallet", "فالشهر", "340,71 €"], ["scale", "جزئي", "5.852,21 €"], ["scale", "كامل", "20.029,55 €"], ["users", "المرافقة", "≈ 550 €"]], gap=2.0),
   dict(k="steps", at="وتلاتة ديال النصائح", until="والخلاصة فجملة", box=MID, steps=[
     ["ابدا بكري", "1"], ["الباترونا صاحبك", "2"], ["ما تحشمش", "3"]], gap=5.0, check_after=999),
   dict(k="hub", at="والخلاصة فجملة", until="وإلى عندك شي واحد كبير", box=HUBB, center=["file-certificate", "الملف"],
        items=[["stethoscope", "الشهادة", "green"], ["world", "الطلب", "blue"], ["users", "الفيزيطا", "gold"], ["file-text", "الفيربالي", "red"], ["coin-euro", "الفلوس", "green"]], gap=0.5),
   dict(k="map", at="وإلى عندك شي واحد كبير", until="وتذكر بلي الأرقام", box=BIGMAP, **MED_BS),
   dict(k="warn", text="الأرقام كتبدل كل عام · شوف الجديد", at="وتذكر بلي الأرقام", until="وإلى بقا عندك شك", y=600),
   dict(k="text", text="الفصول مكتوبين فالوصف", at="وإلى بقا عندك شك", until="ونتا، واش عندك"),
   PPL("ونتا، واش عندك", "سيفي هاد الفيديو", ["man", "hijab"], [(0, "إيه", 2.0, "green"), (1, "لا", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وابوني فالقناة", ["girl", "hijab"], [(0, "صيفطو للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وابوني فالقناة", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("الإنفاليديتا تشيفيلي", (236, 196, 96)), "الشروط والوراق والمغرب", "حتى للي عندو البيرميسو"],
  num="340 €", numsub="فالشهر · 13 مرة",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
