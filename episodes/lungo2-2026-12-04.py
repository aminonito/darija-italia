import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-04-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-04-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-04-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · ARERA comunicato 23/1/2026 · ARERA bonus sociale"
S_REQ = "ARERA comunicato 23/1/2026 (delibera 2/2026/R/com) · ARERA «A quanto ammontano» · Money.it 11/9/2026 · ItaliaOggi 26/1/2026 · calcoli nostri"
S_DOC = "Min. Lavoro ISEE · Fiscal Focus 10/11/2026 · TuttoCalcolato 6/11/2026 · Centro Fiscale · Money.it · ItaliaOggi 26/1/2026"
S_MA = "Min. Lavoro ISEE · CGN/Fisco7 · InvestireOggi (immobili esteri) · Fiscomania · Facile.it (conti esteri) · Money.it 11/9/2026"
S_PASSI = "ARERA comunicato 23/1/2026 · ARERA «A quanto ammontano» · Money.it 11/9/2026 · ItaliaOggi 26/1/2026 · calcoli nostri"
S_CASI = "Money.it 11/9/2026 · ItaliaOggi 26/1/2026 · Altroconsumo 23/1/2026 · ARERA"
S_ERR = "ARERA · Money.it 11/9/2026 · ItaliaOggi 26/1/2026 · Altroconsumo 23/1/2026"
S_QA = "Fonti dei capitoli 02-07 · ARERA · Money.it · ItaliaOggi · Altroconsumo"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_NA = dict(view="med", hl=["ITA", "MAR"], route=["Oujda", "Napoli", "plane"], pins=["Oujda", "Napoli"], labels=False)
MED_CA = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Verona", "plane"], pins=["Casablanca", "Verona"], labels=False)
MED_ONLY = dict(view="med", hl=["ITA", "MAR"], pins=["Casablanca"], labels=False)
MED_SUM = dict(view="med", hl=["ITA", "MAR"], route=["Milano", "Casablanca", "plane"], pins=["Casablanca", "Milano"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_GE = dict(view="north", pins=["Genova"], labels=False)
N_5 = dict(view="north", pins=["Torino", "Milano", "Bologna", "Brescia", "Genova"], labels=False)
IT_Z = dict(view="italy", pins=["Torino", "Roma", "Napoli", "Palermo"], labels=False)

DOC_ROWS = ["INTESTATARIO", "POD (LUCE)", "PDR (GAS)", "USO DOMESTICO", "SCONTI / BONUS"]
DOC_TAGS = ["05 · INTESTATARIO", "04 · POD", "03 · PDR", "02 · USO", "01 · BONUS"]
def BILL(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="BOLLETTA LUCE E GAS", rows=DOC_ROWS,
                focus=focus, tag=DOC_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · شكون عندو الحق", src=S_HOME, items=[
   dict(k="head", text="البونوس ديال الضو والغاز", at=0.2, until="إلى ما زال ما مشترك", sub="Bonus sociale bollette 2026 · guida pratica"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو هو هاد البونوس؟", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="hub", at="شنو هو هاد البونوس؟", until="وفهاد الدليل غادي نحسبو", box=HUBB, center=["receipt", "الفاتورة"],
        items=[["bolt", "الضو", "gold"], ["flame", "الغاز", "red"], ["droplet", "الما", "blue"], ["trash", "الطاري", "green"]], gap=1.2),
   dict(k="map", at="وفهاد الدليل غادي نحسبو", until="والخبر المزيان", box=BIGMAP, **MED_ONLY),
   PPL("والخبر المزيان", "والعتبة ديال هاد العام", ["man", "hijab"], [(0, "فين نطلبو؟", 0.6, "blue"), (1, "ما كاينش طلب", 2.6, "green")]),
   dict(k="big", text="9.796 €", sub="الإيزي · العتبة ديال 2026", at="والعتبة ديال هاد العام", until="والعائلات اللي عندهم ربعة"),
   dict(k="vs", at="والعائلات اللي عندهم ربعة", until="وشكون هي الجهة", box=VSB,
        right=dict(title="العتبة العادية", value="9.796 €", sub="ISEE", icon="file-text", color="blue"),
        left=dict(title="4 ولاد ولا كثر", value="20.000 €", sub="ISEE", icon="users", color="green"), gap=1.0),
   dict(k="text", text="ARERA · Autorità di Regolazione per Energia Reti e Ambiente", at="وشكون هي الجهة", until="شحال كيسوا؟ فالضو", y=600, size=48),
   dict(k="cards", at="شحال كيسوا؟ فالضو", until="باش يكون الكلام واضح", box=WIDE, cols=4,
        cards=[["bolt", "الضو فالعام", "146 - 204,40 €"], ["flame", "الغاز", "trimestre / zona"], ["droplet", "الما", "50 l / giorno"], ["trash", "الطاري", "25%"]], gap=2.2),
   dict(k="map", at="باش يكون الكلام واضح", until="الحالة الأولى: فاطمة", box=BIGMAP, **N_5),
   *PAIR(N_TO, "الحالة الأولى: فاطمة", "الحالة التانية: يوسف", "hijab", "فاطمة · طورينو"),
   *PAIR(N_BO, "الحالة التانية: يوسف", "الحالة التالتة: كريم", "man", "يوسف ونادية · بولونيا", "green"),
   *PAIR(N_BS, "الحالة التالتة: كريم", "الحالة الرابعة: حميد", "worker", "كريم وسلمى · بريشا", "blue"),
   *PAIR(N_MI, "الحالة الرابعة: حميد", "والحالة الخامسة: ليلى", "office", "حميد · ميلانو"),
   *PAIR(N_GE, "والحالة الخامسة: ليلى", "فهاد الدليل غادي نشوفو", "woman", "ليلى · جنوة", "red"),
   dict(k="steps", at="فهاد الدليل غادي نشوفو", until="الرابع: الدار والكونطو", box=MID, steps=[
     ["شكون عندو الحق", "01"], ["الشروط والأرقام", "02"], ["الوراق والإيزي", "03"]], gap=2.5, check_after=999),
   dict(k="map", at="الرابع: الدار والكونطو", until="الخامس: الخطوات", box=BIGMAP, **MED_CA),
   dict(k="steps", at="الخامس: الخطوات", until="وقبل ما نبداو", box=MID, steps=[
     ["الخطوات والفلوس", "05"], ["حالات خاصة", "06"], ["الأخطاء", "07"], ["سؤال وجواب", "08"], ["اللائحة", "09"]], gap=1.6, check_after=999),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية ولا مالية", at="وقبل ما نبداو", until="التانية: سيفي", y=600),
   PPL("التانية: سيفي", None, ["girl", "elder"], [(0, "سيفي الفيديو", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط والأرقام", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط والأرقام", at=0.1, until="الشرط الأول: الإيزي"),
   dict(k="hub", at="الشرط الأول: الإيزي", until="هاد العام العتبة", box=HUBB, center=["clipboard-check", "الشروط"],
        items=[["file-text", "الإيزي", "gold"], ["key", "الكونطرا", "blue"], ["home", "الدار", "green"]], gap=0.6),
   dict(k="bars", at="هاد العام العتبة", until="وإلى كانت عندك ربعة", box=BARB,
        bars=[["العام اللي فات", 9530, "9.530 €", "blue"], ["هاد العام", 9796, "9.796 €", "green"]]),
   dict(k="big", text="20.000 €", sub="4 ولاد ولا كثر على الكتف", at="وإلى كانت عندك ربعة", until="الشرط التاني: الكونطرا"),
   dict(k="vs", at="الشرط التاني: الكونطرا", until="دابا نحسبو مع الحالات", box=VSB,
        right=dict(title="باسم واحد من العائلة", value="إيه", sub="nucleo ISEE", icon="users", color="green"),
        left=dict(title="باسم مول الدار", value="لا", sub="proprietario", icon="x", color="red"), gap=4.0),
   *PAIR(N_TO, "دابا نحسبو مع الحالات", "البونوس ديال الضو لجوج", "hijab", "ISEE 8.000 €", "green"),
   dict(k="bars", at="البونوس ديال الضو لجوج", until="يوسف ونادية فـبولونيا", box=BARB,
        bars=[["فالعام", 146, "146 €", "gold"], ["كل 30 يوم", 12, "12 €", "green"]]),
   *PAIR(N_BO, "يوسف ونادية فـبولونيا", "البونوس ديال الضو لتلاتة", "man", "ISEE 9.500 €", "green"),
   dict(k="big", text="186,15 €", sub="الضو فالعام · 3 ولا 4 ديال الناس", at="البونوس ديال الضو لتلاتة", until="كريم وسلمى فـبريشا"),
   *PAIR(N_BS, "كريم وسلمى فـبريشا", "لو كانو عندهم غير", "worker", "ISEE 18.000 €", "blue"),
   dict(k="vs", at="لو كانو عندهم غير", until="والبونوس ديال الضو لكثر", box=VSB,
        right=dict(title="جوج ولاد", value="لا", sub="9.796 €", icon="x", color="red"),
        left=dict(title="ربعة ديال الولاد", value="إيه", sub="20.000 €", icon="users", color="green"), gap=3.0),
   dict(k="big", text="204,40 €", sub="الضو فالعام · كثر من 4", at="والبونوس ديال الضو لكثر", until="وحميد فـميلانو"),
   *PAIR(N_MI, "وحميد فـميلانو", "وهنا كاينة نصيحة", "office", "ISEE 10.200 €", "red"),
   dict(k="text", text="فوق العتبة · 404 أورو", at="فوق العتبة بربعمية", until="وهنا كاينة نصيحة", y=880, size=44),
   dict(k="calendar", at="وهنا كاينة نصيحة", until="وعلاش العتبة طلعات", box=WIDE, day=1, month=1, sub="الإيزي الجديدة · المداخيل ديال 2025"),
   PPL("وعلاش العتبة طلعات", "وخلي فبالك: البونوس", ["elder", "woman"], [(0, "علاش طلعات؟", 0.6, "blue"), (1, "الغلا ديال المعيشة", 3.0, "gold")]),
   dict(k="cards", at="وخلي فبالك: البونوس", until="والبونوس كيدوم", box=WIDE, cols=3,
        cards=[["user", "فاطمة", "24 €"], ["users", "يوسف ونادية", "30,60 €"], ["users", "كريم وسلمى", "33,60 €"]], gap=3.0),
   dict(k="text", text="الخصم فكل فاتورة ديال جوج شهور", at="عند فاطمة، تقريبا", until="والبونوس كيدوم", y=880, size=44),
   dict(k="calendar", at="والبونوس كيدوم", until=None, box=WIDE, day=12, month="شهر", sub="المدة ديال البونوس · من بعد عاود الإيزي"),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق والإيزي", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق والإيزي", at=0.1, until="أولا، الوقت"),
   dict(k="calendar", at="أولا، الوقت", until="ومن واحد يناير", box=WIDE, day=31, month=12, sub="الإيزي كتسالي · بقاو 27 يوم"),
   dict(k="calendar", at="ومن واحد يناير", until="ثانيا، شنو هي", box=WIDE, day=1, month=1, sub="الإيزي الجديدة ديال 2027"),
   PPL("ثانيا، شنو هي", "ثالثا، الوراق", ["clerk", "man"], [(0, "DSU", 0.6, "blue"), (1, "المداخيل ديال 2025", 3.5, "gold")]),
   dict(k="icons", at="ثالثا، الوراق", until="الوراق ديال المداخيل", box=ICB, cols=4,
        items=[["id", "الكارطا ولا الباسبور", "blue"], ["file-text", "الكود فيسكال", "blue"], ["certificate", "البيرميسو", "blue"]], gap=1.5),
   dict(k="icons", at="الوراق ديال المداخيل", until="ونصيحة: جمع", box=ICB, cols=4,
        items=[["receipt-tax", "CU / 730", "gold"], ["home", "الكرا ولا الدار", "green"], ["building-bank", "الكونطوات", "gold"], ["car", "الطوموبيلات", "red"]], gap=2.5),
   dict(k="warn", text="جمع الوراق من دابا · فيناير الكافات عامرين", at="ونصيحة: جمع", until="رابعا، فين كتديرها", y=600),
   dict(k="vs", at="رابعا، فين كتديرها", until="وفي الحالتين", box=VSB,
        right=dict(title="بوحدك فالسيت", value="INPS", sub="SPID / CIE", icon="phone", color="blue"),
        left=dict(title="فالكاف", value="CAF", sub="سول على الثمن", icon="building-store", color="gold"), gap=5.0),
   PPL("وفي الحالتين", "خامسا، كيفاش تقرا", ["woman", "clerk"], [(1, "قرا كل سطر", 2.0, "red")]),
   dict(k="text", text="شد الفاتورة · 5 ديال الحوايج", at="خامسا، كيفاش تقرا", until="الأولى: الإنتيستاتاريو", y=500, size=64),
   BILL(0, "الأولى: الإنتيستاتاريو", "التانية: البو دي"),
   BILL(1, "التانية: البو دي", "التالتة: البي دي إير"),
   BILL(2, "التالتة: البي دي إير", "الرابعة: نوع الاستعمال"),
   BILL(3, "الرابعة: نوع الاستعمال", "والخامسة: الخصم"),
   BILL(4, "والخامسة: الخصم", "وملي تخرج الإيزي"),
   dict(k="big", text="ISEE", sub="الرقم النهائي · قارنو مع العتبة", at="وملي تخرج الإيزي", until="إلى لقيتي فالسطر"),
   *PAIR(N_GE, "إلى لقيتي فالسطر", None, "woman", "السمية ماشي ديالي", "red"),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الدار والكونطو فالمغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="المغرب والإيزي", at=0.1, until="السؤال الأول: عندي دار"),
   PPL("السؤال الأول: عندي دار", "الجواب: إيه. الإيزي", ["man", "hijab"], [(0, "الدار فالمغرب؟", 0.6, "blue")]),
   dict(k="hub", at="الجواب: إيه. الإيزي", until="خد مثال", box=HUBB, center=["file-text", "الإيزي"],
        items=[["home", "الدار فالمغرب", "gold"], ["building-bank", "الكونطو فالمغرب", "gold"], ["coin-euro", "البانسيون", "blue"], ["car", "الطوموبيل", "blue"]], gap=0.6),
   *PAIR(MED_NA, "خد مثال", "وهادشي ماشي ربح", "man", "رشيد · نابولي · وجدة"),
   dict(k="warn", text="إيزي غالطة · ممكن يطلبو ترجع الفلوس", at="وهادشي ماشي ربح", until="السؤال التاني: عندي كونطو", y=600),
   dict(k="vs", at="السؤال التاني: عندي كونطو", until="السؤال التالت", box=VSB,
        right=dict(title="الكونطو فإيطاليا", value="كاين", sub="precompilata", icon="building-bank", color="blue"),
        left=dict(title="الكونطو فالمغرب", value="بيدك", sub="da aggiungere", icon="world", color="gold"), gap=3.5),
   PPL("السؤال التالت", "هنا الحالة فيها", ["elder", "woman"], [(0, "البانسيون ديال المغرب", 0.8, "gold")]),
   dict(k="steps", at="هنا الحالة فيها", until="السؤال الرابع", box=MID, steps=[
     ["الباترونا ولا الكاف", "1"], ["الوراق ديال البانسيون", "2"], ["البلاصة الصحيحة", "3"]], gap=2.0, check_after=999),
   dict(k="map", at="السؤال الرابع", until="إلى ما عندكش المعلومات", box=BIGMAP, **MED_ONLY),
   dict(k="icons", at="إلى ما عندكش المعلومات", until="السؤال الخامس", box=ICB, cols=3,
        items=[["file-text", "الرصيد", "gold"], ["home", "المعلومات ديال الدار", "gold"], ["clipboard-check", "الدوسي", "green"]], gap=1.5),
   dict(k="map", at="السؤال الخامس", until="البونوس مربوط بالإيزي", box=BIGMAP, **MED_SUM),
   PPL("البونوس مربوط بالإيزي", "وكلمة على الصراحة", ["hijab", "man"], [(0, "الكونطرا باسمي", 1.0, "green"), (1, "الإيزي صالحة", 3.0, "green")]),
   PPL("وكلمة على الصراحة", "والتصريح الغالط", ["elder", "girl"], [(1, "صرح بكلشي", 3.5, "green")]),
   dict(k="warn", text="التصريح الغالط فيه عقوبات", at="والتصريح الغالط", until="ومثال آخر: سميرة", y=600),
   *PAIR(MED_CA, "ومثال آخر: سميرة", "وإلى عجبك هاد الشرح", "woman", "سميرة · فيرونا"),
   dict(k="cta", at="وإلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والفلوس", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والفلوس", at=0.1, until="الخطوة الأولى"),
   dict(k="steps", at="الخطوة الأولى", until="شحال كتكلف هاد الخطوات", box=MID, steps=[
     ["الإيزي", "1"], ["الإينبس كتصيفط", "2"], ["الشركة كتنقص", "3"], ["الما والطاري", "4"]], gap=12.0, check_after=999),
   dict(k="hub", at="شحال كتكلف هاد الخطوات", until="ودابا الفلوس، مع الحالات", box=HUBB, center=["coin-euro", "الثمن"],
        items=[["file-text", "الطلب بلاش", "green"], ["phone", "السيت بلاش", "green"], ["building-store", "الكاف · سول", "gold"]], gap=0.8),
   *PAIR(N_TO, "فاطمة فـطورينو: الضو", "يوسف ونادية فـبولونيا، ربعة", "hijab", "146 أورو فالضو", "green"),
   *PAIR(N_BO, "يوسف ونادية فـبولونيا، ربعة", "وفالعام تلاتة وسبعين", "man", "186 أورو فالضو", "green"),
   dict(k="bars", at="وفالعام تلاتة وسبعين", until="شحال كيسوا بالأورو", box=BARB,
        bars=[["فالنهار · لتر", 200, "200 l", "blue"], ["فالعام · متر مكعب", 73, "73 m³", "green"]]),
   dict(k="text", text="الثمن ديال الما كيتبدل من مدينة لمدينة", at="شحال كيسوا بالأورو", until="كريم وسلمى فـبريشا، ستة", y=600, size=52),
   *PAIR(N_BS, "كريم وسلمى فـبريشا، ستة", "والطاري: إلى كانو", "worker", "204 أورو فالضو", "blue"),
   dict(k="vs", at="والطاري: إلى كانو", until="وفالخمس سنين", box=VSB,
        right=dict(title="الطاري قبل", value="300 €", sub="فالعام", icon="trash", color="red"),
        left=dict(title="مع البونوس", value="225 €", sub="ناقص 75", icon="trash", color="green"), gap=3.0),
   dict(k="big", text="930 €", sub="تقريبا · الضو فـ5 سنين · يوسف ونادية", at="وفالخمس سنين", until="علاش الغاز ما عطيناش"),
   dict(k="cards", at="علاش الغاز ما عطيناش", until="إيطاليا مقسومة", box=WIDE, cols=4,
        cards=[["calendar", "كل 3 شهور", "trimestre"], ["map-pin", "المنطقة", "zona climatica"], ["flame", "الشوفاج ولا الطياب", "uso"], ["users", "شحال فالدار", "componenti"]], gap=1.8),
   dict(k="map", at="إيطاليا مقسومة", until="فالشتا كيكون أكبر", box=BIGMAP, **IT_Z),
   dict(k="vs", at="فالشتا كيكون أكبر", until="وإمتى كيبان الخصم", box=VSB,
        right=dict(title="الشتا", value="كبير", sub="riscaldamento", icon="flame", color="red"),
        left=dict(title="الصيف", value="صغير", sub="acqua calda / cottura", icon="droplet", color="blue"), gap=2.0),
   PPL("وإمتى كيبان الخصم", None, ["man", "clerk"], [(0, "إمتى يبان؟", 0.6, "blue"), (1, "صبر شوية", 3.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="الحالة الأولى: ليلى"),
   *PAIR(N_GE, "الحالة الأولى: ليلى", "شنو الحل؟", "woman", "الفاتورة باسم مول الدار", "red"),
   dict(k="steps", at="شنو الحل؟", until="الحالة التانية: الغاز", box=MID, steps=[
     ["تفاهم مع مول الدار", "1"], ["سول الشركة", "2"], ["الكونطرا باسمك", "3"], ["كتبو فورقة", "4"]], gap=4.0, check_after=999),
   dict(k="icons", at="الحالة التانية: الغاز", until="وإلى طلبو منك", box=ICB, cols=3,
        items=[["building-factory", "العمارة", "blue"], ["flame", "الشوفاج المشترك", "red"], ["check", "داخل", "green"]], gap=2.5),
   PPL("وإلى طلبو منك", "الحالة التالتة", ["man", "office"], [(0, "الأمينيستراتور", 1.0, "blue")]),
   dict(k="big", text="20.000 €", sub="4 ولاد مسجلين فالإيزي", at="الحالة التالتة", until="الحالة الرابعة"),
   dict(k="steps", at="الحالة الرابعة", until="الحالة الخامسة", box=MID, steps=[
     ["الكونطرا فالدار الجديدة", "1"], ["الريزيدينسا", "2"], ["شوف الفاتورة", "3"]], gap=3.0, check_after=999),
   PPL("الحالة الخامسة", "الحالة السادسة", ["woman", "clerk"], [(0, "بدلت الشركة", 0.6, "blue"), (1, "شوف الفاتورة الجديدة", 3.0, "gold")]),
   dict(k="cards", at="الحالة السادسة", until="الحالة السابعة", box=WIDE, cols=3,
        cards=[["stethoscope", "الآلة الطبية", "disagio fisico"], ["building-hospital", "شهادة ASL", "certificato"], ["file-text", "الطلب", "Comune / CAF"]], gap=3.0),
   dict(k="text", text="بلا إيزي · غير للضو", at="هادا ما كيحتاجش الإيزي", until="الحالة السابعة", y=880, size=44),
   dict(k="warn", text="البونوس ماشي مسح ديال الديون", at="الحالة السابعة", until="الحالة التامنة", y=600),
   PPL("الحالة التامنة", "الحالة التاسعة", ["man", "hijab"], [(0, "صلحت الإيزي", 1.0, "green")]),
   dict(k="big", text="25%", sub="الطاري · سول الكوموني", at="الحالة التاسعة", until="الحالة العاشرة"),
   *PAIR(N_MI, "الحالة العاشرة", None, "office", "نقارن ونعاود العام الجاي", "gold"),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء وشنو دير", at=0.1, until="الخطأ الأول"),
   dict(k="steps", at="الخطأ الأول", until="الخطأ الخامس", box=MID, bad=True, steps=[
     ["الإيزي ما تجددتش", "1"], ["الكونطرا برا العائلة", "2"], ["نسيتي المغرب", "3"], ["ما قريتيش التصريح", "4"]], gap=9.0, check_after=999),
   PPL("الخطأ الخامس", "الخطأ السادس", ["man", "worker"], [(0, "عطيني الفلوس", 0.8, "red"), (1, "ما كاينش طلب", 4.0, "green")]),
   dict(k="steps", at="الخطأ السادس", until="ودابا، شنو دير", box=MID, bad=True, steps=[
     ["ما شفتيش الفاتورة", "6"], ["عروض فالتيليفون", "7"], ["الولاد ناقصين", "8"], ["بدلتي وما شفتيش", "9"]], gap=8.0, check_after=999),
   PPL("ودابا، شنو دير", "أولا: صبر شوية", ["hijab", "clerk"], [(0, "ما وصلنيش؟", 0.8, "blue")]),
   dict(k="steps", at="أولا: صبر شوية", until="خامسا: إلى ما تحلش", box=MID, steps=[
     ["صبر شوية", "1"], ["شوف الإيزي", "2"], ["شوف الكونطرا", "3"], ["تصل بالشركة", "4"]], gap=6.0, check_after=999),
   dict(k="hub", at="خامسا: إلى ما تحلش", until="وما تنساش", box=HUBB, center=["phone", "المساعدة"],
        items=[["building-bank", "ARERA", "blue"], ["users", "الباترونا", "green"], ["scale", "جمعية المستهلكين", "gold"]], gap=1.5),
   *PAIR(N_BO, "وما تنساش", None, "man", "الدوسي ديالي", "green"),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من عبد الله"),
   PPL("السؤال الأول، من عبد الله", "السؤال التاني، من خديجة", ["elder", "clerk"], [(0, "نمشي للبوسطة؟", 0.8, "blue"), (1, "لا · أوتوماتيك", 4.0, "green")]),
   PPL("السؤال التاني، من خديجة", "السؤال التالت، من مصطفى", ["hijab", "clerk"], [(0, "الإيزي 9.800", 0.8, "blue"), (1, "فوق بأربعة أورو", 5.0, "red")]),
   PPL("السؤال التالت، من مصطفى", "السؤال الرابع، من سعيدة", ["worker", "clerk"], [(0, "ربعة ولاد", 0.8, "blue"), (1, "داخل", 3.5, "green")]),
   PPL("السؤال الرابع، من سعيدة", "السؤال الخامس، من ياسين", ["woman", "clerk"], [(0, "باسم راجلي", 0.8, "blue"), (1, "ماشي مشكل", 4.5, "green")]),
   PPL("السؤال الخامس، من ياسين", "السؤال السادس، من نجاة", ["man", "clerk"], [(0, "بيرميسو الخدمة", 0.8, "blue"), (1, "الإيزي والكونطرا", 4.0, "green")]),
   PPL("السؤال السادس، من نجاة", "السؤال السابع، من إدريس", ["girl", "clerk"], [(0, "الضو مع الكرا", 0.8, "blue"), (1, "ما كيوصلكش", 4.0, "red")]),
   dict(k="big", text="204,40 €", sub="فالعام · كثر من 4", at="السؤال السابع، من إدريس", until="السؤال التامن، من هند"),
   *PAIR(MED_ONLY, "السؤال التامن، من هند", "السؤال التاسع، من سفيان", "hijab", "حصة صغيرة؟ صرح", "green"),
   PPL("السؤال التاسع، من سفيان", "السؤال العاشر، من لطيفة", ["man", "clerk"], [(0, "الضو بلاش؟", 0.8, "blue"), (1, "خصم برك", 3.0, "gold")]),
   PPL("السؤال العاشر، من لطيفة", "السؤال الحداش، من عمر", ["woman", "clerk"], [(0, "شركة عيطات ليا", 0.8, "blue"), (1, "ما تصدقش", 4.5, "red")]),
   dict(k="icons", at="السؤال الحداش، من عمر", until="السؤال الطناش، من زينب", box=ICB, cols=3,
        items=[["bolt", "الضو", "green"], ["droplet", "الما", "green"], ["trash", "الطاري", "green"]], gap=1.5),
   PPL("السؤال الطناش، من زينب", "السؤال الربعطاش، من رضوان", ["girl", "doctor"], [(0, "آلة الأكسجين", 0.8, "blue"), (1, "بلا إيزي", 4.0, "green")]),
   PPL("السؤال الربعطاش، من رضوان", "السؤال الخمسطاش، من مريم", ["elder", "clerk"], [(0, "الكارطا أكيستي", 0.8, "blue"), (1, "لا", 4.0, "green")]),
   PPL("السؤال الخمسطاش، من مريم", "السؤال التلطاش، من حسن", ["woman", "clerk"], [(0, "فوق العتبة؟", 0.8, "blue"), (1, "ما كيتجددش", 4.0, "gold")]),
   dict(k="calendar", at="السؤال التلطاش، من حسن", until=None, box=WIDE, day=1, month=1, sub="دير الإيزي فيناير"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: شوف الإيزي"),
   dict(k="rows", at="واحد: شوف الإيزي", until="ستة: قرا التصريح", y=210, gap=110, size=42, rows=[
     ("الإيزي تحت العتبة", "1", "واحد: شوف الإيزي"),
     ("السمية فالفاتورة", "2", "جوج: شوف الفاتورة"),
     ("الاستعمال ديال الدار", "3", "تلاتة: شوف الاستعمال"),
     ("الإيزي فيناير", "4", "ربعة: جدد الإيزي"),
     ("الدار والكونطو فالمغرب", "5", "خمسة: صرح بالدار"),
   ]),
   dict(k="rows", at="ستة: قرا التصريح", until="علاش هاد اللائحة مهمة", y=210, gap=110, size=42, rows=[
     ("قرا التصريح", "6", "ستة: قرا التصريح"),
     ("ما تخلص حتى واحد", "7", "سبعة: ما تخلص"),
     ("سطر الخصم", "8", "تمنية: شوف السطر"),
     ("الشركة · الباترونا", "9", "تسعة: إلى ما وصلش"),
     ("البونوس الصحي", "10", "وعشرة: إلى كان"),
   ]),
   PPL("علاش هاد اللائحة مهمة", "ونعاودو الحالات", ["man", "hijab"], [(0, "دقيقة ديال التحقق", 3.0, "green")]),
   dict(k="map", at="ونعاودو الحالات", until="يوسف ونادية فـبولونيا، مية", box=BIGMAP, **N_5),
   dict(k="cards", at="يوسف ونادية فـبولونيا، مية", until="والأرقام المهمة", box=WIDE, cols=3,
        cards=[["user", "فاطمة", "146 €"], ["users", "يوسف ونادية", "186,15 €"], ["users", "كريم وسلمى", "204,40 €"]], gap=1.5),
   dict(k="cards", at="والأرقام المهمة", until="ونصيحة أخيرة", box=WIDE, cols=4,
        cards=[["file-text", "العتبة", "9.796 €"], ["users", "4 ولاد", "20.000 €"], ["droplet", "الما", "50 l"], ["trash", "الطاري", "25%"]], gap=2.0),
   dict(k="calendar", at="ونصيحة أخيرة", until="وتذكر بلي الأرقام", box=WIDE, day=1, month=1, sub="تذكير فالتيليفون: الإيزي"),
   dict(k="warn", text="الأرقام كتبدل كل عام · شوف ARERA ولا الكاف", at="وتذكر بلي الأرقام", until="ونتا، واش البونوس", y=600),
   PPL("ونتا، واش البونوس", "سيفي هاد الفيديو", ["man", "woman"], [(0, "إيه", 2.0, "green"), (1, "لا", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وابوني فالقناة", ["girl", "elder"], [(0, "صيفطو للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وابوني فالقناة", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("بونوس الضو والغاز 2026", (236, 196, 96)), "الإيزي تحت 9.796 أورو", "بلا طلب · والدار فالمغرب"],
  num="204 €", numsub="حتى · الضو فالعام",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
