import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-09-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-09-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-09-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
# Finali troncati dal TTS -> audio tagliato e testo allineato; D e H completati con il job r2 (D2 = CTA a metà, H2 = chiusura Q&A)
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
_cut("A", " يلاه نبداو.")
_cut("B", "، مثلا بالتحويلات ديال الفلوس.", ".")
_cut("E", " الصافي كيكون أقل، على حساب الدخل ديالك والضريبة، وكتشوفو فالورقة ديال البانسيون اللي قريناها فالفصل التالت.")
_cut("G", " هادشي اللي كيحميك إلى وقع شي مشكل من بعد سنين.")
_cut("H", "، إذن خود هاد الأجوبة كبداية، وكمل مع الباترونا.", ".")
_cut("I", " الله يرحم موتانا، وتهلاو فراسكم.")

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · INPS scheda pensione ai superstiti · LeggiOggi 2026 · QuiFinanza 2026"
S_REQ = "INPS scheda pensione ai superstiti · LeggiOggi 5/2/2026 · Enac Informa 2026 · PMI.it"
S_IT = "INPS scheda pensione ai superstiti · Enac Informa 2026 · campagna RED (registro 15/11)"
S_MA = "HCCH (Marocco Apostille 2016) · INPS msg 3863/2025 (pagamento estero) · Poste (SPID estero)"
S_PASSI = "INPS (Contact Center, domanda) · LeggiOggi · QuiFinanza · Enac Informa · calcoli nostri"
S_CASI = "LeggiOggi · QuiFinanza · Enac Informa (soglie 2026, C. cost. 162/2022) · INPS msg 3863/2025 · calcoli nostri"
S_ERR = "INPS scheda superstiti · INPS msg 3801/2026 (SEND) · INPS msg 3863/2025 (Citibank)"
S_QA = "Fonti dei capitoli 02-07 · INPS · LeggiOggi · QuiFinanza · Enac Informa"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_MB = dict(view="med", hl=["ITA", "MAR"], route=["Meknes", "Brescia", "plane"], pins=["Meknes", "Brescia"], labels=False)
MED_OP = dict(view="med", hl=["ITA", "MAR"], route=["Oujda", "Padova", "plane"], pins=["Oujda", "Padova"], labels=False)
MED_CM = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Milano", "plane"], pins=["Casablanca", "Milano"], labels=False)
MED_OG = dict(view="med", hl=["ITA", "MAR"], route=["Oujda", "Genova", "plane"], pins=["Oujda", "Genova"], labels=False)
MAROC = dict(view="maroc", hl=["MAR"], pins=["Meknes"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_PD = dict(view="north", pins=["Padova"], labels=False)
N_3 = dict(view="north", pins=["Torino", "Bologna", "Milano"], labels=False)
IT_4 = dict(view="italy", pins=["Torino", "Bologna", "Napoli"], labels=False)

CED_ROWS = ["DECORRENZA", "IMPORTO LORDO", "TRATTENUTE IRPEF", "IMPORTO NETTO", "TREDICESIMA"]
CED_TAGS = ["05 · DECORRENZA", "04 · LORDO", "03 · IRPEF", "02 · NETTO", "01 · DICEMBRE"]
def CED(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="CEDOLINO PENSIONE · SUPERSTITI", rows=CED_ROWS,
                focus=focus, tag=CED_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · شكون ياخد البانسيون من بعد", src=S_HOME, items=[
   dict(k="head", text="البانسيون من بعد الوفاة", at=0.2, until="إلى ما زال ما مشترك", sub="Pensione ai superstiti · reversibilità"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الموضوع", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   PPL("علاش هاد الموضوع", "فهاد الفيديو غادي", ["hijab", "elder"], [(0, "عندي شي حق؟", 1.0, "blue"), (1, "خدمت 30 عام هنا", 5.0, "gold")]),
   dict(k="hub", at="فهاد الفيديو غادي", until="وأول حاجة خاصنا", box=HUBB, center=["building-bank", "الإينبس"],
        items=[["users", "شكون", "green"], ["percentage", "شحال", "gold"], ["file-text", "الوراق", "red"], ["world", "المغرب", "blue"]], gap=1.5),
   dict(k="vs", at="وأول حاجة خاصنا", until="باش يكون الشرح", box=VSB,
        right=dict(title="كان متقاعد", value="reversibilità", sub="الريفيرسيبيليتا", icon="wallet", color="green"),
        left=dict(title="كان باقي خدام", value="indiretta", sub="غير المباشرة", icon="briefcase", color="gold"), gap=6.0),
   dict(k="map", at="باش يكون الشرح", until="الحالة الأولى: فاطمة", box=BIGMAP, **N_3),
   *PAIR(N_TO, "الحالة الأولى: فاطمة", "الحالة التانية: خديجة", "woman", "فاطمة · طورينو", "green"),
   *PAIR(N_BO, "الحالة التانية: خديجة", "الحالة التالتة: الزهرة", "hijab", "خديجة · جوج ولاد", "blue"),
   *PAIR(MED_MB, "الحالة التالتة: الزهرة", "الحالة الرابعة: نادية", "elder", "الزهرة · مكناس", "gold"),
   *PAIR(N_MI, "الحالة الرابعة: نادية", "الطريق بالمختصر", "woman", "نادية · ميلانو", "red"),
   dict(k="steps", at="الطريق بالمختصر", until="وشي حاجة مهمة من الأول", box=MID, steps=[
     ["عرف الحق", "1"], ["جمع الوراق", "2"], ["الطلب", "3"], ["الحصة", "4"], ["الخلاص", "5"]], gap=2.5, check_after=999),
   dict(k="warn", text="ماشي صدقة · فلوس خلصها المرحوم", at="وشي حاجة مهمة من الأول", until="وقبل ما نبداو", y=600),
   dict(k="cards", at="وقبل ما نبداو", until="التالتة: سيفي", box=WIDE, cols=2,
        cards=[["alert-triangle", "محتوى إخباري", "non consulenza"], ["calendar", "أرقام 2026", "cambiano ogni anno"]], gap=3.0),
   PPL("التالتة: سيفي", None, ["girl", "hijab"], [(0, "سيفي الفيديو", 0.8, "green"), (1, "صيفطو للعائلة", 3.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · شكون عندو الحق", src=S_REQ, items=[
   dict(k="chapter", num="02", title="شكون عندو الحق", at=0.1, until="الشرط الأول على المرحوم"),
   dict(k="cards", at="الشرط الأول على المرحوم", until="نطبقو على عبد القادر", box=WIDE, cols=2,
        cards=[["clock", "15 عام", "contributi"], ["calendar", "5 سنين", "3 negli ultimi 5"]], gap=6.0),
   *PAIR(N_BO, "نطبقو على عبد القادر", "وخلينا ناخدو مثال آخر", "worker", "عبد القادر · 20 عام", "green"),
   dict(k="bars", at="وخلينا ناخدو مثال آخر", until="دابا الشرط التاني", box=BARB,
        bars=[["عبد القادر", 20, "20", "green"], ["الشرط", 15, "15", "gold"], ["يوسف", 4, "4", "red"]]),
   dict(k="hub", at="دابا الشرط التاني", until="اللول هو الزوج", box=HUBB, center=["users", "العائلة"],
        items=[["heart", "الزوجة", "green"], ["user", "الولاد", "blue"], ["user", "الواليدين", "gold"], ["users", "الخوت", "red"]], gap=1.0),
   PPL("اللول هو الزوج", "والمطلقة؟", ["hijab", "office"], [(0, "شي شرط؟", 1.0, "blue"), (1, "الحق ديما", 4.0, "green")]),
   dict(k="icons", at="والمطلقة؟", until="والصاحبة اللي كانت", box=ICB, cols=3,
        items=[["scale", "النفقة بحكم", "gold"], ["x", "بلا زواج جديد", "red"], ["clock", "الكوتيزاسيوني قبل", "blue"]], gap=3.0),
   dict(k="vs", at="والصاحبة اللي كانت", until="التاني هما الولاد", box=VSB,
        right=dict(title="مزوجين", value="إيه", sub="matrimonio · unione civile", icon="heart", color="green"),
        left=dict(title="بلا زواج", value="لا", sub="convivenza", icon="x", color="red"), gap=3.0),
   dict(k="cards", at="التاني هما الولاد", until="التالت هما الواليدين", box=WIDE, cols=3,
        cards=[["user", "تحت 18", "minori"], ["school", "21 · 26", "studenti a carico"], ["heart", "العجز", "inabili"]], gap=3.5),
   PPL("التالت هما الواليدين", "والرابع هما الخوت", ["elder", "man"], [(0, "فوق 65 عام", 1.0, "gold"), (1, "بلا بانسيون", 4.0, "blue")]),
   dict(k="icons", at="والرابع هما الخوت", until="شنو معنى على حسابو", box=ICB, cols=3,
        items=[["user", "ما مزوجينش", "blue"], ["heart", "العجز", "red"], ["wallet", "على حسابو", "gold"]], gap=2.0),
   dict(k="text", text="على حسابو = كيصرف عليهم ولا ساكنين معاه", at="شنو معنى على حسابو", until="ونطبقو على الحالات"),
   dict(k="rows", at="ونطبقو على الحالات", until="ومثال على الواليدين", y=230, gap=110, size=42, rows=[
     ("فاطمة", "60%", "فاطمة: زوجة"),
     ("خديجة + 2", "100%", "خديجة: زوجة"),
     ("الزهرة", "60%", "الزهرة فمكناس"),
     ("نادية", "60%", "نادية: زوجة"),
   ]),
   *PAIR(MED_OP, "ومثال على الواليدين", None, "man", "عمر · بادوفا", "blue"),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق فإيطاليا والورقة", src=S_IT, items=[
   dict(k="chapter", num="03", title="الوراق فإيطاليا", at=0.1, until="قبل اللائحة، نصيحة"),
   dict(k="icons", at="قبل اللائحة، نصيحة", until="الورقة الأولى: شهادة", box=ICB, cols=3,
        items=[["clipboard-check", "ملف واحد", "blue"], ["camera", "صور كلشي", "gold"], ["file-text", "نسخة", "green"]], gap=2.0),
   *PAIR(N_TO, "الورقة الأولى: شهادة", "الورقة التانية: الكود", "clerk", "شهادة الوفاة", "gold"),
   dict(k="cards", at="الورقة التانية: الكود", until="الورقة الرابعة: الإيبان", box=WIDE, cols=3,
        cards=[["id", "الكود فيسكال", "del defunto"], ["id", "الكارطا", "richiedente"], ["file-certificate", "البيرميسو", "se in Italia"]], gap=3.0),
   dict(k="vs", at="الورقة الرابعة: الإيبان", until="الورقة الخامسة: للولاد", box=VSB,
        right=dict(title="باسمك", value="IBAN", sub="ولا مشترك", icon="credit-card", color="green"),
        left=dict(title="ديال المرحوم", value="لا", sub="كيتبلوكا", icon="x", color="red"), gap=4.0),
   PPL("الورقة الخامسة: للولاد", "وإلى كانو بزاف", ["student", "office"], [(0, "شهادة الجامعة", 1.0, "blue"), (1, "حتى 26 عام", 4.0, "green")]),
   dict(k="text", text="العائلة كاملة · نفس الملف", at="وإلى كانو بزاف", until="الورقة السادسة"),
   dict(k="icons", at="الورقة السادسة", until="وكاينة حاجة سابعة", box=ICB, cols=2,
        items=[["report-money", "التحويلات", "gold"], ["home", "السكنى معاه", "blue"]], gap=2.0),
   dict(k="hub", at="وكاينة حاجة سابعة", until="دابا، باش تعرف", box=HUBB, center=["report-money", "الدخل ديالك"],
        items=[["briefcase", "الخلصة", "blue"], ["wallet", "بانسيون", "gold"], ["file-text", "التصريح", "green"], ["building-bank", "الإينبس", "red"]], gap=1.5),
   dict(k="head", text="كيفاش تقرا الورقة", at="دابا، باش تعرف", until="الخانة الأولى", sub="Cedolino della pensione"),
   CED(0, "الخانة الأولى", "الخانة التانية"),
   CED(1, "الخانة التانية", "الخانة التالتة"),
   CED(2, "الخانة التالتة", "الخانة الرابعة"),
   CED(3, "الخانة الرابعة", "الخانة الخامسة"),
   CED(4, "الخانة الخامسة", "وعلاش كنقولو"),
   PPL("وعلاش كنقولو", "وفين كتلقاها", ["woman", "office"], [(0, "المبلغ ناقص؟", 1.0, "red"), (1, "نشوفو الحساب", 4.0, "green")]),
   dict(k="cards", at="وفين كتلقاها", until="وفاطمة فـطورينو، شنو", box=WIDE, cols=3,
        cards=[["world", "الموقع", "SPID · CIE"], ["phone", "التطبيق", "INPS Mobile"], ["users", "الباترونا", "stampa"]], gap=2.0),
   *PAIR(N_TO, "وفاطمة فـطورينو، شنو", None, "woman", "الملف واجد", "green"),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الوراق ديال المغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="الوراق ديال المغرب", at=0.1, until="القاعدة الأولى"),
   *PAIR(MAROC, "القاعدة الأولى", "المغرب دخل فاتفاقية", "office", "أبوستيل + ترجمة", "gold"),
   dict(k="big", text="2016", sub="المغرب فاتفاقية الأبوستيل", at="المغرب دخل فاتفاقية", until="الورقة الأولى من المغرب"),
   dict(k="map", at="الورقة الأولى من المغرب", until="الورقة التانية: عقد", box=BIGMAP, **MAROC),
   dict(k="vs", at="الورقة التانية: عقد", until="الورقة التالتة: عقود", box=VSB,
        right=dict(title="مسجل فالكوموني", value="أسهل", sub="trascritto", icon="building-bank", color="green"),
        left=dict(title="غير عند العدول", value="أبوستيل", sub="+ traduzione", icon="file-text", color="gold"), gap=5.0),
   dict(k="cards", at="الورقة التالتة: عقود", until="ونصيحة: قبل ما تخلص", box=WIDE, cols=3,
        cards=[["file-text", "الوفاة", "atto di morte"], ["heart", "الزواج", "atto di matrimonio"], ["file-certificate", "الازدياد", "atti di nascita"]], gap=2.5),
   PPL("ونصيحة: قبل ما تخلص", "دابا الحالة ديال الزهرة", ["man", "office"], [(0, "نترجم كلشي؟", 1.0, "blue"), (1, "سول قبل", 4.0, "gold")]),
   *PAIR(MED_MB, "دابا الحالة ديال الزهرة", "كيفاش تدير الطلب من المغرب", "elder", "نقدر نطلب؟", "blue"),
   dict(k="vs", at="كيفاش تدير الطلب من المغرب", until="والولد ديال الزهرة", box=VSB,
        right=dict(title="أونلاين", value="SPID", sub="برا إيطاليا: بلاش", icon="world", color="blue"),
        left=dict(title="العائلة فإيطاليا", value="الباترونا", sub="كننصحو بيها", icon="users", color="green"), gap=5.0),
   *PAIR(N_BS, "والولد ديال الزهرة", "وحاجة أخرى: البانسيون", "man", "إبراهيم · بريشيا", "green"),
   dict(k="hub", at="وحاجة أخرى: البانسيون", until="إلى عجبك هاد الشرح", box=HUBB, center=["building-bank", "الإينبس"],
        items=[["world", "البنكا العالمية", "blue"], ["file-certificate", "ورقة الحياة", "gold"], ["wallet", "الخلاص", "green"], ["users", "الباترونا", "red"]], gap=1.5),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والفلوس", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والفلوس", at=0.1, until="الخطوة الأولى"),
   dict(k="cards", at="الخطوة الأولى", until="الخطوة التانية", box=WIDE, cols=3,
        cards=[["world", "أونلاين", "SPID · CIE · CNS"], ["phone", "803 164", "06 164 164"], ["users", "الباترونا", "consigliato"]], gap=4.0),
   dict(k="steps", at="الخطوة التانية", until="الخطوة الرابعة", box=MID, steps=[
     ["الإينبس كيشوف الوراق", "2"], ["الحساب والجواب", "3"]], gap=5.0, check_after=999),
   dict(k="calendar", at="الخطوة الرابعة", until="ونصيحة: من بعد", box=WIDE, day=1, month=4, sub="الوفاة فمارس · البانسيون من أبريل"),
   PPL("ونصيحة: من بعد", "دابا الفلوس. القاعدة", ["hijab", "office"], [(0, "الرقم ديال الطلب", 1.0, "blue")]),
   dict(k="rows", at="دابا الفلوس. القاعدة", until="وإلى ما كانتش الزوجة", y=230, gap=120, size=44, rows=[
     ("الزوجة بوحدها", "60%", "الزوجة بوحدها"),
     ("الزوجة + ولد", "80%", "الزوجة مع ولد"),
     ("الزوجة + 2 ولاد", "100%", "الزوجة مع جوج"),
   ]),
   dict(k="rows", at="وإلى ما كانتش الزوجة", until="نحسبو على الحالات", y=230, gap=110, size=42, rows=[
     ("ولد واحد", "70%", "ولد واحد سبعين"),
     ("جوج ولاد", "80%", "جوج ولاد تمانين"),
     ("تلاتة ولا كثر", "100%", "تلاتة ولا كثر"),
     ("الواليدين · الخوت", "15%", "والواليدين ولا الخوت"),
   ]),
   *PAIR(N_TO, "نحسبو على الحالات", "خديجة فـبولونيا: عبد", "woman", "840 أورو فالشهر", "green"),
   dict(k="bars", at="وفالعام، مع الشهر", until="خديجة فـبولونيا: عبد", box=BARB,
        bars=[["محمد", 1400, "1.400 €", "gold"], ["فاطمة 60%", 840, "840 €", "green"]]),
   *PAIR(N_BO, "خديجة فـبولونيا: عبد", "وملي الولاد يكبرو", "hijab", "مثال: 1.100 أورو", "blue"),
   dict(k="steps", at="وملي الولاد يكبرو", until="الزهرة فمكناس: حسن", box=MID, steps=[
     ["مع جوج ولاد", "100%"], ["مع ولد", "80%"], ["بوحدها", "60%"]], gap=2.5, check_after=999),
   *PAIR(MED_MB, "الزهرة فمكناس: حسن", "وشحال كتطول", "elder", "540 أورو فالشهر", "gold"),
   dict(k="warn", text="الملف الكامل كيمشي أسرع", at="وشحال كتطول", until="وشحال كيكلف", y=600),
   dict(k="icons", at="وشحال كيكلف", until="وملاحظة أخيرة", box=ICB, cols=2,
        items=[["file-text", "الترجمة", "gold"], ["file-certificate", "الأبوستيل", "blue"]], gap=2.0),
   dict(k="vs", at="وملاحظة أخيرة", until=None, box=VSB,
        right=dict(title="هاد الأرقام", value="الخام", sub="lordo · قبل الضريبة", icon="coin-euro", color="gold"),
        left=dict(title="فالحساب", value="الصافي", sub="netto · أقل", icon="wallet", color="green"), gap=2.0),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الدخل والحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الدخل والحالات الخاصة", at=0.1, until="الحالة الأولى: الدخل"),
   PPL("الحالة الأولى: الدخل", "اللي هاد العام هو", ["woman", "office"], [(0, "كنخدم، شنو كيوقع؟", 1.0, "blue"), (1, "كيتحسب الدخل", 4.0, "gold")]),
   dict(k="big", text="611,85 €", sub="الحد الأدنى · فالشهر 2026", at="اللي هاد العام هو", until="القاعدة هي هادي"),
   dict(k="rows", at="القاعدة هي هادي", until="نطبقو على نادية", y=210, gap=120, size=42, rows=[
     ("الدخل حتى", "23.862 € · 0%", "تحت تلاتة وعشرين"),
     ("الدخل حتى", "31.816 € · -25%", "إلى كان بين تلاتة"),
     ("الدخل حتى", "39.770 € · -40%", "بين ربعة وخمسة"),
     ("الدخل فوق", "39.770 € · -50%", "وفوق خمسة ديال"),
   ]),
   *PAIR(N_MI, "نطبقو على نادية", "إذن كتنقص خمسة", "woman", "30.000 أورو فالعام", "red"),
   dict(k="bars", at="إذن كتنقص خمسة", until="وكاين حد للنقصان", box=BARB,
        bars=[["بلا نقصان", 900, "900 €", "gold"], ["نادية", 675, "675 €", "green"]]),
   dict(k="vs", at="وكاين حد للنقصان", until="وهنا جات أهم نقطة", box=VSB,
        right=dict(title="النقصان فالعام", value="≈ 2.925 €", sub="", icon="trending-down", color="red"),
        left=dict(title="فوق الحد", value="≈ 6.138 €", sub="C. cost. 162/2022", icon="scale", color="green"), gap=4.0),
   *PAIR(N_BO, "وهنا جات أهم نقطة", "الحالة التانية: الزواج", "hijab", "بلا نقصان", "green"),
   dict(k="cards", at="الحالة التانية: الزواج", until="الحالة التالتة: الساكنين", box=WIDE, cols=2,
        cards=[["heart", "زواج جديد", "stop"], ["coin-euro", "جوج سنين", "una tantum"]], gap=3.0),
   *PAIR(MED_MB, "الحالة التالتة: الساكنين", "ومن وقت لوقت", "elder", "الخلاص للمغرب", "gold"),
   dict(k="steps", at="ومن وقت لوقت", until="وإلى ما رجعتيهاش", box=MID, steps=[
     ["كتوصل الورقة", "1"], ["التوقيع قدام شاهد", "2"], ["القنصلية ولا السلطة", "3"], ["رجعها فالأجل", "4"]], gap=3.0, check_after=999),
   dict(k="steps", at="وإلى ما رجعتيهاش", until="الحالة الرابعة: الولاد", box=MID, steps=[
     ["الخلاص كاش", "1"], ["الخلاص كيتوقف", "2"], ["البنكا ولا الباترونا", "3"]], gap=3.5, check_after=999, bad=True),
   PPL("الحالة الرابعة: الولاد", None, ["student", "hijab"], [(0, "بديت الجامعة", 1.0, "blue"), (1, "دفع الشهادة", 4.0, "green")]),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وإلى ما مشاتش", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء وإلى ما مشاتش", at=0.1, until="الخطأ الأول"),
   PPL("الخطأ الأول", "الخطأ التاني", ["elder", "hijab"], [(0, "كنتسنى الإينبس", 1.0, "red"), (1, "خاص الطلب", 4.0, "green")]),
   dict(k="steps", at="الخطأ التاني", until="الخطأ الرابع", box=MID, steps=[
     ["إيبان المرحوم", "2"], ["بلا أبوستيل", "3"]], gap=5.0, check_after=999, bad=True),
   *PAIR(N_MI, "الخطأ الرابع", "الخطأ الخامس", "woman", "الدخل ما تصرحش", "red"),
   dict(k="icons", at="الخطأ الخامس", until="الخطأ السابع", box=ICB, cols=2,
        items=[["heart", "زواج جديد", "red"], ["briefcase", "الولد خدام", "red"]], gap=4.0),
   *PAIR(MED_MB, "الخطأ السابع", "الخطأ التامن", "elder", "الورقة فالدرج", "red"),
   dict(k="warn", text="حتى واحد ما كيخرج البانسيون بالفلوس", at="الخطأ التامن", until="الخطأ التاسع", y=600),
   dict(k="steps", at="الخطأ التاسع", until="دابا، إلى ما مشاتش", box=MID, steps=[
     ["الصاحبة بلا زواج", "9"], ["الحصة غلط وسكت", "10"], ["الجامعة بلا شهادة", "11"]], gap=4.0, check_after=999, bad=True),
   dict(k="steps", at="دابا، إلى ما مشاتش", until="الحالة التانية: الإينبس", box=MID, steps=[
     ["اقرا السبب", "1"], ["صلح الملف", "2"], ["الباترونا والطعن", "3"]], gap=4.0, check_after=999),
   dict(k="hub", at="الحالة التانية: الإينبس", until="الحالة التالتة: البانسيون", box=HUBB, center=["mail", "الرسالة"],
        items=[["phone", "التطبيق", "blue"], ["mail", "البريد المصادق", "gold"], ["mailbox", "المضمونة", "green"], ["calculator", "الأقساط", "red"]], gap=1.5),
   *PAIR(MED_MB, "الحالة التالتة: البانسيون", "وإلى ما فهمتيش", "man", "اتصل بالبنكا", "gold"),
   PPL("وإلى ما فهمتيش", "والقاعدة الذهبية", ["elder", "man"], [(0, "نوقع؟", 1.0, "red"), (1, "قرا معايا الأول", 3.5, "green")]),
   dict(k="cards", at="والقاعدة الذهبية", until=None, box=WIDE, cols=2,
        cards=[["file-text", "نسخة", "di ogni foglio"], ["clipboard-check", "الجواب", "conservalo"]], gap=2.0),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من سعاد"),
   *PAIR(N_TO, "السؤال الأول، من سعاد", "السؤال التاني، من مصطفى", "woman", "خدامة: الحق كيبقى", "green"),
   PPL("السؤال التاني، من مصطفى", "السؤال التالت، من نعيمة", ["student", "office"], [(0, "22 عام فالجامعة", 1.0, "blue"), (1, "إيه · حتى 26", 4.0, "green")]),
   dict(k="vs", at="السؤال التالت، من نعيمة", until="السؤال الرابع، من حميد", box=VSB,
        right=dict(title="مزوجين", value="إيه", sub="", icon="heart", color="green"),
        left=dict(title="بلا زواج", value="لا", sub="", icon="x", color="red"), gap=3.5),
   *PAIR(MED_OP, "السؤال الرابع، من حميد", "السؤال الخامس، من لطيفة", "man", "15% لكل واحد", "gold"),
   dict(k="calendar", at="السؤال الخامس، من لطيفة", until="السؤال السادس، من عائشة", box=WIDE, day=1, month="الشهر من بعد", sub="ماشي من نهار الطلب"),
   *PAIR(MED_OG, "السؤال السادس، من عائشة", "السؤال السابع، من زينب", "hijab", "إيه · حتى فالمغرب", "green"),
   PPL("السؤال السابع، من زينب", "السؤال التامن، من عبد الله", ["woman", "office"], [(0, "غادي نتزوج", 1.0, "blue"), (1, "جوج سنين مرة وحدة", 4.0, "gold")]),
   dict(k="bars", at="السؤال التامن، من عبد الله", until="السؤال التاسع، من مريم", box=BARB,
        bars=[["الشرط", 15, "15", "gold"], ["ولا 5", 5, "5", "blue"], ["4 سنين", 4, "4", "red"]]),
   PPL("السؤال التاسع، من مريم", "السؤال العاشر، من كريم", ["hijab", "clerk"], [(0, "شحال نتسنى؟", 1.0, "blue"), (1, "الملف الكامل", 4.0, "green")]),
   dict(k="vs", at="السؤال العاشر، من كريم", until="وتذكير صغير", box=VSB,
        right=dict(title="قبل الضريبة", value="lordo", sub="", icon="coin-euro", color="gold"),
        left=dict(title="من بعد", value="netto", sub="", icon="wallet", color="green"), gap=3.0),
   dict(k="warn", text="الأجوبة عامة · الحالة ديالك كيشوفها الإينبس", at="وتذكير صغير", until="وإلى عندك سؤال آخر", y=600),
   PPL("وإلى عندك سؤال آخر", None, ["man", "hijab"], [(0, "كتب فالكومونتير", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: عرف الحالة"),
   dict(k="rows", at="واحد: عرف الحالة", until="ستة: عرف الحصة", y=210, gap=110, size=42, rows=[
     ("الحالة ديال المرحوم", "1", "واحد: عرف الحالة"),
     ("شكون عندو الحق", "2", "جوج: عرف"),
     ("وراق إيطاليا", "3", "تلاتة: جمع"),
     ("وراق المغرب", "4", "ربعة: جمع"),
     ("الطلب", "5", "خمسة: دير"),
   ]),
   dict(k="rows", at="ستة: عرف الحصة", until="وزيد على هادشي", y=210, gap=110, size=42, rows=[
     ("الحصة", "6", "ستة: عرف الحصة"),
     ("الدخل ديالك", "7", "سبعة: عرف"),
     ("الورقة ديال البانسيون", "8", "تمنية: قرا"),
     ("ورقة الحياة", "9", "تسعة: للي"),
     ("صرح بالتغيير", "10", "عشرة: صرح"),
   ]),
   dict(k="icons", at="وزيد على هادشي", until="ونعاودو الحالات", box=ICB, cols=2,
        items=[["file-text", "نسخة فالدار", "blue"], ["phone", "نسخة فالتيليفون", "green"]], gap=1.5),
   dict(k="map", at="ونعاودو الحالات", until="الزهرة فمكناس: خمس", box=BIGMAP, **N_3),
   *PAIR(MED_MB, "الزهرة فمكناس: خمس", "ونادية فـميلانو: الدخل", "elder", "540 أورو للمغرب", "gold"),
   *PAIR(N_MI, "ونادية فـميلانو: الدخل", "وتلاتة ديال النصائح", "woman", "675 أورو فالشهر", "red"),
   dict(k="steps", at="وتلاتة ديال النصائح", until="والأرقام اللي خاصك", box=MID, steps=[
     ["ما تبقاش بوحدك", "1"], ["حق ماشي صدقة", "2"], ["ما تعطي حتى درهم", "3"]], gap=4.0, check_after=999),
   dict(k="cards", at="والأرقام اللي خاصك", until="وتذكر بلي القواعد", box=WIDE, cols=4,
        cards=[["clock", "15 عام", "contributi"], ["percentage", "60%", "coniuge"], ["scale", "23.862 €", "soglia"], ["phone", "803 164", "da fisso"]], gap=2.0),
   dict(k="warn", text="القواعد كتبدل · شوف الإينبس ولا الباترونا", at="وتذكر بلي القواعد", until="ونتا، واش كنتي", y=600),
   PPL("ونتا، واش كنتي", "سيفي هاد الفيديو", ["man", "hijab"], [(0, "إيه", 2.0, "green"), (1, "لا", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وابوني فالقناة", ["girl", "hijab"], [(0, "صيفطو للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وابوني فالقناة", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("مات الراجل ولا الواليد؟", (236, 196, 96)), "البانسيون ديال العائلة", "حتى للزوجة اللي فالمغرب"],
  num="60%", numsub="للزوجة بوحدها · وكتزيد مع الولاد",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
