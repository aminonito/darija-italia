import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-05.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-05-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-05-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_CASH = "Art. 49 D.Lgs. 231/2007 (L. 197/2022) · Money.it agg. 3/12/2026 · BlogSicilia 30/3/2026 · Fiscomania · deQuo"
S_FLU = "Min. Lavoro circ. 7185 (1/10/2026) · Stranieri in Italia · Trasporti-Italia 3/12 · Agenziewki 3/12"
S_IST = "Istat prezzi nov. 2026 (provv.) · Istat occupati ott. 2026 · Istat PIL III trim. · ANSA 2-3/12 · ItaliaOggi · Teleborsa"
S_MAN = "Sky TG24 3/12 · QuotidianoContribuenti 5/12 · ItaliaOggi 27/11 · InformazioneFiscale · D.M. MEF 13/11/2026 (GU 24/11)"
S_AGE = "InformazioneFiscale 30/11 · Trend-online 1/12 · Money.it 1/12 · QuiFinanza 25/11 · Edotto · BusinessOnline"
S_CASE = "Esempio di fantasia · calcoli nostri · fonti dei capitoli 01-05"
S_MAR = "La Vie Éco 4/12 · Hespress 4/12 · Le Matin 2/12 · Le360 1/12 · Bladi 5/12 · Aldar 4/12 · Yabiladi 30/11 · FNH 25/11 · Le Matin 24/11"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
BON = ["ORDINANTE", "BENEFICIARIO / IBAN", "IMPORTO", "CAUSALE"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · الكاش: الحد 5.000 أورو", src=S_HOME, items=[
   dict(k="head", text="نشرة اليوم", at=0.2, until="إلى ما زال ما مشترك", sub="السبت 5 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["man", "hijab", "worker"],
        say=[dict(who=0, text="نخلص كاش؟", at=0.8), dict(who=2, text="والديكري فلوسي؟", at=5.0)]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["cash", "الكاش", "contanti"], ["briefcase", "الديكري فلوسي", "7/12"], ["chart-bar", "الإستات", "Istat"],
     ["building-bank", "الميزانية", "manovra"], ["calendar", "دجنبر", "الأجندة"]], gap=3.5),
   dict(k="map", view="north", pins=["Milano"], labels=True, at="ومن بعد، مثال عملي", until="قبل ما نبداو، جوج", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: الكاش.", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "البنكة", "green"], ["scale", "الكاف", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الكاش فإيطاليا", at="الخبر الأول: الكاش.", until="بزاف ديال الناس منا كيتعاملو"),
   dict(k="icons", at="بزاف ديال الناس منا كيتعاملو", until="ولكن فإيطاليا كاين حد", box=ICO, cols=3, items=[
     ["car", "طوموبيل مستعملة", "blue"], ["tool", "خدمة فالدار", "gold"], ["users", "سلف للعائلة", "green"]], gap=1.5),
   dict(k="big", text="5.000 €", sub="من هنا لفوق · الكاش ممنوع", at="ولكن فإيطاليا كاين حد", until="يعني الماكسيموم بالكاش"),
   dict(k="big", text="4.999,99 €", sub="الماكسيموم بالكاش", at="يعني الماكسيموم بالكاش", until="من خمسة آلاف لفوق"),
   dict(k="hub", at="من خمسة آلاف لفوق", until="هاد القاعدة ما تبدلاتش", box=HUBB, center=["coin-euro", "5.000 أورو ولا كثر"],
        items=[["building-bank", "الفيرمون", "green"], ["credit-card", "الكارطا", "blue"], ["file-text", "الشيك", "gold"], ["x", "الكاش", "red"]], gap=0.9),
   dict(k="text", text="D.Lgs. 231/2007 · art. 49 · L. 197/2022", at="هاد القاعدة ما تبدلاتش", until="شنو هي القسمة الممنوعة؟", y=880, size=40),
   dict(k="vs", at="شنو هي القسمة الممنوعة؟", until="والقانون ما كيخالفش", box=WIDE,
        right=dict(title="طوموبيل", value="8.000 €", sub="خلاص واحد", icon="car", color="gold"),
        left=dict(title="4.000 + 4.000", value="ممنوع", sub="القسمة", icon="x", color="red"), gap=3.0),
   dict(k="people", at="والقانون ما كيخالفش", until="والهدية؟", box=FULL, people=["man", "worker"],
        say=[dict(who=0, text="خلصت", at=0.5, bg="red"), dict(who=1, text="شديت", at=1.5, bg="red")]),
   dict(k="vs", at="والهدية؟", until="وتحط الكاش ديالك", box=WIDE,
        right=dict(title="6.000 أورو كاش", value="لا", sub="هدية للولد", icon="cash", color="red"),
        left=dict(title="فيرمون", value="إيه", sub="بلا مشكل", icon="building-bank", color="green"), gap=3.0),
   dict(k="icons", at="وتحط الكاش ديالك", until="وإلى كنتي كتصيفط", box=ICO, cols=3, items=[
     ["receipt", "الفيش", "green"], ["file-text", "الكونطرا", "blue"], ["report-money", "منين جات؟", "gold"]], gap=1.2),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="وإلى كنتي كتصيفط", until="وفأوروبا، كاين قانون", box=BIGMAP),
   dict(k="bars", at="وفأوروبا، كاين قانون", box=BAR, bars=[
     ["إيطاليا دابا", 5000, "5.000 €", "gold"], ["أوروبا 2027", 10000, "10.000 €", "blue"]]),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الديكري فلوسي: آخر أجل", src=S_FLU, items=[
   dict(k="chapter", num="02", title="الديكري فلوسي 2027", at=0.2, until="إلى عندك شي واحد فالمغرب"),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="إلى عندك شي واحد فالمغرب", until="أولا، شكون اللي كيدير", box=BIGMAP),
   dict(k="people", at="أولا، شكون اللي كيدير", until="وكيخصو السبيد", box=FULL, people=["office", "worker"],
        say=[dict(who=1, text="نديرو أنا الطلب؟", at=0.6), dict(who=0, text="لا، المعلم", at=3.5, bg="green")]),
   dict(k="hub", at="وكيخصو السبيد", until="ثانيا، المرحلة دابا", box=HUBB, center=["world", "البورطال"],
        items=[["id", "SPID / CIE", "blue"], ["mail", "PEC", "gold"], ["briefcase", "المعلم", "green"], ["building-bank", "الوزارة", "red"]], gap=0.9),
   dict(k="calendar", at="ثانيا، المرحلة دابا", until="وشنو كيخص فالطلب؟", box=WIDE, day=7, month=12, sub="الاثنين · 20:00"),
   dict(k="icons", at="وشنو كيخص فالطلب؟", until="ثالثا، من بعد الأجل", box=ICO, cols=4, items=[
     ["e-passport", "الباسبور", "blue"], ["building-factory", "الشركة", "gold"], ["file-text", "الكونطرا", "green"], ["home", "السكنى", "red"]], gap=1.4),
   dict(k="vs", at="ثالثا، من بعد الأجل", until="رابعا، التواريخ", box=WIDE,
        right=dict(title="9 حتى 13/12", value="تكمل", sub="طلب بديتيه", icon="check", color="green"),
        left=dict(title="طلب جديد", value="لا", sub="9 حتى 13/12", icon="x", color="red"), gap=3.0),
   dict(k="steps", at="رابعا، التواريخ", until="شحال ديال البلايص؟", box=WIDE, steps=[
     ["الفلاحة", "12/1"], ["السياحة", "9/2"], ["ماشي موسمية", "16/2"], ["المساعدة العائلية", "18/2"]], gap=2.2, check_after=99),
   dict(k="bars", at="شحال ديال البلايص؟", until="والطلبات كيتقبلو", box=BAR, bars=[
     ["موسمية", 89000, "89.000", "gold"], ["ماشي موسمية", 76200, "76.200", "blue"], ["منها العائلية", 14000, "14.000", "green"]]),
   dict(k="text", text="165.850 · quote 2027", at="شحال ديال البلايص؟", until="والطلبات كيتقبلو", y=880, size=44),
   dict(k="map", **MED, pins=["Casablanca", "Rabat"], at="وحاجة كتهمنا حنا المغاربة", until="وملي كتخرج النولا أوسطا", box=BIGMAP),
   dict(k="cards", at="وملي كتخرج النولا أوسطا", until="ودابا الأهم", box=WIDE, cols=3, cards=[
     ["file-certificate", "النولا أوسطا", "6 شهور"], ["e-passport", "الفيزا", "القنصلية"], ["file-text", "الكونطرا", "15 يوم"]], gap=2.5),
   dict(k="people", at="ودابا الأهم", until="خود مثال.", box=FULL, people=["man", "worker"],
        say=[dict(who=0, text="عطيني الفلوس ونجيبك", at=0.8, bg="red"), dict(who=1, text="هادا نصب", at=4.0, bg="gold")]),
   dict(k="map", view="north", pins=["Bergamo"], labels=True, at="خود مثال.", until="يعني من اليوم حتى", box=L_BOX),
   dict(k="people", at="خود مثال.", until="يعني من اليوم حتى", box=R_BOX, people=["office"],
        say=[dict(who=0, text="حتى الاثنين 20:00", at=3.0)]),
   dict(k="big", text="73", sub="يوم حتى الكليك داي · 16 فبراير", at="يعني من اليوم حتى", until="وإلى كنتي نتا الخدام"),
   dict(k="cta", at="وإلى كنتي نتا الخدام", text="صيفطو للمعلم", sub="قبل الاثنين"),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · الإستات: الغلا والخدمة", src=S_IST, items=[
   dict(k="chapter", num="03", title="الغلا والخدمة", at=0.2, until="نبداو بالغلا."),
   dict(k="people", at="نبداو بالغلا.", until="الغلا بقا فخمسة ونص", box=FULL, people=["hijab", "elder"],
        say=[dict(who=0, text="القفة طلعات؟", at=0.6)]),
   dict(k="big", text="5,5%", sub="الغلا فنونبر · على عام", at="الغلا بقا فخمسة ونص", until="شنو اللي غالي بزاف؟"),
   dict(k="bars", at="شنو اللي غالي بزاف؟", until="يعني الماكلة بدات", box=BAR, bars=[
     ["الطاقة", 32.4, "32,4%", "red"], ["الغلا كامل", 5.5, "5,5%", "gold"], ["القفة", 2.6, "2,6%", "blue"]]),
   dict(k="cards", at="يعني الماكلة بدات", until="شنو كيعني هادشي فالحساب؟", box=WIDE, cols=3, cards=[
     ["shopping-cart", "القفة", "2,3% > 2,6%"], ["chart-bar", "الأساسي", "1,8%"], ["calendar", "العام 2026", "3,3%"]], gap=2.5),
   dict(k="vs", at="شنو كيعني هادشي فالحساب؟", until="ماشي بزاف، ولكن", box=WIDE,
        right=dict(title="قبل عام", value="1.000 €", sub="فالشهر", icon="wallet", color="blue"),
        left=dict(title="دابا", value="1.055 €", sub="نفس الحوايج", icon="trending-up", color="red"), gap=3.0),
   dict(k="text", text="300 € > 307,80 €", at="وإلى كانت القفة ديالك", until="ماشي بزاف، ولكن", y=880, size=56),
   dict(k="hub", at="ونصيحة: الضو والغاز", until="الرقم الثاني: الخدمة.", box=HUBB, center=["bolt", "الطاقة"],
        items=[["flame", "الغاز", "red"], ["bolt", "الضو", "gold"], ["file-text", "قارن", "blue"], ["coin-euro", "البونس", "green"]], gap=1.0),
   dict(k="bars", at="الرقم الثاني: الخدمة.", until="ولكن الخدامين زادو", box=BAR, bars=[
     ["البطالة", 6.5, "6,5%", "gold"], ["الشباب", 21.8, "21,8%", "red"]]),
   dict(k="big", text="24.314.000", sub="خدامين فأكتوبر", at="ولكن الخدامين زادو", until="ومية واتنين وخمسين"),
   dict(k="cards", at="ومية واتنين وخمسين", until="كيفاش البطالة طلعات", box=WIDE, cols=4, cards=[
     ["trending-up", "فالشهر", "+14.000"], ["trending-up", "فالعام", "+152.000"], ["users", "نسبة الخدمة", "63%"], ["user", "البطالين", "1.673.000"]], gap=2.2),
   dict(k="people", at="كيفاش البطالة طلعات", until="الرقم الثالث: الاقتصاد.", box=FULL, people=["student", "worker"],
        say=[dict(who=0, text="رجعت كنقلب", at=0.6)]),
   dict(k="bars", at="الرقم الثالث: الاقتصاد.", until="وخبر صغير على المازوط", box=BAR, bars=[
     ["3 شهور", 0.1, "0,1%", "blue"], ["العام", 0.9, "0,9%", "gold"]]),
   dict(k="vs", at="وخبر صغير على المازوط", until="شنو نستافدو", box=WIDE,
        right=dict(title="الليصانص", value="1,904 €", sub="50 L = 95,20 €", icon="gas-station", color="blue"),
        left=dict(title="المازوط", value="2,178 €", sub="50 L = 108,90 €", icon="gas-station", color="gold"), gap=3.0),
   dict(k="text", text="MIMIT · media self 2/12/2026", at="وخبر صغير على المازوط", until="شنو نستافدو", y=880, size=40),
   dict(k="warn", text="خلي شوية ديال الفلوس للفواتير ديال الشتا", at="شنو نستافدو", until="وهادشي كامل أرقام عامة", y=600),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], labels=False, at="وهادشي كامل أرقام عامة", box=BIGMAP),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الميزانية والبانسيون 2027", src=S_MAN, items=[
   dict(k="chapter", num="04", title="الميزانية فالبرلمان", at=0.2, until="شنو وقع هاد السيمانة؟"),
   dict(k="warn", text="الميزانية باقي ما ولاتش قانون", at="وهنا خاصنا نكونو واضحين", until="شنو وقع هاد السيمانة؟", y=760),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="شنو وقع هاد السيمانة؟", until="ومن بعد، الخدمة توقفات", box=L_BOX),
   dict(k="big", text="700", sub="تعديل فالتصويت", at="تقريبا سبع مية", until="ورفضات ستة وعشرين", x=1350),
   dict(k="big", text="26", sub="تعديل ترفض", at="ورفضات ستة وعشرين", until="ومن بعد، الخدمة توقفات", x=1350),
   dict(k="steps", at="ومن بعد، الخدمة توقفات", until="والحكومة قدمات عشرين", box=WIDE, steps=[
     ["اللجنة", "9/12"], ["تعديلات الحكومة", "10/12"], ["القاعة", "18/12"], ["آخر أجل", "31/12"]], gap=2.0, check_after=99),
   dict(k="cards", at="والحكومة قدمات عشرين", until="وكاينين اقتراحات أخرى", box=WIDE, cols=2, cards=[
     ["file-text", "20 تعديل", "governo"], ["user", "آبي سوشيال", "proposta"]], gap=2.0),
   dict(k="hub", at="وكاينين اقتراحات أخرى", until="إذن، إلى شفتي", box=HUBB, center=["building-bank", "باقي ما تقررش"],
        items=[["user", "كوطا 64", "gold"], ["receipt-tax", "التسوية", "blue"], ["coin-euro", "البونسات", "green"], ["x", "والو متصادق", "red"]], gap=1.5),
   dict(k="people", at="إذن، إلى شفتي", until="وشنو كاين فالنص", box=FULL, people=["girl", "office"],
        say=[dict(who=0, text="البونس تقرر!", at=0.6, bg="red"), dict(who=1, text="شوف الجريدة الرسمية", at=4.0, bg="gold")]),
   dict(k="cards", at="وشنو كاين فالنص", until="دابا، شنو اللي رسمي", box=WIDE, cols=2, cards=[
     ["percentage", "33%", "fino a 55.000"], ["clock", "سن التقاعد", "شهر زايد"]], gap=2.5),
   dict(k="head", text="البانسيون 2027 · رسمي", at="دابا، شنو اللي رسمي", until="كاين قرار ديال وزارة الاقتصاد", sub="D.M. MEF 13/11/2026 · GU 24/11"),
   dict(k="big", text="3,2%", sub="من يناير 2027 · نسبة مؤقتة", at="كاين قرار ديال وزارة الاقتصاد", until="يعني إلى كانت البانسيون"),
   dict(k="vs", at="يعني إلى كانت البانسيون", until="والزيادة الكاملة", box=WIDE,
        right=dict(title="دابا", value="1.000 €", sub="خام", icon="wallet", color="blue"),
        left=dict(title="يناير", value="1.032 €", sub="خام", icon="trending-up", color="green"), gap=2.0),
   dict(k="text", text="611,85 € > 631,43 €", at="والبانسيون الدنيا", until="والزيادة الكاملة", y=880, size=56),
   dict(k="people", at="والزيادة الكاملة", until="والأسينيو أونيكو ديال", box=FULL, people=["elder", "woman"],
        say=[dict(who=0, text="فيناير؟", at=0.6), dict(who=1, text="إيه، مؤقتة", at=3.0, bg="green")]),
   dict(k="vs", at="والأسينيو أونيكو ديال", until="والمهم: الإيزي ديالك", box=WIDE,
        right=dict(title="مصدر", value="3,2%", sub="تقدير", icon="file-text", color="gold"),
        left=dict(title="مصدر آخر", value="2,9%", sub="تقدير", icon="file-text", color="blue"), gap=2.0),
   dict(k="calendar", at="والمهم: الإيزي ديالك", until="إلى عجبك هاد الشرح", box=WIDE, day=31, month=12, sub="الإيزي كيموت · ISEE"),
   dict(k="cta", at="إلى عجبك هاد الشرح", until="ودابا نمشيو للأجندة", text="ابوني فالقناة", sub="وشارك الفيديو"),
   dict(k="map", **MED, at="ودابا نمشيو للأجندة", box=BIGMAP),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الأجندة ديال دجنبر", src=S_AGE, items=[
   dict(k="chapter", num="05", title="الأجندة ديال دجنبر", at=0.2, until="خود ورقة وقلم"),
   dict(k="people", at="خود ورقة وقلم", until="أولا، الاثنين سبعة دجنبر", box=FULL, people=["woman", "man"],
        say=[dict(who=0, text="كتبتي التواريخ؟", at=0.4)]),
   dict(k="cards", at="أولا، الاثنين سبعة دجنبر", until="ثانيا، الثلاثاء خمستاش", box=WIDE, cols=2, cards=[
     ["briefcase", "الديكري فلوسي", "7/12 · 20:00"], ["receipt-tax", "روطاماسيون كواطر", "7/12"]], gap=2.5),
   dict(k="calendar", at="ثانيا، الثلاثاء خمستاش", until="ونهار تلاتة وعشرين", box=WIDE, day=15, month=12, sub="الأدي · ADI"),
   dict(k="text", text="ADI · 23/12 ricarica", at="ونهار تلاتة وعشرين", until="ثالثا، الأربعاء ستاش", y=880, size=44),
   dict(k="big", text="500 €", sub="الكارطا ديديكاتا آ تي · قبل 16/12", at="ثالثا، الأربعاء ستاش", until="والكارطا كتشد"),
   dict(k="map", view="italy", pins=["Milano"], labels=False, at="والكارطا كتشد", until="ونفس النهار، ستاش دجنبر", box=L_BOX),
   dict(k="people", at="والكارطا كتشد", until="ونفس النهار، ستاش دجنبر", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="غير الماكلة", at=1.0)]),
   dict(k="hub", at="ونفس النهار، ستاش دجنبر", until="ونهار تمنية وعشرين دجنبر", box=HUBB, center=["calendar", "16/12"],
        items=[["home", "الإيمو", "gold"], ["receipt-tax", "F24", "blue"], ["shopping-cart", "الكارطا", "green"], ["x", "الدار ديالك", "red"]], gap=1.5),
   dict(k="calendar", at="ونهار تمنية وعشرين دجنبر", until="رابعا، ستاش وسبعطاش", box=WIDE, day=28, month=12, sub="acconto IVA · P. IVA"),
   dict(k="vs", at="رابعا، ستاش وسبعطاش", until="خامسا، واحد وتلاتين", box=WIDE,
        right=dict(title="ما بدلتي والو", value="16-17/12", sub="الأسينيو", icon="users", color="green"),
        left=dict(title="طلب جديد", value="آخر سيمانة", sub="ولا إيزي جديد", icon="file-text", color="gold"), gap=3.0),
   dict(k="big", text="720 €", sub="البونس ديال الماماوات · 60 أورو فالشهر", at="خامسا، واحد وتلاتين", until="للأمهات اللي كيخدمو"),
   dict(k="icons", at="للأمهات اللي كيخدمو", until="والخدامات فالديور", box=ICO, cols=3, items=[
     ["users", "جوج ولاد · تحت 10", "green"], ["users", "تلاتة · تحت 18", "blue"], ["coin-euro", "تحت 40.000", "gold"]], gap=2.0),
   dict(k="warn", text="الكولف والبادانتي ما داخلينش", at="والخدامات فالديور", until="واللي كملات الشروط", y=600),
   dict(k="calendar", at="ونفس النهار، واحد وتلاتين دجنبر", until="والدار ولا الكونطو", box=WIDE, day=31, month=12, sub="الإيزي 2026 كيموت"),
   dict(k="map", **MED, pins=["Casablanca"], at="والدار ولا الكونطو", until="وبونس آخر", box=BIGMAP),
   dict(k="big", text="1.000 €", sub="مولود 2026 · 120 يوم", at="وبونس آخر", until="وجوج مشاريع"),
   dict(k="cards", at="وجوج مشاريع", until="والتريديشيما؟", box=WIDE, cols=2, cards=[
     ["e-passport", "الجنسية", "progetto"], ["car", "الكود ديال الطريق", "2028"]], gap=4.0),
   dict(k="icons", at="والتريديشيما؟", until="وما تنساش: البيرمي", box=ICO, cols=2, items=[
     ["user", "المتقاعدين · 1/12", "green"], ["briefcase", "الخدامين · قبل العيد", "blue"]], gap=1.5),
   dict(k="map", **MED, route=["Tanger", "Genova", "ship"], at="وما تنساش: البيرمي", box=BIGMAP),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: عائلة فميلانو", src=S_CASE, items=[
   dict(k="chapter", num="06", title="مثال عملي", at=0.2, until="كريم، خدام فشركة"),
   dict(k="map", view="north", pins=["Milano"], labels=True, at="كريم، خدام فشركة", until="أولا، الطوموبيل.", box=L_BOX),
   dict(k="people", at="كريم، خدام فشركة", until="أولا، الطوموبيل.", box=R_BOX, people=["man", "hijab", "girl", "child"],
        say=[dict(who=0, text="كريم", at=0.5), dict(who=1, text="نادية", at=2.5)]),
   dict(k="big", text="7.500 €", sub="طوموبيل مستعملة", at="أولا، الطوموبيل.", until="البايع قال ليه"),
   dict(k="people", at="البايع قال ليه", until="شنو دار؟", box=FULL, people=["worker", "man"],
        say=[dict(who=0, text="كاش، على جوج مرات", at=0.4, bg="red"), dict(who=1, text="لا، فيرمون", at=3.0, bg="green")]),
   dict(k="doc", at="ودابا نقراو مع بعض", until="الأول، اللي صيفط الفلوس", box=DOCB, title="BONIFICO",
        rows=BON, focus=None, tag="RICEVUTA", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="الأول، اللي صيفط الفلوس", until="الثاني، اللي غادي يشد", box=DOCB, title="BONIFICO",
        rows=BON, focus=0, tag="04 · ORDINANTE", done=[], warn=[], doc_at=0.2),
   dict(k="doc", at="الثاني، اللي غادي يشد", until="الثالث، المبلغ", box=DOCB, title="BONIFICO",
        rows=BON, focus=1, tag="03 · IBAN", done=[0], warn=[1], doc_at=0.2),
   dict(k="doc", at="الثالث، المبلغ", until="الرابع، السبب", box=DOCB, title="BONIFICO",
        rows=BON, focus=2, tag="02 · 7.500 €", done=[0, 1], warn=[], doc_at=0.2),
   dict(k="doc", at="الرابع، السبب", until="ثانيا، الهدية للأخت", box=DOCB, title="BONIFICO",
        rows=BON, focus=3, tag="01 · CAUSALE", done=[0, 1, 2], warn=[], doc_at=0.2),
   dict(k="map", view="north", pins=["Milano", "Torino"], labels=False, at="ثانيا، الهدية للأخت", until="ثالثا، نادية والبونسات", box=L_BOX),
   dict(k="big", text="6.000 €", sub="فيرمون · ماشي كاش", at="ثانيا، الهدية للأخت", until="ثالثا، نادية والبونسات", x=1350),
   dict(k="hub", at="ثالثا، نادية والبونسات", until="ستين أورو فالشهر", box=HUBB, center=["user", "نادية"],
        items=[["briefcase", "كتخدم", "green"], ["users", "جوج ولاد", "green"], ["coin-euro", "تحت 40.000", "green"], ["calendar", "قبل 31/12", "gold"]], gap=1.2),
   dict(k="big", text="720 €", sub="قبل 31/12 · بقاو 26 يوم", at="ستين أورو فالشهر", until="ورابعا، الإيزي"),
   dict(k="cards", at="ورابعا، الإيزي", until="خامسا، المعلم", box=WIDE, cols=3, cards=[
     ["file-text", "الإيزي", "11.000 €"], ["mailbox", "البوسطا", "الكارطا"], ["calendar", "قبل 16/12", "11 يوم"]], gap=2.5),
   dict(k="map", **MED, route=["Oujda", "Milano", "plane"], at="خامسا، المعلم", until="سادسا، يناير.", box=BIGMAP),
   dict(k="map", **MED, pins=["Casablanca"], at="سادسا، يناير.", until="سابعا، التريديشيما", box=BIGMAP),
   dict(k="vs", at="سابعا، التريديشيما", until="شنو الأخطاء", box=WIDE,
        right=dict(title="التريديشيما", value="قبل العيد", sub="الكونطرا الجماعية", icon="coin-euro", color="gold"),
        left=dict(title="جزء منها", value="الفواتير", sub="الضو والغاز", icon="bolt", color="blue"), gap=3.0),
   dict(k="steps", at="شنو الأخطاء", box=WIDE, bad=True, steps=[
     ["القسمة كاش", ""], ["الإيبان بلا شوفة", ""], ["الكارطا من بعد 16/12", ""], ["البونس فيناير", ""], ["تخلص على الطلب", ""]], gap=3.0, check_after=99),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="الخبر الأول: قانون المالية"),
   dict(k="map", **MED, pins=["Rabat"], at="الخبر الأول: قانون المالية", until="بسبعة وأربعين صوت", box=BIGMAP),
   dict(k="bars", at="بسبعة وأربعين صوت", until="ودابا القانون كيرجع", box=BAR, bars=[
     ["مع", 47, "47", "green"], ["ضد", 15, "15", "red"], ["امتنعو", 2, "2", "gold"]]),
   dict(k="steps", at="ودابا القانون كيرجع", until="شنو فيه اللي كيهم الناس؟", box=WIDE, steps=[
     ["النواب", "1"], ["المستشارين", "3/12"], ["النواب مرة أخرى", "؟"]], gap=1.5, check_after=1),
   dict(k="vs", at="أولا، الكرا.", until="مثلا، إلى عندك دار", box=WIDE,
        right=dict(title="دابا", value="40.000 DH", sub="الكرا فالعام", icon="home", color="blue"),
        left=dict(title="المشروع", value="60.000 DH", sub="الكرا فالعام", icon="home", color="green"), gap=3.0),
   dict(k="map", **MED, pins=["Tanger"], at="مثلا، إلى عندك دار", until="ثانيا، العائلة.", box=L_BOX),
   dict(k="big", text="48.000 DH", size=150, sub="4.000 × 12", at="مثلا، إلى عندك دار", until="ثانيا، العائلة.", x=1350),
   dict(k="cards", at="ثانيا، العائلة.", until="ثالثا، التيليفونات.", box=WIDE, cols=2, cards=[
     ["users", "على كل واحد", "600 > 700 DH"], ["wallet", "الماكسيموم", "3.600 > 4.200 DH"]], gap=2.5),
   dict(k="bars", at="ثالثا، التيليفونات.", until="رابعا، المقاول الذاتي.", box=L_BOX, bars=[
     ["دابا", 2.5, "2,5%", "blue"], ["المشروع", 10, "10%", "red"]]),
   dict(k="people", at="واش هادشي كيمس", until="رابعا، المقاول الذاتي.", box=R_BOX, people=["man"],
        say=[dict(who=0, text="سول الديوانة", at=1.5, bg="gold")]),
   dict(k="cards", at="رابعا، المقاول الذاتي.", until="وإلى كنتي مسافر للمغرب", box=WIDE, cols=2, cards=[
     ["briefcase", "زبون واحد", "80.000 > 100.000 DH"], ["percentage", "الضريبة", "30% > 20%"]], gap=2.5),
   dict(k="hub", at="وإلى كنتي مسافر للمغرب", until="الخبر الثاني: الدرهم", box=HUBB, center=["luggage", "العطلة"],
        items=[["plane", "طيارة مباشرة", "blue"], ["car", "180 يوم", "gold"], ["e-passport", "الباسبور", "green"], ["id", "البطاقة", "red"]], gap=2.5),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="الخبر الثاني: الدرهم", until="والاحتياطي ديال العملة", box=BIGMAP),
   dict(k="big", text="525,5", sub="مليار درهم · الاحتياطي", at="والاحتياطي ديال العملة", until="ونصيحة ديما"),
   dict(k="people", at="ونصيحة ديما", until="الخبر الثالث: التحويلات", box=FULL, people=["worker", "hijab"],
        say=[dict(who=0, text="البنكة ولا الوكالة؟", at=0.4), dict(who=1, text="قارن", at=2.5, bg="green")]),
   dict(k="bars", at="الخبر الثالث: التحويلات", until="الخبر الرابع: الخدمات", box=BAR, bars=[
     ["أكتوبر 2025", 103.18, "103,2", "blue"], ["أكتوبر 2026", 116.8, "116,8", "green"]]),
   dict(k="text", text="mld DH · +13%", at="حتى لآخر أكتوبر", until="الخبر الرابع: الخدمات", y=880, size=44),
   dict(k="steps", at="الخبر الرابع: الخدمات", until="وما تنساش: الفيش", box=WIDE, steps=[
     ["الهوية الرقمية", "DGSN"], ["الخلاص أونلاين", "QR"], ["تبع الملف", "online"], ["مرة وحدة", "البيرمي"]], gap=3.0, check_after=99),
   dict(k="map", **MED, pins=["Casablanca"], at="وما تنساش: الفيش", box=BIGMAP),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول:"),
   dict(k="people", at="السؤال الأول:", until="السؤال الثاني:", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="جزء كاش وجزء كارطا؟", at=0.5), dict(who=1, text="خلص كلشي فيرمون", at=9.0, bg="green")]),
   dict(k="people", at="السؤال الثاني:", until="السؤال الثالث:", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="نحط الكاش فالكونطو؟", at=0.5), dict(who=1, text="إيه، مع الوراق", at=4.0, bg="green")]),
   dict(k="people", at="السؤال الثالث:", until="السؤال الرابع:", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="نخلص باش يدخلوني؟", at=0.5), dict(who=1, text="لا، نصب", at=5.0, bg="red")]),
   dict(k="vs", at="السؤال الرابع:", until="السؤال الخامس:", box=WIDE,
        right=dict(title="تكمل", value="9-13/12", sub="طلب بديتيه", icon="check", color="green"),
        left=dict(title="طلب جديد", value="لا", sub="من بعد 7/12", icon="x", color="red"), gap=4.0),
   dict(k="people", at="السؤال الخامس:", until="السؤال السادس:", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="البانسيون غادي تزيد؟", at=0.5), dict(who=1, text="مؤقتة، من يناير", at=4.0, bg="green")]),
   dict(k="people", at="السؤال السادس:", until="السؤال السابع:", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="والأسينيو؟", at=0.5), dict(who=1, text="باقي ما رسميش", at=4.0, bg="gold")]),
   dict(k="people", at="السؤال السابع:", until="السؤال الثامن:", box=FULL, people=["girl", "clerk"],
        say=[dict(who=0, text="ما لقيتش راسي فالليستة", at=0.5), dict(who=1, text="سول الكوموني", at=5.0, bg="gold")]),
   dict(k="map", **MED, pins=["Tanger"], at="السؤال الثامن:", until="السؤال التاسع:", box=L_BOX),
   dict(k="people", at="السؤال الثامن:", until="السؤال التاسع:", box=R_BOX, people=["man"],
        say=[dict(who=0, text="دار مكرية فطنجة", at=0.5)]),
   dict(k="people", at="السؤال التاسع:", until="السؤال العاشر:", box=FULL, people=["student", "office"],
        say=[dict(who=0, text="الجنسية تبدلات؟", at=0.5), dict(who=1, text="لا، باقي مشروع", at=3.0, bg="gold")]),
   dict(k="people", at="السؤال العاشر:", until="السؤال الحادي عشر:", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="إمتى البونس؟", at=0.5), dict(who=1, text="دجنبر ولا يناير", at=4.0, bg="green")]),
   dict(k="people", at="السؤال الحادي عشر:", until="السؤال الثاني عشر:", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="المازوط غادي يطلع؟", at=0.5), dict(who=1, text="قارن البومبات", at=4.0, bg="gold")]),
   dict(k="hub", at="السؤال الثاني عشر:", box=HUBB, center=["world", "المصادر"],
        items=[["file-text", "الجريدة الرسمية", "gold"], ["building-bank", "الإينبس", "blue"], ["id", "الداخلية", "green"], ["users", "الباترونا", "red"]], gap=1.5),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص", at=0.2, until="الخبر الأول: الكاش."),
   dict(k="rows", at="الخبر الأول: الكاش.", until="والدرهم مستقر", y=290, gap=105, size=46, rows=[
     ("الكاش", "5.000 €", "الخبر الأول: الكاش."),
     ("الديكري فلوسي", "7/12 · 20:00", "الخبر الثاني: الديكري"),
     ("الغلا", "5,5%", "الخبر الثالث: الغلا"),
     ("البانسيون 2027", "3,2%", "الخبر الرابع: الميزانية"),
     ("دجنبر", "16/12 · 31/12", "الخبر الخامس: الأجندة"),
     ("المغرب", "47 / 15", "ومن المغرب، قانون"),
   ]),
   dict(k="map", **MED, at="والدرهم مستقر", until="وتلاتة ديال النصائح", box=BIGMAP),
   dict(k="hub", at="وتلاتة ديال النصائح", until="وعلى الأرقام", box=HUBB, center=["check", "3 نصائح"],
        items=[["building-bank", "الفيرمون", "green"], ["file-text", "الإيزي يناير", "gold"], ["alert-triangle", "الجريدة الرسمية", "red"], ["users", "الباترونا", "blue"]], gap=2.5),
   dict(k="cards", at="وعلى الأرقام", until="ودابا التواريخ", box=WIDE, cols=3, cards=[
     ["chart-bar", "الغلا", "5,5%"], ["users", "البطالة", "6,5%"], ["gas-station", "المازوط", "2,178 €"]], gap=1.0),
   dict(k="steps", at="ودابا التواريخ", until="الثلاثاء خمستاش", box=WIDE, steps=[
     ["الديكري فلوسي", "7/12"], ["الميزانية", "9/12"], ["تعديلات الحكومة", "10/12"]], gap=2.0, check_after=99),
   dict(k="steps", at="الثلاثاء خمستاش", until="وإلى عندك شي واحد كبير", box=WIDE, steps=[
     ["الأدي", "15/12"], ["الكارطا · الإيمو", "16/12"], ["الأسينيو", "16-17/12"], ["القاعة", "18/12"], ["الماماوات · الإيزي", "31/12"]], gap=1.8, check_after=99),
   dict(k="people", at="وإلى عندك شي واحد كبير", until="إلى كان عندك سؤال، كتب", box=FULL, people=["elder", "man"],
        say=[dict(who=1, text="البانسيون غادي تزيد", at=0.8, bg="green")]),
   dict(k="cta", at="إلى كان عندك سؤال، كتب", until="وسيفي هاد الفيديو باش", text="كتب سؤالك", sub="فالكومونتير"),
   dict(k="people", at="وسيفي هاد الفيديو باش", until="ابوني فالقناة، وفعل", box=FULL, people=["worker", "hijab", "girl"],
        say=[dict(who=0, text="باغي نشري طوموبيل", at=1.0), dict(who=2, text="صيفطو لبابا", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، وفعل", until="وفالنشرات الجاية", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="cards", at="وفالنشرات الجاية", until="هادا محتوى إخباري", box=WIDE, cols=3, cards=[
     ["file-text", "الميزانية", "voti"], ["building-bank", "المغرب", "loi de finances"], ["users", "الأسينيو", "INPS"]], gap=2.0),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="هادا محتوى إخباري", box=BIGMAP),
 ]),
]

THUMB = dict(
  title=[("خلصتي كاش فإيطاليا؟", (236, 196, 96)), "من 5.000 أورو لفوق ممنوع", "والقسمة ممنوعة"],
  num="5.000 €", numsub="الحد ديال الكاش فإيطاليا",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
