import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-22-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-22-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-22-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = [("H", "\nوإلى عندك سؤال آخر، كتبو فالكومونتير، ونجاوبوك فالفيديو الجاي.")]
for _k, _o in CUTS:
    _cut(_k, _o)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · regime forfettario 2026 · persone di fantasia"
S_REQ = "diritto.it 31/12/2025 · InformazioneFiscale 7/1/2026 · Money.it agg. 21/10/2026 (85.000 · 100.000 · 35.000 · 15%/5%)"
S_OPEN = "Fiscozen ago. 2026 · Dequo 17/11/2026 · PartitaIVA.it 13/9/2026 (AA9/12 · ComUnica · PEC · fattura elettronica)"
S_PERM = "PartitaIVA.it · Fiscozen · Assolombarda (lavoro autonomo) · Camera di Commercio di Verona Dir. 01/2026"
S_INPS = "INPS circ. 14/2026 · InformazioneFiscale · Edotto · PartitaIVA.it (18.808 € · 24% / 24,48%) · circ. INPS 8/2026 (26,07%)"
S_CALC = "Money.it · InformazioneFiscale (coefficienti) · Fiscozen giu. 2026 (contributi dedotti) · calcoli Python"
S_CASI = "Money.it · InformazioneFiscale · INPS (over 65: -50%) · registro 18/11 (NASpI)"
S_ERR = "Fiscozen · PartitaIVA.it · diritto.it · consigli generali"
S_QA = "Fonti dei capitoli 02-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860)

MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Beni Mellal", "Torino", "plane"], pins=["Torino", "Beni Mellal"], labels=False)
MED_BG = dict(view="med", hl=["ITA", "MAR"], route=["Khouribga", "Bergamo", "plane"], pins=["Bergamo", "Khouribga"], labels=False)
MED_BO = dict(view="med", hl=["ITA", "MAR"], route=["Fes", "Bologna", "plane"], pins=["Bologna", "Fes"], labels=False)
MAROC_F = dict(view="maroc", hl=["MAR"], pins=["Fes"], labels=False)
MAROC_C = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BG = dict(view="north", pins=["Bergamo"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_VR = dict(view="north", pins=["Verona"], labels=False)
IT_3 = dict(view="italy", pins=["Torino", "Bergamo", "Bologna"], labels=False)

DOC_ROWS = ["PARTITA IVA · CODICE FISCALE", "CLIENTE", "DESCRIZIONE", "IMPORTO", "REGIME FORFETTARIO · SENZA IVA"]
DOC_TAGS = {0: "01 · PARTITA IVA", 1: "02 · CLIENTE", 2: "03 · DESCRIZIONE", 3: "04 · IMPORTO", 4: "05 · SENZA IVA"}
def DOC(focus, at, until, done=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="FATTURA · REGIME FORFETTARIO", rows=DOC_ROWS,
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
 dict(audio="A.wav", text=T["A"], chapter="01 · البارتيتا إيفا: الدليل", src=S_HOME, items=[
   PPL(0.2, "إلى ما زال ما مشترك", ["man", "worker"], [(0, "باغي نخدم على راسي", 1.0, "gold"), (1, "خاصك البارتيتا إيفا", 4.0, "blue")]),
   dict(k="head", text="البارتيتا إيفا فإيطاليا للمغاربة", at="أول حاجة غادي يقولها", until="إلى ما زال ما مشترك", sub="PARTITA IVA · FORFETTARIO 2026"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="فهاد الدليل غادي نشرحو", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="vs", at="فهاد الدليل غادي نشرحو", until="وزيد عليه حاجة", box=VSB,
        right=dict(title="العادية", value="15%", sub="imposta sostitutiva", icon="percentage", color="gold"),
        left=dict(title="الخدمة الجديدة", value="5%", sub="5 anni · con requisiti", icon="trending-down", color="green"), gap=3.0),
   dict(k="hub", at="وزيد عليه حاجة", until="ولكن ردّ البال", box=HUBB, center=["calculator", "الفورفيتاريو"],
        items=[["percentage", "نسبة وحدة", "gold"], ["receipt", "بلا IVA", "blue"], ["chart-bar", "معامل الربح", "green"]], gap=1.5),
   dict(k="vs", at="ولكن ردّ البال", until="فهاد الفيديو غادي نمشيو", box=VSB,
        right=dict(title="البارتيتا إيفا", value="لا", sub="non è un permesso", icon="x", color="red"),
        left=dict(title="البيرميسو", value="اللول", sub="permesso di soggiorno", icon="id", color="green"), gap=3.0),
   dict(k="cards", at="فهاد الفيديو غادي نمشيو", until="وعندنا فصل خاص", box=WIDE, cols=3,
        cards=[["clipboard-check", "الشروط", "requisiti"], ["file-text", "الوراق", "AA9/12 · ComUnica"], ["id", "البيرميسو", "permesso"],
               ["building-bank", "الإينبس", "INPS"], ["calculator", "الحساب", "esempi"], ["alert-triangle", "الأخطاء", "errori"]], gap=1.4),
   MAPF(MED_TO, "وعندنا فصل خاص", "وعندنا حسابات حقيقية"),
   dict(k="big", text="2026", sub="الأرقام ديال هاد العام", at="وعندنا حسابات حقيقية", until="غادي نمشيو مع تلاتة"),
   dict(k="map", at="غادي نمشيو مع تلاتة", until="يوسف فتورينو، جا", box=BIGMAP, **IT_3),
   *PAIR(N_TO, "يوسف فتورينو، جا", "رشيد فبيرغامو، جا", "man", "نبيع فالمارشي", "gold"),
   *PAIR(N_BG, "رشيد فبيرغامو، جا", "وسلمى فبولونيا، جات", "worker", "بناي على راسي", "blue"),
   *PAIR(N_BO, "وسلمى فبولونيا، جات", "كل واحد فيهم عندو", "hijab", "ترجمانة · وسيطة ثقافية", "green"),
   dict(k="icons", at="كل واحد فيهم عندو", until="وشكون اللي خاصو", box=ICB, cols=3, items=[
     ["building-store", "البيع", "gold"], ["tool", "الحرفة", "blue"], ["briefcase", "المهنة الحرة", "green"]], gap=1.5),
   dict(k="cards", at="وشكون اللي خاصو", until="ونقولها من الأول", box=WIDE, cols=3,
        cards=[["user", "باغي يبدا", "nuova attività"], ["building-factory", "خدام + زايد", "dipendente"], ["mail", "جاتو رسالة", "INPS"]], gap=1.8),
   dict(k="warn", text="القواعد ديال 2026 · سول الكومرشاليستا قبل ما تحل", at="ونقولها من الأول", until="سيفي هاد الفيديو", y=600),
   PPL("سيفي هاد الفيديو", None, ["woman", "worker"], [(0, "سيفي الفيديو", 1.0, "green"), (1, "صيفطو للي باغي يخدم على راسو", 3.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط ديال الفورفيتاريو", at=0.1, until="الشرط اللول: المدخول"),
   dict(k="big", text="85.000 €", sub="الحد ديال المدخول فالعام", at="الشرط اللول: المدخول", until="وإلى فتيتيه بين"),
   dict(k="bars", at="وإلى فتيتيه بين", until="الشرط التاني: الخدمة", box=BARB, bars=[
     ["حتى لهنا", 85, "85.000 €", "green"], ["العام الجاي برا", 100, "100.000 €", "gold"], ["برا دغيا", 110, "+100.000 €", "red"]]),
   dict(k="vs", at="الشرط التاني: الخدمة", until="مثال باش تفهم", box=VSB,
        right=dict(title="قبل", value="30.000 €", sub="", icon="x", color="grey"),
        left=dict(title="2025 · 2026", value="35.000 €", sub="reddito da lavoro dipendente", icon="briefcase", color="green"), gap=3.0),
   PPL("مثال باش تفهم", "الشرط التالت: ما تكونش", ["worker", "office"], [(0, "شديت 40.000 فالمصنع", 1.0, "gold"), (1, "هاد العام لا", 3.5, "red")]),
   dict(k="icons", at="الشرط التالت: ما تكونش", until="الشرط الرابع، وهو مهم", box=ICB, cols=3, items=[
     ["users", "شركة الأشخاص", "red"], ["home", "شركة عائلية", "red"], ["building-bank", "شركة محدودة", "red"]], gap=1.3),
   PPL("الشرط الرابع، وهو مهم", "الشرط الخامس: إلى عندك", ["man", "worker"], [(0, "حل البارتيتا إيفا وبقا عندي", 1.0, "red"), (1, "لا · المعلم القديم", 3.5, "red")]),
   dict(k="big", text="20.000 €", sub="المصاريف ديال الخدامة فالعام", at="الشرط الخامس: إلى عندك", until="دابا الضريبة."),
   dict(k="vs", at="دابا الضريبة.", until="أولا، ما كنتيش", box=VSB,
        right=dict(title="العادية", value="15%", sub="", icon="percentage", color="gold"),
        left=dict(title="5 سنين اللولين", value="5%", sub="nuova attività", icon="trending-down", color="green"), gap=3.0),
   dict(k="steps", at="أولا، ما كنتيش", until="مثال: إلى حليتي", box=MID, steps=[
     ["3 سنين بلا خدمة على الراس", "1"], ["ماشي استمرار", "2"], ["المحل القديم تحت 85.000", "3"]], gap=4.0, check_after=999),
   dict(k="big", text="5 سنين", sub="من 2026 حتى 2030", at="مثال: إلى حليتي", until="ونرجعو للأمثلة."),
   *PAIR(N_TO, "ونرجعو للأمثلة.", "رشيد فبيرغامو كان", "man", "خدمة جديدة: خمسة فالمية", "green"),
   *PAIR(N_BG, "رشيد فبيرغامو كان", "وسلمى فبولونيا كانت", "worker", "نفس الشركة؟ خطر", "red"),
   *PAIR(N_BO, "وسلمى فبولونيا كانت", "الخلاصة ديال هاد الفصل", "hijab", "الترجمة جديدة: خمسة فالمية", "green"),
   dict(k="rows", at="الخلاصة ديال هاد الفصل", until=None, y=250, gap=125, size=44, rows=[
     ("الحد ديال المدخول", "85.000 €", "الخلاصة ديال هاد الفصل"), ("الخلصة عند المعلم", "35.000 €", "الخلصة عند المعلم تحت"),
     ("المعلم القديم", "لا", "ما تخدمش لنفس المعلم القديم"), ("الخدمة الجديدة", "5%", "والخمسة فالمية غير")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق وفين كتحلها", src=S_OPEN, items=[
   dict(k="chapter", num="03", title="الوراق وفين كتحلها", at=0.1, until="أول حاجة خاصك تعرفها"),
   dict(k="cards", at="أول حاجة خاصك تعرفها", until="الطريق اللول، للمهنة", box=WIDE, cols=3,
        cards=[["briefcase", "المهنة الحرة", "AA9/12"], ["building-store", "التجارة والحرفة", "ComUnica"], ["home", "الترخيص", "Comune · SUAP"]], gap=1.2),
   dict(k="steps", at="الطريق اللول، للمهنة", until="الطريق التاني، للتجارة", box=MID, steps=[
     ["AA9/12", "1"], ["SPID · CIE", "online"], ["ولا الكومرشاليستا", "2"], ["0 € عند الدولة", "OK"]], gap=3.0, check_after=999),
   dict(k="hub", at="الطريق التاني، للتجارة", until="وهاد الملف كيطلب", box=HUBB, center=["file-text", "ComUnica"],
        items=[["building-bank", "الكامرا", "gold"], ["receipt-tax", "الضرائب", "blue"], ["users", "الإينبس", "green"], ["shield-check", "التأمين", "red"]], gap=1.4),
   dict(k="icons", at="وهاد الملف كيطلب", until="الطريق التالت، للخدمات", box=ICB, cols=3, items=[
     ["key", "التوقيع الرقمي", "gold"], ["mail", "البيك · PEC", "blue"], ["coin-euro", "الكامرا والتنبر", "green"]], gap=1.5),
   *PAIR(N_TO, "الطريق التالت، للخدمات", "دابا الوراق اللي خاصك", "office", "الترخيص من الكوموني", "blue"),
   dict(k="icons", at="دابا الوراق اللي خاصك", until="وكاين حاجة مهمة: الكود", box=ICB, cols=4, items=[
     ["file-certificate", "الكود فيسكال", "gold"], ["id", "البيرميسو", "blue"], ["e-passport", "الباسبور", "green"], ["home", "العنوان", "red"]], gap=1.2),
   dict(k="big", text="ATECO", sub="الكود ديال النشاط = المعامل", at="وكاين حاجة مهمة: الكود", until="ومن بعد ما تحل؟"),
   dict(k="vs", at="ومن بعد ما تحل؟", until="دابا نقراو الفاتورة", box=VSB,
        right=dict(title="فاتورة الكاغط", value="لا", sub="", icon="x", color="red"),
        left=dict(title="الفاتورة الإلكترونية", value="إيه", sub="obbligatoria", icon="file-text", color="green"), gap=3.0),
   DOC(0, "دابا نقراو الفاتورة", "النقطة التانية: المعلومات"),
   DOC(1, "النقطة التانية: المعلومات", "النقطة التالتة: الوصف", done=[0]),
   DOC(2, "النقطة التالتة: الوصف", "النقطة الرابعة: المبلغ", done=[0, 1]),
   DOC(3, "النقطة الرابعة: المبلغ", "النقطة الخامسة: جملة", done=[0, 1, 2]),
   DOC(4, "النقطة الخامسة: جملة", "إلى نقصات شي نقطة", done=[0, 1, 2, 3]),
   dict(k="warn", text="نقصات شي نقطة؟ الفاتورة ممكن تترفض", at="إلى نقصات شي نقطة", until="نرجعو للأمثلة. سلمى", y=600),
   *PAIR(N_BO, "نرجعو للأمثلة. سلمى", "يوسف فتورينو كيبيع", "hijab", "AA9/12 بالسبيد", "green"),
   *PAIR(N_TO, "يوسف فتورينو كيبيع", "ورشيد فبيرغامو بناي", "man", "ComUnica + الكوموني", "gold"),
   *PAIR(N_BG, "ورشيد فبيرغامو بناي", "ونصيحة: قبل ما تختار", "worker", "الحرفيين + التأمين", "blue"),
   PPL("ونصيحة: قبل ما تختار", "الخلاصة ديال هاد الفصل", ["man", "office"], [(0, "أشمن كود نختار؟", 1.0, "gold"), (1, "سول قبل · الكود كيبدل الضريبة", 3.5, "green")]),
   dict(k="rows", at="الخلاصة ديال هاد الفصل", until=None, y=250, gap=125, size=44, rows=[
     ("المهنة الحرة", "AA9/12", "الخلاصة ديال هاد الفصل"), ("التجارة والحرفة", "ComUnica", "التجارة والحرفة كيمشيو"),
     ("الترخيص", "Comune", "والترخيص من الكوموني")]),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · البيرميسو والمغرب", src=S_PERM, items=[
   dict(k="chapter", num="04", title="البيرميسو والمغرب", at=0.1, until="أول قاعدة، ونعاودوها"),
   dict(k="vs", at="أول قاعدة، ونعاودوها", until="البيرميسو اللي كيسمح", box=VSB,
        right=dict(title="البارتيتا إيفا", value="رقم ضريبي", sub="posizione fiscale", icon="receipt-tax", color="gold"),
        left=dict(title="الحق فالخدمة", value="البيرميسو", sub="permesso idoneo", icon="id", color="green"), gap=3.0),
   dict(k="icons", at="البيرميسو اللي كيسمح", until="أما البيرميسو ديال القراية", box=ICB, cols=4, items=[
     ["briefcase", "الخدمة على الراس", "green"], ["building-factory", "الخدمة عند المعلم", "gold"], ["users", "العائلة", "gold"], ["id", "الإقامة الطويلة", "gold"]], gap=1.2),
   *PAIR(N_VR, "والكامرا ديال التجارة ديال فيرونا", "أما البيرميسو ديال القراية", "office", "الخدمة + العائلة: مقبولين", "green"),
   PPL("أما البيرميسو ديال القراية", "دابا التجديد.", ["girl", "office"], [(0, "عندي بيرميسو القراية", 1.0, "gold"), (1, "سول الكويستورا قبل", 3.5, "blue")]),
   dict(k="steps", at="دابا التجديد.", until="وبعض الكامرات ديال التجارة", box=MID, steps=[
     ["الخدمة بصح", "1"], ["دخل كافي", "2"], ["سكنى", "3"], ["ترخيص إلى خاص", "4"]], gap=3.0, check_after=999),
   dict(k="big", text="فيرونا", sub="مثال محلي · ماشي قاعدة وطنية", at="وبعض الكامرات ديال التجارة", until="والمدة؟"),
   dict(k="bars", at="والمدة؟", until="دابا المغرب.", box=BARB, bars=[
     ["البيرميسو", 2, "2", "blue"], ["التجديد", 3, "3", "green"]]),
   MAPF(MED_TO, "دابا المغرب.", "السؤال التاني: مشيتي"),
   dict(k="calendar", at="السؤال التاني: مشيتي", until="السؤال التالت: رجعتي", box=WIDE, day=12, month="شهر", sub="INPS · anche in vacanza"),
   PPL("السؤال التالت: رجعتي", "السؤال الرابع: الوراق", ["elder", "office"], [(0, "رجعت للمغرب", 1.0, "gold"), (1, "سد البارتيتا إيفا قبل", 3.5, "red")]),
   MAPF(MAROC_F, "السؤال الرابع: الوراق", "نرجعو للأمثلة. يوسف"),
   *PAIR(N_TO, "نرجعو للأمثلة. يوسف", "رشيد عندو البيرميسو", "man", "سولت الكامرا قبل", "green"),
   *PAIR(MED_BG, "رشيد عندو البيرميسو", "إلى عجبك هاد الشرح", "worker", "دخل مصرح بيه", "gold"),
   dict(k="cta", at="إلى عجبك هاد الشرح", until="ونصيحة: ملي تمشي تجدد", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
   dict(k="cards", at="ونصيحة: ملي تمشي تجدد", until="الخلاصة: البيرميسو قبل", box=WIDE, cols=3,
        cards=[["receipt", "الفواتير", "fatture"], ["receipt-tax", "الدكلاراسيون", "redditi"], ["building-bank", "الإينبس", "F24"]], gap=1.5),
   dict(k="rows", at="الخلاصة: البيرميسو قبل", until=None, y=300, gap=130, size=46, rows=[
     ("البيرميسو", "1", "الخلاصة: البيرميسو قبل"), ("البارتيتا إيفا", "2", "ماشي العكس")]),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الإينبس والضرائب بالحساب", src=S_INPS, items=[
   dict(k="chapter", num="05", title="الإينبس والضرائب بالحساب", at=0.1, until="نبداو بالحساب ديال الربح"),
   dict(k="big", text="100 €", sub="جزء منهم هو الربح = المعامل", at="نبداو بالحساب ديال الربح", until="التجارة بالجملة"),
   dict(k="bars", at="التجارة بالجملة", until="دابا الإينبس.", box=BARB, bars=[
     ["التجارة", 40, "40%", "green"], ["المارشي", 54, "54%", "blue"], ["الوسطاء", 62, "62%", "gold"],
     ["أخرى", 67, "67%", "gold"], ["المهن الحرة", 78, "78%", "red"], ["البني", 86, "86%", "red"]]),
   dict(k="big", text="18.808 €", sub="الحد الأدنى · التجار والحرفيين 2026", at="دابا الإينبس.", until="الحرفي كيخلص"),
   dict(k="vs", at="الحرفي كيخلص", until="يعني الحد الأدنى فالعام", box=VSB,
        right=dict(title="التاجر", value="24,48%", sub="commercianti", icon="building-store", color="gold"),
        left=dict(title="الحرفي", value="24%", sub="artigiani", icon="tool", color="blue"), gap=3.0),
   dict(k="vs", at="يعني الحد الأدنى فالعام", until="وكيتخلصو على ربعة", box=VSB,
        right=dict(title="التاجر", value="4.611 €", sub="minimo annuo", icon="building-store", color="gold"),
        left=dict(title="الحرفي", value="4.521 €", sub="minimo annuo", icon="tool", color="blue"), gap=3.0),
   dict(k="cards", at="وكيتخلصو على ربعة", until="والمهن الحرة بلا", box=WIDE, cols=4,
        cards=[["calendar", "18/5", "2026"], ["calendar", "20/8", "2026"], ["calendar", "16/11", "2026"], ["calendar", "16/2", "2027"]], gap=1.2),
   *PAIR(N_BO, "والمهن الحرة بلا", "وكاين تخفيض ديال", "hijab", "تقريبا 26 فالمية · بلا حد ثابت", "blue"),
   dict(k="vs", at="وكاين تخفيض ديال", until="والضريبة؟", box=VSB,
        right=dict(title="بلا تخفيض", value="4.611 €", sub="", icon="building-store", color="grey"),
        left=dict(title="بالتخفيض", value="2.997 €", sub="-35% · pensione più bassa", icon="trending-down", color="gold"), gap=3.0),
   dict(k="steps", at="والضريبة؟", until="الحساب اللول: يوسف", box=MID, steps=[
     ["المدخول × المعامل", "1"], ["ناقص الإينبس", "2"], ["× النسبة", "5% · 15%"]], gap=2.5, check_after=999),
   *PAIR(N_TO, "الحساب اللول: يوسف", "باع بتلاتين ألف", "man", "تقريبا 579 € ديال الضريبة", "green"),
   dict(k="rows", at="باع بتلاتين ألف", until="الحساب التاني: رشيد", y=250, gap=110, size=42, rows=[
     ("البيع", "30.000 €", "باع بتلاتين ألف"), ("الربح", "16.200 € (54%)", "إذن الربح ستطاش"),
     ("الإينبس", "4.611 €", "كيخلص الحد الأدنى"), ("الباقي", "11.588 €", "الباقي تقريبا حداش"), ("الضريبة", "579 € (5%)", "بخمسة فالمية، الضريبة")]),
   *PAIR(N_BG, "الحساب التاني: رشيد", "خدم بربعين ألف", "worker", "تقريبا 3.922 € ديال الضريبة", "gold"),
   dict(k="rows", at="خدم بربعين ألف", until="الحساب التالت: سلمى", y=250, gap=110, size=42, rows=[
     ("الخدمة", "40.000 €", "خدم بربعين ألف"), ("الربح", "34.400 € (86%)", "الربح تلاتة وتلاتين"),
     ("الإينبس", "8.256 € (24%)", "الإينبس ربعة وعشرين فالمية، يعني"), ("الباقي", "26.144 €", "الباقي ستة وعشرين"), ("الضريبة", "3.922 € (15%)", "بخمسطاش فالمية، الضريبة")]),
   *PAIR(N_BO, "الحساب التالت: سلمى", "شفتي؟ نفس الطريقة", "hijab", "تقريبا 577 € ديال الضريبة", "green"),
   dict(k="bars", at="شفتي؟ نفس الطريقة", until="والنصيحة الذهبية", box=BARB, bars=[
     ["يوسف · 30.000", 579, "579 €", "green"], ["رشيد · 40.000", 3922, "3.922 €", "red"], ["سلمى · 20.000", 577, "577 €", "green"]]),
   dict(k="hub", at="والنصيحة الذهبية", until=None, box=HUBB, center=["pig-money", "خبي كل شهر"],
        items=[["building-bank", "الإينبس", "gold"], ["receipt-tax", "الضريبة", "blue"], ["calendar", "الآجال", "green"]], gap=1.2),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة اللولة: خدام"),
   PPL("الحالة اللولة: خدام", "الحالة التانية: المعلم", ["worker", "office"], [(0, "18.000 فالمصنع + الويكاند", 1.0, "gold"), (1, "ممكن · تحت 35.000", 3.5, "green")]),
   dict(k="icons", at="الحالة التانية: المعلم", until="الحالة التالتة: المدخول", box=ICB, cols=4, items=[
     ["luggage", "العطلة", "red"], ["stethoscope", "المرض", "red"], ["coin-euro", "التريديتشيزيما", "red"], ["wallet", "النازبي", "red"]], gap=1.2),
   dict(k="bars", at="الحالة التالتة: المدخول", until="الحالة الرابعة: عندك", box=BARB, bars=[
     ["90.000", 90, "حتى آخر العام", "gold"], ["110.000", 110, "برا دغيا", "red"]]),
   dict(k="big", text="-50%", sub="65 عام وفوق · مع البانسيون", at="الحالة الرابعة: عندك", until="الحالة الخامسة: المرا"),
   PPL("الحالة الخامسة: المرا", "الحالة السادسة: خدمتي", ["woman", "man"], [(0, "كنعاون فالمحل", 1.0, "gold"), (1, "سول الكومرشاليستا", 3.5, "blue")]),
   dict(k="warn", text="البارتيتا إيفا ناعسة = الإينبس كيتحسب", at="الحالة السادسة: خدمتي", until="الحالة السابعة: عندك", y=600),
   dict(k="hub", at="الحالة السابعة: عندك", until="الحالة التامنة: الكليان", box=HUBB, center=["report-money", "المدخول"],
        items=[["file-text", "الإيزي", "gold"], ["users", "الأدي", "blue"], ["wallet", "النازبي", "red"]], gap=1.4),
   *PAIR(MAROC_C, "الحالة التامنة: الكليان", "الحالة التاسعة: باغي", "hijab", "كليان فكازا: الكومرشاليستا", "gold"),
   dict(k="vs", at="الحالة التاسعة: باغي", until="الحالة العاشرة: البيرميسو", box=VSB,
        right=dict(title="تشري باش تنقص الضريبة", value="لا", sub="", icon="car", color="red"),
        left=dict(title="المعامل", value="%", sub="spese forfettarie", icon="calculator", color="green"), gap=3.0),
   dict(k="icons", at="الحالة العاشرة: البيرميسو", until="الحالة الحادية عشر", box=ICB, cols=2, items=[
     ["id", "البيرميسو القديم", "gold"], ["receipt", "الريسيفوطا", "blue"]], gap=1.2),
   PPL("الحالة الحادية عشر", "نرجعو للأمثلة. يوسف قرر", ["man", "worker"], [(0, "نحلو شركة جوج؟", 1.0, "gold"), (1, "حسبو مع الكومرشاليستا", 3.5, "blue")]),
   dict(k="map", at="نرجعو للأمثلة. يوسف قرر", until="الخلاصة: كل حالة", box=BIGMAP, **IT_3),
   dict(k="cards", at="الخلاصة: كل حالة", until=None, box=WIDE, cols=3,
        cards=[["user", "يوسف", "solo autonomo"], ["tool", "رشيد", "clienti nuovi"], ["school", "سلمى", "scuola + traduzioni"]], gap=1.2),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء وشنو دير", at=0.1, until="الخطأ اللول: تحل"),
   PPL("الخطأ اللول: تحل", "الخطأ التاني: تخلي", ["man", "worker"], [(0, "خلصني ونجيب ليك البيرميسو", 1.0, "red"), (1, "نصاب!", 3.5, "red")]),
   dict(k="big", text="آلاف €", sub="البارتيتا إيفا المنسية", at="الخطأ التاني: تخلي", until="الخطأ التالت: ما تخبيش"),
   dict(k="steps", at="الخطأ التالت: ما تخبيش", until="الخطأ الرابع: الكود", box=MID, steps=[
     ["الضريبة ديال العام اللي فات", "1"], ["التسبيق ديال العام الجاري", "2"]], gap=3.0, check_after=999),
   dict(k="vs", at="الخطأ الرابع: الكود", until="الخطأ الخامس: تخدم", box=VSB,
        right=dict(title="الكود الغالط", value="78%", sub="", icon="x", color="red"),
        left=dict(title="البيع فالمارشي", value="54%", sub="", icon="building-store", color="green"), gap=3.0),
   dict(k="warn", text="نفس المعلم القديم = برا الفورفيتاريو", at="الخطأ الخامس: تخدم", until="الخطأ السادس: الفاتورة", y=600),
   DOC(4, "الخطأ السادس: الفاتورة", "الخطأ السابع: ما تطلبش", done=[0, 1, 2, 3]),
   dict(k="calendar", at="الخطأ السابع: ما تطلبش", until="الخطأ التامن: تقبل", box=WIDE, day=28, month=2, sub="2026 · riduzione 35%"),
   dict(k="icons", at="الخطأ التامن: تقبل", until="الخطأ التاسع: تفوت", box=ICB, cols=2, items=[
     ["cash", "كاش بلا فاتورة", "red"], ["receipt", "فاتورة ولا تيكي", "green"]], gap=1.5),
   dict(k="big", text="100.000 €", sub="من داك النهار: IVA", at="الخطأ التاسع: تفوت", until="الخطأ العاشر: تمشي"),
   MAPF(MED_BO, "الخطأ العاشر: تمشي", "الخطأ الحادي عشر: تحل البيك"),
   dict(k="icons", at="الخطأ الحادي عشر: تحل البيك", until="الخطأ الثاني عشر: تصدق", box=ICB, cols=1, items=[
     ["mail", "البيك: اقراه ديما", "gold"]], gap=1.0),
   PPL("الخطأ الثاني عشر: تصدق", "دابا، شنو دير", ["hijab", "office"], [(0, "بلا ضريبة وبلا إينبس؟", 1.0, "red"), (1, "ماشي صحيح", 3.5, "green")]),
   dict(k="hub", at="دابا، شنو دير", until="نرجعو للأمثلة. يوسف حل", box=HUBB, center=["key", "الحلول"],
        items=[["clock", "الرافيدمينطو", "gold"], ["building-bank", "التقسيط فالإينبس", "blue"], ["users", "النقابة", "green"], ["x", "سد إلى ما بديتيش", "red"]], gap=2.0),
   *PAIR(N_TO, "نرجعو للأمثلة. يوسف حل", "رشيد طلب من الكومرشاليستا", "man", "كونطو خاص بالخدمة", "green"),
   *PAIR(N_BG, "رشيد طلب من الكومرشاليستا", "وسلمى، قبل ما تمشي", "worker", "الآجال فالكوزينة", "gold"),
   *PAIR(MED_BO, "وسلمى، قبل ما تمشي", "الخلاصة: البارتيتا إيفا", "hijab", "خلصت كلشي قبل العطلة", "green"),
   dict(k="rows", at="الخلاصة: البارتيتا إيفا", until=None, y=300, gap=130, size=46, rows=[
     ("تبع الأرقام", "كل شهر", "الخلاصة: البارتيتا إيفا")]),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول:"),
   QA("السؤال اللول:", "السؤال التاني:", "worker", "شحال كيكلف الحلان؟", "عند الضرائب: 0 €", "gold"),
   QA("السؤال التاني:", "السؤال التالت:", "man", "نحلها بوحدي؟", "المهنة الحرة: إيه", "blue"),
   QA("السؤال التالت:", "السؤال الرابع:", "worker", "ما خدمتش هاد العام؟", "التاجر: الحد الأدنى", "red"),
   QA("السؤال الرابع:", "السؤال الخامس:", "hijab", "شحال من عام بخمسة فالمية؟", "5 سنين", "gold"),
   QA("السؤال الخامس:", "السؤال السادس:", "woman", "والـ IVA؟", "ما كتزيدهاش", "blue"),
   *PAIR(N_BG, "السؤال السادس:", "السؤال السابع:", "worker", "خدام + البارتيتا إيفا: ممكن", "green"),
   QA("السؤال السابع:", "السؤال التامن:", "man", "كتعطيني البيرميسو؟", "لا", "red"),
   QA("السؤال التامن:", "السؤال التاسع:", "girl", "بيرميسو القراية؟", "سول قبل", "gold"),
   QA("السؤال التاسع:", "السؤال العاشر:", "man", "الطوموبيل والتيليفون؟", "لا · المعامل", "blue"),
   QA("السؤال العاشر:", "السؤال الحادي عشر:", "worker", "التخفيض كيضرني؟", "البانسيون قل", "gold"),
   QA("السؤال الحادي عشر:", "السؤال الثاني عشر:", "woman", "فوقاش الحد الأدنى؟", "ماي · غشت · نونبر · فبراير", "blue"),
   QA("السؤال الثاني عشر:", "السؤال التالت عشر:", "elder", "سديتها: الكوتيزاسيون؟", "كيبقاو للبانسيون", "green"),
   QA("السؤال التالت عشر:", "السؤال الرابع عشر:", "man", "الكليان كيخلص كاش؟", "ديما الفاتورة", "gold"),
   QA("السؤال الرابع عشر:", "السؤال الخامس عشر:", "hijab", "الإيزي غادي يطلع؟", "ممكن", "blue"),
   *PAIR(N_BO, "السؤال الخامس عشر:", "السؤال السادس عشر:", "office", "الكومرشاليستا · الكاف · الجمعيات", "green"),
   QA("السؤال السادس عشر:", "السؤال السابع عشر:", "man", "فتيت الحد؟", "العام الجاي النظام العادي", "gold"),
   QA("السؤال السابع عشر:", "السؤال التامن عشر:", "elder", "65 عام والبانسيون؟", "النص فالإينبس", "green"),
   *PAIR(N_TO, "السؤال التامن عشر:", "السؤال التاسع عشر:", "man", "مارشي فمدينة أخرى؟ سول الكوموني", "blue"),
   QA("السؤال التاسع عشر:", "السؤال العشرين:", "worker", "حد أدنى ديال الضريبة؟", "لا · غير الإينبس", "gold"),
   QA("السؤال العشرين:", "السؤال الواحد وعشرين:", "woman", "دابا ولا يناير؟", "ملي تبدا بصح", "green"),
   QA("السؤال الواحد وعشرين:", None, "man", "التقسيط فالإينبس؟", "إيه · ما تتسناش", "blue"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: البيرميسو"),
   dict(k="rows", at="واحد: البيرميسو", until="ستة: فين كتحلها", y=210, gap=110, size=42, rows=[
     ("البيرميسو", "1", "واحد: البيرميسو"),
     ("نوع الخدمة", "2", "جوج: نوع الخدمة"),
     ("الكود والمعامل", "ATECO", "تلاتة: الكود"),
     ("الشروط", "85.000 €", "ربعة: الشروط"),
     ("الضريبة", "5% / 15%", "خمسة: خمسة فالمية"),
   ]),
   dict(k="rows", at="ستة: فين كتحلها", until="وكيفاش تبدا من الغدا؟", y=210, gap=110, size=42, rows=[
     ("فين كتحلها", "AA9/12 · ComUnica", "ستة: فين كتحلها"),
     ("الإينبس", "INPS", "سبعة: الإينبس"),
     ("خبي كل شهر", "8", "تمنية: خبي"),
     ("الفاتورة الإلكترونية", "9", "تسعة: الفاتورة"),
     ("قبل المغرب", "10", "عشرة: قبل ما تمشي"),
   ]),
   PPL("وكيفاش تبدا من الغدا؟", "ونرجعو للتلاتة ديالنا", ["man", "office"], [(0, "شحال غادي نخلص؟", 1.0, "gold"), (1, "نحسبو قبل ما توقع", 3.5, "green")]),
   dict(k="map", at="ونرجعو للتلاتة ديالنا", until="والأرقام المهمة", box=BIGMAP, **IT_3),
   dict(k="cards", at="والأرقام المهمة", until="وإلى كنتي غير كتفكر", box=WIDE, cols=4,
        cards=[["chart-bar", "85.000 €", "limite"], ["x", "100.000 €", "uscita"], ["briefcase", "35.000 €", "dipendente"], ["building-bank", "18.808 €", "minimale INPS"]], gap=1.3),
   dict(k="steps", at="وإلى كنتي غير كتفكر", until="وتفكر: هاد الأرقام", box=MID, steps=[
     ["المدخول", "1"], ["المعامل", "2"], ["الإينبس", "3"], ["الضريبة", "4"]], gap=2.5, check_after=999),
   dict(k="warn", text="أرقام 2026 · القوانين كتبدل · شوف الموقع الرسمي", at="وتفكر: هاد الأرقام", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="وقول لينا", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("وقول لينا", "وصيفط هاد الفيديو", ["man", "hijab"], [(0, "عندي البارتيتا إيفا", 1.5, "gold"), (1, "وأنا باغية نحلها", 3.5, "blue")]),
   dict(k="map", at="وصيفط هاد الفيديو", until="محتوى إخباري", box=BIGMAP, **MED_BO),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة ضريبية ولا قانونية", at="محتوى إخباري", until=None, y=600),
 ]),
]

THUMB = dict(
  title=[("باغي تخدم على راسك؟", GOLD), "البارتيتا إيفا فالفورفيتاريو", "الإينبس والضريبة بالحساب"],
  num="5%", numsub="الضريبة · 5 سنين اللولين",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
