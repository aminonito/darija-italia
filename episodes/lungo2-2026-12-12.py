import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-12-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-12-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-12-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
_cut("A", " يلاه نبداو.")  # non detto dal TTS
# tolti dall'audio: dati con una sola fonte
_cut("B", " والكارطا الوطنية المغربية ماشي وثيقة ديال السفر الدولي، داكشي علاش ما تعولش عليها بوحدها.")
_cut("E", " التصريح كيبقى صالح ستة ديال الشهور،")
_cut("H", " والكارطا الوطنية ماشي وثيقة ديال السفر الدولي، إذن خود الباسبور ديما.")

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · Money.it · PortaleMigranti 30/1/2026 · Douane ADII circ. 6659/311"
S_REQ = "Money.it + PortaleMigranti 30/1/2026 (ricevuta) · Esteri.it 16/6/2026 (carta cartacea) · EU Home Affairs + Euronews (EES) · D.Lgs. 83/2026"
S_IT = "Poste Italiane (ricevuta, credenziali) · Esteri.it FAQ + Money.it 11/5/2025 (minori) · Arletti Partners (CIE stranieri)"
S_MA = "Douane ADII circ. 6659/311 · Le360 · Bladi 5/5/2026 (180 giorni, multe) · Yabiladi 20/6/2024 + LesMRE 2026 (carta verde)"
S_PASSI = "Your Europe + Commissione UE (10.000 €, 430/300 €, carne e latte) · Bladi 14/6/2025 + LesMRE 2026 (100.000 DH) · calcoli nostri"
S_CASI = "Ambasciata d'Italia a Tunisi + Consolato a Mosca (visto di reingresso, 60 giorni) · PortaleMigranti · Cittadinanzattiva ER"
S_ERR = "Your Europe · ADII circ. 6659/311 · Money.it · QuiFinanza + Altroconsumo (franchigia non frazionabile)"
S_QA = "Fonti dei capitoli 02-07 · Your Europe · ADII · PortaleMigranti"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_TC = dict(view="med", hl=["ITA", "MAR"], route=["Torino", "Casablanca", "plane"], pins=["Torino", "Casablanca"], labels=False)
MED_GT = dict(view="med", hl=["ITA", "MAR"], route=["Genova", "Tanger", "ship"], pins=["Genova", "Tanger"], labels=False)
MED_BC = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Bologna", "plane"], pins=["Casablanca", "Bologna"], labels=False)
MED_BG = dict(view="med", hl=["ITA", "MAR"], route=["Bergamo", "Casablanca", "plane"], pins=["Bergamo", "Casablanca"], labels=False)
MED = dict(view="med", hl=["ITA", "MAR"], pins=["Milano", "Casablanca"], labels=False)
MAROC = dict(view="maroc", hl=["MAR"], pins=["Tanger"], labels=False)
MAROC_RC = dict(view="maroc", hl=["MAR"], pins=["Rabat"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_GE = dict(view="north", pins=["Genova"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_BG = dict(view="north", pins=["Bergamo"], labels=False)
IT_4 = dict(view="italy", pins=["Torino", "Genova", "Bologna"], labels=False)

RIC_ROWS = ["NOME E COGNOME", "DATA DI ACCETTAZIONE", "NUMERO ASSICURATA", "USER ID · PASSWORD"]
RIC_TAGS = ["04 · NOME", "03 · DATA", "02 · NUMERO", "01 · ACCESSO"]
def RIC(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="RICEVUTA · PERMESSO DI SOGGIORNO", rows=RIC_ROWS,
                focus=focus, tag=RIC_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · مسافر للمغرب فالعطلة", src=S_HOME, items=[
   PPL(0.2, "اليوم عندنا دليل", ["man", "hijab"], [(0, "غادي نمشي للمغرب", 1.0, "blue"), (1, "شنو خاصنا؟", 4.0, "gold")]),
   dict(k="head", text="السفر للمغرب فالعطلة", at="اليوم عندنا دليل", until="إلى ما زال ما مشترك", sub="documenti · auto · dogana"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="وفهاد الأيام بالضبط", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="map", at="وفهاد الأيام بالضبط", until="علاش هاد الموضوع", box=BIGMAP, **MED),
   dict(k="hub", at="علاش هاد الموضوع", until="هادشي كامل يقدر", box=HUBB, center=["luggage", "السفر"],
        items=[["id", "البيرميسو", "gold"], ["plane", "السطوب", "red"], ["car", "الطوموبيل", "blue"], ["cash", "الكاش", "green"]], gap=2.2),
   dict(k="steps", at="غادي نمشيو بالترتيب", until="والفصل الرابع خاص", box=MID, steps=[
     ["الشروط", "02"], ["الوراق", "03"], ["المغرب", "04"], ["الخطوات", "05"], ["الحالات", "06"], ["الأخطاء", "07"]], gap=3.0, check_after=999),
   dict(k="map", at="والفصل الرابع خاص", until="وغادي نحسبو مع أربعة", box=BIGMAP, **MAROC),
   dict(k="map", at="وغادي نحسبو مع أربعة", until="الحالة الأولى: يوسف", box=BIGMAP, **IT_4),
   *PAIR(MED_TC, "الحالة الأولى: يوسف", "الحالة التانية: حميد", "man", "يوسف · طورينو", "blue"),
   *PAIR(MED_GT, "الحالة التانية: حميد", "الحالة التالتة: فاطمة", "worker", "حميد · الباطو", "gold"),
   *PAIR(MED_BC, "الحالة التالتة: فاطمة", "والحالة الرابعة: كريم", "hijab", "فاطمة · الهدايا", "green"),
   *PAIR(MED_BG, "والحالة الرابعة: كريم", "وشي حاجة مهمة من الأول", "man", "كريم · الكاش", "red"),
   dict(k="cards", at="وشي حاجة مهمة من الأول", until="وقبل ما نبداو", box=WIDE, cols=3,
        cards=[["building-bank", "الكستورا", "Questura"], ["world", "القنصلية", "consolato"], ["plane", "الشركة", "compagnia"]], gap=2.5),
   PPL("وقبل ما نبداو", None, ["girl", "man"], [(0, "سيفي الفيديو", 3.0, "green"), (1, "صيفطو للعائلة", 6.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط: الباسبور والبيرميسو", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط بالتفصيل", at=0.1, until="نبداو بالباسبور"),
   dict(k="vs", at="نبداو بالباسبور", until="وشوف التاريخ ديال الباسبور", box=VSB,
        right=dict(title="الكارطا ديال التعريف", value="لا", sub="ما صالحاش للسفر برا", icon="x", color="red"),
        left=dict(title="الباسبور + البيرميسو", value="إيه", sub="هادو اللي خاصك", icon="e-passport", color="green"), gap=4.0),
   dict(k="calendar", at="وشوف التاريخ ديال الباسبور", until="دابا البيرميسو", box=WIDE, day=3, month=8, sub="2026 · الكارطا ديال الكاغط ما بقاتش للسفر"),
   dict(k="cards", at="دابا البيرميسو", until="الحالة الأولى، وهي الأحسن", box=WIDE, cols=3,
        cards=[["id", "صالح", "valido"], ["receipt", "الوصل", "ricevuta"], ["x", "سالا", "scaduto"]], gap=1.2),
   dict(k="cards", at="الحالة الأولى، وهي الأحسن", until="الحالة التانية: البيرميسو", box=WIDE, cols=3, focus=0, focus_at=0.5,
        cards=[["id", "صالح", "valido"], ["receipt", "الوصل", "ricevuta"], ["x", "سالا", "scaduto"]]),
   *PAIR(MED_TC, "الحالة التانية: البيرميسو", "الحالة التالتة: البيرميسو", "man", "مباشر · بلا شنغن", "gold"),
   dict(k="warn", text="البيرميسو سالا وبلا تجديد · خطر", at="الحالة التالتة: البيرميسو", until="وكاين شي حاجة جديدة", y=600),
   dict(k="hub", at="وكاين شي حاجة جديدة", until="ولكن اللي عندو البيرميسو", box=HUBB, center=["fingerprint", "EES"],
        items=[["fingerprint", "البصمات", "blue"], ["camera", "الصورة", "blue"], ["calendar", "10/4/2026", "gold"], ["id", "البيرميسو: لا", "green"]], gap=1.8),
   dict(k="big", text="EES", sub="البيرميسو الإيطالي · ما داخلش", at="ولكن اللي عندو البيرميسو", until="وشرط آخر ماشي مكتوب"),
   dict(k="big", text="90", sub="يوم قبل · التجديد", at="وشرط آخر ماشي مكتوب", until="ناخدو المثال ديال يوسف"),
   *PAIR(N_TO, "ناخدو المثال ديال يوسف", "إذن يوسف خاصو", "man", "كيسالي 15 فبراير", "blue"),
   dict(k="calendar", at="إذن يوسف خاصو", until="علاش هادشي مهم؟", box=WIDE, day=17, month=11, sub="2026 · التسعين يوم دازو"),
   PPL("علاش هادشي مهم؟", "إذن الخلاصة", ["man", "clerk"], [(0, "سالا وانا فالمغرب؟", 1.0, "red"), (1, "جدد قبل السفر", 5.0, "green")]),
   dict(k="rows", at="إذن الخلاصة", until=None, y=260, gap=130, size=44, rows=[
     ("الباسبور", "صالح", "إذن الخلاصة"), ("البيرميسو", "ولا الوصل", "البيرميسو صالح ولا"), ("بالوصل", "مباشر", "وإلى كان الوصل")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق فإيطاليا", src=S_IT, items=[
   dict(k="chapter", num="03", title="الوراق فإيطاليا", at=0.1, until="الورقة الأولى"),
   dict(k="icons", at="الورقة الأولى", until="دابا خلينا نقراو", box=(160, 330, 1760, 860), cols=4,
        items=[["e-passport", "الباسبور", "green"], ["id", "البيرميسو", "gold"], ["receipt", "الوصل", "blue"], ["ticket", "الباييي", "green"]], gap=2.5),
   dict(k="text", text="كيفاش تقرا الوصل ديال البوسطا", at="دابا خلينا نقراو", until="أول حاجة فالوصل", size=60),
   RIC(0, "أول حاجة فالوصل", "تاني حاجة"),
   RIC(1, "تاني حاجة", "تالت حاجة"),
   RIC(2, "تالت حاجة", "رابع حاجة"),
   RIC(3, "رابع حاجة", "وهنا شي حاجة مهمة"),
   PPL("وهنا شي حاجة مهمة", "دابا الدراري الصغار", ["clerk", "man"], [(0, "الموعد ديال البصمات", 1.0, "gold"), (1, "ما نسافرش قبلو", 4.0, "green")]),
   dict(k="cards", at="دابا الدراري الصغار", until="وإلى كان الولد تحت", box=WIDE, cols=2,
        cards=[["e-passport", "الباسبور ديالو", "passaporto"], ["id", "الإقامة ديالو", "permesso"]], gap=2.5),
   dict(k="big", text="14", sub="تحت ربعطاش عام · بلا الواليدين", at="وإلى كان الولد تحت", until="ومن الجهة المغربية"),
   PPL("ومن الجهة المغربية", "وإلى كان الولد غادي", ["child", "office"], [(0, "شنو خاصني؟", 1.0, "blue"), (1, "سول القنصلية", 4.0, "gold")]),
   PPL("وإلى كان الولد غادي", "والوراق ديال الصحة", ["woman", "child"], [(0, "ورقة من الواليد الآخر", 1.5, "green")]),
   dict(k="icons", at="والوراق ديال الصحة", until="وإلى ضاع ليك الوصل", box=(160, 330, 1760, 860), cols=2,
        items=[["file-text", "الوصفة", "blue"], ["pill", "الدوا كامل", "green"]], gap=2.5),
   dict(k="warn", text="ما تسافرش بلا الوصل", at="وإلى ضاع ليك الوصل", until="ونصيحة أخيرة فهاد", y=600),
   *PAIR(MAROC_RC, "ونصيحة أخيرة فهاد", "إذن الوراق", "girl", "نسخة فالإيمايل", "green"),
   dict(k="hub", at="إذن الوراق", until=None, box=HUBB, center=["clipboard-check", "الدوسي"],
        items=[["e-passport", "الباسبور", "green"], ["id", "البيرميسو", "gold"], ["receipt", "الوصل", "blue"], ["ticket", "الباييي", "green"], ["phone", "النسخة", "blue"]], gap=1.2),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الطوموبيل فالمغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="الطوموبيل فالمغرب", at=0.1, until="ملي كتدخل بالطوموبيل"),
   dict(k="map", at="ملي كتدخل بالطوموبيل", until="مية وتمانين يوم فالعام", box=BIGMAP, **MED_GT),
   dict(k="big", text="180", sub="يوم فالعام · مرة ولا بزاف", at="مية وتمانين يوم فالعام", until="وكاين قاعدة خاصة"),
   dict(k="calendar", at="وكاين قاعدة خاصة", until="ناخدو مثالين", box=WIDE, day=1, month=12, sub="من هنا ولفوق · 6 شهور زايدين"),
   dict(k="vs", at="ناخدو مثالين", until="شحال الخطية؟", box=VSB,
        right=dict(title="دخلات 15 يونيو", value="12/12", sub="تمديد ممكن", icon="check", color="green"),
        left=dict(title="دخلات 1 ماي", value="28/10", sub="53 يوم تأخير", icon="x", color="red"), gap=9.0),
   dict(k="bars", at="شحال الخطية؟", until="يعني المثال ديالنا", box=BARB,
        bars=[["30 يوم", 1000, "1.000 DH", "gold"], ["60 يوم", 2500, "2.500 DH", "gold"], ["180 يوم", 5000, "5.000 DH", "red"], ["كثر", 10000, "10.000 DH", "red"]]),
   dict(k="big", text="2.500 DH", sub="53 يوم ديال التأخير", at="يعني المثال ديالنا", until="شكون يقدر يسوق"),
   dict(k="vs", at="شكون يقدر يسوق", until="والطوموبيل اللي ماشي سميتك", box=VSB,
        right=dict(title="ساكن فإيطاليا", value="إيه", sub="الكارطا + الدخول المؤقت", person="man", color="green"),
        left=dict(title="ساكن فالمغرب", value="مع مولاها", sub="ماشي بوحدو", person="worker", color="red"), gap=6.0),
   dict(k="cards", at="والطوموبيل اللي ماشي سميتك", until="دابا الأسورانس", box=WIDE, cols=2,
        cards=[["file-text", "التوكيل", "procura"], ["key", "الكرا", "contratto"]], gap=3.0),
   dict(k="doc", at="دابا الأسورانس", until="إلى كانت مشطبة", box=DOCB, title="CARTA VERDE", rows=["VALIDITÀ", "TARGA", "PAESI · MA", "COMPAGNIA"], focus=2, tag="MA · MAROC", done=[0, 1], warn=[], doc_at=0.4),
   PPL("إلى كانت مشطبة", "والوراق اللي خاصهم", ["worker", "clerk"], [(0, "الخانة مشطبة", 1.0, "red"), (1, "أسورانس الحدود", 4.0, "gold")]),
   dict(k="icons", at="والوراق اللي خاصهم", until="ناخدو حميد:", box=(160, 330, 1760, 860), cols=4,
        items=[["car", "الكارطا", "green"], ["file-certificate", "الدخول المؤقت", "gold"], ["id", "البيرميسو", "blue"], ["license", "البيرمي", "green"]], gap=2.5),
   *PAIR(MED_GT, "ناخدو حميد:", "وإلى كان حميد فالتجديد", "worker", "21 يوم · مزيان", "green"),
   dict(k="warn", text="بالوصل: الباطو المباشر · ماشي فرانسا وإسبانيا", at="وإلى كان حميد فالتجديد", until=None, y=600),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والفلوس والديوانة", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات بالترتيب", at=0.1, until="الخطوة الأولى"),
   dict(k="steps", at="الخطوة الأولى", until="الخطوة التانية", box=MID, steps=[["شهر قبل", "1"], ["التواريخ", "2"]], gap=2.0, check_after=999),
   *PAIR(MED_TC, "الخطوة التانية", "وتذكر بلي من تمنطاش", "man", "مباشرة بلا سطوب", "gold"),
   dict(k="calendar", at="وتذكر بلي من تمنطاش", until="الخطوة التالتة", box=WIDE, day=18, month=12, sub="حتى 7 يناير · الكالوندري يقدر يتبدل"),
   dict(k="icons", at="الخطوة التالتة", until="الخطوة الرابعة", box=(160, 330, 1760, 860), cols=3,
        items=[["clipboard-check", "الدوسي", "green"], ["car", "الطوموبيل", "gold"], ["phone", "الأسورانس", "blue"]], gap=2.0),
   dict(k="big", text="10.000 €", sub="كاش · التصريح فأوروبا", at="الخطوة الرابعة", until="ناخدو كريم"),
   *PAIR(MED_BG, "ناخدو كريم", "والتصريح كيتدار", "man", "12.000 أورو", "red"),
   dict(k="hub", at="والتصريح كيتدار", until="الخطوة الخامسة", box=HUBB, center=["building-bank", "الديوانة"],
        items=[["cash", "الأوراق", "green"], ["receipt", "الشيكات", "gold"], ["coin-euro", "الذهب", "gold"], ["world", "العملة الأجنبية", "blue"]], gap=2.0),
   dict(k="map", at="الخطوة الخامسة", until="وخبي الوصل، حيت", box=BIGMAP, **MAROC),
   dict(k="big", text="100.000 DH", sub="العملة · التصريح فالمغرب", at="وخبي الوصل، حيت", until="كريم: تناش ألف"),
   dict(k="vs", at="كريم: تناش ألف", until="والحل الأحسن للمبالغ", box=VSB,
        right=dict(title="كريم", value="≈ 130.800 DH", sub="12.000 أورو", icon="cash", color="red"),
        left=dict(title="الحد", value="100.000 DH", sub="فوق الحد", icon="scale", color="gold"), gap=3.0),
   dict(k="cards", at="والحل الأحسن للمبالغ", until="الخطوة السادسة", box=WIDE, cols=2,
        cards=[["building-bank", "التحويل", "bonifico"], ["receipt", "خبي الوصل", "ricevuta"]], gap=3.0),
   PPL("الخطوة السادسة", "الخطوة السابعة", ["worker", "man"], [(0, "حسب الأيام", 1.0, "gold"), (1, "رجع قبل الموعد", 4.0, "blue")]),
   dict(k="bars", at="الخطوة السابعة", until="ناخدو فاطمة", box=BARB,
        bars=[["الطيارة · الباطو", 430, "430 €", "green"], ["البر", 300, "300 €", "gold"]]),
   *PAIR(MED_BC, "ناخدو فاطمة", "ولكن عندها جبن", "hijab", "390 أورو · تحت الحد", "green"),
   dict(k="icons", at="ولكن عندها جبن", until="هادي هي الخطوات", box=(160, 330, 1760, 860), cols=3,
        items=[["x", "اللحم", "red"], ["x", "الحليب", "red"], ["x", "الفرماج", "red"]], gap=1.5),
   dict(k="cta", at="هادي هي الخطوات", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة الأولى: البيرميسو الأول"),
   PPL("الحالة الأولى: البيرميسو الأول", "الحالة التانية: البيرميسو ضاع", ["student", "clerk"], [(0, "عندي غير الوصل الأول", 1.0, "blue"), (1, "سول الكستورا", 6.0, "red")]),
   *PAIR(MAROC_RC, "الحالة التانية: البيرميسو ضاع", "ولكن ما كيعطيوهاش", "man", "فيزا ديال الرجوع", "gold"),
   dict(k="big", text="60", sub="يوم · الحد ديال فيزا الرجوع", at="ولكن ما كيعطيوهاش", until="الحالة التالتة: الطيارة"),
   dict(k="vs", at="الحالة التالتة: الطيارة", until="الحالة الرابعة: السفر", box=VSB,
        right=dict(title="البيرميسو صالح", value="مدريد", sub="ما كاين مشكل", icon="plane", color="green"),
        left=dict(title="الوصل", value="ممنوع", sub="حتى فالمطار", icon="x", color="red"), gap=5.0),
   dict(k="map", at="الحالة الرابعة: السفر", until="الحالة الخامسة: العائلة", box=BIGMAP, **MED_GT),
   PPL("الحالة الخامسة: العائلة", "الحالة السادسة: الولد", ["man", "hijab"], [(0, "عندي الكارطا", 1.0, "green"), (1, "وأنا فالتجديد", 4.0, "gold")]),
   dict(k="cards", at="الحالة السادسة: الولد", until="الحالة السابعة", box=WIDE, cols=3,
        cards=[["e-passport", "الباسبور", "passaporto"], ["world", "القنصلية", "registrazione"], ["id", "الإقامة", "permesso"]], gap=2.5),
   PPL("الحالة السابعة", "الحالة التامنة", ["worker", "office"], [(0, "الطوموبيل ديال الشركة", 1.0, "blue"), (1, "التوكيل + الأسورانس", 4.0, "gold")]),
   dict(k="hub", at="الحالة التامنة", until="الحالة التاسعة", box=HUBB, center=["school", "الغياب"],
        items=[["school", "المدرسة", "blue"], ["id", "الكارطا", "gold"], ["certificate", "الجنسية", "green"], ["building-bank", "الإينبس", "red"]], gap=2.0),
   *PAIR(MAROC, "الحالة التاسعة", "الحالة العاشرة", "man", "تحويل بنكي", "green"),
   dict(k="calendar", at="الحالة العاشرة", until="إذن كل حالة", box=WIDE, day=3, month="شهور", sub="البيرميسو + 180 يوم + دعم الإينبس"),
   dict(k="warn", text="بالوصل: مباشر وبلا شنغن · وإلى شكيتي، سول", at="إذن كل حالة", until=None, y=600),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء وشنو دير", at=0.1, until="الغلط الأول"),
   dict(k="steps", at="الغلط الأول", until="الغلط الرابع", box=MID, steps=[["بلا تجديد", "1"], ["السطوب", "2"], ["البيرميسو القديم", "3"]], gap=6.0, check_after=999, bad=True),
   dict(k="steps", at="الغلط الرابع", until="الغلط السابع", box=MID, steps=[["الكارطا", "4"], ["الأيام", "5"], ["خوك بوحدو", "6"]], gap=5.0, check_after=999, bad=True),
   dict(k="doc", at="الغلط السابع", until="الغلط التامن", box=DOCB, title="CARTA VERDE", rows=["VALIDITÀ", "TARGA", "PAESI · MA", "COMPAGNIA"], focus=2, tag="07 · MA", done=[0, 1], warn=[2], doc_at=0.4),
   *PAIR(MED_BG, "الغلط التامن", "الغلط التاسع", "man", "صرح بالكاش", "red"),
   dict(k="icons", at="الغلط التاسع", until="الغلط العاشر", box=(160, 330, 1760, 860), cols=3,
        items=[["x", "الخليع", "red"], ["x", "الفرماج", "red"], ["x", "اللحم", "red"]], gap=1.5),
   dict(k="vs", at="الغلط العاشر", until="الغلط الحادي عشر", box=VSB,
        right=dict(title="جوج مسافرين", value="2 × 430", sub="ماشي على حاجة وحدة", icon="users", color="red"),
        left=dict(title="حاجة وحدة", value="الثمن كامل", sub="ماشي غير الزيادة", icon="receipt", color="gold"), gap=5.0),
   PPL("الغلط الحادي عشر", "الغلط التاني عشر", ["man", "woman"], [(0, "دوز ما كاين والو", 1.0, "red"), (1, "القواعد مكتوبة", 3.5, "green")]),
   dict(k="calendar", at="الغلط التاني عشر", until="دابا شنو دير", box=WIDE, day=18, month=12, sub="الأعياد · كلشي عامر"),
   dict(k="head", text="شنو دير إلى وقع المشكل؟", at="دابا شنو دير", until="إلى ما خلاوكش تطلع", sub="cosa fare"),
   PPL("إلى ما خلاوكش تطلع", "إلى البيرميسو ضاع", ["man", "clerk"], [(0, "علاش؟", 1.0, "red"), (1, "كتب ليا السبب", 3.0, "gold")]),
   *PAIR(MAROC_RC, "إلى البيرميسو ضاع", "إلى سالا البيرميسو", "man", "القنصلية الإيطالية", "gold"),
   dict(k="vs", at="إلى سالا البيرميسو", until="إلى خلصتي خطية", box=VSB,
        right=dict(title="أقل من 60 يوم", value="فيزا الرجوع", sub="القنصلية + الكستورا", icon="file-certificate", color="gold"),
        left=dict(title="أكثر من 60 يوم", value="صعيبة", sub="القنصلية والمحامي", icon="alert-triangle", color="red"), gap=6.0),
   dict(k="cards", at="إلى خلصتي خطية", until="وإلى كانت الطيارة تعطلات", box=WIDE, cols=2,
        cards=[["receipt", "وصل الخطية", "ricevuta"], ["file-text", "المحضر", "verbale"]], gap=3.0),
   PPL("وإلى كانت الطيارة تعطلات", "القاعدة: كل مشكل", ["man", "office"], [(0, "رحلة فيها سطوب؟", 1.0, "red"), (1, "طلب المباشرة", 4.0, "green")]),
   dict(k="text", text="الوقاية ساهلة على العلاج", at="القاعدة: كل مشكل", until=None, size=64),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من سعيد"),
   PPL("السؤال الأول، من سعيد", "السؤال التاني، من نعيمة", ["man", "clerk"], [(0, "صالح حتى مارس", 1.0, "blue"), (1, "جدد دابا", 5.0, "green")]),
   *PAIR(MED_TC, "السؤال التاني، من نعيمة", "السؤال التالت، من يونس", "hijab", "مدريد؟ لا", "red"),
   PPL("السؤال التالت، من يونس", "السؤال الرابع، من خديجة", ["student", "office"], [(0, "فيزا للمغرب؟", 1.0, "blue"), (1, "لا، الباسبور", 3.0, "green")]),
   PPL("السؤال الرابع، من خديجة", "السؤال الخامس، من رشيد", ["woman", "child", "elder"], [(0, "مع جدتو", 1.0, "gold"), (2, "سول قبل", 5.0, "green")]),
   dict(k="big", text="180", sub="يوم · المجموع فالعام", at="السؤال الخامس، من رشيد", until="السؤال السادس، من حنان"),
   PPL("السؤال السادس، من حنان", "السؤال السابع، من عبد الله", ["woman", "man"], [(0, "خويا يسوق؟", 1.0, "blue"), (1, "غير وانا معاه", 3.5, "gold")]),
   dict(k="doc", at="السؤال السابع، من عبد الله", until="السؤال التامن، من سميرة", box=DOCB, title="CARTA VERDE", rows=["VALIDITÀ", "TARGA", "PAESI · MA", "COMPAGNIA"], focus=2, tag="MA", done=[0, 1], warn=[], doc_at=0.4),
   dict(k="vs", at="السؤال التامن، من سميرة", until="السؤال التاسع، من مراد", box=VSB,
        right=dict(title="سميرة", value="9.000 €", sub="تحت الحد", icon="cash", color="green"),
        left=dict(title="الحد", value="10.000 €", sub="التصريح", icon="scale", color="gold"), gap=3.0),
   dict(k="vs", at="السؤال التاسع، من مراد", until="السؤال العاشر، من زينب", box=VSB,
        right=dict(title="التيليفون", value="500 €", sub="حاجة وحدة", icon="phone", color="red"),
        left=dict(title="الحد", value="430 €", sub="الطيارة", icon="scale", color="gold"), gap=3.0),
   PPL("السؤال العاشر، من زينب", "السؤال الحادي عشر، من أيوب", ["hijab", "clerk"], [(0, "الزيت والحلوة؟", 1.0, "blue"), (1, "بلا لحم ولا فرماج", 4.0, "red")]),
   PPL("السؤال الحادي عشر، من أيوب", "السؤال التاني عشر، من لطيفة", ["student", "office"], [(0, "البصمات؟", 1.0, "blue"), (1, "عندك البيرميسو: لا", 3.0, "green")]),
   dict(k="cards", at="السؤال التاني عشر، من لطيفة", until="السؤال التالت عشر، من هشام", box=WIDE, cols=2,
        cards=[["e-passport", "الباسبور", "passaporto"], ["id", "البيرميسو", "permesso"]], gap=2.5),
   *PAIR(MAROC, "السؤال التالت عشر، من هشام", "السؤال الرابع عشر، من أمل", "man", "الأيام كتمشي", "gold"),
   PPL("السؤال الرابع عشر، من أمل", "وتذكير صغير", ["woman", "man"], [(0, "نجمعو الحد؟", 1.0, "blue"), (1, "لا، لكل واحد", 3.5, "red")]),
   dict(k="warn", text="الأجوبة عامة · الحالة ديالك عند الكستورا ولا القنصلية", at="وتذكير صغير", until="وإلى عندك سؤال آخر", y=600),
   PPL("وإلى عندك سؤال آخر", None, ["girl", "man"], [(0, "كتب فالكومونتير", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: شوف الباسبور"),
   dict(k="rows", at="واحد: شوف الباسبور", until="ستة: صور", y=210, gap=110, size=42, rows=[
     ("الباسبور صالح", "1", "واحد: شوف الباسبور"),
     ("البيرميسو صالح", "2", "جوج: شوف البيرميسو"),
     ("التجديد + الوصل", "3", "تلاتة: إلى قريب"),
     ("مباشر · بلا شنغن", "4", "ربعة: بالوصل"),
     ("دوسي وحدة", "5", "خمسة: حط"),
   ]),
   dict(k="rows", at="ستة: صور", until="ونعاودو الحالات", y=210, gap=110, size=42, rows=[
     ("نسخة فالتيليفون", "6", "ستة: صور"),
     ("وراق الطوموبيل", "7", "سبعة: إلى كنتي"),
     ("الخانة MA", "8", "تمنية: شوف"),
     ("180 يوم", "9", "تسعة: حسب"),
     ("10.000 € كاش", "10", "عشرة: فوق"),
     ("430 € · بلا لحم", "11", "حداش: فالرجوع"),
   ]),
   dict(k="map", at="ونعاودو الحالات", until="يوسف فطورينو", box=BIGMAP, **IT_4),
   *PAIR(MED_TC, "يوسف فطورينو", "حميد فجنوة", "man", "الوصل + مباشر", "green"),
   *PAIR(MED_GT, "حميد فجنوة", "فاطمة فبولونيا", "worker", "21 يوم", "green"),
   *PAIR(MED_BC, "فاطمة فبولونيا", "وكريم فبيرغامو", "hijab", "390 أورو", "green"),
   *PAIR(MED_BG, "وكريم فبيرغامو", "وربعة ديال النصائح", "man", "التحويل البنكي", "gold"),
   dict(k="steps", at="وربعة ديال النصائح", until="ونعاودو الأرقام المهمة", box=MID, steps=[
     ["التواريخ قبل", "1"], ["سول", "2"], ["القواعد", "3"], ["العائلة", "4"]], gap=4.0, check_after=999),
   dict(k="rows", at="ونعاودو الأرقام المهمة", until="ونعاودو الطريق بالمختصر", y=210, gap=110, size=42, rows=[
     ("التجديد", "90", "تسعين يوم للتجديد"),
     ("الطوموبيل", "180", "مية وتمانين يوم للطوموبيل"),
     ("الكاش فأوروبا", "10.000 €", "عشرة آلاف أورو للكاش"),
     ("العملة فالمغرب", "100.000 DH", "مية ألف درهم للعملة"),
     ("الهدايا فالطيارة", "430 €", "وأربع مية وتلاتين أورو للهدايا"),
   ]),
   dict(k="hub", at="ونعاودو الطريق بالمختصر", until="ونزيدو جوج ديال الأرقام", box=HUBB, center=["luggage", "الطريق"],
        items=[["clipboard-check", "قبل", "green"], ["plane", "المطار", "blue"], ["map-pin", "المغرب", "gold"], ["home", "الرجوع", "green"]], gap=3.0),
   dict(k="cards", at="ونزيدو جوج ديال الأرقام", until="وتذكر بلي القواعد", box=WIDE, cols=2,
        cards=[["truck", "300 €", "via terra"], ["calendar", "60 يوم", "visto reingresso"]], gap=3.0),
   dict(k="warn", text="القواعد كتبدل · تأكد مع الكستورا والقنصلية", at="وتذكر بلي القواعد", until="ونتا، واش غادي", y=600),
   PPL("ونتا، واش غادي", "سيفي هاد الفيديو", ["man", "hijab"], [(0, "إيه", 2.0, "green"), (1, "لا", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وإلا ما زال ما مشترك", ["girl", "woman"], [(0, "صيفطو للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وإلا ما زال ما مشترك", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("مسافر للمغرب فالعطلة؟", (236, 196, 96)), "البيرميسو، الطوموبيل", "والديوانة"],
  num="180", numsub="يوم للطوموبيل فالمغرب",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
