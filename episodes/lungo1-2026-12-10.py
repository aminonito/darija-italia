import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-10.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-10-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-10-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_CARTA = "Min. Interno (test italiano, D.M. 4/6/2010) · Assolombarda · Arletti Partners · Studio Cataldi · Money.it · Min. Lavoro 2025"
S_TEST = "Min. Interno brochure test A2 · D.M. 4/6/2010 · Città metropolitana di Bologna · Prefettura (cittadinanza) · Camera A.C. 2124-A"
S_COM = "Min. Lavoro «La comunità marocchina in Italia 2025» · CSER 10/3/2026 · Collettiva 6/2/2026"
S_LAV = "Min. Lavoro XVI Rapporto stranieri MdL 2026 · MySolution 16/7/2026 · Rapporto comunità marocchina 2025 · Collettiva"
S_MAN = "QuiFinanza 7/12 e 9/12/2026 · BusinessOnline 10/12 · Sky TG24 9/12 · Eutekne 5/12 · Min. Lavoro circ. 7185/2026"
S_CASE = "Esempio di fantasia · calcoli nostri · Assolombarda · Money.it · Min. Interno · Studio Cataldi"
S_MAR = "Hespress 9/12 · MAP 7/12 · La Vie Éco · maroc.ma 7/12 · Challenge 7/12 · Hespress/Bladi (BAM) · Min. Lavoro 2025"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
PR = ["TIPO DI PERMESSO", "VALIDO FINO AL", "DATA DI RILASCIO", "ANNOTAZIONI"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · الكارطا ديال المدة الطويلة", src=S_CARTA, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="إلى ما زال ما مشترك", sub="الخميس 10 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["man", "hijab", "worker"],
        say=[dict(who=0, text="عندي 5 سنين فإيطاليا", at=0.8), dict(who=1, text="والكارطا؟", at=5.0)]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["id", "الكارطا", "lungo periodo"], ["school", "امتحان الطاليانية", "test A2"], ["users", "الجالية", "377.554"],
     ["briefcase", "الخدمة", "47%"], ["building-bank", "الميزانية", "manovra 2027"], ["plane", "الديكري فلوسي", "9-13/12"]], gap=2.2),
   dict(k="map", view="north", pins=["Brescia"], labels=True, at="ومن بعد، مثال عملي", until="ومن المغرب، قانون", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Rabat"], at="ومن المغرب، قانون", until="قبل ما نبداو، جوج", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: الكارطا", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "البريفيتورا", "green"], ["scale", "القانون", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الكارطا ديال المدة الطويلة", at="الخبر الأول: الكارطا", until="علاش بدينا بيها؟"),
   dict(k="big", text="61,5%", sub="من المغاربة عندهم الكارطا · Min. Lavoro", at="علاش بدينا بيها؟", until="والباقي، بزاف منهم"),
   dict(k="people", at="والباقي، بزاف منهم", until="شنو هي الكارطا؟", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="أنا قريب ليها؟", at=0.4), dict(who=1, text="نشوفو الشروط", at=2.5, bg="green")]),
   dict(k="vs", at="شنو هي الكارطا؟", until="شنو الشروط؟", box=WIDE,
        right=dict(title="بيرميسو عادي", value="2", sub="سنين · تجديد", icon="clock", color="gold"),
        left=dict(title="الكارطا", value="10", sub="سنين · الوثيقة", icon="id", color="green"), gap=3.0),
   dict(k="hub", at="شنو الشروط؟", until="الشرط الأول: خمس", box=HUBB, center=["id", "الكارطا"],
        items=[["calendar", "5 سنين", "blue"], ["wallet", "الدخل", "green"], ["scale", "الفيدينا", "gold"], ["school", "A2", "red"]], gap=0.6),
   dict(k="big", text="5 سنين", sub="permesso valido", at="الشرط الأول: خمس", until="وردو البال: إلى خرجتي"),
   dict(k="bars", at="وردو البال: إلى خرجتي", until="الشرط الثاني: الدخل", box=BAR, bars=[
     ["متتابعين", 6, "6 شهور", "gold"], ["فالخمس سنين", 10, "10 شهور", "red"]]),
   dict(k="big", text="7.101 €", sub="فالعام · assegno sociale 2026", at="الشرط الثاني: الدخل", until="الشرط الثالث: الفيدينا"),
   dict(k="text", text="assegno sociale: 591,76 €/mese · +50% per familiare", at="وإلى بغيتي تدخل معاك", until="الشرط الثالث: الفيدينا", y=880, size=40),
   dict(k="people", at="الشرط الثالث: الفيدينا", until="والشرط الرابع، اللي", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="الفيدينا ديالي نقية", at=0.4), dict(who=1, text="مزيان", at=2.5, bg="green")]),
   dict(k="big", text="A2", sub="الطاليانية · test di italiano", at="والشرط الرابع، اللي", until="مثال سريع:"),
   dict(k="steps", at="مثال سريع:", until="والفرق فالثمن؟", box=WIDE, steps=[
     ["البيرميسو", "2021"], ["5 سنين", "2026"], ["الكارطا", "OK"]], gap=2.5, check_after=99),
   dict(k="vs", at="والفرق فالثمن؟", box=WIDE,
        right=dict(title="بيرميسو عامين", value="126,46 €", sub="كل مرة", icon="receipt", color="gold"),
        left=dict(title="الكارطا", value="176,46 €", sub="مرة · 10 سنين", icon="id", color="green"), gap=3.0),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · امتحان الطاليانية A2", src=S_TEST, items=[
   dict(k="chapter", num="02", title="امتحان الطاليانية", at=0.2, until="شكون اللي خاصو يدوزو؟"),
   dict(k="people", at="شكون اللي خاصو يدوزو؟", until="كيفاش كتطلبو؟", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="خاصني الامتحان؟", at=0.4), dict(who=1, text="فوق 14 عام · بلا شهادة", at=3.0, bg="gold")]),
   dict(k="steps", at="كيفاش كتطلبو؟", until="ومن بعد؟ البريفيتورا", box=WIDE, steps=[
     ["SPID · CIE", "1"], ["الموقع", "2"], ["البريفيتورا", "3"], ["صيفط", "4"]], gap=2.5, check_after=99),
   dict(k="big", text="60 يوم", sub="convocazione Prefettura", at="ومن بعد؟ البريفيتورا", until="شنو كاين فالامتحان؟"),
   dict(k="icons", at="شنو كاين فالامتحان؟", until="وباش تفهم المستويات", box=ICO, cols=3, items=[
     ["file-text", "تفهم", "blue"], ["mail", "تقرا", "green"], ["clipboard-check", "تكتب", "gold"]], gap=1.5),
   dict(k="steps", at="وباش تفهم المستويات", until="باش تنجح، خاصك", box=WIDE, steps=[
     ["A1", "البداية"], ["A2", "الكارطا"], ["B1", "الجنسية"]], gap=2.5, check_after=99),
   dict(k="big", text="80%", sub="من النقط باش تنجح", at="باش تنجح، خاصك", until="وإلى ما نجحتيش؟"),
   dict(k="people", at="وإلى ما نجحتيش؟", until="شكون معفي من الامتحان؟", box=FULL, people=["hijab", "office"],
        say=[dict(who=0, text="ما نجحتش", at=0.4), dict(who=1, text="عاود الطلب", at=3.0, bg="green")]),
   dict(k="cards", at="شكون معفي من الامتحان؟", until="نصيحة ديالنا: إلى عندك", box=WIDE, cols=3, cards=[
     ["certificate", "شهادة A2", "ente certificatore"], ["school", "السي بي يا", "CPIA"], ["file-certificate", "ديبلوم إيطالي", "scuola italiana"],
     ["user", "تحت 14 عام", "minori"], ["building-hospital", "الصحة", "certificato pubblico"]], gap=4.0),
   dict(k="people", at="نصيحة ديالنا: إلى عندك", until="ودابا معلومة مهمة", box=FULL, people=["man", "girl"],
        say=[dict(who=0, text="فين الشهادة القديمة؟", at=0.4), dict(who=1, text="هاهي!", at=3.0, bg="green")]),
   dict(k="vs", at="ودابا معلومة مهمة", until="وواحد الملاحظة على السفر", box=WIDE,
        right=dict(title="اليوم", value="معفي", sub="B1 · cittadinanza", icon="check", color="green"),
        left=dict(title="المشروع", value="ماشي قانون", sub="A.C. 2124-A", icon="clock", color="gold"), gap=3.5),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="وواحد الملاحظة على السفر", until="وآخر حاجة فهاد الخبر", box=BIGMAP),
   dict(k="warn", text="أكثر من عام برا الاتحاد الأوروبي = خطر على الكارطا", at="إلى خرجتي من الاتحاد", until="وآخر حاجة فهاد الخبر"),
   dict(k="steps", at="وآخر حاجة فهاد الخبر", box=WIDE, steps=[
     ["الكيت", "kit"], ["البوسطا", "Poste"], ["الكيستورا", "impronte"]], gap=2.5, check_after=99),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · الجالية المغربية بالأرقام", src=S_COM, items=[
   dict(k="chapter", num="03", title="الجالية المغربية بالأرقام", at=0.2, until="وزارة الشغل الإيطالية كتنشر"),
   dict(k="doc", at="وزارة الشغل الإيطالية كتنشر", until="الرقم الأول:", box=DOCB, title="RAPPORTO 2025",
        rows=["LA COMUNITÀ MAROCCHINA", "DATI AL 31/12/2024", "MINISTERO DEL LAVORO"], focus=0, tag="2025", done=[], warn=[], doc_at=0.3),
   dict(k="big", text="377.554", sub="مغربي بالبيرميسو · 31/12/2024", at="الرقم الأول:", until="ومن عشرين عام"),
   dict(k="bars", at="ومن عشرين عام", until="وردو البال: هاد الرقم", box=BAR, bars=[
     ["2005", 235012, "235.012", "gold"], ["2024", 377554, "377.554", "green"]]),
   dict(k="people", at="وردو البال: هاد الرقم", until="الرقم الثاني:", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="وأنا خديت الجنسية؟", at=0.4), dict(who=1, text="ما داخلش فالرقم", at=3.0, bg="gold")]),
   dict(k="map", view="north", hl=["Lombardia", "Emilia-Romagna", "Piemonte"], pins=["Milano", "Bologna", "Torino"], labels=False,
        at="الرقم الثاني:", until="الرقم الثالث:", box=L_BOX),
   dict(k="bars", at="لومبارديا فالأول", until="الرقم الثالث:", box=R_BOX, bars=[
     ["لومبارديا", 20.6, "20,6%", "green"], ["إيميليا", 13.3, "13,3%", "gold"], ["البييمونطي", 12.4, "12,4%", "blue"]]),
   dict(k="big", text="82.075", sub="صغار تحت 18 عام · 21,7%", at="الرقم الثالث:", until="وفالمدارس الإيطالية"),
   dict(k="cards", at="وفالمدارس الإيطالية", until="الرقم الرابع:", box=WIDE, cols=3, cards=[
     ["school", "التلاميذ", "115.569"], ["certificate", "الطلبة", "4.414"], ["users", "معدل العمر", "36,9"]], gap=2.5),
   dict(k="big", text="25.776", sub="بيرميسو جديد · 2024", at="الرقم الرابع:", until="وأكثر من النص"),
   dict(k="people", at="وأكثر من النص", until="الرقم الخامس، اللي", box=FULL, people=["hijab", "child", "man"],
        say=[dict(who=2, text="52,5% للعائلة", at=0.6, bg="green")]),
   dict(k="big", text="61,5%", sub="soggiornanti di lungo periodo", at="الرقم الخامس، اللي", until="الرقم السادس:"),
   dict(k="big", text="56.404", sub="مقاولة فردية · الأولين", at="الرقم السادس:", until="الرقم السابع:"),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="الرقم السابع:", until="شنو كتعني هاد الأرقام", box=L_BOX),
   dict(k="cards", at="المغرب هو البلاد التالتة", until="شنو كتعني هاد الأرقام", box=R_BOX, cols=1, cards=[
     ["world", "المغرب التالت", "7% delle rimesse"], ["map-pin", "لومبارديا وإيميليا", "34% verso il Marocco"]], gap=4.0),
   dict(k="hub", at="شنو كتعني هاد الأرقام", until="والثانية: الأرقام", box=HUBB, center=["home", "الدار المغربية"],
        items=[["id", "الكارطا", "blue"], ["file-text", "الإيزي", "gold"], ["users", "الأسينيو", "green"], ["e-passport", "الجنسية", "red"]], gap=2.0),
   dict(k="people", at="والثانية: الأرقام", until="وملاحظة على المصدر", box=FULL, people=["woman", "student"],
        say=[dict(who=0, text="والخدمة؟", at=0.5), dict(who=1, text="الخبر الجاي", at=3.0, bg="gold")]),
   dict(k="text", text="lavoro.gov.it · La comunità marocchina in Italia 2025", at="وملاحظة على المصدر", y=880, size=40),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · المغاربة والخدمة", src=S_LAV, items=[
   dict(k="chapter", num="04", title="المغاربة والخدمة", at=0.2, until="نبداو بالصورة العامة"),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], labels=False, at="نبداو بالصورة العامة", until="فإيطاليا كاينين تقريبا", box=BIGMAP),
   dict(k="big", text="5,6 مليون", sub="أجنبي · 9,4%", at="فإيطاليا كاينين تقريبا", until="والأجانب اللي خدامين"),
   dict(k="big", text="2,5 مليون", sub="خدامين · 10,7%", at="والأجانب اللي خدامين", until="وعند الأجانب اللي من برا"),
   dict(k="vs", at="وعند الأجانب اللي من برا", until="دابا المغاربة.", box=WIDE,
        right=dict(title="الرجال", value="76%", sub="extra UE", person="man", color="blue"),
        left=dict(title="العيالات", value="45,7%", sub="extra UE", person="hijab", color="gold"), gap=2.5),
   dict(k="bars", at="دابا المغاربة.", until="وكاين رقم آخر كيقلق", box=BAR, bars=[
     ["خدامين", 47, "47%", "green"], ["البطالة", 14.9, "14,9%", "red"], ["العيالات خدامات", 21.3, "21,3%", "gold"]]),
   dict(k="big", text="37%", sub="شباب 18-24 · NEET", at="وكاين رقم آخر كيقلق", until="علاش هاد الأرقام مهمة"),
   dict(k="hub", at="علاش هاد الأرقام مهمة", until="شنو تقدر تدير بشكل عملي؟", box=HUBB, center=["briefcase", "الخدمة"],
        items=[["id", "الكارطا", "blue"], ["users", "التجمع العائلي", "green"], ["e-passport", "الجنسية", "gold"], ["pig-money", "البانسيون", "red"]], gap=2.5),
   dict(k="steps", at="شنو تقدر تدير بشكل عملي؟", until="مثال من الخيال", box=WIDE, steps=[
     ["الطاليانية", "1"], ["السونترو", "CPI"], ["الكونطرا", "3"], ["التكوين", "4"]], gap=7.0, check_after=99),
   dict(k="map", view="north", pins=["Torino"], labels=True, at="مثال من الخيال", until="ومن بعد، الخدمة بالكونطرا", box=L_BOX),
   dict(k="people", at="سعاد، عندها خمسة", until="ومن بعد، الخدمة بالكونطرا", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="بغيت نخدم", at=0.6, bg="green")]),
   dict(k="steps", at="ومن بعد، الخدمة بالكونطرا", until="وللعائلات:", box=WIDE, steps=[
     ["الحقوق", "contratto"], ["الدخل", "+"], ["الكارطا", "OK"]], gap=2.0, check_after=99),
   dict(k="people", at="وللعائلات:", until="إلى عجبك هاد الشرح", box=FULL, people=["elder", "student"],
        say=[dict(who=0, text="نعاونك تلقى طريق", at=0.5, bg="green"), dict(who=1, text="واخا", at=3.0)]),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الميزانية والديكري فلوسي", src=S_MAN, items=[
   dict(k="chapter", num="05", title="الميزانية والديكري فلوسي", at=0.2, until="الميزانية ديال ألفين"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="الميزانية ديال ألفين", until="السيمانة اللي فاتت", box=BIGMAP),
   dict(k="bars", at="السيمانة اللي فاتت", until="البارح، الأربعاء", box=BAR, bars=[
     ["ترفضو", 26, "26", "red"], ["على الجنب", 12, "12", "gold"], ["تسحبو", 7, "7", "blue"], ["الحكومة", 20, "20", "green"]]),
   dict(k="calendar", at="البارح، الأربعاء", until="شنو اللي كيهمنا؟", box=WIDE, day=10, month=12, sub="آخر أجل · emendamenti governo"),
   dict(k="big", text="63 + 5", sub="عام وشهور · APE sociale", at="شنو اللي كيهمنا؟", until="الحكومة اقترحات"),
   dict(k="people", at="الحكومة اقترحات", until="ثانيا، كاينين مقترحات", box=FULL, people=["elder", "office"],
        say=[dict(who=0, text="بديت الخدمة ف2001", at=0.5), dict(who=1, text="باقي مقترح", at=4.0, bg="gold")]),
   dict(k="cards", at="ثانيا، كاينين مقترحات", until="والحاجة الأكيدة؟", box=WIDE, cols=3, cards=[
     ["users", "تقاعد العيالات", "Opzione donna"], ["home", "الكوندونو", "condono"], ["building-store", "الشركات الصغيرة", "PMI"]], gap=1.5),
   dict(k="big", text="3,2%", sub="البانسيونات من يناير · GU 24/11", at="والحاجة الأكيدة؟", until="مثال: بانسيون"),
   dict(k="vs", at="مثال: بانسيون", until="والتواريخ؟", box=WIDE,
        right=dict(title="دابا", value="1.000 €", sub="lordi", icon="wallet", color="gold"),
        left=dict(title="يناير", value="1.032 €", sub="تقريبا", icon="trending-up", color="green"), gap=2.5),
   dict(k="steps", at="والتواريخ؟", until="نصيحة: ما تبني", box=WIDE, steps=[
     ["اللجنة", "dicembre"], ["القاعة", "18/12"], ["مجلس الشيوخ", "Senato"], ["آخر أجل", "31/12"]], gap=2.2, check_after=99),
   dict(k="vs", at="نصيحة: ما تبني", until="وإلى شفتي فالفيسبوك", box=WIDE,
        right=dict(title="مقترح", value="تسنى", sub="proposta", icon="clock", color="gold"),
        left=dict(title="قانون", value="خدم بيه", sub="legge", icon="check", color="green"), gap=2.5),
   dict(k="people", at="وإلى شفتي فالفيسبوك", until="دابا الديكري فلوسي", box=FULL, people=["student", "clerk"],
        say=[dict(who=0, text="بونوس جديد؟", at=0.4), dict(who=1, text="تأكد من الإينبس", at=3.0, bg="gold")]),
   dict(k="map", **MED, route=["Casablanca", "Bergamo", "plane"], at="دابا الديكري فلوسي", until="ولكن كاين فرصة ثانية", box=BIGMAP),
   dict(k="calendar", at="ولكن كاين فرصة ثانية", until="وتذكير مهم:", box=WIDE, day=13, month=12, sub="ore 20 · solo completare"),
   dict(k="people", at="وتذكير مهم:", until="والكليك داي", box=FULL, people=["office", "worker"],
        say=[dict(who=0, text="أنا المعلم: SPID + PEC", at=0.4), dict(who=1, text="وأنا كنتسنى", at=3.0)]),
   dict(k="steps", at="والكليك داي", until="والعدد ديال العام الجاي", box=WIDE, steps=[
     ["الفلاحة الموسمية", "12/1"], ["السياحة الموسمية", "9/2"], ["ماشي موسمي", "16/2"], ["المساعدة فالدار", "18/2"]], gap=1.5, check_after=99),
   dict(k="big", text="165.850", sub="quote 2027", at="والعدد ديال العام الجاي", until="وعندنا رسالة واضحة"),
   dict(k="warn", text="الطلب ما كيتشراش · نصب", at="وعندنا رسالة واضحة"),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: عائلة رشيد", src=S_CASE, items=[
   dict(k="chapter", num="06", title="مثال عملي: عائلة رشيد", at=0.2, until="رشيد، عندو اتنين"),
   dict(k="map", view="north", pins=["Brescia"], labels=True, at="رشيد، عندو اتنين", until="المرا ديالو، سميرة", box=L_BOX),
   dict(k="people", at="رشيد، عندو اتنين", until="المرا ديالو، سميرة", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="من 2019 بالبيرميسو", at=3.0)]),
   dict(k="people", at="المرا ديالو، سميرة", until="رشيد كيجدد البيرميسو", box=FULL, people=["worker", "hijab", "child", "girl"]),
   dict(k="people", at="رشيد كيجدد البيرميسو", until="الخطوة الأولى: نقراو", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="نقدر ناخد الكارطا؟", at=1.5), dict(who=1, text="نشوفو", at=4.5, bg="green")]),
   dict(k="doc", at="الخطوة الأولى: نقراو", until="السطر الأول، النوع", box=DOCB, title="PERMESSO DI SOGGIORNO",
        rows=PR, focus=0, tag="04", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="السطر الأول، النوع", until="السطر الثاني، صالح", box=DOCB, title="PERMESSO DI SOGGIORNO",
        rows=PR, focus=0, tag="04 · TIPO", done=[], warn=[], doc_at=0.0),
   dict(k="doc", at="السطر الثاني، صالح", until="السطر الثالث، تاريخ", box=DOCB, title="PERMESSO DI SOGGIORNO",
        rows=PR, focus=1, tag="03 · SCADENZA", done=[0], warn=[], doc_at=0.0),
   dict(k="doc", at="السطر الثالث، تاريخ", until="السطر الرابع، الملاحظات", box=DOCB, title="PERMESSO DI SOGGIORNO",
        rows=PR, focus=2, tag="02 · RILASCIO", done=[0, 1], warn=[], doc_at=0.0),
   dict(k="doc", at="السطر الرابع، الملاحظات", until="الخطوة الثانية: الدخل", box=DOCB, title="PERMESSO DI SOGGIORNO",
        rows=PR, focus=3, tag="01 · NOTE", done=[0, 1, 2], warn=[], doc_at=0.0),
   dict(k="bars", at="الخطوة الثانية: الدخل", until="ومع العائلة، خاصو", box=BAR, bars=[
     ["بوحدو", 7101.12, "7.101 €", "gold"], ["مع 3 ديال الناس", 17752.8, "17.752,80 €", "blue"], ["رشيد", 22000, "22.000 €", "green"]]),
   dict(k="text", text="7.101,12 € × 2,5 = 17.752,80 €", at="الحساب: سبعة آلاف", until="ومع العائلة، خاصو", y=880, size=40),
   dict(k="icons", at="ومع العائلة، خاصو", until="الخطوة الثالثة: الطاليانية", box=ICO, cols=2, items=[
     ["home", "شهادة الدار", "blue"], ["building-bank", "الكوموني", "gold"]], gap=1.5),
   dict(k="cards", at="الخطوة الثالثة: الطاليانية", until="الخطوة الرابعة: التواريخ", box=WIDE, cols=4, cards=[
     ["user", "رشيد", "test A2"], ["certificate", "سميرة", "CPIA"], ["user", "آدم · 12", "esente"], ["user", "إيناس · 9", "esente"]], gap=2.5),
   dict(k="steps", at="الخطوة الرابعة: التواريخ", until="الخطوة الخامسة: الثمن", box=WIDE, steps=[
     ["الطلب", "10/1"], ["60 يوم", "+60"], ["الامتحان", "11/3"]], gap=3.0, check_after=99),
   dict(k="bars", at="الخطوة الخامسة: الثمن", until="يعني الفرق تقريبا", box=BAR, bars=[
     ["الكارطا · جوج", 352.92, "352,92 €", "green"], ["عامين · 10 سنين · جوج", 1264.6, "1.264,60 €", "red"]]),
   dict(k="big", text="≈ 911 €", sub="الفرق فعشر سنين", at="يعني الفرق تقريبا", until="والأخطاء اللي خاصك"),
   dict(k="steps", at="والأخطاء اللي خاصك", box=WIDE, steps=[
     ["الدخول لإيطاليا", "1"], ["الغياب الطويل", "2"], ["بلا شهادة الدار", "3"], ["البيرميسو يموت", "4"]], gap=5.0, check_after=99, bad=True),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="الخبر الأول: قانون المالية"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=True, at="الخبر الأول: قانون المالية", until="بمية وواحد وتسعين", box=BIGMAP),
   dict(k="bars", at="بمية وواحد وتسعين", until="واش فيه شي حاجة", box=BAR, bars=[
     ["مع", 191, "191", "green"], ["ضد", 128, "128", "red"], ["ممتنعين", 8, "8", "gold"]]),
   dict(k="people", at="واش فيه شي حاجة", until="ومن التعديلات", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="وحنا اللي برا؟", at=0.4), dict(who=1, text="ما لقينا حتى إجراء", at=3.0, bg="gold")]),
   dict(k="cards", at="ومن التعديلات", until="الخبر الثاني: برنامج", box=WIDE, cols=2, cards=[
     ["users", "خصم عائلي", "700 DH"], ["phone", "التيليفونات", "10%"]], gap=3.0),
   dict(k="hub", at="الخبر الثاني: برنامج", until="الشرط: المشروع", box=HUBB, center=["school", "الشريف الإدريسي"],
        items=[["building-bank", "200 MDH", "blue"], ["file-certificate", "CNRST", "gold"], ["calendar", "21/12", "red"], ["world", "الكفاءات", "green"]], gap=1.2),
   dict(k="people", at="الشرط: المشروع", until="الخبر الثالث: التحويلات", box=FULL, people=["student", "office"],
        say=[dict(who=0, text="أنا مهندس فميلانو", at=0.5), dict(who=1, text="مع مؤسسة عمومية", at=3.5, bg="green")]),
   dict(k="big", text="116,8", sub="مليار درهم · حتى آخر أكتوبر · +13%", at="الخبر الثالث: التحويلات", until="ومن إيطاليا، المغرب"),
   dict(k="map", **MED, route=["Bologna", "Casablanca"], at="ومن إيطاليا، المغرب", until="الخبر الرابع: الدرهم", box=BIGMAP),
   dict(k="vs", at="الخبر الرابع: الدرهم", until="ولكن هادا هو الثمن", box=WIDE,
        right=dict(title="1.000 €", value="10.960", sub="DH · تقريبا · BAM", icon="currency-euro", color="green"),
        left=dict(title="الدرهم", value="مستقر", sub="26/11 - 2/12", icon="scale", color="blue"), gap=2.5),
   dict(k="vs", at="ولكن هادا هو الثمن", until="وحيت العطلة", box=WIDE,
        right=dict(title="البنك المركزي", value="المرجع", sub="", icon="building-bank", color="blue"),
        left=dict(title="الوكالة", value="المصاريف", sub="قارن · commissioni", icon="cash", color="gold"), gap=2.5),
   dict(k="map", **MED, route=["Torino", "Tanger", "plane"], at="وحيت العطلة", until="إلى عندك فلوس كاش", box=BIGMAP),
   dict(k="icons", at="إلى عندك فلوس كاش", until="ومن الجهة ديال الوراق المغربية", box=ICO, cols=4, items=[
     ["file-text", "الريسيفوتا", "green"], ["cash", "الكاش 10.000 أورو", "gold"], ["car", "180 يوم", "blue"], ["license", "البيرمي عام", "red"]], gap=1.8),
   dict(k="cards", at="ومن الجهة ديال الوراق المغربية", until="وللي عندو الكارطا", box=WIDE, cols=2, cards=[
     ["license", "إي رخصتي", "E-Rokhsati"], ["fingerprint", "الفيش", "fiche anthropométrique"]], gap=2.5),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Casablanca"], labels=True, at="وللي عندو الكارطا", box=BIGMAP),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول:"),
   dict(k="people", at="السؤال الأول:", until="السؤال الثاني:", box=FULL, people=["student", "office"],
        say=[dict(who=0, text="4 سنين ونص", at=0.4), dict(who=1, text="كمل الخمسة", at=3.5, bg="gold")]),
   dict(k="people", at="السؤال الثاني:", until="السؤال الثالث:", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="7 شهور فالمغرب", at=0.4), dict(who=1, text="سول الباترونا", at=3.5, bg="gold")]),
   dict(k="people", at="السؤال الثالث:", until="السؤال الرابع:", box=FULL, people=["hijab", "office"],
        say=[dict(who=0, text="ما نجحتش", at=0.4), dict(who=1, text="عاود الطلب", at=3.0, bg="green")]),
   dict(k="people", at="السؤال الرابع:", until="السؤال الخامس:", box=FULL, people=["worker", "woman"],
        say=[dict(who=0, text="المرا ديالي معايا؟", at=0.4), dict(who=1, text="الدخل + الدار", at=3.0, bg="green")]),
   dict(k="people", at="السؤال الخامس:", until="السؤال السادس:", box=FULL, people=["child", "clerk"],
        say=[dict(who=1, text="تحت 14 · معفي", at=2.0, bg="green")]),
   dict(k="vs", at="السؤال السادس:", until="السؤال السابع:", box=WIDE,
        right=dict(title="الحق", value="دائم", sub="", icon="check", color="green"),
        left=dict(title="الوثيقة", value="10 سنين", sub="تجديد", icon="id", color="gold"), gap=2.0),
   dict(k="people", at="السؤال السابع:", until="السؤال الثامن:", box=FULL, people=["elder", "office"],
        say=[dict(who=0, text="B1 للجنسية؟", at=0.4), dict(who=1, text="اليوم معفي", at=3.0, bg="green")]),
   dict(k="people", at="السؤال الثامن:", until="السؤال التاسع:", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="عندي بارتيتا إيفا", at=0.4), dict(who=1, text="الدخل المصرح", at=3.0, bg="green")]),
   dict(k="big", text="176,46 €", sub="الكارطا · 10 سنين", at="السؤال التاسع:", until="السؤال العاشر:"),
   dict(k="people", at="السؤال العاشر:", until="السؤال الحادي عشر:", box=FULL, people=["elder", "man"],
        say=[dict(who=0, text="الآبي تحلات؟", at=0.4), dict(who=1, text="باقي مقترح", at=3.0, bg="red")]),
   dict(k="warn", text="الطلب ما كيتشراش", at="السؤال الحادي عشر:", until="السؤال الثاني عشر:"),
   dict(k="big", text="3,2%", sub="البانسيون · يناير", at="السؤال الثاني عشر:", until="السؤال التالت عشر:"),
   dict(k="people", at="السؤال التالت عشر:", until="السؤال الرابع عشر:", box=FULL, people=["girl", "office"],
        say=[dict(who=0, text="بغيت نخدم", at=0.4), dict(who=1, text="السونترو بير ليمبييغو", at=3.0, bg="green")]),
   dict(k="vs", at="السؤال الرابع عشر:", until="السؤال الخامس عشر:", box=WIDE,
        right=dict(title="الثمن", value="الصرف", sub="cambio", icon="currency-euro", color="blue"),
        left=dict(title="المصاريف", value="قارن", sub="commissioni", icon="cash", color="gold"), gap=2.0),
   dict(k="people", at="السؤال الخامس عشر:", until="السؤال السادس عشر:", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="بيرميسو العائلة؟", at=0.4), dict(who=1, text="سول الباترونا", at=3.0, bg="gold")]),
   dict(k="people", at="السؤال السادس عشر:", until="وإلى عندك سؤال آخر", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="بالعربية؟", at=0.4), dict(who=1, text="بالطاليانية · بسيطة", at=3.0, bg="gold")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص والتواريخ", at=0.2, until="الخبر الأول: الكارطا"),
   dict(k="rows", at="الخبر الأول: الكارطا", until="والمثال العملي", rows=[
     ("الكارطا", "5 · A2", "الخبر الأول: الكارطا"),
     ("امتحان الطاليانية", "80%", "الخبر الثاني: امتحان"),
     ("الجالية", "377.554", "الخبر الثالث: الجالية"),
     ("الخدمة", "47%", "الخبر الرابع: الخدمة"),
     ("البانسيونات", "3,2%", "الخبر الخامس: الميزانية"),
   ]),
   dict(k="vs", at="والمثال العملي", until="ومن المغرب: قانون", box=WIDE,
        right=dict(title="عائلة رشيد", value="1", sub="امتحان واحد", icon="school", color="blue"),
        left=dict(title="الفرق", value="911 €", sub="فعشر سنين", icon="wallet", color="green"), gap=2.0),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=True, at="ومن المغرب: قانون", until="ونعاودو واحد الفكرة", box=BIGMAP),
   dict(k="hub", at="ونعاودو واحد الفكرة", until="تلاتة ديال النصائح", box=HUBB, center=["key", "الأبواب"],
        items=[["file-text", "الوراق", "blue"], ["briefcase", "الخدمة", "green"], ["school", "اللغة", "gold"], ["id", "الكارطا", "red"]], gap=1.2),
   dict(k="cards", at="تلاتة ديال النصائح", until="والتواريخ ديال الأيام", box=WIDE, cols=3, cards=[
     ["calendar", "5 سنين", "calcola"], ["certificate", "الشهادة", "A2"], ["alert-triangle", "الديكري", "niente soldi"]], gap=2.5),
   dict(k="steps", at="والتواريخ ديال الأيام", until="ستاش وسبعطاش، الأسينيو", box=WIDE, steps=[
     ["الديكري", "13/12"], ["الأدي", "15/12"], ["الكارطا · الإيمو", "16/12"]], gap=1.8, check_after=99),
   dict(k="steps", at="ستاش وسبعطاش، الأسينيو", until="وإلى كنتي قريب", box=WIDE, steps=[
     ["الأسينيو", "16-17/12"], ["الميزانية", "18/12"], ["الباحثين", "21/12"], ["الأدي", "23/12"], ["الماماوات · الإيزي", "31/12"]], gap=1.8, check_after=99),
   dict(k="people", at="وإلى كنتي قريب", until="إلى كان عندك سؤال", box=FULL, people=["worker", "hijab"],
        say=[dict(who=0, text="نبدا من دابا", at=0.6, bg="green")]),
   dict(k="cta", at="إلى كان عندك سؤال", until="وسيفي هاد الفيديو", text="كتب سؤالك", sub="فالكومونتير"),
   dict(k="people", at="وسيفي هاد الفيديو", until="ابوني فالقناة، وفعل", box=FULL, people=["man", "hijab", "elder"],
        say=[dict(who=0, text="سيفيتو", at=1.0), dict(who=2, text="صيفطو ليا", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، وفعل", until="وفالنشرات الجاية", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="cards", at="وفالنشرات الجاية", until="هادا محتوى إخباري", box=WIDE, cols=3, cards=[
     ["building-bank", "الميزانية", "voti"], ["users", "الأسينيو", "INPS 2027"], ["file-text", "المغرب", "Bulletin officiel"]], gap=2.0),
   dict(k="map", **MED, route=["Brescia", "Casablanca"], at="هادا محتوى إخباري", box=BIGMAP),
 ]),
]

THUMB = dict(
  title=[("الكارطا ديال المدة الطويلة", (236, 196, 96)), "امتحان الطاليانية A2", "شكون معفي وشحال كتكلف"],
  num="61,5%", numsub="من المغاربة عندهم الكارطا",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
