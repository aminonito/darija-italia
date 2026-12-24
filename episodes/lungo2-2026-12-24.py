import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-24-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-24-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-24-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = [("A", "، وصيفطو لشي واحد باغي يشري. يلاه نبداو.", "."), ("G", "، والمدة ديال الماتريكولا المغربية.", "."),
        ("E", "والخلاص فالمكاتب ديال الأتشي كيكون بالكارطا، ماشي بالكاش. ", ""), ("F", "، من غير فالورث.", ".")]
for _c in CUTS:
    _cut(*_c)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · auto usata e passaggio di proprietà 2026 · persone di fantasia"
S_REQ = "SicurAUTO · AutoScout24 28/7/2026 (permesso, ricevuta, codice fiscale) · revisione: Altroconsumo · Money.it · ACI"
S_DOC = "L'Automobile ACI 27/10/2026 · auto.it 7/1/2026 (DU, autentica) · L. 197/2022 contanti 5.000 € (Sky TG24 · Fiscal Focus)"
S_MAR = "Art. 93-bis CdS (aci.gov.it · Brocardi) · Alvolante 18/12/2025 · Douane ADII circ. 6659/311 · Bladi · Le360"
S_COST = "L'Automobile ACI 27/10/2026 · auto.it 7/1/2026 · Quattroruote · SicurAUTO (101,20 € · IPT 150,81 € · +30%)"
S_CASI = "IVASS Reg. 58/2026 · alVolante · Assicurazione.it (RC familiare) · L. 177/2024 neopatentati (SicurAUTO · auto.it) · art. 193 CdS"
S_ERR = "Fonti dei capitoli 02-06 · art. 80 CdS (173-694 €) · art. 193 CdS · art. 93-bis CdS · ADII"
S_QA = "Fonti dei capitoli 02-07 · revisione 79,02 € / 45 € (Altroconsumo · ComparaSemplice)"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860)

MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Torino", "Casablanca", "plane"], pins=["Torino", "Casablanca"], labels=False)
MED_MI = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Milano", "plane"], pins=["Casablanca", "Milano"], labels=False)
MED_SHIP = dict(view="med", hl=["ITA", "MAR"], route=["Genova", "Tanger", "ship"], pins=["Genova", "Tanger"], labels=False)
MAROC_C = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
MAROC_T = dict(view="maroc", hl=["MAR"], pins=["Tanger"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
IT_3 = dict(view="north", pins=["Torino", "Bologna", "Milano"], labels=False)
IT_5 = dict(view="italy", pins=["Milano", "Torino", "Bologna", "Roma", "Napoli"], labels=False)

DOC_ROWS = ["A · TARGA", "B · PRIMA IMMATRICOLAZIONE", "C.2 · INTESTATARIO", "P.2 · POTENZA (kW)", "P.3 · ALIMENTAZIONE", "REVISIONE"]
DOC_TAGS = {0: "06 · TARGA", 1: "05 · PRIMA IMMATRICOLAZIONE", 2: "04 · INTESTATARIO", 3: "03 · POTENZA kW", 4: "02 · ALIMENTAZIONE", 5: "01 · REVISIONE"}
def DOC(focus, at, until, done=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="DOCUMENTO UNICO · DU", rows=DOC_ROWS,
                focus=focus, tag=DOC_TAGS[focus], done=list(done), warn=[], doc_at=0.4)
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
 dict(audio="A.wav", text=T["A"], chapter="01 · الطوموبيل المستعملة: الدليل", src=S_HOME, items=[
   PPL(0.2, "إلى ما زال ما مشترك", ["man", "worker"], [(0, "شريت طوموبيل مستعملة", 1.0, "gold"), (1, "والباساج؟ درتيه؟", 4.0, "blue")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="بزاف ديال المغاربة", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="head", text="شريتي طوموبيل مستعملة فإيطاليا؟", at="بزاف ديال المغاربة", until="ولكن من بعد كتبدا", sub="PASSAGGIO DI PROPRIETÀ · 2026"),
   dict(k="icons", at="ولكن من بعد كتبدا", until="فهاد الدليل غادي نشرحو", box=ICB, cols=4, items=[
     ["file-text", "الباساج ما تدارش", "red"], ["receipt", "الخطايا للمول اللول", "red"], ["shield-check", "الأسورانس", "red"], ["tool", "الريفيزيون", "red"]], gap=1.4),
   dict(k="hub", at="فهاد الدليل غادي نشرحو", until="وعندنا فصل خاص على المغرب", box=HUBB, center=["car", "الطوموبيل"],
        items=[["id", "شكون يشري", "blue"], ["file-certificate", "الدوكومنتو أونيكو", "gold"], ["coin-euro", "الثمن", "green"], ["calendar", "60 يوم", "red"]], gap=1.8),
   MAPF(MED_MI, "وعندنا فصل خاص على المغرب", "القانون الإيطالي عطاك"),
   dict(k="vs", at="القانون الإيطالي عطاك", until="وشنو خاصك تعرف إلى بغيتي", box=VSB,
        right=dict(title="الماتريكولا المغربية", value="3 شهور", sub="من الريزيدينسا", icon="calendar", color="gold"),
        left=dict(title="الخطية", value="400-1.600", sub="euro · art. 93-bis", icon="alert-triangle", color="red"), gap=3.0),
   MAPF(MED_SHIP, "وشنو خاصك تعرف إلى بغيتي", "وغادي نديرو حسابات"),
   dict(k="map", at="وغادي نديرو حسابات", until="يوسف، ساكن فتورينو", box=BIGMAP, **IT_3),
   *PAIR(N_TO, "يوسف، ساكن فتورينو", "نادية، ساكنة فبولونيا", "worker", "باندا مستعملة بـ4.500 أورو", "gold"),
   *PAIR(N_BO, "نادية، ساكنة فبولونيا", "وكريم، جا من الدار البيضاء", "hijab", "البيرمي جديد والأسورانس؟", "blue"),
   *PAIR(MED_MI, "وكريم، جا من الدار البيضاء", "علاش هاد الموضوع مهم؟", "man", "الماتريكولا مغربية", "green"),
   dict(k="vs", at="علاش هاد الموضوع مهم؟", until="الأرقام اللي غادي نعطيو", box=VSB,
        right=dict(title="باسم البايع", value="الخطايا ليه", sub="حتى يتسجل الباساج", icon="user", color="red"),
        left=dict(title="باسمك", value="الورقة ليك", sub="DU · intestatario", icon="file-certificate", color="green"), gap=3.0),
   dict(k="warn", text="أمثلة من الخيال · الثمن كيتبدل حسب البروفينشا والطوموبيل", at="الأرقام اللي غادي نعطيو", until="والطريق ديال الفيديو", y=600),
   dict(k="cards", at="والطريق ديال الفيديو", until="سيفي هاد الفيديو", box=WIDE, cols=4,
        cards=[["id", "الشروط", "02"], ["file-text", "الوراق", "03"], ["map-pin", "المغرب", "04"], ["coin-euro", "الثمن", "05"],
               ["shield-check", "الأسورانس", "06"], ["alert-triangle", "الأخطاء", "07"], ["phone", "سؤال وجواب", "08"], ["check", "اللائحة", "09"]], gap=0.9),
   PPL("سيفي هاد الفيديو", None, ["woman", "worker"], [(0, "سيفي الفيديو", 1.0, "green"), (1, "صيفطو للي باغي يشري", 3.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط والفحص قبل الشرا", src=S_REQ, items=[
   dict(k="chapter", num="02", title="شكون يقدر يشري؟", at=0.1, until="الجواب البسيط"),
   dict(k="hub", at="الجواب البسيط", until="الحاجة اللولى: الكود فيسكال", box=HUBB, center=["user", "3 حوايج"],
        items=[["id", "الكود فيسكال", "blue"], ["e-passport", "وثيقة التعريف", "gold"], ["license", "البيرميسو", "green"]], gap=2.0),
   dict(k="big", text="CODICE FISCALE", sub="بلا بيه ما كاين حتى إجراء", at="الحاجة اللولى: الكود فيسكال", until="الحاجة التانية: وثيقة"),
   dict(k="icons", at="الحاجة التانية: وثيقة", until="الحاجة التالتة، وهي المهمة", box=ICB, cols=2, items=[
     ["e-passport", "الباسبور", "gold"], ["id", "الكارطا ديال التعريف", "blue"]], gap=1.6),
   dict(k="icons", at="الحاجة التالتة، وهي المهمة", until="وشنو مع الريزيدينسا؟", box=ICB, cols=3, items=[
     ["license", "البيرميسو صالح", "green"], ["receipt", "القديم + الريسيفو", "gold"], ["file-certificate", "الكارطا ديال المدة الطويلة", "blue"]], gap=1.6),
   PPL("وشنو مع الريزيدينسا؟", "دابا، قبل ما تشري", ["man", "office"], [(0, "الريزيدينسا واجبة؟", 1.0, "gold"), (1, "سول الوكالة قبل ما تخلص", 4.0, "green")]),
   dict(k="steps", at="دابا، قبل ما تشري", until="الفحص اللول: الريفيزيون", box=MID, steps=[
     ["الريفيزيون", "1"], ["الكيلوميترات", "2"], ["السمية ديال المول", "3"], ["الحالة فالسجل", "4"]], gap=1.2, check_after=999),
   dict(k="vs", at="الفحص اللول: الريفيزيون", until="إلى شريتي طوموبيل والريفيزيون فاتت", box=VSB,
        right=dict(title="أول ريفيزيون", value="4 سنين", sub="من التسجيل اللول", icon="calendar", color="gold"),
        left=dict(title="من بعد", value="كل 2", sub="سنين", icon="tool", color="blue"), gap=3.0),
   dict(k="big", text="173 €", sub="الخطية بلا ريفيزيون · art. 80", at="إلى شريتي طوموبيل والريفيزيون فاتت", until="الفحص التاني: الكيلوميترات"),
   dict(k="bars", at="الفحص التاني: الكيلوميترات", until="الفحص التالت: واش البايع", box=BARB, bars=[
     ["البايع قال", 50000, "50.000 km", "green"], ["الريفيزيون كتبات", 100000, "100.000 km", "red"]]),
   PPL("الفحص التالت: واش البايع", "الفحص الرابع: واش كاين", ["man", "worker"], [(0, "الطوموبيل ديال خويا", 1.0, "red"), (1, "ما نخلص حتى يجي المول", 4.0, "green")]),
   dict(k="text", text="المكاتب ديال الأتشي · الحالة ديال الطوموبيل فالسجل", at="الفحص الرابع: واش كاين", until="ونرجعو للأمثلة. يوسف"),
   *PAIR(N_TO, "ونرجعو للأمثلة. يوسف", "نادية فبولونيا، البيرميسو", "worker", "الشروط عندي كاملين", "green"),
   *PAIR(N_BO, "نادية فبولونيا، البيرميسو", "وكريم، الريزيدينسا ديالو جديدة", "hijab", "البيرميسو القديم + الريسيفو", "gold"),
   *PAIR(N_MI, "وكريم، الريزيدينسا ديالو جديدة", "الخلاصة ديال هاد الفصل", "man", "الفصل الرابع ليا", "blue"),
   dict(k="rows", at="الخلاصة ديال هاد الفصل", until=None, y=260, gap=125, size=44, rows=[
     ("الكود فيسكال + التعريف", "ID · CF", "الخلاصة ديال هاد الفصل"), ("البيرميسو ولا الريسيفو", "OK", "والبيرميسو صالح ولا مع"),
     ("الريفيزيون والكيلوميترات", "check", "وقبل ما تخلص")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق: كيفاش تقرا الوثيقة", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق والدوكومنتو أونيكو", at=0.1, until="نبداو بالوثيقة الأساسية"),
   dict(k="vs", at="نبداو بالوثيقة الأساسية", until="غادي نقراو هاد الوثيقة", box=VSB,
        right=dict(title="قبل", value="2 وراق", sub="libretto + CDP", icon="file-text", color="grey"),
        left=dict(title="دابا", value="DU", sub="Documento Unico", icon="file-certificate", color="gold"), gap=3.0),
   DOC(0, "غادي نقراو هاد الوثيقة", "السطر التاني: التاريخ"),
   DOC(1, "السطر التاني: التاريخ", "السطر التالت: السمية", done=[0]),
   DOC(2, "السطر التالت: السمية", "السطر الرابع: القوة", done=[0, 1]),
   DOC(3, "السطر الرابع: القوة", "السطر الخامس: نوع الوقود", done=[0, 1, 2]),
   DOC(4, "السطر الخامس: نوع الوقود", "والسطر السادس: الريفيزيون", done=[0, 1, 2, 3]),
   DOC(5, "والسطر السادس: الريفيزيون", "دابا شنو خاص البايع", done=[0, 1, 2, 3, 4]),
   dict(k="vs", at="دابا شنو خاص البايع", until="وكاينة ورقة أخرى مهمة", box=VSB,
        right=dict(title="البايع", value="DU", sub="+ الكارطا + الكود فيسكال", icon="user", color="blue"),
        left=dict(title="نتا", value="ID", sub="+ الكود فيسكال + البيرميسو", icon="license", color="gold"), gap=3.0),
   dict(k="big", text="ATTO DI VENDITA", sub="السينياتور ديال البايع مصدقة", at="وكاينة ورقة أخرى مهمة", until="التصديق كيتدار فالوكالات"),
   dict(k="hub", at="التصديق كيتدار فالوكالات", until="ومن نهار التصديق", box=HUBB, center=["file-certificate", "التصديق"],
        items=[["building-store", "الوكالة", "gold"], ["car", "الأتشي", "blue"], ["road", "الموتوريزاتسيوني", "green"], ["home", "الكوموني", "red"]], gap=1.8),
   dict(k="calendar", at="ومن نهار التصديق", until="ودابا الخلاص ديال الطوموبيل", box=WIDE, day=11, month=1, sub="60 يوم من التصديق"),
   dict(k="big", text="5.000 €", sub="حد الكاش بين جوج ناس · 2023", at="ودابا الخلاص ديال الطوموبيل", until="ونرجعو ليوسف فتورينو"),
   *PAIR(N_TO, "ونرجعو ليوسف فتورينو", "والبايع ديالو جاب", "worker", "بالبونيفيكو، ماشي بالكاش", "green"),
   DOC(3, "والبايع ديالو جاب", "وإلى البايع قال ليك", done=[0, 1, 2]),
   PPL("وإلى البايع قال ليك", "وحتى عقد البيع", ["man", "worker"], [(0, "الوثيقة ضاعت ليا", 1.0, "red"), (1, "جيب نسخة رسمية عاد نشري", 4.0, "green")]),
   dict(k="rows", at="الخلاصة: الوثيقة ديال الطوموبيل", until=None, y=260, gap=125, size=44, rows=[
     ("الوثيقة ديال الطوموبيل", "DU", "الخلاصة: الوثيقة ديال الطوموبيل"), ("عقد البيع مصدق", "OK", "عقد البيع بسينياتور"),
     ("الخلاص", "بونيفيكو", "والخلاص بالبونيفيكو")]),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · المغرب: الماتريكولا المغربية والعطلة", src=S_MAR, items=[
   dict(k="chapter", num="04", title="الطوموبيل بين المغرب وإيطاليا", at=0.1, until="نبداو بالحالة اللولى"),
   *PAIR(MED_MI, "نبداو بالحالة اللولى", "القانون الإيطالي، فالمادة", "man", "جيت بالطوموبيل من كازا", "gold"),
   dict(k="big", text="3 شهور", sub="من الريزيدينسا · art. 93-bis", at="القانون الإيطالي، فالمادة", until="كريم خدا الريزيدينسا"),
   dict(k="calendar", at="كريم خدا الريزيدينسا", until="وإلى ما دارش؟", box=WIDE, day=1, month=5, sub="الأجل ديال كريم · 2027"),
   dict(k="steps", at="وإلى ما دارش؟", until="وشكون اللي ما داخلش", box=MID, bad=True, steps=[
     ["الخطية", "400-1.600 €"], ["الوراق كيتحيدو", "2"], ["30 يوم", "3"], ["الحجز", "4"]], gap=2.4, check_after=999),
   PPL("وشكون اللي ما داخلش", "ولكن إلى كنتي ساكن فإيطاليا", ["elder", "man"], [(0, "أنا مول الطوموبيل وساكن فالمغرب", 1.0, "gold"), (1, "وأنا كنسوق وهو حدايا", 4.5, "green")]),
   dict(k="vs", at="ولكن إلى كنتي ساكن فإيطاليا", until="وشنو مع اللي ماشي ساكن", box=VSB,
        right=dict(title="بلا ورقة", value="250-1.000", sub="euro", icon="alert-triangle", color="red"),
        left=dict(title="ورقة مسينية", value="بتاريخ", sub="علاش وشحال من وقت", icon="file-text", color="green"), gap=3.0),
   dict(k="big", text="1 عام", sub="لي ما عندوش الريزيدينسا · art. 132", at="وشنو مع اللي ماشي ساكن", until="ونصيحة لكريم"),
   *PAIR(N_MI, "ونصيحة لكريم", "دابا الحالة التانية", "man", "نسول الوكالة على الثمن", "blue"),
   MAPF(MED_SHIP, "دابا الحالة التانية", "الديوانة المغربية كتسمح"),
   dict(k="big", text="180 يوم", sub="فالعام · ADII", at="الديوانة المغربية كتسمح", until="وإلى فاتت المدة"),
   dict(k="bars", at="وإلى فاتت المدة", until="والأسورانس: الكارط الخضرا", box=BARB, bars=[
     ["حتى 30 يوم", 1000, "1.000 DH", "gold"], ["31-60", 2500, "2.500 DH", "gold"], ["61-180", 5000, "5.000 DH", "red"], ["فوق 180", 10000, "10.000 DH", "red"]]),
   dict(k="icons", at="والأسورانس: الكارط الخضرا", until="والطوموبيل خاصها تكون باسمك", box=ICB, cols=2, items=[
     ["shield-check", "الكارط الخضرا · المغرب", "green"], ["ship", "أسورانس فالبور", "gold"]], gap=1.6),
   dict(k="big", text="PROCURA", sub="إلى الطوموبيل ماشي باسمك", at="والطوموبيل خاصها تكون باسمك", until="وشكون يسوقها فالمغرب؟"),
   dict(k="map", at="وشكون يسوقها فالمغرب؟", until="إلى عجبك هاد الشرح", box=BIGMAP, **MAROC_T),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والثمن", src=S_COST, items=[
   dict(k="chapter", num="05", title="الخطوات والمدة والثمن", at=0.1, until="الخطوة اللولى"),
   dict(k="steps", at="الخطوة اللولى", until="الخطوة التالتة", box=MID, steps=[
     ["الثمن + الفحص", "1"], ["التصديق فالوكالة", "2"], ["التسجيل", "3"], ["DU جديد", "4"], ["الأسورانس", "5"]], gap=4.0, check_after=999),
   dict(k="calendar", at="الخطوة التالتة", until="الخطوة الرابعة", box=WIDE, day=12, month=3, sub="آخر أجل · التصديق 11/1/2027"),
   dict(k="big", text="DU", sub="بسمية يوسف", at="الخطوة الرابعة", until="والخطوة الخامسة"),
   dict(k="text", text="الأسورانس قبل ما تخرج بالطوموبيل", at="والخطوة الخامسة", until="دابا الثمن. شكون"),
   PPL("دابا الثمن. شكون", "الثمن فيه جوج ديال الأجزاء", ["man", "worker"], [(0, "شكون يخلص الباساج؟", 1.0, "gold"), (1, "فالعادة اللي كيشري", 4.0, "green")]),
   dict(k="rows", at="الثمن فيه جوج ديال الأجزاء", until="والجزء التاني هو الضريبة", y=230, gap=120, size=44, rows=[
     ("الأتشي", "27,00 €", "مصاريف الأتشي"), ("الموتوريزاتسيوني", "10,20 €", "مصاريف الموتوريزاتسيوني"),
     ("التنبر ديال الطلب", "32,00 €", "التنبر ديال الطلب"), ("التنبر ديال الوثيقة", "16,00 €", "والتنبر ديال الوثيقة"),
     ("المجموع", "101,20 €", "المجموع: مية وواحد")]),
   dict(k="big", text="150,81 €", sub="IPT · max 53 kW", at="والجزء التاني هو الضريبة", until="والبروفينشا تقدر تزيد"),
   dict(k="big", text="+30%", sub="حتى لهنا كتزيد البروفينشا", at="والبروفينشا تقدر تزيد", until="وبزاف ديال البروفينشات الكبار"),
   dict(k="map", at="وبزاف ديال البروفينشات الكبار", until="نحسبو ليوسف", box=BIGMAP, **IT_5),
   *PAIR(N_TO, "نحسبو ليوسف", "وإلى كانت نفس الطوموبيل", "worker", "51 كيلوواط فتورينو", "gold"),
   dict(k="bars", at="وإلى كانت نفس الطوموبيل", until="وزيد على هادشي الخدمة", box=BARB, bars=[
     ["بلا زيادة", 252, "252 €", "green"], ["تورينو", 297, "297 € · +30%", "gold"]]),
   dict(k="vs", at="وزيد على هادشي الخدمة", until="وإلى كانت الطوموبيل أكبر", box=VSB,
        right=dict(title="الوكالة", value="50-150", sub="euro · حسب الحالة", icon="building-store", color="blue"),
        left=dict(title="يوسف فالمجموع", value="350-450", sub="euro تقريبا", icon="calculator", color="gold"), gap=3.0),
   dict(k="warn", text="طوموبيل أقوى = إيبيتي أغلى · طلب الحساب قبل ما تشري", at="وإلى كانت الطوموبيل أكبر", until="وفالوكالة، سول", y=600),
   dict(k="icons", at="وفالوكالة، سول", until="الخلاصة: التصديق", box=ICB, cols=2, items=[
     ["building-store", "سول على الثمن", "green"], ["receipt", "ريسيفو مفصل", "gold"]], gap=1.6),
   dict(k="cards", at="الخلاصة: التصديق", until=None, box=WIDE, cols=3,
        cards=[["file-certificate", "التصديق", "1"], ["calendar", "60 يوم", "2"], ["shield-check", "الأسورانس", "3"],
               ["coin-euro", "101,20 €", "fix"], ["percentage", "IPT", "+30%"], ["building-store", "الوكالة", "50-150"]], gap=1.0),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الأسورانس والحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الأسورانس والحالات الخاصة", at=0.1, until="فإيطاليا، الأسورانس ديال الطوموبيل واجبة"),
   dict(k="big", text="RC AUTO", sub="واجبة · حتى الطوموبيل الواقفة فالزنقة", at="فإيطاليا، الأسورانس ديال الطوموبيل واجبة", until="واللي كيدير أسورانس لأول مرة"),
   dict(k="vs", at="واللي كيدير أسورانس لأول مرة", until="ورد البال: نفس الكلاسة", box=VSB,
        right=dict(title="أول مرة", value="14", sub="الكلاسة", icon="user", color="red"),
        left=dict(title="العائلية", value="الكلاسة ديال الدار", sub="5 سنين بلا حادثة", icon="users", color="green"), gap=3.0),
   dict(k="hub", at="ورد البال: نفس الكلاسة", until="ونرجعو لنادية فبولونيا", box=HUBB, center=["shield-check", "قارن"],
        items=[["building-bank", "شركة 1", "blue"], ["building-bank", "شركة 2", "gold"], ["building-bank", "شركة 3", "green"]], gap=1.8),
   *PAIR(N_BO, "ونرجعو لنادية فبولونيا", "ولكن نادية عندها قاعدة أخرى", "hijab", "الكلاسة 1 ديال خويا", "green"),
   dict(k="cards", at="ولكن نادية عندها قاعدة أخرى", until="وشنو مع الأسورانس إلى فاتت؟", box=WIDE, cols=4,
        cards=[["calendar", "3 سنين", "neopatentati"], ["car", "75 kW/t", "max"], ["bolt", "105 kW", "max"], ["road", "100 km/h", "autostrada"]], gap=1.2),
   dict(k="vs", at="وشنو مع الأسورانس إلى فاتت؟", until="الحالة التانية: الطوموبيل من عند", box=VSB,
        right=dict(title="بعد ما تسالي", value="15 يوم", sub="للأسورانس ديال عام", icon="calendar", color="gold"),
        left=dict(title="بلا أسورانس", value="866-3.464", sub="euro · 5 نقط", icon="alert-triangle", color="red"), gap=3.0),
   PPL("الحالة التانية: الطوموبيل من عند", "الحالة التالتة: الطوموبيل من عند", ["office", "man"], [(0, "الأوراق علينا", 1.0, "blue"), (1, "الثمن مكتوب عافاك", 4.0, "gold")]),
   PPL("الحالة التالتة: الطوموبيل من عند", "الحالة الرابعة: نتا اللي كتبيع", ["elder", "worker"], [(0, "خود الطوموبيل ديالي", 1.0, "gold"), (1, "والباساج كامل", 4.0, "green")]),
   dict(k="steps", at="الحالة الرابعة: نتا اللي كتبيع", until="الحالة الخامسة: الضريبة", box=MID, steps=[
     ["بعتي", "1"], ["الوكالة مع الشاري", "2"], ["التصديق", "3"], ["عاد عطيه الساروت", "4"]], gap=2.5, check_after=999),
   dict(k="icons", at="الحالة الخامسة: الضريبة", until="الحالة السادسة: البيرميسو", box=ICB, cols=3, items=[
     ["receipt-tax", "ضريبة الريجيون", "gold"], ["bolt", "القوة ديال الموطور", "blue"], ["calendar", "إمتى تخلص", "green"]], gap=1.4),
   dict(k="text", text="البيرميسو تسالى؟ الطوموبيل ديالك · جدد فالوقت", at="الحالة السادسة: البيرميسو", until="وفي الأخير، يوسف"),
   *PAIR(N_TO, "وفي الأخير، يوسف", None, "worker", "قارنت 4 ديال الشركات", "blue"),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير إلى وقع المشكل", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء اللي خاصك تبعد عليها", at=0.1, until="الغلطة اللولى"),
   PPL("الغلطة اللولى", "الغلطة التانية", ["man", "worker"], [(0, "الباساج؟ من بعد", 1.0, "red"), (1, "فاتو 60 يوم", 4.0, "red")]),
   dict(k="big", text="5.000 €", sub="فوقها ما كاينش الكاش", at="الغلطة التانية", until="الغلطة التالتة"),
   dict(k="vs", at="الغلطة التالتة", until="الغلطة الرابعة", box=VSB,
        right=dict(title="خوه ولا صاحبو", value="لا", sub="ما تخلصش", icon="x", color="red"),
        left=dict(title="السمية فالوثيقة", value="نفس البايع", sub="C.2 · intestatario", icon="user", color="green"), gap=3.0),
   PPL("الغلطة الرابعة", "الغلطة الخامسة", ["man", "woman"], [(0, "صيفط ليا العربون دابا", 1.0, "red"), (1, "نشوف الطوموبيل اللول", 4.0, "green")]),
   dict(k="big", text="173-694 €", sub="بلا ريفيزيون · art. 80", at="الغلطة الخامسة", until="الغلطة السادسة"),
   dict(k="vs", at="الغلطة السادسة", until="الغلطة السابعة", box=VSB,
        right=dict(title="الأسورانس ديال البايع", value="ماشي ديالك", sub="", icon="x", color="red"),
        left=dict(title="الأسورانس باسمك", value="قبل ما تخرج", sub="RC auto", icon="shield-check", color="green"), gap=3.0),
   *PAIR(MED_MI, "الغلطة السابعة", "الغلطة التامنة", "man", "فاتو 3 شهور", "red"),
   dict(k="map", at="الغلطة التامنة", until="الغلطة التاسعة", box=BIGMAP, **MAROC_C),
   dict(k="icons", at="الغلطة التاسعة", until="الغلطة العاشرة", box=ICB, cols=2, items=[
     ["shield-check", "المغرب مشطب", "red"], ["file-text", "بلا بروكيراسيون", "red"]], gap=1.6),
   dict(k="big", text="105 kW", sub="الحد للي جاب البيرمي جديد", at="الغلطة العاشرة", until="والغلطة الحداش"),
   dict(k="icons", at="والغلطة الحداش", until="والغلطة الطناش", box=ICB, cols=2, items=[
     ["road", "جرب الطوموبيل", "gold"], ["tool", "ميكانيسيان تيق فيه", "blue"]], gap=1.6),
   dict(k="warn", text="ما تعطيش الوراق ديالك باش يسجلو طوموبيل باسمك", at="والغلطة الطناش", until="دابا، شنو دير إلى وقع المشكل؟", y=600),
   dict(k="steps", at="دابا، شنو دير إلى وقع المشكل؟", until="إلى كنتي اللي باع", box=MID, steps=[
     ["بلا تصديق = بلا باساج", "1"], ["ما تخلصش الباقي", "2"], ["خبي الميساجات", "3"], ["محامي ولا جمعية", "4"]], gap=2.5, check_after=999),
   PPL("إلى كنتي اللي باع", "إلى جاتك خطية", ["office", "man"], [(0, "ورّينا عقد البيع المصدق", 1.0, "blue"), (1, "هاهو، بالتاريخ", 4.0, "green")]),
   dict(k="vs", at="إلى جاتك خطية", until="وإلى كريم، فالطوموبيل المغربية", box=VSB,
        right=dict(title="تاريخ الخطية", value="؟", sub="", icon="receipt", color="red"),
        left=dict(title="تاريخ التصديق", value="قبل", sub="atto autenticato", icon="file-certificate", color="green"), gap=3.0),
   dict(k="big", text="30 يوم", sub="من بعد الخطية · سجل ولا خرج", at="وإلى كريم، فالطوموبيل المغربية", until="والقاعدة الذهبية"),
   dict(k="cards", at="والقاعدة الذهبية", until="الخلاصة: الباساج فالوقت", box=WIDE, cols=5,
        cards=[["file-certificate", "عقد البيع", ""], ["receipt", "الوكالة", ""], ["building-bank", "البونيفيكو", ""], ["shield-check", "الأسورانس", ""], ["tool", "الريفيزيون", ""]], gap=0.9),
   dict(k="rows", at="الخلاصة: الباساج فالوقت", until=None, y=260, gap=125, size=44, rows=[
     ("الباساج", "60 يوم", "الخلاصة: الباساج فالوقت"), ("الخلاص", "بونيفيكو", "الخلاص بالبونيفيكو"),
     ("الأسورانس + الريفيزيون", "OK", "الأسورانس ديالك، الريفيزيون")]),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول:"),
   QA("السؤال اللول:", "السؤال التاني:", "hijab", "البيرميسو فالتجديد؟", "القديم + الريسيفو", "gold"),
   QA("السؤال التاني:", "السؤال التالت:", "man", "شحال عندي للباساج؟", "60 يوم من التصديق", "blue"),
   QA("السؤال التالت:", "السؤال الرابع:", "worker", "شكون يخلص؟", "فالعادة اللي كيشري", "gold"),
   dict(k="bars", at="السؤال الرابع:", until="السؤال الخامس:", box=BARB, bars=[
     ["بلا زيادة", 252, "252 €", "green"], ["البروفينشا الكبيرة", 297, "297 € · +30%", "gold"]]),
   QA("السؤال الخامس:", "السؤال السادس:", "woman", "بالكاش؟", "تحت 5.000 أورو · البونيفيكو أحسن", "blue"),
   *PAIR(MED_MI, "السؤال السادس:", "السؤال السابع:", "man", "جبتها من المغرب", "gold"),
   QA("السؤال السابع:", "السؤال التامن:", "elder", "نسوق طوموبيل باباك؟", "إيه إلى هو راكب", "green"),
   QA("السؤال التامن:", "السؤال التاسع:", "man", "طوموبيل خويا للمغرب؟", "بروكيراسيون + الكارط الخضرا", "gold"),
   *PAIR(MAROC_T, "السؤال التاسع:", "السؤال العاشر:", "worker", "شحال تبقى فالمغرب؟", "blue"),
   QA("السؤال العاشر:", "السؤال الحداش:", "girl", "البيرمي جديد", "75 kW/t · 105 kW", "gold"),
   QA("السؤال الحداش:", "السؤال الطناش:", "hijab", "الأسورانس غالية", "الأسورانس العائلية + قارن", "blue"),
   QA("السؤال الطناش:", "السؤال التلطاش:", "man", "تسالات البارح", "15 يوم · جددها دابا", "gold"),
   QA("السؤال التلطاش:", "السؤال الربعطاش:", "worker", "الكيلوميترات الحقيقية؟", "البورطالي بالماتريكولا", "blue"),
   QA("السؤال الربعطاش:", "السؤال الخمسطاش:", "woman", "الوكالة واجبة؟", "لا · الأتشي ولا الموتوريزاتسيوني", "gold"),
   QA("السؤال الخمسطاش:", "السؤال السطاش:", "man", "بعتها وجاتني خطية", "التاريخ + عقد البيع", "blue"),
   dict(k="vs", at="السؤال السطاش:", until="السؤال السبعطاش:", box=VSB,
        right=dict(title="الموتوريزاتسيوني", value="45 €", sub="revisione", icon="road", color="blue"),
        left=dict(title="مراكز خاصة", value="79,02 €", sub="revisione", icon="tool", color="gold"), gap=3.0),
   QA("السؤال السبعطاش:", "وإلى عندك سؤال آخر", "girl", "من الموطور للطوموبيل؟", "إيه · 5 سنين بلا حادثة", "green"),
   PPL("وإلى عندك سؤال آخر", None, ["man", "hijab"], [(0, "كتب سؤالك", 1.0, "gold"), (1, "فالكومونتير", 3.0, "blue")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: الوراق ديالك"),
   dict(k="rows", at="واحد: الوراق ديالك", until="ستة: حسب الثمن", y=210, gap=110, size=42, rows=[
     ("الوراق ديالك", "1", "واحد: الوراق ديالك"),
     ("قرا الدوكومنتو أونيكو", "2", "جوج: قرا الوثيقة"),
     ("الكيلوميترات", "3", "تلاتة: شوف الكيلوميترات"),
     ("بونيفيكو · بلا عربون", "4", "ربعة: خلص بالبونيفيكو"),
     ("التصديق + 60 يوم", "5", "خمسة: صدق السينياتور"),
   ]),
   dict(k="rows", at="ستة: حسب الثمن", until="ونرجعو للتلاتة ديالنا", y=210, gap=110, size=42, rows=[
     ("الثابت + الإيبيتي + الوكالة", "6", "ستة: حسب الثمن"),
     ("الأسورانس باسمك", "7", "سبعة: دير الأسورانس"),
     ("البيرمي جديد: شوف القوة", "8", "تمنية: إلى جبتي"),
     ("الماتريكولا المغربية · 3 شهور", "9", "تسعود: إلى عندك"),
     ("المغرب · 180 يوم", "10", "عشرة: إلى هابط"),
   ]),
   dict(k="map", at="ونرجعو للتلاتة ديالنا", until="نادية فبولونيا اختارت", box=BIGMAP, **IT_3),
   *PAIR(N_BO, "نادية فبولونيا اختارت", "وكريم فميلانو حسب", "hijab", "طوموبيل صغيرة", "green"),
   *PAIR(MED_MI, "وكريم فميلانو حسب", "وإلى نسيتي شي حاجة", "man", "قررت قبل الأجل", "gold"),
   dict(k="cards", at="وإلى نسيتي شي حاجة", until="والأرقام اللي خاصك تحفظ", box=WIDE, cols=3,
        cards=[["id", "الشروط", "02"], ["file-text", "الوراق", "03"], ["map-pin", "المغرب", "04"],
               ["coin-euro", "الثمن", "05"], ["shield-check", "الأسورانس", "06"], ["alert-triangle", "الأخطاء", "07"]], gap=1.0),
   dict(k="cards", at="والأرقام اللي خاصك تحفظ", until="وتفكر: هاد الأرقام", box=WIDE, cols=3,
        cards=[["calendar", "60 يوم", "passaggio"], ["coin-euro", "101,20 €", "fisso"], ["cash", "5.000 €", "contanti"],
               ["shield-check", "15 يوم", "RC"], ["map-pin", "3 شهور", "93-bis"], ["ship", "180 يوم", "Maroc"]], gap=1.0),
   dict(k="warn", text="أرقام هاد العام · القواعد كتبدل · سول الوكالة قبل ما تخلص", at="وتفكر: هاد الأرقام", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="وقول لينا فالكومونتير", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("وقول لينا فالكومونتير", "وصيفط هاد الفيديو", ["man", "hijab"], [(0, "شريت من عند صاحبي", 1.5, "gold"), (1, "وأنا من الإعلانات", 3.5, "blue")]),
   dict(k="map", at="وصيفط هاد الفيديو", until="محتوى إخباري", box=BIGMAP, **MED_SHIP),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية", at="محتوى إخباري", until=None, y=600),
 ]),
]

THUMB = dict(
  title=[("شريتي طوموبيل مستعملة؟", GOLD), "الباساج فـ60 يوم", "والماتريكولا المغربية"],
  num="101,20 €", numsub="الثمن الثابت ديال الباساج",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
