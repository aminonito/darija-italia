import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-11-30.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-11-30-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-11-30-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_INF = "Istat prezzi al consumo nov. 2026 (provvisori, 30/11) · Teleborsa 30/11 · Il Diario del Lavoro 30/11"
S_INF2 = "Teleborsa 30/11 · Il Diario del Lavoro 30/11 · ARERA del. 58/2026 · registro 18/11, 21/11, 28/11"
S_RPF = "L. 207/2024 art. 1 c. 4 · INPS msg 3649/2026 · SAB 27/11 · CISL Scuola Torino 25/11"
S_DIS = "D.Lgs. 62/2024 · Sanità Informazione 26/10 · Pazienti.it 3/10 · UNAP Informa 2/10 · Il Tirreno 30/11"
S_MAN = "Giornale Partite Iva 30/11 · BusinessOnline 30/11 · InformazioneScuola 25/11 · ANSA 29/11 · INPS msg 3923"
S_CASE = "Calcoli nostri su Istat 30/11, INPS msg 3649/2026, D.Lgs. 62/2024 (esempio di fantasia)"
S_MAR = "Bank Al-Maghrib 27/11 · Office des changes (fine sett.) · Yabiladi/MAP 28/11 · Le Matin 24/11 · Le360 17/11"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="00 · أخبار السيمانة", src=S_HOME, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="شنو كاين فهاد النشرة؟", sub="الاثنين 30 نونبر 2026"),
   dict(k="people", at=0.6, until="شنو كاين فهاد النشرة؟", box=FULL, people=["woman", "man", "elder"],
        say=[dict(who=0, text="القفة ولات غالية!", at=0.8), dict(who=2, text="خبار بالأرقام", at=6.0, bg="green")]),
   dict(k="rows", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", y=280, gap=110, size=46, rows=[
     ("الغلا ديال نونبر", "5,5%", "عندنا الرقم الجديد"),
     ("بونس صغير: آخر أجل اليوم", "30/11", "عندنا آخر أجل اليوم"),
     ("الإعاقة والقانون 104", "1/1", "عندنا الإصلاح الجديد"),
     ("الميزانية 2027", "3/12", "عندنا الميزانية"),
   ]),
   dict(k="map", **MED, route=["Torino", "Casablanca"], at="ومن بعد، مثال عملي", until="وفالآخر، أسئلة", box=BIGMAP),
   dict(k="icons", at="قبل ما نبداو، جوج", until="الخبر الأول: الغلا", box=ICO, items=[
     ["file-certificate", "جوج مصادر", "green"], ["alert-triangle", "ماشي استشارة", "gold"], ["users", "سول الباترونا", "blue"]], gap=2.5),
   dict(k="chapter", num="01", title="الغلا فنونبر", at="الخبر الأول: الغلا", until="اليوم الصباح، المعهد"),
   dict(k="map", view="italy", hl=["Lazio"], pins=["Roma"], labels=False, at="اليوم الصباح، المعهد", until="الغلا على عام بقى", box=L_BOX),
   dict(k="people", at="اليوم الصباح، المعهد", until="الغلا على عام بقى", box=R_BOX, people=["office"],
        say=[dict(who=0, text="التقدير الأول ديال نونبر", at=1.0)]),
   dict(k="bars", at="الغلا على عام بقى", until="يعني اللي كان كيسوى", box=BAR, bars=[
     ["أكتوبر", 5.5, "5,5%", "gold"], ["نونبر", 5.5, "5,5%", "red"]]),
   dict(k="vs", at="يعني اللي كان كيسوى", until="ولكن على شهر واحد", box=WIDE,
        right=dict(title="نونبر 2025", value="100 €", sub="نفس الحوايج", icon="shopping-cart", color="gold"),
        left=dict(title="نونبر 2026", value="105,50 €", sub="تقريبا", icon="shopping-cart", color="red"), gap=4.0),
   dict(k="big", text="0,3%", sub="ناقص على شهر واحد (من أكتوبر لنونبر)", at="ولكن على شهر واحد", until="وكاين حتى المؤشر الأوروبي"),
   dict(k="rows", at="وكاين حتى المؤشر الأوروبي", until="واش هاد الرقم نهائي؟", y=330, gap=140, size=50, rows=[
     ("المؤشر الأوروبي", "5,6%", "وكاين حتى المؤشر الأوروبي"),
     ("الغلا المكتسب ديال 2026", "3,3%", "والإيستات قال حتى"),
   ]),
   dict(k="steps", at="واش هاد الرقم نهائي؟", until="علاش هاد الخبر مهم ليك؟", box=WIDE, steps=[
     ["التقدير الأول", "30/11"], ["الرقم النهائي", "من بعد"]], gap=3.0, check_after=1),
   dict(k="icons", at="علاش هاد الخبر مهم ليك؟", until="ملي كيكون الغلا فخمسة ونص", box=ICO, cols=4, items=[
     ["shopping-cart", "القفة", "gold"], ["bolt", "الضو والغاز", "red"], ["wallet", "البانسيون", "blue"], ["pig-money", "التيإفإر", "green"]], gap=2.0),
   dict(k="people", at="ملي كيكون الغلا فخمسة ونص", until="مثال حسبناه", box=FULL, people=["worker", "hijab"],
        say=[dict(who=0, text="الخلصة هي هي", at=1.0), dict(who=1, text="والشهر ولا قصير", at=5.0, bg="gold")]),
   dict(k="vs", at="مثال حسبناه", until="هادشي ماشي معناه", box=WIDE,
        right=dict(title="الخلصة 2025", value="1.500 €", sub="فالشهر", icon="wallet", color="gold"),
        left=dict(title="باش تبقى بحالها", value="1.582 €", sub="الفرق تقريبا 82 أورو", icon="calculator", color="green"), gap=5.0),
   dict(k="warn", text="المعلم ماشي ملزم يزيد بالغلا · الكونطرا الجماعي هو اللي كيحدد", at="هادشي ماشي معناه", y=820),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · شنو طلع أكثر وشنو تدير", src=S_INF2, items=[
   dict(k="chapter", num="02", title="شنو طلع أكثر؟", at=0.2, until="أولا الطاقة."),
   dict(k="bars", at="أولا الطاقة.", until="مثال بسيط: فاتورة", box=BAR, bars=[
     ["الطاقة المنظمة", 62.7, "62,7%", "red"], ["الطاقة الحرة", 30.4, "30,4%", "gold"]]),
   dict(k="vs", at="مثال بسيط: فاتورة", until="ثانيا الماكلة الطرية", box=WIDE,
        right=dict(title="الفاتورة قبل", value="100 €", sub="السوق الحر", icon="bolt", color="gold"),
        left=dict(title="الفاتورة دابا", value="130 €", sub="تقريبا", icon="bolt", color="red"), gap=4.0),
   dict(k="big", text="7,6%", sub="الماكلة الطرية على عام", at="ثانيا الماكلة الطرية", until="ثالثا القفة ديال السوق"),
   dict(k="bars", at="ثالثا القفة ديال السوق", until="يعني إلى كنتي كتصرف", box=BAR, bars=[
     ["القفة · أكتوبر", 2.3, "2,3%", "gold"], ["القفة · نونبر", 2.6, "2,6%", "red"]]),
   dict(k="people", at="يعني إلى كنتي كتصرف", until="وشنو اللي هبط؟", box=FULL, people=["hijab", "girl"],
        say=[dict(who=0, text="ربع مية ولات ربع مية وعشرة", at=1.0, bg="gold")]),
   dict(k="rows", at="وشنو اللي هبط؟", until="هادي إشارة أن المشكل", y=300, gap=120, size=46, rows=[
     ("الخدمات", "2,5%", "وشنو اللي هبط؟"),
     ("الغلا الأساسي", "1,8%", "والغلا الأساسي"),
     ("الحوايج اللي كنشريو بزاف", "5,3%", "والحوايج اللي كنشريوها"),
     ("السلع", "7,8%", "والسلع بصفة عامة"),
   ]),
   dict(k="chapter", num="03", title="شنو تقدر تدير؟", at="دابا شنو تقدر تدير؟", until="أول حاجة: البونس الاجتماعي"),
   dict(k="icons", at="أول حاجة: البونس الاجتماعي", until="الإيزي ديال هاد العام كيموت", box=ICO, items=[
     ["bolt", "الضو", "gold"], ["flame", "الغاز", "red"], ["certificate", "الإيزي كل عام", "green"]], gap=2.5),
   dict(k="calendar", at="الإيزي ديال هاد العام كيموت", until="ثاني حاجة: من غدا", box=R_BOX, day=31, month=12, sub="الإيزي كيموت"),
   dict(k="calendar", at="ثاني حاجة: من غدا", until="الغاز ما داخلش", box=R_BOX, day=1, month=12, sub="تبديل الضو فنهار"),
   dict(k="map", view="italy", hl=["Piemonte"], pins=["Torino"], labels=False, at="ثاني حاجة: من غدا", until="الغاز ما داخلش", box=L_BOX),
   dict(k="steps", at="قبل ما تبدل، قارن", until="ثالث حاجة: ما تيقش", box=WIDE, steps=[
     ["الثمن ديال الكيلوواط", ""], ["المصاريف الثابتة", ""], ["العقد القديم", ""], ["14 يوم باش ترجع", "أونلاين"]], gap=3.0, check_after=99),
   dict(k="people", at="ثالث حاجة: ما تيقش", until="ورابع حاجة، للي عندو", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="الفاتورة غادي تنقص للنص!", at=1.0, bg="red"), dict(who=1, text="عطيني العرض بالكتابة", at=6.0, bg="green")]),
   dict(k="vs", at="ورابع حاجة، للي عندو", until="وحاجة أخيرة فهاد الخبر", box=WIDE,
        right=dict(title="الخصم ديال المازوط", value="23/11", sub="سالا", icon="gas-station", color="red"),
        left=dict(title="قرار جديد", value="ما كاينش", sub="حتى لدابا", icon="file-text", color="gold"), gap=5.0),
   dict(k="big", text="1,5% + 75%", sub="التيإفإر: كل عام + جزء من الغلا", at="وحاجة أخيرة فهاد الخبر", until="فالخبر الجاي، ندخلو"),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="04 · بونس 20.000: آخر أجل اليوم", src=S_RPF, items=[
   dict(k="chapter", num="04", title="البونس الصغير: آخر أجل اليوم", at=0.2, until="القصة باختصار"),
   dict(k="people", at="القصة باختصار", until="ما كيفوتش عشرين ألف", box=FULL, people=["worker", "woman"],
        say=[dict(who=0, text="شنو هاد السطر الزايد؟", at=1.0), dict(who=1, text="بلا ضريبة، تحت 20.000", at=6.0, bg="green")]),
   dict(k="big", text="20.000 €", sub="الدخل ديال العام: الحد", at="ما كيفوتش عشرين ألف", until="الإينبس، فالرسالة رقم"),
   dict(k="icons", at="الإينبس، فالرسالة رقم", until="البونس كيتعطى بوحدو", box=ICO, items=[
     ["briefcase", "النازبي", "blue"], ["building-factory", "الكاسا إنتيغراسيوني", "gold"], ["tractor", "الفلاحة", "green"]], gap=2.5),
   dict(k="text", text="INPS · messaggio 3649 · 10/11/2026", at="الإينبس، فالرسالة رقم", until="البونس كيتعطى بوحدو", y=880, size=40),
   dict(k="calendar", at="البونس كيتعطى بوحدو", until="كيفاش تعرف واش شديتيه؟", box=WIDE, day=1, month=1, sub="المتأخرات من يناير · الخلاص فنونبر"),
   dict(k="doc", at="كيفاش تعرف واش شديتيه؟", until="شنو المشكل؟ الإينبس", box=DOCB, title="CEDOLINO / DETTAGLIO PAGAMENTO", rows=["RETRIBUZIONE", "NASPI", "SOMMA NON IMPONIBILE", "NETTO"],
        focus=2, tag="03 · SOMMA NON IMPONIBILE", done=[0, 1], warn=[], doc_at=0.4),
   dict(k="vs", at="شنو المشكل؟ الإينبس", until="إلى كان الدخل ديالك فالعام كامل", box=WIDE,
        right=dict(title="الإينبس", value="النازبي", sub="كيحسب غير هادي", icon="building-bank", color="blue"),
        left=dict(title="نوي با", value="المدرسة", sub="كيحسب غير هادي", icon="school", color="gold"), gap=4.0),
   dict(k="warn", text="فوق 20.000 فالعام = البونس كيرجع من بعد", at="إلى كان الدخل ديالك فالعام كامل", until="وهنا جا الأجل", y=640),
   dict(k="calendar", at="وهنا جا الأجل", until="كيفاش؟ فالموقع", box=WIDE, day=30, month=11, sub="اليوم · آخر أجل للرفض"),
   dict(k="steps", at="كيفاش؟ فالموقع", until="ورد البال: اللي خدم فالمدرسة", box=WIDE, steps=[
     ["MyINPS · SPID / CIE", ""], ["Benefici fiscali - Rinuncia", ""], ["NoiPA · Gestione benefici fiscali", ""]], gap=4.0, check_after=99),
   dict(k="people", at="ورد البال: اللي خدم فالمدرسة", until="وكيفاش تحسب الدخل", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="خدمت فالمدرسة وشديت النازبي", at=1.0), dict(who=1, text="ارفضي جوج مرات", at=6.0, bg="gold")]),
   dict(k="icons", at="وكيفاش تحسب الدخل", until="مثالين حسبناهم", box=ICO, items=[
     ["receipt", "الخلصات", "gold"], ["briefcase", "النازبي", "blue"], ["coin-euro", "دخل آخر", "green"]], gap=2.0),
   dict(k="map", view="north", hl=["Lombardia"], pins=["Milano"], labels=False, at="مثالين حسبناهم", until="حميد خدم تسعة", box=L_BOX),
   dict(k="bars", at="يوسف خدم ستة", until="حميد خدم تسعة", box=R_BOX, bars=[
     ["الخدمة", 10200, "10.200", "gold"], ["النازبي", 6900, "6.900", "blue"], ["المجموع", 17100, "17.100", "green"]]),
   dict(k="bars", at="حميد خدم تسعة", until="وإلى رفضتي وفالأخير", box=BAR, bars=[
     ["الخدمة", 18000, "18.000", "gold"], ["النازبي", 3900, "3.900", "blue"], ["المجموع", 21900, "21.900", "red"]]),
   dict(k="text", text="حميد فوق 20.000: يرفض اليوم", at="المجموع تقريبا واحد وعشرين", until="وإلى رفضتي وفالأخير", y=880, size=42),
   dict(k="vs", at="وإلى رفضتي وفالأخير", until="هاد الحسابات تقريبية", box=WIDE,
        right=dict(title="رفضتي وطلعتي تحت", value="730", sub="كترجع تاخدو", icon="receipt-tax", color="green"),
        left=dict(title="ما رفضتيش وطلعتي فوق", value="كيرجع", sub="ماشي خطية", icon="alert-triangle", color="gold"), gap=6.0),
   dict(k="people", at="هاد الحسابات تقريبية", box=FULL, people=["clerk", "man"],
        say=[dict(who=0, text="جيب الخلصات والنازبي", at=1.0, bg="green"), dict(who=1, text="اليوم قبل الليل", at=6.0, bg="gold")]),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="05 · الإعاقة والقانون 104 من يناير", src=S_DIS, items=[
   dict(k="chapter", num="05", title="الإعاقة و104: الطريق الجديد", at=0.2, until="هاد الإصلاح جا"),
   dict(k="text", text="D.Lgs. 62/2024", at="هاد الإصلاح جا", until="بدا كتجربة", y=500, size=90, font="Tajawal-Black"),
   dict(k="map", view="italy", labels=False, pins=["Milano", "Roma", "Torino"], at="بدا كتجربة", until="ومن واحد يناير ألفين", box=L_BOX),
   dict(k="big", text="60", sub="مقاطعة فالتجربة من مارس 2026", at="وصل لستين مقاطعة", until="ومن واحد يناير ألفين", x=1380, size=200),
   dict(k="calendar", at="ومن واحد يناير ألفين", until="شنو كيتبدل؟ أول حاجة", box=WIDE, day=1, month=1, sub="2027 · إيطاليا كاملة"),
   dict(k="vs", at="شنو كيتبدل؟ أول حاجة", until="هاد الشهادة كيقدر", box=WIDE,
        right=dict(title="قبل", value="2 خطوات", sub="الشهادة + طلب إداري", icon="file-text", color="gold"),
        left=dict(title="من يناير", value="خطوة وحدة", sub="الشهادة كتبدا الملف", icon="stethoscope", color="green"), gap=7.0),
   dict(k="people", at="هاد الشهادة كيقدر", until="ثاني حاجة: شكون كيقرر", box=FULL, people=["doctor", "elder"],
        say=[dict(who=1, text="واش مسجل فالخدمة؟", at=1.0), dict(who=0, text="إيه، كنصيفطها أونلاين", at=6.0, bg="green")]),
   dict(k="steps", at="ثاني حاجة: شكون كيقرر", until="وتقييم واحد كيجمع", box=WIDE, steps=[
     ["قبل: لجنة الأوسل", ""], ["ومن بعد الإينبس", ""], ["من يناير: الإينبس بوحدو", ""]], gap=3.5, check_after=99),
   dict(k="icons", at="وتقييم واحد كيجمع", until="ثالث حاجة: الطريقة", box=ICO, cols=4, items=[
     ["certificate", "الإعاقة المدنية", "blue"], ["user", "العمى والصمم", "gold"], ["file-certificate", "القانون 104", "green"], ["briefcase", "الإدماج فالخدمة", "blue"]], gap=2.0),
   dict(k="people", at="ثالث حاجة: الطريقة", until="شنو ما كيتبدلش؟", box=FULL, people=["elder", "woman", "child"],
        say=[dict(who=1, text="كيفاش عايش، ماشي غير المرض", at=2.0, bg="green")]),
   dict(k="vs", at="شنو ما كيتبدلش؟", until="ورد البال: الشهادة الطبية", box=WIDE,
        right=dict(title="المحضر القديم", value="صالح", sub="ما تعاودش الفيزيطا", icon="file-certificate", color="green"),
        left=dict(title="فيه مراجعة", value="صالح", sub="حتى تسالي المراجعة", icon="calendar", color="gold"), gap=8.0),
   dict(k="warn", text="الشهادة ماشي = كل الحقوق بوحدهم · الإجازات والتعويضات عندهم شروط", at="ورد البال: الشهادة الطبية", until="وكاين حاجة باقية", y=640),
   dict(k="people", at="وكاين حاجة باقية", until="هاد التغيير كيهم", box=FULL, people=["clerk"],
        say=[dict(who=0, text="مرسوم المعايير: ما واضحش واش خرج", at=1.0, bg="gold")]),
   dict(k="map", **MED, route=["Casablanca", "Torino", "plane"], at="هاد التغيير كيهم", until="لهذا، شنو تدير؟", box=BIGMAP),
   dict(k="steps", at="باختصار، الطريق الجديد", until="وإلى عندك ديجا الحقوق", box=WIDE, steps=[
     ["الطبيب: الشهادة", ""], ["أونلاين للإينبس", ""], ["التقييم", ""], ["النتيجة", ""]], gap=3.0, check_after=99),
   dict(k="icons", at="لهذا، شنو تدير؟", until="باختصار، الطريق الجديد", box=ICO, items=[
     ["stethoscope", "طبيب العائلة", "green"], ["file-text", "الوراق الطبية", "gold"], ["users", "الباترونا", "blue"]], gap=4.0),
   dict(k="people", at="وإلى عندك ديجا الحقوق", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="غادي تضيع ليك 104!", at=1.0, bg="red"), dict(who=1, text="الحقوق ديالي باقية", at=5.0, bg="green")]),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="06 · الميزانية 2027 والفلوس ديال دجنبر", src=S_MAN, items=[
   dict(k="chapter", num="06", title="الميزانية 2027: مشروع", at=0.2, until="أول حاجة خاصك تعرفها"),
   dict(k="warn", text="حتى تعديل ما تصوت حتى لدابا", at="أول حاجة خاصك تعرفها", until="المشروع ديال الحكومة كاين", y=600),
   dict(k="map", view="italy", hl=["Lazio"], pins=["Roma"], labels=False, at="المشروع ديال الحكومة كاين", until="التصويت على التعديلات", box=L_BOX),
   dict(k="bars", at="المشروع ديال الحكومة كاين", until="التصويت على التعديلات", box=R_BOX, bars=[
     ["التعديلات", 6600, "6.600", "gold"], ["المختارين", 700, "700", "green"]]),
   dict(k="steps", at="التصويت على التعديلات", until="شنو كاين فالنص", box=WIDE, steps=[
     ["التصويت فاللجنة", "3/12"], ["تعديلات الحكومة", "10/12"], ["القاعة", "18/12"], ["مجلس الشيوخ", "آخر دجنبر"]], gap=3.5, check_after=99),
   dict(k="text", text="تواريخ متوقعة، ماشي نهائية", at="هادو تواريخ متوقعة", until="شنو كاين فالنص", y=880, size=44),
   dict(k="big", text="≈ 2.450 €", sub="الزيادة الكاملة حتى 4 مرات الحد الأدنى", at="شنو كاين فالنص", until="وفالنص كاين حتى أن السن"),
   dict(k="big", text="+1", sub="شهر فالسن ديال البانسيون 2027 · مشروع", at="وفالنص كاين حتى أن السن", until="وشنو كاين فالاقتراحات؟"),
   dict(k="people", at="وشنو كاين فالاقتراحات؟", until="واحد الاقتراح كيعطي", box=FULL, people=["office", "elder"],
        say=[dict(who=0, text="5 ولا 6 ديال المرات؟", at=1.0), dict(who=1, text="باقي اقتراح", at=5.0, bg="gold")]),
   dict(k="vs", at="واحد الاقتراح كيعطي", until="واقتراح آخر على المصاريف", box=WIDE,
        right=dict(title="80 عام وفوق", value="50%", sub="تصليح الدار", icon="home", color="gold"),
        left=dict(title="ما كيعتمدش على راسو", value="75%", sub="اقتراح", icon="heart", color="green"), gap=6.0),
   dict(k="icons", at="واقتراح آخر على المصاريف", until="كل هادشي اقتراحات", box=ICO, items=[
     ["baby-carriage", "البيبي سيتر", "blue"], ["calendar", "64 عام", "gold"], ["building-store", "الكوندونو", "red"]], gap=3.0),
   dict(k="warn", text="اقتراحات · ممكن ما يدوزوش · تسنى القانون النهائي", at="كل هادشي اقتراحات", until="ودابا، الفلوس ديال دجنبر", y=640),
   dict(k="chapter", num="07", title="الفلوس ديال دجنبر", at="ودابا، الفلوس ديال دجنبر", until="غدا الثلاثاء واحد دجنبر"),
   dict(k="calendar", at="غدا الثلاثاء واحد دجنبر", until="وللبانسيونات الصغيرة", box=R_BOX, day=1, month=12, sub="البانسيون + التريديتشيزيما"),
   dict(k="people", at="غدا الثلاثاء واحد دجنبر", until="وللبانسيونات الصغيرة", box=L_BOX, people=["elder"],
        say=[dict(who=0, text="غدا الخلاص", at=1.0, bg="green")]),
   dict(k="big", text="154,94 €", sub="حتى لهاد المبلغ · البانسيونات الصغيرة · بلا طلب", at="وللبانسيونات الصغيرة", until="الأسينيو أونيكو ديال الولاد"),
   dict(k="steps", at="الأسينيو أونيكو ديال الولاد", until="وحاجة أخرى: الإضراب", box=WIDE, steps=[
     ["الأدي · طلب جديد", "15/12"], ["نوي با · التريديتشيزيما", "15/12"], ["الإيمو · الكارطا", "16/12"], ["الأسينيو", "16-17/12"], ["الأدي", "23/12"]], gap=3.0, check_after=99),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="وحاجة أخرى: الإضراب", until="إلى عندك سفر للمغرب", box=BIGMAP),
   dict(k="people", at="إلى عندك سفر للمغرب", box=FULL, people=["man", "woman"],
        say=[dict(who=1, text="الجمعة 4 دجنبر: إضراب", at=0.6, bg="gold"), dict(who=0, text="نشوف الشركة", at=4.0, bg="green")]),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="08 · مثال عملي: عائلة فطورينو", src=S_CASE, items=[
   dict(k="chapter", num="08", title="مثال عملي: عائلة فطورينو", at=0.2, until="خدينا عائلة مغربية"),
   dict(k="map", view="north", hl=["Piemonte"], pins=["Torino"], labels=False, at="خدينا عائلة مغربية", until="أول حاجة: القفة", box=L_BOX),
   dict(k="people", at="خدينا عائلة مغربية", until="أول حاجة: القفة", box=R_BOX, people=["worker", "hijab", "elder"],
        say=[dict(who=0, text="كريم", at=2.0), dict(who=1, text="نادية", at=4.0), dict(who=2, text="الحاج أحمد", at=6.0)]),
   dict(k="vs", at="أول حاجة: القفة", until="والفاتورة ديال الضو", box=WIDE,
        right=dict(title="القفة قبل", value="400 €", sub="فالشهر", icon="shopping-cart", color="gold"),
        left=dict(title="القفة دابا", value="410 €", sub="120 أورو فالعام", icon="shopping-cart", color="red"), gap=5.0),
   dict(k="doc", at="شنو دار كريم؟", until="ثاني حاجة: البونس", box=DOCB, title="BOLLETTA LUCE", rows=["CODICE POD", "OFFERTA", "SPESA MATERIA ENERGIA", "TOTALE DA PAGARE"],
        focus=0, tag="01 · CODICE POD", done=[], warn=[], doc_at=0.4),
   dict(k="steps", at="ثاني حاجة: البونس", until="حسبات الدخل ديال العام", box=WIDE, steps=[
     ["المدرسة · من يناير لماي", ""], ["النازبي · فالصيف", ""], ["المدرسة · من شتنبر", ""]], gap=3.0, check_after=99),
   dict(k="people", at="حسبات الدخل ديال العام", until="ثالث حاجة: الحاج أحمد", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="قريب من 20.000، ما متأكداش", at=1.0), dict(who=1, text="ارفضي فالجوج اليوم", at=6.0, bg="green")]),
   dict(k="vs", at="ثالث حاجة: الحاج أحمد", until="كريم مشى للباترونا", box=WIDE,
        right=dict(title="الخطوة 1", value="الطبيب", sub="الشهادة أونلاين", person="doctor", color="green"),
        left=dict(title="الخطوة 2", value="الإينبس", sub="التقييم", icon="building-bank", color="blue"), gap=6.0),
   dict(k="icons", at="كريم مشى للباترونا", until="ورابع حاجة: البانسيون", box=ICO, items=[
     ["users", "الباترونا", "blue"], ["file-text", "دوسي واحد", "gold"]], gap=2.5),
   dict(k="calendar", at="ورابع حاجة: البانسيون", until="وخامس حاجة: الإيزي", box=R_BOX, day=1, month=12, sub="البانسيون + التريديتشيزيما"),
   dict(k="people", at="ورابع حاجة: البانسيون", until="وخامس حاجة: الإيزي", box=L_BOX, people=["elder"],
        say=[dict(who=0, text="الكيدولينو بالسبيد", at=2.0, bg="green")]),
   dict(k="map", **MED, pins=["Torino", "Oujda"], at="وخامس حاجة: الإيزي", until="والحساب ديال العائلة", box=BIGMAP),
   dict(k="rows", at="والحساب ديال العائلة", until="شنو الأخطاء اللي العائلة", y=300, gap=120, size=46, rows=[
     ("القفة", "+10 €", "عشرة أورو زايدين"),
     ("الضو إلى ما بدلوش", "+30 €", "وممكن تلاتين أورو"),
     ("البونس ديال نادية", "OK", "والبونس ديال نادية"),
     ("البانسيون فيناير", "+3,2%", "والبانسيون ديال الواليد كتزيد"),
   ]),
   dict(k="steps", at="شنو الأخطاء اللي العائلة", until="وإلى عندك حالة بحال", box=WIDE, bad=True, steps=[
     ["عقد فالباب", ""], ["نسيان الرفض", ""], ["التسنا ليناير", ""], ["السبيد لبراني", ""]], gap=3.0, check_after=99),
   dict(k="people", at="وإلى عندك حالة بحال", box=FULL, people=["clerk", "worker"],
        say=[dict(who=0, text="كل عائلة عندها الحالة ديالها", at=1.0, bg="green")]),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="09 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="09", title="من المغرب", at=0.2, until="أول خبر: الدرهم"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=False, at="أول خبر: الدرهم", until="يعني ألف أورو", box=BIGMAP),
   dict(k="vs", at="يعني ألف أورو", until="ولكن رد البال: هادا ثمن", box=WIDE,
        right=dict(title="1.000 €", value="10.995 DH", sub="الثمن المرجعي 27/11", icon="currency-euro", color="gold"),
        left=dict(title="الدولار", value="10 DH +", sub="طلع فوق 10", icon="cash", color="blue"), gap=5.0),
   dict(k="people", at="ولكن رد البال: هادا ثمن", until="ثاني خبر: التحويلات", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="شحال غادي يوصل بالدرهم؟", at=1.0), dict(who=1, text="قارن جوج ولا تلاتة", at=6.0, bg="green")]),
   dict(k="bars", at="ثاني خبر: التحويلات", until="الأرقام ديال آخر أكتوبر", box=BAR, bars=[
     ["آخر شتنبر 2025", 92.6, "92,6", "gold"], ["آخر شتنبر 2026", 103, "+103", "green"]]),
   dict(k="text", text="مليار درهم · مكتب الصرف · تقريبا 11% زيادة", at="ثاني خبر: التحويلات", until="الأرقام ديال آخر أكتوبر", y=880, size=42),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="وفنفس الموضوع، نهار", until="ثالث خبر: الميزانية", box=BIGMAP),
   dict(k="steps", at="ثالث خبر: الميزانية", until="من الحوايج اللي فيه", box=WIDE, steps=[
     ["مجلس النواب", "14/11"], ["مجلس المستشارين", "دابا"]], gap=3.0, check_after=1),
   dict(k="bars", at="من الحوايج اللي فيه", until="وفنفس المشروع، العتبة", box=BAR, bars=[
     ["الكرا المعفى قبل", 40000, "40.000 DH", "gold"], ["الكرا المعفى (مشروع)", 60000, "60.000 DH", "green"]]),
   dict(k="vs", at="وفنفس المشروع، العتبة", until="إلى عندك دار فالمغرب", box=WIDE,
        right=dict(title="العتبة", value="100.000 DH", sub="كانت 80.000", icon="briefcase", color="gold"),
        left=dict(title="فوق العتبة", value="20%", sub="كانت 30%", icon="percentage", color="green"), gap=5.0),
   dict(k="people", at="إلى عندك دار فالمغرب", until="رابع حاجة: الخدمات", box=FULL, people=["elder", "man"],
        say=[dict(who=0, text="مكري الدار فطنجة", at=1.0), dict(who=1, text="سول محاسب فالمغرب", at=5.0, bg="green")]),
   dict(k="icons", at="رابع حاجة: الخدمات", until="ولكن فإيطاليا، القاعدة", box=ICO, items=[
     ["license", "تجديد البيرمي", "blue"], ["id", "الهوية الرقمية", "gold"], ["credit-card", "الخلاص أونلاين", "green"]], gap=3.0),
   dict(k="warn", text="فإيطاليا: البيرمي المغربي عام واحد من الريزيدينسا", at="ولكن فإيطاليا، القاعدة", until="والفيش أنطروبومتريك", y=640),
   dict(k="calendar", at="والفيش أنطروبومتريك", until="وخامس حاجة، للي غادي", box=WIDE, day=9, month=11, sub="السوابق أونلاين · السحب فالقنصلية"),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="وخامس حاجة، للي غادي", until="ومعاك الباسبور", box=BIGMAP),
   dict(k="icons", at="ومعاك الباسبور", until="وإلى كنتي هاز معاك", box=ICO, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "البيرميسو القديم", "gold"], ["receipt", "الريسيفوطا", "green"]], gap=1.5),
   dict(k="vs", at="وإلى كنتي هاز معاك", until="ونصيحة أخيرة", box=WIDE,
        right=dict(title="الكاش", value="10.000 €", sub="كتصرح فالديوانة", icon="cash", color="gold"),
        left=dict(title="الطوموبيل", value="180", sub="يوم فالعام", icon="car", color="blue"), gap=5.0),
   dict(k="people", at="ونصيحة أخيرة", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="الموعد ديال القنصلية؟", at=1.0), dict(who=1, text="خوديه من دابا", at=5.0, bg="green")]),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="10 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="10", title="سؤال وجواب", at=0.2, until="السؤال الأول، من خديجة"),
   dict(k="people", at="السؤال الأول، من خديجة", until="السؤال الثاني، من رشيد", box=FULL, people=["hijab", "office"],
        say=[dict(who=0, text="الخلصة كتطلع بوحدها؟", at=1.0), dict(who=1, text="لا · الكونطرا الجماعي", at=5.0, bg="gold")]),
   dict(k="map", view="north", hl=["Piemonte"], pins=["Torino"], labels=False, at="السؤال الثاني، من رشيد", until="السؤال الثالث، من سميرة", box=L_BOX),
   dict(k="big", text="3,2%", sub="مؤقت من 1 يناير", at="السؤال الثاني، من رشيد", until="السؤال الثالث، من سميرة", x=1350, size=200),
   dict(k="people", at="السؤال الثالث، من سميرة", until="السؤال الرابع، من يوسف", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="نرفض البونس؟", at=1.0), dict(who=1, text="قريبة وشاكة؟ ارفضي", at=5.0, bg="green")]),
   dict(k="people", at="السؤال الرابع، من يوسف", until="السؤال الخامس، من الحاجة", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="فاتني الأجل!", at=1.0, bg="red"), dict(who=1, text="غير ترجيع، ماشي خطية", at=5.0, bg="green")]),
   dict(k="people", at="السؤال الخامس، من الحاجة", until="السؤال السادس، من حميد", box=FULL, people=["elder", "doctor"],
        say=[dict(who=0, text="نعاود الفيزيطا؟", at=1.0), dict(who=1, text="لا، المحضر صالح", at=5.0, bg="green")]),
   dict(k="people", at="السؤال السادس، من حميد", until="السؤال السابع، من نادية", box=FULL, people=["worker", "doctor"],
        say=[dict(who=0, text="شكون يدير الشهادة؟", at=1.0), dict(who=1, text="طبيب مسجل", at=5.0, bg="green")]),
   dict(k="people", at="السؤال السابع، من نادية", until="السؤال الثامن، من كريم", box=FULL, people=["girl", "office"],
        say=[dict(who=0, text="بونس جديد من يناير؟", at=1.0), dict(who=1, text="باقي ما تصوت", at=5.0, bg="gold")]),
   dict(k="vs", at="السؤال الثامن، من كريم", until="السؤال التاسع، من عبد الله", box=WIDE,
        right=dict(title="الخصم", value="سالا", sub="23/11", icon="gas-station", color="red"),
        left=dict(title="قرار جديد", value="لا", sub="حتى لدابا", icon="file-text", color="gold"), gap=4.0),
   dict(k="map", **MED, route=["Bergamo", "Casablanca"], at="السؤال التاسع، من عبد الله", until="السؤال العاشر، من سلمى", box=BIGMAP),
   dict(k="people", at="السؤال العاشر، من سلمى", until="السؤال الحادي عشر", box=FULL, people=["student", "clerk"],
        say=[dict(who=0, text="البيرميسو كيسالي فمارس", at=1.0), dict(who=1, text="جدد قبل 10 دجنبر", at=6.0, bg="green")]),
   dict(k="people", at="السؤال الحادي عشر", until="السؤال الثاني عشر", box=FULL, people=["woman", "child"],
        say=[dict(who=0, text="المحضر فيه مراجعة", at=1.0), dict(who=1, text="الحقوق باقية", at=5.0, bg="green")]),
   dict(k="calendar", at="السؤال الثاني عشر", until="وإلى عندك سؤال آخر", box=WIDE, day=31, month=12, sub="الإيزي كيموت · الجديد من يناير"),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب السؤال ديالك", sub="فالكومونتير"),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="11 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="11", title="الملخص والتواريخ", at=0.2, until="نعاودو بسرعة"),
   dict(k="rows", at="نعاودو بسرعة", until="ودابا التواريخ ديال الأيام الجاية", y=250, gap=100, size=42, rows=[
     ("الغلا فنونبر", "5,5%", "نعاودو بسرعة"),
     ("آخر أجل للرفض", "30/11", "جوج: اليوم"),
     ("الإعاقة و104", "1/1", "تلاتة: من واحد"),
     ("الميزانية: التصويت", "3/12", "ربعة: المانوفرا"),
     ("الأورو بالدرهم", "10,99", "خمسة: من المغرب"),
     ("البيرمي المغربي", "1", "ستة: البيرمي"),
   ]),
   dict(k="steps", at="ودابا التواريخ ديال الأيام الجاية", until="غدا الثلاثاء واحد دجنبر", box=WIDE, steps=[
     ["الرفض · الأكونطو · الروطاماسيون", "30/11"]], gap=2.0, check_after=99),
   dict(k="steps", at="غدا الثلاثاء واحد دجنبر", until="ستاش دجنبر: الإيمو", box=WIDE, steps=[
     ["البانسيون · الضو", "1/12"], ["التصويت فاللجنة", "3/12"], ["الإضراب", "4/12"], ["الديكري فلوسي · الروطاماسيون", "7/12"]], gap=3.0, check_after=99),
   dict(k="steps", at="ستاش دجنبر: الإيمو", until="وحاجة مهمة بزاف", box=WIDE, steps=[
     ["الإيمو · الكارطا", "16/12"], ["الأسينيو", "16-17/12"], ["الإيزي · الماماوات", "31/12"]], gap=3.0, check_after=99),
   dict(k="warn", text="المشاريع ماشي قانون حتى تخرج فالجريدة الرسمية", at="وحاجة مهمة بزاف", until="وحاجة عملية: كتب", y=600),
   dict(k="people", at="وحاجة عملية: كتب", until="وإلى فاتك شي فيديو", box=FULL, people=["elder", "girl"],
        say=[dict(who=1, text="نشوفو الكيدولينو مع بعض", at=3.0, bg="green")]),
   dict(k="icons", at="وإلى فاتك شي فيديو", until="وكل نهار كاين", box=ICO, cols=4, items=[
     ["license", "تبديل البيرمي", "blue"], ["id", "البيرميسو", "gold"], ["heart", "الجنسية", "green"], ["plane", "الفيزا", "blue"]], gap=2.0),
   dict(k="steps", at="وكل نهار كاين", until="وإلى كان عندك شي واحد", box=WIDE, steps=[
     ["فيديو قصير", "13:00"], ["النشرة الطويلة", "16:30"], ["فيديو قصير", "19:00"], ["الشرح الكامل", "20:30"]], gap=2.0, check_after=99),
   dict(k="people", at="وإلى كان عندك شي واحد", until="سيفي هاد الفيديو", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="الكود ديال السبيد؟ لا!", at=4.0, bg="red")]),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="سيفي هاد الفيديو", until="وإلى عجبك هاد الفيديو", box=BIGMAP),
   dict(k="cta", at="وإلى عجبك هاد الفيديو", until="وكتب لينا فالكومونتير", text="ابوني فالقناة", sub="وفعل الجرس"),
   dict(k="people", at="وكتب لينا فالكومونتير", box=FULL, people=["worker", "elder", "hijab"],
        say=[dict(who=1, text="شنو فادك أكثر؟", at=2.0), dict(who=2, text="صيفطو لشي واحد", at=6.0, bg="green")]),
 ]),
]

THUMB = dict(
  title=[("الغلا ما نقصش فنونبر", (236, 196, 96)), "الدخل فوق 20.000 أورو؟", "ارفض البونس قبل الليل"],
  num="5,5%", numsub="الغلا فنونبر",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
