import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-12.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-12-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-12-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_MAM = "INPS scheda Nuovo Bonus mamme 2026 · Sky TG24 10/12/2026 · NewsIstruzione 11/12/2026 · LentePubblica 2/12/2026"
S_CARTA = "Sky TG24 10/12 · Facile.it 2/12 · LentePubblica 2/12 · INPS msg 2906/2026 · Min. Lavoro (ISEE)"
S_PAY = "TuttoLavoro24 11/12 · LentePubblica 2/12 · Comuni di Verona e Livorno (IMU 2026) · Ediltecnico"
S_MAN = "ilSud24 12/12/2026 · Sky TG24 10/12 · D.M. MEF 13/11/2026 (3,2%) · NewsIstruzione 11/12"
S_STR = "Money.it 30/11 · Studenti.it 26/11 · Le Petit Journal 30/11 · Min. Lavoro circ. 7185 · Eutekne 5/12 · Facile.it 2/12"
S_CASE = "Esempio di fantasia · calcoli nostri · INPS · D.Lgs. 83/2026 (90 giorni)"
S_MAR = "Hespress 3/12 · Challenge 1/12 · EcoActu 1/12 · La Vie Éco 1/12 (Tamwilcom) · Hespress/Bladi (BAM) · registro 21/11, 25/11"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
BON = ["CAUSALE", "CODICE FISCALE", "PARTITA IVA", "IMPORTO"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · بونوس الماماوات", src=S_MAM, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="باقيين تسعطاش يوم", sub="السبت 12 دجنبر 2026"),
   dict(k="people", at=0.6, until="باقيين تسعطاش يوم", box=FULL, people=["hijab", "man", "elder"],
        say=[dict(who=0, text="البونوس ديالي ضاع؟", at=1.0), dict(who=1, text="شوف التاريخ", at=6.0, bg="gold")]),
   dict(k="calendar", at="باقيين تسعطاش يوم", until="إلى ما زال ما مشترك", box=WIDE, day=31, month=12, sub="باقي 19 يوم"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["heart", "الماماوات", "bonus mamme"], ["credit-card", "الكارطا", "Carta · ISEE"], ["building-bank", "الإينبس", "ADI · AUU · IMU"],
     ["pig-money", "الميزانية", "manovra 2027"], ["train", "الإضرابات", "scioperi"], ["home", "الدار", "bonus casa"]], gap=2.6),
   dict(k="map", view="north", pins=["Bergamo"], labels=True, at="ومن بعد، مثال عملي", until="ومن المغرب، خبر", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="ومن المغرب، خبر", until="وفالأخير، الأسئلة", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: بونوس", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "الكاف", "green"], ["scale", "القانون", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="بونوس الماماوات", at="الخبر الأول: بونوس", until="هاد البونوس ديال الإينبس"),
   dict(k="vs", at="هاد البونوس ديال الإينبس", until="ولكن ماشي أوطوماتيكي", box=WIDE,
        right=dict(title="فالشهر", value="60 €", sub="bonus mamme", icon="coin-euro", color="gold"),
        left=dict(title="فالعام", value="720 €", sub="massimo 2026", icon="pig-money", color="green"), gap=3.0),
   dict(k="calendar", at="ولكن ماشي أوطوماتيكي", until="شكون اللي عندها الحق؟", box=WIDE, day=31, month=12, sub="domanda INPS"),
   dict(k="hub", at="شكون اللي عندها الحق؟", until="وشكون اللي ما عندهاش", box=HUBB, center=["heart", "الماما"],
        items=[["briefcase", "خدامة", "green"], ["users", "جوج ولاد", "blue"], ["wallet", "تحت 40.000 €", "gold"], ["file-text", "الطلب", "red"]], gap=1.4),
   dict(k="people", at="وشكون اللي ما عندهاش", until="شحال غادي تشدي؟", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="أنا خدامة فالديور", at=0.8), dict(who=1, text="ماشي داخلة", at=4.5, bg="red")]),
   dict(k="bars", at="شحال غادي تشدي؟", until="والفلوس كتجي مرة وحدة", box=BAR, bars=[
     ["12 شهر", 720, "720 €", "green"], ["10 شهور", 600, "600 €", "gold"]]),
   dict(k="steps", at="والفلوس كتجي مرة وحدة", until="كيفاش تديري الطلب؟", box=WIDE, steps=[
     ["مرة وحدة", "1"], ["بلا ضريبة", "0 €"], ["خارج الإيزي", "ISEE"]], gap=2.5, check_after=99),
   dict(k="icons", at="كيفاش تديري الطلب؟", until="وإلى الشرط ديال الولد", box=ICO, cols=3, items=[
     ["id", "SPID · CIE", "blue"], ["phone", "السيت ديال الإينبس", "gold"], ["users", "الباترونا", "green"]], gap=1.2),
   dict(k="calendar", at="وإلى الشرط ديال الولد", until="ونتي، ما تسنايش", box=L_BOX, day=31, month=1, sub="se il figlio nasce a dicembre"),
   dict(k="people", at="وإلى الشرط ديال الولد", until="ونتي، ما تسنايش", box=R_BOX, people=["woman"],
        say=[dict(who=0, text="تزاد ليا فدجنبر", at=1.0, bg="green")]),
   dict(k="vs", at="ونقطة مهمة: كاين", box=WIDE,
        right=dict(title="2026", value="60 €", sub="قانون · legge", icon="check", color="green"),
        left=dict(title="2027", value="100 €", sub="مشروع · proposta", icon="clock", color="gold"), gap=3.0),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الكارطا والإيزي", src=S_CARTA, items=[
   dict(k="chapter", num="02", title="الكارطا والإيزي", at=0.2, until="هادي كارطا ديال البوسطا"),
   dict(k="big", text="500 €", sub="Carta Dedicata a te · الماكلة", at="هادي كارطا ديال البوسطا", until="ما كتطلبهاش،"),
   dict(k="hub", at="ما كتطلبهاش،", until="ولكن كاين واحد التاريخ", box=HUBB, center=["credit-card", "الكارطا"],
        items=[["building-bank", "الإينبس", "blue"], ["home", "الكوموني", "green"], ["file-text", "تحت 15.000 €", "gold"], ["users", "3 ولا كثر", "red"]], gap=1.2),
   dict(k="calendar", at="ولكن كاين واحد التاريخ", until="ماشي ضروري تشري", box=WIDE, day=16, month=12, sub="prima spesa · باقي 4 أيام"),
   dict(k="steps", at="ماشي ضروري تشري", until="شكون ما عندوش الحق", box=WIDE, steps=[
     ["أول شرية", "16/12"], ["الباقي", "10/10/2027"]], gap=3.0, check_after=99),
   dict(k="cards", at="شكون ما عندوش الحق", until="إلى ما عرفتيش واش", box=WIDE, cols=3, cards=[
     ["wallet", "الأدي", "ADI"], ["briefcase", "النازبي", "NASpI"], ["building-factory", "الكاسا", "CIG"]], gap=1.5),
   dict(k="map", view="italy", pins=["Roma", "Milano", "Napoli"], labels=False, at="إلى ما عرفتيش واش", until="ودابا الإيزي.", box=L_BOX),
   dict(k="people", at="إلى ما عرفتيش واش", until="ودابا الإيزي.", box=R_BOX, people=["man", "clerk"],
        say=[dict(who=0, text="أنا فالليستة؟", at=0.5), dict(who=1, text="شوف الكوموني", at=3.5, bg="green")]),
   dict(k="calendar", at="ودابا الإيزي.", until="علاش هادشي مهم؟", box=WIDE, day=31, month=12, sub="ISEE 2026 · scade"),
   dict(k="text", text="ISEE 2027 = redditi 2025 · conti al 31/12/2025", at="والإيزي الجديد ديال العام", until="علاش هادشي مهم؟", y=880, size=44),
   dict(k="hub", at="علاش هادشي مهم؟", until="ونصيحة ديالنا: دير", box=HUBB, center=["file-text", "الإيزي"],
        items=[["users", "الأسينيو", "green"], ["wallet", "الأدي", "blue"], ["bolt", "الضو والغاز", "gold"], ["baby-carriage", "الكريش", "red"]], gap=1.0),
   dict(k="vs", at="ونصيحة ديالنا: دير", until="كيفاش؟ فالسيت", box=WIDE,
        right=dict(title="يناير", value="جاهز", sub="ISEE", icon="check", color="green"),
        left=dict(title="28 فبراير", value="آخر أجل", sub="assegno unico pieno", icon="calendar", color="gold"), gap=3.0),
   dict(k="icons", at="كيفاش؟ فالسيت", until="وهنا نقطة كتهمنا", box=ICO, cols=4, items=[
     ["id", "الهوية", "blue"], ["file-text", "الكود فيسكال", "gold"], ["key", "كونطرا الكرا", "green"], ["building-bank", "البنكة", "red"]], gap=1.0),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Nador"], labels=True, at="وهنا نقطة كتهمنا", until="إلى ما صرحتيش،", box=BIGMAP),
   dict(k="warn", text="الدار والحساب فالمغرب: صرح بيهم", at="إلى ما صرحتيش،", until="وإلى ما عرفتيش كيفاش"),
   dict(k="people", at="وإلى ما عرفتيش كيفاش", until="الخلاصة ديال هاد الخبر", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="الدار ديال الواليد؟", at=0.5), dict(who=1, text="الكاف كيعاونك", at=3.5, bg="green")]),
   dict(k="steps", at="الخلاصة ديال هاد الخبر", box=WIDE, steps=[
     ["الكارطا", "16/12"], ["الإيزي الجديد", "1/1/2027"]], gap=2.5, check_after=99),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · فلوس الإينبس والإيمو", src=S_PAY, items=[
   dict(k="chapter", num="03", title="فلوس الإينبس والإيمو", at=0.2, until="نبداو بالأدي"),
   dict(k="calendar", at="نبداو بالأدي", until="ولكن ردو البال: هادي", box=L_BOX, day=15, month=12, sub="ADI · prevista"),
   dict(k="people", at="نبداو بالأدي", until="ولكن ردو البال: هادي", box=R_BOX, people=["elder", "woman"],
        say=[dict(who=0, text="إمتى الأدي؟", at=0.8), dict(who=1, text="التلات إن شاء الله", at=5.0, bg="green")]),
   dict(k="warn", text="تواريخ متوقعة · ماشي رسمية", at="ولكن ردو البال: هادي", until="والعتبة ديال الإيزي"),
   dict(k="big", text="10.140 €", sub="ISEE · ADI", at="والعتبة ديال الإيزي", until="ودابا الأسينيو أونيكو."),
   dict(k="vs", at="ودابا الأسينيو أونيكو.", until="النازبي ديال دجنبر", box=WIDE,
        right=dict(title="بلا تبديل", value="16-17/12", sub="assegno unico", icon="check", color="green"),
        left=dict(title="طلب جديد ولا تبديل", value="آخر الشهر", sub="IBAN · figlio · ISEE", icon="clock", color="gold"), gap=4.0),
   dict(k="steps", at="النازبي ديال دجنبر", until="ودابا الإيمو.", box=WIDE, steps=[
     ["السيت ديال الإينبس", "1"], ["الفاسيكولو", "2"], ["التاريخ ديالك", "3"]], gap=2.0, check_after=99),
   dict(k="chapter", num="03", title="الإيمو: السالدو", at="ودابا الإيمو.", until="الدار اللي ساكن فيها"),
   dict(k="cards", at="الدار اللي ساكن فيها", until="والجزء الثاني ديال الإيمو", box=WIDE, cols=2, cards=[
     ["home", "الدار ديالك", "0 € · abitazione principale"], ["home-dollar", "دار ثانية", "IMU"],
     ["key", "دار مكرية", "IMU"], ["car", "غاراج زايد", "IMU"]], gap=1.6),
   dict(k="calendar", at="والجزء الثاني ديال الإيمو", until="مثال حسبناه حنا", box=WIDE, day=16, month=12, sub="saldo IMU 2026"),
   dict(k="text", text="500 € × 1,05 × 160 × 0,86% = 722,40 €", at="مثال حسبناه حنا", until="إلى خلصتي النص", y=540, size=66),
   dict(k="bars", at="إلى خلصتي النص", until="ولكن كل كوموني", box=BAR, bars=[
     ["العام كامل", 722.4, "722,40 €", "gold"], ["يونيو", 361.2, "361,20 €", "blue"], ["دجنبر", 361.2, "361,20 €", "green"]]),
   dict(k="map", view="north", pins=["Verona", "Brescia"], labels=False, at="ولكن كل كوموني", until="كيفاش تخلص؟", box=BIGMAP),
   dict(k="icons", at="كيفاش تخلص؟", until="وإلى فاتك التاريخ؟", box=ICO, cols=3, items=[
     ["building-bank", "البنكة", "blue"], ["mail", "البوسطا", "gold"], ["phone", "أونلاين", "green"]], gap=1.0),
   dict(k="people", at="وإلى فاتك التاريخ؟", until="والدار اللي فالمغرب؟", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="نسيت الإيمو", at=0.5), dict(who=1, text="خلص دابا بالغرامة الصغيرة", at=3.5, bg="gold")]),
   dict(k="map", **MED, pins=["Casablanca"], at="والدار اللي فالمغرب؟", box=BIGMAP),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الميزانية والبانسيونات", src=S_MAN, items=[
   dict(k="chapter", num="04", title="الميزانية 2027", at=0.2, until="الميزانية باقية فالبرلمان"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="الميزانية باقية فالبرلمان", until="نبداو بالأكيد.", box=BIGMAP),
   dict(k="vs", at="نبداو بالأكيد.", until="ولكن الزيادة الكاملة", box=WIDE,
        right=dict(title="دابا", value="1.000 €", sub="lordi", icon="wallet", color="gold"),
        left=dict(title="يناير", value="1.032 €", sub="+3,2%", icon="trending-up", color="green"), gap=2.5),
   dict(k="text", text="1.500 € → 1.548 € lordi (+3,2%)", at="وبانسيون ديال ألف وخمس مية", until="ولكن الزيادة الكاملة", y=880, size=48),
   dict(k="bars", at="ولكن الزيادة الكاملة", until="ودابا المقترح الجديد", box=BAR, bars=[
     ["اليوم · 4 مرات", 2447.4, "2.447 €", "green"]]),
   dict(k="bars", at="ودابا المقترح الجديد", until="ولكن ردو البال، هادا", box=BAR, bars=[
     ["اليوم · 4 مرات", 2447.4, "2.447 €", "green"], ["المقترح · 5 مرات", 3059.25, "3.059 €", "gold"]]),
   dict(k="people", at="ولكن ردو البال، هادا", until="والتواريخ؟", box=FULL, people=["elder", "man"],
        say=[dict(who=0, text="عندي ألفين وتمن مية", at=0.5), dict(who=1, text="تسنى التصويت", at=3.5, bg="gold")]),
   dict(k="steps", at="والتواريخ؟", until="وإلى ما تصوتاتش", box=WIDE, steps=[
     ["التعديلات", "15/12"], ["القاعة", "18/12"], ["مجلس الشيوخ", "Senato"], ["آخر أجل", "31/12"]], gap=2.5, check_after=99),
   dict(k="text", text="esercizio provvisorio · solo se non approvata entro il 31/12", at="وإلى ما تصوتاتش", until="وشنو مع الماماوات؟", y=880, size=42),
   dict(k="cards", at="وشنو مع الماماوات؟", until="ونصيحة ديالنا: فهاد", box=WIDE, cols=2, cards=[
     ["heart", "مية أورو", "2027 · proposta"], ["users", "3 ولاد · الإعفاء", "fino al 31/12/2026"]], gap=3.0, focus=1, focus_at=6.0),
   dict(k="hub", at="ونصيحة ديالنا: فهاد", until="وحتى حد ما يطلب", box=HUBB, center=["alert-triangle", "بونوس جديد؟"],
        items=[["check", "تصوت؟", "green"], ["file-text", "الجريدة الرسمية", "blue"], ["building-bank", "الإينبس", "gold"], ["x", "كلام", "red"]], gap=1.3),
   dict(k="warn", text="الطلب فابور عند الباترونا", at="وحتى حد ما يطلب", until="إلى عجبك هاد الشرح"),
   dict(k="cta", at="إلى عجبك هاد الشرح", until="ونكملو.", text="ابوني فالقناة", sub="وشارك الفيديو"),
   dict(k="rows", at="الخلاصة ديال الميزانية", until="وإلى عندك سؤال على البانسيون", rows=[
     ("الزيادة", "3,2%", "الخلاصة ديال الميزانية"),
     ("العتبة", "3.059 € ?", "والعتبة ديال تلت آلاف"),
     ("التصويت", "31/12", "والتصويت قبل آخر العام."),
   ]),
   dict(k="people", at="وإلى عندك سؤال على البانسيون", box=FULL, people=["elder", "girl"],
        say=[dict(who=0, text="كتبت السؤال", at=0.5, bg="green")]),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الإضرابات والديكري والدار", src=S_STR, items=[
   dict(k="chapter", num="05", title="الإضرابات والديكري والدار", at=0.2, until="بزاف ديال المغاربة"),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="بزاف ديال المغاربة", until="نهار الاثنين ربعطاش", box=BIGMAP),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="نهار الاثنين ربعطاش", until="نهار التلات خمسطاش", box=L_BOX),
   dict(k="calendar", at="نهار الاثنين ربعطاش", until="نهار التلات خمسطاش", box=R_BOX, day=14, month=12, sub="Fiumicino · Ciampino"),
   dict(k="cards", at="نهار التلات خمسطاش", until="ونهار الأربعاء سطاش", box=WIDE, cols=2, cards=[
     ["car", "الطاكسيات", "15/12 · 8-22"], ["plane", "بولونيا", "15/12 · ENAV"]], gap=3.0),
   dict(k="calendar", at="ونهار الأربعاء سطاش", until="والخبر الزوين:", box=WIDE, day=16, month=12, sub="Italo · sciopero"),
   dict(k="vs", at="والخبر الزوين:", until="ولكن الكالاندريي ممكن", box=WIDE,
        right=dict(title="من", value="18/12", sub="franchigia", icon="calendar", color="green"),
        left=dict(title="حتى", value="7/1", sub="treni · aerei", icon="plane", color="green"), gap=2.5),
   dict(k="people", at="ولكن الكالاندريي ممكن", until="ودابا الديكري فلوسي.", box=FULL, people=["man", "hijab", "child"],
        say=[dict(who=0, text="نشوف السيت قبل", at=0.8, bg="green"), dict(who=1, text="والتيليفون معانا", at=4.0)]),
   dict(k="calendar", at="ودابا الديكري فلوسي.", until="ومن بعد الكليك داي", box=WIDE, day=13, month=12, sub="ore 20 · completare"),
   dict(k="steps", at="ومن بعد الكليك داي", until="وعاودها معانا", box=WIDE, steps=[
     ["الفلاحة الموسمية", "12/1"], ["السياحة الموسمية", "9/2"], ["الخدمة العادية", "16/2"], ["المساعدة فالديور", "18/2"]], gap=1.8, check_after=99),
   dict(k="warn", text="الطلب ما كيتشراش · نصب", at="وعاودها معانا", until="والطلب كيدار فالبورطال"),
   dict(k="big", text="165.850", sub="decreto flussi 2027", at="والعدد ديال العام الجاي", until="ودابا الإصلاحات ديال الدار."),
   dict(k="calendar", at="ودابا الإصلاحات ديال الدار.", until="فهاد العام، الدار", box=WIDE, day=31, month=12, sub="bonifico · lavori casa"),
   dict(k="vs", at="فهاد العام، الدار", until="والحساب ديالنا:", box=WIDE,
        right=dict(title="الدار ديالك", value="50%", sub="abitazione principale", icon="home", color="green"),
        left=dict(title="ديور أخرى", value="36%", sub="altre case", icon="home-dollar", color="gold"), gap=2.5),
   dict(k="bars", at="والحساب ديالنا:", until="وبونوس الأثاث", box=BAR, bars=[
     ["الدار ديالك · فالعام", 600, "600 €", "green"], ["دار ثانية · فالعام", 432, "432 €", "gold"]]),
   dict(k="text", text="12.000 € × 50% ÷ 10 = 600 € / anno", at="إصلاحات ديال طناش", until="ونفس الإصلاحات فدار", y=880, size=48),
   dict(k="text", text="mobili: 5.000 € × 50% ÷ 10 = 250 € / anno", at="وبونوس الأثاث", until="والشرط: الخلاص", y=540, size=60),
   dict(k="vs", at="والشرط: الخلاص", until="وشنو غادي يكون", box=WIDE,
        right=dict(title="البونيفيكو", value="إيه", sub="bonifico parlante", icon="building-bank", color="green"),
        left=dict(title="الكاش", value="لا", sub="contanti", icon="x", color="red"), gap=2.0),
   dict(k="people", at="والمهم: هادي ماشي", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="غادي تجيني الفلوس؟", at=0.5), dict(who=1, text="كتنقص من الضريبة", at=3.5, bg="gold")]),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: عائلة خديجة", src=S_CASE, items=[
   dict(k="chapter", num="06", title="مثال عملي: عائلة خديجة", at=0.2, until="العائلة ديال خديجة وحسن"),
   dict(k="map", view="north", pins=["Bergamo"], labels=True, at="العائلة ديال خديجة وحسن", until="حسن خدام فشركة", box=BIGMAP),
   dict(k="people", at="حسن خدام فشركة", until="شراو واحد الدار", box=FULL, people=["worker", "hijab", "child", "girl"],
        say=[dict(who=1, text="بديت فمارس", at=2.5, bg="green")]),
   dict(k="map", **MED, route=["Bergamo", "Nador", "plane"], at="شراو واحد الدار", until="الخطوة الأولى: بونوس", box=BIGMAP),
   dict(k="text", text="ISEE ≈ 19.000 € (esempio)", at="والإيزي ديالهم ديال", until="الخطوة الأولى: بونوس", y=880, size=48),
   dict(k="steps", at="الخطوة الأولى: بونوس", until="الخطوة الثانية: الكارطا", box=WIDE, steps=[
     ["الكونطرا", "1"], ["جوج ولاد", "2"], ["تحت 40.000 €", "3"], ["10 × 60 €", "600 €"]], gap=3.0, check_after=99),
   dict(k="vs", at="الخطوة الثانية: الكارطا", until="الخطوة الثالثة:", box=WIDE,
        right=dict(title="العتبة", value="15.000 €", sub="Carta", icon="credit-card", color="gold"),
        left=dict(title="خديجة وحسن", value="19.000 €", sub="ISEE", icon="x", color="red"), gap=2.5),
   dict(k="calendar", at="الخطوة الثالثة:", until="الخطوة الرابعة: الحمام.", box=WIDE, day=16, month=12, sub="16-17/12 · assegno unico"),
   dict(k="big", text="6.000 €", sub="الحمام · lavori bagno", at="الخطوة الرابعة: الحمام.", until="فهاد البونيفيكو كاينين"),
   dict(k="doc", at="فهاد البونيفيكو كاينين", until="الكوزالي، يعني", box=DOCB, title="BONIFICO", rows=BON, focus=0, tag="04", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="الكوزالي، يعني", until="الكود فيسكال ديال حسن", box=DOCB, title="BONIFICO", rows=BON, focus=0, tag="04 · CAUSALE", done=[], warn=[], doc_at=0.0),
   dict(k="doc", at="الكود فيسكال ديال حسن", until="النومرو ديال البارتيتا", box=DOCB, title="BONIFICO", rows=BON, focus=1, tag="03 · CODICE FISCALE", done=[0], warn=[], doc_at=0.0),
   dict(k="doc", at="النومرو ديال البارتيتا", until="والمبلغ.", box=DOCB, title="BONIFICO", rows=BON, focus=2, tag="02 · PARTITA IVA", done=[0, 1], warn=[], doc_at=0.0),
   dict(k="doc", at="والمبلغ.", until="الخطوة الخامسة: الإيمو.", box=DOCB, title="BONIFICO", rows=BON, focus=3, tag="01 · IMPORTO", done=[0, 1, 2], warn=[], doc_at=0.0),
   dict(k="text", text="6.000 € × 50% ÷ 10 = 300 € / anno", at="نص ستة آلاف", until="الخطوة الخامسة: الإيمو.", y=880, size=48),
   dict(k="cards", at="الخطوة الخامسة: الإيمو.", until="الخطوة السادسة:", box=WIDE, cols=2, cards=[
     ["home", "الدار ديالهم", "IMU 0 €"], ["home-dollar", "دار ثانية", "IMU"]], gap=2.0, focus=0, focus_at=4.0),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Nador"], labels=True, at="الخطوة السادسة:", until="الخطوة السابعة: السفر.", box=BIGMAP),
   dict(k="map", **MED, route=["Bergamo", "Casablanca", "plane"], at="الخطوة السابعة: السفر.", until="والأخطاء اللي خاصهم", box=BIGMAP),
   dict(k="steps", at="والأخطاء اللي خاصهم", until="وزيد خطوة تامنة", box=WIDE, steps=[
     ["آخر نهار", "1"], ["الكاش", "2"], ["نسيان الناظور", "3"], ["ميساج كذاب", "4"]], gap=3.0, check_after=99, bad=True),
   dict(k="calendar", at="وزيد خطوة تامنة", until="يعني التاريخ فات", box=L_BOX, day=10, month=12, sub="10/3/2027 − 90 giorni"),
   dict(k="people", at="يعني التاريخ فات", until="الحساب الكامل:", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="فات التاريخ؟", at=0.4), dict(who=1, text="دير الكيت دابا", at=3.0, bg="red")]),
   dict(k="vs", at="الحساب الكامل:", box=WIDE,
        right=dict(title="خديجة", value="600 €", sub="bonus mamme", icon="heart", color="green"),
        left=dict(title="حسن", value="300 €", sub="× 10 anni", icon="receipt-tax", color="gold"), gap=2.5),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="تمويلكوم، المؤسسة"),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="تمويلكوم، المؤسسة", until="الإعلان كان نهار", box=BIGMAP),
   dict(k="calendar", at="الإعلان كان نهار", until="شنو كيدير هاد المكتب؟", box=L_BOX, day=27, month=11, sub="Milano · Desk MDM"),
   dict(k="people", at="الإعلان كان نهار", until="شنو كيدير هاد المكتب؟", box=R_BOX, people=["man", "office"],
        say=[dict(who=0, text="عندي مشروع فالبلاد", at=1.0), dict(who=1, text="من التوفير للاستثمار", at=5.0, bg="green")]),
   dict(k="cards", at="شنو كيدير هاد المكتب؟", until="ومن بعد، الملف", box=WIDE, cols=3, cards=[
     ["building-store", "محل", "commercio"], ["building-factory", "شركة صغيرة", "PMI"], ["tractor", "الفلاحة", "agricoltura"]], gap=1.6),
   dict(k="steps", at="ومن بعد، الملف", until="والحاجة الزوينة", box=WIDE, steps=[
     ["المكتب", "Desk MDM"], ["الموافقة المبدئية", "accord"], ["البنوك الشريكة", "banche"]], gap=2.5, check_after=99),
   dict(k="vs", at="والحاجة الزوينة", until="المكتب موجود فالدار البيضاء", box=WIDE,
        right=dict(title="من إيطاليا", value="أونلاين", sub="a distanza", icon="phone", color="green"),
        left=dict(title="فالمغرب", value="الوراق", sub="firma e documenti", icon="file-text", color="gold"), gap=3.0),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Casablanca"], labels=True, at="المكتب موجود فالدار البيضاء", until="والإيميل والصفحة", box=BIGMAP),
   dict(k="text", text="deskmdm@tamwilcom.ma · tamwilcom.ma/desk-mdm", at="والإيميل والصفحة", until="ومن المنتوجات", y=540, size=60),
   dict(k="hub", at="ومن المنتوجات", until="نصيحة ديالنا: قبل", box=HUBB, center=["building-bank", "تمويل مميز"],
        items=[["percentage", "حتى 50%", "green"], ["coin-euro", "2% فالعام", "gold"], ["building-bank", "مع البنكة", "blue"], ["x", "ماشي للدار", "red"]], gap=1.3),
   dict(k="warn", text="ما تعطي فلوس لحتى وسيط", at="نصيحة ديالنا: قبل", until="ودابا الدرهم."),
   dict(k="vs", at="ودابا الدرهم.", until="ولكن قارن ديما", box=WIDE,
        right=dict(title="مع الأورو", value="مستقر", sub="26/11 - 2/12", icon="scale", color="green"),
        left=dict(title="مع الدولار", value="0,8%", sub="هبط", icon="trending-down", color="gold"), gap=3.0),
   dict(k="big", text="≈ 116,8", sub="مليار درهم · تحويلات حتى أكتوبر", at="والتحويلات ديال المغاربة", until="ولكن قارن ديما"),
   dict(k="vs", at="ولكن قارن ديما", until="وبما أن العطلة", box=WIDE,
        right=dict(title="البنكة", value="الصرف", sub="cambio", icon="building-bank", color="blue"),
        left=dict(title="الوكالة", value="المصاريف", sub="commissioni", icon="cash", color="gold"), gap=2.5),
   dict(k="icons", at="وبما أن العطلة", until="والطوموبيل بالماتريكولا", box=ICO, cols=3, items=[
     ["file-text", "الريسيفوتا", "green"], ["plane", "طيارة مباشرة", "blue"], ["cash", "10.000 أورو", "gold"]], gap=2.5),
   dict(k="big", text="180", sub="يوم فالعام · auto targa italiana", at="والطوموبيل بالماتريكولا", until="وتفكير ديال الوراق"),
   dict(k="cards", at="وتفكير ديال الوراق", box=WIDE, cols=2, cards=[
     ["license", "إي رخصتي", "E-Rokhsati"], ["fingerprint", "الفيش", "fiche anthropométrique"]], gap=2.5),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول:"),
   dict(k="people", at="السؤال الأول:", until="السؤال الثاني:", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="بادانطي وعندي جوج ولاد", at=0.4), dict(who=1, text="ماشي داخلة", at=4.5, bg="red")]),
   dict(k="people", at="السؤال الثاني:", until="السؤال الثالث:", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="شنو نشري؟", at=0.4), dict(who=1, text="أول شرية قبل 16", at=3.5, bg="green")]),
   dict(k="calendar", at="السؤال الثالث:", until="السؤال الرابع:", box=WIDE, day=31, month=12, sub="ogni ISEE scade"),
   dict(k="people", at="السؤال الرابع:", until="السؤال الخامس:", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="الأسينيو ما جاش", at=0.4), dict(who=1, text="بدلتي شي حاجة؟", at=3.5, bg="gold")]),
   dict(k="people", at="السؤال الخامس:", until="السؤال السادس:", box=FULL, people=["student", "elder"],
        say=[dict(who=0, text="الواليد عندو 2.800", at=0.4), dict(who=1, text="تسنى التصويت", at=4.5, bg="gold")]),
   dict(k="vs", at="السؤال السادس:", until="السؤال السابع:", box=WIDE,
        right=dict(title="دابا", value="60 €", sub="31/12", icon="check", color="green"),
        left=dict(title="العام الجاي", value="100 €", sub="proposta", icon="clock", color="gold"), gap=3.0),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="السؤال السابع:", until="السؤال التامن:", box=BIGMAP),
   dict(k="people", at="السؤال التامن:", until="السؤال التاسع:", box=FULL, people=["student", "worker"],
        say=[dict(who=0, text="غادي نسافر بإيطالو", at=0.4), dict(who=1, text="شوف السيت", at=3.5, bg="gold")]),
   dict(k="people", at="السؤال التاسع:", until="السؤال العاشر:", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="الإيمو على دار المغرب؟", at=0.4), dict(who=1, text="لا · ولكن الإيزي", at=3.5, bg="green")]),
   dict(k="vs", at="السؤال العاشر:", until="السؤال الحادي عشر:", box=WIDE,
        right=dict(title="البونيفيكو", value="إيه", sub="bonifico", icon="building-bank", color="green"),
        left=dict(title="الكاش", value="لا", sub="contanti", icon="x", color="red"), gap=3.0),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], labels=True, at="السؤال الحادي عشر:", until="السؤال التاني عشر:", box=BIGMAP),
   dict(k="people", at="السؤال التاني عشر:", until="السؤال التالت عشر:", box=FULL, people=["girl", "office"],
        say=[dict(who=0, text="ما عنديش السبيد", at=0.4), dict(who=1, text="الباترونا فابور", at=3.5, bg="green")]),
   dict(k="calendar", at="السؤال التالت عشر:", box=WIDE, day=25, month=12, sub="permesso 25/3/2027 − 90 giorni"),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص والتواريخ", at=0.2, until="الخبر الأول: بونوس"),
   dict(k="rows", at="الخبر الأول: بونوس", until="والمثال العملي", rows=[
     ("الماماوات", "720 €", "الخبر الأول: بونوس"),
     ("الكارطا", "16/12", "الخبر الثاني: الكارطا"),
     ("الأدي · الأسينيو", "15-17/12", "الخبر الثالث: الفلوس"),
     ("البانسيونات", "3,2%", "الخبر الرابع: الميزانية"),
     ("الإضرابات", "14-16/12", "الخبر الخامس: الإضرابات"),
   ]),
   dict(k="vs", at="والمثال العملي", until="ومن المغرب: المكتب", box=WIDE,
        right=dict(title="خديجة", value="600 €", sub="bonus mamme", icon="heart", color="green"),
        left=dict(title="حسن", value="300 €", sub="/ anno", icon="receipt-tax", color="gold"), gap=2.0),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="ومن المغرب: المكتب", until="ودابا التواريخ", box=BIGMAP),
   dict(k="steps", at="ودابا التواريخ", until="نهار خمسطاش دجنبر: الأدي", box=WIDE, steps=[
     ["الديكري · 20:00", "13/12"], ["الإضرابات", "14-16/12"]], gap=2.5, check_after=99),
   dict(k="steps", at="نهار خمسطاش دجنبر: الأدي", until="من تمنطاش دجنبر: الميزانية", box=WIDE, steps=[
     ["الأدي", "15/12"], ["الكارطا · الإيمو", "16/12"], ["الأسينيو", "16-17/12"]], gap=2.5, check_after=99),
   dict(k="steps", at="من تمنطاش دجنبر: الميزانية", until="تلاتة ديال النصائح", box=WIDE, steps=[
     ["الميزانية · الهدنة", "18/12"], ["الماماوات · البونيفيكو", "31/12"], ["الإيزي الجديد", "1/1"]], gap=2.5, check_after=99),
   dict(k="hub", at="تلاتة ديال النصائح", until="سيفي هاد الفيديو", box=HUBB, center=["clipboard-check", "النصائح"],
        items=[["clock", "ما تسناش", "gold"], ["home", "دار المغرب", "green"], ["alert-triangle", "غير القانون", "red"], ["id", "البيرميسو", "blue"]], gap=1.5),
   dict(k="people", at="سيفي هاد الفيديو", until="ابوني فالقناة، كل", box=FULL, people=["hijab", "man", "elder"],
        say=[dict(who=0, text="سيفيتو", at=1.0), dict(who=1, text="صيفطو ليا", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، كل", until="ونتا، واش درتي", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="people", at="ونتا، واش درتي", box=FULL, people=["woman", "girl"],
        say=[dict(who=0, text="درت الطلب", at=0.5, bg="green"), dict(who=1, text="كتب فالكومونتير", at=3.0)]),
 ]),
]

THUMB = dict(
  title=[("بونوس الماماوات", (236, 196, 96)), "الطلب قبل 31 دجنبر", "والكارطا قبل 16"],
  num="720 €", numsub="فالعام · 60 أورو فالشهر",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
