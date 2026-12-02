import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-02-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-02-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-02-final")
BRAND = "مغاربة إيطاليا"
GREY = (175, 175, 182); GOLD = (236, 196, 96); RED = (230, 90, 90); WHITE = (245, 245, 242); GREEN = (0, 190, 95)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
T["A"] = T["A"].replace(" يلاه نبداو.", "")  # troncato dal TTS: tagliato a 170,6 s

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · INPS circ. 29/2026 · msg 1136/2026"
S_REQ = "INPS circ. 29 del 27/3/2026 · INPS news 31/3/2026 · InformazioneFiscale 27/3/2026 · Money.it 1/4/2026 · Sky TG24 31/3/2026 · QuiFinanza 19/10/2026"
S_DOC = "InformazioneFiscale 30/3/2026 (spese e pagamenti) · Money.it 1/4/2026 · Altroconsumo 31/3/2026 · QuiFinanza 19/10/2026 · INPS news 31/3/2026"
S_MA = "INPS circ. 29/2026 (ISEE, AUU neutralizzato) · QuiFinanza 19/10/2026 · Min. Lavoro ISEE · CGN/InvestireOggi (immobili esteri) · calcoli nostri"
S_PASSI = "INPS news 31/3/2026 · Sky TG24 31/3/2026 · Centro Fiscale agg. 15/11/2026 · InformazioneFiscale 27/3/2026 · Money.it 1/4/2026 · calcoli nostri"
S_CASI = "Money.it 1/4/2026 · Sky TG24 31/3/2026 · Altroconsumo · InformazioneFiscale 30/3/2026 · INPS bonus nuovi nati · calcoli nostri"
S_ERR = "QuiFinanza 19/10/2026 (errori che bloccano il rimborso) · InformazioneFiscale 27/3 e 30/3/2026 · Money.it 1/4/2026 · INPS news 31/3/2026"
S_QA = "Fonti dei capitoli 02-07 · Centro Fiscale 15/11/2026 · InformazioneFiscale 4/11/2026 (ddl Bilancio 2027, non legge)"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_ME = dict(view="med", hl=["ITA", "MAR"], route=["Meknes", "Bologna", "plane"], pins=["Meknes", "Bologna"], labels=False)
MED_CA = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Torino", "plane"], pins=["Casablanca", "Torino"], labels=False)
MED_ONLY = dict(view="med", hl=["ITA", "MAR"], pins=["Casablanca"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_PD = dict(view="north", pins=["Padova"], labels=False)
N_4 = dict(view="north", pins=["Torino", "Milano", "Bologna", "Padova"], labels=False)
IT_RM = dict(view="italy", pins=["Roma"], labels=False)

REC_ROWS = ["NIDO · DENOMINAZIONE", "P.IVA / CODICE FISCALE NIDO", "CODICE FISCALE BAMBINO", "MESE DI RIFERIMENTO", "IMPORTO PAGATO · MODALITÀ", "INTESTATARIO DEL PAGAMENTO"]
REC_TAGS = ["06 · NIDO", "05 · P.IVA", "04 · CF BAMBINO", "03 · MESE", "02 · IMPORTO", "01 · INTESTATARIO"]
def REC(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="RICEVUTA RETTA NIDO", rows=REC_ROWS,
                focus=focus, tag=REC_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · شكون عندو الحق", src=S_HOME, items=[
   dict(k="head", text="البونوس ديال الكريش 2026", at=0.2, until="بزاف ديال الواليدين", sub="Bonus asilo nido INPS · guida"),
   dict(k="people", at="بزاف ديال الواليدين", until="الجواب القصير", box=FULL, people=["hijab", "man"],
        say=[dict(who=0, text="الكريش غالي", at=0.8, bg="red"), dict(who=1, text="كاينة شي مساعدة؟", at=5.0, bg="blue")]),
   dict(k="hub", at="الجواب القصير", until="يقدر ياخد حتى", box=HUBB, center=["building-bank", "الإينبس"],
        items=[["users", "تحت 3 سنين", "blue"], ["school", "كريش مرخص", "green"], ["receipt", "الشهرية مخلصة", "gold"], ["home", "ساكن فإيطاليا", "blue"]], gap=1.8),
   dict(k="big", text="3.600 €", sub="فالعام · تقريبا 327 أورو فالشهر", at="يقدر ياخد حتى", until="وكاين حاجة مستعجلة"),
   dict(k="calendar", at="وكاين حاجة مستعجلة", until="باش يكون الكلام واضح", box=WIDE, day=31, month=12, sub="2026 · آخر أجل للطلب"),
   dict(k="map", at="باش يكون الكلام واضح", until="العائلة الأولى، نادية", box=BIGMAP, **N_4),
   dict(k="map", at="العائلة الأولى، نادية", until="العائلة التانية، يوسف", box=L_BOX, **N_BO),
   dict(k="people", at="العائلة الأولى، نادية", until="العائلة التانية، يوسف", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="نادية · بولونيا · 400 أورو", at=0.8, bg="gold")]),
   dict(k="map", at="العائلة التانية، يوسف", until="العائلة التالتة، كريم", box=L_BOX, **N_TO),
   dict(k="people", at="العائلة التانية، يوسف", until="العائلة التالتة، كريم", box=R_BOX, people=["man"],
        say=[dict(who=0, text="يوسف · طورينو", at=0.8, bg="blue")]),
   dict(k="map", at="العائلة التالتة، كريم", until="والعائلة الرابعة، خديجة", box=L_BOX, **N_MI),
   dict(k="people", at="العائلة التالتة، كريم", until="والعائلة الرابعة، خديجة", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="بلا إيزي", at=0.8, bg="red")]),
   dict(k="map", at="والعائلة الرابعة، خديجة", until="فهاد الدليل غادي نشوفو", box=L_BOX, **N_BS),
   dict(k="people", at="والعائلة الرابعة، خديجة", until="فهاد الدليل غادي نشوفو", box=R_BOX, people=["woman"],
        say=[dict(who=0, text="بدا فشتنبر", at=0.8, bg="gold")]),
   dict(k="steps", at="فهاد الدليل غادي نشوفو", until="السادس: حالات خاصة", box=MID, steps=[
     ["شكون عندو الحق", "01"], ["الشروط والمبالغ", "02"], ["الوراق والوصل", "03"], ["المغرب", "04"], ["الخطوات والمدة", "05"]], gap=2.6, check_after=999),
   dict(k="steps", at="السادس: حالات خاصة", until="وفالفصل الخامس", box=MID, steps=[
     ["حالات خاصة", "06"], ["الأخطاء", "07"], ["سؤال وجواب", "08"], ["اللائحة النهائية", "09"]], gap=2.2, check_after=999),
   dict(k="map", at="وفالفصل الرابع", until="علاش هاد الموضوع مهم", box=BIGMAP, **MED_ME),
   dict(k="cards", at="علاش هاد الموضوع مهم", until="وقبل ما نبداو", box=WIDE, cols=3,
        cards=[["receipt", "وصل ناقص", "ricevuta"], ["cash", "الكاش", "contanti"], ["file-text", "بلا إيزي", "ISEE"]], gap=2.5),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية ولا مالية", at="وقبل ما نبداو", until="الثانية: سيفي", y=600),
   dict(k="people", at="الثانية: سيفي", until=None, box=FULL, people=["girl", "hijab"],
        say=[dict(who=1, text="سيفي الفيديو", at=0.8, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط والمبالغ", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط والمبالغ", at=0.1, until="نبداو بالقاعدة"),
   dict(k="big", text="29/2026", sub="INPS · circolare del 27/3/2026", at="نبداو بالقاعدة", until="الشرط الأول"),
   dict(k="people", at="الشرط الأول", until="الشرط التاني", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="شكون يطلب؟", at=1.0, bg="blue"), dict(who=1, text="اللي كيخلص الكريش", at=6.0, bg="green")]),
   dict(k="cards", at="الشرط التاني", until="فهاد الأخير", box=WIDE, cols=3,
        cards=[["id", "الكارطا", "lungo periodo"], ["briefcase", "الخدمة", "lavoro"], ["users", "العائلة", "motivi familiari"],
               ["tractor", "الموسمية", "stagionale"], ["scale", "الحماية", "protezione"], ["clock", "انتظار الخدمة", "attesa occupazione"]], gap=2.2),
   dict(k="warn", text="انتظار الخدمة · الخلاص مع التحفظ", at="فهاد الأخير", until="الشرط التالت", y=600),
   dict(k="people", at="الشرط التالت", until="الشرط الرابع", box=FULL, people=["woman", "child"],
        say=[dict(who=0, text="تحت 3 سنين", at=1.2, bg="gold")]),
   dict(k="hub", at="الشرط الرابع", until="وما كيدخلش الكريش", box=HUBB, center=["school", "كريش مرخص"],
        items=[["building-bank", "عمومي", "blue"], ["home", "خاص مرخص", "green"], ["heart", "كريش صغير", "gold"], ["users", "فضاء اللعب", "blue"]], gap=1.8),
   dict(k="icons", at="وما كيدخلش الكريش", until="الشرط الخامس", box=ICB, cols=3, items=[
     ["x", "بلا ترخيص", "red"], ["x", "الترفيه", "red"], ["x", "قبل وبعد الوقت", "red"]], gap=1.8),
   dict(k="vs", at="الشرط الخامس", until="ودابا المبالغ", box=VSB,
        right=dict(title="الإيزي ديال العائلة", value="ISEE", sub="prestazioni familiari", icon="file-text", color="green"),
        left=dict(title="الأسينيو أونيكو", value="ما كيتحسبش", sub="neutralizzato", icon="coin-euro", color="blue"), gap=4.0),
   dict(k="bars", at="المجموعة الأولى", until="المجموعة التانية", box=BARB, bars=[
     ["الإيزي حتى 40.000", 3600, "3.600 €", "green"], ["فوق ولا بلا إيزي", 1500, "1.500 €", "red"]], gap=4.0),
   dict(k="bars", at="المجموعة التانية", until="وهاد الفلوس كيتقسمو", box=BARB, bars=[
     ["حتى 25.000", 3000, "3.000 €", "green"], ["25.001 · 40.000", 2500, "2.500 €", "gold"], ["فوق ولا بلا إيزي", 1500, "1.500 €", "red"]], gap=3.0),
   dict(k="rows", at="وهاد الفلوس كيتقسمو", until="وانتبه: الإينبس عمرو", y=230, gap=120, size=46, rows=[
     ("3.600 فالعام", "327,27 €", "تلت آلاف وستمية تقريبا"), ("3.000 فالعام", "272,73 €", "تلت آلاف تقريبا"),
     ("2.500 فالعام", "227,27 €", "ألفين وخمسمية تقريبا"), ("1.500 فالعام", "136,36 €", "وألف وخمسمية تقريبا"),
   ]),
   dict(k="vs", at="وانتبه: الإينبس عمرو", until="ورد البال للحدود", box=VSB,
        right=dict(title="الكريش", value="200 €", sub="اللي خلصتي", icon="receipt", color="gold"),
        left=dict(title="الإينبس", value="200 €", sub="ماشي كثر", icon="building-bank", color="green"), gap=3.0),
   dict(k="people", at="ورد البال للحدود", until=None, box=FULL, people=["man", "office"],
        say=[dict(who=0, text="الإيزي 25.500", at=1.5, bg="gold"), dict(who=1, text="الخانة ديال 2.500", at=9.0, bg="red")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق فإيطاليا والوصل", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق والوصل ديال الكريش", at=0.1, until="الورقة الأولى"),
   dict(k="icons", at="الورقة الأولى", until="الورقة التانية", box=ICB, cols=3, items=[
     ["phone", "السبيد", "blue"], ["id", "البطاقة الإلكترونية", "green"], ["users", "الباترونا", "gold"]], gap=2.0),
   dict(k="calendar", at="الورقة التانية", until="الورقة التالتة", box=WIDE, day=31, month=12, sub="الإيزي كيموت · جدد فيناير"),
   dict(k="people", at="الورقة التالتة", until="الورقة الرابعة", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="عطيني الترخيص مكتوب", at=1.5, bg="gold"), dict(who=1, text="هاهو", at=6.0, bg="green")]),
   dict(k="icons", at="الورقة الرابعة", until="ولإيزي، شنو كتحتاج", box=ICB, cols=2, items=[
     ["building-bank", "الإيبان", "blue"], ["user", "باسمك", "green"]], gap=1.5),
   dict(k="hub", at="ولإيزي، شنو كتحتاج", until="والورقة الخامسة", box=HUBB, center=["file-text", "الإيزي"],
        items=[["id", "الكود الضريبي", "blue"], ["coin-euro", "الدخل", "gold"], ["home", "الكرا", "green"], ["wallet", "الكونطو", "red"]], gap=1.4),
   dict(k="big", text="الوصل", sub="بلا وصل · ما كاين حتى رد", at="والورقة الخامسة", until="ودابا شنو اللي كيرجع"),
   dict(k="vs", at="ودابا شنو اللي كيرجع", until="ونصيحة صغيرة", box=VSB,
        right=dict(title="كيرجع", value="الشهرية", sub="الماكلة · التنبر", icon="check", color="green"),
        left=dict(title="ما كيرجعش", value="التسجيل", sub="قبل وبعد الوقت", icon="x", color="red"), gap=5.0),
   dict(k="people", at="ونصيحة صغيرة", until="وكيفاش خاصك تخلص", box=FULL, people=["hijab"],
        say=[dict(who=0, text="ملف لكل شهر", at=1.5, bg="green")]),
   dict(k="cards", at="وكيفاش خاصك تخلص", until="الكاش ما بقاش", box=WIDE, cols=4,
        cards=[["building-bank", "التحويل", "bonifico"], ["credit-card", "الكارطا", "POS"], ["mail", "البوليتان", "bollettino"], ["receipt", "المنصة", "pagoPA"]], gap=1.6),
   dict(k="warn", text="الكاش ما كيتقبلش · الشهر ما كيرجعش", at="الكاش ما بقاش", until="وزيد: الخلاص", y=600),
   dict(k="people", at="وزيد: الخلاص", until="ودابا، كيفاش تقرا", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="الطلب باسمي", at=1.5, bg="gold"), dict(who=1, text="والخلاص من الكونطو ديالي", at=5.0, bg="red")]),
   dict(k="text", text="كيفاش تقرا الوصل", at="ودابا، كيفاش تقرا", until="واحد: السمية ديال الكريش", y=520, size=96, color=GOLD),
   REC(0, "واحد: السمية ديال الكريش", "جوج: الرقم الضريبي"),
   REC(1, "جوج: الرقم الضريبي", "تلاتة: الكود الضريبي"),
   REC(2, "تلاتة: الكود الضريبي", "ربعة: الشهر"),
   REC(3, "ربعة: الشهر", "خمسة: المبلغ"),
   REC(4, "خمسة: المبلغ", "وستة: السمية"),
   REC(5, "وستة: السمية", "إلى لقيتي شي غلط"),
   dict(k="people", at="إلى لقيتي شي غلط", until="وإلى الكريش عمومي", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="الشهر ناقص", at=1.0, bg="red"), dict(who=1, text="نصلحوه دابا", at=4.0, bg="green")]),
   dict(k="map", at="وإلى الكريش عمومي", until=None, box=BIGMAP, **IT_RM),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الدار فالمغرب والولاد اللي جاو من المغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="المغرب والبونوس", at=0.1, until="الحاجة الأولى"),
   dict(k="map", at="الحاجة الأولى", until="خاصك تصرح بيه", box=BIGMAP, **MED_ONLY),
   dict(k="icons", at="خاصك تصرح بيه", until="مثلا يوسف", box=ICB, cols=2, items=[
     ["home", "الدار ولا الشطر", "gold"], ["wallet", "الكونطو فالمغرب", "blue"]], gap=2.0),
   dict(k="map", at="مثلا يوسف", until="علاش هادشي مهم", box=L_BOX, **MED_CA),
   dict(k="people", at="مثلا يوسف", until="علاش هادشي مهم", box=R_BOX, people=["man"],
        say=[dict(who=0, text="كونطو للصيف", at=1.0, bg="gold")]),
   dict(k="steps", at="علاش هادشي مهم", until="الأحسن: صرح", box=MID, bad=True, steps=[
     ["إيزي غالط", "x"], ["الحد الأدنى", "!"], ["رجوع الفلوس", "x"]], gap=2.5, check_after=999),
   dict(k="people", at="الأحسن: صرح", until="الحاجة التانية", box=FULL, people=["hijab", "office"],
        say=[dict(who=1, text="صرح بكلشي", at=1.0, bg="green")]),
   dict(k="map", at="الحاجة التانية", until="ولكن قبل الطلب", box=BIGMAP, **MED_CA),
   dict(k="steps", at="ولكن قبل الطلب", until="الحاجة التالتة", box=MID, steps=[
     ["الكود الضريبي", "1"], ["الريزيدينسا", "2"], ["الإيزي", "3"], ["الطلب", "4"]], gap=2.0, check_after=999),
   dict(k="vs", at="الحاجة التالتة", until="الحاجة الرابعة", box=VSB,
        right=dict(title="كريش فإيطاليا", value="إيه", sub="مرخص", icon="school", color="green"),
        left=dict(title="الولد فالمغرب", value="لا", sub="ما كاينش بونوس", icon="x", color="red"), gap=3.0),
   dict(k="people", at="الحاجة الرابعة", until="الحاجة الخامسة", box=FULL, people=["hijab", "child"],
        say=[dict(who=0, text="جيت بالفيزا نعاون", at=1.5, bg="gold"), dict(who=0, text="ما كيعطيش البونوس", at=9.0, bg="red")]),
   dict(k="calendar", at="الحاجة الخامسة", until="والحاجة السادسة", box=WIDE, day=11, month="شهور", sub="الحد الأقصى فالعام"),
   dict(k="people", at="والحاجة السادسة", until="ونرجعو للعائلات ديالنا", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="البيرميسو فالتجديد", at=1.0, bg="gold"), dict(who=1, text="خلي وصل البوسطا", at=5.0, bg="green")]),
   dict(k="map", at="ونرجعو للعائلات ديالنا", until="والإيزي ديالها طلع", box=BIGMAP, **MED_ME),
   dict(k="vs", at="والإيزي ديالها طلع", until="والدرس من نادية", box=VSB,
        right=dict(title="الإيزي ديال نادية", value="18.000", sub="مع الشطر ديال مكناس", icon="file-text", color="green"),
        left=dict(title="الحد", value="40.000", sub="البونوس كامل", icon="check", color="gold"), gap=3.0),
   dict(k="people", at="والدرس من نادية", until=None, box=FULL, people=["hijab"],
        say=[dict(who=0, text="صرحت ومرتاحة", at=1.5, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والمدة", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والمدة", at=0.1, until="الخطوة الأولى"),
   dict(k="icons", at="الخطوة الأولى", until="الخطوة التانية", box=ICB, cols=2, items=[
     ["file-text", "الإيزي", "gold"], ["calendar", "جديد فيناير", "blue"]], gap=2.0),
   dict(k="people", at="الخطوة التانية", until="الخطوة التالتة", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="سجلت الولد", at=1.0, bg="green")]),
   dict(k="vs", at="الخطوة التالتة", until="الخطوة الرابعة", box=VSB,
        right=dict(title="الشهر الأول", value="مخلص", sub="بالكارطا ولا التحويل", icon="credit-card", color="green"),
        left=dict(title="الوصل", value="فيدك", sub="باش تحجز", icon="receipt", color="gold"), gap=3.0),
   dict(k="steps", at="الخطوة الرابعة", until="الخطوة الخامسة", box=MID, steps=[
     ["دخل بالسبيد", "1"], ["bonus nido", "2"], ["الولد والكريش", "3"], ["الإيبان والشهور", "4"], ["عاود قرا", "5"]], gap=4.5, check_after=999),
   dict(k="people", at="الخطوة الخامسة", until="الخطوة السادسة", box=FULL, people=["hijab"],
        say=[dict(who=0, text="وصل كل شهر", at=1.0, bg="gold")]),
   dict(k="icons", at="الخطوة السادسة", until="ودابا التواريخ المهمة", box=ICB, cols=2, items=[
     ["clipboard-check", "تقبل؟", "green"], ["coin-euro", "الفلوس دخلو؟", "gold"]], gap=1.5),
   dict(k="calendar", at="ودابا التواريخ المهمة", until="التاني: الوصولات", box=WIDE, day=31, month=12, sub="2026 · آخر أجل للطلب"),
   dict(k="calendar", at="التاني: الوصولات", until="والخبر المزيان", box=WIDE, day=30, month=4, sub="2027 · وصولات 2026"),
   dict(k="steps", at="والخبر المزيان", until="وانتبه: الطلبات", box=MID, steps=[
     ["الطلب مرة وحدة", "1"], ["الشهور كل عام", "2"], ["حتى غشت ديال 3 سنين", "3"]], gap=3.0, check_after=999),
   dict(k="warn", text="بالترتيب ديال الوصول · حتى تسالي الميزانية", at="وانتبه: الطلبات", until="ودابا الحساب ديال نادية", y=600),
   dict(k="map", at="ودابا الحساب ديال نادية", until="الكريش كيسوا ربعمية", box=L_BOX, **N_BO),
   dict(k="people", at="ودابا الحساب ديال نادية", until="الكريش كيسوا ربعمية", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="تزاد فـ2025", at=1.0, bg="gold")]),
   dict(k="rows", at="الكريش كيسوا ربعمية", until="على حداش ديال الشهور", y=250, gap=130, size=48, rows=[
     ("الكريش فالشهر", "400,00 €", "الكريش كيسوا ربعمية"), ("الإينبس كيرجع", "327,27 €", "الإينبس كيرجع ليها"),
     ("كيبقى عليها", "72,73 €", "يعني كيبقى عليها"),
   ]),
   dict(k="bars", at="على حداش ديال الشهور", until="والولد ديال نادية", box=BARB, bars=[
     ["الكريش فالعام", 4400, "4.400 €", "red"], ["الإينبس", 3600, "3.600 €", "green"], ["كيبقى عليها", 800, "800 €", "gold"]], gap=3.0),
   dict(k="steps", at="والولد ديال نادية", until="وشحال كيسوا الطلب", box=MID, steps=[
     ["الزيادة", "03/2025"], ["3 سنين", "03/2028"], ["آخر الطلب", "08/2028"]], gap=3.0, check_after=999),
   dict(k="big", text="0 €", sub="الطلب فالموقع ديال الإينبس", at="وشحال كيسوا الطلب", until="وشحال كتاخد المدة"),
   dict(k="people", at="وشحال كتاخد المدة", until=None, box=FULL, people=["woman", "man"],
        say=[dict(who=0, text="من بعد الخلاص", at=1.5, bg="gold"), dict(who=1, text="وصل كل شهر", at=12.0, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="الحالة الأولى"),
   dict(k="map", at="الحالة الأولى", until="ولكن الكريش ديال البنت", box=L_BOX, **N_TO),
   dict(k="people", at="الحالة الأولى", until="ولكن الكريش ديال البنت", box=R_BOX, people=["man", "girl"],
        say=[dict(who=0, text="الإيزي 30.000", at=2.0, bg="gold")]),
   dict(k="vs", at="ولكن الكريش ديال البنت", until="الحالة التانية", box=VSB,
        right=dict(title="الحق ديالو", value="227 €", sub="فالشهر", icon="building-bank", color="gold"),
        left=dict(title="كيرجع ليه", value="200 €", sub="قد الكريش", icon="receipt", color="green"), gap=3.0),
   dict(k="map", at="الحالة التانية", until="ولكن الإيزي ديال كريم", box=L_BOX, **N_MI),
   dict(k="people", at="الحالة التانية", until="ولكن الإيزي ديال كريم", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="ستمية أورو الكريش", at=1.5, bg="red")]),
   dict(k="bars", at="ولكن الإيزي ديال كريم", until="الحالة التالتة", box=BARB, bars=[
     ["بلا إيزي", 136, "136 €", "red"], ["مع الإيزي", 327, "327 €", "green"]], gap=3.0),
   dict(k="map", at="الحالة التالتة", until="خديجة خاصها تصيفط", box=L_BOX, **N_BS),
   dict(k="people", at="الحالة التالتة", until="خديجة خاصها تصيفط", box=R_BOX, people=["woman"],
        say=[dict(who=0, text="شتنبر حتى دجنبر", at=3.0, bg="gold")]),
   dict(k="rows", at="خديجة خاصها تصيفط", until="الحالة الرابعة", y=250, gap=130, size=48, rows=[
     ("الطلب قبل", "31/12/2026", "خديجة خاصها تصيفط"), ("الوصولات قبل", "30/04/2027", "والوصولات ديال"),
     ("4 شهور · تقريبا", "1.309 €", "على أربعة ديال الشهور"),
   ]),
   dict(k="map", at="الحالة الرابعة", until="فهاد الحالة كاين", box=BIGMAP, **N_PD),
   dict(k="people", at="فهاد الحالة كاين", until="الحالة الخامسة", box=FULL, people=["hijab", "doctor"],
        say=[dict(who=1, text="شهادة طبيب الأطفال", at=4.0, bg="blue"), dict(who=0, text="المساعدة فالدار", at=9.0, bg="green")]),
   dict(k="cards", at="الحالة الخامسة", until="الحالة السادسة", box=WIDE, cols=2,
        cards=[["user", "الولد الأول", "domanda 1"], ["user", "الولد التاني", "domanda 2"]], gap=2.0),
   dict(k="icons", at="الحالة السادسة", until="الحالة السابعة", box=ICB, cols=2, items=[
     ["building-factory", "كريش الشركة", "blue"], ["report-money", "البولتان", "gold"]], gap=2.0),
   dict(k="icons", at="الحالة السابعة", until="الحالة التامنة", box=ICB, cols=2, items=[
     ["building-bank", "الكوموني", "blue"], ["receipt", "الإشعار والوصل", "green"]], gap=2.0),
   dict(k="people", at="الحالة التامنة", until="الحالة التاسعة", box=FULL, people=["man", "woman"],
        say=[dict(who=1, text="أنا اللي كنخلص", at=1.5, bg="gold")]),
   dict(k="people", at="الحالة التاسعة", until="الحالة العاشرة", box=FULL, people=["woman", "child"],
        say=[dict(who=0, text="نفس الشروط", at=1.5, bg="green")]),
   dict(k="vs", at="الحالة العاشرة", until=None, box=VSB,
        right=dict(title="البونوس ديال الكريش", value="طلب جديد", sub="لكل ولد", icon="school", color="green"),
        left=dict(title="بونوس الزيادة", value="1.000 €", sub="120 يوم", icon="heart", color="gold"), gap=5.0),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء اللي كتضيع الفلوس", at=0.1, until="الغلط الأول"),
   dict(k="calendar", at="الغلط الأول", until="الغلط التاني", box=WIDE, day=31, month=12, sub="ما تسناش يناير"),
   dict(k="vs", at="الغلط التاني", until="الغلط التالت", box=VSB,
        right=dict(title="الكارطا", value="كيرجع", sub="ولا التحويل", icon="credit-card", color="green"),
        left=dict(title="الكاش", value="ما كيرجعش", sub="", icon="cash", color="red"), gap=2.0),
   dict(k="people", at="الغلط التالت", until="الغلط الرابع", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="الطلب باسمي", at=1.0, bg="gold"), dict(who=1, text="وخلصت أنا", at=4.0, bg="red")]),
   dict(k="steps", at="الغلط الرابع", until="الغلط الخامس", box=MID, bad=True, steps=[
     ["بلا الشهر", "x"], ["بلا الكود ديال الولد", "x"], ["بلا رقم الكريش", "x"]], gap=2.0, check_after=999),
   dict(k="people", at="الغلط الخامس", until="الغلط السادس", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="عندكم الترخيص؟", at=1.0, bg="gold")]),
   dict(k="bars", at="الغلط السادس", until="الغلط السابع", box=BARB, bars=[
     ["كريم بلا إيزي", 1500, "1.500 €", "red"], ["مع الإيزي", 3600, "3.600 €", "green"]], gap=2.0),
   dict(k="calendar", at="الغلط السابع", until="الغلط التامن", box=WIDE, day=1, month=1, sub="2027 · إيزي جديد"),
   dict(k="calendar", at="الغلط التامن", until="الغلط التاسع", box=WIDE, day=30, month=4, sub="آخر أجل للوصولات"),
   dict(k="people", at="الغلط التاسع", until="الغلط العاشر", box=FULL, people=["hijab"],
        say=[dict(who=0, text="الشهور ديال 2027؟", at=1.0, bg="gold")]),
   dict(k="icons", at="الغلط العاشر", until="وغلط آخر صغير", box=ICB, cols=2, items=[
     ["x", "التسجيل", "red"], ["x", "قبل وبعد الوقت", "red"]], gap=1.5),
   dict(k="icons", at="وغلط آخر صغير", until="والغلط الأخير", box=ICB, cols=2, items=[
     ["building-bank", "الإيبان", "blue"], ["user", "باسمك", "green"]], gap=1.5),
   dict(k="people", at="والغلط الأخير", until="والغلط الحداش", box=FULL, people=["woman"],
        say=[dict(who=0, text="نحسب الشهور", at=1.5, bg="green")]),
   dict(k="people", at="والغلط الحداش", until="ودابا، إلى مشا الأمر خايب", box=FULL, people=["office", "man"],
        say=[dict(who=0, text="خلصني ونضمن ليك", at=1.0, bg="red"), dict(who=1, text="لا، الطلب بلا خلاص", at=5.0, bg="green")]),
   dict(k="hub", at="ودابا، إلى مشا الأمر خايب", until="إلى الإينبس عطاك غير", box=HUBB, center=["tool", "ترفض شهر؟"],
        items=[["file-text", "شوف السبب", "gold"], ["receipt", "صلح الوصل", "green"], ["calendar", "قبل الأجل", "blue"], ["users", "الباترونا", "gold"]], gap=1.5),
   dict(k="steps", at="إلى الإينبس عطاك غير", until="إلى الطلب ترفض كامل", box=MID, steps=[
     ["شوف الإيزي", "1"], ["دير واحد صحيح", "2"], ["ما تسناش", "3"]], gap=2.5, check_after=999),
   dict(k="icons", at="إلى الطلب ترفض كامل", until="وإلى الفلوس تعطلو", box=ICB, cols=2, items=[
     ["users", "الباترونا", "blue"], ["scale", "المراجعة", "gold"]], gap=1.5),
   dict(k="people", at="وإلى الفلوس تعطلو", until=None, box=FULL, people=["man", "clerk"],
        say=[dict(who=1, text="خلي نسخة من كل وصل", at=3.0, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من سعاد"),
   dict(k="people", at="السؤال الأول، من سعاد", until="السؤال التاني، من مراد", box=FULL, people=["hijab"],
        say=[dict(who=0, text="بيرميسو العائلة؟", at=1.5, bg="gold"), dict(who=0, text="إيه، كيصلح", at=7.0, bg="green")]),
   dict(k="people", at="السؤال التاني، من مراد", until="السؤال التالت، من هند", box=FULL, people=["man"],
        say=[dict(who=0, text="أنا اللي كنخلص", at=1.5, bg="gold")]),
   dict(k="people", at="السؤال التالت، من هند", until="السؤال الرابع، من عادل", box=FULL, people=["woman", "child"],
        say=[dict(who=0, text="كمل تلت سنين", at=1.5, bg="gold")]),
   dict(k="vs", at="السؤال الرابع، من عادل", until="السؤال الخامس، من فاطمة", box=VSB,
        right=dict(title="الأسينيو أونيكو", value="إيه", sub="", icon="coin-euro", color="green"),
        left=dict(title="بونوس الكريش", value="إيه", sub="الجوج مع بعض", icon="school", color="green"), gap=2.0),
   dict(k="people", at="السؤال الخامس، من فاطمة", until="السؤال السادس، من إلياس", box=FULL, people=["hijab", "office"],
        say=[dict(who=0, text="الخصم فالضرائب؟", at=1.5, bg="gold"), dict(who=1, text="سولي الكاف", at=8.0, bg="blue")]),
   dict(k="people", at="السؤال السادس، من إلياس", until="السؤال السابع، من سناء", box=FULL, people=["man", "clerk"],
        say=[dict(who=1, text="خلص بالكاش", at=1.0, bg="red"), dict(who=0, text="لا، بالكارطا", at=5.0, bg="green")]),
   dict(k="cards", at="السؤال السابع، من سناء", until="السؤال التامن، من رشيد", box=WIDE, cols=2,
        cards=[["user", "الولد 1", "domanda"], ["user", "الولد 2", "domanda"]], gap=2.0),
   dict(k="people", at="السؤال التامن، من رشيد", until="السؤال التاسع، من زينب", box=FULL, people=["worker"],
        say=[dict(who=0, text="البيرميسو فالتجديد", at=1.5, bg="gold")]),
   dict(k="vs", at="السؤال التاسع، من زينب", until="السؤال العاشر، من عبد الله", box=VSB,
        right=dict(title="بونوس الكريش", value="قانون", sub="2026", icon="check", color="green"),
        left=dict(title="بون البيبي سيتر", value="مشروع", sub="2027 · ماشي قانون", icon="scale", color="gold"), gap=4.0),
   dict(k="map", at="السؤال العاشر، من عبد الله", until="السؤال الحداش، من نوال", box=BIGMAP, **MED_CA),
   dict(k="people", at="السؤال الحداش، من نوال", until="السؤال الطناش، من حمزة", box=FULL, people=["girl", "clerk"],
        say=[dict(who=0, text="بلا ترخيص؟", at=1.5, bg="red")]),
   dict(k="steps", at="السؤال الطناش، من حمزة", until="السؤال التلطاش، من ليلى", box=MID, steps=[
     ["خلص الشهر", "1"], ["حط الوصل", "2"], ["الإينبس يرجع", "3"]], gap=2.0, check_after=999),
   dict(k="people", at="السؤال التلطاش، من ليلى", until="وإلى عندك سؤال آخر", box=FULL, people=["woman"],
        say=[dict(who=0, text="الماكلة داخلة؟", at=1.5, bg="gold"), dict(who=0, text="إيه", at=5.0, bg="green")]),
   dict(k="people", at="وإلى عندك سؤال آخر", until=None, box=FULL, people=["hijab", "man"],
        say=[dict(who=0, text="كتب فالكومونتير", at=0.8, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="قبل ما تصيفط الطلب"),
   dict(k="people", at="قبل ما تصيفط الطلب", until="واحد: شوف الولد", box=FULL, people=["man", "hijab"],
        say=[dict(who=1, text="اللائحة ديالي", at=1.0, bg="gold")]),
   dict(k="rows", at="واحد: شوف الولد", until="ستة: شوف الوصل", y=210, gap=110, size=42, rows=[
     ("الولد تحت 3 سنين", "1", "واحد: شوف الولد"),
     ("البيرميسو", "2", "جوج: شوف البيرميسو"),
     ("الإيزي · الدار فالمغرب", "3", "تلاتة: دير الإيزي"),
     ("الترخيص ديال الكريش", "4", "ربعة: سول الكريش"),
     ("خلص بلا كاش", "5", "خمسة: خلص"),
   ]),
   dict(k="rows", at="ستة: شوف الوصل", until="ونعاودو العائلات ديالنا", y=210, gap=110, size=42, rows=[
     ("الوصل كامل", "6", "ستة: شوف الوصل"),
     ("الطلب قبل 31/12", "7", "سبعة: صيفط الطلب"),
     ("الوصولات قبل 30/4", "8", "تمنية: حط الوصولات"),
     ("الإيزي فيناير", "9", "تسعة: فيناير"),
     ("تبع الطلب", "10", "وعشرة: تبع"),
   ]),
   dict(k="map", at="ونعاودو العائلات ديالنا", until="يوسف فـطورينو", box=L_BOX, **N_BO),
   dict(k="people", at="ونعاودو العائلات ديالنا", until="يوسف فـطورينو", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="3.600 فالعام", at=2.0, bg="green")]),
   dict(k="map", at="يوسف فـطورينو", until="كريم فـميلانو", box=L_BOX, **N_TO),
   dict(k="people", at="يوسف فـطورينو", until="كريم فـميلانو", box=R_BOX, people=["man"],
        say=[dict(who=0, text="200 فالشهر", at=1.0, bg="green")]),
   dict(k="map", at="كريم فـميلانو", until="وخديجة فـبريشا", box=L_BOX, **N_MI),
   dict(k="people", at="كريم فـميلانو", until="وخديجة فـبريشا", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="الإيزي دابا", at=1.0, bg="gold")]),
   dict(k="map", at="وخديجة فـبريشا", until="ونعاودو الأرقام المهمة", box=L_BOX, **N_BS),
   dict(k="people", at="وخديجة فـبريشا", until="ونعاودو الأرقام المهمة", box=R_BOX, people=["woman"],
        say=[dict(who=0, text="قبل آخر دجنبر", at=1.0, bg="red")]),
   dict(k="cards", at="ونعاودو الأرقام المهمة", until="وتلاتة ديال النصائح", box=WIDE, cols=3,
        cards=[["coin-euro", "من 2024", "3.600 €"], ["coin-euro", "قبل 2024", "3.000 / 2.500 €"], ["file-text", "بلا إيزي", "1.500 €"],
               ["calendar", "الشهور", "11"], ["clock", "الطلب", "31/12/2026"], ["receipt", "الوصولات", "30/04/2027"]], gap=3.0),
   dict(k="hub", at="وتلاتة ديال النصائح", until="وإلى بغيتي تبدا", box=HUBB, center=["clipboard-check", "النصائح"],
        items=[["file-text", "الإيزي", "gold"], ["receipt", "الوصل الكامل", "green"], ["users", "الباترونا", "blue"], ["calendar", "فالوقت", "red"]], gap=3.0),
   dict(k="steps", at="وإلى بغيتي تبدا", until="وتذكر بلي القواعد", box=MID, steps=[
     ["اليوم: الشروط", "1"], ["السيمانة: الوصولات", "2"], ["قبل 31/12: الطلب", "3"], ["يناير: الإيزي", "4"]], gap=4.0, check_after=999),
   dict(k="warn", text="القواعد كتبدل · شوف الموقع ديال الإينبس", at="وتذكر بلي القواعد", until="وكلمة أخيرة", y=600),
   dict(k="big", text="حق ديالك", sub="ماشي صدقة · إلى كانت الشروط كاملة", at="وكلمة أخيرة", until="ونتا، عندك ولد"),
   dict(k="people", at="ونتا، عندك ولد", until="سيفي هاد الفيديو", box=FULL, people=["man", "woman"],
        say=[dict(who=0, text="طلبت", at=1.0, bg="green"), dict(who=1, text="باقي", at=2.5, bg="gold")]),
   dict(k="people", at="سيفي هاد الفيديو", until="وابوني فالقناة", box=FULL, people=["girl", "hijab"],
        say=[dict(who=1, text="صيفطو لعائلة", at=1.0, bg="gold")]),
   dict(k="cta", at="وابوني فالقناة", text="ابوني فالقناة", sub="كل نهار دليل مفيد للمغاربة فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("البونوس ديال الكريش", (236, 196, 96)), "حتى 3.600 أورو فالعام", "الطلب قبل 31 دجنبر"],
  num="327 €", numsub="حتى · فالشهر",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
