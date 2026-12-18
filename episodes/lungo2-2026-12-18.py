import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-18-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-18-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-18-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = [("H", " ونجاوبوك فالفيديو الجاي")]
for _k, _o in CUTS:
    _cut(_k, _o)
# G: nel parlato il «الخطأ الحادي عشر» è stato spostato (audio rimontato) dopo il decimo
_g11 = T["G"][T["G"].index("الخطأ الحادي عشر"):T["G"].index("الخطأ التاسع")]
T["G"] = T["G"].replace(_g11, "", 1)
_i = T["G"].index("ودابا: شنو دير")
T["G"] = T["G"][:_i] + _g11 + T["G"][_i:]

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · L. 91/1992 · Prefettura + Comune di Genova · persone di fantasia"
S_REQ = "L. 91/1992 artt. 10, 15 · Prefettura «Istruzioni cittadinanza» 2024 + Comune di Genova + Studio Cataldi (6 mesi, giorno successivo, formula)"
S_DOC = "Comune di Genova «Promemoria dopo il giuramento» + Comune di Calusco d'Adda + Studio Cataldi (documenti, permesso, CIE, trascrizione)"
S_MA = "Code de la nationalité marocaine art. 19 + LesMRE · Prefettura (traduzione, apostille) · HCCH (Marocco apostille 14/8/2016) · Comune di Genova"
S_PASS = "Money.it 4/8/2026 + 2/12/2025 + PMI.it 14/1/2026 + Poste Italiane (42,70 + 73,50 €, pagoPA, validità, impronte, minori) · calcoli nostri"
S_CASI = "L. 91/1992 art. 14 + DL 36/2025 (2 anni) · esteri.it «Informativa familiari UE» + Ambasciata a Tunisi + Ambasciata a Lusaka (D.Lgs. 30/2007 art. 2)"
S_ERR = "Prefettura + Studio Cataldi (decadenza 6 mesi) · Comune di Genova (permesso, trascrizione) · registro 16/11 (cambio di residenza)"
S_QA = "Fonti dei capitoli 02-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860)

MED_BS = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Brescia", "plane"], pins=["Brescia", "Casablanca"], labels=False)
MED_BO = dict(view="med", hl=["ITA", "MAR"], route=["Fes", "Bologna", "plane"], pins=["Bologna", "Fes"], labels=False)
MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Khouribga", "Torino", "plane"], pins=["Torino", "Khouribga"], labels=False)
MAROC_BM = dict(view="maroc", hl=["MAR"], pins=["Beni Mellal"], labels=False)
MAROC_K = dict(view="maroc", hl=["MAR"], pins=["Khouribga"], labels=False)
MAROC_C = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
MAROC_R = dict(view="maroc", hl=["MAR"], pins=["Rabat"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
IT_3 = dict(view="italy", pins=["Brescia", "Bologna", "Torino"], labels=False)
IT_RM = dict(view="italy", pins=["Roma"], labels=False)

DOC_ROWS = ["MINISTERO DELL'INTERNO", "DECRETO N.", "NOME E COGNOME", "DATA DI NASCITA", "GIURAMENTO ENTRO 6 MESI"]
DOC_TAGS = {0: "05 · MINISTERO", 1: "04 · DECRETO N.", 2: "03 · NOME", 3: "02 · NASCITA", 4: "01 · GIURAMENTO"}
def DOC(focus, at, until, warn=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="DECRETO DI CONCESSIONE · CITTADINANZA", rows=DOC_ROWS,
                focus=focus, tag=DOC_TAGS[focus], done=list(range(focus)), warn=list(warn), doc_at=0.4)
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
 dict(audio="A.wav", text=T["A"], chapter="01 · من الديكري للباسبور", src=S_HOME, items=[
   PPL(0.2, "إلى ما زال ما مشترك", ["man", "hijab"], [(0, "جاني الديكري!", 1.0, "gold"), (1, "ودابا شنو؟", 4.0, "blue")]),
   dict(k="head", text="الجنسية الإيطالية: شنو من بعد الديكري؟", at="جاتك الجنسية الإيطالية", until="إلى ما زال ما مشترك", sub="giuramento · passaporto · famiglia"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الدليل مهم", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="hub", at="علاش هاد الدليل مهم", until="فهاد الفيديو غادي نمشيو", box=HUBB, center=["certificate", "الديكري"],
        items=[["calendar", "الأجل", "red"], ["plane", "السفر", "red"], ["users", "الولاد", "gold"], ["file-text", "عقد الازدياد", "blue"]], gap=3.0),
   dict(k="steps", at="فهاد الفيديو غادي نمشيو", until="وغادي نشوفو حتى الجانب المغربي", box=MID, steps=[
     ["النوتيفيكا", "1"], ["القسم", "2"], ["الباسبور الإيطالي", "3"]], gap=1.5, check_after=999),
   dict(k="map", at="وغادي نشوفو حتى الجانب المغربي", until="غادي نمشيو بالترتيب", box=BIGMAP, **MED_TO),
   dict(k="cards", at="غادي نمشيو بالترتيب", until="وغادي نمشيو مع ثلاثة", box=WIDE, cols=3,
        cards=[["calendar", "الأجل", "giuramento"], ["file-text", "الوراق", "Italia"], ["world", "المغرب", "Marocco"],
               ["e-passport", "الباسبور", "116,20 €"], ["users", "حالات خاصة", "famiglia"], ["alert-triangle", "الأخطاء", "errori"]], gap=2.0),
   dict(k="map", at="وغادي نمشيو مع ثلاثة", until="كريم فبريشيا", box=BIGMAP, **IT_3),
   *PAIR(N_BS, "كريم فبريشيا", "نادية فبولونيا", "man", "كريم · بريشيا", "gold"),
   *PAIR(N_BO, "نادية فبولونيا", "وحميد فتورينو", "hijab", "نادية · بولونيا", "blue"),
   MAPF(MED_TO, "وحميد فتورينو", "وشي حاجة مهمة"),
   dict(k="warn", text="كل كوموني عندو الطريقة ديالو · الأمثلة من الخيال", at="وشي حاجة مهمة", until="سيفي هاد الفيديو", y=600),
   PPL("سيفي هاد الفيديو", None, ["woman", "elder"], [(0, "سيفي الفيديو", 1.0, "green"), (1, "صيفطو للعائلة", 3.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط والأجل ديال القسم", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط والأجل", at=0.1, until="أول حاجة خاصك تفهمها"),
   dict(k="vs", at="أول حاجة خاصك تفهمها", until="الأجل هو هذا", box=VSB,
        right=dict(title="الديكري", value="القرار", sub="decreto", icon="file-text", color="grey"),
        left=dict(title="القسم", value="الجنسية", sub="giuramento", icon="certificate", color="green"), gap=3.0),
   dict(k="big", text="6 شهور", sub="من النهار اللي كتوصلك النوتيفيكا", at="الأجل هو هذا", until="وإلى فاتو الستة ديال الشهور"),
   dict(k="warn", text="فاتو 6 شهور = الديكري كيطيح", at="وإلى فاتو الستة ديال الشهور", until="ورد البال: النوتيفيكا", y=600),
   dict(k="icons", at="ورد البال: النوتيفيكا", until="وكيفاش كتعرف بلي النوتيفيكا", box=ICB, cols=3, items=[
     ["mail", "PEC", "blue"], ["phone", "رقمية", "gold"], ["building-bank", "الكوموني", "green"]], gap=1.5),
   PPL("وكيفاش كتعرف بلي النوتيفيكا", "نشوفو المثال ديال كريم", ["office", "man"], [(0, "تاريخ التوصل", 1.0, "gold"), (1, "سيفيت الإيصال", 4.0, "green")]),
   *PAIR(N_BS, "نشوفو المثال ديال كريم", "الستة ديال الشهور كيساليو", "man", "النوتيفيكا 15 يناير", "gold"),
   dict(k="calendar", at="الستة ديال الشهور كيساليو", until="والنصيحة ديالنا", box=MID, day=15, month=7, sub="2027 · آخر أجل ديال كريم"),
   dict(k="steps", at="والنصيحة ديالنا", until="الشرط التاني", box=MID, steps=[
     ["النوتيفيكا", "15/1"], ["كتب للكوموني", "نفس السيمانة"], ["القسم", "قبل 15/7"]], gap=2.0, check_after=999),
   dict(k="hub", at="الشرط التاني", until="الشرط التالت", box=HUBB, center=["clipboard-check", "حتى للقسم"],
        items=[["home", "الإقامة", "green"], ["id", "البيرميسو", "blue"], ["scale", "الملف نقي", "gold"], ["map-pin", "العنوان", "red"]], gap=2.5),
   *PAIR(IT_RM, "الشرط التالت", "شنو كتقول فالقسم", "clerk", "بنفسك، ماشي بالوكالة", "red"),
   PPL("شنو كتقول فالقسم", "ودابا السؤال المهم", ["clerk", "man", "woman"], [(0, "قرا الجملة", 1.0, "blue"), (1, "كنحلف…", 4.0, "gold"), (2, "مبروك!", 9.0, "green")]),
   dict(k="vs", at="ودابا السؤال المهم", until="علاش هاد التاريخ مهم", box=VSB,
        right=dict(title="القسم", value="10/3", sub="2027", icon="certificate", color="grey"),
        left=dict(title="إيطالي من", value="11/3", sub="2027", icon="id", color="green"), gap=4.0),
   dict(k="cards", at="علاش هاد التاريخ مهم", until="إذن الخلاصة ديال هاد الفصل", box=WIDE, cols=3,
        cards=[["file-text", "الوراق", "atti"], ["e-passport", "الباسبور", "passaporto"], ["users", "الولاد", "figli"]], gap=1.8),
   dict(k="rows", at="إذن الخلاصة ديال هاد الفصل", until=None, y=250, gap=120, size=44, rows=[
     ("6 شهور", "1", "ستة ديال الشهور من النوتيفيكا"), ("الكوموني ديالك", "2", "القسم فالكوموني ديالك"),
     ("الشروط حتى للقسم", "3", "الشروط خاصهم يبقاو"), ("من النهار اللي من بعد", "4", "والجنسية من النهار")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق فإيطاليا", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق فإيطاليا", at=0.1, until="نبداو بنهار القسم"),
   dict(k="icons", at="نبداو بنهار القسم", until="وإلى عندك ولاد قاصرين", box=ICB, cols=4, items=[
     ["certificate", "الديكري", "gold"], ["mail", "النوتيفيكا", "blue"], ["e-passport", "الباسبور", "green"], ["id", "البيرميسو", "red"]], gap=2.0),
   *PAIR(N_BS, "وإلى عندك ولاد قاصرين", "وبعض الكومونات كيطلبو", "man", "والوراق ديال الولاد", "gold"),
   dict(k="warn", text="سول الكوموني قبل ما تمشي", at="وبعض الكومونات كيطلبو", until="ودابا نقراو الديكري", y=600),
   DOC(0, "ودابا نقراو الديكري", "التانية: الرقم ديال الديكري"),
   DOC(1, "التانية: الرقم ديال الديكري", "التالتة: السمية والكنية"),
   DOC(2, "التالتة: السمية والكنية", "الرابعة: التاريخ ديال الازدياد"),
   DOC(3, "الرابعة: التاريخ ديال الازدياد", "والخامسة: الجملة"),
   DOC(4, "والخامسة: الجملة", "إلى لقيتي شي غلطة"),
   PPL("إلى لقيتي شي غلطة", "نمشيو دابا للوراق", ["man", "clerk"], [(0, "السمية فيها غلطة", 1.0, "red"), (1, "قبل القسم", 3.5, "green")]),
   dict(k="cards", at="نمشيو دابا للوراق", until="اللولة: البيرميسو", box=WIDE, cols=2,
        cards=[["id", "البيرميسو", "restituire"], ["license", "الكارطا", "CIE"], ["e-passport", "الباسبور", "Questura"], ["file-text", "عقد الازدياد", "trascrizione"]], gap=1.5),
   dict(k="steps", at="اللولة: البيرميسو", until="التانية: الكارطا ديال التعريف", box=MID, steps=[
     ["البيرميسو ديالك", "1"], ["ديال الولاد", "2"], ["الكوموني ولا الكويستورا", "3"]], gap=2.5, check_after=999),
   dict(k="big", text="22 €", sub="تقريبا · الكارطا الإلكترونية · كتختلف حسب الكوموني", at="التانية: الكارطا ديال التعريف", until="وخذ بالك: هاد الكارطا"),
   dict(k="vs", at="وخذ بالك: هاد الكارطا", until="التالتة: الباسبور الإيطالي", box=VSB,
        right=dict(title="أوروبا", value="الكارطا", sub="CIE", icon="license", color="green"),
        left=dict(title="المغرب", value="الباسبور", sub="passaporto", icon="e-passport", color="gold"), gap=3.0),
   *PAIR(IT_RM, "التالتة: الباسبور الإيطالي", "الرابعة: التسجيل", "office", "الفصل الخامس", "blue"),
   MAPF(MAROC_BM, "الرابعة: التسجيل", "وشنو مع الكود فيسكال"),
   PPL("وشنو مع الكود فيسكال", "ونصيحة صغيرة", ["woman", "office"], [(0, "الكود فيسكال؟", 1.0, "blue"), (1, "عادة كيبقى هو هو", 3.5, "green")]),
   dict(k="icons", at="ونصيحة صغيرة", until=None, box=ICB, cols=3, items=[
     ["certificate", "الديكري", "gold"], ["clipboard-check", "المحضر", "green"], ["receipt", "الإيصالات", "blue"]], gap=1.5),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الوراق المغربية والجنسية المغربية", src=S_MA, items=[
   dict(k="chapter", num="04", title="الجنسية المغربية", at=0.1, until="السؤال اللي كيطرح بزاف"),
   PPL("السؤال اللي كيطرح بزاف", "الجواب: إيه", ["man", "elder"], [(0, "واش كنبقى مغربي؟", 1.0, "gold")]),
   dict(k="vs", at="الجواب: إيه", until="شنو كيعني هادشي", box=VSB,
        right=dict(title="المغرب", value="مغربي", sub="nationalité", icon="id", color="red"),
        left=dict(title="إيطاليا", value="إيطالي", sub="cittadinanza", icon="e-passport", color="green"), gap=3.0),
   dict(k="map", at="شنو كيعني هادشي", until="دابا الحاجة المهمة", box=BIGMAP, **MED_BS),
   dict(k="steps", at="دابا الحاجة المهمة", until="والمغرب كيعطي الأبوستيل", box=MID, steps=[
     ["عقد الازدياد الكامل", "1"], ["ترجمة", "2"], ["الأبوستيل", "3"], ["الكوموني", "4"]], gap=3.0, check_after=999),
   dict(k="calendar", at="والمغرب كيعطي الأبوستيل", until="علاش هاد التسجيل مهم", box=MID, day=14, month=8, sub="2016 · الأبوستيل فالمغرب"),
   dict(k="hub", at="علاش هاد التسجيل مهم", until="ورد البال لواحد الفخ", box=HUBB, center=["building-bank", "السجل"],
        items=[["file-text", "الشهادات", "blue"], ["users", "العائلة", "gold"], ["license", "الكارطا", "green"], ["e-passport", "الباسبور", "red"]], gap=2.0),
   dict(k="vs", at="ورد البال لواحد الفخ", until="وعقد الزواج؟", box=VSB,
        right=dict(title="عقد الازدياد", value="MOHAMED", sub="ترجمة", icon="file-text", color="red"),
        left=dict(title="الكوموني", value="MOHAMMED", sub="anagrafe", icon="building-bank", color="gold"), gap=3.0),
   PPL("وعقد الزواج؟", "والولاد؟", ["hijab", "man"], [(0, "تزوجنا عند العدول", 1.0, "blue"), (1, "كيتسجل فإيطاليا", 4.0, "green")]),
   MAPF(MAROC_R, "والولاد؟", "نرجعو لكريم"),
   MAPF(MAROC_BM, "نرجعو لكريم", "ونصيحة: طلب"),
   dict(k="icons", at="ونصيحة: طلب", until="إلى عجبك هاد الشرح", box=ICB, cols=3, items=[
     ["calendar", "بكري", "gold"], ["file-certificate", "الكامل", "green"], ["file-text", "عقد الزواج", "blue"]], gap=2.5),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والثمن", src=S_PASS, items=[
   dict(k="chapter", num="05", title="الخطوات والثمن", at=0.1, until="الخطوة اللولة"),
   dict(k="steps", at="الخطوة اللولة", until="الخطوة الرابعة", box=MID, steps=[
     ["النوتيفيكا", "1"], ["الموعد فالكوموني", "2"], ["القسم", "3"]], gap=4.0, check_after=999),
   dict(k="text", text="إيطالي من النهار اللي من بعد القسم", at="الخطوة الرابعة", until="الخطوة الخامسة", y=520, size=80, color=GOLD),
   *PAIR(N_BS, "الخطوة الخامسة", "الخطوة السادسة", "man", "رجعت البيرميسو", "green"),
   dict(k="icons", at="الخطوة السادسة", until="الخطوة السابعة", box=ICB, cols=2, items=[
     ["license", "الكارطا", "green"], ["coin-euro", "22 €", "gold"]], gap=1.5),
   dict(k="vs", at="فين؟ عندك جوج طرق", until="شحال كيكلف الباسبور", box=VSB,
        right=dict(title="الكويستورا", value="أونلاين", sub="SPID · CIE", icon="building-bank", color="blue"),
        left=dict(title="البوسطا", value="Polis", sub="بعض الكومونات", icon="mailbox", color="gold"), gap=4.0),
   dict(k="bars", at="شحال كيكلف الباسبور", until="ما بقاتش كتخلص بالبولتينو", box=BARB, bars=[
     ["الكتيب", 42.70, "42,70 €", "blue"]]),
   dict(k="warn", text="البولتينو القديم ما بقاش · pagoPA", at="ما بقاتش كتخلص بالبولتينو", until="التاني: تلاتة وسبعين", y=600),
   dict(k="bars", at="التاني: تلاتة وسبعين", until="شنو تجيب؟", box=BARB, bars=[
     ["الكتيب", 42.70, "42,70 €", "blue"], ["التنبر", 73.50, "73,50 €", "gold"], ["المجموع", 116.20, "116,20 €", "green"]]),
   dict(k="icons", at="شنو تجيب؟", until="شحال كيبقى صالح", box=ICB, cols=4, items=[
     ["file-text", "الطلب", "blue"], ["id", "الهوية", "green"], ["camera", "جوج تصاور", "gold"], ["fingerprint", "البصمات", "red"]], gap=1.5),
   dict(k="bars", at="شحال كيبقى صالح", until="وللولاد القاصرين خاص", box=BARB, bars=[
     ["الكبار", 10, "10", "green"], ["3 حتى 18", 5, "5", "gold"], ["تحت 3", 3, "3", "blue"]]),
   PPL("وللولاد القاصرين خاص", "والمدة؟", ["man", "woman", "child"], [(0, "الموافقة ديالي", 1.0, "blue"), (1, "وديالي حتى أنا", 3.5, "gold")]),
   *PAIR(IT_3, "والمدة؟", "وكيفاش غادي يمشي الوقت", "office", "احجز بكري", "red"),
   dict(k="steps", at="وكيفاش غادي يمشي الوقت", until="نحسبو مع كريم", box=MID, steps=[
     ["القسم", "10/3"], ["إيطالي", "11/3"], ["البيرميسو والكارطا", "نفس السيمانة"], ["موعد الباسبور", "من بعد"]], gap=3.0, check_after=999),
   dict(k="bars", at="نحسبو مع كريم", until="الخطوة التامنة", box=BARB, bars=[
     ["كريم", 116.20, "116,20", "blue"], ["آدم", 116.20, "116,20", "gold"], ["ريم", 116.20, "116,20", "green"], ["المجموع", 348.60, "348,60 €", "red"]]),
   MAPF(MAROC_BM, "الخطوة التامنة", "إذن الترتيب"),
   dict(k="cards", at="إذن الترتيب", until=None, box=WIDE, cols=3,
        cards=[["mail", "النوتيفيكا", "1"], ["calendar", "الموعد", "2"], ["certificate", "القسم", "3"],
               ["id", "البيرميسو", "4"], ["license", "الكارطا", "5"], ["e-passport", "الباسبور", "6"]], gap=1.0),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الولاد، المرا والواليدين", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="القانون كيقول"),
   dict(k="hub", at="القانون كيقول", until="نشوفو الولاد ديال كريم", box=HUBB, center=["users", "الولد القاصر"],
        items=[["user", "قاصر", "gold"], ["home", "ساكن معاك", "green"], ["calendar", "جوج سنين", "red"]], gap=3.0),
   *PAIR(N_BS, "نشوفو الولاد ديال كريم", "وآدم جا من كازا", "girl", "ريم: تزادت فبريشيا", "green"),
   dict(k="bars", at="وآدم جا من كازا", until="ودابا نادية فبولونيا", box=BARB, bars=[
     ["الشرط", 2, "2", "grey"], ["آدم", 3.5, "3,5", "green"]]),
   MAPF(MED_BO, "ودابا نادية فبولونيا", "عام وتمنية ديال الشهور"),
   dict(k="vs", at="عام وتمنية ديال الشهور", until="والولد اللي عندو تمنطاش", box=VSB,
        right=dict(title="الشرط", value="2", sub="سنين", icon="calendar", color="grey"),
        left=dict(title="إلياس", value="1,8", sub="سنين", icon="user", color="red"), gap=2.0),
   PPL("والولد اللي عندو تمنطاش", "نمشيو للمرا", ["student", "office"], [(0, "عندي 19 عام", 1.0, "gold"), (1, "الطريق ديالك", 3.5, "blue")]),
   PPL("نمشيو للمرا", "ودابا حميد فتورينو", ["man", "hijab"], [(1, "وأنا؟", 1.0, "gold"), (0, "البيرميسو ديال العائلة", 4.0, "green")]),
   MAPF(MED_TO, "ودابا حميد فتورينو", "والفيزا ديالهم كتعطى"),
   dict(k="cards", at="والفيزا ديالهم كتعطى", until="ولكن خاصك تبين", box=WIDE, cols=3,
        cards=[["clock", "بالأولوية", "priorità"], ["coin-euro", "بلا خلاص", "gratuito"], ["stethoscope", "بلا تأمين", "assicurazione"]], gap=1.5),
   dict(k="icons", at="ولكن خاصك تبين", until="وفين كتدير الطلب", box=ICB, cols=3, items=[
     ["building-bank", "التحويلات", "green"], ["calendar", "بانتظام", "gold"], ["file-text", "وراق القرابة", "blue"]], gap=2.5),
   MAPF(MAROC_K, "وفين كتدير الطلب", "وملي توصل لإيطاليا"),
   dict(k="warn", text="الآجال قصيرة · سول الكويستورا قبل", at="وملي توصل لإيطاليا", until="والخوت؟", y=600),
   dict(k="vs", at="والخوت؟", until="وحاجة أخرى", box=VSB,
        right=dict(title="الخوت", value="لا", sub="الطرق العادية", icon="users", color="red"),
        left=dict(title="الواليدين", value="إيه", sub="على حسابك", icon="heart", color="green"), gap=2.0),
   dict(k="hub", at="وحاجة أخرى", until=None, box=HUBB, center=["world", "مواطن أوروبي"],
        items=[["briefcase", "الخدمة", "blue"], ["home", "السكنى", "green"], ["school", "المباريات", "gold"], ["plane", "السفر", "red"]], gap=3.0),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء", at=0.1, until="الخطأ اللول"),
   dict(k="big", text="6 شهور", sub="أخطر خطأ: الأجل يفوت", at="الخطأ اللول", until="الخطأ التاني"),
   PPL("الخطأ التاني", "الخطأ التالت", ["man", "office"], [(0, "ما حليتش البريد", 1.0, "red"), (1, "كل سيمانة", 4.0, "green")]),
   *PAIR(N_TO, "الخطأ التالت", "الخطأ الرابع", "worker", "بدلت الدار", "red"),
   dict(k="steps", at="الخطأ الرابع", until="الخطأ الخامس", box=MID, steps=[
     ["القسم", "1"], ["البيرميسو رجع", "2"], ["الباسبور؟", "3"]], gap=3.0, check_after=999, bad=True),
   dict(k="cards", at="الخطأ الخامس", until="الخطأ السادس", box=WIDE, cols=2,
        cards=[["user", "فوق 18", "NO"], ["calendar", "أقل من جوج سنين", "NO"]], gap=2.0),
   dict(k="icons", at="الخطأ السادس", until="الخطأ السابع", box=ICB, cols=2, items=[
     ["id", "البيرميسو", "red"], ["x", "رجعو", "red"]], gap=1.5),
   dict(k="vs", at="الخطأ السابع", until="الخطأ التامن", box=VSB,
        right=dict(title="المغرب", value="MOHAMED", sub="", icon="file-text", color="red"),
        left=dict(title="إيطاليا", value="MOHAMMED", sub="", icon="id", color="gold"), gap=1.5),
   dict(k="icons", at="الخطأ التامن", until="الخطأ التاسع", box=ICB, cols=2, items=[
     ["file-certificate", "الأبوستيل", "gold"], ["file-text", "الترجمة", "blue"]], gap=1.5),
   dict(k="warn", text="اللي كيبيع المواعيد = نصاب", at="الخطأ التاسع", until="الخطأ العاشر", y=600),
   MAPF(MAROC_C, "الخطأ العاشر", "الخطأ الحادي عشر"),
   dict(k="steps", at="الخطأ الحادي عشر", until="ودابا: شنو دير", box=MID, steps=[
     ["الوراق من المغرب", "قبل القسم"], ["التسجيل", "فنفس الوقت"]], gap=3.0, check_after=999),
   dict(k="hub", at="ودابا: شنو دير", until="الحالة اللولة", box=HUBB, center=["alert-triangle", "مشكل"],
        items=[["mail", "PEC", "blue"], ["users", "الباترونا", "green"], ["scale", "المحامي", "gold"], ["receipt", "الإيصالات", "red"]], gap=1.5),
   PPL("الحالة اللولة", "الحالة التانية", ["man", "clerk"], [(0, "ما عطاونيش موعد", 1.0, "red"), (1, "كتب بالبيك", 4.0, "green")]),
   *PAIR(IT_RM, "الحالة التانية", "الحالة التالتة", "office", "محامي بسرعة", "red"),
   PPL("الحالة التالتة", "الحالة الرابعة", ["hijab", "clerk"], [(0, "غلطة فالسمية", 1.0, "gold"), (1, "قبل القسم", 3.5, "green")]),
   dict(k="steps", at="الحالة الرابعة", until="والقاعدة الذهبية", box=MID, steps=[
     ["كمل الورقة", "1"], ["عاود الموعد", "2"]], gap=2.0, check_after=999),
   dict(k="cta", at="والقاعدة الذهبية", until=None, text="كل حاجة بالكتابة", sub="وكل إيصال سيفيه"),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول:"),
   QA("السؤال اللول:", "السؤال التاني:", "man", "جاني الديكري", "من بعد القسم", "blue"),
   QA("السؤال التاني:", "السؤال التالت:", "woman", "شحال عندي؟", "6 شهور", "gold"),
   *PAIR(N_BO, "السؤال التالت:", "السؤال الرابع:", "hijab", "كوموني آخر؟", "blue"),
   QA("السؤال الرابع:", "السؤال الخامس:", "worker", "نصيفط شي واحد؟", "لا، شخصي", "red"),
   QA("السؤال الخامس:", "السؤال السادس:", "elder", "نبقى مغربي؟", "إيه", "green"),
   QA("السؤال السادس:", "السؤال السابع:", "student", "عندي 17 عام", "إيه، بالشروط", "gold"),
   QA("السؤال السابع:", "السؤال التامن:", "man", "شحال الباسبور؟", "116,20 €", "blue"),
   QA("السؤال التامن:", "السؤال التاسع:", "woman", "البولتينو؟", "pagoPA", "red"),
   QA("السؤال التاسع:", "السؤال العاشر:", "worker", "البيرميسو؟", "رجعو", "gold"),
   MAPF(MAROC_K, "السؤال العاشر:", "السؤال الحادي عشر:"),
   QA("السؤال الحادي عشر:", "السؤال الثاني عشر:", "man", "والخو ديالي؟", "لا", "red"),
   QA("السؤال الثاني عشر:", "السؤال التالت عشر:", "hijab", "المرا ديالي؟", "ماشي أوتوماتيكي", "blue"),
   QA("السؤال التالت عشر:", "السؤال الرابع عشر:", "elder", "تصديق القنصلية؟", "الأبوستيل", "gold"),
   MAPF(MED_BS, "السؤال الرابع عشر:", "السؤال الخامس عشر:"),
   QA("السؤال الخامس عشر:", "السؤال السادس عشر:", "woman", "الكود فيسكال؟", "عادة هو هو", "blue"),
   QA("السؤال السادس عشر:", "السؤال السابع عشر:", "worker", "نخدم فإسبانيا؟", "إيه", "green"),
   QA("السؤال السابع عشر:", "السؤال الثامن عشر:", "woman", "ولدي عندو 10 سنين", "كيولي إيطالي", "gold"),
   QA("السؤال الثامن عشر:", "وإلى عندك سؤال آخر", "man", "نعلم القنصلية؟", "الوراق مجددة", "blue"),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك فالكومونتير", sub="ونجاوبوك فالفيديو الجاي"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: التاريخ"),
   dict(k="rows", at="واحد: التاريخ", until="ستة: الكارطا والباسبور", y=210, gap=110, size=42, rows=[
     ("التاريخ + 6 شهور", "1", "واحد: التاريخ"),
     ("الكوموني", "2", "جوج: الكوموني"),
     ("الشروط", "3", "تلاتة: الشروط"),
     ("القسم بنفسك", "4", "ربعة: القسم"),
     ("رجع البيرميسو", "5", "خمسة: البيرميسو"),
   ]),
   dict(k="rows", at="ستة: الكارطا والباسبور", until="ونرجعو للتلاتة ديالنا", y=210, gap=110, size=42, rows=[
     ("الكارطا والباسبور", "6", "ستة: الكارطا والباسبور"),
     ("عقد الازدياد", "7", "سبعة: عقد الازدياد"),
     ("الولاد", "8", "تمنية: الولاد"),
     ("الوراق المغربية", "9", "تسعة: المغرب"),
   ]),
   dict(k="map", at="ونرجعو للتلاتة ديالنا", until="ونعاودو الأرقام المهمة", box=BIGMAP, **IT_3),
   dict(k="cards", at="ونعاودو الأرقام المهمة", until="إلى عاونك هاد الدليل", box=WIDE, cols=3,
        cards=[["calendar", "6 شهور", "giuramento"], ["users", "جوج سنين", "figli"], ["e-passport", "116,20 €", "passaporto"],
               ["clock", "10 سنين", "validità"], ["file-certificate", "2016", "apostille"]], gap=1.8),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="وقول لينا", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("وقول لينا", "هاد الخطوات كاملين", ["man", "hijab"], [(0, "درت القسم", 1.5, "gold"), (1, "باقي كنتسنى", 3.5, "blue")]),
   dict(k="map", at="هاد الخطوات كاملين", until="محتوى إخباري", box=BIGMAP, **MED_TO),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية", at="محتوى إخباري", until=None, y=600),
 ]),
]

THUMB = dict(
  title=[("جاتك الجنسية الإيطالية؟", (236, 196, 96)), "القسم فـ6 شهور، الولاد", "والباسبور الإيطالي"],
  num="116,20 €", numsub="الباسبور الإيطالي للكبار",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
