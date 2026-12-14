import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-14-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-14-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-14-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
# tagli dopo il controllo dell'audio (frasi troncate o saltate dal TTS): vedi sotto
# G: i paragrafi delle gaffe 11 e 12 erano finiti per errore dentro la prima frase del job; l'audio è stato rimontato
# (spostati dopo la gaffe 10), qui il testo segue l'audio finale
_g = T["G"]; _a = _g.index("والغلطة الحادية عشر"); _b = _g.index("وشنو دير إلى مشات الأمور خايبة.")
_seg = _g[_a:_b].strip(); _g = _g[:_a] + _g[_b:]
_i = _g.index("وشنو دير إلى مشات الأمور خايبة؟")
T["G"] = _g[:_i] + _seg + "\n\n" + _g[_i:]
CUTS = []
for _k, _o in CUTS:
    _cut(_k, _o)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · INPS · Agenzia Entrate · Comuni · famiglia di fantasia"
S_NASC = "Min. Giustizia (nascita) + Comune di Sassari + Money.it (3/10 giorni) · L. 91/1992 art. 4 c. 2 · Code nationalité marocaine art. 6"
S_DOC = "AGI 7/3/2025 + Altroconsumo (codice fiscale online) · InformazioneFiscale 6/5/2025 + Money.it (tessera) · D.Lgs. 286/1998 art. 31"
S_MA = "Code de la nationalité marocaine (2007) art. 6 · LesMRE (consulat.ma) · registro 25/11 e 23/11"
S_SOLDI = "INPS AUU + Money.it + OrizzonteScuola (7° mese, 120 giorni) · INPS Bonus nuovi nati + LeggiOggi + Fiscomania · registro 22/11, 2/12"
S_LAV = "INPS Guida genitorialità + Money.it 21/4/2026 + Il Fatto 14/6/2026 · dipendenti.it 16/11/2026 · INPS news 21/10/2026 + ItaliaOggi"
S_ERR = "Fonti dei capitoli 02-06 · Fiscomania (120 giorni a pena di decadenza)"
S_QA = "Fonti dei capitoli 02-06 · LeggiOggi + Fiscomania (bonus non tassato)"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_VC = dict(view="med", hl=["ITA", "MAR"], route=["Verona", "Casablanca", "plane"], pins=["Verona", "Casablanca"], labels=False)
MED_BC = dict(view="med", hl=["ITA", "MAR"], route=["Bologna", "Casablanca", "plane"], pins=["Bologna", "Casablanca"], labels=False)
MED_KH = dict(view="med", hl=["ITA", "MAR"], route=["Khouribga", "Verona", "plane"], pins=["Verona", "Khouribga"], labels=False)
MED = dict(view="med", hl=["ITA", "MAR"], pins=["Milano", "Casablanca"], labels=False)
MAROC_KH = dict(view="maroc", hl=["MAR"], pins=["Khouribga"], labels=False)
MAROC_CA = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_VR = dict(view="north", pins=["Verona"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
IT_2 = dict(view="italy", pins=["Verona", "Bologna"], labels=False)

DOC_ROWS = ["COGNOME E NOME", "DATA DI NASCITA", "LUOGO DI NASCITA", "PADRE", "MADRE"]
DOC_TAGS = ["05 · NOME", "04 · DATA", "03 · LUOGO", "02 · PADRE", "01 · MADRE"]
def DOC(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="ATTO DI NASCITA", rows=DOC_ROWS,
                focus=focus, tag=DOC_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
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
 dict(audio="A.wav", text=T["A"], chapter="01 · تزاد ليك ولد فإيطاليا", src=S_HOME, items=[
   PPL(0.2, "فين نصرح بالولادة", ["woman", "man"], [(0, "تزاد لينا ولد!", 1.0, "green"), (1, "ودابا الوراق؟", 4.0, "gold")]),
   dict(k="head", text="تزاد ليك ولد فإيطاليا: الوراق والفلوس", at="فين نصرح بالولادة", until="الكود فيسكالي واش", sub="nascita di un figlio · guida"),
   dict(k="hub", at="الكود فيسكالي واش", until="إلى ما زال ما مشترك", box=HUBB, center=["heart", "الولد الجديد"],
        items=[["file-text", "التصريح", "blue"], ["id", "الكود فيسكالي", "gold"], ["map-pin", "القنصلية", "green"], ["coin-euro", "الإينبس", "gold"]], gap=2.0),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الدليل مهم", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="steps", at="علاش هاد الدليل مهم", until="غادي نمشيو بالترتيب", box=MID, steps=[
     ["فالسبيطار", "3"], ["فالكوموني", "10"], ["البونوس والأسينيو", "120"]], gap=3.0, check_after=999),
   dict(k="cards", at="غادي نمشيو بالترتيب", until="وغادي نحسبو مع عائلة", box=WIDE, cols=3,
        cards=[["file-text", "التصريح", "02"], ["id", "وراق إيطاليا", "03"], ["map-pin", "القنصلية", "04"],
               ["coin-euro", "الفلوس", "05"], ["briefcase", "الخدمة", "06"], ["alert-triangle", "الأخطاء", "07"]], gap=1.6),
   *PAIR(N_VR, "وغادي نحسبو مع عائلة", "والواليدين ديال كريم", "woman", "سلمى وكريم · فيرونا", "blue"),
   dict(k="map", at="والواليدين ديال كريم", until="ونهار عشرين دجنبر", box=BIGMAP, **MED_KH),
   dict(k="calendar", at="ونهار عشرين دجنبر", until="وعندنا حتى عائلة تانية", box=WIDE, day=20, month=12, sub="2026 · تزاد آدم"),
   *PAIR(N_BO, "وعندنا حتى عائلة تانية", "غادي نتبعو آدم", "hijab", "نادية ويوسف · بولونيا", "gold"),
   dict(k="map", at="غادي نتبعو آدم", until="وهاد الدليل كيهم", box=BIGMAP, **IT_2),
   PPL("وهاد الدليل كيهم", "وشي حاجة مهمة من الأول", ["elder", "woman"], [(0, "سجلتو الولد؟", 1.0, "gold"), (1, "دابا نعرف", 4.0, "green")]),
   dict(k="cards", at="وشي حاجة مهمة من الأول", until="وقبل ما نبداو", box=WIDE, cols=3,
        cards=[["users", "الباترونا", "patronato"], ["building-bank", "الإينبس", "INPS"], ["home", "الكوموني", "Comune"]], gap=2.0),
   PPL("وقبل ما نبداو", None, ["girl", "man"], [(0, "سيفي الفيديو", 1.5, "green"), (1, "صيفطو للعائلة", 4.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · التصريح بالولادة", src=S_NASC, items=[
   dict(k="chapter", num="02", title="التصريح بالولادة", at=0.1, until="القاعدة بسيطة: عندك جوج طرق"),
   dict(k="vs", at="القاعدة بسيطة: عندك جوج طرق", until="شكون كيصرح؟", box=VSB,
        right=dict(title="فالسبيطار", value="3", sub="أيام من الولادة", icon="building-hospital", color="green"),
        left=dict(title="فالكوموني", value="10", sub="أيام من الولادة", icon="home", color="blue"), gap=4.0),
   dict(k="icons", at="شكون كيصرح؟", until="نحسبو مع آدم. تزاد", box=WIDE, cols=3,
        items=[["e-passport", "الباسبور", "blue"], ["id", "البيرميسو", "gold"], ["file-certificate", "ورقة السبيطار", "green"]], gap=2.0),
   *PAIR(N_VR, "نحسبو مع آدم. تزاد", "التصريح فالسبيطار حتى", "man", "قبل 30 دجنبر", "gold"),
   dict(k="steps", at="التصريح فالسبيطار حتى", until="دابا سؤال كيطرحوه", box=MID, steps=[
     ["الولادة", "20/12"], ["السبيطار", "23/12"], ["الكوموني", "30/12"]], gap=2.5, check_after=999),
   PPL("دابا سؤال كيطرحوه", "الجواب: لا", ["hijab"], [(0, "ولدي إيطالي؟", 1.0, "blue")]),
   dict(k="vs", at="الجواب: لا", until="هادشي شرحناه فدليل كامل", box=VSB,
        right=dict(title="فالولادة", value="لا", sub="ماشي أوتوماتيك", icon="x", color="red"),
        left=dict(title="فـ18 عام", value="ممكن", sub="عام واحد باش يصرح", icon="calendar", color="green"), gap=4.0),
   dict(k="text", text="الدليل ديال الجنسية للولاد · 25 نونبر", at="هادشي شرحناه فدليل كامل", until="ولكن إلى كان واحد", size=58),
   PPL("ولكن إلى كان واحد", "والجنسية المغربية؟", ["woman", "man"], [(0, "مغربية", 1.0, "gold"), (1, "إيطالي", 2.5, "blue")]),
   dict(k="map", at="والجنسية المغربية؟", until="وشي نصيحة عملية", box=BIGMAP, **MED_VC),
   dict(k="icons", at="وشي نصيحة عملية", until="وفين كتمشي", box=WIDE, cols=3,
        items=[["file-text", "نسخ الشهادة", "blue"], ["check", "الأسماء", "green"], ["calendar", "التاريخ", "gold"]], gap=2.0),
   dict(k="hub", at="وفين كتمشي", until="ونادية؟ الولد ديالها", box=HUBB, center=["home", "الكوموني"],
        items=[["map-pin", "ديال السكنى", "blue"], ["building-hospital", "فين تزاد", "green"], ["phone", "الموعد", "gold"], ["clock", "10 أيام", "red"]], gap=2.0),
   dict(k="people", at="ونادية؟ الولد ديالها", until="فيه الباسبور ديالها", box=R_BOX, people=["hijab"], say=[dict(who=0, text="الملف ديال السبيطار", at=0.8, bg="green")]),
   dict(k="map", at="ونادية؟ الولد ديالها", until="فيه الباسبور ديالها", box=L_BOX, **N_BO),
   dict(k="icons", at="فيه الباسبور ديالها", until="وإلى تزاد الولد فالدار", box=WIDE, cols=4,
        items=[["e-passport", "الباسبور", "blue"], ["id", "البيرميسو", "gold"], ["license", "الكود فيسكالي", "green"], ["heart", "عقد الزواج", "red"]], gap=1.2),
   dict(k="warn", text="الأيام كتحسب من نهار الولادة", at="وإلى تزاد الولد فالدار", until="وإلى كان الباباه خدام برا", y=600),
   PPL("وإلى كان الباباه خدام برا", None, ["woman"], [(0, "نصرح بوحدي", 1.0, "green")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق فإيطاليا", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق فإيطاليا", at=0.1, until="أولا، الكود فيسكالي"),
   dict(k="cards", at=1.5, until="أولا، الكود فيسكالي", box=WIDE, cols=2,
        cards=[["license", "الكود فيسكالي", "codice fiscale"], ["stethoscope", "البطاقة الصحية", "tessera sanitaria"],
               ["user", "طبيب الدراري", "pediatra"], ["id", "البيرميسو", "permesso"]], gap=1.5),
   dict(k="steps", at="أولا، الكود فيسكالي", until="علاش الكود فيسكالي مهم", box=MID, steps=[
     ["الكوموني · أوتوماتيك", "1"], ["أونلاين · SPID / CIE", "2"], ["المكتب · Agenzia Entrate", "3"]], gap=4.0, check_after=999),
   dict(k="hub", at="علاش الكود فيسكالي مهم", until="تانيا، البطاقة الصحية", box=HUBB, center=["license", "الكود فيسكالي"],
        items=[["coin-euro", "البونوسات", "gold"], ["stethoscope", "الطبيب", "green"], ["building-bank", "الإينبس", "blue"], ["file-text", "كل طلب", "red"]], gap=1.5),
   dict(k="vs", at="تانيا، البطاقة الصحية", until="تالتا، الطبيب ديال الدراري", box=VSB,
        right=dict(title="البطاقة اللولة", value="1", sub="عام · كتجي للدار", icon="mail", color="blue"),
        left=dict(title="من بعد الطبيب", value="+", sub="مدة أطول", icon="stethoscope", color="green"), gap=6.0),
   *PAIR(N_VR, "تالتا، الطبيب ديال الدراري", "كتمشي للأوسل", "doctor", "بيدياترا · حتى 6 سنين", "green"),
   dict(k="steps", at="كتمشي للأوسل", until="رابعا، البيرميسو ديال الولد", box=MID, steps=[
     ["الأوسل", "1"], ["الكود فيسكالي", "2"], ["اختار الطبيب", "3"]], gap=3.0, check_after=999),
   PPL("رابعا، البيرميسو ديال الولد", "الإجراء العملي", ["man", "child"], [(0, "الولد كيتبعني", 1.5, "blue")]),
   dict(k="warn", text="الإجراء كيختلف · سول الباترونا ولا الكويستورا", at="الإجراء العملي", until="وما تسافرش برا إيطاليا", y=600),
   dict(k="map", at="وما تسافرش برا إيطاليا", until="ونادية فبولونيا", box=BIGMAP, **MED_VC),
   *PAIR(N_BO, "ونادية فبولونيا", "واللي كيبدل العنوان", "hijab", "طبيب قريب من الدار", "gold"),
   dict(k="icons", at="واللي كيبدل العنوان", until="وشي حاجة صغيرة", box=WIDE, cols=2,
        items=[["home", "العنوان الجديد", "blue"], ["mail", "الرسائل", "gold"]], gap=2.0),
   dict(k="icons", at="وشي حاجة صغيرة", until="دابا نقراو مع بعض", box=WIDE, cols=3,
        items=[["license", "الكود", "blue"], ["stethoscope", "البطاقة", "green"], ["file-text", "الشهادة", "gold"]], gap=1.5),
   dict(k="text", text="كيفاش تقرا شهادة الولادة", at="دابا نقراو مع بعض", until="الخانة اللولة", size=60),
   DOC(0, "الخانة اللولة", "الخانة التانية"),
   DOC(1, "الخانة التانية", "الخانة التالتة"),
   DOC(2, "الخانة التالتة", "الخانة الرابعة"),
   DOC(3, "الخانة الرابعة", "والخانة الخامسة"),
   DOC(4, "والخانة الخامسة", "إلى لقيتي شي غلط"),
   PPL("إلى لقيتي شي غلط", None, ["clerk"], [(0, "صحح دابا", 1.0, "green")]),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · القنصلية المغربية", src=S_MA, items=[
   dict(k="chapter", num="04", title="القنصلية المغربية", at=0.1, until="آدم مغربي من الولادة، ولكن"),
   dict(k="map", at="آدم مغربي من الولادة، ولكن", until="شنو كتحتاج؟", box=BIGMAP, **MED),
   dict(k="cards", at="شنو كتحتاج؟", until="علاش الشهادة الكاملة", box=WIDE, cols=2,
        cards=[["file-text", "الدفتر العائلي", "livret de famille"], ["file-certificate", "الشهادة الكاملة", "integrale"],
               ["id", "البطاقة الوطنية", "CNIE"], ["heart", "عقد الزواج", "matrimonio"]], gap=1.8),
   dict(k="vs", at="علاش الشهادة الكاملة", until="وإلى تعطلتي فالتسجيل", box=VSB,
        right=dict(title="المختصرة", value="لا", sub="estratto", icon="x", color="red"),
        left=dict(title="الكاملة", value="إيه", sub="integrale", icon="check", color="green"), gap=3.0),
   PPL("وإلى تعطلتي فالتسجيل", "من بعد التسجيل", ["man", "office"], [(0, "تعطلت شوية", 1.0, "gold"), (1, "ممكن، بالوراق", 3.5, "green")]),
   dict(k="steps", at="من بعد التسجيل", until="علاش هاد الخطوة مهمة", box=MID, steps=[
     ["الموعد", "1"], ["التسجيل", "2"], ["الدفتر العائلي", "3"], ["الباسبور المغربي", "4"]], gap=2.5, check_after=999),
   dict(k="hub", at="علاش هاد الخطوة مهمة", until="تالتا، حيت الواليدين", box=HUBB, center=["map-pin", "الولد مغربي"],
        items=[["scale", "الحقوق", "blue"], ["e-passport", "الباسبور", "red"], ["plane", "السفر", "gold"], ["users", "الجدود", "green"]], gap=2.0),
   dict(k="map", at="تالتا، حيت الواليدين", until="ومن ناحية إيطاليا", box=BIGMAP, **MAROC_KH),
   dict(k="vs", at="ومن ناحية إيطاليا", until="وحالة خاصة", box=VSB,
        right=dict(title="المغربية", value="كتبقى", sub="ما كاينش تنازل", icon="map-pin", color="green"),
        left=dict(title="الإيطالية", value="من بعد", sub="ممكن", icon="world", color="blue"), gap=3.0),
   PPL("وحالة خاصة", "نصيحة عملية", ["woman", "man"], [(0, "الماما مغربية", 1.0, "gold"), (1, "سول القنصلية", 4.0, "blue")]),
   dict(k="icons", at="نصيحة عملية", until="وتذكر: القنصليات", box=WIDE, cols=3,
        items=[["file-text", "الدفتر", "blue"], ["file-certificate", "الشهادة", "green"], ["id", "البطاقات", "gold"]], gap=1.5),
   dict(k="big", text="قبل الصيف", sub="دير الموعد ديال القنصلية من دابا", at="وتذكر: القنصليات", until="وفاش تسافرو"),
   *PAIR(MED_VC, "وفاش تسافرو", "وشي حاجة أخرى", "woman", "الوراق فالشكارة", "gold"),
   PPL("وشي حاجة أخرى", "وإلى بغيتو الجدود", ["man"], [(0, "الدفتر ضاع؟", 1.0, "red")]),
   *PAIR(MED_KH, "وإلى بغيتو الجدود", "إلى عجبك هاد الشرح", "elder", "فيزا الزيارة", "blue"),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الفلوس: الأسينيو والبونوس", src=S_SOLDI, items=[
   dict(k="chapter", num="05", title="الفلوس ديال الولادة", at=0.1, until="كاينين جوج ديال الحوايج كبار"),
   dict(k="cards", at="كاينين جوج ديال الحوايج كبار", until="نبداو بالأسينيو أونيكو", box=WIDE, cols=2,
        cards=[["calendar", "الأسينيو أونيكو", "assegno unico"], ["coin-euro", "بونوس الألف أورو", "bonus nuovi nati"]], gap=2.5),
   dict(k="steps", at="نبداو بالأسينيو أونيكو", until="شحال؟ بالأرقام", box=MID, steps=[
     ["الشهر السابع ديال الحمل", "7"], ["الولادة + الكود", "1"], ["الطلب فـ120 يوم", "120"]], gap=4.0, check_after=999),
   dict(k="bars", at="شحال؟ بالأرقام", until="وانتبه: إلى كنتي", box=BARB, bars=[
     ["الأقل", 58.30, "58,30 €", "grey"], ["الأكثر", 203.80, "203,80 €", "green"]]),
   PPL("وانتبه: إلى كنتي", "تانيا، البونوس ديال الولادة", ["woman", "office"], [(0, "آدم تزاد بوحدو؟", 1.0, "blue"), (1, "لا، زيدو", 3.5, "red")]),
   dict(k="big", text="1.000 €", sub="مرة وحدة · على كل ولد", at="تانيا، البونوس ديال الولادة", until="الشروط: إيزي"),
   dict(k="hub", at="الشروط: إيزي", until="والدراري اللي غادي يتزادو", box=HUBB, center=["coin-euro", "1.000 €"],
        items=[["file-text", "الإيزي تحت 40.000", "blue"], ["home", "السكنى فإيطاليا", "green"], ["id", "البيرميسو", "gold"], ["calendar", "120 يوم", "red"]], gap=2.5),
   dict(k="warn", text="العام الجاي: نتسناو قانون الميزانية", at="والدراري اللي غادي يتزادو", until="نحسبو مع آدم", y=600),
   dict(k="calendar", at="نحسبو مع آدم", until="نحسبو شحال يقدر يوصل", box=WIDE, day=19, month=4, sub="2027 · آخر أجل لآدم"),
   *PAIR(N_VR, "نحسبو شحال يقدر يوصل", "جوج ولاد كيعطيونا", "woman", "ريم + آدم", "gold"),
   dict(k="big", text="407,60 €", sub="فالشهر · جوج ولاد · الإيزي صغير", at="جوج ولاد كيعطيونا", until="ونادية؟ الولد ديالها غادي"),
   *PAIR(N_BO, "ونادية؟ الولد ديالها غادي", "تالتا، بونوس الماماوات", "hijab", "أبريل 2027", "blue"),
   dict(k="vs", at="تالتا، بونوس الماماوات", until="رابعا، البونوس ديال الكريش", box=VSB,
        right=dict(title="قبل آدم", value="0", sub="بنت وحدة", icon="x", color="red"),
        left=dict(title="دجنبر", value="60 €", sub="الطلب حتى 31 يناير", icon="check", color="green"), gap=6.0),
   dict(k="big", text="3.600 €", sub="فالعام · الكريش", at="رابعا، البونوس ديال الكريش", until=None),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الخدمة: الكونجي ديال الماما والباباه", src=S_LAV, items=[
   dict(k="chapter", num="06", title="الكونجي ديال الماما والباباه", at=0.1, until="الكونجي ديال الماما: خمسة"),
   dict(k="cards", at="الكونجي ديال الماما: خمسة", until="إلى كان التاريخ المتوقع", box=WIDE, cols=3,
        cards=[["calendar", "2 + 3", "standard"], ["calendar", "1 + 4", "certificato"], ["calendar", "0 + 5", "certificato"]], gap=2.5),
   dict(k="calendar", at="إلى كان التاريخ المتوقع", until="شحال كتشد؟", box=WIDE, day=20, month=10, sub="حتى 20 مارس 2027"),
   dict(k="bars", at="شحال كتشد؟", until="نحسبو مع سلمى", box=BARB, bars=[
     ["الخلصة", 1400, "1.400 €", "grey"], ["الإينبس", 1120, "1.120 €", "green"]]),
   *PAIR(N_VR, "نحسبو مع سلمى", "كيفاش كتطلبو؟", "woman", "تقريبا 1.120 أورو", "green"),
   dict(k="steps", at="كيفاش كتطلبو؟", until="وجديد: فأكتوبر", box=MID, steps=[
     ["شهادة الحمل أونلاين", "1"], ["الطلب قبل الكونجي", "2"], ["المعلومات ديال الولد", "3"]], gap=3.0, check_after=999),
   *PAIR(N_BO, "وجديد: فأكتوبر", "الكونجي ديال الباباه", "office", "باقي تجربة", "gold"),
   dict(k="big", text="10", sub="أيام · بالخلصة كاملة · واجبين", at="الكونجي ديال الباباه", until="كريم يقدر ياخدهم"),
   dict(k="vs", at="كريم يقدر ياخدهم", until="خاصو يخبر المعلم", box=VSB,
        right=dict(title="من", value="20/10", sub="جوج شهور قبل", icon="calendar", color="blue"),
        left=dict(title="حتى", value="20/5", sub="خمسة شهور من بعد", icon="calendar", color="green"), gap=2.5),
   PPL("خاصو يخبر المعلم", "والكونجي الاختياري", ["man", "worker"], [(0, "5 أيام قبل", 0.8, "gold")]),
   dict(k="bars", at="والكونجي الاختياري", until="وإلى كانت الماما ما خدامش", box=BARB, bars=[
     ["تحت 6 سنين", 80, "80%", "green"], ["الباقي", 30, "30%", "grey"]]),
   PPL("وإلى كانت الماما ما خدامش", "اللي شرحناه فدليل نهار ستة", ["hijab", "clerk"], [(0, "ما خدامش", 1.0, "blue"), (1, "الكوموني", 3.5, "green")]),
   dict(k="text", text="الدليل ديال الأسينيو ديال الأمومة · 6 دجنبر", at="اللي شرحناه فدليل نهار ستة", until="وإلى كانت الماما خدامة بوحدها", size=58),
   PPL("وإلى كانت الماما خدامة بوحدها", "ونادية ويوسف؟", ["woman"], [(0, "بارطيطا إيفا", 1.0, "gold")]),
   *PAIR(N_BO, "ونادية ويوسف؟", "والنصيحة هنا", "man", "يوسف · 10 أيام", "green"),
   dict(k="icons", at="والنصيحة هنا", until=None, box=WIDE, cols=2,
        items=[["file-text", "بالكتابة", "blue"], ["clipboard-check", "نسخة عندك", "green"]], gap=2.0),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء اللي خاصك تبعد عليها", at=0.1, until="الغلطة اللولة"),
   dict(k="steps", at="الغلطة اللولة", until="الغلطة الرابعة", box=MID, bad=True, steps=[
     ["التصريح للآخر", "1"], ["تتسنى الكود فيسكالي", "2"], ["ما زدتيش الولد", "3"]], gap=8.0, check_after=999),
   *PAIR(N_VR, "الغلطة الرابعة", "الغلطة الخامسة", "woman", "فاتو 120 يوم", "red"),
   dict(k="calendar", at="الغلطة الخامسة", until="الغلطة السادسة", box=WIDE, day=31, month=12, sub="الإيزي كيموت · جدد فيناير"),
   dict(k="map", at="الغلطة السادسة", until="الغلطة السابعة", box=BIGMAP, **MED_VC),
   dict(k="steps", at="الغلطة السابعة", until="الغلطة العاشرة", box=MID, bad=True, steps=[
     ["السمية ماشي بحال بحال", "7"], ["الكونجي بلا طلب", "8"], ["الباباه بلا 10 أيام", "9"]], gap=5.0, check_after=999),
   PPL("الغلطة العاشرة", "والغلطة الحادية عشر", ["man", "worker"], [(0, "خلصني نسرع ليك", 1.0, "red"), (1, "لا، الباترونا", 3.5, "green")]),
   *PAIR(N_BO, "والغلطة الحادية عشر", "والغلطة التانية عشر", "hijab", "بدلتي الدار؟", "gold"),
   dict(k="calendar", at="والغلطة التانية عشر", until="وشنو دير إلى مشات الأمور خايبة؟", box=WIDE, day=20, month=12, sub="العداد كيبدا من نهار الولادة"),
   dict(k="steps", at="وشنو دير إلى مشات الأمور خايبة؟", until="إلى كان غلط فشهادة", box=MID, steps=[
     ["شوف السبب", "1"], ["صلح الغلطة", "2"], ["الباترونا · المراجعة", "3"]], gap=3.5, check_after=999),
   dict(k="cards", at="إلى كان غلط فشهادة", until="إلى القنصلية رفضات", box=WIDE, cols=2,
        cards=[["home", "الشهادة", "Comune"], ["license", "الكود فيسكالي", "Agenzia Entrate"]], gap=2.5),
   *PAIR(MED, "إلى القنصلية رفضات", "وإلى فاتك الأجل", "office", "اللائحة مكتوبة", "blue"),
   dict(k="warn", text="البونوس: 120 يوم تحت طائلة السقوط", at="وإلى فاتك الأجل", until="سيفي هاد الفيديو", y=600),
   PPL("سيفي هاد الفيديو", None, ["girl", "woman"], [(0, "سيفي", 1.0, "green"), (1, "صيفطو", 2.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   QA("السؤال اللول", "السؤال التاني", "man", "البيرميسو بوحدو؟", "لا · سول الباترونا", "blue"),
   QA("السؤال التاني", "السؤال التالت:", "hijab", "الكود ما وصلش", "أونلاين", "gold"),
   QA("السؤال التالت:", "السؤال الرابع", "woman", "الصغير بوحدو؟", "لا · زيدو", "blue"),
   QA("السؤال الرابع", "السؤال الخامس", "worker", "بلا إيزي؟", "58,30 €", "gold"),
   QA("السؤال الخامس", "السؤال السادس", "elder", "فيه الضريبة؟", "لا", "blue"),
   QA("السؤال السادس", "السؤال السابع", "woman", "توأم؟", "جوج طلبات", "gold"),
   QA("السؤال السابع", "السؤال التامن", "man", "نخلي 10 أيام؟", "لا · واجبين", "red"),
   *PAIR(MED_VC, "السؤال التامن", "السؤال التاسع", "student", "جوج جنسيات", "green"),
   QA("السؤال التاسع", "السؤال العاشر", "hijab", "مراتي ما خدامش", "الأسينيو كاين", "blue"),
   QA("السؤال العاشر", "السؤال الحادي عشر", "woman", "المعلم كيخلص", "الطلب ضروري", "gold"),
   *PAIR(N_VR, "السؤال الحادي عشر", "السؤال التاني عشر", "doctor", "الأوسل", "green"),
   *PAIR(MED_BC, "السؤال التاني عشر", "السؤال التالت عشر", "hijab", "سول قبل السفر", "red"),
   QA("السؤال التالت عشر", "وإلى عندك سؤال آخر", "man", "شحال كيتعطل؟", "طلبو أونلاين", "blue"),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك فالكومونتير", sub="ونجاوبوك فالفيديو الجاي"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: التصريح"),
   dict(k="rows", at="واحد: التصريح", until="ستة: القنصلية", y=210, gap=110, size=42, rows=[
     ("التصريح", "3 / 10", "واحد: التصريح"),
     ("نسخ الشهادة", "2", "جوج: شهادة"),
     ("الكود فيسكالي", "3", "تلاتة: الكود"),
     ("البطاقة والطبيب", "4", "ربعة: البطاقة"),
     ("البيرميسو ديال الولد", "5", "خمسة: البيرميسو"),
   ]),
   dict(k="rows", at="ستة: القنصلية", until="ونعاودو الحالة", y=210, gap=110, size=42, rows=[
     ("القنصلية المغربية", "6", "ستة: القنصلية"),
     ("الأسينيو أونيكو", "120", "سبعة: الأسينيو"),
     ("البونوس 1.000 €", "120", "تمنية: البونوس"),
     ("الإيزي الجديد", "1", "تسعة: الإيزي"),
     ("الكونجيات", "80% / 100%", "عشرة: الكونجيات"),
   ]),
   dict(k="steps", at="ونعاودو الحالة", until="وتلاتة ديال النصائح", box=MID, steps=[
     ["التصريح", "30/12"], ["بونوس الماماوات", "31/1"], ["1.000 € + الأسينيو", "19/4"], ["10 أيام ديال كريم", "20/5"]], gap=3.0, check_after=999),
   dict(k="hub", at="وتلاتة ديال النصائح", until="ونعاودو الأرقام المهمة", box=HUBB, center=["clipboard-check", "النصائح"],
        items=[["phone", "التذكير", "blue"], ["file-text", "ملف واحد", "gold"], ["users", "ما تبقاش بوحدك", "green"], ["calendar", "الآجال", "red"]], gap=2.5),
   dict(k="cards", at="ونعاودو الأرقام المهمة", until="وتذكر بلي القواعد", box=WIDE, cols=3,
        cards=[["building-hospital", "3 / 10", "giorni"], ["calendar", "120", "giorni"], ["coin-euro", "1.000 €", "bonus"],
               ["wallet", "203,80 €", "AUU max / mese"], ["user", "80%", "maternità"], ["users", "100%", "papà · 10 g"]], gap=1.8),
   dict(k="warn", text="القواعد كتبدل · الكلمة الأخيرة عند الإينبس والكوموني والقنصلية", at="وتذكر بلي القواعد", until="وفالآخر، ولدك", y=600),
   dict(k="map", at="وفالآخر، ولدك", until="ونتا، واش تزاد", box=BIGMAP, **MED_VC),
   PPL("ونتا، واش تزاد", "سيفي هاد الفيديو", ["man", "hijab"], [(0, "إيه", 2.0, "green"), (1, "كنتسناو", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وإلى ما زال ما مشترك", ["elder", "woman"], [(0, "صيفطو للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وإلى ما زال ما مشترك", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("تزاد ليك ولد فإيطاليا؟", (236, 196, 96)), "الوراق، القنصلية", "و120 يوم للفلوس"],
  num="1.000 €", numsub="البونوس ديال الولادة",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
