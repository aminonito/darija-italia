import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-16-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-16-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-16-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = [("A", " يلاه نبداو.")]  # A: «يلاه نبداو» non detto dal TTS
for _k, _o in CUTS:
    _cut(_k, _o)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · Agenzia Entrate guida casa · Consap/MEF · famiglie di fantasia"
S_REQ = "esteri.it + NotaiOnline 24/9/2026 (reciprocità) · Agenzia Entrate + Money.it + PMI.it + Immobiliare.it (prima casa) · Money.it + Fiscomania + InformazioneFiscale (Consap)"
S_DOC = "NotaiOnline (codice fiscale, documenti) · Money.it + Fiscomania + Facile.it (Consap: banca, ISEE, 20 giorni)"
S_MA = "Facile.it + Fiscomania + InformazioneFiscale (Consap: anche all'estero, eredità) · registro 5/12 e 26/11 (contanti 5.000 / 10.000 €) · registro 10/12 (IVIE)"
S_PASSI = "InformazioneFiscale + FiscoeTasse (preliminare 200 €, 0,5%, 3%) · Facile.it + Money.it (imposta sostitutiva) · Agenzia Entrate + Money.it (2%, 50 + 50 €, ×1,05 ×110)"
S_CASI = "Agenzia Entrate + Money.it + Immobiliare.it (IVA 4% / 10%, 200 €, 24 mesi) · registro 25/11 (bonus casa 50%)"
S_ERR = "Money.it + PMI.it + Agenzia Entrate (decadenza, 30%, 5 anni) · Fiscomania + Money.it (ISEE valido) · rata = esempio nostro"
S_QA = "Fonti dei capitoli 02-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_BN = dict(view="med", hl=["ITA", "MAR"], route=["Nador", "Brescia", "plane"], pins=["Brescia", "Nador"], labels=False)
MED_MA = dict(view="med", hl=["ITA", "MAR"], route=["Agadir", "Milano", "plane"], pins=["Milano", "Agadir"], labels=False)
MED_CB = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Bologna", "plane"], pins=["Bologna", "Casablanca"], labels=False)
MED_K = dict(view="med", hl=["ITA", "MAR"], route=["Khouribga", "Milano", "plane"], pins=["Milano", "Khouribga"], labels=False)
MAROC_N = dict(view="maroc", hl=["MAR"], pins=["Nador"], labels=False)
MAROC_A = dict(view="maroc", hl=["MAR"], pins=["Agadir"], labels=False)
MAROC_K = dict(view="maroc", hl=["MAR"], pins=["Khouribga"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
IT_3 = dict(view="italy", pins=["Brescia", "Bologna", "Torino"], labels=False)

DOC_ROWS = ["COMUNE", "FOGLIO · PARTICELLA · SUB", "CATEGORIA", "CONSISTENZA", "RENDITA", "INTESTATI"]
DOC_TAGS = {0: "06 · COMUNE", 1: "05 · FOGLIO", 2: "04 · CATEGORIA", 3: "03 · CONSISTENZA", 4: "02 · RENDITA", 5: "01 · INTESTATI"}
def DOC(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="VISURA CATASTALE", rows=DOC_ROWS,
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
 dict(audio="A.wav", text=T["A"], chapter="01 · تشري دار فإيطاليا", src=S_HOME, items=[
   PPL(0.2, "كاري دابا", ["man", "hijab"], [(0, "نشريو دار؟", 1.0, "gold"), (1, "شحال غادي نخلصو؟", 4.0, "blue")]),
   dict(k="head", text="تشري دار فإيطاليا", at="تشري دار فإيطاليا", until="كاري دابا", sub="comprare casa · guida"),
   dict(k="hub", at="كاري دابا", until="إلى ما زال ما مشترك", box=HUBB, center=["home", "الدار"],
        items=[["receipt-tax", "الضرائب", "red"], ["building-bank", "الكريدي", "blue"], ["file-text", "الوراق", "gold"], ["world", "دار المغرب", "green"]], gap=2.5),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الدليل مهم", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="big", text="آلاف ديال الأورو", sub="غلطة صغيرة فالوراق ولا فالشروط", at="علاش هاد الدليل مهم", until="مثلا: الضريبة ديال الدار الأولى"),
   dict(k="vs", at="مثلا: الضريبة ديال الدار الأولى", until="وعندنا فصل كامل", box=VSB,
        right=dict(title="الدار الأولى", value="2%", sub="registro · prima casa", icon="home", color="green"),
        left=dict(title="الضريبة العادية", value="9%", sub="registro", icon="receipt-tax", color="red"), gap=4.0),
   *PAIR(MED_BN, "وعندنا فصل كامل", "غادي نمشيو بالترتيب", "elder", "الدار فالناظور؟", "gold"),
   dict(k="cards", at="غادي نمشيو بالترتيب", until="وغادي نحسبو مع ثلاثة", box=WIDE, cols=3,
        cards=[["users", "شكون يشري", "02"], ["file-text", "وراق إيطاليا", "03"], ["world", "المغرب", "04"],
               ["clipboard-check", "الخطوات", "05"], ["home", "حالات خاصة", "06"], ["alert-triangle", "الأخطاء", "07"]], gap=2.0),
   dict(k="map", at="وغادي نحسبو مع ثلاثة", until="يوسف وهند فبريشيا", box=BIGMAP, **IT_3),
   *PAIR(N_BS, "يوسف وهند فبريشيا", "نادية فبولونيا", "worker", "160.000 €", "gold"),
   *PAIR(N_BO, "نادية فبولونيا", "وكريم فتورينو", "woman", "دار جديدة", "blue"),
   *PAIR(N_TO, "وكريم فتورينو", "وشي حاجة مهمة", "man", "دار كبر", "green"),
   dict(k="warn", text="قبل ما تسني: سول النوطير · الأرقام غير أمثلة", at="وشي حاجة مهمة", until="سيفي هاد الفيديو", y=600),
   PPL("سيفي هاد الفيديو", None, ["woman", "elder"], [(0, "سيفي الفيديو", 1.0, "green"), (1, "صيفطو للعائلة", 4.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · شكون يشري والشروط", src=S_REQ, items=[
   dict(k="chapter", num="02", title="شكون يشري والشروط", at=0.1, until="القاعدة اللولة"),
   dict(k="people", at="القاعدة اللولة", until="ولكن هاد الشرط", box=R_BOX, people=["worker"], say=[dict(who=0, text="نقدر نشري؟", at=0.8, bg="blue")]),
   dict(k="map", at="القاعدة اللولة", until="ولكن هاد الشرط", box=L_BOX, **N_BS),
   dict(k="cards", at="ولكن هاد الشرط", until="ودابا، الشروط ديال الدار الأولى", box=WIDE, cols=2,
        cards=[["briefcase", "الخدمة", "lavoro"], ["users", "العائلة", "famiglia"], ["school", "القراية", "studio"], ["id", "الكارطا", "lungo periodo"]], gap=2.0),
   dict(k="hub", at="ودابا، الشروط ديال الدار الأولى", until="الشرط اللول", box=HUBB, center=["home", "الدار الأولى"],
        items=[["x", "ماشي فخامة", "red"], ["map-pin", "الريزيدينسا", "blue"], ["home", "نفس الكوموني", "gold"], ["receipt-tax", "التخفيض قبل", "green"]], gap=2.0),
   dict(k="cards", at="الشرط اللول", until="الشرط التاني", box=WIDE, cols=3,
        cards=[["x", "A/1", "signorile"], ["x", "A/8", "ville"], ["x", "A/9", "castelli"]], gap=2.0),
   dict(k="calendar", at="الشرط التاني", until="مثال: إلى شريتي", box=WIDE, day=18, month="شهر", sub="الريزيدينسا فالكوموني"),
   dict(k="steps", at="مثال: إلى شريتي", until="الشرط التالت", box=MID, steps=[
     ["الشرية", "15/3/2027"], ["آخر أجل للريزيدينسا", "15/9/2028"]], gap=4.0, check_after=999),
   *PAIR(N_BS, "الشرط التالت", "الشرط الرابع", "man", "جوج ديور فبريشيا؟", "red"),
   dict(k="vs", at="الشرط الرابع", until="ودابا الشروط ديال البنكة", box=VSB,
        right=dict(title="قبل", value="1", sub="عام باش تبيع", icon="calendar", color="grey"),
        left=dict(title="من 2025", value="2", sub="عامين باش تبيع", icon="calendar", color="green"), gap=3.0),
   dict(k="icons", at="ودابا الشروط ديال البنكة", until="وهنا كتدخل الضمانة", box=WIDE, cols=4,
        items=[["wallet", "الدخل", "blue"], ["briefcase", "الكونطرا", "gold"], ["credit-card", "كريديات", "red"], ["pig-money", "التوفير", "green"]], gap=1.5),
   dict(k="bars", at="وهنا كتدخل الضمانة", until="وكاينين ناس عندهم الأولوية", box=BARB, bars=[
     ["الضمانة العادية", 50, "50%", "blue"], ["الأولوية", 80, "80%", "green"]]),
   dict(k="cards", at="وكاينين ناس عندهم الأولوية", until="بشرط: الإيزي", box=WIDE, cols=3,
        cards=[["user", "تحت 36", "under 36"], ["users", "مزوجين شباب", "coppie"], ["heart", "أم ولا أب بوحدو", "monogenitori"],
               ["home", "السكن العمومي", "IACP"], ["users", "ولاد بزاف", "3+ figli"]], gap=1.8),
   dict(k="steps", at="بشرط: الإيزي", until="يوسف عندو أربعة وثلاثين", box=MID, steps=[
     ["الإيزي", "≤ 40.000 €"], ["الكريدي من الثمن", "> 80%"], ["الكريدي", "≤ 250.000 €"]], gap=3.0, check_after=999),
   *PAIR(N_BS, "يوسف عندو أربعة وثلاثين", None, "worker", "34 عام · يقدر", "green"),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق فإيطاليا", src=S_DOC, items=[
   dict(k="icons", at=0.2, until="وهاد الضمانة كاينة بالقانون", box=WIDE, cols=2,
        items=[["home", "السكنى ديالك", "blue"], ["x", "ماشي فخامة", "red"]], gap=2.0),
   dict(k="vs", at="وهاد الضمانة كاينة بالقانون", until="الفصل الثالث", box=VSB,
        right=dict(title="القانون", value="2027", sub="حتى 31/12", icon="check", color="green"),
        left=dict(title="اقتراح", value="2029", sub="باقي مشروع", icon="alert-triangle", color="gold"), gap=4.0),
   dict(k="chapter", num="03", title="الوراق فإيطاليا", at="الفصل الثالث", until="الورقة اللولة"),
   dict(k="big", text="CF", sub="الكود فيسكالي · بلا بيه والو", at="الورقة اللولة", until="الورقة التانية"),
   dict(k="icons", at="الورقة التانية", until="التالتة: الوراق", box=WIDE, cols=2,
        items=[["e-passport", "الباسبور", "blue"], ["id", "البيرميسو", "green"]], gap=2.0),
   dict(k="icons", at="التالتة: الوراق", until="الرابعة: الكشف", box=WIDE, cols=4,
        items=[["receipt", "البوسطات", "blue"], ["file-certificate", "CU", "gold"], ["receipt-tax", "730", "green"], ["briefcase", "الكونطرا", "red"]], gap=1.5),
   dict(k="people", at="الرابعة: الكشف", until="الخامسة، إلى باغي", box=FULL, people=["office", "man"],
        say=[dict(who=0, text="من فين جاو الفلوس؟", at=0.8, bg="blue"), dict(who=1, text="عندي الوراق", at=4.0, bg="green")]),
   dict(k="calendar", at="الخامسة، إلى باغي", until="والطلب ديال كونساب", box=WIDE, day=31, month=12, sub="الإيزي ديال 2026 كيسالي"),
   dict(k="steps", at="والطلب ديال كونساب", until="وحتى إلى قالت كونساب", box=MID, steps=[
     ["البنكة", "banca"], ["كونساب", "Consap"], ["الجواب", "20 يوم"]], gap=3.5, check_after=999),
   dict(k="vs", at="وحتى إلى قالت كونساب", until="ودابا الوراق ديال الدار", box=VSB,
        right=dict(title="كونساب", value="إيه", sub="الضمانة", icon="check", color="green"),
        left=dict(title="البنكة", value="؟", sub="القرار الأخير", icon="building-bank", color="gold"), gap=3.0),
   dict(k="icons", at="ودابا الوراق ديال الدار", until="كيفاش تقرا الورقة", box=WIDE, cols=3,
        items=[["file-text", "الكاداسترو", "blue"], ["certificate", "الصك القديم", "gold"], ["home", "التصاميم", "green"]], gap=2.5),
   dict(k="text", text="كيفاش تقرا الورقة ديال الكاداسترو", at="كيفاش تقرا الورقة", until="الفوق كاين الكوموني", size=60),
   DOC(0, "الفوق كاين الكوموني", "من بعد تلاتة ديال الأرقام"),
   DOC(1, "من بعد تلاتة ديال الأرقام", "من بعد الكاتيغوريا"),
   DOC(2, "من بعد الكاتيغوريا", "من بعد الكونسيستينسا"),
   DOC(3, "من بعد الكونسيستينسا", "ومن بعد الرونديتا، الرقم"),
   DOC(4, "ومن بعد الرونديتا، الرقم", "والأخير، الإنتيستاتي"),
   DOC(5, "والأخير، الإنتيستاتي", "إلى عجبك هاد الشرح"),
   dict(k="cta", at="إلى عجبك هاد الشرح", until="وواحد النصيحة", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
   dict(k="hub", at="وواحد النصيحة", until=None, box=HUBB, center=["clipboard-check", "التشيك"],
        items=[["file-text", "مسجلة؟", "blue"], ["building-bank", "رهن؟", "red"], ["coin-euro", "ديون؟", "gold"], ["home", "التصميم؟", "green"]], gap=2.0),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الدار والفلوس فالمغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="الدار والفلوس فالمغرب", at=0.1, until="السؤال اللول"),
   dict(k="map", at="السؤال اللول", until="السؤال التاني، وهنا", box=BIGMAP, **MAROC_K),
   dict(k="vs", at="السؤال التاني، وهنا", until="يعني إلى شريتي دار فطنجة", box=VSB,
        right=dict(title="ضريبة الدار الأولى", value="إيه", sub="الشروط على إيطاليا", icon="receipt-tax", color="green"),
        left=dict(title="ضمانة كونساب", value="لا", sub="حتى الدار فالخارج", icon="x", color="red"), gap=5.0),
   dict(k="map", at="يعني إلى شريتي دار فطنجة", until="ولكن كاين استثناء", box=BIGMAP, **MAROC_A),
   dict(k="big", text="الورث", sub="+ الواليدين ولا الخوت بلا كرا", at="ولكن كاين استثناء", until="وهادي حالة يوسف"),
   *PAIR(MED_BN, "وهادي حالة يوسف", "أما رشيد فميلانو", "elder", "ساكنة بلا كرا", "green"),
   *PAIR(MED_MA, "أما رشيد فميلانو", "ونصيحة: جمع الوراق", "man", "شريت فأكادير", "red"),
   dict(k="icons", at="ونصيحة: جمع الوراق", until="السؤال التالت", box=WIDE, cols=3,
        items=[["file-text", "رسم الإراثة", "blue"], ["certificate", "الأبوستيل", "gold"], ["world", "الترجمة", "green"]], gap=2.5),
   dict(k="vs", at="السؤال التالت", until="السؤال الرابع", box=VSB,
        right=dict(title="الدار فإيطاليا", value="0", sub="IMU · السكنى الرئيسية", icon="home", color="green"),
        left=dict(title="الدار فالمغرب", value="1,06%", sub="IVIE · فالعام", icon="world", color="gold"), gap=4.0),
   dict(k="steps", at="السؤال الرابع", until="وحتى الكاش فالطيارة", box=MID, steps=[
     ["البيع فالمغرب", "contratto"], ["التحويل البنكي", "bonifico"], ["الكاش فإيطاليا", "< 5.000 €"]], gap=4.0, check_after=999),
   *PAIR(MED_CB, "وحتى الكاش فالطيارة", "إلى دخلتي للاتحاد الأوروبي", "woman", "صرح بيهم", "gold"),
   dict(k="big", text="10.000 €", sub="ولا كثر · التصريح فالديوانة", at="إلى دخلتي للاتحاد الأوروبي", until="السؤال الخامس"),
   PPL("السؤال الخامس", "وسؤال أخير", ["man", "hijab"], [(0, "إيطاليا؟", 1.0, "blue"), (1, "ولا المغرب؟", 3.0, "gold")]),
   dict(k="vs", at="وسؤال أخير", until=None, box=VSB,
        right=dict(title="دار فإيطاليا", value="إيه", sub="الضمانة والتخفيض", icon="home", color="green"),
        left=dict(title="دار فالمغرب", value="لا", sub="ماشي بهاد الضمانة", icon="x", color="red"), gap=4.0),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والثمن", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والثمن", at=0.1, until="الخطوة اللولة"),
   dict(k="steps", at="الخطوة اللولة", until="الخطوة التانية", box=MID, steps=[
     ["الضرائب", "tasse"], ["النوطير", "notaio"], ["الوكالة", "agenzia"], ["البنكة", "banca"]], gap=3.0, check_after=999),
   dict(k="people", at="الخطوة التانية", until="الخطوة التالتة", box=FULL, people=["clerk", "worker"],
        say=[dict(who=1, text="هادا الثمن ديالي", at=0.8, bg="blue"), dict(who=0, text="اقرا مزيان", at=4.0, bg="gold")]),
   dict(k="text", text="الكومبروميسو · compromesso", at="الخطوة التالتة", until="والضريبة ديال التسجيل: ميتين", size=60),
   dict(k="cards", at="والضريبة ديال التسجيل: ميتين", until="مثال يوسف: عطى", box=WIDE, cols=3,
        cards=[["receipt-tax", "200 €", "fissa"], ["coin-euro", "0,5%", "caparra"], ["coin-euro", "3%", "acconto"]], gap=2.0),
   dict(k="bars", at="مثال يوسف: عطى", until="والخبر الزوين", box=BARB, bars=[
     ["الكابارا", 16000, "16.000 €", "blue"], ["الضريبة", 280, "280 €", "gold"]]),
   dict(k="big", text="80 €", sub="كتنقص من العقد النهائي", at="والخبر الزوين", until="الخطوة الرابعة"),
   dict(k="vs", at="الخطوة الرابعة", until="يوسف خدا كريدي", box=VSB,
        right=dict(title="الدار الأولى", value="0,25%", sub="imposta sostitutiva", icon="home", color="green"),
        left=dict(title="ديور أخرى", value="2%", sub="imposta sostitutiva", icon="building-bank", color="red"), gap=3.0),
   dict(k="bars", at="يوسف خدا كريدي", until="الخطوة الخامسة", box=BARB, bars=[
     ["الدار الأولى", 350, "350 €", "green"], ["بلا التخفيض", 2800, "2.800 €", "red"]]),
   dict(k="people", at="الخطوة الخامسة", until="ودابا الحساب الكبير", box=FULL, people=["office", "worker", "hijab"],
        say=[dict(who=0, text="الروجيتو", at=0.8, bg="blue"), dict(who=1, text="المفاتيح!", at=5.0, bg="green")]),
   *PAIR(N_BS, "ودابا الحساب الكبير", "الرونديتا ديال الدار", "worker", "شريت من عند شخص", "blue"),
   dict(k="steps", at="الرونديتا ديال الدار", until="وبلا التخفيض، كانت", box=MID, steps=[
     ["الرونديتا", "600 €"], ["× 1,05 × 110", "69.300 €"], ["2%", "1.386 €"], ["+ 50 + 50", "1.486 €"]], gap=4.0, check_after=999),
   dict(k="bars", at="وبلا التخفيض، كانت", until="والضريبة ديال التسجيل ما", box=BARB, bars=[
     ["الدار الأولى", 1486, "1.486 €", "green"], ["بلا التخفيض", 6904, "6.904 €", "red"]]),
   dict(k="big", text="1.000 €", sub="الحد الأدنى · registro", at="والضريبة ديال التسجيل ما", until="والوقت؟"),
   dict(k="calendar", at="والوقت؟", until="الخطوة السادسة", box=WIDE, day=15, month=3, sub="2027 · الروجيتو · الكومبروميسو 15/1"),
   dict(k="icons", at="الخطوة السادسة", until="ومن بعد، فالتصريح", box=WIDE, cols=3,
        items=[["map-pin", "الريزيدينسا", "blue"], ["bolt", "الضو", "gold"], ["flame", "الغاز", "red"]], gap=2.0),
   dict(k="big", text="760 €", sub="19% × 4.000 € · interessi mutuo", at="ومن بعد، فالتصريح", until=None),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="الحالة اللولة"),
   *PAIR(N_BO, "الحالة اللولة", "الدار ديال نادية بميتين", "woman", "شركة البني", "blue"),
   dict(k="vs", at="الدار ديال نادية بميتين", until="الفرق: طناش", box=VSB,
        right=dict(title="الدار الأولى", value="8.600 €", sub="IVA 4% + 600 €", icon="home", color="green"),
        left=dict(title="بلا التخفيض", value="20.600 €", sub="IVA 10% + 600 €", icon="building-factory", color="red"), gap=4.0),
   dict(k="big", text="12.000 €", sub="الفرق · نادية", at="الفرق: طناش", until="الحالة التانية"),
   *PAIR(N_TO, "الحالة التانية", "إلى شرا نهار واحد يونيو", "man", "نبيع القديمة؟", "gold"),
   dict(k="steps", at="إلى شرا نهار واحد يونيو", until="ولكن انتبه", box=MID, steps=[
     ["الشرية الجديدة", "1/6/2027"], ["آخر أجل للبيع", "1/6/2029"]], gap=4.0, check_after=999),
   dict(k="warn", text="دار قديمة بلا تخفيض فنفس الكوموني = بلا تخفيض", at="ولكن انتبه", until="وكاينة حاجة أخرى لكريم", y=600),
   dict(k="icons", at="وكاينة حاجة أخرى لكريم", until="الحالة التالتة", box=WIDE, cols=2,
        items=[["home", "باع", "blue"], ["receipt-tax", "الضريبة كتنقص", "green"]], gap=2.5),
   PPL("الحالة التالتة", "الحالة الرابعة", ["man", "hijab"], [(0, "باسمنا بجوج", 1.0, "green"), (1, "نص ونص؟", 3.5, "gold")]),
   dict(k="cards", at="الحالة الرابعة", until="الحالة الخامسة", box=WIDE, cols=2,
        cards=[["receipt-tax", "9%", "registro"], ["building-bank", "2%", "mutuo"], ["home", "IMU", "ogni anno"], ["x", "Consap", "no"]], gap=1.8),
   dict(k="calendar", at="الحالة الخامسة", until="الحالة السادسة", box=WIDE, day=90, month="يوم", sub="قبل ما يسالي البيرميسو"),
   PPL("الحالة السادسة", "الحالة التامنة", ["worker", "office"], [(0, "خدام بحسابي", 1.0, "blue"), (1, "وراق أكثر", 4.0, "gold")]),
   dict(k="vs", at="الحالة التامنة", until="ولكن التخفيض كينقص", box=VSB,
        right=dict(title="السكنى الرئيسية", value="50%", sub="max 96.000 € · 10 anni", icon="home", color="green"),
        left=dict(title="ديور أخرى", value="36%", sub="2026", icon="tool", color="gold"), gap=4.0),
   dict(k="warn", text="سول الكاف قبل الخدمة · خلص بالفيرمون", at="ولكن التخفيض كينقص", until="الحالة السابعة", y=600),
   *PAIR(N_BO, "الحالة السابعة", None, "woman", "تحت 36 عام", "green"),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء وشنو دير", at=0.1, until="الغلطة اللولة"),
   dict(k="steps", at="الغلطة اللولة", until="فمثال يوسف", box=MID, bad=True, steps=[
     ["التخفيض كيطيح", "!"], ["الفرق", "+"], ["الغرامة", "30%"], ["الفوائد", "+"]], gap=3.0, check_after=999),
   dict(k="bars", at="فمثال يوسف", until="الغلطة التانية", box=BARB, bars=[
     ["الفرق", 5418, "5.418 €", "red"], ["الغرامة 30%", 1625, "1.625 €", "red"]]),
   dict(k="calendar", at="الغلطة التانية", until="الغلطة التالتة", box=WIDE, day=5, month="سنين", sub="ما تبيعش قبل · ولا شري فعام"),
   
   *PAIR(N_TO, "الغلطة التالتة", "وحتى إلى بعتي", "man", "فاتو العامين!", "red"),
   dict(k="big", text="5+", sub="سنين · ما كاين مشكل", at="وحتى إلى بعتي", until="الغلطة الرابعة"),
   dict(k="people", at="الغلطة الرابعة", until="الغلطة الخامسة", box=FULL, people=["clerk"], say=[dict(who=0, text="تصريح كاذب", at=0.8, bg="red")]),
   *PAIR(MED_MA, "الغلطة الخامسة", "الغلطة السادسة", "man", "قول الحقيقة", "red"),
   dict(k="vs", at="الغلطة السادسة", until="الغلطة السابعة", box=VSB,
        right=dict(title="الفيرمون", value="إيه", sub="bonifico · assegno", icon="building-bank", color="green"),
        left=dict(title="الكاش", value="لا", sub="بلا ورقة", icon="cash", color="red"), gap=3.0),
   PPL("الغلطة السابعة", "الغلطة التامنة", ["woman", "elder"], [(0, "شنو مكتوب هنا؟", 1.0, "gold"), (1, "اقراه معايا", 4.0, "green")]),
   dict(k="hub", at="الغلطة التامنة", until="الغلطة التاسعة", box=HUBB, center=["home", "الدار"],
        items=[["file-text", "التصميم", "blue"], ["users", "السانديك", "gold"], ["building-bank", "الرهن", "red"], ["tool", "الحالة", "green"]], gap=2.0),
   dict(k="steps", at="الغلطة التاسعة", until="مثال من الخيال", box=MID, steps=[
     ["القسط", "mutuo"], ["الماكلة والضو", "casa"], ["الولاد", "famiglia"], ["المغرب", "Marocco"]], gap=3.0, check_after=999),
   dict(k="big", text="629 €", sub="esempio · 140.000 € · 30 anni · 3,5%", at="مثال من الخيال", until="الغلطة العاشرة"),
   dict(k="calendar", at="الغلطة العاشرة", until="الغلطة الحادية عشر", box=WIDE, day=31, month=12, sub="الإيزي كيسالي · الجديد من يناير"),
   dict(k="warn", text="ما تخلص حتى واحد باش يجيب ليك الكريدي", at="الغلطة الحادية عشر", until="وإلى ما مشاش الحال", y=600),
   dict(k="hub", at="وإلى ما مشاش الحال", until=None, box=HUBB, center=["alert-triangle", "مشكل؟"],
        items=[["building-bank", "بنكة أخرى", "blue"], ["file-text", "السبب", "gold"], ["scale", "المحامي", "red"], ["clipboard-check", "الكومبروميسو", "green"]], gap=2.5),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   QA("السؤال اللول", "السؤال التاني", "worker", "بيرميسو ديال عامين؟", "تقدر تشري", "blue"),
   *PAIR(MED_K, "السؤال التاني", "السؤال التالت", "man", "دار فخريبكة", "gold"),
   QA("السؤال التالت", "السؤال الرابع", "hijab", "شحال نجمع؟", "سول البنكة", "gold"),
   QA("السؤال الرابع", "السؤال الخامس", "student", "الإيزي؟", "للتمانين فالمية", "blue"),
   PPL("السؤال الخامس", "السؤال السادس", ["man", "woman"], [(0, "باسمي؟", 1.0, "blue"), (1, "ولا باسمي؟", 3.0, "gold")]),
   QA("السؤال السادس", "السؤال السابع", "elder", "على الثمن؟", "على الكاداسترو", "blue"),
   *PAIR(N_MI, "السؤال السابع", "السؤال التامن", "worker", "كوموني آخر", "blue"),
   QA("السؤال التامن", "السؤال التاسع", "girl", "الوكالة ضرورية؟", "لا · النوطير إيه", "gold"),
   QA("السؤال التاسع", "السؤال العاشر", "man", "شحال النوطير؟", "قارن جوج", "blue"),
   QA("السؤال العاشر", "السؤال الحادي عشر", "woman", "الإيمو؟", "لا للسكنى", "gold"),
   QA("السؤال الحادي عشر", "السؤال الثاني عشر", "worker", "ضاعت الخدمة", "هضر مع البنكة", "red"),
   QA("السؤال الثاني عشر", "السؤال التالت عشر", "hijab", "كونساب غادي تبقى؟", "حتى آخر 2027", "blue"),
   dict(k="cards", at="السؤال التالت عشر", until="السؤال الرابع عشر", box=WIDE, cols=3,
        cards=[["receipt-tax", "200 €", "fissa"], ["coin-euro", "0,5%", "caparra"], ["coin-euro", "3%", "acconto"]], gap=1.5),
   dict(k="vs", at="السؤال الرابع عشر", until="وإلى عندك سؤال آخر", box=VSB,
        right=dict(title="الدار الأولى", value="0,25%", sub="mutuo", icon="home", color="green"),
        left=dict(title="ديور أخرى", value="2%", sub="mutuo", icon="building-bank", color="red"), gap=2.5),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك فالكومونتير", sub="ونجاوبوك فالفيديو الجاي"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: الميزانية"),
   dict(k="rows", at="واحد: الميزانية", until="خمسة: الفلوس", y=210, gap=110, size=42, rows=[
     ("الميزانية", "1", "واحد: الميزانية"),
     ("البيرميسو والوراق", "2", "جوج: البيرميسو"),
     ("الدار الأولى", "3", "تلاتة: الشروط"),
     ("كونساب", "4", "ربعة: الضمانة"),
   ]),
   dict(k="rows", at="خمسة: الفلوس", until="ونعاودو الأرقام المهمة", y=210, gap=110, size=42, rows=[
     ("فلوس المغرب", "5", "خمسة: الفلوس"),
     ("الكومبروميسو", "6", "ستة: الكومبروميسو"),
     ("الروجيتو", "7", "سبعة: فالروجيتو"),
     ("5 سنين", "8", "تمنية: من بعد"),
     ("الفوائد 19%", "9", "تسعة: فالتصريح"),
   ]),
   dict(k="cards", at="ونعاودو الأرقام المهمة", until="إلى عاونك هاد الدليل", box=WIDE, cols=3,
        cards=[["building-factory", "8.600 €", "Nadia · IVA 4%"], ["home", "1.486 €", "Youssef · 2%"], ["building-bank", "350 €", "mutuo 0,25%"],
               ["receipt-tax", "760 €", "730 · interessi"], ["users", "80%", "Consap"], ["world", "Marocco", "Consap no"]], gap=1.8),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="وقول لينا", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("وقول لينا", "سيفي هاد الفيديو", ["man", "hijab"], [(0, "كاري", 1.5, "gold"), (1, "شاري!", 3.0, "green")]),
   dict(k="map", at="سيفي هاد الفيديو", until="محتوى إخباري", box=BIGMAP, **MED_BN),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية ولا مالية", at="محتوى إخباري", until=None, y=600),
 ]),
]

THUMB = dict(
  title=[("باغي تشري دار فإيطاليا؟", (236, 196, 96)), "الضرائب والكريدي وكونساب", "والدار اللي فالمغرب"],
  num="2%", numsub="الضريبة ديال الدار الأولى",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
