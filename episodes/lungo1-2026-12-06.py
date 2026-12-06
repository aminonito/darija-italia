import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-06.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-06-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-06-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_PEN = "INPS msg 3923 del 27/11/2026 · Edotto 30/11 · EC News 2/12 · InformazioneFiscale 1/12 · Lentepubblica 1/12"
S_RIV = "D.M. MEF-Lavoro (GU 24/11/2026) · QuiFinanza 25/11 · Money.it 5/12 · registro 5/12"
S_BUS = "Money.it 5/12/2026 · Edotto 3/12/2026 (conguaglio) · NoiPA"
S_MAN = "IlPoliticoWeb 4/12 · QuotidianoContribuenti 5/12 · Sky TG24 3/12 · registro 4-5/12"
S_AGE = "Lentepubblica 1/12 · Money.it 5/12 · QuotidianoContribuenti 5/12 · Min. Lavoro circ. 7185 · registro 4-5/12"
S_CASE = "Esempio di fantasia · calcoli nostri · fonti dei capitoli 01-05"
S_MAR = "La Vie Éco 4/12 · Hespress 4/12 · Le Matin 2/12 · Le360 1/12 · Office des Changes via Bladi 3/1/2026 e LesMRE · Yabiladi 30/11 · Médias24 30/11"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
CED = ["TREDICESIMA", "QUATTORDICESIMA", "IMPORTO AGGIUNTIVO", "NETTO"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · البانسيون ديال دجنبر", src=S_HOME, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="إلى ما زال ما مشترك", sub="الحد 6 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["elder", "hijab", "worker"],
        say=[dict(who=0, text="جاتني زيادة؟", at=0.8), dict(who=2, text="والتريديتشيزيما؟", at=5.0)]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["wallet", "البانسيون", "dicembre"], ["trending-up", "2027", "+3,2%"], ["receipt", "الخلصة", "busta paga"],
     ["building-bank", "الميزانية", "manovra"], ["calendar", "الأجندة", "7/12"]], gap=3.0),
   dict(k="map", view="north", pins=["Padova"], labels=True, at="ومن بعد، مثال عملي", until="ومن المغرب، تذكير", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="ومن المغرب، تذكير", until="قبل ما نبداو، جوج", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: البانسيون", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "الإينبس", "green"], ["scale", "الكاف", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="البانسيون ديال دجنبر", at="الخبر الأول: البانسيون", until="البانسيون ديال دجنبر تخلصات"),
   dict(k="calendar", at="البانسيون ديال دجنبر تخلصات", until="ولكن هاد العام كاين", box=WIDE, day=1, month=12, sub="الثلاثاء · البوسطا والبنكة"),
   dict(k="text", text="INPS · messaggio n. 3923 · 27/11/2026", at="ولكن هاد العام كاين", until="الحاجة الأولى هي", y=880, size=42),
   dict(k="big", text="14ª", sub="QUATTORDICESIMA · الكواتورديتشيزيما", at="الحاجة الأولى هي", until="شكون اللي كتجيه فدجنبر؟"),
   dict(k="calendar", at="شكون اللي كتجيه فدجنبر؟", until="ولكن بشرط المدخول", box=WIDE, day=1, month=8, sub="64 عام · 1/8 حتى 31/12"),
   dict(k="people", at="ولكن بشرط المدخول", until="واللي ما خداهاش فيوليوز", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="للجميع؟", at=0.5), dict(who=1, text="لا، حسب المدخول", at=2.5, bg="gold")]),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="واللي ما خداهاش فيوليوز", until="وانتبه: هاد الخلاص مؤقت", box=L_BOX),
   dict(k="people", at="واللي ما خداهاش فيوليوز", until="وانتبه: هاد الخلاص مؤقت", box=R_BOX, people=["man", "elder"],
        say=[dict(who=0, text="خبر الواليد", at=1.0)]),
   dict(k="steps", at="وانتبه: هاد الخلاص مؤقت", until="الحاجة الثانية هي الزيادة", box=WIDE, steps=[
     ["خلاص مؤقت", "12/2026"], ["المراقبة", "INPS"], ["إلى ما عندكش الحق", "12 قسط"]], gap=2.0, check_after=99),
   dict(k="big", text="154,94 €", sub="الزيادة · IMPORTO AGGIUNTIVO", at="الحاجة الثانية هي الزيادة", until="إلى كانت البانسيون ديالك فالعام"),
   dict(k="bars", at="إلى كانت البانسيون ديالك فالعام", until="وكاين حتى حد ديال المدخول", box=BAR, bars=[
     ["كاملة", 7954.05, "7.954,05 €", "green"], ["غير الفرق", 8108.99, "8.108,99 €", "gold"]]),
   dict(k="cards", at="وكاين حتى حد ديال المدخول", until="وشكون اللي ما عندوش", box=WIDE, cols=2, cards=[
     ["user", "المدخول ديالك", "11.931,08 €"], ["users", "مع الزوج", "23.862,15 €"]], gap=1.5),
   dict(k="icons", at="وشكون اللي ما عندوش", box=ICO, cols=3, items=[
     ["x", "الأسينيو سوسيالي", "red"], ["x", "الإنفاليديتا", "red"], ["x", "الآبي سوسيال", "red"]], gap=1.4),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · البانسيون ديال 2027", src=S_RIV, items=[
   dict(k="hub", at=0.3, until="نصيحة: إلى عندك الواليد", box=HUBB, center=["mail", "الإشعار"],
        items=[["mail", "الإيميل", "blue"], ["phone", "آيو", "green"], ["id", "SPID / CIE", "gold"], ["file-text", "الورقة", "red"]], gap=1.2),
   dict(k="people", at="نصيحة: إلى عندك الواليد", until="الخبر الثاني: البانسيون", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="أجي نشوفو الورقة", at=0.6, bg="green")]),
   dict(k="chapter", num="02", title="البانسيون 2027", at="الخبر الثاني: البانسيون", until="هادا خبر رسمي"),
   dict(k="big", text="3,2%", sub="من 1 يناير 2027 · رسمي", at="هادا خبر رسمي", until="شحال كتعني بالأورو؟"),
   dict(k="bars", at="شحال كتعني بالأورو؟", until="والحد الأدنى ديال البانسيون", box=BAR, bars=[
     ["1.000 €", 32, "32 €", "green"], ["1.500 €", 48, "48 €", "blue"], ["2.000 €", 64, "64 €", "gold"], ["2.447 €", 78.32, "78 €", "red"]]),
   dict(k="text", text="الزيادة الخامة فالشهر", at="شحال كتعني بالأورو؟", until="والحد الأدنى ديال البانسيون", y=880, size=42),
   dict(k="vs", at="والحد الأدنى ديال البانسيون", until="ولكن هنا كاين واحد", box=WIDE,
        right=dict(title="2026", value="611,85 €", sub="الحد الأدنى", icon="wallet", color="gold"),
        left=dict(title="2027", value="631,43 €", sub="تقريبا", icon="trending-up", color="green"), gap=2.5),
   dict(k="steps", at="ولكن هنا كاين واحد", until="يعني الخلاصة:", box=WIDE, steps=[
     ["حتى 2.447 أورو", "3,2%"], ["من 2.447 حتى 3.059 أورو", "85%"], ["كاملة حتى 5 مرات؟", "?"]], gap=3.5, check_after=99),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="يعني الخلاصة:", until="وإمتى غادي تبان؟", box=L_BOX),
   dict(k="people", at="يعني الخلاصة:", until="وإمتى غادي تبان؟", box=R_BOX, people=["elder"],
        say=[dict(who=0, text="تحت 2.400 أورو؟", at=1.0)]),
   dict(k="calendar", at="وإمتى غادي تبان؟", until="وشي حاجة أخرى:", box=WIDE, day=1, month=1, sub="البانسيون ديال يناير 2027"),
   dict(k="vs", at="وشي حاجة أخرى:", until="وشنو تدير دابا؟", box=WIDE,
        right=dict(title="الخامة", value="LORDO", sub="فيها الزيادة", icon="coin-euro", color="green"),
        left=dict(title="الصافية", value="NETTO", sub="من بعد الضريبة", icon="wallet", color="gold"), gap=2.5),
   dict(k="people", at="وشنو تدير دابا؟", box=FULL, people=["elder", "office"],
        say=[dict(who=0, text="خاصني نطلبها؟", at=0.5), dict(who=1, text="لا، أوتوماتيكية", at=2.5, bg="green")]),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · الخلصة ديال دجنبر", src=S_BUS, items=[
   dict(k="chapter", num="03", title="الخلصة ديال دجنبر", at=0.2, until="إلى كنتي خدام عند شي معلم"),
   dict(k="people", at="إلى كنتي خدام عند شي معلم", until="السبب الأول هو", box=FULL, people=["worker", "woman"],
        say=[dict(who=0, text="علاش الخلصة مختلفة؟", at=0.6)]),
   dict(k="cards", at="السبب الأول هو", until="والخدامة ديال الدولة", box=WIDE, cols=2, cards=[
     ["building-factory", "القطاع الخاص", "CCNL"], ["building-bank", "الدولة", "NoiPA"]], gap=1.5),
   dict(k="calendar", at="والخدامة ديال الدولة", until="والحساب ساهل:", box=WIDE, day=15, month=12, sub="نوي با · المدارس"),
   dict(k="steps", at="والحساب ساهل:", until="مثال: خلصة خامة", box=WIDE, steps=[
     ["الخلصة الخامة", "€"], ["ضرب الشهور", "×"], ["قسم طناش", "/ 12"]], gap=2.0, check_after=99),
   dict(k="big", text="1.200 €", sub="1.600 € × 9 / 12", at="مثال: خلصة خامة", until="السبب الثاني هو"),
   dict(k="hub", at="السبب الثاني هو", until="وهاد العام كاين تغيير", box=HUBB, center=["calculator", "الحساب"],
        items=[["receipt-tax", "الضريبة", "gold"], ["trending-up", "كثر؟", "red"], ["trending-down", "قل؟", "green"], ["briefcase", "المعلم", "blue"]], gap=1.0),
   dict(k="vs", at="وهاد العام كاين تغيير", until="شحال كتربح؟", box=WIDE,
        right=dict(title="من قبل", value="35%", sub="28.000 - 50.000 €", icon="percentage", color="red"),
        left=dict(title="2026", value="33%", sub="قانون", icon="check", color="green"), gap=2.5),
   dict(k="big", text="40 €", sub="2.000 € × 2%", at="شحال كتربح؟", until="واللي تحت تمنية وعشرين ألف أورو فالعام؟"),
   dict(k="people", at="واللي تحت تمنية وعشرين ألف أورو فالعام؟", until="وكاين حتى جوج ديال الضرائب", box=FULL, people=["worker"],
        say=[dict(who=0, text="ما تبدل والو", at=0.8, bg="gold")]),
   dict(k="icons", at="وكاين حتى جوج ديال الضرائب", until="شنو تدير؟", box=ICO, cols=3, items=[
     ["file-text", "التجديد ديال الكونطرا", "blue"], ["clock", "الليل", "gold"], ["calendar", "العيد والنوبات", "green"]], gap=1.5),
   dict(k="doc", at="شنو تدير؟", until="وانتبه لحاجة:", box=DOCB, title="BUSTA PAGA",
        rows=["TREDICESIMA", "IRPEF", "CONGUAGLIO", "NETTO"], focus=2, tag="DICEMBRE", done=[0], warn=[], doc_at=0.3),
   dict(k="map", **MED, route=["Bologna", "Casablanca"], at="وانتبه لحاجة:", box=BIGMAP),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الميزانية 2027", src=S_MAN, items=[
   dict(k="chapter", num="04", title="الميزانية 2027", at=0.2, until="تذكير: الميزانية"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="تذكير: الميزانية", until="شنو وقع؟", box=L_BOX),
   dict(k="people", at="تذكير: الميزانية", until="شنو وقع؟", box=R_BOX, people=["office"],
        say=[dict(who=0, text="باقي مشروع", at=1.0, bg="gold")]),
   dict(k="cards", at="شنو وقع؟", until="شنو كاين فالتعديلات", box=WIDE, cols=3, cards=[
     ["file-text", "20 تعديل", "governo"], ["x", "26 مرفوضين", "opposizione"], ["coin-euro", "4,5 مليار", "respinto"]], gap=2.0),
   dict(k="hub", at="شنو كاين فالتعديلات", until="أولا، الآبي سوسيال.", box=HUBB, center=["building-bank", "الحكومة"],
        items=[["user", "الآبي سوسيال", "green"], ["map-pin", "المنطقة", "blue"], ["building-store", "الشركات", "gold"]], gap=0.8),
   dict(k="people", at="أولا، الآبي سوسيال.", until="هادا مهم لبزاف", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="بديت فـ1996", at=0.6), dict(who=1, text="دابا: مرفوض", at=6.0, bg="red")]),
   dict(k="map", **MED, route=["Casablanca", "Torino", "plane"], at="هادا مهم لبزاف", until="ولكن ردو البال", box=BIGMAP),
   dict(k="map", view="italy", hl=["Lombardia", "Toscana", "Lazio"], labels=False, at="ثانيا، المنطقة", until="ثالثا، الصندوق", box=BIGMAP),
   dict(k="icons", at="ثالثا، الصندوق", until="وشنو باقي غير كلام؟", box=ICO, cols=3, items=[
     ["building-store", "شركة صغيرة", "blue"], ["building-bank", "البنكة", "gold"], ["check", "الضمان", "green"]], gap=1.2),
   dict(k="cards", at="وشنو باقي غير كلام؟", until="والتواريخ؟", box=WIDE, cols=3, cards=[
     ["user", "الكوطا 64", "?"], ["trending-up", "5 مرات", "?"], ["receipt-tax", "الروتاماسيوني", "?"]], gap=1.5),
   dict(k="steps", at="والتواريخ؟", until="نصيحة: إلى شفتي", box=WIDE, steps=[
     ["التعديلات الصغار", "7/12"], ["التصويت", "9/12"], ["الحكومة", "10/12"], ["القاعة", "18/12"], ["قبل", "31/12"]], gap=2.0, check_after=99),
   dict(k="people", at="نصيحة: إلى شفتي", until="ونحن غادي نتبعو", box=FULL, people=["girl", "man"],
        say=[dict(who=0, text="بونوس جديد!", at=0.6, bg="red"), dict(who=1, text="فين القانون؟", at=3.5, bg="gold")]),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الأجندة ديال السيمانة", src=S_AGE, items=[
   dict(k="chapter", num="05", title="الأجندة", at=0.2, until="نبداو بغدا"),
   dict(k="calendar", at="نبداو بغدا", until="الحاجة الأولى: الديكري", box=WIDE, day=7, month=12, sub="الاثنين · غدا"),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="الحاجة الأولى: الديكري", until="ومن تسعة حتى تلطاش", box=BIGMAP),
   dict(k="vs", at="ومن تسعة حتى تلطاش", until="ونعاودوها:", box=WIDE,
        right=dict(title="9 حتى 13/12", value="تكمل", sub="طلب بديتيه", icon="check", color="green"),
        left=dict(title="طلب جديد", value="لا", sub="من بعد 7/12", icon="x", color="red"), gap=2.5),
   dict(k="people", at="ونعاودوها:", until="الحاجة الثانية: الروتاماسيوني", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="نخلص على الكونطرا؟", at=0.5), dict(who=1, text="لا، نصب", at=3.0, bg="red")]),
   dict(k="big", text="7/12", sub="ROTTAMAZIONE-QUATER · آخر نهار", at="الحاجة الثانية: الروتاماسيوني", until="نهار الثلاثاء تمنية دجنبر"),
   dict(k="calendar", at="نهار الثلاثاء تمنية دجنبر", until="نهار الأربعاء تسعة دجنبر", box=WIDE, day=8, month=12, sub="عيد · مسدود"),
   dict(k="vs", at="نهار الأربعاء تسعة دجنبر", until="نهار الثلاثاء خمسطاش", box=WIDE,
        right=dict(title="تحت عشرين ألف", value="والو", sub="ما دير حتى حاجة", icon="check", color="green"),
        left=dict(title="فوق عشرين ألف", value="9/12", sub="ارفض", icon="alert-triangle", color="gold"), gap=4.0),
   dict(k="steps", at="نهار الثلاثاء خمسطاش", until="ونهار واحد وتلاتين دجنبر، جوج", box=WIDE, steps=[
     ["الأدي الجديد", "15/12"], ["الكارطا 500 · الإيمو", "16/12"], ["الأسينيو أونيكو", "16-17/12"], ["الأدي", "23/12"]], gap=4.0, check_after=99),
   dict(k="cards", at="ونهار واحد وتلاتين دجنبر، جوج", until="ومعاه الدار ولا الكونطو", box=WIDE, cols=2, cards=[
     ["heart", "بونس الماماوات", "720 € max"], ["file-text", "الإيزي", "scade 31/12"]], gap=3.0),
   dict(k="map", **MED, pins=["Nador"], at="ومعاه الدار ولا الكونطو", until="وخبر صغير", box=BIGMAP),
   dict(k="hub", at="وخبر صغير", box=HUBB, center=["world", "SIISL"],
        items=[["briefcase", "المعلم", "blue"], ["file-text", "الإعلان", "gold"], ["user", "اللي كيقلب", "green"], ["id", "SPID", "red"]], gap=1.5),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: عائلة فبادوفا", src=S_CASE, items=[
   dict(k="chapter", num="06", title="مثال عملي", at=0.2, until="عبد القادر، كان خدام"),
   dict(k="map", view="north", pins=["Padova"], labels=True, at="عائلة من الخيال", until="عبد القادر، كان خدام", box=BIGMAP),
   dict(k="people", at="عبد القادر، كان خدام", until="مراتو زهرة", box=FULL, people=["elder"],
        say=[dict(who=0, text="عبد القادر · 64", at=0.5)]),
   dict(k="people", at="مراتو زهرة", until="نبداو بعبد القادر", box=FULL, people=["hijab", "worker", "woman"],
        say=[dict(who=0, text="زهرة", at=0.5), dict(who=1, text="يوسف", at=2.5), dict(who=2, text="سلمى", at=7.0)]),
   dict(k="doc", at="نبداو بعبد القادر", until="الأول، التريديتشيزيما.", box=DOCB, title="CEDOLINO PENSIONE",
        rows=CED, focus=None, tag="DICEMBRE 2026", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="الأول، التريديتشيزيما.", until="الثاني، الكواتورديتشيزيما.", box=DOCB, title="CEDOLINO PENSIONE",
        rows=CED, focus=0, tag="04 · 620 €", done=[], warn=[], doc_at=0.2),
   dict(k="doc", at="الثاني، الكواتورديتشيزيما.", until="الثالث، الزيادة.", box=DOCB, title="CEDOLINO PENSIONE",
        rows=CED, focus=1, tag="03 · CREDITO ANNO 2026", done=[0], warn=[], doc_at=0.2),
   dict(k="doc", at="الثالث، الزيادة.", until="هاد الرقم فوق", box=DOCB, title="CEDOLINO PENSIONE",
        rows=CED, focus=2, tag="02 · 620 × 13", done=[0, 1], warn=[], doc_at=0.2),
   dict(k="bars", at="هاد الرقم فوق", until="الرابع، الصافي.", box=BAR, bars=[
     ["الحد", 7954.05, "7.954 €", "green"], ["عبد القادر", 8060, "8.060 €", "blue"], ["الحد الثاني", 8108.99, "8.109 €", "gold"]]),
   dict(k="text", text="8.108,99 − 8.060 = 48,99 €", at="كياخد غير الفرق", until="الرابع، الصافي.", y=880, size=44),
   dict(k="doc", at="الرابع، الصافي.", until="وفيناير؟", box=DOCB, title="CEDOLINO PENSIONE",
        rows=CED, focus=3, tag="01 · NETTO", done=[0, 1, 2], warn=[], doc_at=0.2),
   dict(k="vs", at="وفيناير؟", until="ودابا زهرة.", box=WIDE,
        right=dict(title="دجنبر", value="620 €", sub="خامة", icon="wallet", color="gold"),
        left=dict(title="يناير", value="639,84 €", sub="+3,2%", icon="trending-up", color="green"), gap=2.0),
   dict(k="people", at="ودابا زهرة.", until="ودابا يوسف، الولد.", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="والزيادة؟", at=0.5), dict(who=1, text="الأسينيو: لا", at=3.0, bg="gold")]),
   dict(k="cards", at="ودابا يوسف، الولد.", until="ودابا سلمى.", box=WIDE, cols=3, cards=[
     ["receipt", "التريديتشيزيما", "1.800 €"], ["percentage", "33%", "non cambia"], ["clock", "الليل", "controlla"]], gap=3.0),
   dict(k="calendar", at="ودابا سلمى.", until="والعائلة كاملة؟", box=WIDE, day=31, month=12, sub="البونس ديال الماماوات · 25 يوم"),
   dict(k="map", **MED, pins=["Padova", "Oujda"], at="والعائلة كاملة؟", until="والغلطات اللي", box=BIGMAP),
   dict(k="steps", bad=True, at="والغلطات اللي", box=WIDE, steps=[
     ["الورقة بلا قراية", "x"], ["الكود للتيليفون", "x"], ["فات الأجل", "x"], ["صرف كلشي", "x"]], gap=2.5, check_after=99),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="الخبر الأول من المغرب"),
   dict(k="map", view="maroc", pins=["Rabat"], at="الخبر الأول من المغرب", until="بسبعة وربعين صوت", box=BIGMAP),
   dict(k="bars", at="بسبعة وربعين صوت", until="شنو فيه اللي يقدر", box=BAR, bars=[
     ["مع", 47, "47", "green"], ["ضد", 15, "15", "red"], ["ما صوتوش", 2, "2", "gold"]]),
   dict(k="bars", at="شنو فيه اللي يقدر", until="مثال: دار فطنجة", box=BAR, bars=[
     ["دابا", 40000, "40.000 DH", "gold"], ["المشروع", 60000, "60.000 DH", "green"]]),
   dict(k="map", **MED, pins=["Tanger"], at="مثال: دار فطنجة", until="يعني تمنية وربعين ألف", box=BIGMAP),
   dict(k="big", text="48.000 DH", sub="4.000 DH × 12", at="يعني تمنية وربعين ألف", until="والخصم على كل واحد"),
   dict(k="cards", at="والخصم على كل واحد", until="الخبر الثاني من المغرب", box=WIDE, cols=2, cards=[
     ["users", "العائلة", "da 600 a 700 DH"], ["briefcase", "المقاول الذاتي", "da 80.000 a 100.000 DH"]], gap=2.5),
   dict(k="big", text="80%", sub="الكريدي ديال الدار · prima 70%", at="الخبر الثاني من المغرب", until="مثال: دار بمليون"),
   dict(k="bars", at="مثال: دار بمليون", until="ولكن البنكة هي اللي", box=BAR, bars=[
     ["من جيبك", 200000, "200.000 DH", "gold"], ["البنكة", 800000, "800.000 DH", "blue"]]),
   dict(k="map", view="maroc", pins=["Casablanca"], at="ولكن البنكة هي اللي", until="الخبر الثالث:", box=L_BOX),
   dict(k="people", at="ولكن البنكة هي اللي", until="الخبر الثالث:", box=R_BOX, people=["man", "clerk"],
        say=[dict(who=1, text="الوراق ديال إيطاليا", at=1.0, bg="gold")]),
   dict(k="big", text="116,8 مليار", sub="درهم · آخر أكتوبر", at="الخبر الثالث:", until="والدرهم فالسيمانة"),
   dict(k="vs", at="والدرهم فالسيمانة", until="ونصائح للعطلة", box=WIDE,
        right=dict(title="الأورو", value="=", sub="مستقر", icon="currency-euro", color="green"),
        left=dict(title="الدولار", value="0,8%", sub="الدرهم طلع", icon="coin-euro", color="blue"), gap=2.0),
   dict(k="hub", at="ونصائح للعطلة", until="وما تنساش:", box=HUBB, center=["luggage", "العطلة"],
        items=[["plane", "ديريكت", "blue"], ["cash", "10.000 €", "red"], ["car", "180 يوم", "gold"], ["e-passport", "الباسبور", "green"]], gap=2.5),
   dict(k="map", **MED, route=["Bologna", "Casablanca"], at="وما تنساش:", until="وتذكير: هنا فإيطاليا", box=BIGMAP),
   dict(k="people", at="وتذكير: هنا فإيطاليا", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="البيرمي المغربي؟", at=0.5), dict(who=1, text="عام واحد", at=2.5, bg="gold")]),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول:"),
   dict(k="people", at="السؤال الأول:", until="السؤال الثاني:", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="الواليد ما جاتوش؟", at=0.5), dict(who=1, text="سير للباترونا", at=5.0, bg="green")]),
   dict(k="people", at="السؤال الثاني:", until="السؤال الثالث:", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="والواليدة؟", at=0.5), dict(who=1, text="الأسينيو: لا", at=4.0, bg="gold")]),
   dict(k="vs", at="السؤال الثالث:", until="السؤال الرابع:", box=WIDE,
        right=dict(title="البانسيون", value="2.800 €", sub="خامة", icon="wallet", color="gold"),
        left=dict(title="الزيادة", value="76 €", sub="حسب المشروع", icon="trending-up", color="green"), gap=3.0),
   dict(k="big", text="500 €", sub="1.500 € × 4 / 12", at="السؤال الرابع:", until="السؤال الخامس:"),
   dict(k="people", at="السؤال الخامس:", until="السؤال السادس:", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="ما خلصنيش؟", at=0.5), dict(who=1, text="سول السانديكا", at=4.0, bg="gold")]),
   dict(k="map", **MED, route=["Casablanca", "Bergamo", "plane"], at="السؤال السادس:", until="السؤال السابع:", box=BIGMAP),
   dict(k="people", at="السؤال السابع:", until="السؤال الثامن:", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="الآبي سوسيال؟", at=0.5), dict(who=1, text="تسنى آخر دجنبر", at=4.0, bg="gold")]),
   dict(k="vs", at="السؤال الثامن:", until="السؤال التاسع:", box=WIDE,
        right=dict(title="15.000 €", value="لا", sub="ما ترفضش", icon="check", color="green"),
        left=dict(title="فوق عشرين ألف", value="إيه", sub="قبل 9/12", icon="alert-triangle", color="gold"), gap=3.0),
   dict(k="people", at="السؤال التاسع:", until="السؤال العاشر:", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="والكارطا؟", at=0.5), dict(who=1, text="قبل 16 دجنبر", at=3.0, bg="gold")]),
   dict(k="map", view="maroc", pins=["Agadir"], at="السؤال العاشر:", until="السؤال الحادي عشر:", box=L_BOX),
   dict(k="people", at="السؤال العاشر:", until="السؤال الحادي عشر:", box=R_BOX, people=["man"],
        say=[dict(who=0, text="20% من جيبي", at=2.0)]),
   dict(k="people", at="السؤال الحادي عشر:", until="السؤال الثاني عشر:", box=FULL, people=["girl", "office"],
        say=[dict(who=0, text="الإيزي كيسالي؟", at=0.5), dict(who=1, text="31 دجنبر", at=2.5, bg="gold")]),
   dict(k="people", at="السؤال الثاني عشر:", until="السؤال الثالث عشر:", box=FULL, people=["hijab", "office"],
        say=[dict(who=0, text="خدامة فالديور", at=0.5), dict(who=1, text="البونس: لا", at=2.5, bg="red")]),
   dict(k="hub", at="السؤال الثالث عشر:", box=HUBB, center=["world", "المصادر"],
        items=[["file-text", "الجريدة الرسمية", "gold"], ["building-bank", "الإينبس", "blue"], ["x", "التيك توك", "red"], ["users", "الباترونا", "green"]], gap=1.5),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص", at=0.2, until="الخبر الأول: البانسيون"),
   dict(k="rows", at="الخبر الأول: البانسيون", until="وتلاتة ديال النصائح", y=290, gap=105, size=46, rows=[
     ("البانسيون دجنبر", "14ª · 154,94 €", "الخبر الأول: البانسيون"),
     ("البانسيون 2027", "3,2%", "الخبر الثاني: البانسيونات"),
     ("الخلصة", "33%", "الخبر الثالث: الخلصة"),
     ("الميزانية", "9/12 · 18/12", "الخبر الرابع: الميزانية"),
     ("المغرب", "80%", "الخبر الخامس: الأجندة"),
   ]),
   dict(k="hub", at="وتلاتة ديال النصائح", until="ودابا التواريخ", box=HUBB, center=["check", "النصائح"],
        items=[["file-text", "ورقة البانسيون", "green"], ["receipt", "البوستا باغا", "gold"], ["alert-triangle", "البونوس الكذاب", "red"], ["e-passport", "الوراق", "blue"]], gap=2.5),
   dict(k="steps", at="ودابا التواريخ", until="الثلاثاء خمسطاش دجنبر: الأدي الجديد", box=WIDE, steps=[
     ["الديكري فلوسي", "7/12 · 20:00"], ["الروتاماسيوني", "7/12"], ["الرفض · الميزانية", "9/12"]], gap=2.0, check_after=99),
   dict(k="steps", at="الثلاثاء خمسطاش دجنبر: الأدي الجديد", until="وفالخلصة، حتى من الخدامة", box=WIDE, steps=[
     ["الأدي", "15/12"], ["الكارطا · الإيمو", "16/12"], ["الأسينيو", "16-17/12"], ["القاعة", "18/12"], ["الماماوات · الإيزي", "31/12"]], gap=1.8, check_after=99),
   dict(k="people", at="وفالخلصة، حتى من الخدامة", until="وإلى عندك شي واحد كبير", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="على قد الشهور", at=0.8, bg="green")]),
   dict(k="people", at="وإلى عندك شي واحد كبير", until="إلى كان عندك سؤال", box=FULL, people=["elder", "man"],
        say=[dict(who=1, text="شوف هاد الفيديو", at=0.8, bg="green")]),
   dict(k="cta", at="إلى كان عندك سؤال", until="وسيفي هاد الفيديو", text="كتب سؤالك", sub="فالكومونتير"),
   dict(k="people", at="وسيفي هاد الفيديو", until="ابوني فالقناة، وفعل", box=FULL, people=["worker", "hijab", "girl"],
        say=[dict(who=0, text="سيفيتو", at=1.0), dict(who=2, text="صيفطو لجدي", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، وفعل", until="وفالنشرات الجاية", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="cards", at="وفالنشرات الجاية", until="هادا محتوى إخباري", box=WIDE, cols=3, cards=[
     ["file-text", "الميزانية", "voti"], ["building-bank", "المغرب", "loi de finances"], ["users", "الأسينيو", "INPS 2027"]], gap=2.0),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="هادا محتوى إخباري", box=BIGMAP),
 ]),
]

THUMB = dict(
  title=[("كملتي 64 عام هاد العام؟", (236, 196, 96)), "الكواتورديتشيزيما فدجنبر", "والبانسيون ديال 2027"],
  num="154,94 €", numsub="الزيادة الماكسيموم فدجنبر",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
