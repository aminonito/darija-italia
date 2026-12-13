import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-13-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-13-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-13-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
# tagli dopo il controllo dell'audio: frasi troncate o saltate dal TTS
_cut("A", " يلاه نبداو.")
_cut("D", " مع شي واحد محتاجو")
_cut("G", " بزاف ديال المشاكل كتحل بورقة وحدة كانت ناقصة.")
_cut("H", " حتى وهي فالمغرب")
_cut("H", "\n\nوإلى عندك سؤال آخر، كتبو فالكومونتير، ونجاوبوك فالفيديو الجاي.")

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · INPS msg 3863/2025 · Citi (pagamenti INPS estero) · Conv. Italia-Marocco 1972"
S_REQ = "INPS «Prestazioni inesportabili» agg. 1/10/2026 · Pensionioggi 2018 · Bladi 21/10/2026 + INCA 2025 (nessun accordo sicurezza sociale)"
S_IT = "Citi pagina INPS · INPS msg 3863/2025 · D.Lgs. 286/1998 art. 9 (carta, 12 mesi) · calcoli nostri"
S_MA = "Convenzione Italia-Marocco (Rabat 7/6/1972, L. 504/1981) art. 18 · INPS «Normativa fiscale residenti all'estero» · Fiscomania 2/12/2025"
S_PASSI = "INPS msg 3863/2025 + Pensionioggi 19/12/2025 (Citibank, Western Union, 6.300 €) · Citi · calcoli nostri (cambio ≈ 10,9)"
S_FISC = "CGI Maroc art. 60 e 76: Wafir agg. 26/11/2026 + Bladi 25/7/2025 + Le360 8/8/2024 · calcoli nostri"
S_ERR = "INPS msg 3863/2025 + Sky TG24 25/12/2025 + Pensionioggi (esistenza in vita) · Bladi 30/7/2025 (80%)"
S_QA = "Fonti dei capitoli 02-07 · registro: assegno sociale 27/11, reversibilità 9/12"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_TB = dict(view="med", hl=["ITA", "MAR"], route=["Torino", "Beni Mellal", "plane"], pins=["Torino", "Beni Mellal"], labels=False)
MED_BC = dict(view="med", hl=["ITA", "MAR"], route=["Bologna", "Casablanca", "plane"], pins=["Bologna", "Casablanca"], labels=False)
MED_BS = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Brescia", "plane"], pins=["Brescia", "Casablanca"], labels=False)
MED = dict(view="med", hl=["ITA", "MAR"], pins=["Milano", "Casablanca"], labels=False)
MAROC_OJ = dict(view="maroc", hl=["MAR"], pins=["Oujda"], labels=False)
MAROC_RB = dict(view="maroc", hl=["MAR"], pins=["Rabat"], labels=False)
MAROC_BM = dict(view="maroc", hl=["MAR"], pins=["Beni Mellal"], labels=False)
MAROC_CA = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
IT_3 = dict(view="italy", pins=["Torino", "Bologna"], labels=False)

CED_ROWS = ["IMPORTO LORDO", "IRPEF", "ADDIZIONALI", "IMPORTO NETTO", "PAESE / MODALITÀ"]
CED_TAGS = ["05 · LORDO", "04 · IRPEF", "03 · ADDIZIONALI", "02 · NETTO", "01 · PAESE"]
def CED(focus, at, until, warn=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="CEDOLINO PENSIONE", rows=CED_ROWS,
                focus=focus, tag=CED_TAGS[focus], done=list(range(focus)), warn=list(warn), doc_at=0.4)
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
 dict(audio="A.wav", text=T["A"], chapter="01 · البانسيون والرجوع للمغرب", src=S_HOME, items=[
   PPL(0.2, "خدمت عمري فإيطاليا", ["elder", "man"], [(0, "باغي نرجع للبلاد", 1.0, "blue"), (1, "والبانسيون؟", 4.0, "gold")]),
   dict(k="head", text="البانسيون ديال الإينبس فالمغرب", at="خدمت عمري فإيطاليا", until="واش البانسيون غادي تبعني", sub="pensione INPS · rientro in Marocco"),
   dict(k="hub", at="واش البانسيون غادي تبعني", until="إلى ما زال ما مشترك", box=HUBB, center=["building-bank", "البانسيون"],
        items=[["plane", "واش كتبعني؟", "gold"], ["wallet", "شكون كيخلص؟", "blue"], ["receipt-tax", "الضريبة", "red"], ["file-text", "الورقة", "green"]], gap=2.5),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الموضوع مهم", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="map", at="علاش هاد الموضوع مهم", until="ولكن الرجوع للمغرب", box=BIGMAP, **MED_TB),
   dict(k="cards", at="ولكن الرجوع للمغرب", until="غادي نمشيو بالترتيب", box=WIDE, cols=3,
        cards=[["building-bank", "الإينبس", "INPS"], ["receipt-tax", "الضرائب", "fisco IT + MA"], ["x", "فلوس ما كتخرجش", "non esportabili"]], gap=2.5),
   dict(k="steps", at="غادي نمشيو بالترتيب", until="وغادي نحسبو مع أربعة", box=MID, steps=[
     ["شنو كيبعك", "02"], ["إيطاليا", "03"], ["المغرب", "04"], ["الخطوات", "05"], ["الضريبة", "06"], ["الأخطاء", "07"]], gap=3.0, check_after=999),
   dict(k="map", at="وغادي نحسبو مع أربعة", until="الحالة الأولى: الحاج", box=BIGMAP, **IT_3),
   *PAIR(MED_TB, "الحالة الأولى: الحاج", "الحالة التانية: فاطنة", "elder", "عبد القادر · بني ملال", "blue"),
   *PAIR(MED_BC, "الحالة التانية: فاطنة", "الحالة التالتة: سعيد", "woman", "فاطنة · كازا", "gold"),
   *PAIR(MED_BS, "الحالة التالتة: سعيد", "والحالة الرابعة: خديجة", "worker", "سعيد · جوج بلدان", "green"),
   *PAIR(MAROC_OJ, "والحالة الرابعة: خديجة", "وفهاد الدليل غادي تلقى", "hijab", "خديجة · وجدة", "red"),
   dict(k="icons", at="وفهاد الدليل غادي تلقى", until="وشي حاجة مهمة من الأول", box=WIDE, cols=3,
        items=[["file-text", "الورقة خانة بخانة", "blue"], ["calculator", "الحساب رقم برقم", "gold"], ["clipboard-check", "اللائحة", "green"]], gap=2.0),
   dict(k="cards", at="وشي حاجة مهمة من الأول", until="وقبل ما نبداو", box=WIDE, cols=3,
        cards=[["users", "الباترونا", "patronato"], ["building-bank", "الإينبس", "INPS"], ["calculator", "المحاسب", "Maroc · DGI"]], gap=2.5),
   PPL("وقبل ما نبداو", None, ["girl", "elder"], [(0, "سيفي الفيديو", 2.0, "green"), (1, "صيفطو للواليد", 5.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · شنو كيبعك وشنو كيوقف", src=S_REQ, items=[
   dict(k="chapter", num="02", title="شنو كيبعك للمغرب", at=0.1, until="القاعدة الأساسية بسيطة"),
   dict(k="vs", at="القاعدة الأساسية بسيطة", until="هادي هي البانسيون ديال الشيخوخة", box=VSB,
        right=dict(title="من الكوتيزاسيون", value="كتبعك", sub="pensione contributiva", icon="check", color="green"),
        left=dict(title="المساعدات", value="كتوقف", sub="prestazioni assistenziali", icon="x", color="red"), gap=10.0),
   dict(k="cards", at="هادي هي البانسيون ديال الشيخوخة", until="هاد النوع كيتخلص حتى برا", box=WIDE, cols=4,
        cards=[["user", "الشيخوخة", "vecchiaia"], ["clock", "المسبقة", "anticipata"], ["stethoscope", "العجز", "invalidità INPS"], ["heart", "الأرملة", "superstiti"]], gap=1.6),
   dict(k="map", at="هاد النوع كيتخلص حتى برا", until="النوع التاني هو المساعدات", box=BIGMAP, **MED),
   dict(k="icons", at="النوع التاني هو المساعدات", until="علاش هاد الفرق", box=WIDE, cols=2,
        items=[["wallet", "على حساب الحاجة", "gold"], ["home", "مربوطة بالسكنى", "blue"]], gap=2.5),
   *PAIR(N_TO, "علاش هاد الفرق", "فاللائحة اللي كتنشرها", "elder", "خلصتها بالخدمة ديالي", "green"),
   dict(k="cards", at="فاللائحة اللي كتنشرها", until="هاد اللائحة مكتوبة", box=WIDE, cols=2,
        cards=[["x", "الأسينيو سوسيالي", "assegno sociale"], ["x", "العجز المدني", "invalidità civile"], ["alert-triangle", "الزيادة الاجتماعية", "maggiorazione sociale"], ["alert-triangle", "التكملة", "integrazione al minimo"]], gap=2.2),
   dict(k="map", at="هاد اللائحة مكتوبة", until="إذن إلى البانسيون ديالك فيها تكملة", box=BIGMAP, **MED),
   dict(k="warn", text="فيها تكملة؟ سول الإينبس قبل ما تبدل الإقامة", at="إذن إلى البانسيون ديالك فيها تكملة", until="نرجعو لفاطنة", y=600),
   *PAIR(N_BO, "نرجعو لفاطنة", "يعني كتخسر قريب", "woman", "الأسينيو كيوقف", "red"),
   dict(k="big", text="≈ 7.100 €", sub="فالعام · الأسينيو سوسيالي", at="يعني كتخسر قريب", until="وحتى بلا ما تبدل الإقامة"),
   dict(k="big", text="29", sub="يوم متابعين برا = كيتوقف", at="وحتى بلا ما تبدل الإقامة", until="هادشي شرحناه بالتفصيل"),
   dict(k="text", text="الدليل ديال الأسينيو سوسيالي · 27 نونبر", at="هادشي شرحناه بالتفصيل", until="دابا سعيد", size=58),
   *PAIR(MED_BS, "دابا سعيد", "كاينة اتفاقية توقعات فروما", "worker", "العامات ديال المغرب؟", "gold"),
   dict(k="calendar", at="كاينة اتفاقية توقعات فروما", until="شنو كيعني هادشي", box=WIDE, day=18, month=2, sub="1994 · ما زال ما صادقاتش عليها إيطاليا"),
   dict(k="vs", at="شنو كيعني هادشي", until="إذن سعيد خاصو", box=VSB,
        right=dict(title="الضمان المغربي", value="15", sub="عام · CNSS", icon="map-pin", color="gold"),
        left=dict(title="الإينبس", value="20", sub="عام · INPS", icon="building-bank", color="blue"), gap=3.0),
   dict(k="steps", at="إذن سعيد خاصو", until="وخديجة؟ البانسيون ديال الأرملة", box=MID, steps=[
     ["العمر", "67"], ["عامات الكوتيزاسيون", "20"], ["سعيد فإيطاليا", "20"]], gap=4.0),
   *PAIR(MAROC_OJ, "وخديجة؟ البانسيون ديال الأرملة", "والحاج عبد القادر؟ البانسيون ديالو", "hijab", "كتخلص فالمغرب", "green"),
   *PAIR(MAROC_BM, "والحاج عبد القادر؟ البانسيون ديالو", None, "elder", "حتى لبني ملال", "green"),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الخطوات فإيطاليا قبل ما تمشي", src=S_IT, items=[
   dict(k="chapter", num="03", title="فإيطاليا قبل ما تمشي", at=0.1, until="أول حاجة: خبر الإينبس"),
   *PAIR(N_TO, "أول حاجة: خبر الإينبس", "علاش؟ حيت البنكة", "office", "العنوان + الحساب", "blue"),
   dict(k="vs", at="علاش؟ حيت البنكة", until="التانية: قبل ما تخرج", box=VSB,
        right=dict(title="الإيميل · التيليفون", value="لا", sub="Citi ما كتقبلش", icon="x", color="red"),
        left=dict(title="الإينبس · الباترونا", value="إيه", sub="sede INPS", icon="building-bank", color="green"), gap=3.5),
   dict(k="icons", at="التانية: قبل ما تخرج", until="من المغرب، الدخول", box=WIDE, cols=3,
        items=[["id", "السبيد · الكارطا", "blue"], ["phone", "التيليفون", "gold"], ["mail", "الإيميل", "green"]], gap=2.0),
   dict(k="cards", at="من المغرب، الدخول", until="التالتة: الكوموني", box=WIDE, cols=3,
        cards=[["file-text", "الورقة ديال الشهر", "cedolino"], ["receipt", "ورقة المداخيل", "CU"], ["mail", "الرسائل", "INPS"]], gap=2.0),
   *PAIR(N_TO, "التالتة: الكوموني", "وإلى كانت عندك حتى نتا", "clerk", "خبر الكوموني", "gold"),
   dict(k="map", at="وإلى كانت عندك حتى نتا", until="الرابعة: الكارطا", box=BIGMAP, **MAROC_RB),
   dict(k="big", text="12", sub="شهر متابعين برا أوروبا = الكارطا كتتحيد", at="الرابعة: الكارطا", until="يعني إلى رجعتي من بعد عامين"),
   PPL("يعني إلى رجعتي من بعد عامين", "الخامسة: جمع الوراق", ["man", "clerk"], [(0, "رجعت من بعد عامين", 0.8, "blue"), (1, "الكارطا تحيدات", 3.5, "red")]),
   dict(k="icons", at="الخامسة: جمع الوراق", until="خليهم عندك فالتيليفون", box=WIDE, cols=4,
        items=[["file-text", "البانسيون", "blue"], ["id", "الكارطا", "gold"], ["license", "الكود فيسكالي", "green"], ["building-bank", "الحساب", "blue"]], gap=1.5),
   PPL("خليهم عندك فالتيليفون", "دابا نقراو مع بعض", ["elder"], [(0, "نسخة فالتيليفون", 1.0, "green")]),
   dict(k="text", text="كيفاش تقرا الورقة ديال البانسيون", at="دابا نقراو مع بعض", until="الخانة اللولة: الإمبورتو", size=60),
   CED(0, "الخانة اللولة: الإمبورتو", "الخانة التانية: الإيربيف"),
   CED(1, "الخانة التانية: الإيربيف", "الخانة التالتة: الأديسيونالي"),
   CED(2, "الخانة التالتة: الأديسيونالي", "الخانة الرابعة: الإمبورتو"),
   CED(3, "الخانة الرابعة: الإمبورتو", "والخانة الخامسة: البلاد"),
   CED(4, "والخانة الخامسة: البلاد", "ملي كيتبدل كلشي"),
   dict(k="vs", at="ملي كيتبدل كلشي", until="والحاج عبد القادر؟ كان باغي", box=VSB,
        right=dict(title="قبل", value="ITALIA", sub="IRPEF كتتقطع", icon="map-pin", color="red"),
        left=dict(title="من بعد", value="MAROCCO", sub="IRPEF 0 · بالاتفاقية", icon="check", color="green"), gap=3.5),
   *PAIR(MED_TB, "والحاج عبد القادر؟ كان باغي", "هادشي ممكن يمشي", "elder", "نخلي الحساب فطورينو؟", "gold"),
   dict(k="steps", at="هادشي ممكن يمشي", until="الطريق الصحيح هو اللي شرحنا", box=MID, bad=True, steps=[
     ["على الورق ساكن فإيطاليا", "1"], ["الضريبة الإيطالية كتبقى", "2"], ["مصاريف البنكة", "3"], ["المراقبة", "4"]], gap=3.0, check_after=999),
   dict(k="steps", at="الطريق الصحيح هو اللي شرحنا", until=None, box=MID, steps=[
     ["خبر", "1"], ["بدل", "2"], ["تبع الورقة", "3"]], gap=1.5),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الوراق من المغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="الوراق من المغرب", at=0.1, until="الورقة اللولة والمهمة"),
   *PAIR(MAROC_RB, "الورقة اللولة والمهمة", "علاش كتحتاجها", "office", "الإقامة الضريبية", "gold"),
   dict(k="vs", at="علاش كتحتاجها", until="وبين إيطاليا والمغرب كاينة", box=VSB,
        right=dict(title="بلا اتفاقية", value="ITALIA", sub="الضريبة الإيطالية", icon="x", color="red"),
        left=dict(title="مع الاتفاقية", value="MAROC", sub="فين ساكن", icon="check", color="green"), gap=6.0),
   dict(k="calendar", at="وبين إيطاليا والمغرب كاينة", until="الفصل التمنطاش ديالها", box=WIDE, day=7, month=6, sub="1972 · الرباط · خدامة من 1983"),
   dict(k="big", text="18", sub="الفصل · Convenzione art. 18 · pensioni", at="الفصل التمنطاش ديالها", until="يعني الحاج عبد القادر، إلى ولا"),
   *PAIR(MED_TB, "يعني الحاج عبد القادر، إلى ولا", "وردو البال: هادي اتفاقية", "elder", "الضريبة فالمغرب", "green"),
   dict(k="vs", at="وردو البال: هادي اتفاقية", until="ولكن هادشي ما كيوقعش", box=VSB,
        right=dict(title="اتفاقية الضرائب", value="خدامة", sub="1972", icon="receipt-tax", color="green"),
        left=dict(title="الضمان الاجتماعي", value="لا", sub="1994 · ما صادقاتش إيطاليا", icon="x", color="red"), gap=4.0),
   dict(k="steps", at="ولكن هادشي ما كيوقعش", until="ونصيحة صغيرة: ملي تمشي", box=MID, steps=[
     ["المطبوع ديال الإينبس", "EP-I"], ["مديرية الضرائب", "MA"], ["الأصل بالبوسطا", "INPS"]], gap=5.0),
   PPL("ونصيحة صغيرة: ملي تمشي", "الورقة التانية: الحساب", ["elder", "office"], [(0, "باغي الشهادة ديال الإقامة", 0.8, "blue"), (1, "عطيني الكارطا", 4.0, "green")]),
   dict(k="icons", at="الورقة التانية: الحساب", until="وسول البنكة على نوع الحساب", box=WIDE, cols=3,
        items=[["credit-card", "الرقم ديال الحساب", "blue"], ["building-bank", "الكود ديال البنكة", "gold"], ["user", "السمية بالضبط", "green"]], gap=2.0),
   *PAIR(MAROC_BM, "وسول البنكة على نوع الحساب", "الورقة التالتة: الكارطا", "man", "شمن حساب؟", "gold"),
   dict(k="cards", at="الورقة التالتة: الكارطا", until="إلى السمية مكتوبة بطريقة", box=WIDE, cols=2,
        cards=[["id", "الكارطا الوطنية", "CNIE"], ["e-passport", "الباسبور", "passaporto"]], gap=2.0),
   dict(k="vs", at="إلى السمية مكتوبة بطريقة", until="والترجمة؟", box=VSB,
        right=dict(title="الباسبور", value="ABDELKADER", sub="", icon="e-passport", color="gold"),
        left=dict(title="الإينبس", value="ABDELKADIR", sub="صلح قبل", icon="alert-triangle", color="red"), gap=2.5),
   dict(k="steps", at="والترجمة؟", until="وسعيد؟ للعامات", box=MID, steps=[
     ["اللغة الأصلية", "1"], ["ترجمة مطابقة", "2"], ["مصادقة القنصلية", "3"]], gap=4.0),
   *PAIR(MAROC_CA, "وسعيد؟ للعامات", "إلى عجبك هاد الشرح", "worker", "الضمان المغربي", "gold"),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات وكيفاش كتوصل الفلوس", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والخلاص", at=0.1, until="نبداو بالترتيب ديال الخطوات"),
   dict(k="rows", at="نبداو بالترتيب ديال الخطوات", until="دابا شكون اللي كيخلص", y=210, gap=110, size=42, rows=[
     ("الباترونا · الإينبس", "1", "الخطوة اللولة"), ("حساب فالمغرب", "2", "الخطوة التانية"), ("بدل الإقامة", "3", "الخطوة التالتة"),
     ("خبر الإينبس", "4", "الخطوة الرابعة"), ("المطبوع + الشهادة", "5", "الخطوة الخامسة"), ("تبع الورقة كل شهر", "6", "والخطوة السادسة")]),
   dict(k="hub", at="دابا شكون اللي كيخلص", until="يعني من بعد ما تبدل الإقامة", box=HUBB, center=["building-bank", "سيتي بانك"],
        items=[["file-text", "الإينبس", "blue"], ["world", "برا إيطاليا", "gold"], ["calendar", "من 2012", "green"], ["credit-card", "الحساب", "blue"]], gap=2.0),
   *PAIR(MED_TB, "يعني من بعد ما تبدل الإقامة", "كيفاش كتوصل الفلوس؟ كاينين", "elder", "الفلوس من سيتي بانك", "blue"),
   dict(k="vs", at="كيفاش كتوصل الفلوس؟ كاينين", until="والكاش ما كيتقبلش", box=VSB,
        right=dict(title="الحساب البنكي", value="1", sub="الطريقة الأساسية", icon="building-bank", color="green"),
        left=dict(title="ويسترن يونيون", value="2", sub="كاش · فشي حالات", icon="cash", color="gold"), gap=5.0),
   dict(k="big", text="6.300 €", sub="فوقها الكاش ما كيتقبلش", at="والكاش ما كيتقبلش", until="نحسبو مع الحاج عبد القادر"),
   *PAIR(MAROC_BM, "نحسبو مع الحاج عبد القادر", "يعني فالعام", "elder", "1.100 € × 13", "gold"),
   dict(k="bars", at="يعني فالعام", until="وقريب من مية وخمسة وخمسين", box=BARB, bars=[
     ["فالشهر", 1100, "1.100 €", "blue"], ["فالشهر بالدرهم", 11990, "≈ 12.000 DH", "gold"], ["فالعام", 14300, "14.300 €", "green"]]),
   dict(k="big", text="≈ 155.870 DH", sub="1 € ≈ 10,9 DH · cambio indicativo", at="وقريب من مية وخمسة وخمسين", until="وإلى الإينبس ما زال"),
   PPL("وإلى الإينبس ما زال", "الفلوس اللي تقطعات", ["elder", "office"], [(0, "مازال كيقطعو ليا", 0.8, "red"), (1, "صيفط المطبوع", 4.0, "green")]),
   dict(k="steps", at="الفلوس اللي تقطعات", until="ونصيحة أخرى", box=MID, steps=[
     ["الشهادة ديال المغرب", "1"], ["الضرائب الإيطالية", "2"], ["الباترونا", "3"]], gap=4.0),
   dict(k="icons", at="ونصيحة أخرى", until="والثمن؟", box=WIDE, cols=2,
        items=[["pig-money", "شوية ديال الفلوس فجنب", "gold"], ["clock", "تأخير ممكن", "red"]], gap=2.5),
   dict(k="cards", at="والثمن؟", until=None, box=WIDE, cols=3,
        cards=[["building-bank", "الإينبس", "nessun costo trovato"], ["credit-card", "البنكة", "commissioni"], ["calculator", "المحاسب", "onorario"]], gap=2.5),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الضريبة فالمغرب والحالات الخاصة", src=S_FISC, items=[
   dict(k="chapter", num="06", title="الضريبة فالمغرب", at=0.1, until="ملي كتولي ساكن فالمغرب"),
   *PAIR(MAROC_RB, "ملي كتولي ساكن فالمغرب", "يعني البانسيون ديال عام", "office", "صرح كل عام", "gold"),
   dict(k="calendar", at="يعني البانسيون ديال عام", until="شنو كيوقع فالحساب", box=WIDE, day=1, month=3, sub="2027 · التصريح على 2026"),
   dict(k="rows", at="شنو كيوقع فالحساب", until="ردو البال: تمانين", y=260, gap=150, size=46, rows=[
     ("التخفيض على البانسيون", "70% · 40%", "أولا، كاين تخفيض"), ("اللائحة ديال الضريبة", "IR", "من بعد كتطبق"), ("التخفيض من الضريبة", "80%", "ومن بعد، كاين الامتياز")]),
   dict(k="vs", at="ردو البال: تمانين", until="وهادي هي الغلطة", box=VSB,
        right=dict(title="من الضريبة", value="80%", sub="إيه", icon="check", color="green"),
        left=dict(title="من الدخل", value="لا", sub="ماشي من الدخل", icon="x", color="red"), gap=3.0),
   dict(k="warn", text="التحويل النهائي بالدرهم غير القابل للتحويل · ولا كيضيع التخفيض", at="وهادي هي الغلطة", until="نرجعو للحاج عبد القادر", y=600),
   dict(k="bars", at="نرجعو للحاج عبد القادر", until="النتيجة كتكون ضريبة صغيرة", box=BARB, bars=[
     ["البانسيون فالعام", 155870, "155.870 DH", "blue"], ["التخفيض", 109109, "109.109 DH", "green"], ["اللي كتحسب عليه", 46761, "46.761 DH", "gold"]]),
   *PAIR(MAROC_BM, "النتيجة كتكون ضريبة صغيرة", "والوراق مع التصريح", "elder", "الحساب مع المحاسب", "gold"),
   dict(k="cards", at="والوراق مع التصريح", until="دابا الحالات الخاصة", box=WIDE, cols=2,
        cards=[["file-certificate", "شهادة البانسيون", "attestation de pension"], ["building-bank", "شهادة البنكة", "€ → DH"]], gap=3.0),
   dict(k="text", text="الحالات الخاصة", at="دابا الحالات الخاصة", until="الحالة اللولة: البانسيون", size=64),
   PPL("الحالة اللولة: البانسيون", "الحالة التانية: اللي عندو", ["office"], [(0, "خدمة فالدولة؟ سول الإينبس", 1.0, "gold")]),
   *PAIR(MAROC_RB, "الحالة التانية: اللي عندو", "الحالة التالتة: خديجة", "man", "جوج جنسيات · الأيري", "blue"),
   *PAIR(MAROC_OJ, "الحالة التالتة: خديجة", "الحالة الرابعة: اللي باغي", "hijab", "نفس الطريق", "green"),
   dict(k="vs", at="الحالة الرابعة: اللي باغي", until="والحالة الخامسة: فاطنة", box=VSB,
        right=dict(title="إيطاليا", value="6", sub="شهور", icon="map-pin", color="blue"),
        left=dict(title="المغرب", value="6", sub="شهور · فين ساكن؟", icon="map-pin", color="gold"), gap=2.5),
   *PAIR(N_BO, "والحالة الخامسة: فاطنة", None, "woman", "نبقى ساكنة هنا", "gold"),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الورقة ديال الحياة والأخطاء", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الورقة ديال الحياة", at=0.1, until="نرجعو لخديجة فوجدة"),
   *PAIR(MAROC_OJ, "نرجعو لخديجة فوجدة", "هادي غالبا هي الورقة", "hijab", "شمن بنكة هادي؟", "gold"),
   dict(k="hub", at="هادي غالبا هي الورقة", until="هاد المراقبة كتدار", box=HUBB, center=["file-certificate", "مازال حي"],
        items=[["building-bank", "سيتي بانك", "blue"], ["building-bank", "الإينبس", "gold"], ["world", "برا إيطاليا", "green"], ["mail", "البوسطا", "blue"]], gap=2.0),
   dict(k="map", at="هاد المراقبة كتدار", until="كيفاش كتعمرها", box=BIGMAP, **MED),
   dict(k="steps", at="كيفاش كتعمرها", until="ولكن التوقيع خاصو يكون", box=MID, steps=[
     ["المعلومات", "1"], ["التوقيع", "2"], ["نسخة الوثيقة", "3"], ["شاهد مقبول", "4"]], gap=3.0),
   dict(k="cards", at="ولكن التوقيع خاصو يكون", until="وإلى ما قدرتيش تمشي", box=WIDE, cols=2,
        cards=[["world", "السفارة · القنصلية", "Italia"], ["certificate", "السلطة المحلية", "autorità locale"]], gap=2.5),
   *PAIR(MAROC_CA, "وإلى ما قدرتيش تمشي", "وكاين حتى الباترونا", "elder", "بالفيديو مع القنصلية", "blue"),
   dict(k="icons", at="وكاين حتى الباترونا", until="خديجة مثلا", box=WIDE, cols=2,
        items=[["users", "الباترونا", "green"], ["file-text", "إلكتروني", "blue"]], gap=2.0),
   PPL("خديجة مثلا", "وإلى ما رجعتيش الورقة", ["hijab", "man"], [(0, "درت الفيديو من الدار", 1.0, "green"), (1, "خلينا نسخة", 5.0, "gold")]),
   dict(k="steps", at="وإلى ما رجعتيش الورقة", until="ومع ذلك، ما تعطي", box=MID, bad=True, steps=[
     ["الكاش فالويسترن", "1"], ["الخلاص كيتوقف", "2"], ["الإينبس · الباترونا", "3"]], gap=5.0, check_after=999),
   dict(k="warn", text="ما تعطي حتى معلومة فالتيليفون · تأكد مع القنصلية ولا الإينبس", at="ومع ذلك، ما تعطي", until="دابا الأخطاء", y=600),
   dict(k="text", text="حداش ديال الأخطاء", at="دابا الأخطاء", until="الخطأ اللول", size=72),
   dict(k="rows", at="الخطأ اللول", until="الخطأ السادس", y=210, gap=110, size=42, rows=[
     ("بلا ما تخبر الإينبس", "1", "الخطأ اللول"),
     ("بلا المطبوع والشهادة", "2", "الخطأ التاني"),
     ("نسخة ماشي الأصل", "3", "الخطأ التالث"),
     ("ترمي الرسالة", "4", "الخطأ الرابع"),
     ("السمية بجوج طرق", "5", "الخطأ الخامس"),
   ]),
   dict(k="rows", at="الخطأ السادس", until="وإلى وقع شي مشكل", y=210, gap=110, size=42, rows=[
     ("الأسينيو كيوقف", "6", "الخطأ السادس"),
     ("12 شهر برا", "7", "الخطأ السابع"),
     ("التحويل بلا شروط", "8", "الخطأ التامن"),
     ("التصريح فالمغرب", "9", "الخطأ التاسع"),
     ("العامات ديال المغرب", "10", "الخطأ العاشر"),
     ("السماسرة", "11", "والخطأ الحداش"),
   ]),
   *PAIR(N_TO, "وإلى وقع شي مشكل", "ما تسكتش", "elder", "الخلاص توقف", "red"),
   dict(k="steps", at="ما تسكتش", until=None, box=MID, steps=[
     ["الورقة ديال البانسيون", "1"], ["جمع الوراق", "2"], ["الباترونا · الإينبس", "3"]], gap=2.5),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول، من الحاج"),
   QA("السؤال اللول، من الحاج", "السؤال التاني، من فاطنة", "elder", "نخلي الحساب فإيطاليا؟", "التحويل بالدرهم للتخفيض"),
   QA("السؤال التاني، من فاطنة", "السؤال التالث، من سعيد", "woman", "شهر فالصيف؟", "أقل من 29 يوم متابعين"),
   QA("السؤال التالث، من سعيد", "السؤال الرابع، من خديجة", "worker", "العامات ديال المغرب ضاعو؟", "لا · ولكن ما كيتزادوش"),
   QA("السؤال الرابع، من خديجة", "السؤال الخامس", "hijab", "كل عام؟", "التاريخ مكتوب فالورقة"),
   dict(k="big", text="6.300 €", sub="فوقها الكاش ما كيتقبلش", at="السؤال الخامس", until="السؤال السادس"),
   QA("السؤال السادس", "السؤال السابع", "man", "الضريبة جوج مرات؟", "لا · الاتفاقية"),
   *PAIR(MAROC_RB, "السؤال السابع", "السؤال التامن", "man", "الأيري + سول الإينبس", "blue"),
   CED(0, "السؤال التامن", "السؤال التاسع"),
   QA("السؤال التاسع", "السؤال العاشر", "girl", "الواليد ما كيعرفش الأنترنيت", "الباترونا + القنصلية"),
   QA("السؤال العاشر", "السؤال الحداش", "man", "نرجع لإيطاليا؟", "الكارطا: رد البال"),
   QA("السؤال الحداش", "السؤال الطناش", "hijab", "تزوجت من جديد؟", "كتوقف + جوج عامات مرة وحدة"),
   QA("السؤال الطناش", "السؤال التلطاش", "elder", "أورو ولا درهم؟", "سول البنكة على الصرف"),
   QA("السؤال التلطاش", None, "girl", "مات الواليد؟", "خبرو الإينبس دغيا", bg="red"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص واللائحة", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص واللائحة", at=0.1, until="نعاودو الحالات ديالنا"),
   dict(k="map", at="نعاودو الحالات ديالنا", until="الحاج عبد القادر فبني ملال", box=BIGMAP, **MED),
   *PAIR(MAROC_BM, "الحاج عبد القادر فبني ملال", "فاطنة فكازا", "elder", "خبر · صيفط · صرح", "green"),
   *PAIR(MAROC_CA, "فاطنة فكازا", "سعيد: العامات", "woman", "الأسينيو ما كيمشيش", "red"),
   *PAIR(MED_BS, "سعيد: العامات", "وخديجة فوجدة", "worker", "كل بلاد بوحدها", "gold"),
   *PAIR(MAROC_OJ, "وخديجة فوجدة", "دابا اللائحة", "hijab", "الورقة فالوقت", "green"),
   dict(k="rows", at="دابا اللائحة", until="ستة: الشهادة", y=210, gap=110, size=42, rows=[
     ("شنو كيبعك", "1", "واحد: سول"),
     ("السبيد · الكارطا", "2", "جوج: السبيد"),
     ("حساب فالمغرب", "3", "تلاتة: حساب"),
     ("العنوان والحساب", "4", "ربعة: خبر"),
     ("الكوموني · الأيري", "5", "خمسة: خبر"),
   ]),
   dict(k="rows", at="ستة: الشهادة", until="والوقت؟", y=210, gap=110, size=42, rows=[
     ("الشهادة + المطبوع", "6", "ستة: الشهادة"),
     ("الورقة كل شهر", "7", "سبعة: تبع"),
     ("الورقة ديال الحياة", "8", "تمنية: جاوب"),
     ("التصريح فالمغرب", "9", "تسعة: الوراق"),
     ("الكارطا · 12 شهر", "10", "وعشرة: إلى"),
   ]),
   dict(k="steps", at="والوقت؟", until="يعني إلى رجع فيونيو", box=MID, steps=[
     ["مارس · أبريل", "1"], ["الإقامة", "2"], ["الشهادة + المطبوع", "3"]], gap=4.0),
   dict(k="calendar", at="يعني إلى رجع فيونيو", until="ونعاودو الأرقام المهمة", box=WIDE, day=1, month=3, sub="2028 · أول تصريح إلى رجع فيونيو 2027"),
   dict(k="rows", at="ونعاودو الأرقام المهمة", until="وتذكر حتى بالورقة", y=210, gap=110, size=42, rows=[
     ("الأسينيو سوسيالي", "29", "تسعة وعشرين يوم"),
     ("الكارطا", "12", "اتناش شهر"),
     ("التخفيض على البانسيون", "70%", "سبعين فالمية"),
     ("التخفيض من الضريبة", "80%", "تمانين فالمية"),
     ("آخر أجل فالمغرب", "1/3", "وواحد مارس"),
   ]),
   dict(k="hub", at="وتذكر حتى بالورقة", until="وتذكر بلي القواعد", box=HUBB, center=["file-certificate", "الورقة ديال الحياة"],
        items=[["file-text", "عمر", "blue"], ["certificate", "شاهد", "gold"], ["phone", "ولا الفيديو", "blue"], ["mail", "رجعها", "green"]], gap=2.0),
   dict(k="warn", text="القواعد كتبدل · الكلمة الأخيرة عند الإينبس والضرائب", at="وتذكر بلي القواعد", until="ونتا، واش عندك", y=600),
   PPL("ونتا، واش عندك", "سيفي هاد الفيديو", ["man", "hijab"], [(0, "إيه", 2.0, "green"), (1, "لا", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وإلى ما زال ما مشترك", ["girl", "elder"], [(0, "صيفطو للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وإلى ما زال ما مشترك", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("رجعتي للمغرب بالبانسيون؟", (236, 196, 96)), "الضريبة، سيتي بانك", "والورقة ديال الحياة"],
  num="80%", numsub="تخفيض من الضريبة فالمغرب",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
