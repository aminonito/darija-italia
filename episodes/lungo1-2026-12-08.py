import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-08.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-08-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-08-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_DET = "L. 207/2024 art. 1 c. 11 · art. 12 c. 2-bis TUIR · EC News 27/1/2025 · InformazioneFiscale 2/3/2026 · Filodiritto · Edotto"
S_CON = "Edotto 3/12/2026 · InformazioneFiscale · InvestireOggi · Money.it 26/3/2026 · art. 12 TUIR"
S_FLU = "Min. Lavoro 1/10/2026 · Edotto · Eutekne 5/12/2026 · InformazioneFiscale 2/12 · QuiFinanza 24/11 · Sky TG24 1/12"
S_MAN = "Sky TG24 3/12 · QuotidianoContribuenti 5/12 · Trend-online 4/12 · BusinessOnline 26/11 · D.M. MEF-Lavoro (GU 24/11)"
S_AGE = "INPS · BusinessOnline 5/12 · Sky TG24 1/12 · InformazioneFiscale 30/11 · MIMIT via Teleborsa e ANSA 2/12 · Istat 30/11"
S_CASE = "Esempio di fantasia · art. 12 TUIR (miolegale) · Money.it 26/3/2026 · Sky TG24 25/3/2026 · calcoli nostri"
S_MAR = "MAP via Anwarpress 7/12 · Aljarida24 7/12 · La Vie Éco 2-4/12 · FesNews · Ecoactu · Hespress · Le Matin · FNH"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
BP = ["IMPONIBILE", "DETRAZIONI FAMILIARI A CARICO", "CONGUAGLIO", "NETTO"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · الخصم على العائلة فالمغرب", src=S_HOME, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="إلى ما زال ما مشترك", sub="الثلاثاء 8 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["man", "hijab", "student"],
        say=[dict(who=0, text="العائلة فالمغرب؟", at=0.8), dict(who=1, text="والضريبة؟", at=5.0)]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["users", "العائلة فالمغرب", "detrazioni"], ["receipt", "البوسطا", "conguaglio"], ["briefcase", "الديكري فلوسي", "9-13/12"],
     ["building-bank", "الميزانية", "manovra"], ["calendar", "الأجندة", "dicembre"]], gap=3.0),
   dict(k="map", view="north", pins=["Brescia"], labels=True, at="ومن بعد، مثال عملي", until="ومن المغرب، قانون", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Oujda"], at="ومن المغرب، قانون", until="قبل ما نبداو، جوج", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: الخصم", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "الكاف", "green"], ["scale", "القانون", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الخصم على العائلة فالمغرب", at="الخبر الأول: الخصم", until="علاش بدينا بهاد الخبر؟"),
   dict(k="map", **MED, route=["Brescia", "Casablanca", "plane"], at="علاش بدينا بهاد الخبر؟", until="فإيطاليا، اللي كيخدم", box=BIGMAP),
   dict(k="hub", at="فإيطاليا، اللي كيخدم", until="من الفاتح ديال يناير", box=HUBB, center=["receipt-tax", "الخصم"],
        items=[["heart", "الزوج", "red"], ["users", "الولاد الكبار", "green"], ["home", "الواليدين معاك", "gold"], ["receipt", "من الضريبة", "blue"]], gap=1.2),
   dict(k="text", text="DETRAZIONI PER FAMILIARI A CARICO", at="هادا هو اللي كيتسمى", until="من الفاتح ديال يناير", y=900, size=40),
   dict(k="calendar", at="من الفاتح ديال يناير", until="اللي ماشي مواطن إيطالي", box=WIDE, day=1, month=1, sub="2025 · L. 207/2024"),
   dict(k="cards", at="اللي ماشي مواطن إيطالي", until="يعني بالدارجة: مغربي", box=WIDE, cols=3, cards=[
     ["e-passport", "إيطالي", "OK"], ["world", "أوروبي", "UE · OK"], ["map-pin", "النرويج · إيسلندا", "SEE · OK"]], gap=1.2),
   dict(k="vs", at="يعني بالدارجة: مغربي", until="شكون ما تبدل ليه والو؟", box=WIDE,
        right=dict(title="قبل", value="الخصم", sub="2024", icon="check", color="green"),
        left=dict(title="دابا", value="لا", sub="العائلة فالمغرب", icon="x", color="red"), gap=2.0),
   dict(k="people", at="شكون ما تبدل ليه والو؟", until="والولاد الصغار؟", box=FULL, people=["office", "man"],
        say=[dict(who=0, text="الإيطاليين والأوروبيين: نفس الشي", at=0.6, bg="gold"), dict(who=1, text="العائلة معايا هنا؟", at=5.0)]),
   dict(k="bars", at="والولاد الصغار؟", until="وإمتى بان هادشي؟", box=BAR, bars=[
     ["تحت 21 عام", 21, "الأسينيو", "blue"], ["21 - 29 عام", 29, "الخصم", "green"]]),
   dict(k="steps", at="وإمتى بان هادشي؟", box=WIDE, steps=[
     ["الدخل", "2025"], ["الديكلاراسيون", "2026"], ["البوسطا", "المعلم"]], gap=2.5, check_after=99),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الكونكواليو ديال دجنبر", src=S_CON, items=[
   dict(k="chapter", num="02", title="الكونكواليو فالبوسطا", at=0.2, until="كل عام، فالبوسطا"),
   dict(k="people", at="كل عام، فالبوسطا", until="والنتيجة كتكون وحدة", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="علاش البوسطا تبدلات؟", at=0.6), dict(who=1, text="حساب آخر العام", at=5.0, bg="gold")]),
   dict(k="vs", at="والنتيجة كتكون وحدة", until="مثال بسيط ديالنا", box=WIDE,
        right=dict(title="تقطع أكثر", value="+", sub="كيرجعو ليك", icon="trending-up", color="green"),
        left=dict(title="تقطع أقل", value="-", sub="كتخلص الفرق", icon="trending-down", color="red"), gap=3.0),
   dict(k="bars", at="مثال بسيط ديالنا", until="وفهاد الحساب كيدخلو", box=BAR, bars=[
     ["اللي تقطع", 2500, "2.500 €", "gold"], ["الصحيح", 2800, "2.800 €", "red"], ["الفرق", 300, "300 €", "red"]]),
   dict(k="hub", at="وفهاد الحساب كيدخلو", until="وإمتى كيسالي؟", box=HUBB, center=["calculator", "الحساب"],
        items=[["users", "العائلة", "blue"], ["briefcase", "الخدمة", "green"], ["coin-euro", "الدخل الصغير", "gold"], ["receipt", "البوسطا", "red"]], gap=1.2),
   dict(k="big", text="فبراير", sub="CONGUAGLIO · آخر أجل", at="وإمتى كيسالي؟", until="دابا، شنو العلاقة"),
   dict(k="map", view="north", pins=["Brescia"], labels=True, at="دابا، شنو العلاقة", until="إذن، إلى عمرتي", box=L_BOX),
   dict(k="people", at="دابا، شنو العلاقة", until="إذن، إلى عمرتي", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="عمرت الورقة عند المعلم", at=3.0)]),
   dict(k="warn", text="العائلة فالمغرب ف الورقة؟ ممكن فرق تخلصو", at="إذن، إلى عمرتي", until="شنو تدير دابا؟"),
   dict(k="doc", at="أولا: شد آخر بوسطا", until="ثانيا: إلى لقيتي", box=DOCB, title="BUSTA PAGA",
        rows=BP, focus=1, tag="DETRAZIONI FAMILIARI A CARICO", done=[], warn=[], doc_at=0.3),
   dict(k="steps", at="ثانيا: إلى لقيتي", until="وإلى العائلة جات عندك؟", box=WIDE, steps=[
     ["شوف البوسطا", "1"], ["قول للمعلم", "2"], ["الكاف · الباترونا", "3"]], gap=2.5, check_after=99),
   dict(k="map", **MED, route=["Casablanca", "Brescia", "plane"], at="وإلى العائلة جات عندك؟", until="الشرط هو أن الدخل", box=BIGMAP),
   dict(k="bars", at="الشرط هو أن الدخل", until="وردو البال لواحد", box=BAR, bars=[
     ["الحد العادي", 2840.51, "2.840,51 €", "gold"], ["الولاد حتى 24", 4000, "4.000 €", "green"]]),
   dict(k="text", text="دخل الفرد من العائلة فالعام", at="الشرط هو أن الدخل", until="وردو البال لواحد", y=880, size=42),
   dict(k="icons", at="وردو البال لواحد", until="وإلى ما فهمتيش", box=ICO, cols=3, items=[
     ["receipt", "البوسطا", "gold"], ["file-text", "الإيزي", "blue"], ["id", "البيرميسو", "green"]], gap=1.5),
   dict(k="people", at="وإلى ما فهمتيش", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="ما فهمتش", at=0.5), dict(who=1, text="سول دابا", at=2.5, bg="green")]),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · الديكري فلوسي والأسينيو", src=S_FLU, items=[
   dict(k="chapter", num="03", title="الديكري فلوسي والأسينيو", at=0.2, until="نبداو بالديكري"),
   dict(k="map", **MED, route=["Beni Mellal", "Bergamo", "plane"], at="نبداو بالديكري", until="ولكن كاينة فرصة", box=BIGMAP),
   dict(k="steps", at="ولكن كاينة فرصة", until="ردو البال: هاد الأيام", box=WIDE, steps=[
     ["سالا", "7/12 · 20:00"], ["كيعاود يحل", "9/12 · 09:00"], ["آخر أجل", "13/12 · 20:00"]], gap=2.0, check_after=99),
   dict(k="vs", at="ردو البال: هاد الأيام", until="وشكون اللي كيدير", box=WIDE,
        right=dict(title="تكمل · تصلح", value="إيه", sub="طلب قديم", icon="check", color="green"),
        left=dict(title="طلب جديد", value="لا", sub="ممنوع", icon="x", color="red"), gap=2.0),
   dict(k="people", at="وشكون اللي كيدير", until="ومن بعد، الكليك", box=FULL, people=["office", "worker"],
        say=[dict(who=0, text="أنا المعلم: الطلب عليا", at=0.6, bg="green"), dict(who=1, text="وأنا نتسنا", at=4.0)]),
   dict(k="steps", at="ومن بعد، الكليك", until="والكوطا ديال العام", box=WIDE, steps=[
     ["الفلاحة", "12/1"], ["السياحة", "9/2"], ["ماشي موسمية", "16/2"], ["الديور", "18/2"]], gap=2.0, check_after=99),
   dict(k="bars", at="والكوطا ديال العام", until="ومن بعد ما يخرج", box=BAR, bars=[
     ["ماشي موسمية", 76200, "76.200", "blue"], ["الديور", 14000, "14.000", "gold"], ["موسمية", 89000, "89.000", "green"]]),
   dict(k="text", text="المجموع 165.850 · 2027", at="والكوطا ديال العام", until="ومن بعد ما يخرج", y=880, size=42),
   dict(k="hub", at="ومن بعد ما يخرج", until="ونصيحة مهمة، ديما", box=HUBB, center=["e-passport", "النولا أوسطا"],
        items=[["building-bank", "القنصلية", "blue"], ["plane", "الفيزا", "red"], ["calendar", "6 شهور", "gold"], ["file-text", "العقد · 15 يوم", "green"]], gap=1.2),
   dict(k="people", at="ونصيحة مهمة، ديما", until="دابا الأسينيو أونيكو", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="بيع ليا كونطرا", at=0.6, bg="red"), dict(who=1, text="نصبة!", at=3.0, bg="red")]),
   dict(k="calendar", at="ديال هاد الشهر كيتخلص", until="والعام الجاي؟", box=WIDE, day=16, month=12, sub="الأسينيو · وغدا 17"),
   dict(k="big", text="3,2%", sub="البانسيونات · GU 24/11", at="والعام الجاي؟", until="باش نعرفو الأرقام"),
   dict(k="bars", at="باش نعرفو الأرقام", until="شنو كيعني هادشي", box=BAR, bars=[
     ["الماكسيموم دابا", 203.80, "203,80 €", "gold"], ["تقدير 2027", 210, "210 €", "green"], ["المينيموم دابا", 58.30, "58,30 €", "gold"]]),
   dict(k="steps", at="شنو كيعني هادشي", until="وحاجة كبيرة: الإيزي", box=WIDE, steps=[
     ["يناير", "2026"], ["فبراير", "جديد"], ["الفرق", "من بعد"]], gap=2.0, check_after=99),
   dict(k="steps", at="وحاجة كبيرة: الإيزي", until="وفالإيزي الجديد", box=WIDE, steps=[
     ["31/12", "كيموت"], ["يناير", "جديد"], ["آخر فبراير", "100%"], ["مارس", "min"]], gap=2.0, check_after=99),
   dict(k="map", **MED, pins=["Nador"], at="وفالإيزي الجديد", until="وإلى كانت عندك شي مشكلة", box=BIGMAP),
   dict(k="people", at="وإلى كانت عندك شي مشكلة", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="الأسينيو ما دخلش", at=0.5), dict(who=1, text="الباترونا", at=3.0, bg="green")]),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الميزانية 2027 فالبرلمان", src=S_MAN, items=[
   dict(k="chapter", num="04", title="الميزانية 2027", at=0.2, until="أول حاجة خاصنا"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="أول حاجة خاصنا", until="شنو وقع هاد الأيام", box=L_BOX),
   dict(k="vs", at="أول حاجة خاصنا", until="شنو وقع هاد الأيام", box=R_BOX,
        right=dict(title="مشروع", value="إيه", sub="manovra", icon="file-text", color="gold"),
        left=dict(title="قانون", value="مازال", sub="", icon="x", color="red"), gap=2.0),
   dict(k="bars", at="شنو وقع هاد الأيام", until="ومن بين التعديلات", box=BAR, bars=[
     ["تعديلات الحكومة", 20, "20", "blue"], ["ترفضو 4/12", 26, "26", "red"], ["تقبلو", 0.4, "0", "gold"]]),
   dict(k="people", at="ومن بين التعديلات", until="علاش كيهمنا؟", box=FULL, people=["elder", "worker"],
        say=[dict(who=0, text="الآبي سوسيال؟", at=0.6), dict(who=1, text="بديت 1996 ولفوق", at=6.0)]),
   dict(k="big", text="1.500 €", sub="الماكسيموم فالشهر · خام", at="والتعويض كيوصل", until="علاش كيهمنا؟"),
   dict(k="big", text="1996", sub="contributivi puri · من بعد", at="علاش كيهمنا؟", until="ولكن ردو البال: هادا"),
   dict(k="warn", text="باقي مقترح · ما تصوتش عليه", at="ولكن ردو البال: هادا", until="وباش نتفكرو"),
   dict(k="hub", at="وباش نتفكرو", until="والكالاندريي", box=HUBB, center=["clock", "63 · 5 شهور"],
        items=[["briefcase", "بلا خدمة", "blue"], ["heart", "كتعتني بالعائلة", "red"], ["stethoscope", "إعاقة", "gold"], ["tool", "خدمة صعيبة", "green"]], gap=1.2),
   dict(k="steps", at="والكالاندريي", until="والقانون خاصو يتصادق", box=WIDE, steps=[
     ["التصويت", "9/12"], ["الحكومة", "10/12"], ["اللجنة", "15-16/12"], ["القاعة", "18/12"], ["مجلس الشيوخ", "..."]], gap=2.0, check_after=99),
   dict(k="calendar", at="والقانون خاصو يتصادق", until="شنو اللي رسمي دابا؟", box=WIDE, day=31, month=12, sub="آخر أجل للميزانية"),
   dict(k="vs", at="شنو اللي رسمي دابا؟", until="وشنو اللي باقي غير كلام؟", box=WIDE,
        right=dict(title="بانسيون", value="1.000 €", sub="خام", icon="wallet", color="gold"),
        left=dict(title="يناير 2027", value="1.032 €", sub="3,2%", icon="trending-up", color="green"), gap=2.5),
   dict(k="cards", at="وشنو اللي باقي غير كلام؟", until="إذن، إلى شي واحد", box=WIDE, cols=3, cards=[
     ["clock", "كوطا 64", "proposta"], ["heart", "أوبسيوني دونا", "proposta"], ["receipt-tax", "الروتاماسيوني", "proposta"]], gap=1.5),
   dict(k="people", at="إذن، إلى شي واحد", until="وفالبونس ديال الماماوات", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="ولا قانون؟", at=0.6), dict(who=1, text="تسنا الجريدة الرسمية", at=4.0, bg="gold")]),
   dict(k="icons", at="وفالبونس ديال الماماوات", until="إلى عجبك هاد الشرح", box=ICO, cols=2, items=[
     ["check", "2026 · رسمي", "green"], ["clock", "2027 · ما واضحش", "gold"]], gap=1.5),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الأجندة ديال دجنبر", src=S_AGE, items=[
   dict(k="chapter", num="05", title="الأجندة ديال دجنبر", at=0.2, until="اليوم الثلاثاء تمنية"),
   dict(k="people", at="اليوم الثلاثاء تمنية", until="خمسطاش دجنبر: الأدي", box=FULL, people=["girl", "woman"],
        say=[dict(who=0, text="اليوم عيد", at=0.5), dict(who=1, text="الإدارات مسدودة", at=2.5, bg="gold")]),
   dict(k="calendar", at="خمسطاش دجنبر: الأدي", until="والشروط، باش نعاودوهم", box=WIDE, day=15, month=12, sub="الأدي · الطلبات الجديدة"),
   dict(k="vs", at="والشروط، باش نعاودوهم", until="ستاش دجنبر: جوج", box=WIDE,
        right=dict(title="الإيزي", value="10.140 €", sub="الحد", icon="file-text", color="gold"),
        left=dict(title="الدخل", value="صغير", sub="العائلة", icon="wallet", color="blue"), gap=2.0),
   dict(k="calendar", at="ستاش دجنبر: جوج", until="الأولى: الإيمو", box=WIDE, day=16, month=12, sub="الإيمو · الكارطا"),
   dict(k="map", view="italy", pins=["Milano", "Napoli"], labels=False, at="الأولى: الإيمو", until="مثال ديالنا: إلى الإيمو", box=L_BOX),
   dict(k="icons", at="الأولى: الإيمو", until="مثال ديالنا: إلى الإيمو", box=R_BOX, cols=1, items=[
     ["home", "الدار الثانية", "gold"], ["key", "الدار المكرية", "blue"]], gap=1.5),
   dict(k="bars", at="مثال ديالنا: إلى الإيمو", until="الثانية: الكارطا", box=BAR, bars=[
     ["العام كامل", 722, "722 €", "gold"], ["يونيو", 361, "361 €", "green"], ["دجنبر", 361, "361 €", "red"]]),
   dict(k="cards", at="الثانية: الكارطا", until="ستاش وسبعطاش دجنبر", box=WIDE, cols=2, cards=[
     ["shopping-cart", "الماكلة", "500 € · Dedicata a te"], ["credit-card", "أول شرية", "entro 16/12"]], gap=1.5, focus=1, focus_at=4.0),
   dict(k="steps", at="ستاش وسبعطاش دجنبر", until="وقبل عيد الميلاد", box=WIDE, steps=[
     ["الأسينيو", "16-17/12"], ["الأدي", "23/12"]], gap=2.0, check_after=99),
   dict(k="people", at="وقبل عيد الميلاد", until="وكيفاش كتحسب؟", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="التريديتشيزيما إمتى؟", at=0.5), dict(who=1, text="على حساب الكونطرا", at=3.5, bg="gold")]),
   dict(k="vs", at="وكيفاش كتحسب؟", until="واحد وتلاتين دجنبر: جوج", box=WIDE,
        right=dict(title="فالشهر · 9 شهور", value="1.600 €", sub="1.600 × 9 / 12", icon="calculator", color="gold"),
        left=dict(title="التريديتشيزيما", value="1.200 €", sub="خام", icon="coin-euro", color="green"), gap=2.5),
   dict(k="calendar", at="واحد وتلاتين دجنبر: جوج", until="الأول: البونس", box=WIDE, day=31, month=12, sub="الماماوات · الإيزي"),
   dict(k="hub", at="الأول: البونس", until="الثاني: الإيزي", box=HUBB, center=["heart", "البونس ديال الماماوات"],
        items=[["coin-euro", "60 € · 720 €", "gold"], ["users", "جوج ولاد ولا كثر", "blue"], ["briefcase", "40.000 €", "green"], ["x", "الديور لا", "red"]], gap=1.2),
   dict(k="bars", at="ودابا الليصانص", until="مثال ديالنا: خمسين لتر", box=BAR, bars=[
     ["الليصانص", 1.906, "1,906 €/l", "gold"], ["المازوط", 2.179, "2,179 €/l", "red"]]),
   dict(k="text", text="MIMIT · self · 2/12/2026", at="ودابا الليصانص", until="مثال ديالنا: خمسين لتر", y=880, size=40),
   dict(k="vs", at="مثال ديالنا: خمسين لتر", until="إلى غادي تسافر", box=WIDE,
        right=dict(title="50 l المازوط", value="109 €", sub="تقريبا", icon="gas-station", color="red"),
        left=dict(title="50 l الليصانص", value="95 €", sub="تقريبا", icon="gas-station", color="gold"), gap=2.0),
   dict(k="map", **MED, route=["Genova", "Tanger", "ship"], at="إلى غادي تسافر", until="وعلى ذكر الأثمنة", box=BIGMAP),
   dict(k="big", text="5,5%", sub="Istat · novembre 2026", at="وعلى ذكر الأثمنة", until="ونصيحة: كتب هاد"),
   dict(k="people", at="ونصيحة: كتب هاد", box=FULL, people=["hijab", "man"],
        say=[dict(who=0, text="كتبتهم فالتيليفون", at=0.6, bg="green")]),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: شحال كتخسر العائلة", src=S_CASE, items=[
   dict(k="chapter", num="06", title="مثال عملي: شحال كتخسر العائلة", at=0.2, until="هاد العائلة من الخيال"),
   dict(k="map", view="north", pins=["Brescia"], labels=True, at="هاد العائلة من الخيال", until="المرا ديالو نعيمة", box=L_BOX),
   dict(k="people", at="رشيد، مغربي، كيخدم", until="المرا ديالو نعيمة", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="رشيد · 25.000 €", at=1.0)]),
   dict(k="map", view="maroc", pins=["Oujda"], labels=True, at="المرا ديالو نعيمة", until="وعندهم جوج ولاد", box=BIGMAP),
   dict(k="people", at="وعندهم جوج ولاد", until="أول حاجة: نقراو", box=FULL, people=["hijab", "student", "girl"],
        say=[dict(who=1, text="ياسين · 22", at=0.6), dict(who=2, text="سلمى · 25", at=3.0)]),
   dict(k="doc", at="أول حاجة: نقراو", until="السطر الأول: الإمبونيبيلي", box=DOCB, title="BUSTA PAGA",
        rows=BP, focus=None, tag="BUSTA PAGA", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="السطر الأول: الإمبونيبيلي", until="السطر الثاني: الخصم", box=DOCB, title="BUSTA PAGA",
        rows=BP, focus=0, tag="04 · IMPONIBILE", done=[], warn=[], doc_at=0.2),
   dict(k="doc", at="السطر الثاني: الخصم", until="السطر الثالث: الكونكواليو", box=DOCB, title="BUSTA PAGA",
        rows=BP, focus=1, tag="03 · DETRAZIONI FAMILIARI", done=[0], warn=[1], doc_at=0.2),
   dict(k="doc", at="السطر الثالث: الكونكواليو", until="السطر الرابع: النيتو", box=DOCB, title="BUSTA PAGA",
        rows=BP, focus=2, tag="02 · CONGUAGLIO", done=[0], warn=[1], doc_at=0.2),
   dict(k="doc", at="السطر الرابع: النيتو", until="دابا الحساب.", box=DOCB, title="BUSTA PAGA",
        rows=BP, focus=3, tag="01 · NETTO", done=[0, 2], warn=[1], doc_at=0.2),
   dict(k="big", text="690 €", sub="المرا · فالعام", at="على المرا، مع دخل", until="على كل ولد من بين"),
   dict(k="bars", at="على كل ولد من بين", until="المجموع: تقريبا", box=BAR, bars=[
     ["الماكسيموم", 950, "950 €", "gold"], ["ياسين", 734.09, "734 €", "green"], ["سلمى", 734.09, "734 €", "green"]]),
   dict(k="vs", at="المجموع: تقريبا", until="وهاد الحساب ديالنا", box=WIDE,
        right=dict(title="فالعام", value="2.158 €", sub="690 + 734 + 734", icon="calculator", color="red"),
        left=dict(title="فالشهر", value="180 €", sub="تقريبا", icon="wallet", color="red"), gap=2.5),
   dict(k="text", text="حساب تقريبي · calcolo nostro", at="وهاد الحساب ديالنا", until="دابا، من ألفين", y=880, size=42),
   dict(k="vs", at="دابا، من ألفين", until="وإلى المعلم كمل", box=WIDE,
        right=dict(title="قبل 2025", value="2.158 €", sub="خصم", icon="check", color="green"),
        left=dict(title="من 2025", value="0 €", sub="العائلة فالمغرب", icon="x", color="red"), gap=2.0),
   dict(k="warn", text="المعلم باقي كيحسب الخصم؟ الفرق ممكن يكبر مع عامين", at="وإلى المعلم كمل", until="وشنو كيقدر يدير"),
   dict(k="steps", at="وشنو كيقدر يدير", until="ودابا الوجه الآخر", box=WIDE, steps=[
     ["البوسطا", "1"], ["المعلم", "2"], ["الكاف", "3"]], gap=1.5, check_after=99),
   dict(k="map", **MED, route=["Oujda", "Brescia", "plane"], at="ودابا الوجه الآخر", until="ولكن ردو البال: التجمع", box=BIGMAP),
   dict(k="people", at="ولكن ردو البال: التجمع", until="والغلطات اللي كيديروها", box=FULL, people=["hijab", "office"],
        say=[dict(who=0, text="نجي لبريشا؟", at=0.5), dict(who=1, text="الدخل والدار", at=3.0, bg="gold")]),
   dict(k="steps", bad=True, at="والغلطات اللي كيديروها", until="وإلى عندك غير المرا", box=WIDE, steps=[
     ["الورقة القديمة", "x"], ["تسنا الفرق", "x"], ["الأسينيو كيعوض", "x"], ["الحيلة", "x"]], gap=4.0, check_after=99),
   dict(k="vs", at="وإلى عندك غير المرا", until="الخلاصة: ماشي غير", box=WIDE,
        right=dict(title="غير المرا", value="690 €", sub="فالعام", icon="heart", color="gold"),
        left=dict(title="فالشهر", value="57 €", sub="تقريبا", icon="wallet", color="gold"), gap=2.0),
   dict(k="people", at="الخلاصة: ماشي غير", box=FULL, people=["worker", "woman"],
        say=[dict(who=0, text="دابا عرفت فين أنا", at=0.6, bg="green")]),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="الخبر الأول: قانون"),
   dict(k="map", view="maroc", pins=["Rabat"], labels=True, at="الخبر الأول: قانون", until="مجلس النواب صوت", box=BIGMAP),
   dict(k="bars", at="مجلس النواب صوت", until="شنو فيه؟", box=BAR, bars=[
     ["مع", 191, "191", "green"], ["ضد", 128, "128", "red"], ["امتنعو", 8, "8", "gold"]]),
   dict(k="text", text="7/12/2026 · القراءة الثانية · loi de finances 2027", at="مجلس النواب صوت", until="شنو فيه؟", y=880, size=40),
   dict(k="big", text="700 DH", sub="max 4.200 DH", at="شنو فيه؟", until="والرسوم ديال الديوانة"),
   dict(k="bars", at="والرسوم ديال الديوانة", until="والحكومة رفضات", box=BAR, bars=[
     ["قبل", 2.5, "2,5%", "gold"], ["2027", 10, "10%", "red"]]),
   dict(k="icons", at="والحكومة رفضات", until="واش فيه شي حاجة", box=ICO, cols=2, items=[
     ["x", "80.000 DH", "red"], ["x", "40%", "red"]], gap=1.5),
   dict(k="people", at="واش فيه شي حاجة", until="الخبر الثاني: الفلوس", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="وحنا اللي برا؟", at=0.5), dict(who=1, text="والو خاص بالجالية", at=3.0, bg="gold")]),
   dict(k="big", text="116,8", sub="مليار درهم · آخر أكتوبر", at="الخبر الثاني: الفلوس", until="والأورو؟"),
   dict(k="vs", at="والأورو؟", until="الخبر الثالث: البيرمي", box=WIDE,
        right=dict(title="1 €", value="10,96 DH", sub="نص نونبر", icon="currency-euro", color="gold"),
        left=dict(title="1.000 €", value="10.960 DH", sub="قبل المصاريف", icon="cash", color="green"), gap=2.5),
   dict(k="cards", at="الخبر الثالث: البيرمي", until="كيفاش؟ كتدخل", box=WIDE, cols=3, cards=[
     ["license", "التجديد", "E-Rokhsati"], ["alert-triangle", "ضاع · تسرق", "duplicata"], ["file-text", "المعلومات", "relevé"]], gap=1.5),
   dict(k="steps", at="كيفاش؟ كتدخل", until="ولكن ردو البال: البيرمي", box=WIDE, steps=[
     ["الهوية الرقمية", "1"], ["الشهادة · التصويرة", "2"], ["الخلاص بالكود", "3"]], gap=2.0, check_after=99),
   dict(k="map", view="maroc", pins=["Casablanca"], labels=True, at="ولكن ردو البال: البيرمي", until="وحسب اللي قالو", box=BIGMAP),
   dict(k="bars", at="وحسب اللي قالو", until="إذن، إلى غادي تنزل", box=BAR, bars=[
     ["قبل", 3, "3", "red"], ["دابا", 1, "1", "green"]]),
   dict(k="people", at="وتذكير مهم: هنا", until="وتذكير آخر", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="البيرمي المغربي؟", at=0.5), dict(who=1, text="عام واحد من الريزيدينسا", at=3.0, bg="gold")]),
   dict(k="icons", at="وتذكير آخر", until="ونصائح للعطلة", box=ICO, cols=3, items=[
     ["fingerprint", "السوابق", "gold"], ["world", "أونلاين", "blue"], ["building-bank", "القنصلية", "green"]], gap=1.5),
   dict(k="hub", at="ونصائح للعطلة", box=HUBB, center=["luggage", "العطلة"],
        items=[["receipt", "الوصل", "gold"], ["plane", "طيارة مباشرة", "blue"], ["e-passport", "الباسبور", "green"], ["id", "البطاقة الوطنية", "red"]], gap=1.5),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول:"),
   dict(k="people", at="السؤال الأول:", until="السؤال الثاني:", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="المرا فالمغرب؟", at=0.4), dict(who=1, text="ما بقاش الخصم", at=3.5, bg="gold")]),
   dict(k="people", at="السؤال الثاني:", until="السؤال الثالث:", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="عندي الكارطا", at=0.4), dict(who=1, text="القاعدة على الجنسية", at=3.5, bg="gold")]),
   dict(k="people", at="السؤال الثالث:", until="السؤال الرابع:", box=FULL, people=["elder", "office"],
        say=[dict(who=0, text="خديت الجنسية", at=0.4), dict(who=1, text="سول الكاف", at=3.5, bg="green")]),
   dict(k="bars", at="السؤال الرابع:", until="السؤال الخامس:", box=BAR, bars=[
     ["19 عام", 19, "الأسينيو", "blue"], ["21 - 29", 29, "الخصم", "green"]]),
   dict(k="doc", at="السؤال الخامس:", until="السؤال السادس:", box=DOCB, title="BUSTA PAGA",
        rows=BP, focus=2, tag="CONGUAGLIO", done=[], warn=[], doc_at=0.2),
   dict(k="people", at="السؤال السادس:", until="السؤال السابع:", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="المعلم باقي كيحسب", at=0.4), dict(who=1, text="قول ليه دابا", at=3.5, bg="green")]),
   dict(k="vs", at="السؤال السابع:", until="السؤال الثامن:", box=WIDE,
        right=dict(title="9-13/12", value="تكمل", sub="طلب قديم", icon="check", color="green"),
        left=dict(title="طلب جديد", value="لا", sub="", icon="x", color="red"), gap=2.0),
   dict(k="people", at="السؤال الثامن:", until="السؤال التاسع:", box=FULL, people=["elder", "man"],
        say=[dict(who=0, text="كوطا 64؟", at=0.4), dict(who=1, text="مقترح", at=2.5, bg="gold")]),
   dict(k="calendar", at="السؤال التاسع:", until="السؤال العاشر:", box=WIDE, day=16, month=12, sub="أول شرية بالكارطا"),
   dict(k="map", **MED, route=["Torino", "Casablanca", "plane"], at="السؤال العاشر:", until="السؤال الحادي عشر:", box=BIGMAP),
   dict(k="steps", at="السؤال الحادي عشر:", until="السؤال الثاني عشر:", box=WIDE, steps=[
     ["يناير", "DSU"], ["آخر فبراير", "100%"], ["المغرب", "الدار · الحساب"]], gap=2.0, check_after=99),
   dict(k="people", at="السؤال الثاني عشر:", until="السؤال الثالث عشر:", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="كنخدم فالديور", at=0.4), dict(who=1, text="ما داخلاش", at=3.0, bg="red")]),
   dict(k="people", at="السؤال الثالث عشر:", until="السؤال الرابع عشر:", box=FULL, people=["elder", "girl"],
        say=[dict(who=0, text="الواليدين فالمغرب؟", at=0.4), dict(who=1, text="غير إلى ساكنين معاك", at=3.0, bg="gold")]),
   dict(k="people", at="السؤال الرابع عشر:", until="السؤال الخامس عشر:", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="شوية بشوية؟", at=0.4), dict(who=1, text="سول المعلم", at=3.0, bg="green")]),
   dict(k="map", **MED, route=["Bologna", "Fes"], at="السؤال الخامس عشر:", until="وإلى عندك سؤال آخر", box=BIGMAP),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص والتواريخ", at=0.2, until="الخبر الأول: من"),
   dict(k="rows", at="الخبر الأول: من", until="والمثال العملي", rows=[
     ("العائلة برا إيطاليا", "2025", "الخبر الأول: من"),
     ("الكونكواليو", "BUSTA PAGA", "الخبر الثاني: الكونكواليو"),
     ("الديكري فلوسي", "9-13/12", "الخبر الثالث: الديكري"),
     ("البانسيونات", "3,2%", "الخبر الرابع: الميزانية"),
     ("الأجندة", "15/12 · 31/12", "الخبر الخامس: الأجندة"),
   ]),
   dict(k="vs", at="والمثال العملي", until="ومن المغرب: قانون", box=WIDE,
        right=dict(title="عائلة رشيد", value="2.158 €", sub="فالعام", icon="users", color="red"),
        left=dict(title="فالشهر", value="180 €", sub="تقريبا", icon="wallet", color="red"), gap=2.0),
   dict(k="map", view="maroc", pins=["Rabat"], labels=True, at="ومن المغرب: قانون", until="تلاتة ديال النصائح", box=BIGMAP),
   dict(k="hub", at="تلاتة ديال النصائح", until="وإلى بغيتي تفهم", box=HUBB, center=["check", "النصائح"],
        items=[["receipt", "البوسطا", "green"], ["file-text", "الإيزي", "blue"], ["alert-triangle", "الخبار الكذابة", "red"], ["luggage", "الوراق", "gold"]], gap=2.5),
   dict(k="people", at="وإلى بغيتي تفهم", until="ودابا التواريخ", box=FULL, people=["worker", "hijab"],
        say=[dict(who=0, text="الفصل 06", at=0.5, bg="gold")]),
   dict(k="steps", at="ودابا التواريخ", until="ستاش دجنبر: الإيمو", box=WIDE, steps=[
     ["الديكري فلوسي", "9-13/12"], ["الأدي", "15/12"]], gap=1.5, check_after=99),
   dict(k="steps", at="ستاش دجنبر: الإيمو", until="إلى كان عندك سؤال", box=WIDE, steps=[
     ["الإيمو · الكارطا", "16/12"], ["الأسينيو", "16-17/12"], ["الميزانية", "18/12"], ["الأدي", "23/12"], ["الماماوات · الإيزي", "31/12"]], gap=1.8, check_after=99),
   dict(k="cta", at="إلى كان عندك سؤال", until="وسيفي هاد الفيديو", text="كتب سؤالك", sub="فالكومونتير"),
   dict(k="people", at="وسيفي هاد الفيديو", until="ابوني فالقناة، وفعل", box=FULL, people=["worker", "hijab", "girl"],
        say=[dict(who=0, text="سيفيتو", at=1.0), dict(who=2, text="صيفطو لبابا", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، وفعل", until="وفالنشرات الجاية", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="cards", at="وفالنشرات الجاية", until="هادا محتوى إخباري", box=WIDE, cols=3, cards=[
     ["file-text", "الميزانية", "voti"], ["users", "الأسينيو", "INPS 2027"], ["building-bank", "المغرب", "Bulletin officiel"]], gap=2.0),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="هادا محتوى إخباري", box=BIGMAP),
 ]),
]

THUMB = dict(
  title=[("العائلة فالمغرب؟", (236, 196, 96)), "الخصم ديال الضريبة ما بقاش", "شوف البوسطا ديال دجنبر"],
  num="2.158 €", numsub="فالعام · مثال: المرا وجوج ولاد",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
