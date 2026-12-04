import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-04.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-04-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-04-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_TEL = "Art. 173 e 218-ter CdS (Brocardi agg. 25/4/2026) · SicurAUTO 27/4/2026 · Automoto 26/8/2026 · Money.it"
S_GAS = "ARERA comunicato 2/12/2026 · ANSA 2/12 · Teleborsa 2/12 (UNC, Codacons) · Adiconsum 3/12 · calcoli nostri"
S_RPF = "INPS msg 3649 del 10/11/2026 · InformazioneFiscale 25/11 · BusinessOnline 26/11 · Ateneoweb 1/12 · Facile.it 2/12"
S_SCI = "AGI 4/12 · Adnkronos 4/12 · BusinessOnline 27/11 · QuiFinanza 25/11 · ItaliaOggi 1/12"
S_AGE = "Min. Lavoro circ. 7185 · LentePubblica 1/12 · Money.it 1/12 · Facile.it 2/12 · INPS circ. 106/2026"
S_CASE = "Calcoli nostri (famiglia di fantasia) · art. 202 e 203 CdS (Brocardi) · passiamo.it · assourt.it · SicurAUTO"
S_MAR = "Hespress 3/12 · Alakhbar 3/12 · Albalad 4/12 · Hnews 2/12 · Hespress FR 22/11 · Bladi 21/11 · Yabiladi 30/11"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
VERB = ["ART. 173", "IMPORTO", "PUNTI", "SOSPENSIONE"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · التيليفون وانت كتسوق", src=S_HOME, items=[
   dict(k="head", text="نشرة اليوم", at=0.2, until="إلى ما زال ما مشترك", sub="الجمعة 4 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["worker", "woman", "man"],
        say=[dict(who=0, text="غير ميساج صغير؟", at=0.8), dict(who=2, text="والتران اليوم؟", at=5.0)]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["phone", "التيليفون", "art. 173"], ["flame", "الغاز", "+1,2%"], ["coin-euro", "النازبي", "9/12"],
     ["train", "الإضراب", "4/12"], ["calendar", "دجنبر", "الأجندة"]], gap=4.0),
   dict(k="map", view="north", pins=["Bergamo"], labels=True, at="ومن بعد، مثال عملي", until="قبل ما نبداو، جوج", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="علاش بدينا بهاد الخبر؟", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "الكاف", "green"], ["scale", "المحامي", "red"]], gap=0.8),
   dict(k="icons", at="علاش بدينا بهاد الخبر؟", until="الخبر الأول: التيليفون", box=ICO, cols=4, items=[
     ["truck", "التوزيع", "blue"], ["tool", "البني", "gold"], ["car", "التاكسي", "green"], ["briefcase", "الخدمة", "red"]], gap=1.5),
   dict(k="chapter", num="01", title="التيليفون فاليد وانت كتسوق", at="الخبر الأول: التيليفون", until="بزاف ديال الناس كيظنو"),
   dict(k="people", at="بزاف ديال الناس كيظنو", until="المادة مية وتلاتة وسبعين", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="غير شوفة فالواتساب", at=0.5), dict(who=1, text="خطية قاصحة", at=4.0, bg="red")]),
   dict(k="icons", at="المادة مية وتلاتة وسبعين", until="شنو كتخلص أول مرة؟", box=ICO, cols=3, items=[
     ["phone", "تهضر", "red"], ["mail", "تكتب", "red"], ["file-text", "تشوف", "red"]], gap=2.5),
   dict(k="text", text="Codice della strada · art. 173", at="المادة مية وتلاتة وسبعين", until="شنو كتخلص أول مرة؟", y=880, size=40),
   dict(k="big", text="250 - 1.000 €", sub="أول مرة · الخطية", at="شنو كتخلص أول مرة؟", until="وكيحيدو ليك خمسة"),
   dict(k="cards", at="وكيحيدو ليك خمسة", until="وإلى عاودتيها فجوج سنين؟", box=WIDE, cols=3, cards=[
     ["coin-euro", "الخطية", "250 - 1.000 €"], ["license", "النقط", "- 5"], ["clock", "التوقيف", "15 يوم · 2 شهور"]], gap=2.5),
   dict(k="vs", at="وإلى عاودتيها فجوج سنين؟", until="وكاينة حاجة كتهم", box=WIDE,
        right=dict(title="أول مرة", value="250 - 1.000 €", sub="15 يوم · 2 شهور", icon="phone", color="gold"),
        left=dict(title="عاودتي", value="350 - 1.400 €", sub="1 · 3 شهور", icon="alert-triangle", color="red"), gap=2.5),
   dict(k="bars", at="وكاينة حاجة كتهم", until="شنو مسموح؟", box=BAR, bars=[
     ["فوق 20 نقطة", 0, "0", "green"], ["من 10 حتى 19", 7, "7 أيام", "gold"], ["تحت 10", 15, "15 يوم", "red"]]),
   dict(k="hub", at="شنو مسموح؟", until="وففصل ستة غادي", box=HUBB, center=["car", "مسموح"],
        items=[["phone", "السبيكر", "green"], ["user", "سماعة وحدة", "green"], ["x", "فاليد", "red"], ["alert-triangle", "الضو الحمر", "red"]], gap=1.0),
   dict(k="people", at="وففصل ستة غادي", until="وإلى كان عندك شي واحد", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="البيرمي = الخدمة", at=0.5)]),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], labels=False, at="وففصل ستة غادي", until="وإلى كان عندك شي واحد", box=L_BOX),
   dict(k="cta", at="وإلى كان عندك شي واحد", text="صيفطو للعائلة", sub="شي واحد جديد فالسياقة"),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الغاز ديال نونبر", src=S_GAS, items=[
   dict(k="chapter", num="02", title="الغاز فخدمة الحماية · نونبر", at=0.2, until="الأريرا، يعني السلطة"),
   dict(k="people", at=0.6, until="الأريرا، يعني السلطة", box=FULL, people=["elder", "hijab"],
        say=[dict(who=0, text="الفاتورة زادت؟", at=0.6)]),
   dict(k="calendar", at="الأريرا، يعني السلطة", until="شكون هوما هاد الناس؟", box=WIDE, day=2, month=12, sub="ARERA · comunicato"),
   dict(k="hub", at="شكون هوما هاد الناس؟", until="وحسب الأريرا، هاد الخدمة", box=HUBB, center=["users", "شكون؟"],
        items=[["user", "+75 عام", "gold"], ["coin-euro", "البونس سوسيال", "green"], ["heart", "إعاقة 104", "blue"], ["home", "دار طوارئ", "red"]], gap=1.2),
   dict(k="big", text="2,3", sub="مليون زبون فخدمة الحماية", at="وحسب الأريرا، هاد الخدمة", until="شنو الجديد؟"),
   dict(k="bars", at="شنو الجديد؟", until="الثمن ديال المادة الأولية", box=BAR, bars=[
     ["أكتوبر", 9.1, "+9,1%", "red"], ["نونبر", 1.2, "+1,2%", "gold"]]),
   dict(k="vs", at="الثمن ديال المادة الأولية", until="والزبون العادي فالحساب", box=WIDE,
        right=dict(title="الغاز بوحدو", value="90,12 €", sub="MWh", icon="flame", color="gold"),
        left=dict(title="الثمن الكامل", value="179,01", sub="cent / Smc", icon="receipt", color="blue"), gap=3.0),
   dict(k="big", text="1.969 €", sub="فالعام · 1.100 Smc · تقريبا", at="شحال كيجي هادشي فالعام؟", until="شنو كاين فالفاتورة؟"),
   dict(k="text", text="+24 € فالعام · UNC · Codacons", at="وجوج ديال جمعيات المستهلكين", until="شنو كاين فالفاتورة؟", y=880, size=40),
   dict(k="bars", at="شنو كاين فالفاتورة؟", until="والحساب ديالك نتا", box=BAR, bars=[
     ["الغاز والبيع", 58.5, "58,5%", "gold"], ["الضرائب", 23.5, "23,5%", "red"], ["النقل والعداد", 15.2, "15,2%", "blue"], ["النظام", 2.8, "2,8%", "green"]]),
   dict(k="icons", at="والحساب ديالك نتا", until="شنو دير عمليا؟", box=ICO, cols=3, items=[
     ["home", "التسخين", "red"], ["flame", "الطياب", "gold"], ["droplet", "الما السخون", "blue"]], gap=2.0),
   dict(k="doc", at="أولا، شوف الفاتورة", until="ثانيا، إلى كان عندك الإيزي", box=DOCB, title="BOLLETTA GAS",
        rows=["SERVIZIO", "CONSUMI Smc", "SPESA MATERIA", "TOTALE"], focus=0, tag="TUTELA VULNERABILITÀ", done=[], warn=[], doc_at=0.3),
   dict(k="calendar", at="ثانيا، إلى كان عندك الإيزي", until="ثالثا، إلى كنتي فالسوق", box=WIDE, day=31, month=12, sub="الإيزي كيموت · ISEE"),
   dict(k="steps", at="ثالثا، إلى كنتي فالسوق", until="ورابعا، إلى عندك", box=WIDE, steps=[
     ["قارن العروض", "Portale Offerte"], ["ما توقعش فالباب", "!"], ["التراجع", "14 يوم"]], gap=2.5, check_after=99),
   dict(k="people", at="ورابعا، إلى عندك", box=FULL, people=["elder", "girl"],
        say=[dict(who=0, text="شنو هاد الورقة؟", at=0.5), dict(who=1, text="نقراوها مع بعض", at=3.0, bg="green")]),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · النازبي: آخر أجل 9 دجنبر", src=S_RPF, items=[
   dict(k="chapter", num="03", title="النازبي والكاسا: الرفض حتى 9 دجنبر", at=0.2, until="من نونبر، الإينبس"),
   dict(k="people", at=0.6, until="من نونبر، الإينبس", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="شي فلوس زايدين؟", at=0.6)]),
   dict(k="icons", at="الخبر الثالث كيهم", until="من نونبر، الإينبس", box=ICO, cols=3, items=[
     ["wallet", "النازبي", "blue"], ["building-factory", "الكاسا", "gold"], ["tractor", "الفلاحة", "green"]], gap=1.5),
   dict(k="big", text="20.000 €", sub="الحد · المدخول ديال العام كامل", at="من نونبر، الإينبس", until="هادا جاي من قانون"),
   dict(k="calendar", at="هادا جاي من قانون", until="المبلغ كيجي أوتوماتيكيا", box=WIDE, day=10, month=11, sub="INPS · messaggio 3649"),
   dict(k="hub", at="المبلغ كيجي أوتوماتيكيا", until="شحال؟ نسبة", box=HUBB, center=["coin-euro", "أوتوماتيكي"],
        items=[["x", "بلا طلب", "green"], ["receipt-tax", "بلا ضريبة", "gold"], ["calendar", "من يناير", "blue"]], gap=1.0),
   dict(k="bars", at="شحال؟ نسبة", until="فين كاين المشكل؟", box=BAR, bars=[
     ["حتى 8.500", 7.1, "7,1%", "green"], ["8.500 · 15.000", 5.3, "5,3%", "gold"], ["15.000 · 20.000", 4.8, "4,8%", "blue"]]),
   dict(k="people", at="فين كاين المشكل؟", until="لهذا، اللي متأكد", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="خدمت وخديت النازبي", at=0.5), dict(who=1, text="المجموع فوق 20.000؟", at=4.0, bg="red")]),
   dict(k="calendar", at="لهذا، اللي متأكد", until="كيفاش ترفض؟", box=WIDE, day=9, month=12, sub="آخر أجل للرفض"),
   dict(k="steps", at="كيفاش ترفض؟", until="ورد البال: الحد ديال", box=WIDE, steps=[
     ["الموقع ديال الإينبس", "SPID · CIE"], ["خدمة الرفض", "Rinuncia"], ["ولا الباترونا", "!"]], gap=2.5, check_after=99),
   dict(k="text", text="الحساب ديال العام كامل · ماشي الشهر", at="ورد البال: الحد ديال", until="خليني نعطيك جوج أمثلة.", y=600, size=48),
   dict(k="map", view="north", pins=["Brescia", "Torino"], labels=True, at="خليني نعطيك جوج أمثلة.", until="يوسف، خدام فبريشيا", box=BIGMAP),
   dict(k="vs", at="يوسف، خدام فبريشيا", until="حميد، خدام فتورينو", box=WIDE,
        right=dict(title="الخدمة", value="1.600 € × 5", sub="8.000 €", icon="briefcase", color="gold"),
        left=dict(title="النازبي", value="1.100 € × 7", sub="7.700 €", icon="wallet", color="blue"), gap=2.0),
   dict(k="big", text="15.700 €", sub="يوسف · تحت 20.000 · ما يرفضش", at="المجموع: خمستاش ألف", until="حميد، خدام فتورينو"),
   dict(k="vs", at="حميد، خدام فتورينو", until="وإلى ما كنتيش متأكد", box=WIDE,
        right=dict(title="الخدمة", value="2.100 € × 10", sub="21.000 €", icon="briefcase", color="gold"),
        left=dict(title="الكاسا", value="1.200 € × 2", sub="2.400 €", icon="building-factory", color="red"), gap=2.0),
   dict(k="text", text="23.400 € · فوق 20.000 · يرفض قبل 9/12", at="المجموع: تلاتة وعشرين", until="وإلى ما كنتيش متأكد", y=880, size=42),
   dict(k="people", at="وإلى ما كنتيش متأكد", until="ورد البال: هادشي ماشي", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="ها البوشات ديالي", at=0.5), dict(who=1, text="نحسبو مع بعض", at=3.0, bg="green")]),
   dict(k="warn", text="ماشي البونس ديال الماماوات · ماشي الأسينيو", at="ورد البال: هادشي ماشي", y=600),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الإضراب والميزانية", src=S_SCI, items=[
   dict(k="chapter", num="04", title="الإضراب العام · والميزانية", at=0.2, until="اليوم الجمعة كاين"),
   dict(k="people", at="اليوم الجمعة كاين", until="فالتران، الإضراب بدا", box=FULL, people=["worker", "office", "woman"],
        say=[dict(who=0, text="الخلصة تتبع الغلا", at=0.6), dict(who=2, text="والصحة والمدارس", at=4.5)]),
   dict(k="cards", at="فالتران، الإضراب بدا", until="التران الجهوي مضمون", box=WIDE, cols=2, cards=[
     ["train", "البداية", "3/12 · 21:00"], ["clock", "النهاية", "4/12 · 21:00"]], gap=2.5),
   dict(k="steps", at="التران الجهوي مضمون", until="الطيارات: الأوقات", box=WIDE, steps=[
     ["الصباح", "06:00 - 09:00"], ["العشية", "18:00 - 21:00"], ["السريع: الليستة", "!"]], gap=3.0, check_after=99),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="الطيارات: الأوقات", until="والطوروت، يعني", box=L_BOX),
   dict(k="steps", at="الطيارات: الأوقات", until="والطوروت، يعني", box=R_BOX, steps=[
     ["الصباح", "07:00 - 10:00"], ["العشية", "18:00 - 21:00"]], gap=3.0, check_after=99),
   dict(k="icons", at="والطوروت، يعني", until="إذن إلى كنتي مسافر", box=ICO, cols=3, items=[
     ["car", "الطوروت 22-22", "gold"], ["bus", "الطوبيس", "blue"], ["school", "المدارس", "red"]], gap=2.5),
   dict(k="hub", at="إذن إلى كنتي مسافر", until="وإلى ما قدرتيش توصل", box=HUBB, center=["phone", "شوف قبل"],
        items=[["train", "التران", "blue"], ["plane", "الطيارة", "gold"], ["bus", "الطوبيس", "green"]], gap=1.0),
   dict(k="people", at="وإلى ما قدرتيش توصل", until="دابا الميزانية ديال", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="ما كاينش التران", at=0.5), dict(who=1, text="صيفط ميساج للمعلم", at=3.0, bg="green")]),
   dict(k="bars", at="دابا الميزانية ديال", until="التصويت فاللجنة بدا", box=BAR, bars=[
     ["التعديلات", 6600, "6.600", "blue"], ["ما تقبلوش", 1700, "1.700+", "red"], ["رجعو", 100, "100", "green"]]),
   dict(k="steps", at="التصويت فاللجنة بدا", until="المهم: حتى إلى", box=WIDE, steps=[
     ["اللجنة", "3-4/12"], ["كترجع", "9/12"], ["الحكومة", "10/12"], ["القاعة", "18/12"], ["آخر أجل", "31/12"]], gap=2.0, check_after=99),
   dict(k="warn", text="حتى حاجة ماشي قانون قبل الجريدة الرسمية", at="المهم: حتى إلى", until="شنو كاين فالنص", y=600),
   dict(k="vs", at="شنو كاين فالنص", until="شنو باقي غير اقتراح؟", box=WIDE,
        right=dict(title="البانسيون", value="2.447 €", sub="زيادة كاملة حتى", icon="coin-euro", color="green"),
        left=dict(title="الضريبة 33%", value="55.000 €", sub="2027 برك", icon="receipt-tax", color="gold"), gap=3.0),
   dict(k="people", at="شنو باقي غير اقتراح؟", until="إذن ما تبنيش", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="الكوطا 64 خرجات؟", at=0.5), dict(who=1, text="لا، باقي اقتراح", at=4.0, bg="red")]),
   dict(k="map", view="italy", pins=["Roma"], labels=True, at="إذن ما تبنيش", box=BIGMAP),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الأجندة ديال دجنبر", src=S_AGE, items=[
   dict(k="chapter", num="05", title="الأجندة ديال دجنبر", at=0.2, until="قبل التواريخ، تذكير"),
   dict(k="doc", at="قبل التواريخ، تذكير", until="دابا نبداو بالاثنين", box=DOCB, title="CEDOLINO PENSIONE",
        rows=["RATA DICEMBRE", "TREDICESIMA", "IMPORTO AGGIUNTIVO", "NETTO"], focus=2, tag="154,94 €", done=[0, 1], warn=[], doc_at=0.3),
   dict(k="calendar", at="دابا نبداو بالاثنين", until="من بعد، الأربعاء تسعة", box=L_BOX, day=7, month=12, sub="20:00 · decreto flussi"),
   dict(k="people", at="دابا نبداو بالاثنين", until="من بعد، الأربعاء تسعة", box=R_BOX, people=["office", "worker"],
        say=[dict(who=0, text="أنا اللي كنعمر", at=1.0, bg="green"), dict(who=1, text="الطلب ما كيتشراش", at=8.0, bg="red")]),
   dict(k="map", **MED, route=["Beni Mellal", "Bergamo", "plane"], at="والكليك داي ديال", until="من بعد، الأربعاء تسعة", box=BIGMAP),
   dict(k="calendar", at="من بعد، الأربعاء تسعة", until="الثلاثاء خمستاش دجنبر", box=WIDE, day=9, month=12, sub="الرفض · النازبي والكاسا"),
   dict(k="cards", at="الثلاثاء خمستاش دجنبر", until="ستاش وسبعطاش دجنبر", box=WIDE, cols=3, cards=[
     ["wallet", "الأدي الجديد", "15/12"], ["coin-euro", "تريديشيما الدولة", "15/12"], ["credit-card", "الكارطا 500 €", "16/12"],
     ["home", "الإيمو", "16/12"]], gap=3.0),
   dict(k="text", text="Carta Dedicata a te · primo acquisto entro 16/12", at="الأربعاء ستاش دجنبر", until="ونفس النهار، آخر أجل ديال الباقي", y=880, size=40),
   dict(k="steps", at="والإيمو كيتحسب هكا", until="الأربعاء تلاتة وعشرين", box=WIDE, steps=[
     ["الرونديتا", "× 1,05"], ["ضرب", "× 160"], ["نسبة الكوموني", "%"], ["ناقص يونيو", "="]], gap=2.5, check_after=99),
   dict(k="calendar", at="ستاش وسبعطاش دجنبر", until="الأربعاء تلاتة وعشرين", box=R_BOX, day=16, month=12, sub="الأسينيو أونيكو · 16-17"),
   dict(k="calendar", at="الأربعاء تلاتة وعشرين", until="وأخيرا، الخميس", box=WIDE, day=23, month=12, sub="الأدي · الشحن"),
   dict(k="vs", at="وأخيرا، الخميس", until="ونفس النهار كيموت", box=WIDE,
        right=dict(title="البونس ديال الماماوات", value="720 €", sub="60 € × 12", icon="heart", color="gold"),
        left=dict(title="آخر أجل", value="31/12", sub="40.000 € ماكسيموم", icon="calendar", color="red"), gap=3.0),
   dict(k="people", at="نصيحة صغيرة:", until="وإلى عجبك هاد الشرح", box=FULL, people=["girl", "elder"],
        say=[dict(who=0, text="درت ليك تذكير", at=0.5, bg="green"), dict(who=1, text="الله يرضي عليك", at=4.0)]),
   dict(k="cta", at="وإلى عجبك هاد الشرح", until="وسيفي هاد الفيديو باش ترجع ليه ملي تحتاج", text="ابوني فالقناة", sub="وشارك الفيديو"),
   dict(k="cta", at="وسيفي هاد الفيديو باش ترجع ليه ملي تحتاج", text="سيفي الفيديو", sub="باش ترجع للتواريخ"),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: الفيربالي", src=S_CASE, items=[
   dict(k="chapter", num="06", title="مثال عملي: عائلة فبيرغامو", at=0.2, until="يوسف عندو تلاتة وتلاتين"),
   dict(k="map", view="north", pins=["Bergamo"], labels=True, at=0.4, until="يوسف عندو تلاتة وتلاتين", box=BIGMAP),
   dict(k="people", at="يوسف عندو تلاتة وتلاتين", until="شنو غادي يوقع؟", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="غير ميساج للمعلم", at=4.0), dict(who=1, text="البيرمي عافاك", at=10.0, bg="red")]),
   dict(k="bars", at="شنو غادي يوقع؟", until="وكيحيدو ليه خمسة", box=BAR, bars=[
     ["قبل", 18, "18", "gold"], ["الحد", 20, "20", "red"]]),
   dict(k="big", text="7 أيام", sub="توقيف قصير فالبلاصة · 10-19 نقطة", at="إذن كاين توقيف قصير", until="وكيحيدو ليه خمسة"),
   dict(k="doc", at="دابا نقراو معاه الورقة", until="تانية: المبلغ.", box=DOCB, title="VERBALE", rows=VERB,
        focus=0, tag="04 · ART. 173", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="تانية: المبلغ.", until="تالتة: النقط", box=DOCB, title="VERBALE", rows=VERB,
        focus=1, tag="03 · 250 €", done=[0], warn=[1], doc_at=0.2),
   dict(k="vs", at="ورد البال: كاين تخفيض", until="تالتة: النقط", box=L_BOX,
        right=dict(title="خطيات أخرى", value="- 30%", sub="5 أيام", icon="percentage", color="green"),
        left=dict(title="التيليفون", value="بلا تخفيض", sub="250 € · 60 يوم", icon="phone", color="red"), gap=2.0),
   dict(k="doc", at="تالتة: النقط", until="رابعة: التوقيف", box=DOCB, title="VERBALE", rows=VERB,
        focus=2, tag="02 · PUNTI", done=[0, 1], warn=[], doc_at=0.2),
   dict(k="doc", at="رابعة: التوقيف", until="وإلى خلص من بعد", box=DOCB, title="VERBALE", rows=VERB,
        focus=3, tag="01 · SOSPENSIONE", done=[0, 1, 2], warn=[3], doc_at=0.2),
   dict(k="steps", at="وإلى كان يوسف كيشوف", until="دابا نادية، المرا", box=WIDE, steps=[
     ["البريفي", "60 يوم"], ["قاضي السلم", "سول محامي"]], gap=2.5, check_after=99),
   dict(k="people", at="دابا نادية، المرا", until="وإلى عاود يوسف", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="عندي 25 نقطة", at=0.5)]),
   dict(k="vs", at="دابا نادية، المرا", until="وإلى عاود يوسف", box=L_BOX,
        right=dict(title="يوسف", value="18 → 13", sub="7 أيام فالبلاصة", icon="user", color="red"),
        left=dict(title="نادية", value="25 → 20", sub="بلا توقيف قصير", icon="user", color="gold"), gap=2.0),
   dict(k="hub", at="وشنو يدير يوسف", until="نمشيو للدار.", box=HUBB, center=["car", "المرة الجاية"],
        items=[["phone", "السوبور", "green"], ["user", "سماعة وحدة", "blue"], ["users", "النقابة", "gold"]], gap=1.0),
   dict(k="people", at="نمشيو للدار.", until="العائلة كتستهلك", box=FULL, people=["elder", "man"],
        say=[dict(who=0, text="الغاز فسميتي", at=0.5)]),
   dict(k="big", text="1.432 €", sub="800 Smc × 1,79 € · فالعام · تقريبا", at="العائلة كتستهلك", until="ربعة ديال الغلطات"),
   dict(k="steps", at="ربعة ديال الغلطات", until="وإلى كنتي كتسوق بالبيرمي المغربي", box=WIDE, bad=True, steps=[
     ["جوج ثواني", "!"], ["- 30%", "!"], ["الإيزي يناير", "!"], ["العقد فالباب", "!"]], gap=2.0, check_after=99),
   dict(k="map", **MED, route=["Casablanca", "Bergamo", "plane"], at="وإلى كنتي كتسوق بالبيرمي المغربي", box=BIGMAP),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب: قانون المالية 2027", at=0.2, until="البارح الخميس فالليل"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=True, at=0.4, until="ودابا المشروع كيرجع", box=BIGMAP),
   dict(k="bars", at="البارح الخميس فالليل", until="ودابا المشروع كيرجع", box=BAR, bars=[
     ["مع", 47, "47", "green"], ["ضد", 15, "15", "red"], ["امتنعو", 2, "2", "gold"]]),
   dict(k="steps", at="ودابا المشروع كيرجع", until="فاللجنة ديال المالية", box=WIDE, steps=[
     ["مجلس النواب", "قراءة تانية"], ["الجريدة الرسمية", "B.O."], ["التطبيق", "1/1/2027"]], gap=2.0, check_after=99),
   dict(k="vs", at="فاللجنة ديال المالية", until="شنو فيه كيهمك؟", box=WIDE,
        right=dict(title="التعديلات", value="200", sub="تقريبا", icon="file-text", color="blue"),
        left=dict(title="تقبلو", value="70", sub="تقريبا", icon="check", color="green"), gap=2.0),
   dict(k="vs", at="أولا، الديوانة على التيليفونات", until="ثانيا، الكرا", box=WIDE,
        right=dict(title="دابا", value="2,5%", sub="الديوانة", icon="phone", color="gold"),
        left=dict(title="المشروع", value="10%", sub="smartphone", icon="trending-up", color="red"), gap=2.0),
   dict(k="people", at="واش هادشي كيهم", until="ثانيا، الكرا", box=R_BOX, people=["man"],
        say=[dict(who=0, text="والتيليفون فالفاليزة؟", at=0.5)]),
   dict(k="bars", at="ثانيا، الكرا", until="مثال: دار فطنجة", box=BAR, bars=[
     ["دابا", 40000, "40.000 DH", "gold"], ["المشروع", 60000, "60.000 DH", "green"]]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], labels=True, at="مثال: دار فطنجة", until="وحتى الآن، ما لقينا", box=L_BOX),
   dict(k="big", text="48.000 DH", sub="4.000 × 12 · تحت 60.000", at="مثال: دار فطنجة", until="وحتى الآن، ما لقينا"),
   dict(k="warn", text="باقي مشروع · سول محاسب فالمغرب", at="وحتى الآن، ما لقينا", until="وفنفس المشروع", y=600),
   dict(k="vs", at="الخبر التاني: الصرف", until="ولكن الثمن اللي كتعطيك", box=WIDE,
        right=dict(title="الدرهم", value="- 0,6%", sub="12-17 نونبر", icon="trending-down", color="red"),
        left=dict(title="1.000 €", value="+65 DH", sub="تقريبا", icon="currency-euro", color="green"), gap=3.0),
   dict(k="hub", at="ولكن الثمن اللي كتعطيك", until="وفين تشوف الثمن", box=HUBB, center=["building-bank", "قارن"],
        items=[["coin-euro", "الثمن", "gold"], ["receipt", "الكوميسيون", "red"], ["wallet", "الوكالة", "blue"]], gap=1.0),
   dict(k="big", text="116,8", sub="مليار درهم · آخر أكتوبر · +13% تقريبا", at="الخبر التالت: التحويلات", until="ونصائح للعطلة:"),
   dict(k="cards", at="ونصائح للعطلة:", until="والإضراب ديال اليوم", box=WIDE, cols=3, cards=[
     ["id", "البيرميسو", "الريسيفوتا"], ["cash", "الكاش", "10.000 €"], ["car", "الطوموبيل", "180 يوم"],
     ["e-passport", "الباسبور", "التاريخ"], ["plane", "الطيارة", "مباشرة"]], gap=2.5),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="والإضراب ديال اليوم", box=BIGMAP),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول، من سعيد"),
   dict(k="people", at="السؤال الأول، من سعيد", until="السؤال الثاني، من فاطمة", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="التيليفون فالسوبور؟", at=0.5), dict(who=1, text="ثابت · ماشي فاليد", at=4.0, bg="green")]),
   dict(k="people", at="السؤال الثاني، من فاطمة", until="السؤال الثالث، من كريم", box=FULL, people=["hijab", "elder"],
        say=[dict(who=0, text="الواليدة 80 عام", at=0.5), dict(who=1, text="شوفي الفاتورة", at=4.0, bg="green")]),
   dict(k="people", at="السؤال الثالث، من كريم", until="السؤال الرابع، من خديجة", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="19.000 · نرفض؟", at=0.5)]),
   dict(k="vs", at="الجواب: تحت عشرين ألف", until="السؤال الرابع، من خديجة", box=L_BOX,
        right=dict(title="تحت 20.000", value="حقك", sub="ما ترفضش", icon="check", color="green"),
        left=dict(title="فوق 20.000", value="ارفض", sub="قبل 9/12", icon="x", color="red"), gap=1.5),
   dict(k="people", at="السؤال الرابع، من خديجة", until="السؤال الخامس، من يونس", box=R_BOX, people=["woman"],
        say=[dict(who=0, text="فاتني نونبر؟", at=0.5)]),
   dict(k="calendar", at="السؤال الرابع، من خديجة", until="السؤال الخامس، من يونس", box=L_BOX, day=9, month=12, sub="باقي الوقت"),
   dict(k="people", at="السؤال الخامس، من يونس", until="السؤال السادس، من مريم", box=R_BOX, people=["student"],
        say=[dict(who=0, text="تران 17:00 لميلانو", at=0.5)]),
   dict(k="map", view="north", pins=["Milano"], labels=True, at="السؤال الخامس، من يونس", until="السؤال السادس، من مريم", box=L_BOX),
   dict(k="people", at="السؤال السادس، من مريم", until="السؤال السابع، من رشيد", box=FULL, people=["girl", "office"],
        say=[dict(who=0, text="الميزانية تصادقات؟", at=0.5), dict(who=1, text="لا، باقي فاللجنة", at=3.0, bg="red")]),
   dict(k="people", at="السؤال السابع، من رشيد", until="السؤال التامن، من سميرة", box=R_BOX, people=["elder"],
        say=[dict(who=0, text="الكوطا 64؟", at=0.5)]),
   dict(k="people", at="السؤال التامن، من سميرة", until="السؤال التاسع، من حميد", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="بغاو مني 2.000 €", at=0.5), dict(who=1, text="هادا نصب", at=4.0, bg="red")]),
   dict(k="people", at="السؤال التاسع، من حميد", until="السؤال العاشر، من نادية", box=R_BOX, people=["man"],
        say=[dict(who=0, text="الكارطا ما شريت بيها", at=0.5)]),
   dict(k="calendar", at="السؤال التاسع، من حميد", until="السؤال العاشر، من نادية", box=L_BOX, day=16, month=12, sub="أول شرية"),
   dict(k="people", at="السؤال العاشر، من نادية", until="السؤال الحداش، من عبد الله", box=FULL, people=["woman", "child"],
        say=[dict(who=0, text="جوج ولاد وكنخدم", at=0.5)]),
   dict(k="people", at="السؤال الحداش، من عبد الله", until="السؤال التناش، من زينب", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="البيرمي المغربي؟", at=0.5)]),
   dict(k="map", **MED, route=["Casablanca", "Torino", "plane"], at="السؤال الحداش، من عبد الله", until="السؤال التناش، من زينب", box=L_BOX),
   dict(k="people", at="السؤال التناش، من زينب", until="السؤال التلطاش، من مصطفى", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="دار مكرية فمراكش", at=0.5)]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Marrakech"], labels=True, at="السؤال التناش، من زينب", until="السؤال التلطاش، من مصطفى", box=L_BOX),
   dict(k="people", at="السؤال التلطاش، من مصطفى", until="السؤال الربعطاش، من سلمى", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="خلصت 175 €", at=0.5), dict(who=1, text="الحد الأدنى 250 €", at=4.0, bg="red")]),
   dict(k="people", at="السؤال الربعطاش، من سلمى", until="وإلى عندك سؤال آخر", box=FULL, people=["girl", "elder"],
        say=[dict(who=0, text="البونس بالسن؟", at=0.5), dict(who=1, text="لا · بالإيزي", at=4.0, bg="gold")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص والتواريخ", at=0.2, until="الخبر الأول: التيليفون فاليد"),
   dict(k="rows", at="الخبر الأول: التيليفون فاليد", until="وتلاتة ديال النصائح", y=250, gap=100, size=42, rows=[
     ("التيليفون فاليد", "250 - 1.000 €", "الخبر الأول: التيليفون فاليد"),
     ("الغاز · نونبر", "+1,2%", "الخبر الثاني: الغاز فخدمة"),
     ("النازبي: الرفض", "9/12", "الخبر الثالث: اللي كياخد"),
     ("الإضراب: التران", "21:00", "الخبر الرابع: الإضراب"),
     ("المغرب: المالية", "47 / 15", "ومن المغرب: قانون"),
   ]),
   dict(k="hub", at="وتلاتة ديال النصائح", until="ورد البال لحاجة مهمة", box=HUBB, center=["check", "3 نصائح"],
        items=[["phone", "السوبور", "green"], ["file-text", "الإيزي يناير", "gold"], ["calculator", "الحساب", "blue"]], gap=2.5),
   dict(k="people", at="ورد البال لحاجة مهمة", until="دابا التواريخ اللي", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="بونس جديد فالتيك توك", at=0.5), dict(who=1, text="شوف الجريدة الرسمية", at=4.0, bg="gold")]),
   dict(k="steps", at="دابا التواريخ اللي", until="الثلاثاء خمستاش: الأدي", box=WIDE, steps=[
     ["الديكري فلوسي", "7/12"], ["الرفض", "9/12"], ["تعديلات الحكومة", "10/12"]], gap=2.0, check_after=99),
   dict(k="steps", at="الثلاثاء خمستاش: الأدي", until="وإلى كنتي مسافر للمغرب", box=WIDE, steps=[
     ["الأدي · الدولة", "15/12"], ["الكارطا · الإيمو", "16/12"], ["الأسينيو", "16-17/12"], ["الميزانية", "18/12"], ["الماماوات · الإيزي", "31/12"]], gap=1.8, check_after=99),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="وإلى كنتي مسافر للمغرب", until="إلى كان عندك سؤال، كتب", box=BIGMAP),
   dict(k="cta", at="إلى كان عندك سؤال، كتب", until="وسيفي هاد الفيديو باش", text="كتب سؤالك", sub="فالكومونتير"),
   dict(k="people", at="وسيفي هاد الفيديو باش", until="ابوني فالقناة، وفعل", box=FULL, people=["worker", "elder", "girl"],
        say=[dict(who=0, text="كنسوق كل نهار", at=1.0), dict(who=2, text="صيفطو لخويا", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، وفعل", until="وفالنشرات الجاية", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="cards", at="وفالنشرات الجاية", until="هادا محتوى إخباري", box=WIDE, cols=3, cards=[
     ["file-text", "الميزانية", "voti"], ["building-bank", "المغرب", "loi de finances"], ["users", "الإينبس", "INPS"]], gap=2.0),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="هادا محتوى إخباري", box=BIGMAP),
 ]),
]

THUMB = dict(
  title=[("التيليفون فيدك وانت كتسوق؟", (236, 196, 96)), "الخطية وخمسة ديال النقط والتوقيف", "والغاز ديال نونبر زاد مرة أخرى"],
  num="1.000 €", numsub="حتى لهنا الخطية من أول مرة · وبلا تخفيض",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
