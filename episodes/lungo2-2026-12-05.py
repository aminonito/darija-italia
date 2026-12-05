import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-05-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-05-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-05-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · InformazioneFiscale · LeggiOggi · Edotto 18/3/2026"
S_REQ = "InformazioneFiscale (disoccupazione agricola) · LeggiOggi 22/8/2025 · Edotto 18/3/2026 · PartitaIva.it · calcoli nostri"
S_DOC = "InformazioneFiscale · LeggiOggi · Edotto 18/3/2026 · Money.it · PartitaIva.it (canali, IBAN)"
S_MA = "D.Lgs. 286/1998 art. 25 (Brocardi agg. 31/10/2026) · InformazioneFiscale · PartitaIva.it · LeggiOggi · Edotto"
S_PASSI = "InformazioneFiscale · LeggiOggi 22/8/2025 · Edotto 18/3/2026 · PartitaIva.it · esempi e calcoli nostri"
S_CASI = "InformazioneFiscale · Edotto 18/3/2026 · Fiscal Focus 30/3/2026 · LeggiOggi · Money.it"
S_ERR = "InformazioneFiscale · LeggiOggi · Edotto 18/3/2026 · PartitaIva.it · Money.it"
S_QA = "Fonti dei capitoli 02-07 · InformazioneFiscale · LeggiOggi · Edotto · art. 25 TUI"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_BM = dict(view="med", hl=["ITA", "MAR"], route=["Beni Mellal", "Napoli", "plane"], pins=["Beni Mellal", "Napoli"], labels=False)
MED_CA = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Verona", "plane"], pins=["Casablanca", "Verona"], labels=False)
MED_ONLY = dict(view="med", hl=["ITA", "MAR"], pins=["Casablanca"], labels=False)
MED_SUM = dict(view="med", hl=["ITA", "MAR"], route=["Napoli", "Casablanca", "plane"], pins=["Casablanca", "Napoli"], labels=False)
S_SA = dict(view="south", pins=["Salerno"], labels=False)
S_BA = dict(view="south", pins=["Bari"], labels=False)
S_CT = dict(view="south", pins=["Catania"], labels=False)
N_VR = dict(view="north", pins=["Verona"], labels=False)
IT_4 = dict(view="italy", pins=["Verona", "Salerno", "Bari", "Catania"], labels=False)

DOC_ROWS = ["QUALIFICA (OTD / OTI)", "GIORNATE LAVORATE", "RETRIBUZIONE", "CONTRIBUTI INPS", "NETTO"]
DOC_TAGS = ["05 · QUALIFICA", "04 · GIORNATE", "03 · RETRIBUZIONE", "02 · CONTRIBUTI", "01 · NETTO"]
def PAY(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="BUSTA PAGA · OPERAIO AGRICOLO", rows=DOC_ROWS,
                focus=focus, tag=DOC_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · شكون عندو الحق", src=S_HOME, items=[
   dict(k="head", text="الشوماج ديال الفلاحة", at=0.2, until="إلى ما زال ما مشترك", sub="Disoccupazione agricola · guida pratica"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شكون خاصو يشوف", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   PPL("شكون خاصو يشوف", "هاد الفلوس ممكن تكون", ["farmer", "worker", "hijab"], [(0, "خدمت 120 نهار", 0.8, "blue"), (2, "عندي الحق؟", 3.5, "gold")]),
   dict(k="hub", at="هاد الفلوس ممكن تكون", until="أول حاجة خاصك تعرف", box=HUBB, center=["tractor", "الفلاحة"],
        items=[["shopping-cart", "الخضرة", "green"], ["heart", "الفواكه", "red"], ["home", "السيرا", "blue"], ["truck", "الجني", "gold"]], gap=0.8),
   dict(k="vs", at="أول حاجة خاصك تعرف", until="والأجل مهم بزاف", box=VSB,
        right=dict(title="الفابريكا · البني", value="NASpI", sub="كل شهر", icon="building-factory", color="blue"),
        left=dict(title="الفلاحة", value="DS agricola", sub="مرة وحدة", icon="tractor", color="green"), gap=3.5),
   dict(k="calendar", at="والأجل مهم بزاف", until="يعني على الخدمة ديال هاد العام", box=WIDE, day=1, month=1, sub="كيبدا الطلب"),
   dict(k="calendar", at="يعني على الخدمة ديال هاد العام", until="وشحال كتشد؟", box=WIDE, day=31, month=3, sub="آخر أجل · من بعدو كيضيع الحق"),
   dict(k="big", text="40%", sub="من الأجرة ديال المرجع · الوقت المحدود", at="وشحال كتشد؟", until="وشكون اللي عندو الحق؟"),
   dict(k="cards", at="وشكون اللي عندو الحق؟", until="باش يكون الكلام واضح", box=WIDE, cols=3,
        cards=[["user", "الوقت المحدود", "OTD"], ["briefcase", "الوقت غير المحدود", "OTI"], ["x", "الموسمي من برا", "stagionale"]], gap=2.0),
   dict(k="map", at="باش يكون الكلام واضح", until="يوسف فـسالرنو", box=BIGMAP, **IT_4),
   *PAIR(S_SA, "يوسف فـسالرنو", "خديجة فـفيرونا", "farmer", "يوسف · سالرنو"),
   *PAIR(N_VR, "خديجة فـفيرونا", "حميد فـباري", "hijab", "خديجة · فيرونا", "green"),
   *PAIR(S_BA, "حميد فـباري", "رشيد، جا من بني ملال", "worker", "حميد · باري", "blue"),
   dict(k="map", at="رشيد، جا من بني ملال", until="ومصطفى فـكاطانيا", box=BIGMAP, **MED_BM),
   *PAIR(S_CT, "ومصطفى فـكاطانيا", "فهاد الدليل غادي نشوفو", "man", "مصطفى · كاطانيا", "green"),
   dict(k="steps", at="فهاد الدليل غادي نشوفو", until="الرابع، المغرب", box=MID, steps=[
     ["شكون عندو الحق", "01"], ["الشروط", "02"], ["الوراق والبوسطا باي", "03"]], gap=2.5, check_after=999),
   dict(k="map", at="الرابع، المغرب", until="الخامس، الخطوات", box=BIGMAP, **MED_ONLY),
   dict(k="steps", at="الخامس، الخطوات", until="وقبل ما نبداو", box=MID, steps=[
     ["الحساب", "05"], ["حالات خاصة", "06"], ["الأخطاء", "07"], ["سؤال وجواب", "08"], ["اللائحة", "09"]], gap=1.6, check_after=999),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية", at="وقبل ما نبداو", until="التانية: سيفي", y=600),
   PPL("التانية: سيفي", None, ["girl", "elder"], [(0, "سيفي الفيديو", 0.8, "green"), (1, "حتى ليناير", 2.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط", at=0.1, until="الشرط الأول"),
   dict(k="hub", at="الشرط الأول", until="شكون كيدخل؟", box=HUBB, center=["clipboard-check", "3 شروط"],
        items=[["file-text", "اللوائح", "gold"], ["clock", "جوج سنين", "blue"], ["calendar", "102 نهار", "green"]], gap=0.6),
   dict(k="text", text="Elenchi nominativi · INPS", at="الإيلينكي نوميناتيفي", until="شكون كيدخل؟", y=880, size=44),
   dict(k="cards", at="شكون كيدخل؟", until="وخلي فبالك: من", box=WIDE, cols=4,
        cards=[["user", "الوقت المحدود", "OTD"], ["briefcase", "غير المحدود", "OTI"], ["users", "الكولوني", "coloni"], ["tractor", "الفلاحة الصغار", "51 gg"]], gap=2.2),
   dict(k="vs", at="وخلي فبالك: من", until="الشرط التاني: الأقدمية", box=VSB,
        right=dict(title="الكوبيراتيفات", value="NASpI", sub="OTI · dal 2022", icon="building-factory", color="blue"),
        left=dict(title="الفيرمة", value="DS agricola", sub="OTD / OTI", icon="tractor", color="green"), gap=2.5),
   dict(k="big", text="2", sub="سنين ديال التأمين ضد البطالة", at="الشرط التاني: الأقدمية", until="مثال: خديجة بدات"),
   *PAIR(N_VR, "مثال: خديجة بدات", "الشرط التالت، وهو الأهم", "hijab", "تلت سنين فاللوائح", "green"),
   dict(k="big", text="102", sub="نهار فجوج سنين", at="الشرط التالت، وهو الأهم", until="نحسبو مع يوسف"),
   dict(k="bars", at="نحسبو مع يوسف", until="خديجة فـفيرونا: خمسين", box=BARB,
        bars=[["العام اللي فات", 90, "90", "blue"], ["هاد العام", 120, "120", "green"], ["المجموع", 210, "210", "gold"]]),
   dict(k="bars", at="خديجة فـفيرونا: خمسين", until="حميد فـباري: خمسة", box=BARB,
        bars=[["العام اللي فات", 50, "50", "blue"], ["هاد العام", 60, "60", "green"], ["المجموع", 110, "110", "gold"]]),
   *PAIR(S_BA, "حميد فـباري: خمسة", "وهنا نقطة مهمة بزاف", "worker", "95 · ناقصين 7", "red"),
   dict(k="warn", text="الخدمة فالنوار · ما كاينش عند الإينبس", at="وهنا نقطة مهمة بزاف", until="وواش الخدمة اللي ماشي فلاحية", y=600),
   dict(k="icons", at="وواش الخدمة اللي ماشي فلاحية", until="وشكون ما عندوش الحق؟", box=ICB, cols=3,
        items=[["building-factory", "خدمة أخرى · قليلة", "blue"], ["heart", "الكونجي ديال الولادة", "green"], ["users", "كونجي الوالدين", "green"]], gap=2.5),
   dict(k="steps", at="وشكون ما عندوش الحق؟", until="إذن عاود معايا", box=MID, bad=True, steps=[
     ["بانسيون من 1 يناير", ""], ["استقالة بلا سبب", ""], ["مستقل · سول الباترونا", ""], ["البيرميسو الموسمي", ""]], gap=2.8, check_after=0.6),
   dict(k="cards", at="إذن عاود معايا", until=None, box=WIDE, cols=3,
        cards=[["file-text", "اللوائح", "elenchi"], ["clock", "التأمين", "2 anni"], ["calendar", "الأيام", "102"]], gap=1.5),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق والطلب", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق والطلب", at=0.1, until="أولا، الهوية الرقمية"),
   dict(k="icons", at="أولا، الهوية الرقمية", until="رابعا، الإيبان", box=ICB, cols=3,
        items=[["key", "السبيد · الكارطا", "blue"], ["id", "الكود فيسكال", "blue"], ["certificate", "البيرميسو", "gold"]], gap=3.0),
   dict(k="vs", at="رابعا، الإيبان", until="والخلاص يقدر يجي", box=VSB,
        right=dict(title="باسمك", value="IBAN", sub="ولا باسمك مع شي واحد", icon="building-bank", color="green"),
        left=dict(title="ديال الخو ولا الصاحب", value="لا", sub="ما كيصلحش", icon="x", color="red"), gap=3.0),
   dict(k="cards", at="والخلاص يقدر يجي", until="خامسا، البوسطا باي", box=WIDE, cols=4,
        cards=[["building-bank", "البنكة", "conto"], ["mailbox", "البوسطا", "conto"], ["credit-card", "الكارطا", "IBAN"], ["mail", "المكتب", "Poste"]], gap=1.5),
   dict(k="hub", at="وفين كيتدار الطلب؟", until="ودابا، الجزء العملي", box=HUBB, center=["file-text", "الطلب"],
        items=[["world", "الموقع", "blue"], ["phone", "803 164", "gold"], ["users", "الباترونا", "green"]], gap=2.5),
   dict(k="text", text="803 164 · fisso  |  06 164 164 · cellulare", at="من البورطابل، وهنا", until="والتالتة، والأسهل", y=880, size=44),
   dict(k="text", text="شد البوسطا باي · 5 ديال الحوايج", at="ودابا، الجزء العملي", until="الأولى: الكواليفيكا", y=500, size=64),
   PAY(0, "الأولى: الكواليفيكا", "التانية: الجورناطي"),
   PAY(1, "التانية: الجورناطي", "التالتة: الأجرة"),
   PAY(2, "التالتة: الأجرة", "الرابعة: الكونتريبوتي"),
   PAY(3, "الرابعة: الكونتريبوتي", "والخامسة: النيتو"),
   PAY(4, "والخامسة: النيتو", "إلى لقيتي الأيام"),
   *PAIR(N_VR, "إلى لقيتي الأيام", "وخد الموعد مع الباترونا", "hijab", "الأيام ناقصين؟", "red"),
   dict(k="calendar", at="وخد الموعد مع الباترونا", until="ونصيحة: جمع", box=WIDE, day=2, month=1, sub="الموعد مع الباترونا"),
   dict(k="icons", at="ونصيحة: جمع", until="وواحد السؤال كيتعاود", box=ICB, cols=3,
        items=[["receipt", "البوسطا باي", "gold"], ["camera", "صور بالتيليفون", "blue"], ["file-text", "ملف واحد", "green"]], gap=1.5),
   PPL("وواحد السؤال كيتعاود", "ونصيحة أخيرة فهاد الفصل", ["worker", "clerk"], [(0, "واش خاصني الكونطرا؟", 0.6, "blue"), (1, "إيه · هو الدليل", 3.0, "green")]),
   dict(k="steps", at="ونصيحة أخيرة فهاد الفصل", until=None, box=MID, steps=[
     ["دخل للموقع", "1"], ["جرب السبيد", "2"], ["شوف التيليفون", "3"]], gap=2.5, check_after=1.0),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · المغرب والبيرميسو", src=S_MA, items=[
   dict(k="chapter", num="04", title="المغرب والبيرميسو", at=0.1, until="بزاف ديال الخدامة الفلاحيين"),
   dict(k="map", at="بزاف ديال الخدامة الفلاحيين", until="السؤال الأول: نقدر", box=BIGMAP, **MED_CA),
   PPL("السؤال الأول: نقدر", "وقبل ما تسافر", ["man", "hijab"], [(0, "نطلب من المغرب؟", 0.6, "blue"), (1, "أونلاين · بالسبيد", 3.0, "green")]),
   dict(k="steps", at="وقبل ما تسافر", until="السؤال التاني: الفلوس", box=MID, steps=[
     ["دوز عند الباترونا", "1"], ["خلي نسخة ديال الوراق", "2"], ["قبل 31 مارس", "3"]], gap=2.5, check_after=999),
   dict(k="map", at="السؤال التاني: الفلوس", until="السؤال التالت", box=BIGMAP, **MED_SUM),
   dict(k="text", text="الإيبان باسمك · من بعد قارن الثمن والصرف", at="إلى بغيتي تصيفط", until="السؤال التالت", y=880, size=44),
   dict(k="vs", at="السؤال التالت", until="السؤال الرابع", box=VSB,
        right=dict(title="عطلة عادية", value="سول", sub="الباترونا", icon="luggage", color="gold"),
        left=dict(title="رجوع نهائي", value="لا", sub="espatrio definitivo", icon="plane", color="red"), gap=3.0),
   PPL("السؤال الرابع", "تسعين نهار قبل", ["clerk", "man"], [(1, "الشوماج ماشي بيرميسو", 1.5, "red")]),
   dict(k="calendar", at="تسعين نهار قبل", until="وإلى سافرتي للمغرب", box=WIDE, day=90, month="نهار", sub="التجديد قبل ما يسالي"),
   dict(k="map", at="وإلى سافرتي للمغرب", until="السؤال الخامس", box=BIGMAP, **MED_ONLY),
   dict(k="text", text="الريسيفوتا · طيارة مباشرة · بلا توقف فأوروبا", at="السفر خاصو يكون مباشر", until="السؤال الخامس", y=880, size=44),
   dict(k="map", at="السؤال الخامس", until="القانون ديال الهجرة", box=BIGMAP, **MED_BM),
   dict(k="big", text="art. 25", sub="D.Lgs. 286/1998 · الخدمة الموسمية", at="القانون ديال الهجرة", until="عندو التأمين ديال البانسيون"),
   dict(k="hub", at="عندو التأمين ديال البانسيون", until="ولكن الكونتريبوتي ديال البطالة", box=HUBB, center=["user", "الموسمي"],
        items=[["coin-euro", "البانسيون", "green"], ["tool", "الحوادث", "green"], ["stethoscope", "المرض", "green"], ["heart", "الولادة", "green"]], gap=0.9),
   dict(k="vs", at="ولكن الكونتريبوتي ديال البطالة", until="وما يخلص حتى واحد", box=VSB,
        right=dict(title="الشوماج للخدام", value="لا", sub="DS agricola", icon="x", color="red"),
        left=dict(title="صندوق المساعدات", value="INPS", sub="contributo sostitutivo", icon="building-bank", color="blue"), gap=4.0),
   dict(k="warn", text="ما تخلص حتى واحد كيوعدك بالشوماج", at="وما يخلص حتى واحد", until="ولكن إلى رشيد من بعد", y=600),
   PPL("ولكن إلى رشيد من بعد", "السؤال السادس", ["worker", "clerk"], [(0, "تبدل ليا البيرميسو", 0.8, "blue"), (1, "سول الباترونا", 3.5, "green")]),
   PPL("السؤال السادس", "وواحد النصيحة", ["man", "child"], [(0, "الولاد كيزيدو؟", 0.6, "blue")]),
   dict(k="text", text="الأجرة × الأيام · ماشي عدد الولاد", at="الشوماج كيتحسب على الأجرة", until="وواحد النصيحة", y=880, size=44),
   dict(k="warn", text="خلاص مرة وحدة · ماشي كل شهر", at="وواحد النصيحة", until="ونديرو مثال ديال السفر", y=600),
   *PAIR(MED_CA, "ونديرو مثال ديال السفر", "ولو ما تفاهماتش", "hijab", "فالمغرب حتى فبراير"),
   dict(k="bars", at="ولو ما تفاهماتش", until="وحاجة أخرى: البوسطا", box=BARB,
        bars=[["من 10 فبراير حتى 31 مارس", 49, "49 نهار", "gold"]]),
   PPL("وحاجة أخرى: البوسطا", None, ["elder", "girl"], [(1, "نشوف ليك البوسطا", 1.5, "green")]),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والحساب", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والحساب", at=0.1, until="الخطوة الأولى"),
   dict(k="steps", at="الخطوة الأولى", until="ودابا الحساب", box=MID, steps=[
     ["جمع البوسطا باي", "دجنبر"], ["دير الطلب", "يناير"], ["الإينبس كتدرس", "..."], ["الخلاص مرة وحدة", "€"]], gap=4.5, check_after=999),
   dict(k="vs", at="ودابا الحساب", until="والأجرة ديال المرجع", box=VSB,
        right=dict(title="الوقت المحدود", value="40%", sub="9% · حتى 150 نهار", icon="user", color="green"),
        left=dict(title="غير المحدود", value="30%", sub="بلا 9%", icon="briefcase", color="blue"), gap=6.0),
   dict(k="warn", text="الأرقام ديال الأجرة غير مثال · شوف البوسطا باي ديالك", at="والأجرة ديال المرجع", until="يوسف فـسالرنو: مية", y=600),
   *PAIR(S_SA, "يوسف فـسالرنو: مية", "ستين ضرب أربعين", "farmer", "60 € للنهار · مثال"),
   dict(k="rows", at="ستين ضرب أربعين", until="خديجة فـفيرونا: ستين", y=260, gap=120, size=46, rows=[
     ("الأجرة فالمثال", "60 €", "ستين ضرب أربعين"), ("40%", "24 €", "كيعطي أربعة وعشرين"), ("× 120 نهار", "2.880 €", "ضرب مية وعشرين نهار")]),
   dict(k="text", text="قبل الاقتطاعات", at="ألفين وتمن مية وتمانين أورو", until="خديجة فـفيرونا: ستين", y=880, size=44),
   *PAIR(N_VR, "خديجة فـفيرونا: ستين", "ضرب ستين: ألف", "hijab", "55 € للنهار · مثال", "green"),
   dict(k="big", text="1.320 €", sub="60 نهار × 22 € · قبل الاقتطاعات", at="ضرب ستين: ألف", until="ودابا مصطفى"),
   *PAIR(S_CT, "ودابا مصطفى", "حيت كاين سقف", "man", "خدمت 200 نهار", "blue"),
   dict(k="bars", at="حيت كاين سقف", until="إذن مصطفى كيشد", box=BARB,
        bars=[["العام", 365, "365", "blue"], ["خدم", 200, "200", "gold"], ["كيتخلص", 165, "165", "green"]]),
   dict(k="big", text="3.960 €", sub="165 نهار × 24 € · قبل الاقتطاعات", at="إذن مصطفى كيشد", until="وزيد: الأيام"),
   dict(k="icons", at="وزيد: الأيام", until="وحاجة أخرى مزيانة", box=ICB, cols=3,
        items=[["stethoscope", "المرض", "red"], ["heart", "الولادة", "red"], ["tool", "الأكسيدون", "red"]], gap=1.5),
   dict(k="hub", at="وحاجة أخرى مزيانة", until="إلى عجبك هاد الشرح", box=HUBB, center=["coin-euro", "الشوماج"],
        items=[["wallet", "الفلوس دابا", "gold"], ["pig-money", "البانسيون", "green"], ["calendar", "الأيام كتحسب", "blue"]], gap=1.5),
   dict(k="cta", at="إلى عجبك هاد الشرح", until="والتواريخ: اليوم", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
   dict(k="calendar", at="والتواريخ: اليوم", until="ومية وستاش نهار", box=WIDE, day=1, month=1, sub="باقي 27 نهار"),
   dict(k="calendar", at="ومية وستاش نهار", until="وعلاش كنقولو", box=WIDE, day=31, month=3, sub="باقي 116 نهار · الأربعاء"),
   PPL("وعلاش كنقولو", None, ["worker", "clerk"], [(0, "علاش بكري؟", 0.6, "blue"), (1, "باش تصلح الخطأ", 3.0, "green")]),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="الحالة الأولى"),
   *PAIR(N_VR, "الحالة الأولى", "الأيام اللي ماشي فلاحية", "woman", "الفيرمة والمخزن"),
   dict(k="vs", at="الأيام اللي ماشي فلاحية", until="الحالة التانية", box=VSB,
        right=dict(title="الفلاحة", value="الأكثر", sub="خاصها تغلب", icon="tractor", color="green"),
        left=dict(title="المخزن", value="تعاون", sub="فـ102", icon="building-factory", color="blue"), gap=2.5),
   dict(k="big", text="30%", sub="OTI · الأجرة الحقيقية", at="الحالة التانية", until="الحالة التالتة"),
   PPL("الحالة التالتة", "الحالة الرابعة", ["woman", "man", "child"], [(0, "استاقلت قبل الولادة", 0.8, "blue"), (1, "كونجي الأبوة", 4.0, "gold")]),
   PPL("الحالة الرابعة", "الحالة الخامسة", ["worker", "clerk"], [(0, "ما خلصنيش", 0.8, "red"), (1, "جوست كاوزا · الدلائل", 3.0, "green")]),
   dict(k="cards", at="الحالة الخامسة", until="الحالة السابعة", box=WIDE, cols=2,
        cards=[["briefcase", "بارتيتا إيفا", "patronato"], ["coin-euro", "البانسيون من 1 يناير", "لا"]], gap=4.0),
   *PAIR(S_BA, "الحالة السابعة", "الحالة التامنة", "worker", "الأيام ما تصرحوش", "red"),
   dict(k="map", at="الحالة التامنة", until="الحالة التاسعة", box=BIGMAP, **MED_BM),
   dict(k="hub", at="الحالة التاسعة", until="الحالة العاشرة", box=HUBB, center=["calendar", "الشتا"],
        items=[["tractor", "الخدمة توقفات", "blue"], ["calendar", "النهار كامل", "gold"], ["clipboard-check", "سول على هاد العام", "green"]], gap=2.5),
   *PAIR(S_BA, "الحالة العاشرة", "ولكن إلى خدم العام الجاي", "worker", "بلا غش", "green"),
   dict(k="bars", at="ولكن إلى خدم العام الجاي", until="الحالة الحداش", box=BARB,
        bars=[["هاد العام", 70, "70", "blue"], ["العام الجاي", 40, "؟", "gold"], ["خاص", 102, "102", "green"]]),
   dict(k="icons", at="الحالة الحداش", until="الحالة الطناش", box=ICB, cols=3,
        items=[["user", "المعلم 1", "blue"], ["user", "المعلم 2", "blue"], ["calendar", "الأيام كيتجمعو", "green"]], gap=1.5),
   PPL("الحالة الطناش", "وفكل حالة من هادو", ["hijab", "child"], [(0, "الكونجي كيتحسب", 1.5, "green")]),
   dict(k="cards", at="وفكل حالة من هادو", until=None, box=WIDE, cols=3,
        cards=[["receipt", "البوسطا باي", "busta paga"], ["file-text", "الكونطرا", "contratto"], ["mail", "الرسائل", "INPS"]], gap=1.5),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء والرفض", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء والرفض", at=0.1, until="الخطأ الأول"),
   dict(k="calendar", at="الخطأ الأول", until="الخطأ التاني", box=WIDE, day=31, month=3, sub="آخر نهار · من بعدو كيضيع"),
   PPL("الخطأ التاني", "الخطأ التالت", ["worker", "farmer"], [(0, "خدمني بلا تصريح", 0.8, "red"), (1, "النهار ضاع", 3.5, "red")]),
   dict(k="steps", at="الخطأ التالت", until="الخطأ السابع", box=MID, bad=True, steps=[
     ["الإيبان ماشي باسمك", "3"], ["النازبي ماشي ليك", "4"], ["استقالة بلا سبب", "5"], ["ما شفتيش الأيام", "6"]], gap=4.0, check_after=0.5),
   dict(k="warn", text="السبيد ديالك ليك بوحدك · حتى الكود السري", at="الخطأ السابع", until="الخطأ التامن", y=600),
   PPL("الخطأ التامن", "الخطأ التاسع", ["man", "worker"], [(0, "نزيد ليك الأيام", 0.8, "red"), (1, "لا · هادا غش", 3.5, "green")]),
   dict(k="map", at="الخطأ التاسع", until="الخطأ العاشر", box=BIGMAP, **MED_BM),
   dict(k="steps", at="الخطأ العاشر", until="وإلى ترفض الطلب؟", box=MID, bad=True, steps=[
     ["التيليفون تبدل", "10"], ["البيرميسو سالا", "11"]], gap=5.0, check_after=0.5),
   PPL("وإلى ترفض الطلب؟", "ثانيا، سير للباترونا", ["clerk", "hijab"], [(1, "ترفض الطلب!", 0.6, "red"), (0, "شوف السبب", 2.5, "green")]),
   dict(k="steps", at="ثانيا، سير للباترونا", until="الخطأ الطناش", box=MID, steps=[
     ["شوف السبب", "1"], ["الباترونا · الطعن", "2"], ["النقابة · الأيام", "3"], ["بسرعة · الآجال", "4"], ["قارن المبلغ", "5"]], gap=4.0, check_after=999),
   dict(k="steps", at="الخطأ الطناش", until="وتذكر: الطلب ديال الشوماج", box=MID, bad=True, steps=[
     ["الرسائل ما تقراوش", "12"], ["تخلط العامات", "13"]], gap=5.0, check_after=0.5),
   dict(k="big", text="حق ديالك", sub="ماشي صدقة · الكونتريبوتي ديال الخدمة ديالك", at="وتذكر: الطلب ديال الشوماج"),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من سعيد"),
   PPL("السؤال الأول، من سعيد", "السؤال التاني، من فاطمة", ["man"], [(0, "غير 60 نهار؟", 0.6, "blue")]),
   PPL("السؤال التاني، من فاطمة", "الطلب كيبدا من واحد يناير، وما قبل", ["hijab"], [(0, "نطلب فدجنبر؟", 0.6, "blue")]),
   dict(k="calendar", at="الطلب كيبدا من واحد يناير، وما قبل", until="السؤال التالت، من عمر", box=WIDE, day=1, month=1, sub="ماشي قبل"),
   PPL("السؤال التالت، من عمر", "السؤال الرابع، من سناء", ["worker", "farmer"], [(0, "المعلم كيطلبو؟", 0.6, "blue"), (1, "لا · نتا", 3.0, "green")]),
   PPL("السؤال الرابع، من سناء", "السؤال الخامس، من إدريس", ["woman"], [(0, "فين نشوف الجواب؟", 0.6, "blue")]),
   PPL("السؤال الخامس، من إدريس", "السؤال السادس، من ياسين", ["elder"], [(0, "إمتى الخلاص؟", 0.6, "blue")]),
   PPL("السؤال السادس، من ياسين", "السؤال السابع، من ليلى", ["student"], [(0, "جوج ديال المعلمين؟", 0.6, "blue")]),
   dict(k="map", at="السؤال السابع، من ليلى", until="السؤال التامن، من نزهة", box=BIGMAP, **MED_ONLY),
   PPL("السؤال التامن، من نزهة", "السؤال التاسع، من عبد الله", ["hijab", "child"], [(0, "الكونجي كيتحسب؟", 0.6, "blue")]),
   PPL("السؤال التاسع، من عبد الله", "السؤال العاشر، من هشام", ["elder"], [(0, "عندي بانسيون", 0.6, "blue")]),
   PPL("السؤال العاشر، من هشام", "السؤال الحداش، من مريم", ["man"], [(0, "نسيت العام اللي فات", 0.6, "red")]),
   PPL("السؤال الحداش، من مريم", "السؤال الطناش، من أيوب", ["woman"], [(0, "كنت موسمية", 0.6, "blue")]),
   dict(k="text", text="803 164 · fisso  |  06 164 164 · cellulare", at="السؤال الطناش، من أيوب", until="السؤال التلطاش، من زينب", y=500, size=58),
   PPL("السؤال التلطاش، من زينب", "السؤال الربعطاش، من رضوان", ["girl"], [(0, "الأيام ديال الشتا؟", 0.6, "blue")]),
   PPL("السؤال الربعطاش، من رضوان", "السؤال الخمسطاش، من حنان", ["man", "woman"], [(0, "مراتي تطلب؟", 0.6, "blue")]),
   PPL("السؤال الخمسطاش، من حنان", "وإلى عندك سؤال آخر", ["hijab"], [(0, "خدمة جديدة فيناير", 0.6, "blue")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك فالكومونتير", sub="نجاوبوك فالفيديو الجاي"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: تأكد"),
   dict(k="rows", at="واحد: تأكد", until="ستة: من واحد يناير", y=210, gap=110, size=42, rows=[
     ("مسجل فاللوائح · ماشي موسمي", "1", "واحد: تأكد"),
     ("102 نهار فجوج سنين", "2", "جوج: حسب"),
     ("جوج سنين ديال التأمين", "3", "تلاتة: تأكد"),
     ("البوسطا باي · الأيام", "4", "ربعة: جمع"),
     ("السبيد · الإيبان باسمك", "5", "خمسة: وجد"),
   ]),
   dict(k="rows", at="ستة: من واحد يناير", until="ونعاودو الأرقام المهمة", y=210, gap=110, size=42, rows=[
     ("الطلب: يناير - مارس", "6", "ستة: من واحد يناير"),
     ("المغرب · البيرميسو فالوقت", "7", "سبعة: إلى غادي"),
     ("تبع الطلب", "8", "تمنية: تبع"),
     ("الرفض · الباترونا", "9", "تسعة: إلى ترفض"),
   ]),
   dict(k="cards", at="ونعاودو الأرقام المهمة", until="ونعاودو الحالات", box=WIDE, cols=4,
        cards=[["calendar", "الأيام", "102"], ["percentage", "OTD", "40%"], ["percentage", "OTI", "30%"], ["clock", "الأجل", "31/3"]], gap=2.5),
   dict(k="map", at="ونعاودو الحالات", until="خديجة فـفيرونا، ألف", box=BIGMAP, **IT_4),
   dict(k="cards", at="خديجة فـفيرونا، ألف", until="حميد فـباري، ناقصينو", box=WIDE, cols=3,
        cards=[["user", "يوسف", "2.880 €"], ["user", "خديجة", "1.320 €"], ["user", "مصطفى", "165 gg"]], gap=1.5),
   dict(k="vs", at="حميد فـباري، ناقصينو", until="وشفنا فهاد الدليل", box=VSB,
        right=dict(title="حميد", value="95", sub="ناقصين 7", icon="x", color="red"),
        left=dict(title="رشيد", value="لا", sub="stagionale", icon="x", color="red"), gap=2.0),
      dict(k="steps", at="وشفنا فهاد الدليل", until="وتلاتة ديال النصائح", box=MID, steps=[
     ["الحق والشروط", "01-02"], ["الوراق والمغرب", "03-04"], ["الحساب والحالات", "05-06"], ["الأخطاء والأسئلة", "07-08"]], gap=1.5, check_after=0.3),
   dict(k="hub", at="وتلاتة ديال النصائح", until="وتذكر: الأجرة", box=HUBB, center=["clipboard-check", "3 نصائح"],
        items=[["x", "بلا نوار", "red"], ["calendar", "يناير", "gold"], ["key", "السبيد ليك", "green"]], gap=3.0),
   dict(k="warn", text="الأجرة فالأمثلة غير مثال", at="وتذكر: الأجرة", until="ونتا، واش عمرك", y=600),
   PPL("ونتا، واش عمرك", "سيفي هاد الفيديو", ["man", "woman"], [(0, "إيه", 2.0, "green"), (1, "لا", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وابوني فالقناة", ["farmer", "elder"], [(0, "صيفطو للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وابوني فالقناة", until="وشنو دير هاد السيمانة", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   dict(k="steps", at="وشنو دير هاد السيمانة", until="وإلى عندك شي واحد فالعائلة", box=MID, steps=[
     ["حسب الأيام", "1"], ["جرب السبيد", "2"], ["تذكير: 2 يناير", "3"]], gap=3.0, check_after=999),
   PPL("وإلى عندك شي واحد فالعائلة", "شكرا على المتابعة", ["farmer", "girl"], [(1, "نعاونك", 1.5, "green")]),
   dict(k="map", at="شكرا على المتابعة", until=None, box=BIGMAP, **MED_SUM),
 ]),
]

THUMB = dict(
  title=[("الشوماج ديال الفلاحة", (236, 196, 96)), "102 نهار والطلب قبل 31 مارس", "والموسمي من المغرب؟"],
  num="2.880 €", numsub="مثال · 120 نهار خدمة",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
