import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-21-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-21-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-21-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = [("A", " يلاه نبداو.")]
for _k, _o in CUTS:
    _cut(_k, _o)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · spid.gov.it · Poste Italiane · persone di fantasia"
S_REQ = "spid.gov.it FAQ (documento italiano, codice fiscale, e-mail, cellulare, livelli 1-2-3) · Namirial · LentePubblica"
S_CIE = "AgendaDigitale 2026 · LentePubblica · Money.it 8/1/2026 · Namirial (16,79 € · ~22,21 € · 6 giorni · PIN/PUK · 3/5/10 anni)"
S_MA = "Le Matin 7/12/2022 · Médias24 31/8/2025 · Le360 · La Vie Éco (Mon e-ID DGSN) · registro 13/11 e 25/11 (ePolice, E-Rokhsati)"
S_STEP = "poste.it/posteid · Sky TG24 3/1/2026 · PMI.it · Money.it · Altroconsumo (6 €/anno dal 2° anno, esenti, 24 mesi) · spid.gov.it"
S_CASI = "spid.gov.it · AgendaDigitale · LentePubblica · Comune di Como · Poste.it · DL 108/2026 (carta cartacea fino al 31/1/2027)"
S_ERR = "spid.gov.it (recupero credenziali) · Namirial (PUK) · consigli generali di sicurezza"
S_QA = "Fonti dei capitoli 02-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860)

MED_BS = dict(view="med", hl=["ITA", "MAR"], route=["Khouribga", "Brescia", "plane"], pins=["Brescia", "Khouribga"], labels=False)
MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Torino", "plane"], pins=["Torino", "Casablanca"], labels=False)
MED_BO = dict(view="med", hl=["ITA", "MAR"], route=["Fes", "Bologna", "plane"], pins=["Bologna", "Fes"], labels=False)
MAROC_R = dict(view="maroc", hl=["MAR"], pins=["Rabat"], labels=False)
MAROC_K = dict(view="maroc", hl=["MAR"], pins=["Khouribga"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
IT_3 = dict(view="italy", pins=["Brescia", "Torino", "Bologna"], labels=False)

DOC_ROWS = ["RICEVUTA: PIN 1/2", "RICEVUTA: PUK 1/2", "CARTA: PIN 2/2", "CARTA: PUK 2/2"]
DOC_TAGS = {0: "01 · PIN (RICEVUTA)", 1: "02 · PUK (RICEVUTA)", 2: "03 · PIN (CARTA)", 3: "04 · PUK"}
def DOC(focus, at, until, done=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="CIE · PIN / PUK", rows=DOC_ROWS,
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
 dict(audio="A.wav", text=T["A"], chapter="01 · السبيد والكارطا: الدليل", src=S_HOME, items=[
   PPL(0.2, "أول سؤال غادي يطرح", ["man", "hijab"], [(0, "بغيت نطلب البونوس", 1.0, "gold"), (1, "دخل بالسبيد!", 4.0, "red")]),
   dict(k="head", text="السبيد والكارطا الإلكترونية للمغاربة", at="أول سؤال غادي يطرح", until="إلى ما زال ما مشترك", sub="SPID · CIE · CieID"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الدليل مهم", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="calendar", at="علاش هاد الدليل مهم", until="وحيت من تلاتة غشت", box=WIDE, day=1, month=1, sub="SPID Poste · 6 € dal 2° anno"),
   dict(k="vs", at="وحيت من تلاتة غشت", until="وشنو كتقدر دير", box=VSB,
        right=dict(title="الكارطا ديال الكاغط", value="31/1/2027", sub="solo alcuni usi in Italia", icon="x", color="red"),
        left=dict(title="الكارطا الإلكترونية", value="CIE", sub="10 anni", icon="id", color="green"), gap=3.0),
   dict(k="hub", at="وشنو كتقدر دير", until="وكاين حاجة مهمة بزاف", box=HUBB, center=["key", "الهوية الرقمية"],
        items=[["building-bank", "الإينبس", "gold"], ["file-text", "الإيزي", "blue"], ["receipt-tax", "730", "green"],
               ["home", "الكوموني", "red"], ["stethoscope", "الصحة", "blue"]], gap=1.2),
   dict(k="steps", at="وكاين حاجة مهمة بزاف", until="فهاد الفيديو غادي نمشيو", box=MID, steps=[
     ["الريزيدينسا", "anagrafe"], ["الكارطا الإلكترونية", "CIE"], ["السبيد", "SPID"]], gap=4.0, check_after=999),
   dict(k="cards", at="فهاد الفيديو غادي نمشيو", until="وعندنا فصل خاص على المغرب", box=WIDE, cols=3,
        cards=[["key", "شنو هو", "SPID · CIE"], ["clipboard-check", "الشروط", "requisiti"], ["id", "الكوموني", "CIE"],
               ["world", "المغرب", "Mon e-ID"], ["coin-euro", "الثمن", "6 € · 22 €"], ["alert-triangle", "النصب", "truffe"]], gap=1.6),
   MAPF(MED_BS, "وعندنا فصل خاص على المغرب", "غادي نمشيو مع ثلاثة"),
   dict(k="map", at="غادي نمشيو مع ثلاثة", until="يوسف فبريشيا، عندو", box=BIGMAP, **IT_3),
   *PAIR(N_BS, "يوسف فبريشيا، عندو", "خديجة فتورينو، عندها", "worker", "عندي غير البيرميسو والباسبور", "gold"),
   *PAIR(N_TO, "خديجة فتورينو، عندها", "وحميد فبولونيا، عندو", "hijab", "البيرميسو فالتجديد", "blue"),
   *PAIR(N_BO, "وحميد فبولونيا، عندو", "كل واحد فيهم عندو مشكل", "elder", "ولدي هو اللي كيدخل", "red"),
   dict(k="icons", at="كل واحد فيهم عندو مشكل", until="ونقولها من الأول", box=ICB, cols=3, items=[
     ["id", "ما عندو والو", "red"], ["file-text", "الريسيفوطا", "gold"], ["phone", "التيليفون ديال الولد", "blue"]], gap=1.5),
   dict(k="warn", text="القواعد عامة · الأثمنة كتبدل · شوف الموقع الرسمي", at="ونقولها من الأول", until="سيفي هاد الفيديو", y=600),
   PPL("سيفي هاد الفيديو", None, ["woman", "worker"], [(0, "سيفي الفيديو", 1.0, "green"), (1, "صيفطو للي ديما كيسول", 3.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط", at=0.1, until="السبيد هو حساب"),
   dict(k="cards", at="السبيد هو حساب", until="أما الكارطا الإلكترونية", box=WIDE, cols=3,
        cards=[["user", "السمية", "username"], ["key", "الكود السري", "password"], ["phone", "الكود فالتيليفون", "OTP / app"]], gap=1.8),
   dict(k="vs", at="أما الكارطا الإلكترونية", until="دابا الشروط ديال السبيد", box=VSB,
        right=dict(title="السبيد", value="SPID", sub="شركات خاصة", icon="key", color="blue"),
        left=dict(title="الكارطا", value="CIE", sub="Comune · CieID", icon="id", color="green"), gap=3.0),
   dict(k="icons", at="دابا الشروط ديال السبيد", until="إذن البيرميسو ما كيكفيش", box=ICB, cols=4, items=[
     ["id", "ورقة إيطالية", "gold"], ["file-certificate", "الكود فيسكال", "blue"], ["mail", "الإيمايل", "green"], ["phone", "التيليفون", "red"]], gap=1.5),
   dict(k="vs", at="إذن البيرميسو ما كيكفيش", until="ملاحظة مهمة", box=VSB,
        right=dict(title="البيرميسو بوحدو", value="لا", sub="non basta", icon="x", color="red"),
        left=dict(title="الكارطا ديال الهوية", value="إيه", sub="documento italiano", icon="id", color="green"), gap=3.0),
   PPL("ملاحظة مهمة", "الشروط ديال الكارطا الإلكترونية", ["man", "office"], [(0, "عندي البيرمي الإيطالي", 1.0, "gold"), (1, "ورقة إيطالية · مزيان", 3.5, "green")]),
   *PAIR(N_BS, "الشروط ديال الكارطا الإلكترونية", "دابا المستويات", "office", "خاص الريزيدينسا", "blue"),
   dict(k="steps", at="دابا المستويات", until="مثال باش تفهم المستويات", box=MID, steps=[
     ["المستوى 1", "password"], ["المستوى 2", "OTP / app"], ["المستوى 3", "smart card"]], gap=3.5, check_after=999),
   dict(k="vs", at="مثال باش تفهم المستويات", until="والإيمايل والتيليفون؟", box=VSB,
        right=dict(title="البونوس · الإيبان", value="2", sub="livello 2", icon="building-bank", color="gold"),
        left=dict(title="معلومة عادية", value="1", sub="livello 1", icon="file-text", color="green"), gap=3.0),
   PPL("والإيمايل والتيليفون؟", "نرجعو للأمثلة", ["worker", "office"], [(0, "الرقم ديال المعلم؟", 1.0, "red"), (1, "لا · الرقم ديالك نتا", 3.5, "green")]),
   *PAIR(N_BS, "نرجعو للأمثلة", "خديجة فتورينو عندها", "worker", "الخطوة اللولة: الكوموني", "gold"),
   *PAIR(N_TO, "خديجة فتورينو عندها", "وحميد فبولونيا عندو السبيد", "hijab", "عندي الكارطا", "green"),
   *PAIR(N_BO, "وحميد فبولونيا عندو السبيد", "إذن الخلاصة ديال هاد الفصل", "elder", "الكود كيمشي للولد", "red"),
   dict(k="rows", at="إذن الخلاصة ديال هاد الفصل", until=None, y=250, gap=130, size=46, rows=[
     ("الريزيدينسا", "1", "إذن الخلاصة ديال هاد الفصل"), ("ورقة إيطالية", "2", "من بعد ورقة إيطالية"),
     ("السبيد", "3", "من بعد السبيد"), ("الإيمايل والتيليفون ديالك", "!", "والإيمايل والتيليفون ديالك")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الكارطا فالكوموني", src=S_CIE, items=[
   dict(k="chapter", num="03", title="الكارطا فالكوموني", at=0.1, until="كيفاش كتطلبها؟"),
   *PAIR(N_BS, "كيفاش كتطلبها؟", "شنو تجيب معاك؟", "office", "موعد · وتجي بنفسك", "blue"),
   dict(k="icons", at="شنو تجيب معاك؟", until="وإلى ما عندك حتى ورقة", box=ICB, cols=4, items=[
     ["camera", "تصويرة", "gold"], ["e-passport", "الباسبور", "blue"], ["file-certificate", "الكود فيسكال", "green"], ["file-text", "البيرميسو", "red"]], gap=1.5),
   dict(k="big", text="2", sub="شهود · غير إلى ما كاين حتى ورقة", at="وإلى ما عندك حتى ورقة", until="شحال كتخلص؟"),
   dict(k="bars", at="شحال كتخلص؟", until="فوقاش كتوصل؟", box=BARB, bars=[
     ["الدولة", 16.79, "16,79 €", "blue"], ["المجموع غالبا", 22.21, "≈ 22,21 €", "gold"]]),
   dict(k="calendar", at="فوقاش كتوصل؟", until="دابا نتعلمو نقراو", box=WIDE, day=6, month="أيام", sub="giorni lavorativi · per posta"),
   DOC(0, "دابا نتعلمو نقراو", "النقطة التانية: الكارطا"),
   DOC(2, "النقطة التانية: الكارطا", "النقطة التالتة: البين", done=[0, 1]),
   DOC(2, "النقطة التالتة: البين", "النقطة الرابعة: البوك", done=[0]),
   DOC(3, "النقطة الرابعة: البوك", "وبجوج، البين والبوك", done=[0, 2]),
   dict(k="warn", text="البين والبوك ما يتعطاوش · ما يتصيفطوش فالواتساب", at="وبجوج، البين والبوك", until="شحال كتبقى صالحة؟", y=600),
   dict(k="bars", at="شحال كتبقى صالحة؟", until="وحاجة مهمة للأجانب", box=BARB, bars=[
     ["تحت 3", 3, "3", "blue"], ["3-18", 5, "5", "green"], ["الكبار", 10, "10", "gold"]]),
   MAPF(MED_TO, "وحاجة مهمة للأجانب", "نرجعو ليوسف فبريشيا"),
   *PAIR(N_BS, "نرجعو ليوسف فبريشيا", "وخديجة فتورينو؟ الكارطا", "worker", "22 أورو · والريسيفوطا فالدوسي", "gold"),
   *PAIR(N_TO, "وخديجة فتورينو؟ الكارطا", "ونصيحة عملية قبل الموعد", "hijab", "غير نلقى الأكواد", "green"),
   dict(k="hub", at="ونصيحة عملية قبل الموعد", until="إذن الخلاصة: موعد", box=HUBB, center=["calendar", "الموعد"],
        items=[["camera", "صور الوراق", "gold"], ["file-text", "الأصل + النسخة", "blue"], ["coin-euro", "فين تخلص", "green"], ["clock", "الساعة", "red"]], gap=1.5),
   dict(k="rows", at="إذن الخلاصة: موعد", until=None, y=250, gap=120, size=44, rows=[
     ("موعد", "1", "إذن الخلاصة: موعد"), ("الوراق", "4", "الباسبور والبيرميسو والكود فيسكال وتصويرة"),
     ("الثمن", "≈ 22 €", "اتنين وعشرين أورو تقريبا"), ("الأكواد", "2 + 2", "والأكواد جوج نصاص")]),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الوراق المغربية والهوية الرقمية المغربية", src=S_MA, items=[
   dict(k="chapter", num="04", title="الوراق المغربية", at=0.1, until="أول حاجة: الباسبور المغربي"),
   dict(k="vs", at="أول حاجة: الباسبور المغربي", until="إذن قبل ما تمشي للكوموني", box=VSB,
        right=dict(title="للسبيد بوحدو", value="لا", sub="SPID", icon="x", color="red"),
        left=dict(title="للكارطا فالكوموني", value="إيه", sub="altro documento", icon="e-passport", color="green"), gap=3.0),
   MAPF(MED_BS, "إذن قبل ما تمشي للكوموني", "وانتبه: السمية ديالك"),
   dict(k="icons", at="وانتبه: السمية ديالك", until="دابا الجهة الأخرى", box=ICB, cols=3, items=[
     ["e-passport", "الباسبور", "gold"], ["file-text", "البيرميسو", "blue"], ["file-certificate", "الكود فيسكال", "green"]], gap=1.5),
   MAPF(MAROC_R, "دابا الجهة الأخرى", "كيفاش كيتفعل؟"),
   dict(k="steps", at="كيفاش كيتفعل؟", until="وفاش كيعاونك؟", box=MID, steps=[
     ["الشروط", "1"], ["الرقم ديال البطاقة", "2"], ["كلمة السر", "3"], ["البطاقة على التيليفون", "NFC"]], gap=2.5, check_after=999),
   dict(k="hub", at="وفاش كيعاونك؟", until="واش كيخدم من إيطاليا؟", box=HUBB, center=["id", "Mon e-ID"],
        items=[["scale", "السجل العدلي", "gold"], ["file-text", "الفيش", "blue"], ["license", "البيرمي المغربي", "green"]], gap=1.8),
   PPL("واش كيخدم من إيطاليا؟", "وإلى كانت البطاقة الوطنية", ["man", "office"], [(0, "كيخدم من إيطاليا؟", 1.0, "gold"), (1, "سول القنصلية قبل", 3.5, "blue")]),
   dict(k="vs", at="وإلى كانت البطاقة الوطنية", until="وإلى نسيتي الكود السري ديال البطاقة", box=VSB,
        right=dict(title="البطاقة القديمة", value="لا", sub="senza chip", icon="x", color="red"),
        left=dict(title="البطاقة الجديدة", value="إيه", sub="chip + PIN", icon="id", color="green"), gap=3.0),
   dict(k="steps", at="وإلى نسيتي الكود السري ديال البطاقة", until="ونصيحة: ما تخليش", box=MID, steps=[
     ["كود جديد", "app"], ["الوجه", "verifica"], ["البطاقة مرة أخرى", "NFC"]], gap=2.5, check_after=999),
   dict(k="vs", at="ونصيحة: ما تخليش", until="إذن عندك جوج ديال الهويات", box=VSB,
        right=dict(title="من بعد", value="2", sub="CNIE", icon="id", color="blue"),
        left=dict(title="اللول", value="1", sub="passaporto", icon="e-passport", color="green"), gap=2.5),
   dict(k="cards", at="إذن عندك جوج ديال الهويات", until="نرجعو للأمثلة", box=WIDE, cols=2,
        cards=[["key", "إيطاليا", "SPID · CIE"], ["id", "المغرب", "Mon e-ID · CNIE"]], gap=2.0),
   *PAIR(MAROC_K, "نرجعو للأمثلة", "حميد فبولونيا، الباسبور", "worker", "البطاقة نجددها فالقنصلية", "gold"),
   *PAIR(N_BO, "حميد فبولونيا، الباسبور", "إلى عجبك هاد الشرح", "elder", "الباسبور سالا", "red"),
   dict(k="cta", at="إلى عجبك هاد الشرح", until="إذن الخلاصة ديال المغرب", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
   dict(k="rows", at="إذن الخلاصة ديال المغرب", until=None, y=250, gap=130, size=44, rows=[
     ("الباسبور صالح", "1", "إذن الخلاصة ديال المغرب"), ("السمية بحال بحال", "2", "السمية بحال بحال"),
     ("الهوية المغربية", "CNIE", "والهوية الرقمية المغربية")]),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والثمن", src=S_STEP, items=[
   dict(k="chapter", num="05", title="الخطوات والثمن", at=0.1, until="الخطوة اللولة"),
   *PAIR(N_BS, "الخطوة اللولة", "الخطوة التانية", "office", "سجل فالأنغرافي", "blue"),
   dict(k="big", text="≈ 22 €", sub="الكارطا · 6 أيام ديال الخدمة", at="الخطوة التانية", until="الخطوة التالتة"),
   dict(k="steps", at="الخطوة التالتة", until="ومن هنا تقدر تدخل", box=MID, steps=[
     ["التطبيق", "CieID"], ["البين", "PIN"], ["الكارطا على التيليفون", "NFC"]], gap=2.5, check_after=999),
   dict(k="hub", at="ومن هنا تقدر تدخل", until="الخطوة الرابعة", box=HUBB, center=["id", "CIE"],
        items=[["building-bank", "الإينبس", "gold"], ["receipt-tax", "الضرائب", "blue"], ["home", "الكوموني", "green"], ["stethoscope", "الصحة", "red"]], gap=1.2),
   dict(k="bars", at="الخطوة الرابعة", until="الخطوة الخامسة", box=BARB, bars=[
     ["العام اللول", 0.2, "0 €", "green"], ["من العام التاني", 6, "6 € / anno", "gold"]]),
   dict(k="cards", at="الخطوة الخامسة", until="عند البوسطة، الطريقة", box=WIDE, cols=2,
        cards=[["building-store", "فالمكتب", "di persona"], ["camera", "بالفيديو", "webcam"],
               ["e-passport", "التطبيق", "CIE / passaporto"], ["id", "الكارطا + البين", "CIE + PIN"]], gap=1.5, focus=3, focus_at=6.0),
   dict(k="vs", at="عند البوسطة، الطريقة", until="الخطوة السادسة", box=VSB,
        right=dict(title="فالمكتب · بالباسبور", value="€", sub="a pagamento", icon="cash", color="red"),
        left=dict(title="الكارطا + البين", value="0 €", sub="online", icon="id", color="green"), gap=3.0),
   PPL("الخطوة السادسة", "الخطوة السابعة", ["worker", "office"], [(0, "نفس الكود فكلشي؟", 1.0, "red"), (1, "لا · كود قوي وجديد", 3.5, "green")]),
   dict(k="steps", at="كيفاش كيكون الدخول", until="دابا الثمن ديال السبيد", box=MID, steps=[
     ["ادخل بالسبيد", "1"], ["الشركة", "2"], ["السمية + الكود", "3"], ["الإشعار", "OK"]], gap=3.0, check_after=999),
   dict(k="icons", at="وكاينين ناس ما كيخلصوش", until="وإلى ما خلصتيش؟", box=ICB, cols=4, items=[
     ["user", "القاصرين", "green"], ["users", "75 عام وفوق", "green"], ["world", "ساكنين برا", "green"], ["briefcase", "المهني", "green"]], gap=1.2),
   dict(k="calendar", at="وإلى ما خلصتيش؟", until="نشوفو الأمثلة", box=WIDE, day=24, month="شهر", sub="SPID sospeso · poi nuovo SPID"),
   *PAIR(N_BS, "نشوفو الأمثلة", "خديجة دارت نفس الشي", "worker", "السبيد بالكارطا · بلا خلاص", "green"),
   *PAIR(N_TO, "خديجة دارت نفس الشي", "وحميد؟ عندو ستة وسبعين", "hijab", "فدقائق", "blue"),
   *PAIR(N_BO, "وحميد؟ عندو ستة وسبعين", "إذن الخلاصة: الريزيدينسا", "elder", "0 أورو للبوسطة", "green"),
   dict(k="rows", at="إذن الخلاصة: الريزيدينسا", until=None, y=250, gap=120, size=44, rows=[
     ("الريزيدينسا", "1", "إذن الخلاصة: الريزيدينسا"), ("الكارطا", "≈ 22 €", "الكارطا، التطبيق"),
     ("التطبيق", "0 €", "التطبيق، ومن بعد"), ("السبيد ديال البوسطة", "6 €", "ومن بعد السبيد إلى بغيتي")]),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة اللولة"),
   *PAIR(N_TO, "الحالة اللولة", "والسبيد ديال خديجة", "hijab", "الريسيفوطا + البيرميسو القديم", "gold"),
   dict(k="vs", at="والسبيد ديال خديجة", until="الحالة التانية", box=VSB,
        right=dict(title="تجديد الكارطا", value="!", sub="titolo di soggiorno", icon="file-text", color="gold"),
        left=dict(title="السبيد", value="OK", sub="fatto con CIE", icon="key", color="green"), gap=3.0),
   PPL("الحالة التانية", "الحالة التالتة", ["man", "office"], [(0, "ساكن بلا ما نسجل", 1.0, "red"), (1, "سجل الريزيدينسا", 3.5, "green")]),
   dict(k="map", at="الحالة التالتة", until="الحالة الرابعة", box=BIGMAP, view="north", pins=["Brescia", "Bergamo"], labels=False),
   dict(k="steps", at="الحالة الرابعة", until="الحالة الخامسة", box=MID, steps=[
     ["دخل للحساب", "1"], ["بدل الرقم", "2"], ["عاد بدل الشريحة", "3"]], gap=2.5, check_after=999),
   *PAIR(N_BO, "الحالة الخامسة", "الحالة السادسة", "elder", "الحساب بسميتي · الكود عندي", "green"),
   dict(k="icons", at="الحالة السادسة", until="الحالة السابعة", box=ICB, cols=3, items=[
     ["id", "الكارطا: 5 سنين", "green"], ["key", "السبيد: حسب الشركة", "gold"], ["users", "الواليد", "blue"]], gap=1.5),
   MAPF(MED_BS, "الحالة السابعة", "الحالة التامنة"),
   dict(k="calendar", at="الحالة التامنة", until="الحالة التاسعة", box=WIDE, day=31, month=1, sub="2027 · carta cartacea"),
   dict(k="steps", at="الحالة التاسعة", until="الحالة العاشرة", box=MID, steps=[
     ["شركة جديدة", "1"], ["نفس الطريقة", "2"], ["سد القديم", "3"]], gap=2.5, check_after=999),
   dict(k="vs", at="الحالة العاشرة", until="الحالة الحادية عشر", box=VSB,
        right=dict(title="ولا", value="SPID", sub="", icon="key", color="blue"),
        left=dict(title="قارئ + حاسوب", value="CIE", sub="lettore", icon="id", color="green"), gap=2.5),
   PPL("الحالة الحادية عشر", "وحالة أخيرة كتعاود", ["worker", "office"], [(0, "الكاف بغا يعاوني", 1.0, "gold"), (1, "تفويض رسمي · ماشي الكود", 3.5, "green")]),
   dict(k="cards", at="وحالة أخيرة كتعاود", until="إذن الخلاصة: الريسيفوطا", box=WIDE, cols=2,
        cards=[["user", "الراجل", "e-mail + numero"], ["user", "المرا", "e-mail + numero"]], gap=2.0),
   dict(k="rows", at="إذن الخلاصة: الريسيفوطا", until=None, y=250, gap=120, size=44, rows=[
     ("الريسيفوطا", "?", "إذن الخلاصة: الريسيفوطا"), ("الريزيدينسا", "1", "الريزيدينسا قبل كلشي"),
     ("الرقم خدام", "!", "الرقم ديالك ما تخليهش يموت"), ("الواليدين", "بسميتهم", "والحساب ديال الواليدين")]),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء والنصب", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء والنصب", at=0.1, until="الخطأ اللول"),
   PPL("الخطأ اللول", "الخطأ التاني", ["man", "worker"], [(0, "عطيني السبيد ديالك", 1.0, "red"), (1, "لا · هو التوقيع ديالي", 3.5, "green")]),
   dict(k="warn", text="حتى واحد رسمي ما كيطلب الكود ديال الميساج", at="الخطأ التاني", until="الخطأ التالت", y=600),
   dict(k="vs", at="الخطأ التالت", until="الخطأ الرابع", box=VSB,
        right=dict(title="الرابط فالميساج", value="لا", sub="phishing", icon="x", color="red"),
        left=dict(title="الموقع الرسمي", value="إيه", sub="app / sito", icon="check", color="green"), gap=2.5),
   dict(k="icons", at="الخطأ الرابع", until="الخطأ الخامس", box=ICB, cols=2, items=[
     ["mail", "إيمايل ديال حد آخر", "red"], ["phone", "رقم ديال حد آخر", "red"]], gap=1.2),
   dict(k="big", text="0 €", sub="ما تخلص لحتى سمسار", at="الخطأ الخامس", until="الخطأ السادس"),
   DOC(0, "الخطأ السادس", "الخطأ السابع"),
   dict(k="calendar", at="الخطأ السابع", until="الخطأ التامن", box=WIDE, day=30, month="يوم", sub="e-mail di promemoria prima"),
   dict(k="steps", at="الخطأ التامن", until="الخطأ التاسع", box=MID, steps=[
     ["الرقم فالحساب", "1"], ["عاد التيليفون", "2"]], gap=2.5, check_after=999),
   MAPF(MAROC_R, "الخطأ التاسع", "الخطأ العاشر"),
   dict(k="calendar", at="الخطأ العاشر", until="الخطأ الحادي عشر", box=WIDE, day=1, month=1, sub="ISEE · non aspettare"),
   dict(k="warn", text="ما تصورش الكارطا مع البين", at="الخطأ الحادي عشر", until="الخطأ الثاني عشر", y=600),
   PPL("الخطأ الثاني عشر", "دابا، شنو دير", ["hijab", "office"], [(0, "جاني إشعار وما طلبتوش", 1.0, "red"), (1, "رفض · بدل الكود", 3.5, "green")]),
   dict(k="hub", at="دابا، شنو دير", until="إلى ضاعت ولا تسرقات", box=HUBB, center=["key", "الحل"],
        items=[["key", "نسيتي الكود", "gold"], ["id", "البين تبلوكا", "blue"], ["mail", "صفحة الاسترجاع", "green"]], gap=1.8),
   *PAIR(N_BS, "إلى ضاعت ولا تسرقات", "إلى شكيتي بلي شي واحد", "office", "سول الكوموني", "blue"),
   dict(k="steps", at="إلى شكيتي بلي شي واحد", until="نشوفو مثال", box=MID, steps=[
     ["بدل الكود", "1"], ["الشركة", "2"], ["الإيبان فالإينبس", "3"], ["الباترونا · البوليس", "4"]], gap=2.5, check_after=999),
   *PAIR(N_BS, "نشوفو مثال", "إذن الخلاصة: الحساب", "worker", "ما دخلتش للرابط", "green"),
   dict(k="rows", at="إذن الخلاصة: الحساب", until=None, y=250, gap=120, size=44, rows=[
     ("الحساب ليك", "1", "إذن الخلاصة: الحساب"), ("الكود ما كيتعطاش", "2", "الكود ما كيتعطاش"),
     ("الروابط لا", "3", "الروابط فالميساجات لا"), ("تحرك بسرعة", "4", "تحرك بسرعة")]),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول:"),
   QA("السؤال اللول:", "السؤال التاني:", "worker", "البيرميسو والباسبور؟", "ابدا بالكارطا", "gold"),
   QA("السؤال التاني:", "السؤال التالت:", "man", "البيرمي الإيطالي؟", "إيه · ورقة إيطالية", "blue"),
   QA("السؤال التالت:", "السؤال الرابع:", "hijab", "شحال الكارطا؟", "تقريبا 22 أورو", "gold"),
   QA("السؤال الرابع:", "السؤال الخامس:", "woman", "السبيد ديال البوسطة؟", "العام اللول مجاني", "blue"),
   *PAIR(N_BO, "السؤال الخامس:", "السؤال السادس:", "elder", "75 عام وفوق: ما كيخلصش", "green"),
   QA("السؤال السادس:", "السؤال السابع:", "man", "ما خلصتش؟", "كيتوقف · ماشي كيتمسح", "gold"),
   QA("السؤال السابع:", "السؤال التامن:", "worker", "الإينبس بلا سبيد؟", "إيه · بالكارطا", "green"),
   *PAIR(N_TO, "السؤال التامن:", "السؤال التاسع:", "hijab", "سول الكوموني قبل", "blue"),
   *PAIR(MED_TO, "السؤال التاسع:", "السؤال العاشر:", "man", "للمغرب: الباسبور", "red"),
   QA("السؤال العاشر:", "السؤال الحادي عشر:", "student", "ضاع البين؟", "الريسيفوطا · الكوموني", "gold"),
   QA("السؤال الحادي عشر:", "السؤال الثاني عشر:", "worker", "صاحبي بغا السبيد؟", "لا · الكاف بالتفويض", "red"),
   QA("السؤال الثاني عشر:", "السؤال التالت عشر:", "woman", "ميساج فيه رابط؟", "ما تدخلش", "red"),
   QA("السؤال التالت عشر:", "السؤال الرابع عشر:", "man", "الرقم المغربي؟", "ديالك وخدام", "blue"),
   *PAIR(MAROC_R, "السؤال الرابع عشر:", "السؤال الخامس عشر:", "office", "للخدمات المغربية برك", "gold"),
   QA("السؤال الخامس عشر:", "السؤال السادس عشر:", "girl", "الولد 16 عام؟", "إيه · الكارطا", "green"),
   QA("السؤال السادس عشر:", "السؤال السابع عشر:", "man", "السمية مختلفة؟", "صلح قبل", "gold"),
   QA("السؤال السابع عشر:", "السؤال التامن عشر:", "hijab", "شحال كتبقى؟", "10 سنين للكبار", "green"),
   QA("السؤال التامن عشر:", "السؤال التاسع عشر:", "worker", "جوج شركات؟", "حساب واحد أسهل", "blue"),
   QA("السؤال التاسع عشر:", "السؤال العشرين:", "woman", "الكاف بغا السبيد؟", "لا · التفويض", "red"),
   QA("السؤال العشرين:", "السؤال الواحد وعشرين:", "man", "الكارطا سالات؟", "جددها · 6 شهور قبل", "gold"),
   *PAIR(MED_BO, "السؤال الواحد وعشرين:", "وإلى عندك سؤال آخر", "elder", "سول الإينبس ولا القنصلية", "blue"),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك فالكومونتير", sub="ونجاوبوك فالفيديو الجاي"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: الريزيدينسا"),
   dict(k="rows", at="واحد: الريزيدينسا", until="ستة: السبيد", y=210, gap=110, size=42, rows=[
     ("الريزيدينسا", "1", "واحد: الريزيدينسا"),
     ("الباسبور صالح", "2", "جوج: الباسبور"),
     ("موعد الكوموني", "≈ 22 €", "تلاتة: موعد"),
     ("الريسيفوطا", "PIN", "ربعة: الريسيفوطا"),
     ("التطبيق", "CieID", "خمسة: التطبيق"),
   ]),
   dict(k="rows", at="ستة: السبيد", until="ونرجعو للتلاتة ديالنا", y=210, gap=110, size=42, rows=[
     ("السبيد", "6 €", "ستة: السبيد"),
     ("الإيمايل والتيليفون", "7", "سبعة: الإيمايل"),
     ("الكود ما كيتعطاش", "8", "تمنية: الكود"),
     ("المغرب", "CNIE", "تسعة: للمغرب"),
   ]),
   dict(k="map", at="ونرجعو للتلاتة ديالنا", until="ونعاودو الأرقام المهمة", box=BIGMAP, **IT_3),
   dict(k="cards", at="ونعاودو الأرقام المهمة", until="والتاريخ اللي خاصك تتفكر", box=WIDE, cols=3,
        cards=[["id", "≈ 22 €", "CIE"], ["key", "6 €", "SPID Poste"], ["users", "75", "esenti"],
               ["calendar", "24", "mesi"], ["id", "10", "anni CIE"]], gap=1.5),
   dict(k="calendar", at="والتاريخ اللي خاصك تتفكر", until="وكل واحد فيهم كان عندو", box=WIDE, day=31, month=1, sub="2027 · carta cartacea"),
   dict(k="hub", at="وكل واحد فيهم كان عندو", until="وإلى كنتي مازال ما عندك", box=HUBB, center=["check", "الوصفة"],
        items=[["home", "الريزيدينسا", "gold"], ["id", "الكارطا", "blue"], ["key", "الأكواد", "green"], ["user", "الحساب ليك", "red"]], gap=1.5),
   MAPF(MED_BS, "وإلى كنتي مازال ما عندك", "وتفكر: الأثمنة"),
   dict(k="warn", text="الأثمنة كتبدل · شوف الموقع الرسمي", at="وتفكر: الأثمنة", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="وقول لينا", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("وقول لينا", "وصيفط هاد الفيديو", ["man", "hijab"], [(0, "عندي السبيد", 1.5, "gold"), (1, "وأنا بالكارطا", 3.5, "blue")]),
   dict(k="map", at="وصيفط هاد الفيديو", until="محتوى إخباري", box=BIGMAP, **MED_TO),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية", at="محتوى إخباري", until=None, y=600),
 ]),
]

THUMB = dict(
  title=[("السبيد للمغاربة فإيطاليا", GOLD), "بلا كارطا إيطالية ما كاينش", "الكوموني، البوسطة والمغرب"],
  num="6 €", numsub="فالعام · من العام التاني",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
