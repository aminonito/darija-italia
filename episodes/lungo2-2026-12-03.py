import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-03-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-03-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-03-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
T["C"] = T["C"].replace(" وإلى شي واحد قال ليك عطيني الفلوس ونجيب ليك الكارطا، راه كيكذب عليك.", "")  # troncato dal TTS: tagliato a 172,7 s

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · INPS scheda Carta acquisti · MEF 2/1/2026"
S_REQ = "INPS scheda Carta acquisti (agg. 30/12/2025) · InformazioneFiscale 7/1/2026 · Sky TG24 5/1/2026 · Money.it 12/1/2026 · Adiconsum 14/1/2026 · calcoli nostri"
S_DOC = "INPS scheda Carta acquisti · InformazioneFiscale 7/1/2026 · Sky TG24 5/1/2026 · Money.it 12/1/2026 · Adiconsum 14/1/2026"
S_MA = "INPS scheda Carta acquisti · Min. Lavoro ISEE · CGN/InvestireOggi (immobili esteri) · Fiscomania (conti esteri) · Money.it 12/1/2026"
S_PASSI = "INPS scheda Carta acquisti · InformazioneFiscale 7/1/2026 · Money.it 12/1/2026 · Adiconsum 14/1/2026 · calcoli nostri"
S_CASI = "Money.it 12/1/2026 · INPS news Carta Dedicata a te 24/9/2026 · QuiFinanza 19/10/2026 · ARERA (bonus sociale) · INPS scheda Carta acquisti"
S_ERR = "INPS scheda Carta acquisti · Sky TG24 5/1/2026 · Money.it 12/1/2026 · Adiconsum 14/1/2026 · calcoli nostri"
S_QA = "Fonti dei capitoli 02-07 · INPS · Money.it · Sky TG24 · InformazioneFiscale · Adiconsum"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_BM = dict(view="med", hl=["ITA", "MAR"], route=["Beni Mellal", "Torino", "plane"], pins=["Beni Mellal", "Torino"], labels=False)
MED_NA = dict(view="med", hl=["ITA", "MAR"], route=["Nador", "Milano", "plane"], pins=["Nador", "Milano"], labels=False)
MED_CA = dict(view="med", hl=["ITA", "MAR"], route=["Milano", "Casablanca", "plane"], pins=["Casablanca", "Milano"], labels=False)
MED_ONLY = dict(view="med", hl=["ITA", "MAR"], pins=["Casablanca"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_4 = dict(view="north", pins=["Torino", "Milano", "Bologna", "Brescia"], labels=False)
IT_4 = dict(view="italy", pins=["Torino", "Roma", "Napoli", "Palermo"], labels=False)

MOD_ROWS = ["DATI DEL RICHIEDENTE", "RESIDENZA / INDIRIZZO", "ATTESTAZIONE ISEE", "REDDITI (OVER 65)", "DICHIARAZIONI PATRIMONIO", "FIRMA"]
MOD_TAGS = ["06 · DATI", "05 · RESIDENZA", "04 · ISEE", "03 · REDDITI", "02 · PATRIMONIO", "01 · FIRMA"]
def MOD(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="MODULO CARTA ACQUISTI 2026", rows=MOD_ROWS,
                focus=focus, tag=MOD_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · شكون عندو الحق", src=S_HOME, items=[
   dict(k="head", text="الكارطا أكيستي 2026", at=0.2, until="هادي كارطا ديال الأداء", sub="Carta acquisti · guida pratica"),
   dict(k="big", text="80 €", sub="كل جوج شهور", at="هادي كارطا ديال الأداء", until="يعني أربعين أورو فالشهر"),
   dict(k="cards", at="يعني أربعين أورو فالشهر", until="إلى ما زال ما مشترك", box=WIDE, cols=3,
        cards=[["calendar", "فالشهر", "40 €"], ["credit-card", "كل جوج شهور", "80 €"], ["coin-euro", "فالعام", "480 €"]], gap=2.0),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شكون اللي عندو الحق فيها", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   PPL("شكون اللي عندو الحق فيها", "الفئة الأولى", ["elder", "hijab"], [(0, "شكون عندو الحق؟", 0.6, "blue")]),
   dict(k="cards", at="الفئة الأولى", until="والشرط الكبير للجوج", box=WIDE, cols=2,
        cards=[["user", "الكبار", "65 anni e oltre"], ["users", "الدراري الصغار", "sotto i 3 anni"]], gap=4.0),
   dict(k="big", text="8.230,81 €", sub="الإيزي · العتبة ديال هاد العام", at="والشرط الكبير للجوج", until="وخلي فبالك"),
   dict(k="icons", at="وخلي فبالك", until="بزاف ديال الناس كيسولونا", box=ICB, cols=4,
        items=[["shopping-cart", "الماكلة", "green"], ["pill", "الفارماسيا", "green"], ["bolt", "الضو والغاز", "green"], ["x", "الكاش", "red"]], gap=2.5),
   dict(k="vs", at="بزاف ديال الناس كيسولونا", until="باش يكون الكلام واضح", box=VSB,
        right=dict(title="الكارطا أكيستي", value="80 €", sub="طلب فالبوسطة", icon="mail", color="green"),
        left=dict(title="ديديكاطا أ تي", value="500 €", sub="بلا طلب", icon="building-bank", color="gold"), gap=4.0),
   dict(k="map", at="باش يكون الكلام واضح", until="الحالة الأولى: الحاج أحمد", box=BIGMAP, **N_4),
   *PAIR(N_TO, "الحالة الأولى: الحاج أحمد", "الحالة التانية: الحاجة فاطنة", "elder", "أحمد · طورينو"),
   *PAIR(N_BO, "الحالة التانية: الحاجة فاطنة", "الحالة التالتة: عبد القادر", "hijab", "فاطنة · بولونيا"),
   *PAIR(N_MI, "الحالة التالتة: عبد القادر", "والحالة الرابعة: نادية", "elder", "عبد القادر · ميلانو", "blue"),
   *PAIR(N_BS, "والحالة الرابعة: نادية", "فهاد الدليل غادي نشوفو", "hijab", "نادية · بريشا", "green"),
   dict(k="steps", at="فهاد الدليل غادي نشوفو", until="الرابع: المغرب", box=MID, steps=[
     ["شكون عندو الحق", "01"], ["الشروط والأرقام", "02"], ["الوراق", "03"]], gap=2.5, check_after=999),
   dict(k="map", at="الرابع: المغرب", until="الخامس: الخطوات", box=BIGMAP, **MED_BM),
   dict(k="steps", at="الخامس: الخطوات", until="وقبل ما نبداو", box=MID, steps=[
     ["الخطوات والفلوس", "05"], ["حالات خاصة", "06"], ["الأخطاء", "07"], ["سؤال وجواب", "08"], ["اللائحة", "09"]], gap=1.6, check_after=999),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية ولا مالية", at="وقبل ما نبداو", until="التانية: سيفي", y=600),
   PPL("التانية: سيفي", None, ["girl", "elder"], [(0, "سيفي الفيديو", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط والأرقام", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط والأرقام", at=0.1, until="الشرط الأول: الجنسية"),
   dict(k="cards", at="الشرط الأول: الجنسية", until="يعني إلى كان عندك غير", box=WIDE, cols=2,
        cards=[["id", "إيطالي", "cittadino italiano"], ["world", "أوروبي", "cittadino UE"], ["certificate", "الكارطا ديال الإقامة", "UE lungo periodo"], ["heart", "الحماية", "rifugiati / protezione"]], gap=2.5),
   dict(k="vs", at="يعني إلى كان عندك غير", until="الشرط التاني: السكنى", box=VSB,
        right=dict(title="الكارطا ديال الإقامة", value="إيه", sub="lungo periodo", icon="check", color="green"),
        left=dict(title="بيرميسو جوج سنين", value="لا", sub="lavoro / famiglia", icon="x", color="red"), gap=3.0),
   dict(k="map", at="الشرط التاني: السكنى", until="الشرط التالت: الإيزي", box=BIGMAP, **IT_4),
   dict(k="big", text="8.230,81 €", sub="الإيزي · كبار ودراري", at="الشرط التالت: الإيزي", until="فالعام اللي فات"),
   dict(k="bars", at="فالعام اللي فات", until="الشرط الرابع، غير للكبار", box=BARB,
        bars=[["العام اللي فات", 8117.17, "8.117,17 €", "blue"], ["هاد العام", 8230.81, "8.230,81 €", "green"]]),
   dict(k="vs", at="الشرط الرابع، غير للكبار", until="دابا نحسبو مع الحالات", box=VSB,
        right=dict(title="من 65 حتى 70", value="8.230,81 €", sub="المدخول فالعام", icon="user", color="blue"),
        left=dict(title="فوق 70", value="10.974,42 €", sub="المدخول فالعام", icon="user", color="gold"), gap=5.0),
   *PAIR(N_TO, "الحاج أحمد، سبعة وستين", "الحاجة فاطنة، تنين وسبعين", "elder", "7.670 €", "green"),
   dict(k="vs", at="الحاجة فاطنة، تنين وسبعين", until="وعبد القادر، ستة وستين", box=VSB,
        right=dict(title="فاطنة · 72", value="10.140 €", sub="تحت 10.974,42", icon="check", color="green"),
        left=dict(title="لو كانت 66", value="فوق", sub="العتبة 8.230,81", icon="x", color="red"), gap=6.0),
   *PAIR(N_MI, "وعبد القادر، ستة وستين", "إذن باش تفهم", "elder", "9.100 €", "red"),
   dict(k="cards", at="إذن باش تفهم", until="الشرط الخامس: الممتلكات", box=WIDE, cols=2,
        cards=[["user", "الكبار", "ISEE + redditi"], ["users", "الدراري", "solo ISEE"]], gap=2.5),
   dict(k="icons", at="الشرط الخامس: الممتلكات", until="وما خاصكش تكون عندك أكثر من دار", box=ICB, cols=3,
        items=[["bolt", "عداد واحد ديال الضو", "blue"], ["flame", "جوج ديال الغاز", "gold"], ["car", "جوج طوموبيلات", "green"]], gap=2.0),
   dict(k="cards", at="وما خاصكش تكون عندك أكثر من دار", until="وللكبار كاين شرط أخير", box=WIDE, cols=3,
        cards=[["home", "دار وحدة للسكنى", "quota 25%"], ["building-store", "محل", "quota 10%"], ["pig-money", "البنك والادخار", "max 15.000 €"]], gap=3.0),
   dict(k="warn", text="ماشي فدار العجزة على حساب الدولة", at="وللكبار كاين شرط أخير", until="هادو هوما الشروط", y=600),
   dict(k="hub", at="هادو هوما الشروط", until=None, box=HUBB, center=["clipboard-check", "الشروط"],
        items=[["certificate", "البيرميسو", "blue"], ["home", "الريزيدينسا", "green"], ["file-text", "الإيزي", "gold"], ["coin-euro", "المدخول", "red"]], gap=0.5),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق فإيطاليا", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق فإيطاليا", at=0.1, until="الخبر المزيان: الطلب فابور"),
   dict(k="big", text="0 €", sub="الطلب فابور", at="الخبر المزيان: الطلب فابور", until="الورقة الأولى"),
   dict(k="cards", at="الورقة الأولى", until="كتلقاهم فالبوسطة", box=WIDE, cols=2,
        cards=[["user", "فوق 65", "modulo over 65"], ["users", "تحت 3 سنين", "modulo minori di 3 anni"]], gap=3.0),
   dict(k="hub", at="كتلقاهم فالبوسطة", until="وانتبه: فألفين", box=HUBB, center=["file-text", "الموديل"],
        items=[["mail", "البوسطة", "blue"], ["building-bank", "الإينبس", "green"], ["coin-euro", "الاقتصاد", "gold"], ["briefcase", "الشغل", "red"]], gap=1.5),
   dict(k="warn", text="غير الموديل الجديد ديال هاد العام", at="وانتبه: فألفين", until="الورقة التانية", y=600),
   PPL("الورقة التانية", "الورقة التالتة", ["elder", "clerk"], [(0, "الباسبور ديالي", 1.0, "gold"), (1, "الأصل والفوطوكوبي", 3.5, "blue")]),
   dict(k="hub", at="الورقة التالتة", until="وباش تدير الإيزي", box=HUBB, center=["file-text", "الإيزي"],
        items=[["building-bank", "الكاف", "blue"], ["home", "الكوموني", "green"], ["world", "الموقع", "gold"], ["users", "الباترونا", "red"]], gap=1.5),
   dict(k="cards", at="وباش تدير الإيزي", until="وإلى كان شي واحد غادي يمشي", box=WIDE, cols=3,
        cards=[["id", "الوثائق", "codici fiscali"], ["report-money", "المداخيل", "redditi"], ["key", "الكرا", "contratto affitto"],
               ["credit-card", "الكونطويات", "conti e carte"], ["car", "الطوموبيلات", "veicoli"], ["home", "المغرب", "immobili all'estero"]], gap=2.0),
   PPL("وإلى كان شي واحد غادي يمشي", "دابا كيفاش تعمر", ["man", "elder"], [(0, "الوثيقة ديالي معايا", 1.0, "green")]),
   dict(k="head", text="كيفاش تعمر الموديل", at="دابا كيفاش تعمر", until="الجزء الأول", sub="Modulo Carta acquisti 2026"),
   MOD(0, "الجزء الأول", "الجزء التاني"),
   MOD(1, "الجزء التاني", "الجزء التالت"),
   MOD(2, "الجزء التالت", "الجزء الرابع"),
   MOD(3, "الجزء الرابع", "الجزء الخامس"),
   MOD(4, "الجزء الخامس", "والجزء السادس"),
   MOD(5, "والجزء السادس", "وهنا نقطة مهمة"),
   dict(k="warn", text="تصريح تحت المسؤولية ديالك", at="وهنا نقطة مهمة", until="وإلى عندك مشكل فالقراية", y=600),
   PPL("وإلى عندك مشكل فالقراية", "وللدراري تحت تلت سنين", ["elder", "clerk"], [(0, "عاوني نقرا", 1.0, "gold"), (1, "مرحبا", 3.0, "green")]),
   *PAIR(N_BS, "وللدراري تحت تلت سنين", "ونصيحة عملية", "hijab", "الكارطا باسمي", "green"),
   dict(k="icons", at="ونصيحة عملية", until="وجوج ديال الحوايج", box=ICB, cols=2,
        items=[["camera", "صور الوراق", "blue"], ["receipt", "النسخة ديال الطلب", "gold"]], gap=3.0),
   dict(k="vs", at="وجوج ديال الحوايج", until=None, box=VSB,
        right=dict(title="البوسطة", value="فابور", sub="gratuito", icon="mail", color="green"),
        left=dict(title="الوسيط", value="لا", sub="ما تخلصش", icon="x", color="red"), gap=3.0),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الدار والبانسيون فالمغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="الدار والبانسيون فالمغرب", at=0.1, until="نبداو بالإيزي"),
   dict(k="hub", at="نبداو بالإيزي", until="يعني إلى عندك دار فالمغرب", box=HUBB, center=["file-text", "الإيزي"],
        items=[["report-money", "المداخيل", "blue"], ["home", "الديور", "gold"], ["credit-card", "الكونطويات", "green"], ["pig-money", "الادخار", "red"]], gap=1.5),
   dict(k="map", at="يعني إلى عندك دار فالمغرب", until="علاش هادشي مهم", box=BIGMAP, **MED_ONLY),
   dict(k="big", text="8.230 €", sub="عتبة صغيرة بزاف", at="علاش هادشي مهم", until="وإلى ما صرحتيش بيها"),
   dict(k="warn", text="إيزي غالطة · ممكن يطلبو ترجع الفلوس", at="وإلى ما صرحتيش بيها", until="المثال ديالنا", y=600),
   dict(k="map", at="المثال ديالنا", until="ونصيحة: قبل ما تمشي", box=L_BOX, **MED_BM),
   dict(k="people", at="المثال ديالنا", until="ونصيحة: قبل ما تمشي", box=R_BOX, people=["elder"],
        say=[dict(who=0, text="حصة فدار بني ملال", at=1.0, bg="gold")]),
   dict(k="steps", at="ونصيحة: قبل ما تمشي", until="الحاجة التانية: الشرط", box=MID, steps=[
     ["المساحة ديال الدار", "1"], ["الحصة ديالك", "2"], ["الكونطو فآخر العام", "3"]], gap=2.5, check_after=999),
   dict(k="vs", at="الحاجة التانية: الشرط", until="الحاجة التالتة: البانسيون", box=VSB,
        right=dict(title="دار فإيطاليا", value="1", sub="للسكنى", icon="home", color="blue"),
        left=dict(title="دار فالمغرب", value="؟", sub="سول الباترونا", icon="home", color="gold"), gap=3.0),
   dict(k="cards", at="الحاجة التالتة: البانسيون", until="المثال: الحاجة فاطنة", box=WIDE, cols=2,
        cards=[["building-bank", "الضمان الاجتماعي", "CNSS"], ["building-bank", "الصندوق المغربي للتقاعد", "CMR"]], gap=2.0),
   dict(k="bars", at="المثال: الحاجة فاطنة", until="الحاجة الرابعة: البيرميسو", box=BARB,
        bars=[["البانسيون الإيطالية", 10140, "10.140 €", "blue"], ["العتبة فوق 70", 10974.42, "10.974,42 €", "gold"]]),
   dict(k="icons", at="الحاجة الرابعة: البيرميسو", until="والحاجة الخامسة", box=ICB, cols=3,
        items=[["x", "القنصلية", "red"], ["x", "الترجمة", "red"], ["certificate", "الكارطا ديال الإقامة", "green"]], gap=2.5),
   dict(k="map", at="والحاجة الخامسة", until="إلى عجبك هاد الشرح", box=L_BOX, **MED_CA),
   dict(k="icons", at="والحاجة الخامسة", until="إلى عجبك هاد الشرح", box=R_BOX, cols=1,
        items=[["shopping-cart", "إيطاليا: إيه", "green"], ["x", "المغرب: لا", "red"]], gap=3.0),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والفلوس", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والفلوس", at=0.1, until="الخطوة الأولى"),
   PPL("الخطوة الأولى", "الخطوة التانية", ["man", "office"], [(0, "ما عندي إيزي", 1.0, "red"), (1, "دير الدي إس أو", 3.5, "green")]),
   dict(k="big", text="2026", sub="الموديل الجديد", at="الخطوة التانية", until="الخطوة التالتة"),
   *PAIR(N_TO, "الخطوة التالتة", "الخطوة الرابعة", "clerk", "ها النسخة ديالك", "green"),
   dict(k="icons", at="الخطوة الرابعة", until="الخطوة الخامسة", box=ICB, cols=2,
        items=[["building-bank", "الإينبس كيشوف", "blue"], ["mail", "البرية للدار", "gold"]], gap=4.0),
   dict(k="cards", at="الخطوة الخامسة", until="والخبر المزيان: الكارطا", box=WIDE, cols=3,
        cards=[["mail", "البرية", "lettera"], ["receipt", "النسخة", "copia domanda"], ["id", "الوثيقة", "documento"]], gap=2.0),
   dict(k="big", text="80 €", sub="ديجا فالكارطا من نهار الطلب", at="والخبر المزيان: الكارطا", until="الخطوة السادسة"),
   dict(k="calendar", at="الخطوة السادسة", until="شحال كتاخد ديال الوقت", box=WIDE, day=31, month=12, sub="الإيزي كتسالي · جددها فيناير"),
   PPL("شحال كتاخد ديال الوقت", "دابا نحسبو الفلوس", ["elder", "clerk"], [(0, "فوقاش الجواب؟", 1.0, "gold"), (1, "جيب النسخة", 5.0, "blue")]),
   dict(k="bars", at="دابا نحسبو الفلوس", until="وللحاجة فاطنة", box=BARB,
        bars=[["جوج شهور", 80, "80 €", "blue"], ["العام", 480, "480 €", "green"], ["خمس سنين", 2400, "2.400 €", "gold"]]),
   dict(k="vs", at="وللحاجة فاطنة", until="وبالنسبة لنادية", box=VSB,
        right=dict(title="بانسيون ديال شهر", value="780 €", sub="فاطنة", icon="user", color="blue"),
        left=dict(title="الكارطا فالعام", value="480 €", sub="60%", icon="credit-card", color="green"), gap=3.0),
   *PAIR(N_BS, "وبالنسبة لنادية", "إلى طلبو دابا", "hijab", "حتى مارس 2029", "gold"),
   dict(k="big", text="1.040 €", sub="تقريبا · إلى طلبو دابا", at="إلى طلبو دابا", until="واليوم، من تلاتة"),
   dict(k="calendar", at="واليوم، من تلاتة", until=None, box=WIDE, day=31, month=12, sub="بقاو 28 يوم"),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="الحالة الأولى"),
   *PAIR(N_MI, "الحالة الأولى", "إذن نصيحة لكل واحد", "elder", "نستنى السبعين", "gold"),
   dict(k="big", text="70", sub="عاود حسب", at="إذن نصيحة لكل واحد", until="الحالة التانية"),
   dict(k="steps", at="الحالة التانية", until="الحالة التالتة", box=MID, steps=[
     ["الإيزي طلعات", "1"], ["الكارطا كتوقف", "2"], ["طلب جديد", "3"]], gap=3.5, check_after=999),
   dict(k="vs", at="الحالة التالتة", until="الحالة الرابعة", box=VSB,
        right=dict(title="أكيستي", value="80 €", sub="كل جوج شهور", icon="credit-card", color="green"),
        left=dict(title="ديديكاطا أ تي", value="500 €", sub="ما كيتجمعوش", icon="x", color="red"), gap=3.0),
   PPL("الحالة الرابعة", "الحالة الخامسة", ["woman", "office"], [(0, "والأدي؟", 1.0, "blue"), (1, "سول الباترونا", 4.0, "gold")]),
   dict(k="hub", at="الحالة الخامسة", until="اللي هي تسعود", box=HUBB, center=["file-text", "الإيزي"],
        items=[["credit-card", "الكارطا", "green"], ["bolt", "الضو", "gold"], ["flame", "الغاز", "red"], ["droplet", "البونوس", "blue"]], gap=1.5),
   dict(k="big", text="9.796 €", sub="البونوس ديال الفواتير · كيجي بوحدو", at="اللي هي تسعود", until="الحالة السادسة"),
   PPL("الحالة السادسة", "الحالة السابعة", ["child", "hijab"], [(1, "كمل تلت سنين", 1.0, "gold")]),
   PPL("الحالة السابعة", "الحالة التامنة", ["elder", "man"], [(1, "نمشي بلاصتك", 1.0, "green")]),
   dict(k="icons", at="الحالة التامنة", until="الحالة التاسعة", box=ICB, cols=4,
        items=[["x", "الكاش", "red"], ["shopping-cart", "الحانوت", "green"], ["pill", "الفارماسيا", "green"], ["percentage", "الخصم", "gold"]], gap=2.5),
   dict(k="map", at="الحالة التاسعة", until="الحالة العاشرة", box=BIGMAP, **IT_4),
   PPL("الحالة العاشرة", "الحالة الحداش", ["elder", "hijab"], [(0, "جوج كارطات؟", 1.0, "blue"), (1, "سول البوسطة", 4.0, "gold")]),
   dict(k="map", at="الحالة الحداش", until="والقاعدة العامة", box=BIGMAP, **MED_CA),
   dict(k="hub", at="والقاعدة العامة", until=None, box=HUBB, center=["clipboard-check", "شوف الشروط"],
        items=[["coin-euro", "المدخول", "gold"], ["home", "الدار", "blue"], ["users", "العائلة", "green"]], gap=0.8),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء", at=0.1, until="الخطأ الأول"),
   dict(k="big", text="2026", sub="الموديل الجديد برك", at="الخطأ الأول", until="الخطأ التاني"),
   dict(k="calendar", at="الخطأ التاني", until="الخطأ التالت", box=WIDE, day=31, month=12, sub="الإيزي القديمة كتسالي"),
   dict(k="map", at="الخطأ التالت", until="الخطأ الرابع", box=BIGMAP, **MED_NA),
   dict(k="cards", at="الخطأ الرابع", until="الخطأ الخامس", box=WIDE, cols=3,
        cards=[["briefcase", "الخدمة", "lavoro"], ["users", "العائلة", "famiglia"], ["certificate", "الكارطا", "lungo periodo"]], focus=2, focus_at=4.0, gap=1.0),
   dict(k="vs", at="الخطأ الخامس", until="الخطأ السادس", box=VSB,
        right=dict(title="تلطاش ديال الشهور", value="7.670 €", sub="صحيح", icon="check", color="green"),
        left=dict(title="طناش ديال الشهور", value="7.080 €", sub="غالط", icon="x", color="red"), gap=3.0),
   dict(k="icons", at="الخطأ السادس", until="الخطأ السابع", box=ICB, cols=2,
        items=[["mailbox", "السمية فالبواط", "gold"], ["home", "العنوان الجديد", "blue"]], gap=3.0),
   dict(k="cards", at="الخطأ السابع", until="الخطأ التامن", box=WIDE, cols=3,
        cards=[["credit-card", "أكيستي", "80 €"], ["credit-card", "ديديكاطا", "500 €"], ["credit-card", "الأدي", "ADI"]], gap=1.5),
   PPL("الخطأ التامن", "الخطأ التاسع", ["office", "elder"], [(0, "عطيني الفلوس", 1.0, "red"), (1, "لا، فابور", 3.5, "green")]),
   dict(k="warn", text="الكارطا باسمك · للعائلة ديالك", at="الخطأ التاسع", until="الخطأ العاشر", y=600),
   PPL("الخطأ العاشر", "الخطأ الحداش", ["elder", "clerk"], [(1, "سول قبل ما توقع", 1.0, "gold")]),
   dict(k="big", text="480 €", sub="فالعام · كل شهر كيضيع", at="الخطأ الحداش", until="الخطأ الطناش"),
   dict(k="icons", at="الخطأ الطناش", until="ودابا، شنو تدير", box=ICB, cols=3,
        items=[["trending-up", "المدخول", "gold"], ["users", "العائلة", "blue"], ["home", "الدار", "green"]], gap=2.0),
   PPL("ودابا، شنو تدير", "أولا:", ["man"], [(0, "ترفض الطلب؟", 0.5, "red")]),
   dict(k="steps", at="أولا:", until="وتذكر: الكارطا", box=MID, steps=[
     ["سول البوسطة", "1"], ["اعرف السبب", "2"], ["صحح الإيزي", "3"], ["تسنى الكارطا ديال الإقامة", "4"], ["الباترونا", "5"]], gap=8.0, check_after=999),
   dict(k="big", text="حق ديالك", sub="إلى كانت الشروط كاملة", at="وتذكر: الكارطا", until=None),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من سعيد"),
   PPL("السؤال الأول، من سعيد", "السؤال التاني، من خديجة", ["man", "elder"], [(0, "بيرميسو جوج سنين؟", 1.0, "blue"), (1, "لا", 6.0, "red")]),
   PPL("السؤال التاني، من خديجة", "السؤال التالت، من رشيد", ["hijab", "clerk"], [(0, "نعاود كل عام؟", 1.0, "blue"), (1, "غير الإيزي", 5.0, "green")]),
   dict(k="big", text="80 €", sub="كل جوج شهور · 480 فالعام", at="السؤال التالت، من رشيد", until="السؤال الرابع، من سلمى"),
   PPL("السؤال الرابع، من سلمى", "السؤال الخامس، من مصطفى", ["girl", "clerk"], [(0, "نخرج الكاش؟", 1.0, "blue"), (1, "لا", 3.5, "red")]),
   dict(k="map", at="السؤال الخامس، من مصطفى", until="السؤال السادس، من نوال", box=BIGMAP, **MED_NA),
   PPL("السؤال السادس، من نوال", "السؤال السابع، من عبد الله", ["hijab", "man"], [(0, "شكون يطلب؟", 1.0, "blue"), (1, "نسولو فالبوسطة", 6.0, "gold")]),
   PPL("السؤال السابع، من عبد الله", "السؤال التامن، من حنان", ["elder"], [(0, "كاين آخر أجل؟", 1.0, "blue")]),
   PPL("السؤال التامن، من حنان", "السؤال التاسع، من يونس", ["woman", "clerk"], [(0, "أونلاين؟", 1.0, "blue"), (1, "البوسطة", 4.0, "green")]),
   dict(k="icons", at="السؤال التاسع، من يونس", until="السؤال العاشر، من زهرة", box=ICB, cols=2,
        items=[["percentage", "الخصم", "gold"], ["pill", "الفارماسيا", "green"]], gap=3.0),
   PPL("السؤال العاشر، من زهرة", "السؤال الحداش، من حمزة", ["elder", "clerk"], [(0, "ضاعت ليا", 1.0, "red"), (1, "بلوكيها دغيا", 4.0, "gold")]),
   dict(k="map", at="السؤال الحداش، من حمزة", until="السؤال الطناش، من ليلى", box=BIGMAP, **MED_CA),
   PPL("السؤال الطناش، من ليلى", "السؤال التلطاش، من إدريس", ["girl", "hijab"], [(0, "والبونوس ديال الضو؟", 1.0, "blue")]),
   dict(k="vs", at="السؤال التلطاش، من إدريس", until="وإلى عندك سؤال آخر", box=VSB,
        right=dict(title="المدخول", value="10.000 €", sub="تحت العتبة", icon="check", color="green"),
        left=dict(title="الإيزي", value="9.000 €", sub="فوق 8.230,81", icon="x", color="red"), gap=4.0),
   PPL("وإلى عندك سؤال آخر", None, ["man", "hijab"], [(0, "كتب فالكومونتير", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: شوف العمر"),
   dict(k="rows", at="واحد: شوف العمر", until="ستة: شوف الممتلكات", y=210, gap=110, size=42, rows=[
     ("العمر ولا الولد الصغير", "1", "واحد: شوف العمر"),
     ("الكارطا ديال الإقامة", "2", "جوج: شوف البيرميسو"),
     ("الريزيدينسا والعنوان", "3", "تلاتة: شوف الريزيدينسا"),
     ("الإيزي والمغرب", "4", "ربعة: دير الإيزي"),
     ("المدخول على تلطاش", "5", "خمسة: حسب المدخول"),
   ]),
   dict(k="rows", at="ستة: شوف الممتلكات", until="وكلمة مهمة", y=210, gap=110, size=42, rows=[
     ("الممتلكات", "6", "ستة: شوف الممتلكات"),
     ("الموديل الجديد", "7", "سبعة: جيب الموديل"),
     ("البوسطة والنسخة", "8", "تمنية: سير للبوسطة"),
     ("البرية والكارطا", "9", "تسعة: تسنى البرية"),
     ("الإيزي فيناير", "10", "وعشرة: فيناير"),
   ]),
   PPL("وكلمة مهمة", "ونعاودو الحالات", ["man", "elder"], [(0, "نمشي معاك للبوسطة", 6.0, "green")]),
   dict(k="map", at="ونعاودو الحالات", until="الحاج أحمد فـطورينو", box=BIGMAP, **N_4),
   *PAIR(N_TO, "الحاج أحمد فـطورينو", "الحاجة فاطنة فـبولونيا", "elder", "نصرح بالحصة", "green"),
   *PAIR(N_BO, "الحاجة فاطنة فـبولونيا", "عبد القادر فـميلانو", "hijab", "فوق السبعين", "green"),
   *PAIR(N_MI, "عبد القادر فـميلانو", "ونادية ويوسف فـبريشا", "elder", "نستنى ونعاود", "gold"),
   *PAIR(N_BS, "ونادية ويوسف فـبريشا", "والأرقام المهمة", "hijab", "الطلب دابا", "green"),
   dict(k="cards", at="والأرقام المهمة", until="وتذكر بلي الأرقام", box=WIDE, cols=2,
        cards=[["credit-card", "كل جوج شهور", "80 €"], ["calendar", "فالعام", "480 €"], ["file-text", "الإيزي", "8.230,81 €"], ["coin-euro", "المدخول فوق 70", "10.974,42 €"]], gap=2.0),
   dict(k="warn", text="الأرقام والموديلات كتبدل كل عام", at="وتذكر بلي الأرقام", until="ونتا، عندك شي واحد", y=600),
   PPL("ونتا، عندك شي واحد", "سيفي هاد الفيديو", ["man", "woman"], [(0, "إيه", 2.0, "green"), (1, "لا", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وابوني فالقناة", ["girl", "elder"], [(0, "صيفطو للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وابوني فالقناة", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("الكارطا أكيستي 2026", (236, 196, 96)), "للكبار فوق 65 وللدراري الصغار", "الطلب فالبوسطة"],
  num="80 €", numsub="كل جوج شهور",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
