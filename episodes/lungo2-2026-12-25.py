import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-25-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-25-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-25-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = [("A", " وسيفي هاد الفيديو باش ترجع ليه ملي توصلك الورقة الجاية.", ""), ("D", " مع شي واحد محتاجو.", "."),
        ("F", " شرحناها فالدليل ديال العائلة على الضمان.", "")]
for _c in CUTS:
    _cut(*_c)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · busta paga 2026 · persone di fantasia · calcoli indicativi"
S_DIR = "L. 4/1953 (Fiscomania) · L. 205/2017 c. 910-913: dal 1/7/2018 niente contanti, 1.000-5.000 € (QuiFinanza 20/11 · Finanza.com 26/11)"
S_TOP = "Fiscomania guida busta paga agg. 29/4/2026 · Il Fatto Quotidiano 4/6/2026 (voci della busta paga)"
S_MAR = "CU entro 16/3 (Assolombarda · LeggiOggi · InformazioneFiscale) · soglie 2026: assegno sociale 7.101,12 € · +50% · 8.263,31 € (registro guide)"
S_CALC = "IRPEF 23/33/43% · INPS 9,19% · detrazioni · cuneo 7,1/5,3/4,8% · +1.000 € (InformazioneFiscale 9/12 · Centro Fiscale 3/12 · Money.it · QuiFinanza)"
S_CASI = "Fiscomania (ferie, ROL, TFR ÷ 13,5) · TFR 1,5% + 75% ISTAT (Assolombarda · Money.it) · Il Fatto Quotidiano"
S_ERR = "Fonti dei capitoli 02-06 · L. 205/2017 (QuiFinanza · Finanza.com) · CU non ricevuta (InformazioneFiscale · LeggiOggi)"
S_QA = "Fonti dei capitoli 02-07 · calcoli nostri (Python), indicativi, senza addizionali"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860)

MED_BS = dict(view="med", hl=["ITA", "MAR"], route=["Brescia", "Casablanca", "plane"], pins=["Brescia", "Casablanca"], labels=False)
MED_BO = dict(view="med", hl=["ITA", "MAR"], route=["Fes", "Bologna", "plane"], pins=["Fes", "Bologna"], labels=False)
MAROC_F = dict(view="maroc", hl=["MAR"], pins=["Fes"], labels=False)
MAROC_C = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
IT_3 = dict(view="north", pins=["Torino", "Brescia", "Bologna"], labels=False)
IT_5 = dict(view="italy", pins=["Milano", "Torino", "Bologna", "Roma", "Napoli"], labels=False)

TOP_ROWS = ["AZIENDA · MATRICOLA INPS", "CODICE FISCALE", "DATA ASSUNZIONE", "LIVELLO", "CCNL", "PART-TIME %"]
TOP_TAGS = {0: "06 · MATRICOLA INPS", 1: "05 · CODICE FISCALE", 2: "04 · DATA ASSUNZIONE", 3: "03 · LIVELLO", 4: "02 · CCNL", 5: "01 · PART-TIME %"}
def TOP(focus, at, until, done=(), warn=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="BUSTA PAGA", rows=TOP_ROWS,
                focus=focus, tag=TOP_TAGS[focus], done=list(done), warn=list(warn), doc_at=0.4)
BOT_ROWS = ["COMPETENZE", "CONTRIBUTI INPS 9,19%", "IMPONIBILE FISCALE", "IRPEF NETTA", "TRATTAMENTO INTEGRATIVO", "NETTO A PAGARE"]
BOT_TAGS = {0: "06 · COMPETENZE", 1: "05 · INPS", 2: "04 · IMPONIBILE", 3: "03 · IRPEF", 4: "02 · TRATTAMENTO INTEGRATIVO", 5: "01 · NETTO"}
def BOT(focus, at, until, done=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="BUSTA PAGA · RITENUTE", rows=BOT_ROWS,
                focus=focus, tag=BOT_TAGS[focus], done=list(done), warn=[], doc_at=0.4)
SP_ROWS = ["FERIE · RESIDUO", "PERMESSI · ROL", "TFR MESE / PROGRESSIVO", "TREDICESIMA", "STRAORDINARI", "CONGUAGLIO"]
SP_TAGS = {0: "06 · FERIE", 1: "05 · ROL", 2: "04 · TFR", 3: "03 · TREDICESIMA", 4: "02 · STRAORDINARI", 5: "01 · CONGUAGLIO"}
def SP(focus, at, until, done=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="BUSTA PAGA · VOCI SPECIALI", rows=SP_ROWS,
                focus=focus, tag=SP_TAGS[focus], done=list(done), warn=[], doc_at=0.4)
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
 dict(audio="A.wav", text=T["A"], chapter="01 · البوستا باغا: الدليل", src=S_HOME, items=[
   PPL(0.2, "إلى ما زال ما مشترك", ["worker", "hijab"], [(0, "شنو هاد الأرقام كاملين؟", 1.0, "gold"), (1, "كنشوف غير اللي لتحت", 4.0, "blue")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الورقة مهمة؟", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="hub", at="علاش هاد الورقة مهمة؟", until="وإلى كان شي غلط", box=HUBB, center=["file-text", "البوستا باغا"],
        items=[["clock", "شحال خدمتي", "blue"], ["wallet", "شحال خلصوك", "green"], ["building-bank", "الإينبس", "gold"], ["receipt-tax", "الضرائب", "red"]], gap=1.6),
   dict(k="warn", text="الغلط كيوقع · إلى ما شفتيهش نتا، ما غاديش يرجعو حتى واحد", at="وإلى كان شي غلط", until="وحتى بالنسبة لينا المغاربة", y=600),
   dict(k="cards", at="وحتى بالنسبة لينا المغاربة", until="وغادي يكون عندنا فصل خاص", box=WIDE, cols=4,
        cards=[["license", "البيرميسو", "rinnovo"], ["users", "التجمع العائلي", "ricongiungimento"], ["certificate", "الكارطا", "lungo periodo"], ["e-passport", "الجنسية", "cittadinanza"]], gap=1.2),
   MAPF(MED_BS, "وغادي يكون عندنا فصل خاص", "ومن بعد، غادي نديرو الحساب"),
   dict(k="steps", at="ومن بعد، غادي نديرو الحساب", until="وماشي ضروري تكون كتعرف", box=MID, steps=[
     ["الخام · LORDO", "1"], ["الإينبس", "2"], ["الضريبة", "3"], ["النيتو · NETTO", "4"]], gap=1.4, check_after=999),
   dict(k="text", text="كل كلمة طليانية بالدارجة · ومكتوبة بحال ما كتلقاها فالورقة", at="وماشي ضروري تكون كتعرف", until="وغادي نمشيو مع تلاتة"),
   dict(k="map", at="وغادي نمشيو مع تلاتة", until="يوسف، ساكن فبريشيا", box=BIGMAP, **IT_3),
   *PAIR(N_BS, "يوسف، ساكن فبريشيا", "رشيد، ساكن فبولونيا", "worker", "LORDO 1.600 €", "gold"),
   *PAIR(N_BO, "رشيد، ساكن فبولونيا", "وخديجة، ساكنة فتورينو", "man", "خاصني نورّي المدخول", "blue"),
   *PAIR(N_TO, "وخديجة، ساكنة فتورينو", "الأرقام اللي غادي نعطيو", "hijab", "PART-TIME · 1.000 €", "green"),
   dict(k="warn", text="أرقام 2026 · حسابات تقريبية · أمثلة من الخيال", at="الأرقام اللي غادي نعطيو", until="والطريق ديال الفيديو", y=600),
   dict(k="cards", at="والطريق ديال الفيديو", until="ورد البال: هاد الفيديو", box=WIDE, cols=4,
        cards=[["scale", "الحقوق", "02"], ["id", "الفوق", "03"], ["map-pin", "المغرب", "04"], ["calculator", "الحساب", "05"],
               ["calendar", "حالات خاصة", "06"], ["alert-triangle", "الأخطاء", "07"], ["phone", "سؤال وجواب", "08"], ["clipboard-check", "اللائحة", "09"]], gap=0.9),
   dict(k="vs", at="ورد البال: هاد الفيديو", until="جيب البوستا باغا ديالك دابا", box=VSB,
        right=dict(title="بكونطرا", value="BUSTA PAGA", sub="عندك معلم", icon="briefcase", color="green"),
        left=dict(title="البارتيتا إيفا", value="P. IVA", sub="دليل آخر", icon="file-text", color="grey"), gap=3.0),
   PPL("جيب البوستا باغا ديالك دابا", None, ["woman", "worker"], [(0, "جيب الورقة ديالك", 1.0, "green"), (1, "تبع معانا", 3.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الحقوق ديالك والكلمات", src=S_DIR, items=[
   dict(k="chapter", num="02", title="الحقوق والكلمات", at=0.1, until="نبداو بالحق اللول"),
   PPL("نبداو بالحق اللول", "والورقة ممكن تجيك", ["worker", "office"], [(0, "واجب يعطيني الورقة؟", 1.0, "gold"), (1, "إيه، مع كل خلصة", 3.5, "green")]),
   dict(k="icons", at="والورقة ممكن تجيك", until="الحق التاني: الخلصة", box=ICB, cols=3, items=[
     ["file-text", "ورقية", "gold"], ["mail", "فالإيميل", "blue"], ["phone", "فالموقع", "green"]], gap=1.4),
   dict(k="big", text="1/7/2018", sub="الخلصة ما بقاتش بالكاش", at="الحق التاني: الخلصة", until="يعني بالبونيفيكو"),
   dict(k="icons", at="يعني بالبونيفيكو", until="وإلى خلصك بالكاش", box=ICB, cols=3, items=[
     ["building-bank", "البونيفيكو", "green"], ["credit-card", "الكارطا", "blue"], ["receipt", "الشيك", "gold"]], gap=1.0),
   dict(k="vs", at="وإلى خلصك بالكاش", until="ورد البال: إلى سنيتي", box=VSB,
        right=dict(title="الخلصة بالكاش", value="1.000-5.000", sub="euro · الخطية على المعلم", icon="cash", color="red"),
        left=dict(title="البونيفيكو", value="OK", sub="كيبقى دليل", icon="building-bank", color="green"), gap=3.0),
   dict(k="warn", text="السينياتور على البوستا باغا ماشي دليل بلي خلصوك", at="ورد البال: إلى سنيتي", until="علاش هادشي مهم لينا؟", y=600),
   PPL("علاش هادشي مهم لينا؟", "دابا الكلمات. أول كلمة", ["man", "office"], [(0, "علاش البونيفيكو؟", 1.0, "gold"), (1, "الحساب البنكي شاهد ديالك", 3.5, "green")]),
   dict(k="vs", at="دابا الكلمات. أول كلمة", until="الكلمة التانية: الخام ديال العام", box=VSB,
        right=dict(title="الخام", value="LORDO", sub="قبل كلشي", icon="coin-euro", color="gold"),
        left=dict(title="الصافي", value="NETTO", sub="اللي كيدخل للكونط", icon="wallet", color="green"), gap=3.0),
   dict(k="big", text="RAL", sub="retribuzione annua lorda · الخام ديال العام", at="الكلمة التانية: الخام ديال العام", until="ويوسف عندو ألف وست مية"),
   dict(k="bars", at="ويوسف عندو ألف وست مية", until="علاش تلطاش ماشي تناش؟", box=BARB, bars=[
     ["فالشهر", 1600, "1.600 €", "gold"], ["فالعام", 20800, "20.800 €", "green"]]),
   dict(k="big", text="13 · 14", sub="TREDICESIMA فدجنبر · QUATTORDICESIMA فشي كونطرات", at="علاش تلطاش ماشي تناش؟", until="الكلمة التالتة: الكونطرا الجماعية"),
   dict(k="hub", at="الكلمة التالتة: الكونطرا الجماعية", until="الكلمة الرابعة: الكومبيطينزي", box=HUBB, center=["clipboard-check", "CCNL"],
        items=[["coin-euro", "الخلصة الأدنى", "gold"], ["clock", "الساعات", "blue"], ["calendar", "العطلة", "green"], ["trending-up", "الزيادات", "red"]], gap=1.6),
   dict(k="vs", at="الكلمة الرابعة: الكومبيطينزي", until="الكلمة الخامسة: النيتو", box=VSB,
        right=dict(title="ليك", value="COMPETENZE", sub="الخلصة · الساعات · الليل", icon="trending-up", color="green"),
        left=dict(title="كيحيدو", value="RITENUTE", sub="INPS · IRPEF", icon="trending-down", color="red"), gap=3.0),
   dict(k="big", text="NETTO A PAGARE", sub="خاصو يكون هو البونيفيكو", at="الكلمة الخامسة: النيتو", until="خديجة سولات"),
   dict(k="vs", at="وكلمة أخيرة فهاد الفصل", until="الخلاصة: البوستا باغا حق", box=VSB,
        right=dict(title="للإينبس", value="IMPONIBILE", sub="previdenziale", icon="building-bank", color="blue"),
        left=dict(title="للضرائب", value="IMPONIBILE", sub="fiscale", icon="receipt-tax", color="gold"), gap=3.0),
   *PAIR(N_TO, "خديجة سولات", "وكلمة أخيرة فهاد الفصل", "hijab", "نسني وياخد كاش؟ لا", "red"),
   dict(k="rows", at="الخلاصة: البوستا باغا حق", until=None, y=260, gap=125, size=44, rows=[
     ("البوستا باغا مع كل خلصة", "L. 4/1953", "الخلاصة: البوستا باغا حق"), ("ماشي بالكاش", "bonifico", "الخلصة بالبونيفيكو"),
     ("الخام والصافي", "LORDO · NETTO", "وفرق بين الخام"), ("الكونطرا الجماعية", "CCNL", "وعرف السمية")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الجزء الفوقاني: شكون نتا والكونطرا", src=S_TOP, items=[
   dict(k="chapter", num="03", title="الجزء الفوقاني", at=0.1, until="كل بوستا باغا كتبدا"),
   dict(k="vs", at="كل بوستا باغا كتبدا", until="السطر اللول: السمية ديال الشركة", box=VSB,
        right=dict(title="الشركة", value="AZIENDA", sub="matricola INPS", icon="building-factory", color="blue"),
        left=dict(title="نتا", value="DIPENDENTE", sub="codice fiscale", icon="user", color="gold"), gap=3.0),
   TOP(0, "السطر اللول: السمية ديال الشركة", "وفنفس المربع، كاين حتى الرقم"),
   dict(k="icons", at="وفنفس المربع، كاين حتى الرقم", until="السطر التاني: السمية ديالك", box=ICB, cols=2, items=[
     ["shield-check", "INAIL · الحوادث", "green"], ["building-bank", "INPS", "blue"]], gap=1.4),
   TOP(1, "السطر التاني: السمية ديالك", "إلى كان الكود فيسكال غالط", done=[0]),
   PPL("إلى كان الكود فيسكال غالط", "السطر التالت: التاريخ", ["worker", "office"], [(0, "الكود فيسكال غالط؟", 1.0, "red"), (1, "الكونتريبوطي ممكن يضيعو", 3.5, "gold")]),
   TOP(2, "السطر التالت: التاريخ", "هاد التاريخ عليه كيتحسبو", done=[0, 1]),
   dict(k="hub", at="هاد التاريخ عليه كيتحسبو", until="إلى كان المكتوب أقل", box=HUBB, center=["calendar", "DATA ASSUNZIONE"],
        items=[["luggage", "العطلة", "blue"], ["trending-up", "الأقدمية", "gold"], ["pig-money", "التيإفير", "green"], ["file-certificate", "الملفات", "red"]], gap=1.4),
   TOP(3, "السطر الرابع: المستوى", "إلى كنتي كتدير خدمة ديال مستوى عالي", done=[0, 1, 2]),
   dict(k="bars", at="إلى كنتي كتدير خدمة ديال مستوى عالي", until="قارن الخدمة اللي كتدير", box=BARB, bars=[
     ["المستوى المكتوب", 70, "BASSO", "red"], ["الخدمة اللي كتدير", 100, "GIUSTO", "green"]]),
   TOP(4, "السطر الخامس: الكونطرا الجماعية", "مثلا الحديد", done=[0, 1, 2, 3]),
   dict(k="icons", at="مثلا الحديد", until="وهادي هي اللي خاصك تقرا", box=ICB, cols=3, items=[
     ["building-factory", "الحديد", "blue"], ["building-store", "التجارة", "gold"], ["droplet", "التنظيف", "green"]], gap=0.9),
   TOP(5, "السطر السادس: نوع الكونطرا", "خديجة مكتوب عندها", done=[0, 1, 2, 3, 4]),
   *PAIR(N_TO, "خديجة مكتوب عندها", "إلى كانت كتخدم تلاتين ساعة", "hijab", "PART-TIME 50% = 20 h", "gold"),
   dict(k="vs", at="إلى كانت كتخدم تلاتين ساعة", until="السطر السابع: الشهر", box=VSB,
        right=dict(title="الورقة", value="20 h", sub="PART-TIME 50%", icon="file-text", color="red"),
        left=dict(title="الحقيقة", value="30 h", sub="فالسيمانة", icon="clock", color="gold"), gap=2.5),
   dict(k="big", text="MESE · ANNO", sub="PERIODO DI PAGA · شوف الشهر", at="السطر السابع: الشهر", until="دابا نرجعو ليوسف"),
   *PAIR(N_BS, "دابا نرجعو ليوسف", "ورشيد لقى حاجة", "worker", "كلشي صحيح فالفوق", "green"),
   TOP(2, "ورشيد لقى حاجة", "هادي حالة خطيرة", done=[0, 1], warn=[2]),
   PPL("هادي حالة خطيرة", "وخديجة لقات البارتايم", ["man", "office"], [(0, "6 شهور بلا كونطرا", 1.0, "red"), (1, "نشوفوها فالفصل 7", 3.5, "gold")]),
   *PAIR(N_TO, "وخديجة لقات البارتايم", "وحاجة صغيرة ولكن مهمة", "hijab", "البارتايم صحيح", "green"),
   dict(k="text", text="تاريخ الزيادة الجاية ديال الأقدمية · PROSSIMO SCATTO", at="وحاجة صغيرة ولكن مهمة", until="الخلاصة ديال هاد الفصل"),
   dict(k="rows", at="الخلاصة ديال هاد الفصل", until=None, y=260, gap=110, size=42, rows=[
     ("السمية والكود فيسكال", "CF", "الخلاصة ديال هاد الفصل"), ("التاريخ ديال الدخول", "ASSUNZIONE", "التاريخ ديال الدخول، المستوى"),
     ("المستوى والكونطرا", "LIVELLO · CCNL", "الكونطرا الجماعية، والبارتايم"), ("البارتايم", "%", "والبارتايم.")]),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · المغرب والوراق: البوستا باغا فالملفات", src=S_MAR, items=[
   dict(k="chapter", num="04", title="المغرب والملفات", at=0.1, until="حيت تقريبا كل ملف"),
   dict(k="hub", at="حيت تقريبا كل ملف", until="والدليل ديال المدخول ديال الخدام", box=HUBB, center=["file-certificate", "المدخول"],
        items=[["building-bank", "الكويستورا", "blue"], ["building-store", "البريفيتورا", "gold"], ["world", "القنصلية فالمغرب", "green"], ["license", "البيرميسو", "red"]], gap=1.4),
   dict(k="icons", at="والدليل ديال المدخول ديال الخدام", until="نبداو بالسي أو", box=ICB, cols=3, items=[
     ["file-text", "BUSTA PAGA", "gold"], ["clipboard-check", "CONTRATTO", "blue"], ["certificate", "CU", "green"]], gap=1.0),
   dict(k="hub", at="نبداو بالسي أو", until="والمعلم خاصو يعطيها", box=HUBB, center=["certificate", "CU 2027"],
        items=[["coin-euro", "شحال خديتي", "gold"], ["receipt-tax", "الضرائب", "red"], ["building-bank", "الإينبس", "blue"], ["pig-money", "التيإفير", "green"]], gap=1.4),
   dict(k="calendar", at="والمعلم خاصو يعطيها", until="دابا الملفات. الملف اللول", box=WIDE, day=16, month=3, sub="CU 2027 · قبل 16 مارس"),
   dict(k="steps", at="دابا الملفات. الملف اللول", until="الملف التاني: التجمع العائلي", box=MID, steps=[
     ["BUSTA PAGA الأخيرة", "1"], ["CU", "2"], ["CONTRATTO", "3"]], gap=1.4, check_after=999),
   MAPF(MED_BO, "الملف التاني: التجمع العائلي", "خاص المدخول ديالك فالعام يكون"),
   dict(k="big", text="10.651,68 €", sub="RICONGIUNGIMENTO · 1 familiare · 2026", at="خاص المدخول ديالك فالعام يكون", until="رشيد عندو ألفين خام"),
   dict(k="bars", at="رشيد عندو ألفين خام", until="ولكن الكويستورا والبريفيتورا", box=BARB, bars=[
     ["العتبة · فرد واحد", 10652, "10.651 €", "gold"], ["رشيد · فالعام", 26000, "26.000 €", "green"]]),
   MAPF(MAROC_F, "ولكن الكويستورا والبريفيتورا", "خاصو السي أو"),
   PPL("خاصو السي أو", "الملف التالت: الكارطا", ["man", "office"], [(0, "26.000 € / anno", 0.6, "green"), (1, "CU + BUSTE PAGA + CONTRATTO", 2.5, "gold")]),
   dict(k="big", text="7.101 €", sub="PERMESSO UE LUNGO PERIODO · 2026", at="الملف التالت: الكارطا", until="الملف الرابع: الجنسية"),
   dict(k="big", text="8.263,31 €", sub="CITTADINANZA · ultimi 3 anni", at="الملف الرابع: الجنسية", until="والملف الخامس: الفيزا"),
   *PAIR(MED_BS, "والملف الخامس: الفيزا", "ورد البال لهاد النقطة", "elder", "جاي نزوركم فإيطاليا", "green"),
   dict(k="cards", at="ورد البال لهاد النقطة", until="فألفين وسبعة وعشرين غادي يطلعو", box=WIDE, cols=3,
        cards=[["users", "10.651 €", "ricongiungimento"], ["certificate", "7.101 €", "lungo periodo"], ["e-passport", "8.263 €", "cittadinanza"]], gap=1.0),
   dict(k="warn", text="أرقام 2026 · فـ2027 غادي يتبدلو · سول قبل الملف", at="فألفين وسبعة وعشرين غادي يطلعو", until="وحاجة أخرى مهمة", y=600),
   MAPF(MAROC_C, "وحاجة أخرى مهمة", "شرحناها بالتفصيل"),
   dict(k="text", text="العائلة فالمغرب · بلا تخفيض من 2025 للي ماشي إيطالي ولا أوروبي · الدليل ديال 20/12", at="شرحناها بالتفصيل", until="ونصيحة للملفات"),
   dict(k="icons", at="ونصيحة للملفات", until="ويوسف، كل شهر كيصيفط", box=ICB, cols=3, items=[
     ["camera", "الصفحة كاملة", "green"], ["x", "مقطوعة ولا ضباب", "red"], ["file-text", "PDF", "gold"]], gap=1.4),
   *PAIR(MED_BS, "ويوسف، كل شهر كيصيفط", "إلى عجبك هاد الشرح", "worker", "كنحسب على النيتو", "gold"),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الحساب خطوة بخطوة", src=S_CALC, items=[
   dict(k="chapter", num="05", title="من الخام للنيتو", at=0.1, until="يوسف عندو ألف وست مية"),
   *PAIR(N_BS, "يوسف عندو ألف وست مية", "الخدام فالقطاع الخاص كيخلص", "worker", "LORDO 1.600 €", "gold"),
   BOT(1, "الخدام فالقطاع الخاص كيخلص", "يعني مية وسبعة وأربعين"),
   dict(k="big", text="147 €", sub="9,19% × 1.600 €", at="يعني مية وسبعة وأربعين", until="هاد الفلوس ماشي ضايعة"),
   dict(k="hub", at="هاد الفلوس ماشي ضايعة", until="من بعد الإينبس، كيبقى", box=HUBB, center=["building-bank", "INPS"],
        items=[["user", "البانسيون", "gold"], ["wallet", "النازبي", "blue"], ["stethoscope", "المرض", "green"], ["heart", "الولادة", "red"]], gap=1.2),
   BOT(2, "من بعد الإينبس، كيبقى", "فالعام، يوسف عندو عشرين ألف", done=[1]),
   dict(k="bars", at="فالعام، يوسف عندو عشرين ألف", until="الخطوة التانية: الضريبة", box=BARB, bars=[
     ["الخام فالعام", 20800, "20.800 €", "gold"], ["الإينبس", 1912, "1.911 €", "red"], ["IMPONIBILE", 18888, "18.888 €", "blue"]]),
   dict(k="cards", at="الخطوة التانية: الضريبة", until="يوسف كامل فالدرجة اللولى", box=WIDE, cols=3,
        cards=[["percentage", "23%", "fino a 28.000 €"], ["percentage", "33%", "28.000-50.000 €"], ["percentage", "43%", "oltre 50.000 €"]], gap=1.4),
   dict(k="big", text="4.344 €", sub="IRPEF LORDA · 23% × 18.888 €", at="يوسف كامل فالدرجة اللولى", until="الخطوة التالتة: التخفيض"),
   dict(k="big", text="1.955 €", sub="DETRAZIONE · reddito fino a 15.000 €", at="الخطوة التالتة: التخفيض", until="ويوسف، حسب الحساب ديال القانون"),
   dict(k="vs", at="ويوسف، حسب الحساب ديال القانون", until="الخطوة الرابعة: التخفيض ديال الكونيو", box=VSB,
        right=dict(title="DETRAZIONE", value="2.744 €", sub="يوسف · فالعام", icon="trending-down", color="green"),
        left=dict(title="IRPEF NETTA", value="1.600 €", sub="فالعام · تقريبا", icon="receipt-tax", color="red"), gap=3.0),
   dict(k="cards", at="الخطوة الرابعة: التخفيض ديال الكونيو", until="يوسف كياخد تقريبا تسع مية", box=WIDE, cols=3,
        cards=[["percentage", "7,1%", "fino a 8.500 €"], ["percentage", "5,3%", "8.500-15.000 €"], ["percentage", "4,8%", "15.000-20.000 €"]], gap=1.4),
   dict(k="big", text="906 €", sub="CUNEO FISCALE · Youssef · anno", at="يوسف كياخد تقريبا تسع مية", until="والحساب النهائي"),
   dict(k="steps", at="والحساب النهائي", until="وإلى قسمناها على تلطاش", box=MID, steps=[
     ["20.800 € LORDO", "1"], ["− 1.911 € INPS", "2"], ["− 1.600 € IRPEF", "3"], ["+ 906 € CUNEO", "4"], ["18.195 € NETTO", "5"]], gap=1.0, check_after=999),
   BOT(5, "وإلى قسمناها على تلطاش", "تقريبا ألف وربع مية أورو فالخلصة", done=[1, 2, 3]),
   dict(k="big", text="≈ 1.400 €", sub="NETTO · 1 di 13 mensilità · senza addizionali", at="تقريبا ألف وربع مية أورو فالخلصة", until="وناقص منها شوية"),
   dict(k="map", at="وناقص منها شوية", until="وعلاش قلنا تقريبا؟", box=BIGMAP, **IT_5),
   PPL("وعلاش قلنا تقريبا؟", "دابا رشيد، بألفين خام", ["worker", "office"], [(0, "علاش تقريبا؟", 1.0, "gold"), (1, "الحساب شهر بشهر · والكوندواليو فالأخير", 3.5, "blue")]),
   *PAIR(N_BO, "دابا رشيد، بألفين خام", "والمدخول ديالو فوق عشرين ألف", "man", "LORDO 2.000 €", "gold"),
   dict(k="bars", at="والمدخول ديالو فوق عشرين ألف", until="فالأخير، رشيد كيشد", box=BARB, bars=[
     ["20.000-32.000 €", 1000, "+1.000 €", "green"], ["36.000 €", 500, "500 €", "gold"], ["40.000 €", 1, "0 €", "red"]]),
   dict(k="big", text="≈ 1.650 €", sub="NETTO · Rachid · senza addizionali", at="فالأخير، رشيد كيشد", until="وخديجة، بألف خام"),
   *PAIR(N_TO, "وخديجة، بألف خام", "شوفي واش مكتوب", "hijab", "TRATTAMENTO INTEGRATIVO؟", "blue"),
   BOT(4, "شوفي واش مكتوب", None, done=[1, 2, 3]),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · العطلة، التيإفير، والحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="نبداو بالعطلة والبيرميسي"),
   SP(0, "نبداو بالعطلة والبيرميسي", "فيه ربعة ديال الأرقام"),
   dict(k="cards", at="فيه ربعة ديال الأرقام", until="إلى خديتي عطلة ديال سيمانة فالمغرب", box=WIDE, cols=4,
        cards=[["calendar", "RESIDUO AP", "العام اللي فات"], ["trending-up", "MATURATO", "ربحتي"], ["luggage", "GODUTO", "خديتي"], ["check", "RESIDUO", "باقي"]], gap=0.9),
   MAPF(MED_BS, "إلى خديتي عطلة ديال سيمانة فالمغرب", "القانون كيعطيك على الأقل"),
   dict(k="big", text="4 سيمانات", sub="العطلة فالعام · على الأقل", at="القانون كيعطيك على الأقل", until="وكاين حتى البيرميسي"),
   SP(1, "وكاين حتى البيرميسي", "السطر التاني: التيإفير", done=[0]),
   SP(2, "السطر التاني: التيإفير", "كل عام، كيتجمع تقريبا", done=[0, 1]),
   dict(k="big", text="÷ 13,5", sub="TFR فالعام · الخام ديال العام", at="كل عام، كيتجمع تقريبا", until="يوسف، بعشرين ألف"),
   dict(k="bars", at="يوسف، بعشرين ألف", until="وكل عام كيزيد عليه", box=BARB, bars=[
     ["الخام فالعام", 20800, "20.800 €", "gold"], ["TFR فالعام", 1541, "≈ 1.540 €", "green"]]),
   dict(k="text", text="TFR: 1,5% + 75% ISTAT", at="وكل عام كيزيد عليه", until="إلى كنتي حاطو فشي صندوق"),
   dict(k="icons", at="إلى كنتي حاطو فشي صندوق", until="السطر التالت: الخلصة التالتاشرية", box=ICB, cols=2, items=[
     ["pig-money", "TFR فالشركة", "green"], ["building-bank", "FONDO PENSIONE", "blue"]], gap=1.4),
   SP(3, "السطر التالت: الخلصة التالتاشرية", "فدجنبر، البوستا باغا كتكون", done=[0, 1, 2]),
   dict(k="big", text="× 2", sub="TREDICESIMA · جوج خلصات فدجنبر", at="فدجنبر، البوستا باغا كتكون", until="السطر الرابع: الساعات الزايدة"),
   SP(4, "السطر الرابع: الساعات الزايدة", "نصيحة: كتب الساعات", done=[0, 1, 2, 3]),
   PPL("نصيحة: كتب الساعات", "السطر الخامس: المرض", ["worker", "man"], [(0, "كنكتب الساعات فالتيليفون", 1.0, "green"), (1, "كل نهار", 3.5, "gold")]),
   dict(k="icons", at="السطر الخامس: المرض", until="السطر السادس: الكوندواليو", box=ICB, cols=3, items=[
     ["stethoscope", "الطبيب", "blue"], ["building-bank", "INPS", "gold"], ["file-text", "MALATTIA", "green"]], gap=1.2),
   SP(5, "السطر السادس: الكوندواليو", "وكاين حتى بوستا باغا ديال آخر الخدمة", done=[0, 1, 2, 3, 4]),
   dict(k="hub", at="وكاين حتى بوستا باغا ديال آخر الخدمة", until="الحالة الخاصة التانية", box=HUBB, center=["file-text", "آخر الخدمة"],
        items=[["luggage", "العطلة اللي بقات", "blue"], ["calendar", "جزء التالتاشرية", "gold"], ["pig-money", "التيإفير", "green"], ["receipt-tax", "الكوندواليو", "red"]], gap=1.2),
   PPL("الحالة الخاصة التانية", "هنا خاصك الكافو", ["man", "worker"], [(0, "جوج ديال المعلمين", 1.0, "gold"), (1, "كل واحد كيحسب بوحدو", 3.5, "blue")]),
   dict(k="text", text="CU من كل معلم · الديكلاراسيون مع الكافو", at="هنا خاصك الكافو", until="والحالة التالتة"),
   *PAIR(N_TO, "والحالة التالتة", "وإلى عندك العائلة فإيطاليا", "hijab", "عند عائلة: ماشي فالبوستا باغا", "red"),
   dict(k="people", at="وإلى عندك العائلة فإيطاليا", until=None, box=FULL, people=["man", "woman", "child"],
        say=[dict(who=0, text="عمر الورقة عند المعلم", at=0.8, bg="gold"), dict(who=1, text="DETRAZIONI FAMILIARI", at=3.0, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير إلى كان مشكل", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء والحلول", at=0.1, until="الغلط اللول"),
   PPL("الغلط اللول", "الغلط التاني", ["worker", "office"], [(0, "كنشوف غير النيتو", 1.0, "red"), (1, "5 دقايق كل شهر", 3.5, "green")]),
   dict(k="vs", at="الغلط التاني", until="ولا تقبل حتى اللي كيسميوه", box=VSB,
        right=dict(title="كاش + سينياتور", value="بلا دليل", sub="contanti", icon="cash", color="red"),
        left=dict(title="البونيفيكو", value="دليل", sub="bonifico", icon="building-bank", color="green"), gap=3.0),
   dict(k="icons", at="ولا تقبل حتى اللي كيسميوه", until="الغلط التالت", box=ICB, cols=4, items=[
     ["x", "INPS", "red"], ["x", "TFR", "red"], ["x", "NASpI", "red"], ["x", "البيرميسو", "red"]], gap=1.2),
   dict(k="steps", at="الغلط التالت", until="الغلط الرابع", box=MID, bad=True, steps=[
     ["LIVELLO غالط", "1"], ["PART-TIME غالط", "2"], ["البانسيون ديال غدا", "3"]], gap=1.4, check_after=999),
   *PAIR(N_BO, "الغلط الرابع", "الغلط الخامس", "man", "6 شهور بلا كونطرا", "red"),
   dict(k="steps", at="الغلط الخامس", until="باش تعرف، دخل", box=MID, bad=True, steps=[
     ["الورقة: حيدنا ليك", "1"], ["INPS: ما وصلش", "2"]], gap=1.6, check_after=999),
   dict(k="steps", at="باش تعرف، دخل", until="الغلط السادس", box=MID, steps=[
     ["SPID", "1"], ["INPS.IT", "2"], ["ESTRATTO CONTO", "3"], ["الشهور الخاويين؟", "4"]], gap=1.2, check_after=999),
   dict(k="icons", at="الغلط السادس", until="الغلط السابع", box=ICB, cols=3, items=[
     ["file-text", "BUSTE PAGA", "gold"], ["certificate", "CU", "green"], ["phone", "فالتيليفون", "blue"]], gap=1.4),
   dict(k="calendar", at="الغلط السابع", until="الغلط التامن", box=WIDE, day=16, month=3, sub="CU · طلبها كتابة"),
   dict(k="warn", text="ما تسنيش على ورقة ما فهمتيهاش", at="الغلط التامن", until="دابا شنو دير إلى لقيتي", y=600),
   dict(k="steps", at="دابا شنو دير إلى لقيتي", until="الخطوة اللولى", box=MID, steps=[
     ["المعلم كتابة", "1"], ["النقابة / الباطرونا", "2"], ["المفتشية · INL", "3"], ["الدلائل", "4"]], gap=1.2, check_after=999),
   PPL("الخطوة اللولى", "الخطوة التانية", ["worker", "office"], [(0, "علاش هاد الرقم؟", 1.0, "gold"), (1, "نصلحوه الشهر الجاي", 3.5, "green")]),
   dict(k="hub", at="الخطوة التانية", until="الخطوة التالتة", box=HUBB, center=["users", "النقابة"],
        items=[["clipboard-check", "CCNL", "blue"], ["calculator", "الحساب", "gold"], ["scale", "الحقوق", "green"], ["file-text", "BUSTE PAGA", "red"]], gap=1.2),
   dict(k="big", text="INL", sub="المفتشية ديال الخدمة · الشكاية", at="الخطوة التالتة", until="وما تخافش على البيرميسو"),
   PPL("وما تخافش على البيرميسو", "والخطوة الرابعة", ["man", "office"], [(0, "والبيرميسو ديالي؟", 1.0, "gold"), (1, "الغلط ديال المعلم", 3.5, "green")]),
   dict(k="icons", at="والخطوة الرابعة", until="ورشيد؟ مشى للنقابة", box=ICB, cols=4, items=[
     ["file-text", "BUSTE PAGA", "gold"], ["building-bank", "البونيفيكات", "green"], ["phone", "الميساجات", "blue"], ["clock", "الساعات", "red"]], gap=1.0),
   *PAIR(MED_BO, "ورشيد؟ مشى للنقابة", None, "man", "الملف ما وقفش", "green"),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   QA("السؤال اللول", "السؤال التاني", "worker", "LORDO 1.600 / NETTO 1.400?", "الفرق: الإينبس والضرائب"),
   QA("السؤال التاني", "السؤال التالت", "hijab", "النيتو كيتبدل؟", "الساعات · العطلة · المرض"),
   QA("السؤال التالت", "السؤال الرابع", "man", "ما بغاش يعطيني الورقة", "طلبها كتابة · النقابة"),
   QA("السؤال الرابع", "السؤال الخامس", "woman", "بالكاش إلى بغيت أنا؟", "لا · القانون كيمنع", "red"),
   QA("السؤال الخامس", "السؤال السادس", "elder", "ضاعو ليا القدام", "نسخة + الموقع ديال الإينبس"),
   QA("السؤال السادس", "السؤال السابع", "worker", "شحال من ورقة للبيرميسو؟", "سول الكويستورا"),
   QA("السؤال السابع", "السؤال التامن", "girl", "ADDIZIONALI؟", "الريجيون والكوموني"),
   QA("السؤال التامن", "السؤال التاسع", "man", "التيإفير كيضيع؟", "لا · ديالك"),
   QA("السؤال التاسع", "السؤال العاشر", "farmer", "جوج خدمات؟", "الديكلاراسيون مع الكافو"),
   QA("السؤال العاشر", "والسؤال الحداش", "hijab", "نبدل البنكة؟", "IBAN جديد كتابة"),
   QA("والسؤال الحداش", "السؤال الطناش", "worker", "المستوى صحيح؟", "قرا CCNL · سول النقابة"),
   QA("السؤال الطناش", "السؤال التلطاش", "woman", "الكونيو كنطلبو؟", "لا · المعلم كيحسبو"),
   QA("السؤال التلطاش", "والسؤال الربعطاش", "hijab", "الأسينيو أونيكو فالورقة؟", "لا · الإينبس مباشرة"),
   QA("والسؤال الربعطاش", "والسؤال الخمسطاش", "man", "خدام فالمغرب وإيطاليا؟", "سول الكافو"),
   QA("والسؤال الخمسطاش", "وإلى عندك سؤال آخر", "elder", "شحال نخبيهم؟", "ديما"),
   dict(k="map", at="وإلى عندك سؤال آخر", until=None, box=BIGMAP, **MED_BS),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: شوف الشهر"),
   dict(k="rows", at="واحد: شوف الشهر", until="ستة: شوف الضريبة", y=230, gap=115, size=42, rows=[
     ("الشهر والسمية والكود فيسكال", "1", "واحد: شوف الشهر"), ("التاريخ والمستوى والكونطرا", "2", "جوج: شوف التاريخ"),
     ("البارتايم والساعات", "3", "تلاتة: إلى كنتي بارتايم"), ("الكومبيطينزي", "4", "ربعة: قرا الكومبيطينزي"),
     ("الإينبس · INPS", "5", "خمسة: شوف الإينبس")]),
   dict(k="rows", at="ستة: شوف الضريبة", until="وزيد على هادي جوج", y=230, gap=115, size=42, rows=[
     ("الضريبة والتخفيضات", "6", "ستة: شوف الضريبة"), ("العطلة والبيرميسي", "7", "سبعة: شوف المربع"),
     ("التيإفير", "8", "تمنية: شوف التيإفير"), ("النيتو = البونيفيكو", "9", "تسعود: قارن النيتو"),
     ("خبي الوراق + CU", "10", "عشرة: خبي البوستا باغات")]),
   dict(k="icons", at="وزيد على هادي جوج", until="ونرجعو للتلاتة ديالنا", box=ICB, cols=2, items=[
     ["phone", "ملف BUSTA PAGA", "green"], ["briefcase", "خدمة جديدة = عاود قرا", "gold"]], gap=1.6),
   *PAIR(N_BS, "ونرجعو للتلاتة ديالنا", "رشيد فبولونيا مشى", "worker", "فهمت فين كتمشي الفلوس", "green"),
   *PAIR(MED_BO, "رشيد فبولونيا مشى", "وخديجة فتورينو لقات", "man", "الملف واجد", "gold"),
   *PAIR(N_TO, "وخديجة فتورينو لقات", "وإلى نسيتي شي حاجة", "hijab", "لقيت السطر ديالي", "green"),
   dict(k="cards", at="وإلى نسيتي شي حاجة", until="والأرقام اللي خاصك تحفظ", box=WIDE, cols=3,
        cards=[["scale", "الحقوق", "02"], ["id", "الفوق", "03"], ["map-pin", "المغرب", "04"],
               ["calculator", "الحساب", "05"], ["calendar", "العطلة · TFR", "06"], ["alert-triangle", "الأخطاء", "07"]], gap=1.0),
   dict(k="cards", at="والأرقام اللي خاصك تحفظ", until="وتفكر حتى بلي", box=WIDE, cols=4,
        cards=[["building-bank", "9,19%", "INPS"], ["percentage", "23%", "fino a 28.000 €"], ["cash", "1.000-5.000 €", "contanti"], ["calendar", "16/3", "CU"]], gap=1.0),
   dict(k="steps", at="وتفكر حتى بلي", until="وتفكر: هاد الأرقام", box=MID, steps=[
     ["LORDO", "1"], ["INPS", "2"], ["IRPEF", "3"], ["NETTO", "4"]], gap=1.0),
   dict(k="warn", text="أرقام 2026 · القواعد كتبدل · الحسابات تقريبية", at="وتفكر: هاد الأرقام", until="وإلى بغيتي تتعلم أكثر", y=600),
   dict(k="cards", at="وإلى بغيتي تتعلم أكثر", until="إلى عاونك هاد الدليل", box=WIDE, cols=4,
        cards=[["pig-money", "TFR", "guida"], ["briefcase", "الاستقالة", "guida"], ["wallet", "النازبي", "guida"], ["users", "العائلة", "guida"]], gap=0.9),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="وقول لينا فالكومونتير", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("وقول لينا فالكومونتير", "وصيفط هاد الفيديو", ["man", "hijab"], [(0, "لقيت المستوى غالط", 1.5, "gold"), (1, "وأنا الساعات", 3.5, "blue")]),
   dict(k="map", at="وصيفط هاد الفيديو", until="محتوى إخباري", box=BIGMAP, **MED_BS),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية ولا ضريبية", at="محتوى إخباري", until=None, y=600),
 ]),
]

THUMB = dict(
  title=[("البوستا باغا ديالك", GOLD), "كيفاش تقراها", "سطر بسطر؟"],
  num="≈ 1.400 €", numsub="النيتو من 1.600 خام",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
