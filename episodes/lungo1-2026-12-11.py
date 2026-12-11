import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-11.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-11-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-11-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_INPS = "INPS Osservatorio stranieri 2025 · ANSA 10/12/2026 · AISE 10/12/2026 · La Verità 11/12/2026"
S_MAN = "Sky TG24 9/12 e 10/12 · InformazioneFiscale 11/12 · SoldiOnline 10/12 · Agimeg 11/12 · D.M. MEF 13/11/2026"
S_PAY = "Insindacabili 10/12 · TuttoLavoro24 7/12 · QuiFinanza 24/11 · InformazioneFiscale · INPS (fascicolo)"
S_DIS = "INPS msg. 4115 del 9/12/2026 (Redigo 11/12) · FiscoeTasse · D.Lgs. 62/2024 · Min. Lavoro circ. 7185 · ANSA/L'Adige 9/12 · SoldiOnline 8/12 (MIMIT)"
S_CASE = "Esempio di fantasia · calcoli nostri · INPS · D.M. MEF 13/11/2026"
S_MAR = "Bladi.net 5/12 e 10/12 · Note de présentation PLF 2027 (finances.gov.ma) · Hespress 7/12 (BAM) · FH2MRE · Hespress (rimesse)"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
CED = ["IMPORTO LORDO", "TRATTENUTE IRPEF", "CONGUAGLIO", "IMPORTO NETTO"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · المغاربة فالإينبس", src=S_INPS, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="إلى ما زال ما مشترك", sub="الجمعة 11 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["man", "hijab", "worker"],
        say=[dict(who=0, text="شحال حنا فالإينبس؟", at=0.8), dict(who=2, text="الرتبة التالتة", at=6.0, bg="green")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=2, cards=[
     ["users", "الأجانب فالإينبس", "Osservatorio 2025"], ["building-bank", "الميزانية", "manovra 2027"],
     ["calendar", "فلوس دجنبر", "NASpI · AUU · ADI"], ["stethoscope", "الإعاقة", "dal 1/1/2027"]], gap=4.0),
   dict(k="map", view="north", pins=["Bologna"], labels=True, at="ومن بعد، مثال عملي", until="ومن المغرب، القنصليات", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="ومن المغرب، القنصليات", until="قبل ما نبداو، جوج", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: الأجانب", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "الكاف", "green"], ["scale", "القانون", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="المغاربة فالإينبس", at="الخبر الأول: الأجانب", until="نهار الخميس، الإينبس"),
   dict(k="doc", at="نهار الخميس، الإينبس", until="فهاد العام، كانو", box=DOCB, title="OSSERVATORIO STRANIERI",
        rows=["INPS · ANNO 2025", "LAVORATORI", "PENSIONATI", "PRESTAZIONI"], focus=0, tag="10/12/2026", done=[], warn=[], doc_at=0.3),
   dict(k="big", text="4.767.519", sub="أجنبي مسجل فالإينبس · 2025", at="فهاد العام، كانو", until="وهاد المرصد كتنشرو"),
   dict(k="people", at="وهاد المرصد كتنشرو", until="شكون هوما هاد الناس؟", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="وأنا خدام بلا كونطرا؟", at=0.5), dict(who=1, text="ما كتبانش", at=3.5, bg="red")]),
   dict(k="bars", at="شكون هوما هاد الناس؟", until="والخدامين الأجانب، فألفين", box=BAR, bars=[
     ["خدامين", 4095735, "4.095.735", "green"], ["البانسيون", 417269, "417.269", "gold"], ["البطالة", 254515, "254.515", "blue"]]),
   dict(k="vs", at="والخدامين الأجانب، فألفين", until="ودابا الرقم اللي كيهمنا", box=WIDE,
        right=dict(title="2016", value="3,08", sub="مليون خدام", icon="briefcase", color="gold"),
        left=dict(title="2025", value="4,10", sub="مليون خدام", icon="trending-up", color="green"), gap=3.0),
   dict(k="big", text="385.147", sub="مغربي فالإينبس · الرتبة 3", at="ودابا الرقم اللي كيهمنا", until="يعني تقريبا تمنية"),
   dict(k="bars", at="يعني تقريبا تمنية", until="وشي حاجة أخرى", box=BAR, bars=[
     ["رومانيا", 684939, "684.939", "blue"], ["ألبانيا", 458719, "458.719", "gold"], ["المغرب", 385147, "385.147", "green"]]),
   dict(k="people", at="وشي حاجة أخرى", until="علاش هاد الرقم مهم؟", box=FULL, people=["student", "girl", "man"],
        say=[dict(who=0, text="46% تحت 40 عام", at=1.5, bg="green")]),
   dict(k="hub", at="علاش هاد الرقم مهم؟", box=HUBB, center=["building-bank", "الإينبس"],
        items=[["pig-money", "البانسيون", "gold"], ["wallet", "النازبي", "blue"], ["users", "الأسينيو", "green"], ["stethoscope", "المرض", "red"]], gap=1.0),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الخلصة والبانسيونات", src=S_INPS, items=[
   dict(k="chapter", num="02", title="الخلصة والبانسيونات", at=0.2, until="أولا، فين ساكنين"),
   dict(k="map", view="italy", hl=["Lombardia", "Emilia-Romagna", "Piemonte", "Veneto"], pins=["Milano", "Bologna"], labels=False,
        at="أولا، فين ساكنين", until="ثانيا، من فين جاو؟", box=L_BOX),
   dict(k="bars", at="تقريبا اتنين وستين", until="ثانيا، من فين جاو؟", box=R_BOX, bars=[
     ["الشمال", 61.8, "61,8%", "green"], ["الوسط", 22.9, "22,9%", "gold"], ["الجنوب والجزر", 15.3, "15,3%", "blue"]]),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="ثانيا، من فين جاو؟", until="تقريبا ستة وسبعين", box=BIGMAP),
   dict(k="big", text="76,4%", sub="من برا الاتحاد الأوروبي", at="تقريبا ستة وسبعين", until="ثالثا، الخلصة."),
   dict(k="bars", at="ثالثا، الخلصة.", box=BAR, bars=[
     ["ماشي فلاحة", 19578, "19.578 €", "green"], ["الشركات الخاصة", 17516, "17.516 €", "blue"], ["الفلاحة", 10701, "10.701 €", "gold"], ["الخدمة فالديور", 10090, "10.090 €", "red"]], until="وشحال من واحد خدام"),
   dict(k="text", text="media lorda annua · include part-time e stagionali", at="بروت. فالخدمة ماشي", until="وشحال من واحد خدام", y=880, size=40),
   dict(k="cards", at="وشحال من واحد خدام", until="شنو كتعني هاد الأرقام", box=WIDE, cols=2, cards=[
     ["tractor", "الفلاحة", "318.408"], ["home", "الخدمة فالديور", "488.516"]], gap=2.5),
   dict(k="people", at="شنو كتعني هاد الأرقام", until="وهادا كيأثر على جوج", box=FULL, people=["farmer", "hijab"],
        say=[dict(who=0, text="الدخل ديالي صغير", at=0.5), dict(who=1, text="والبانسيون من بعد؟", at=4.0, bg="gold")]),
   dict(k="hub", at="وهادا كيأثر على جوج", until="مثال بسيط:", box=HUBB, center=["wallet", "الدخل المصرح"],
        items=[["pig-money", "البانسيون", "gold"], ["id", "البيرميسو", "blue"], ["users", "التجمع العائلي", "green"], ["e-passport", "الجنسية", "red"]], gap=1.2),
   dict(k="text", text="17.516 € ÷ 12 ≈ 1.460 € lordi", at="مثال بسيط:", until="رابعا، البانسيونات.", y=540, size=72),
   dict(k="bars", at="رابعا، البانسيونات.", until="علاش؟ حيت بزاف", box=BAR, bars=[
     ["2016", 215611, "215.611", "gold"], ["2025", 417269, "417.269", "green"]]),
   dict(k="people", at="علاش؟ حيت بزاف", until="وهنا نصيحة عملية", box=FULL, people=["elder", "man"],
        say=[dict(who=0, text="جيت ف1995", at=0.5), dict(who=1, text="ودابا البانسيون", at=3.5, bg="green")]),
   dict(k="steps", at="وهنا نصيحة عملية", until="وإلى خدمتي فالمغرب قبل", box=WIDE, steps=[
     ["SPID · CIE", "1"], ["الفاسيكولو", "2"], ["الكشف", "estratto"], ["الباترونا", "4"]], gap=4.0, check_after=99),
   dict(k="people", at="وإلى خدمتي فالمغرب قبل", until="وكلمة على المصدر", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="والسنين فالمغرب؟", at=0.4), dict(who=1, text="قواعد أخرى", at=2.5, bg="gold")]),
   dict(k="text", text="INPS · Osservatorio sugli stranieri (2016-2025)", at="وكلمة على المصدر", until="وخلاصة هاد الخبر", y=540, size=56),
   dict(k="vs", at="وخلاصة هاد الخبر", box=WIDE,
        right=dict(title="المغاربة", value="3", sub="الرتبة", icon="users", color="green"),
        left=dict(title="المفتاح", value="الكونطرا", sub="lavoro dichiarato", icon="file-text", color="gold"), gap=2.5),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · الميزانية والبانسيونات", src=S_MAN, items=[
   dict(k="chapter", num="03", title="الميزانية والبانسيونات", at=0.2, until="نهار الأربعاء، الحكومة"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="نهار الأربعاء، الحكومة", until="خمسة ديال التعديلات", box=BIGMAP),
   dict(k="big", text="5", sub="تعديلات ديال الحكومة · 10/12", at="خمسة ديال التعديلات", until="أهم واحد فيهم"),
   dict(k="vs", at="أهم واحد فيهم", until="التعديلات الأخرى", box=WIDE,
        right=dict(title="النص الأول", value="10", sub="سنين · Superbonus", icon="clock", color="gold"),
        left=dict(title="التعديل", value="عادي", sub="compensazione", icon="check", color="green"), gap=4.0),
   dict(k="cards", at="التعديلات الأخرى", until="وشنو اللي ما زال", box=WIDE, cols=3, cards=[
     ["building-factory", "الشركات الصغيرة", "IA · cyber"], ["certificate", "الديزاين", "credito d'imposta"], ["camera", "التلفزات المحلية", "tv locali"]], gap=1.8),
   dict(k="cards", at="وشنو اللي ما زال", until="الكوندونو هو التسوية", box=WIDE, cols=4, cards=[
     ["pig-money", "البانسيونات", "pensioni"], ["school", "المدرسة", "scuola"], ["building-hospital", "الصحة", "sanità"], ["home", "الكوندونو", "condono"]], gap=1.2),
   dict(k="people", at="الكوندونو هو التسوية", until="دابا البانسيونات، حيت", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="نخلص على الكوندونو؟", at=2.5), dict(who=1, text="باقي ماشي قانون", at=6.0, bg="red")]),
   dict(k="big", text="3,2%", sub="البانسيونات من يناير · D.M. MEF", at="دابا البانسيونات، حيت", until="مثال: بانسيون ديال ألف"),
   dict(k="vs", at="مثال: بانسيون ديال ألف", until="ولكن الزيادة الكاملة", box=WIDE,
        right=dict(title="دابا", value="1.000 €", sub="lordi", icon="wallet", color="gold"),
        left=dict(title="يناير", value="1.032 €", sub="تقريبا", icon="trending-up", color="green"), gap=2.0),
   dict(k="bars", at="ولكن الزيادة الكاملة", until="مثال باش تفهم", box=BAR, bars=[
     ["اليوم · 4 مرات", 2447.4, "2.447 €", "green"], ["المقترح · 5 مرات", 3059.25, "3.059 €", "gold"]]),
   dict(k="people", at="مثال باش تفهم", until="ومقترحات أخرى", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="عندي ألفين وتمن مية", at=0.5), dict(who=1, text="الجزء الفوقاني أقل", at=5.0, bg="gold")]),
   dict(k="cards", at="ومقترحات أخرى", until="والتواريخ؟", box=WIDE, cols=2, cards=[
     ["users", "أوبسيوني دونا", "accantonato"], ["clock", "الآبي سوسيال", "accantonato"]], gap=2.5),
   dict(k="steps", at="والتواريخ؟", until="نصيحة ديالنا:", box=WIDE, steps=[
     ["اللجنة", "15/12"], ["القاعة", "18/12"], ["مجلس الشيوخ", "Senato"], ["آخر أجل", "31/12"]], gap=2.5, check_after=99),
   dict(k="vs", at="نصيحة ديالنا:", until="وحنا غادي نتبعوها", box=WIDE,
        right=dict(title="مقترح", value="تسنى", sub="proposta", icon="clock", color="gold"),
        left=dict(title="قانون", value="خدم بيه", sub="Gazzetta Ufficiale", icon="check", color="green"), gap=3.0),
   dict(k="people", at="وحنا غادي نتبعوها", box=FULL, people=["student", "hijab"],
        say=[dict(who=0, text="بونوس جديد؟", at=0.3), dict(who=1, text="تسنى القانون", at=2.0, bg="green")]),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الفلوس ديال دجنبر", src=S_PAY, items=[
   dict(k="chapter", num="04", title="الفلوس ديال دجنبر", at=0.2, until="بزاف ديال الناس كيسولونا"),
   dict(k="people", at="بزاف ديال الناس كيسولونا", until="أولا النازبي.", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="إمتى كتدخل الفلوس؟", at=1.0), dict(who=1, text="شوف الفاسيكولو", at=6.0, bg="green")]),
   dict(k="calendar", at="أولا النازبي.", until="وإلى كنتي كتاخد النازبي", box=WIDE, day=15, month=12, sub="NASpI · entro metà mese"),
   dict(k="big", text="≈ 100 €", sub="trattamento integrativo · NASpI", at="وإلى كنتي كتاخد النازبي", until="ثانيا الأسينيو أونيكو."),
   dict(k="calendar", at="ثانيا الأسينيو أونيكو.", until="وشنو مع العام الجاي؟", box=L_BOX, day=16, month=12, sub="16-17/12 · assegno unico"),
   dict(k="people", at="اللي دار طلب جديد", until="وشنو مع العام الجاي؟", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="بدلت الإيبان", at=0.5, bg="gold")]),
   dict(k="vs", at="وشنو مع العام الجاي؟", until="وتذكير: باش تاخد", box=WIDE,
        right=dict(title="2027", value="2,9%", sub="stima · non ufficiale", icon="clock", color="gold"),
        left=dict(title="الإينبس", value="تسنى", sub="circolare", icon="building-bank", color="blue"), gap=3.0),
   dict(k="big", text="17.468 €", sub="ISEE · assegno unico pieno", at="وتذكير: باش تاخد", until="الشي الأكيد:"),
   dict(k="calendar", at="الشي الأكيد:", until="ثالثا، الأدي", box=WIDE, day=31, month=12, sub="ISEE 2026 · scadenza"),
   dict(k="steps", at="ثالثا، الأدي", until="وللي كياخد المساعدة", box=WIDE, steps=[
     ["طلب جديد", "≈ 15/12"], ["الشحنة العادية", "قبل العيد"], ["الإيزي", "10.140 €"]], gap=3.0, check_after=99),
   dict(k="cards", at="وللي كياخد المساعدة", until="رابعا البانسيونات.", box=WIDE, cols=1, cards=[
     ["school", "التكوين والخدمة", "SFL · 500 €/mese · 18-59"]], gap=1.0),
   dict(k="calendar", at="رابعا البانسيونات.", until="ومع زيادة حتى", box=L_BOX, day=1, month=12, sub="pensione + tredicesima"),
   dict(k="big", text="154,94 €", sub="حتى · البانسيونات الصغار", at="ومع زيادة حتى", until="خامسا، الطريدسيزيما", box=R_BOX),
   dict(k="steps", at="خامسا، الطريدسيزيما", until="وجوج ديال الآجال", box=WIDE, steps=[
     ["الدولة", "15/12"], ["القطاع الخاص", "CCNL"]], gap=3.0, check_after=99),
   dict(k="cards", at="وجوج ديال الآجال", until="نصيحة عملية:", box=WIDE, cols=2, cards=[
     ["credit-card", "الكارطا ديديكاطا", "16/12"], ["heart", "بونوس الماماوات", "31/12"]], gap=3.0),
   dict(k="steps", at="نصيحة عملية:", until="إلى عجبك هاد الشرح", box=WIDE, steps=[
     ["الموقع · التطبيق", "INPS"], ["الفاسيكولو", "2"], ["الإيبان", "IBAN"], ["الباترونا", "4"]], gap=4.0, check_after=99),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الإعاقة والديكري والبنزين", src=S_DIS, items=[
   dict(k="chapter", num="05", title="الإعاقة: مسطرة جديدة", at=0.2, until="الإينبس خرجات رسالة"),
   dict(k="doc", at="الإينبس خرجات رسالة", until="شنو كان قبل؟", box=DOCB, title="MESSAGGIO INPS 4115",
        rows=["9/12/2026", "VALUTAZIONE DI BASE", "DAL 1° GENNAIO 2027", "TUTTO IL TERRITORIO"], focus=2, tag="1/1/2027", done=[], warn=[], doc_at=0.3),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Palermo"], labels=False, at="شنو كان قبل؟", until="كيفاش كتبدا؟", box=BIGMAP),
   dict(k="steps", at="كيفاش كتبدا؟", until="شكون كيهمو هاد الخبر؟", box=WIDE, steps=[
     ["الطبيب", "certificato"], ["أونلاين", "INPS"], ["التقييم", "valutazione"]], gap=3.0, check_after=99),
   dict(k="hub", at="شكون كيهمو هاد الخبر؟", until="مثال: خديجة", box=HUBB, center=["stethoscope", "الإعاقة"],
        items=[["clock", "مرض طويل", "gold"], ["user", "الحركة", "blue"], ["users", "العائلة", "green"], ["school", "الولاد", "red"]], gap=1.2),
   dict(k="map", view="north", pins=["Torino"], labels=True, at="مثال: خديجة", until="من يناير، الخطوة", box=L_BOX),
   dict(k="people", at="مثال: خديجة", until="وشنو خاصك تعرف دابا؟", box=R_BOX, people=["hijab", "elder"],
        say=[dict(who=0, text="نبدا من الطبيب", at=4.0, bg="green")]),
   dict(k="steps", at="وشنو خاصك تعرف دابا؟", until="ودابا جوج ديال الأخبار", box=WIDE, steps=[
     ["الباترونا", "1"], ["الطبيب", "2"], ["الإينبس", "3"]], gap=4.0, check_after=99),
   dict(k="calendar", at="الخبر السريع الأول:", until="والعدد ديال العام الجاي", box=L_BOX, day=13, month=12, sub="ore 20 · solo completare"),
   dict(k="people", at="هادي غير للي دار", until="والعدد ديال العام الجاي", box=R_BOX, people=["office", "worker"],
        say=[dict(who=0, text="أنا المعلم", at=1.5), dict(who=1, text="SPID + PEC", at=4.0, bg="green")]),
   dict(k="big", text="165.850", sub="quote 2027", at="والعدد ديال العام الجاي", until="ومن بعد الكليك داي"),
   dict(k="steps", at="ومن بعد الكليك داي", until="ونعاودوها: الطلب", box=WIDE, steps=[
     ["الفلاحة الموسمية", "12/1"], ["السياحة الموسمية", "9/2"], ["الخدمة العادية", "16/2"], ["المساعدة فالدار", "18/2"]], gap=1.8, check_after=99),
   dict(k="warn", text="الطلب ما كيتشراش · نصب", at="ونعاودوها: الطلب", until="الخبر السريع الثاني"),
   dict(k="bars", at="الخبر السريع الثاني", until="مثال: خمسين لتر", box=BAR, bars=[
     ["الليصانص", 1.892, "1,892 €/l", "green"], ["المازوط", 2.168, "2,168 €/l", "gold"]]),
   dict(k="vs", at="مثال: خمسين لتر", until="وفالأوطوسترادا", box=WIDE,
        right=dict(title="50 l · المازوط", value="108,40 €", sub="self", icon="gas-station", color="gold"),
        left=dict(title="50 l · الليصانص", value="94,60 €", sub="self", icon="gas-station", color="green"), gap=2.5),
   dict(k="text", text="autostrada: benzina 1,927 · gasolio 2,207 €/l (MIMIT 9/12)", at="وفالأوطوسترادا", until="نصيحة: قارن", y=880, size=40),
   dict(k="map", **MED, route=["Genova", "Tanger", "ship"], at="وإلى كنتي غادي تهبط", box=BIGMAP),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: عائلة سعيد", src=S_CASE, items=[
   dict(k="chapter", num="06", title="مثال عملي: عائلة سعيد", at=0.2, until="سعيد، عندو ستين"),
   dict(k="map", view="north", pins=["Bologna"], labels=True, at="سعيد، عندو ستين", until="المرا ديالو فاطمة", box=L_BOX),
   dict(k="people", at="سعيد، عندو ستين", until="المرا ديالو فاطمة", box=R_BOX, people=["elder"],
        say=[dict(who=0, text="30 عام خدمة", at=2.0)]),
   dict(k="people", at="المرا ديالو فاطمة", until="الخطوة الأولى: نقراو", box=FULL, people=["elder", "hijab", "man", "child"]),
   dict(k="doc", at="الخطوة الأولى: نقراو", until="السطر الأول، البروت", box=DOCB, title="CEDOLINO PENSIONE",
        rows=CED, focus=0, tag="04", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="السطر الأول، البروت", until="السطر الثاني، الضرائب", box=DOCB, title="CEDOLINO PENSIONE",
        rows=CED, focus=0, tag="04 · LORDO", done=[], warn=[], doc_at=0.0),
   dict(k="doc", at="السطر الثاني، الضرائب", until="السطر الثالث، الكونكواليو", box=DOCB, title="CEDOLINO PENSIONE",
        rows=CED, focus=1, tag="03 · IRPEF", done=[0], warn=[], doc_at=0.0),
   dict(k="doc", at="السطر الثالث، الكونكواليو", until="السطر الرابع، النيتو", box=DOCB, title="CEDOLINO PENSIONE",
        rows=CED, focus=2, tag="02 · CONGUAGLIO", done=[0, 1], warn=[], doc_at=0.0),
   dict(k="doc", at="السطر الرابع، النيتو", until="الخطوة الثانية: الزيادة", box=DOCB, title="CEDOLINO PENSIONE",
        rows=CED, focus=3, tag="01 · NETTO", done=[0, 1, 2], warn=[], doc_at=0.0),
   dict(k="vs", at="الخطوة الثانية: الزيادة", until="وفالعام، مع تلطاش", box=WIDE,
        right=dict(title="دابا", value="900 €", sub="lordi", icon="wallet", color="gold"),
        left=dict(title="يناير", value="928,80 €", sub="lordi · +3,2%", icon="trending-up", color="green"), gap=3.0),
   dict(k="text", text="28,80 € × 13 = 374,40 € lordi / anno", at="وفالعام، مع تلطاش", until="وشي ملاحظة:", y=540, size=72),
   dict(k="people", at="وشي ملاحظة:", until="الخطوة الثالثة: فاطمة", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="وفين الزيادة؟", at=0.5), dict(who=1, text="فوق العتبة · عادي", at=4.5, bg="gold")]),
   dict(k="people", at="الخطوة الثالثة: فاطمة", until="والكوتيزاسيون ديال أكتوبر", box=FULL, people=["hijab", "woman"],
        say=[dict(who=0, text="السوايع ديالي مصرحين؟", at=3.0), dict(who=1, text="شوفي الإينبس", at=7.0, bg="green")]),
   dict(k="calendar", at="والكوتيزاسيون ديال أكتوبر", until="الخطوة الرابعة: يوسف", box=WIDE, day=10, month=1, sub="dal 1 al 10/1 · contributi colf"),
   dict(k="calendar", at="الخطوة الرابعة: يوسف", until="الخطوة الخامسة: الدار", box=L_BOX, day=16, month=12, sub="16-17/12 · assegno unico"),
   dict(k="people", at="ومن واحد يناير، يوسف", until="الخطوة الخامسة: الدار", box=R_BOX, people=["man"],
        say=[dict(who=0, text="الإيزي فيناير", at=0.5, bg="green")]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Nador"], labels=True, at="الخطوة الخامسة: الدار", until="والأخطاء اللي خاصك", box=BIGMAP),
   dict(k="steps", at="والأخطاء اللي خاصك", until="وهكا، العائلة ديال سعيد", box=WIDE, steps=[
     ["ما قريتيش الشيدولينو", "1"], ["الديور بلا تصريح", "2"], ["الإيزي فمارس", "3"], ["بونوس الواتساب", "4"]], gap=4.0, check_after=99, bad=True),
   dict(k="hub", at="وهكا، العائلة ديال سعيد", box=HUBB, center=["home", "عائلة سعيد"],
        items=[["pig-money", "البانسيون", "gold"], ["briefcase", "الخدمة", "blue"], ["users", "الأسينيو", "green"], ["file-text", "الإيزي", "red"]], gap=1.0),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="الخبر الأول: القنصليات"),
   dict(k="map", **MED, route=["Milano", "Rabat", "plane"], at="الخبر الأول: القنصليات", until="شنو كيعني هادشي", box=BIGMAP),
   dict(k="steps", at="شنو كيعني هادشي", until="ولكن ردو البال", box=WIDE, steps=[
     ["الموعد", "online"], ["الملف", "2"], ["القنصلية", "3"]], gap=3.0, check_after=99),
   dict(k="warn", text="الباسبور: خاصك تمشي بنفسك", at="ولكن ردو البال", until="ونصيحة ديالنا: حيت"),
   dict(k="people", at="ونصيحة ديالنا: حيت", until="وشوف التاريخ ديال الصلاحية", box=FULL, people=["man", "girl"],
        say=[dict(who=0, text="الموعد من دابا", at=1.0, bg="green")]),
   dict(k="cards", at="وشوف التاريخ ديال الصلاحية", until="وشوف القنصلية ديال", box=WIDE, cols=2, cards=[
     ["e-passport", "الباسبور", "scadenza"], ["id", "الكارطا الوطنية", "CNIE"]], gap=2.0),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=True, at="الخبر الثاني: قانون المالية", until="الخبر الثالث: الدرهم", box=BIGMAP),
   dict(k="vs", at="الخبر الثالث: الدرهم", until="ولكن إلى قارنا", box=WIDE,
        right=dict(title="مع الأورو", value="مستقر", sub="26/11 - 2/12", icon="scale", color="green"),
        left=dict(title="مع الدولار", value="0,8%", sub="هبط", icon="trending-down", color="gold"), gap=3.0),
   dict(k="bars", at="ولكن إلى قارنا", until="شنو تدير؟", box=BAR, bars=[
     ["7/10", 55810, "55.810 DH", "gold"], ["2/12", 54820, "54.820 DH", "green"]]),
   dict(k="text", text="5.000 € · 11,162 / 10,964 DH (BAM) · ≈ 990 DH", at="مثال: خمسة آلاف", until="شنو تدير؟", y=880, size=40),
   dict(k="vs", at="شنو تدير؟", until="وتذكير بجوج ديال الخدمات", box=WIDE,
        right=dict(title="البنك المركزي", value="المرجع", sub="riferimento", icon="building-bank", color="blue"),
        left=dict(title="الوكالة", value="المصاريف", sub="قارن · commissioni", icon="cash", color="gold"), gap=2.5),
   dict(k="cards", at="وتذكير بجوج ديال الخدمات", until="الخبر الرابع: التحويلات", box=WIDE, cols=2, cards=[
     ["license", "إي رخصتي", "E-Rokhsati"], ["fingerprint", "الفيش", "fiche anthropométrique"]], gap=2.5),
   dict(k="big", text="116,8", sub="مليار درهم · حتى آخر أكتوبر", at="الخبر الرابع: التحويلات", until="وتذكير للسفر"),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="وتذكير للسفر", until="والهدايا اللي جايبها", box=BIGMAP),
   dict(k="icons", at="والهدايا اللي جايبها", box=ICO, cols=3, items=[
     ["file-text", "الريسيفوتا", "green"], ["cash", "10.000 أورو", "gold"], ["luggage", "430 أورو", "blue"]], gap=0.8),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول:"),
   dict(k="people", at="السؤال الأول:", until="السؤال الثاني:", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="شحال من عام عندي؟", at=0.4), dict(who=1, text="الكشف فالإينبس", at=3.5, bg="green")]),
   dict(k="people", at="السؤال الثاني:", until="السؤال الثالث:", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="ما صرحش بيا", at=0.4), dict(who=1, text="الباترونا دابا", at=3.5, bg="red")]),
   dict(k="vs", at="السؤال الثالث:", until="السؤال الرابع:", box=WIDE,
        right=dict(title="دابا", value="1.100 €", sub="lordi", icon="wallet", color="gold"),
        left=dict(title="يناير", value="≈ 1.135 €", sub="+3,2%", icon="trending-up", color="green"), gap=2.5),
   dict(k="people", at="السؤال الرابع:", until="السؤال الخامس:", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="حتى تلت آلاف؟", at=0.4), dict(who=1, text="باقي مقترح", at=3.0, bg="gold")]),
   dict(k="calendar", at="السؤال الخامس:", until="السؤال السادس:", box=WIDE, day=16, month=12, sub="16-17/12 · assegno unico"),
   dict(k="people", at="السؤال السادس:", until="السؤال السابع:", box=FULL, people=["hijab", "office"],
        say=[dict(who=0, text="الأسينيو ديال العام الجاي؟", at=0.4), dict(who=1, text="تسنى الإينبس", at=3.0, bg="gold")]),
   dict(k="calendar", at="السؤال السابع:", until="السؤال الثامن:", box=WIDE, day=1, month=1, sub="ISEE 2027 · entro fine febbraio"),
   dict(k="people", at="السؤال الثامن:", until="السؤال التاسع:", box=FULL, people=["woman", "doctor"],
        say=[dict(who=0, text="الولد عندو صعوبات", at=0.4), dict(who=1, text="الشهادة الرقمية", at=4.0, bg="green")]),
   dict(k="people", at="السؤال التاسع:", until="السؤال العاشر:", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="خويا من المغرب؟", at=0.4), dict(who=1, text="حتى الأحد فالليل", at=4.0, bg="gold")]),
   dict(k="warn", text="الطلب ما كيتشراش · نصب", at="السؤال العاشر:", until="السؤال الحادي عشر:"),
   dict(k="vs", at="السؤال الحادي عشر:", until="السؤال الثاني عشر:", box=WIDE,
        right=dict(title="الثمن", value="الصرف", sub="cambio", icon="currency-euro", color="blue"),
        left=dict(title="المصاريف", value="قارن", sub="commissioni", icon="cash", color="gold"), gap=2.0),
   dict(k="people", at="السؤال الثاني عشر:", until="السؤال التالت عشر:", box=FULL, people=["student", "clerk"],
        say=[dict(who=0, text="نصيفط شي واحد؟", at=0.4), dict(who=1, text="لا · بنفسك", at=3.0, bg="red")]),
   dict(k="people", at="السؤال التالت عشر:", until="السؤال الرابع عشر:", box=FULL, people=["hijab", "man"],
        say=[dict(who=0, text="بلا كونطرا؟", at=0.4), dict(who=1, text="بلا حقوق", at=3.5, bg="red")]),
   dict(k="bars", at="السؤال الرابع عشر:", until="السؤال الخامس عشر:", box=BAR, bars=[
     ["الليصانص", 94.6, "94,60 €", "green"], ["المازوط", 108.4, "108,40 €", "gold"]]),
   dict(k="people", at="السؤال الخامس عشر:", until="السؤال السادس عشر:", box=FULL, people=["girl", "office"],
        say=[dict(who=0, text="الكارطا الوطنية؟", at=0.4), dict(who=1, text="الموعد أونلاين", at=3.0, bg="green")]),
   dict(k="people", at="السؤال السادس عشر:", until="وإلى عندك سؤال آخر", box=FULL, people=["elder", "woman"],
        say=[dict(who=0, text="البانسيون الاجتماعية؟", at=0.4), dict(who=1, text="شوف شيدولينو يناير", at=4.0, bg="gold")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص والتواريخ", at=0.2, until="الخبر الأول: الإينبس."),
   dict(k="rows", at="الخبر الأول: الإينبس.", until="والمثال العملي", rows=[
     ("المغاربة فالإينبس", "385.147", "الخبر الأول: الإينبس."),
     ("البانسيونات", "3,2%", "الخبر الثاني: الميزانية."),
     ("الأسينيو", "16-17/12", "الخبر الثالث: الفلوس"),
     ("الإعاقة", "1/1/2027", "الخبر الرابع: الإعاقة."),
   ]),
   dict(k="vs", at="والمثال العملي", until="ومن المغرب: المواعيد", box=WIDE,
        right=dict(title="سعيد", value="900 €", sub="lordi", icon="wallet", color="gold"),
        left=dict(title="يناير", value="928,80 €", sub="+3,2%", icon="trending-up", color="green"), gap=2.0),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Casablanca"], labels=True, at="ومن المغرب: المواعيد", until="تلاتة ديال النصائح", box=BIGMAP),
   dict(k="cards", at="تلاتة ديال النصائح", until="وكلمة على المصادر", box=WIDE, cols=4, cards=[
     ["file-text", "الكشف", "INPS"], ["certificate", "الإيزي", "gennaio"], ["alert-triangle", "البونوس", "solo legge"], ["e-passport", "الباسبور", "consolato"]], gap=2.5),
   dict(k="hub", at="وكلمة على المصادر", until="والتواريخ ديال الأيام", box=HUBB, center=["file-certificate", "المصادر"],
        items=[["building-bank", "الإينبس", "blue"], ["report-money", "الجرائد", "gold"], ["world", "المغرب", "green"], ["scale", "جوج مصادر", "red"]], gap=1.0),
   dict(k="steps", at="والتواريخ ديال الأيام", until="ستاش وسبعطاش، الأسينيو", box=WIDE, steps=[
     ["الديكري", "13/12"], ["الأدي · الدولة", "15/12"], ["الإيمو · الكارطا", "16/12"]], gap=2.5, check_after=99),
   dict(k="steps", at="ستاش وسبعطاش، الأسينيو", until="وإلى كنتي كتسنى", box=WIDE, steps=[
     ["الأسينيو", "16-17/12"], ["الميزانية", "18/12"], ["الإيزي · الماماوات", "31/12"]], gap=2.5, check_after=99),
   dict(k="people", at="وإلى كنتي كتسنى", until="إلى كان عندك سؤال", box=FULL, people=["elder", "man", "hijab"],
        say=[dict(who=1, text="نشرح ليك يا الواليد", at=6.0, bg="green")]),
   dict(k="cta", at="إلى كان عندك سؤال", until="وسيفي هاد الفيديو", text="كتب سؤالك", sub="فالكومونتير"),
   dict(k="people", at="وسيفي هاد الفيديو", until="ابوني فالقناة، وفعل", box=FULL, people=["man", "hijab", "elder"],
        say=[dict(who=0, text="سيفيتو", at=1.0), dict(who=2, text="صيفطو ليا", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، وفعل", until="وفالنشرات الجاية", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="cards", at="وفالنشرات الجاية", until="هادا محتوى إخباري", box=WIDE, cols=3, cards=[
     ["building-bank", "الميزانية", "voti"], ["users", "الأسينيو", "INPS 2027"], ["stethoscope", "الإعاقة", "istruzioni"]], gap=2.0),
   dict(k="map", **MED, route=["Bologna", "Casablanca"], at="هادا محتوى إخباري", box=BIGMAP),
 ]),
]

THUMB = dict(
  title=[("المغاربة فالإينبس", (236, 196, 96)), "الرتبة التالتة فإيطاليا", "والبانسيون كتزاد من يناير"],
  num="385.147", numsub="مغربي مسجل فالإينبس",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
