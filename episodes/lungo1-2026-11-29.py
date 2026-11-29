import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-11-29.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-11-29-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-11-29-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_RAT = "D.Lgs. 110/2024 art. 13 · D.Lgs. 33/2025 · ItaliaOggi 11/11 · Money.it 31/8 · Trend-online 17/11"
S_SCA = "InformazioneFiscale 27/10 e 2/11 · Edotto 12/11 · Fiscal Focus 20/11 · BusinessOnline 16/11 (L. 199/2025)"
S_LEG = "L. 27/11/2026 n. 218 (GU n. 277) · Il Sole 24 Ore NT+ 25/11 · Diritto e Giustizia 25/11 · certifico.com"
S_INF = "Istat comunicato 17/11/2026 (ottobre definitivo, calendario 30/11) · Teleborsa 17/11 · ARERA · registro 21/11 (TFR)"
S_TRU = "CERT-AgID via QuiFinanza 14/11 · SmartWorld 11/11 · INPS vademecum antitruffe · INPS msg 3801/2026"
S_CASE = "Calcoli nostri su D.Lgs. 110/2024 (84/96/120 rate, rata minima 50 €, decadenza 8 rate)"
S_MAR = "Bank Al-Maghrib cours de référence 26-27/11 · Bladi 28/11 · Yabiladi/MAP 28/11 · Aldar 28/11 · finances.gov.ma · Hespress"
S_QA = "Fonti dei capitoli 01-08"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)

CART_ROWS = ["CONTRIBUENTE", "IMPORTO DOVUTO", "SCADENZA", "RATEIZZAZIONE"]
def cart(at, until, focus, tag):
    return dict(k="doc", at=at, until=until, box=DOCB, title="CARTELLA DI PAGAMENTO", rows=CART_ROWS,
                focus=focus, tag=tag, done=list(range(focus)), warn=[], doc_at=0.4)

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="00 · أخبار السيمانة", src=S_HOME, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="شنو كاين فهاد النشرة؟", sub="الحد 29 نونبر 2026"),
   dict(k="people", at=0.6, until="شنو كاين فهاد النشرة؟", box=FULL, people=["man", "hijab", "elder"],
        say=[dict(who=0, text="عندي كارطيلا، شنو ندير؟", at=0.8), dict(who=2, text="خبار بالأرقام", at=6.0, bg="green")]),
   dict(k="rows", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", y=280, gap=110, size=46, rows=[
     ("الكارطيلات بالأقساط", "96", "عندنا خبر مهم"),
     ("الآجال ديال غدا", "30/11", "عندنا الآجال ديال غدا"),
     ("قانون اللجوء والعائلة", "218", "عندنا قانون جديد"),
     ("الغلا: الرقم الجديد", "5,5%", "عندنا الغلا"),
     ("ميساج مزور", "INPS", "وعندنا ميساج مزور"),
   ]),
   dict(k="map", **MED, route=["Brescia", "Casablanca"], at="ومن بعد، مثال عملي", until="وفالآخر، أسئلة", box=BIGMAP),
   dict(k="icons", at="قبل ما نبداو، جوج", until="الخبر الأول: الكارطيلات", box=ICO, items=[
     ["file-certificate", "جوج مصادر", "green"], ["alert-triangle", "ماشي استشارة", "gold"], ["users", "سول الباترونا", "blue"]], gap=2.5),
   dict(k="chapter", num="01", title="الكارطيلات بالأقساط", at="الخبر الأول: الكارطيلات", until="بزاف ديال الناس عندهم كارطيلا"),
   dict(k="people", at="بزاف ديال الناس عندهم كارطيلا", until="القاعدة الجديدة ماشي مشروع", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="نقدر نخلصها شوية بشوية؟", at=0.8), dict(who=1, text="إيه، بالأقساط كل شهر", at=8.0, bg="green")]),
   dict(k="calendar", at="القاعدة الجديدة ماشي مشروع", until="شنو كيتبدل؟", box=R_BOX, day=1, month=1, sub="2027 · المرحلة الجديدة"),
   dict(k="map", view="italy", hl=["Lazio"], pins=["Roma"], labels=False, at="القاعدة الجديدة ماشي مشروع", until="شنو كيتبدل؟", box=L_BOX),
   dict(k="big", text="120.000 €", sub="تحت هاد الدين: بلا وراق", at="شنو كيتبدل؟", until="فالطلبات ديال ألفين وخمسة"),
   dict(k="bars", at="فالطلبات ديال ألفين وخمسة", until="وإلى بينتي بالوراق", box=BAR, bars=[
     ["2025-2026", 84, "84", "gold"], ["2027-2028", 96, "96", "green"], ["2029", 108, "108", "blue"]]),
   dict(k="text", text="الماكسيموم ديال الأقساط بلا وراق", at="فالطلبات ديال ألفين وخمسة", until="وإلى بينتي بالوراق", y=880, size=42),
   dict(k="big", text="120", sub="قسط مع الوراق ديال الوضعية الصعيبة", at="وإلى بينتي بالوراق", until="حسبناها: إلى عندك دين"),
   dict(k="vs", at="حسبناها: إلى عندك دين", until="وإلى كان الدين فوق مية", box=WIDE,
        right=dict(title="84 قسط", value="71,43 €", sub="فالشهر", icon="calendar", color="gold"),
        left=dict(title="96 قسط", value="62,50 €", sub="فالشهر", icon="calendar", color="green"), gap=6.0),
   dict(k="text", text="دين ديال 6.000 أورو · حساب ديالنا بلا فوائد", at="حسبناها: إلى عندك دين", until="وإلى كان الدين فوق مية", y=880, size=42),
   dict(k="people", at="علاش هاد الخبر كيهم", until="الطلب ديال الأقساط كيتدار", box=FULL, people=["worker", "man", "woman"],
        say=[dict(who=0, text="خدمت بالبارتيتا إيفا", at=1.0), dict(who=2, text="بقات عليا كوتيزاسيون", at=6.0, bg="gold")]),
   dict(k="steps", at="الطلب ديال الأقساط كيتدار", until="ولكن ردو البال لجوج", box=WIDE, steps=[
     ["الموقع بالسبيد", ""], ["المكتب", ""], ["الكاف · الكوميرسياليستا", ""]], gap=2.5, check_after=99),
   dict(k="big", text="50 €", sub="أقل قسط ممكن", at="ولكن ردو البال لجوج", until="الثانية: إلى ما خلصتيش"),
   dict(k="warn", text="8 أقساط ما تخلصوش = كتطيح الخطة", at="الثانية: إلى ما خلصتيش", y=600),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الآجال ديال غدا 30 نونبر", src=S_SCA, items=[
   dict(k="chapter", num="02", title="الآجال ديال غدا", at=0.2, until="الأجل الأول هو الأكونطو"),
   dict(k="calendar", at="الأجل الأول هو الأكونطو", until="شكون معني؟", box=WIDE, day=30, month=11, sub="الاثنين · آخر أجل"),
   dict(k="vs", at="شكون معني؟", until="وهاد الأكونطو ما كيتقسمش", box=WIDE,
        right=dict(title="الخدام · المتقاعد", value="والو", sub="كيتقطع من الخلصة", person="worker", color="green"),
        left=dict(title="البارتيتا إيفا", value="F24", sub="كتخلص بنفسك", person="office", color="gold"), gap=8.0),
   dict(k="doc", at="خاصك تخلص بنفسك بالإيف", until="شحال كتخلص؟", box=DOCB, title="MODELLO F24", rows=["CODICE FISCALE", "SEZIONE ERARIO", "IMPORTO A DEBITO", "SALDO FINALE"],
        focus=2, tag="ACCONTO · 30/11", done=[0, 1], warn=[], doc_at=0.4),
   dict(k="rows", at="شحال كتخلص؟", until="مثال: كريم فميلانو", y=300, gap=120, size=46, rows=[
     ("الحد الأول: بلا أكونطو", "51,65 €", "إلى كانت الضريبة ديالك تحت واحد"),
     ("الحد الثاني: مرة وحدة", "257,52 €", "وإلى كانت تحت ميتين"),
     ("العادي: يونيو · نونبر", "40% · 60%", "وإلى كانت فوق"),
     ("الفورفيتاريو · الإيزا", "50% · 50%", "وبالنسبة للفورفيتاريو"),
   ]),
   dict(k="map", view="north", hl=["Lombardia"], pins=["Milano"], labels=False, at="مثال: كريم فميلانو", until="وإلى نسيتي ولا خلصتي", box=L_BOX),
   dict(k="bars", at="مثال: كريم فميلانو", until="وسميرة فبيرغامو", box=R_BOX, bars=[
     ["يونيو", 720, "720 €", "gold"], ["30/11", 1080, "1.080 €", "green"]]),
   dict(k="people", at="وسميرة فبيرغامو", until="وإلى نسيتي ولا خلصتي", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="خمس مية وخمس مية", at=1.0, bg="green")]),
   dict(k="warn", text="الخطية: 25% من اللي ما تخلصش", at="وإلى نسيتي ولا خلصتي", until="الأجل الثاني هو الروطاماسيون", y=600),
   dict(k="chapter", num="03", title="الروطاماسيون: شكون كيخلص غدا", at="الأجل الثاني هو الروطاماسيون", until="غدا كيسالي الأجل ديال تلاتة"),
   dict(k="steps", at="غدا كيسالي الأجل ديال تلاتة", until="وهنا كاين فرق كبير", box=WIDE, steps=[
     ["الخامسة · القسط 3", "30/11"], ["الرابعة · القسط 14", "30/11"], ["اللي رجعو · القسط 6", "30/11"]], gap=3.0, check_after=99),
   dict(k="vs", at="وهنا كاين فرق كبير", until="القاعدة فيها هي أنها", box=WIDE,
        right=dict(title="الرابعة", value="7/12", sub="5 أيام ديال التسامح", icon="calendar", color="green"),
        left=dict(title="الخامسة", value="30/11", sub="بلا تسامح", icon="alert-triangle", color="red"), gap=12.0),
   dict(k="people", at="القاعدة فيها هي أنها", until="نصيحتنا: خلص غدا", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="إلى فاتني قسط واحد؟", at=0.8), dict(who=1, text="جوج كيطيحوها", at=6.0, bg="gold")]),
   dict(k="icons", at="نصيحتنا: خلص غدا", until="ونفكروك بحاجة ثالثة", box=ICO, items=[
     ["receipt", "الريسيفوطا", "green"], ["calendar", "خلص غدا", "gold"], ["report-money", "الأقساط العادية", "blue"]], gap=3.0),
   dict(k="icons", at="ونفكروك بحاجة ثالثة", box=ICO, items=[
     ["user", "الآبي سوسيال", "blue"], ["shopping-cart", "السايبر مانداي", "gold"]], gap=4.0),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="04 · قانون جديد: اللجوء والتجمع العائلي", src=S_LEG, items=[
   dict(k="chapter", num="04", title="القانون 218: شنو كيبدل؟", at=0.2, until="القانون رقم ميتين"),
   dict(k="calendar", at="القانون رقم ميتين", until="علاش جا هاد القانون؟", box=R_BOX, day=28, month=11, sub="بدا يتطبق"),
   dict(k="map", view="italy", hl=["Lazio"], pins=["Roma"], labels=False, at="القانون رقم ميتين", until="علاش جا هاد القانون؟", box=L_BOX),
   dict(k="steps", at="علاش جا هاد القانون؟", until="شنو فيه بالنسبة للجوء؟", box=WIDE, steps=[
     ["المرسوم", "9/2026"], ["مجلس النواب", "12/11"], ["مجلس الشيوخ", "24/11"], ["الجريدة الرسمية", "27/11"]], gap=3.5),
   dict(k="people", at="شنو فيه بالنسبة للجوء؟", until="هاد النظام كان غادي يسالي", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="فين نطلب اللجوء؟", at=1.0), dict(who=1, text="فالكويستورا", at=8.0, bg="green")]),
   dict(k="calendar", at="هاد النظام كان غادي يسالي", until="يعني إلى كان شي واحد من عائلتك", box=WIDE, day=30, month=4, sub="2027 · تمديد"),
   dict(k="warn", text="طلب اللجوء ما كيتخلصش لشي سمسار", at="يعني إلى كان شي واحد من عائلتك", until="شنو فيه بالنسبة للتجمع", y=600),
   dict(k="chapter", num="05", title="التجمع العائلي: الجوج سنين باقيين", at="شنو فيه بالنسبة للتجمع", until="القاعدة ديال جوج سنين باقية"),
   dict(k="big", text="2", sub="سنين ديال الإقامة القانونية: باقيين", at="القاعدة ديال جوج سنين باقية", until="اللي تبدل هو أن الاستثناء"),
   dict(k="vs", at="اللي تبدل هو أن الاستثناء", until="والولاد القاصرين؟", box=WIDE,
        right=dict(title="أغلب الخدامة", value="2 سنين", sub="ما تبدل والو", person="worker", color="gold"),
        left=dict(title="بعض المؤهلين", value="استثناء", sub="بحال الباحثين", person="office", color="green"), gap=6.0),
   dict(k="people", at="والولاد القاصرين؟", until="مثال: يوسف فبولونيا", box=FULL, people=["woman", "child", "girl"],
        say=[dict(who=0, text="والولاد الصغار؟", at=0.8), dict(who=1, text="ما تبدل والو", at=5.0, bg="green")]),
   dict(k="map", **MED, route=["Khouribga", "Bologna", "plane"], pins=["Khouribga", "Bologna"], at="مثال: يوسف فبولونيا", until="واش القانون الجديد كيبدل", box=BIGMAP),
   dict(k="big", text="03/2027", sub="يقدر يطلب", at="واش القانون الجديد كيبدل", until="وفي نفس الوقت، خاصو", box=R_BOX),
   dict(k="people", at="واش القانون الجديد كيبدل", until="وفي نفس الوقت، خاصو", box=L_BOX, people=["worker"],
        say=[dict(who=0, text="من مارس وزيد جوج سنين", at=2.0)]),
   dict(k="icons", at="وفي نفس الوقت، خاصو", until="شرحنا هادشي كامل", box=ICO, items=[
     ["cash", "الدخل", "green"], ["home", "الدار", "blue"], ["certificate", "الأبوستيل · الترجمة", "gold"]], gap=2.5),
   dict(k="big", text="90", sub="يوم قبل ما يسالي البيرميسو", at="وحاجة أخرى: هاد القانون", until="وإلى كنتي كتتسنا الجوج"),
   dict(k="steps", at="وإلى كنتي كتتسنا الجوج", until="والنصيحة ديالنا: ما تتيقش", box=WIDE, steps=[
     ["الوراق من المغرب", ""], ["الترجمة والأبوستيل", ""], ["الدار والكوموني", ""]], gap=2.5, check_after=99),
   dict(k="people", at="والنصيحة ديالنا: ما تتيقش", box=FULL, people=["clerk", "hijab"],
        say=[dict(who=0, text="شوف المصدر الرسمي", at=1.0, bg="green"), dict(who=1, text="واللي طلب الفلوس؟ نصب", at=8.0, bg="red")]),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="06 · الغلا: 5,5% والرقم الجديد غدا", src=S_INF, items=[
   dict(k="chapter", num="06", title="الغلا والرقم الجديد", at=0.2, until="الأثمنة فإيطاليا طلعات"),
   dict(k="bars", at="الأثمنة فإيطاليا طلعات", until="وشنو اللي طلع أكثر؟", box=BAR, bars=[
     ["شتنبر", 4.2, "4,2%", "gold"], ["أكتوبر", 5.5, "5,5%", "red"]]),
   dict(k="big", text="31,9%", sub="الطاقة على عام", at="وشنو اللي طلع أكثر؟", until="والقفة ديال الماكلة"),
   dict(k="vs", at="والقفة ديال الماكلة", until="الجديد هو أن غدا", box=WIDE,
        right=dict(title="القفة فشتنبر", value="1,5%", sub="على عام", icon="shopping-cart", color="gold"),
        left=dict(title="القفة فأكتوبر", value="2,3%", sub="على عام", icon="shopping-cart", color="red"), gap=5.0),
   dict(k="calendar", at="الجديد هو أن غدا", until="شنو كيعني هادشي فالجيب", box=R_BOX, day=30, month=11, sub="الإيستات · نونبر"),
   dict(k="people", at="الجديد هو أن غدا", until="شنو كيعني هادشي فالجيب", box=L_BOX, people=["woman"],
        say=[dict(who=0, text="واش غادي ينقص؟", at=2.0)]),
   dict(k="rows", at="شنو كيعني هادشي فالجيب", until="هادو حسابات ديالنا باش", y=300, gap=130, size=48, rows=[
     ("المصاريف ديال الشهر", "527,50 €", "إلى كنتي كتصرف"),
     ("القفة", "409,20 €", "وإلى كانت القفة"),
     ("فاتورة الطاقة", "131,90 €", "وإلى كانت فاتورة"),
   ]),
   dict(k="text", text="قبل عام: 500 · 400 · 100 أورو · حسابات ديالنا", at="هادو حسابات ديالنا باش", until="شنو تقدر تدير؟", y=600, size=46),
   dict(k="icons", at="شنو تقدر تدير؟", until="ثانيا، من واحد دجنبر", box=ICO, items=[
     ["bolt", "البونوس ديال الضو", "gold"], ["flame", "والغاز", "blue"], ["file-text", "الإيزي فيناير", "green"]], gap=3.0),
   dict(k="steps", at="ثانيا، من واحد دجنبر", until="ورابعا، إلى كنتي خدام", box=WIDE, steps=[
     ["تبديل الضو فنهار", "1/12"], ["شوف الغرامة", ""], ["قارن الأثمنة", ""]], gap=4.0, check_after=99),
   dict(k="people", at="ورابعا، إلى كنتي خدام", until="وحاجة أخرى كيقيسها الغلا", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="والخلصة غادي تزيد؟", at=1.0), dict(who=1, text="سول السانديكا", at=6.0, bg="green")]),
   dict(k="vs", at="وحاجة أخرى كيقيسها الغلا", until="وحتى الكرا: بزاف", box=WIDE,
        right=dict(title="ثابت", value="1,5%", sub="كل عام", icon="pig-money", color="blue"),
        left=dict(title="زايد", value="75%", sub="من الغلا", icon="trending-up", color="gold"), gap=7.0),
   dict(k="text", text="الزيادة ديال التي إف إر · وعليها ضريبة خاصة", at="وحاجة أخرى كيقيسها الغلا", until="وحتى الكرا: بزاف", y=880, size=42),
   dict(k="doc", at="وحتى الكرا: بزاف", until="والبانسيون؟ شرحنا", box=DOCB, title="CONTRATTO DI LOCAZIONE", rows=["CANONE", "DURATA", "AGGIORNAMENTO ISTAT", "DEPOSITO"],
        focus=2, tag="الزيادة على حساب الغلا", done=[0, 1], warn=[], doc_at=0.4),
   dict(k="people", at="والبانسيون؟ شرحنا", until="إذن الغلا ماشي غير", box=FULL, people=["elder", "girl"],
        say=[dict(who=0, text="البانسيون زادت علاش؟", at=1.0), dict(who=1, text="بسباب الغلا", at=6.0, bg="green")]),
   dict(k="map", **MED, at="إذن الغلا ماشي غير", box=BIGMAP),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="07 · ميساج مزور باسم الإينبس", src=S_TRU, items=[
   dict(k="chapter", num="07", title="ميساج مزور باسم الإينبس", at=0.2, until="كاين ميساجات كتوصل"),
   dict(k="people", at="كاين ميساجات كتوصل", until="ملي كتكليكي على الرابط", box=FULL, people=["elder", "woman"],
        say=[dict(who=0, text="حدث التطبيق؟", at=1.0), dict(who=1, text="ردي البال!", at=6.0, bg="red")]),
   dict(k="steps", at="ملي كتكليكي على الرابط", until="الوكالة الرسمية ديال الأمن", box=WIDE, steps=[
     ["الميساج والرابط", ""], ["موقع مزور", ""], ["تطبيق من برا", ""]], gap=4.0, bad=True),
   dict(k="map", view="italy", hl=["Lazio"], pins=["Roma"], labels=False, at="الوكالة الرسمية ديال الأمن", until="شنو خاصك تعرف؟", box=L_BOX),
   dict(k="icons", at="الوكالة الرسمية ديال الأمن", until="شنو خاصك تعرف؟", box=R_BOX, items=[
     ["alert-triangle", "تكشف", "gold"], ["x", "طلبو يتسد", "red"]], gap=4.0),
   dict(k="icons", at="شنو خاصك تعرف؟", until="وإلى ديجا عطيتي المعلومات", box=ICO, cols=4, items=[
     ["x", "ما تكليكيش", "red"], ["phone", "المتجر الرسمي", "green"], ["key", "السبيد ديالك ليك", "gold"], ["credit-card", "الإيبان ليك", "blue"]], gap=3.0),
   dict(k="steps", at="وإلى ديجا عطيتي المعلومات", until="وعلاش هادشي مهم", box=WIDE, steps=[
     ["عيط للبنك", ""], ["بدل الموديباس", ""], ["البوليس ديال الأنترنيت", ""]], gap=3.0, check_after=99),
   dict(k="calendar", at="وعلاش هادشي مهم", until="وكاين حتى نوع آخر", box=WIDE, day=1, month=12, sub="البانسيون والتريديشيما"),
   dict(k="people", at="وكاين حتى نوع آخر", until="وتذكير: من يناير", box=FULL, people=["man", "worker"],
        say=[dict(who=0, text="الكولي محبوس؟ خلص شي أورو", at=1.0, bg="red"), dict(who=1, text="نصب فالغالب", at=6.0, bg="green")]),
   dict(k="vs", at="وتذكير: من يناير", until="الفرق بسيط", box=WIDE,
        right=dict(title="الرسمي", value="SEND", sub="آي أو · البيك", icon="mail", color="green"),
        left=dict(title="المزور", value="SMS", sub="رابط + تطبيق", icon="alert-triangle", color="red"), gap=8.0),
   dict(k="warn", text="الرسمي: كتدخل بوحدك بالسبيد، ماشي من رابط", at="الفرق بسيط", until="وإلى ديجا حملتي", y=600),
   dict(k="steps", at="وإلى ديجا حملتي", until="كلما تحركتي بالزربة", box=WIDE, steps=[
     ["طفي الأنترنيت", ""], ["مسح التطبيق", ""], ["بدل الموديباس", ""], ["شوف الحساب", ""]], gap=3.5, check_after=99),
   dict(k="map", view="north", hl=["Piemonte"], pins=["Torino"], labels=False, at="مثال: الحاجة فاطنة فطورينو", until="هادي هي الطريقة الصحيحة", box=L_BOX),
   dict(k="people", at="مثال: الحاجة فاطنة فطورينو", until="والنصيحة ديالنا: ورّي", box=R_BOX, people=["elder", "girl"],
        say=[dict(who=0, text="نحدث التطبيق؟", at=1.0), dict(who=1, text="لا، كتجي بوحدها", at=8.0, bg="green")]),
   dict(k="icons", at="والنصيحة ديالنا: ورّي", until="وحتى الإيميلات", box=ICO, items=[
     ["users", "ورّيه للواليدين", "green"], ["user", "سول قبل", "blue"]], gap=3.0),
   dict(k="warn", text="الإيميل ديال الرمبورسو؟ دخل بوحدك للموقع", at="وحتى الإيميلات", y=600),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="08 · مثال عملي: الكارطيلا خطوة بخطوة", src=S_CASE, items=[
   dict(k="chapter", num="08", title="مثال عملي: الكارطيلا", at=0.2, until="خذينا عائلة من خيالنا"),
   dict(k="map", view="north", hl=["Lombardia"], pins=["Brescia"], labels=False, at="خذينا عائلة من خيالنا", until="دابا كيسول: واش نطلب", box=L_BOX),
   dict(k="people", at="خذينا عائلة من خيالنا", until="دابا كيسول: واش نطلب", box=R_BOX, people=["man", "hijab"],
        say=[dict(who=0, text="بقات عليا كارطيلات", at=6.0, bg="gold")]),
   dict(k="vs", at="دابا كيسول: واش نطلب", until="الخطوة الأولى: شوف", box=WIDE,
        right=dict(title="دابا", value="2026", sub="84 قسط", icon="calendar", color="gold"),
        left=dict(title="يناير", value="2027", sub="96 قسط", icon="calendar", color="green"), gap=3.0),
   cart("الخطوة الأولى: شوف", "الخطوة الثانية: احسب", 1, "03 · شحال عليك بالضبط"),
   cart("الخطوة الثانية: احسب", "الخطوة الثالثة: قارن", 2, "02 · شحال تقدر كل شهر"),
   cart("الخطوة الثالثة: قارن", "إلى طلب دابا، فهاد العام", 3, "01 · شحال من قسط"),
   dict(k="bars", at="إلى طلب دابا، فهاد العام", until="هاد الحسابات ديالنا بلا الفوائد", box=BAR, bars=[
     ["84 قسط", 107.14, "107,14 €", "red"], ["القدرة", 100, "100 €", "blue"], ["96 قسط", 93.75, "93,75 €", "green"]]),
   dict(k="text", text="حساب ديالنا بلا فوائد · الرقم الحقيقي فالموقع", at="هاد الحسابات ديالنا بلا الفوائد", until="الخطوة الرابعة: إلى كانت", y=600, size=46),
   dict(k="big", text="120", sub="قسط مع الوراق بحال الإيزي", at="الخطوة الرابعة: إلى كانت", until="الخطوة الخامسة: ملي"),
   dict(k="warn", text="8 أقساط ما تخلصوش = كتطيح الخطة", at="الخطوة الخامسة: ملي", until="ومثال آخر: نادية", y=600),
   dict(k="people", at="ومثال آخر: نادية", until="ربعة آلاف على خمسين", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="ستة وتسعين قسط؟", at=1.0), dict(who=1, text="لا، القسط خمسين أورو على الأقل", at=7.0, bg="gold")]),
   dict(k="rows", at="ربعة آلاف على خمسين", until="ورجعنا لرشيد", y=300, gap=130, size=48, rows=[
     ("الدين: ربعة آلاف أورو", "80", "ربعة آلاف على خمسين"),
     ("الدين: تلاتة آلاف أورو", "60", "وإلى كانت الكارطيلا تلاتة"),
     ("الدين: تسعة آلاف أورو", "96", "يعني الأقساط الطويلة"),
   ]),
   dict(k="steps", at="ورجعنا لرشيد", until="شنو الأخطاء اللي خاصك", box=WIDE, steps=[
     ["طبع اللائحة", ""], ["الكاف", ""], ["تذكير كل شهر", "10"]], gap=4.0, check_after=99),
   dict(k="steps", at="شنو الأخطاء اللي خاصك", until="الخطأ الرابع: تنسى", box=WIDE, steps=[
     ["الكارطيلا فالجيب", ""], ["قسط فوق القدرة", ""], ["اللي كيسد بالنص", ""]], gap=5.0, bad=True),
   dict(k="steps", at="الخطأ الرابع: تنسى", until="والنصيحة: قبل ما تختار", box=WIDE, steps=[
     ["العنوان والبيك", ""], ["المصاريف الأخرى", ""]], gap=4.0, bad=True),
   dict(k="people", at="والنصيحة: قبل ما تختار", box=FULL, people=["office", "man"],
        say=[dict(who=0, text="كل حالة وحدها", at=1.0, bg="green")]),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="09 · من المغرب: الدرهم، ميلانو والميزانية", src=S_MAR, items=[
   dict(k="chapter", num="09", title="من المغرب", at=0.2, until="حسب الأرقام الرسمية ديال بنك المغرب"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=False, at="حسب الأرقام الرسمية ديال بنك المغرب", until="لأول مرة من مدة", box=BIGMAP),
   dict(k="vs", at="لأول مرة من مدة", until="شنو كيعني هادشي للي كيصيفط", box=WIDE,
        right=dict(title="1 أورو", value="10,99", sub="درهم · 27/11", icon="currency-euro", color="green"),
        left=dict(title="1 دولار", value="10,03", sub="درهم · 27/11", icon="cash", color="gold"), gap=4.0),
   dict(k="bars", at="شنو كيعني هادشي للي كيصيفط", until="ولكن ردو البال: هادا هو السعر", box=BAR, bars=[
     ["500 €", 5497, "5.497 DH", "gold"], ["1.000 €", 10995, "10.995 DH", "green"]]),
   dict(k="warn", text="البنك والوكالة: سعر آخر + العمولة", at="ولكن ردو البال: هادا هو السعر", until="والتحويلات ديال المغاربة", y=600),
   dict(k="big", text="103", sub="مليار درهم فآخر شتنبر", at="والتحويلات ديال المغاربة", until="وإلى كنتي كتصيفط الفلوس باش"),
   dict(k="icons", at="وإلى كنتي كتصيفط الفلوس باش", until="الخبر الثاني: لقاء فميلانو", box=ICO, items=[
     ["receipt", "وصل التحويل من إيطاليا", "green"], ["building-bank", "وصل البنك فالمغرب", "blue"]], gap=3.0),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], pins=["Milano"], at="الخبر الثاني: لقاء فميلانو", until="الموضوع كان على الوسائل", box=BIGMAP),
   dict(k="people", at="الموضوع كان على الوسائل", until="ردو البال: هادا لقاء", box=FULL, people=["office", "man", "woman"],
        say=[dict(who=0, text="من التوفير للاستثمار", at=1.0, bg="green")]),
   dict(k="warn", text="لقاء، ماشي إعانة جديدة · ما كاينش ربح مضمون", at="ردو البال: هادا لقاء", until="الخبر الثالث: الميزانية", y=600),
   dict(k="steps", at="الخبر الثالث: الميزانية", until="وتذكير للعطلة", box=WIDE, steps=[
     ["مجلس النواب", "14/11"], ["مجلس المستشارين", "دابا"], ["قبل آخر العام", "31/12"]], gap=3.5, check_after=99),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="وتذكير للعطلة", until="والطوموبيل بالماتريكولا", box=BIGMAP),
   dict(k="icons", at="والطوموبيل بالماتريكولا", box=ICO, cols=4, items=[
     ["plane", "طيارة مباشرة", "blue"], ["car", "180 يوم", "gold"], ["license", "البيرمي أونلاين", "green"], ["home", "الضيف · 48 ساعة", "blue"]], gap=3.0),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="10 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="10", title="سؤال وجواب", at=0.2, until="السؤال الأول، من أمينة"),
   dict(k="people", at="السؤال الأول، من أمينة", until="السؤال الثاني، من مصطفى", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="ما قدرتش نخلص غدا", at=0.8), dict(who=1, text="عندك حتى 7 دجنبر", at=7.0, bg="green")]),
   dict(k="people", at="السؤال الثاني، من مصطفى", until="السؤال الثالث، من حمزة", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="نخلص الأكونطو؟", at=0.8), dict(who=1, text="المعلم كيقطعو", at=5.0, bg="green")]),
   dict(k="map", **MED, route=["Bergamo", "Casablanca", "plane"], at="السؤال الثالث، من حمزة", until="القانون الجديد زاد الاستثناء", box=BIGMAP),
   dict(k="people", at="القانون الجديد زاد الاستثناء", until="السؤال الرابع، من الحاجة", box=FULL, people=["man", "clerk"],
        say=[dict(who=1, text="صبر حتى تكمل جوج سنين", at=1.0, bg="gold")]),
   dict(k="people", at="السؤال الرابع، من الحاجة", until="السؤال الخامس، من يونس", box=FULL, people=["elder", "girl"],
        say=[dict(who=0, text="ميساج فيه رابط", at=0.8), dict(who=1, text="ما تكليكيش", at=6.0, bg="red")]),
   dict(k="people", at="السؤال الخامس، من يونس", until="السؤال السادس، من سعيد", box=FULL, people=["student", "office"],
        say=[dict(who=0, text="تلاتة آلاف أورو: شحال من قسط؟", at=0.8), dict(who=1, text="ستين ماكسيموم", at=6.0, bg="green")]),
   dict(k="people", at="السؤال السادس، من سعيد", until="السؤال السابع، من نوال", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="نتسنا يناير؟", at=0.8), dict(who=1, text="سول الكاف قبل", at=6.0, bg="gold")]),
   dict(k="people", at="السؤال السابع، من نوال", until="السؤال التامن، من كريم", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="نصيفط دابا؟", at=0.8), dict(who=1, text="قارني شحال كيوصل", at=6.0, bg="green")]),
   dict(k="people", at="السؤال التامن، من كريم", until="السؤال التاسع، من سلمى", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="قانون الجنسية تصوت؟", at=0.8), dict(who=1, text="لا، مازال", at=5.0, bg="gold")]),
   dict(k="people", at="السؤال التاسع، من سلمى", until="السؤال العاشر، من الحاج", box=FULL, people=["girl", "woman"],
        say=[dict(who=0, text="الغلا غادي ينقص؟", at=0.8), dict(who=1, text="غدا نعرفو", at=5.0, bg="green")]),
   dict(k="people", at="السؤال العاشر، من الحاج", until="السؤال الحداش، من هند", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="نطلب الزيادة؟", at=0.8), dict(who=1, text="كتجي بوحدها", at=6.0, bg="green")]),
   dict(k="people", at="السؤال الحداش، من هند", until="وإلى عندك سؤال آخر", box=FULL, people=["hijab", "woman"],
        say=[dict(who=0, text="التخفيضات حقيقية؟", at=0.8), dict(who=1, text="شوفي 30 يوم اللي فاتو", at=6.0, bg="gold")]),
   dict(k="icons", at="وإلى عندك سؤال آخر", box=ICO, items=[["mail", "كتب فالكومونتير", "green"]], gap=1.0),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="11 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="11", title="الملخص والتواريخ", at=0.2, until="واحد: الكارطيلات ديال الضرائب"),
   dict(k="rows", at="واحد: الكارطيلات ديال الضرائب", until="ودابا التواريخ ديال الأيام", y=250, gap=105, size=44, rows=[
     ("الكارطيلات من يناير", "96", "واحد: الكارطيلات"),
     ("الأكونطو · الروطاماسيون", "30/11", "جوج: غدا"),
     ("القانون 218", "28/11", "تلاتة: القانون"),
     ("الغلا فأكتوبر", "5,5%", "ربعة: الغلا"),
     ("الميساج المزور", "INPS", "خمسة: الميساج"),
     ("الأورو بالدرهم", "10,99", "ستة: من المغرب"),
   ]),
   dict(k="steps", at="ودابا التواريخ ديال الأيام", until="الثلاثاء واحد دجنبر: البانسيون", box=WIDE, steps=[
     ["الأكونطو · الروطاماسيون · الغلا", "30/11"]], gap=2.0, check_after=99),
   dict(k="steps", at="الثلاثاء واحد دجنبر: البانسيون", until="ستاش دجنبر: الإيمو", box=WIDE, steps=[
     ["البانسيون · الضو", "1/12"], ["الإضراب", "3-4/12"], ["الرابعة · الديكري فلوسي", "7/12"]], gap=4.0, check_after=99),
   dict(k="steps", at="ستاش دجنبر: الإيمو", until="وحاجة عملية: كتب", box=WIDE, steps=[
     ["الإيمو · الكارطا", "16/12"], ["الأسينيو", "16-17/12"], ["الإيزي · الماماوات", "31/12"], ["الأقساط الجداد", "1/1"]], gap=3.5, check_after=99),
   dict(k="people", at="وحاجة عملية: كتب", until="وإلى فاتك شي فيديو", box=FULL, people=["elder", "girl"],
        say=[dict(who=1, text="نعاونك فالميساجات", at=3.0, bg="green")]),
   dict(k="icons", at="وإلى فاتك شي فيديو", until="وكل نهار كاين", box=ICO, cols=4, items=[
     ["license", "تبديل البيرمي", "blue"], ["id", "البيرميسو", "gold"], ["heart", "الجنسية", "green"], ["plane", "الفيزا", "blue"]], gap=2.0),
   dict(k="steps", at="وكل نهار كاين", until="ونعاودو نقولو", box=WIDE, steps=[
     ["فيديو قصير", "13:00"], ["النشرة الطويلة", "16:30"], ["فيديو قصير", "19:00"], ["الشرح الكامل", "20:30"]], gap=2.0, check_after=99),
   dict(k="people", at="ونعاودو نقولو", until="وإلى عندك الواليدين كبار", box=FULL, people=["clerk", "woman"],
        say=[dict(who=0, text="سول الباترونا ولا الكاف", at=1.0, bg="green")]),
   dict(k="people", at="وإلى عندك الواليدين كبار", until="وحاجة أخيرة: سيفي", box=FULL, people=["elder", "man"],
        say=[dict(who=1, text="ما تبقاش بوحدك", at=4.0, bg="green")]),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="وحاجة أخيرة: سيفي", until="وإلى عجبك هاد الفيديو", box=BIGMAP),
   dict(k="cta", at="وإلى عجبك هاد الفيديو", until="وإلى عندك شي صاحب", text="ابوني فالقناة", sub="وفعل الجرس"),
   dict(k="people", at="وإلى عندك شي صاحب", box=FULL, people=["worker", "elder", "hijab"],
        say=[dict(who=1, text="شنو فادك أكثر؟", at=4.0), dict(who=2, text="صيفطو لشي واحد", at=9.0, bg="green")]),
 ]),
]

THUMB = dict(
  title=[("الكارطيلات ديال الضرائب", (236, 196, 96)), "من يناير حتى 96 قسط", "وآجال غدا 30 نونبر"],
  num="96", numsub="قسط من يناير",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
