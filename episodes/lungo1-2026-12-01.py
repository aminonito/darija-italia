import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-01.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-01-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-01-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_AU = "Sky TG24 26/11 · InformazioneFiscale 26/11 · QuiFinanza 24/11 · Enac Informa 19/11 (calcoli nostri su +3,2%)"
S_AU2 = "Sky TG24 26/11 · InformazioneFiscale 26/11 · QuiFinanza 24/11 · registro 16-17/11 (ISEE, DSU)"
S_PAC = "DL 193/2026 · cafinforma 13/11 · letterasenzabusta 7/11 · ItaliaOggi 23/10 · intnews 4/11 · Open 23/10"
S_LUCE = "ARERA del. 58/2026 · Adiconsum 1/12 · Notiziario Finanziario 1/12 · Business.it 1/12"
S_DIC = "QuiFinanza · InformazioneFiscale · LentePubblica · INPS msg 214/2026 · registro 22-30/11 · calcoli nostri"
S_CASE = "Calcoli nostri su Sky TG24 / InformazioneFiscale 26/11 e regole UE pacchi (famiglia di fantasia)"
S_MAR = "Yabiladi 30/11 · Biladi.ma 30/11 · Hespress 22/11 · H24info 22/11 e 30/11 · Maroc Diplomatique 30/11"
S_QA = "Fonti dei capitoli 01-08"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
DSU_ROWS = ["CONTRATTO DI LOCAZIONE", "BUSTE PAGA / CU", "CONTI CORRENTI", "IMMOBILI ALL'ESTERO"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="00 · أخبار اليوم", src=S_HOME, items=[
   dict(k="head", text="نشرة اليوم", at=0.2, until="شنو كاين فهاد النشرة؟", sub="الثلاثاء 1 دجنبر 2026"),
   dict(k="people", at=0.6, until="شنو كاين فهاد النشرة؟", box=FULL, people=["woman", "man", "elder"],
        say=[dict(who=0, text="الأسينيو غادي يطلع؟", at=0.8), dict(who=2, text="خبار بالأرقام", at=6.0, bg="green")]),
   dict(k="rows", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", y=280, gap=110, size=46, rows=[
     ("الأسينيو أونيكو", "3,2%", "أولا، الأسينيو"),
     ("الكولي من برا أوروبا", "5 €", "ثانيا، الكولي"),
     ("تبديل الضو", "24h", "ثالثا، الضو"),
     ("الفلوس ديال دجنبر", "1/12", "رابعا، الفلوس"),
   ]),
   dict(k="map", **MED, route=["Bergamo", "Casablanca"], at="ومن بعد، مثال عملي", until="قبل ما نبداو، جوج", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: الأسينيو", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "الكاف", "green"]], gap=0.8),
   dict(k="chapter", num="01", title="الأسينيو أونيكو 2027", at="الخبر الأول: الأسينيو", until="كل عام، الأسينيو"),
   dict(k="map", view="italy", hl=["Lazio"], pins=["Roma"], labels=False, at="كل عام، الأسينيو", until="وهاد العام، على حساب", box=L_BOX),
   dict(k="people", at="كل عام، الأسينيو", until="وهاد العام، على حساب", box=R_BOX, people=["office"],
        say=[dict(who=0, text="كيتزاد على حساب الغلا", at=1.0)]),
   dict(k="big", text="3,2%", sub="الزيادة · مرسوم الوزارة", at="وهاد العام، على حساب", until="الحد الأعلى للولد القاصر"),
   dict(k="vs", at="الحد الأعلى للولد القاصر", until="والحد الأدنى، اللي هو", box=WIDE,
        right=dict(title="الحد الأعلى 2026", value="203,80 €", sub="للولد القاصر", icon="coin-euro", color="gold"),
        left=dict(title="الحد الأعلى 2027", value="≈ 210 €", sub="حساب ديالنا", icon="coin-euro", color="green"), gap=4.0),
   dict(k="vs", at="والحد الأدنى، اللي هو", until="وللولد اللي عندو بين", box=WIDE,
        right=dict(title="الحد الأدنى 2026", value="58,30 €", sub="للولد القاصر", icon="coin-euro", color="gold"),
        left=dict(title="الحد الأدنى 2027", value="≈ 60 €", sub="حساب ديالنا", icon="coin-euro", color="green"), gap=3.0),
   dict(k="big", text="≈ 102 €", sub="الحد الأعلى للولد من 18 حتى 20 عام · كان 99,10", at="وللولد اللي عندو بين", until="مثال حسبناه"),
   dict(k="bars", at="مثال حسبناه", until="ومثال آخر", box=BAR, bars=[
     ["جوج ولاد · 2026", 407.6, "407,60 €", "gold"], ["جوج ولاد · 2027", 420.64, "≈ 420,64 €", "green"]]),
   dict(k="text", text="تقريبا تلطاش أورو زايدين فالشهر", at="يعني تقريبا تلطاش", until="ومثال آخر", y=880, size=44),
   dict(k="people", at="ومثال آخر", until="وكيفاش تعرف شحال", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="ولد واحد والإيزي عالي", at=1.0), dict(who=1, text="الحد الأدنى كيطلع شوية", at=5.0, bg="green")]),
   dict(k="steps", at="وكيفاش تعرف شحال", until="ورد البال: الإينبس باقي", box=WIDE, steps=[
     ["MyINPS · SPID", ""], ["Assegno unico", ""], ["الخلاصات ديال كل شهر", ""]], gap=3.0, check_after=99),
   dict(k="warn", text="الدورية الرسمية ديال الإينبس باقي ما خرجاتش · الأرقام حساب ديالنا", at="ورد البال: الإينبس باقي", until="والجرائد كتقول", y=640),
   dict(k="calendar", at="والجرائد كتقول", until="ودابا، الجزء الثاني", box=WIDE, day=1, month=2, sub="الأرقام الجديدة · على حساب الجرائد"),
   dict(k="people", at="ودابا، الجزء الثاني", box=FULL, people=["hijab", "girl"],
        say=[dict(who=0, text="والإيزي؟", at=0.6, bg="gold")]),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · العتبات ديال الإيزي وشنو تدير", src=S_AU2, items=[
   dict(k="chapter", num="02", title="العتبات ديال الإيزي", at=0.2, until="الأسينيو ماشي نفس"),
   dict(k="people", at="الأسينيو ماشي نفس", until="هاد العام، باش تشد", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="علاش كنشد أقل من جارتي؟", at=1.0), dict(who=1, text="على حساب الإيزي", at=4.0, bg="green")]),
   dict(k="bars", at="هاد العام، باش تشد", until="والعتبة اللي من فوقها", box=BAR, bars=[
     ["العتبة 2026", 17468.51, "17.468 €", "gold"], ["العتبة 2027", 18027.5, "≈ 18.027 €", "green"]]),
   dict(k="text", text="تحت هاد العتبة: الحد الأعلى", at="هاد العام، باش تشد", until="والعتبة اللي من فوقها", y=880, size=42),
   dict(k="bars", at="والعتبة اللي من فوقها", until="شنو كيعني هادشي ليك؟", box=BAR, bars=[
     ["2026", 46582.71, "46.582 €", "gold"], ["2027", 48073.35, "≈ 48.073 €", "green"]]),
   dict(k="text", text="فوق هاد العتبة: غير الحد الأدنى", at="والعتبة اللي من فوقها", until="شنو كيعني هادشي ليك؟", y=880, size=42),
   dict(k="people", at="شنو كيعني هادشي ليك؟", until="الإيزي ديال هاد العام كيموت", box=FULL, people=["worker", "woman"],
        say=[dict(who=0, text="الإيزي ديالي قريب من العتبة", at=1.0), dict(who=1, text="ممكن تشد شوية أكثر", at=4.5, bg="green")]),
   dict(k="calendar", at="الإيزي ديال هاد العام كيموت", until="ومن واحد يناير، تقدر", box=WIDE, day=31, month=12, sub="الإيزي ديال 2026 كيموت"),
   dict(k="steps", at="ومن واحد يناير، تقدر", until="إذن النصيحة واضحة", box=WIDE, steps=[
     ["DSU 2027", "1/1"], ["يناير وفبراير: الإيزي القديم", ""], ["آخر أجل للمبلغ الكامل", "28/2"], ["الفرق كيرجع حتى", "30/6"]], gap=4.0, check_after=99),
   dict(k="cards", at="إذن النصيحة واضحة", until="وجيب معاك الوراق", box=WIDE, cols=2,
        cards=[["user", "أونلاين", "SPID / CIE"], ["building-bank", "الكاف", "CAF"]], gap=0.6),
   dict(k="doc", at="وجيب معاك الوراق", until="ورد البال لحاجة مهمة", box=DOCB, title="DSU · DOCUMENTI", rows=DSU_ROWS,
        focus=0, tag="01 · CONTRATTO DI LOCAZIONE", done=[], warn=[], doc_at=0.4),
   dict(k="doc", at="ورد البال لحاجة مهمة", until="هادا ماشي اختيار", box=DOCB, title="DSU · DOCUMENTI", rows=DSU_ROWS,
        focus=3, tag="02 · IMMOBILI ALL'ESTERO", done=[0, 1, 2], warn=[], doc_at=0.0),
   dict(k="map", **MED, pins=["Nador"], route=["Milano", "Nador"], at="هادا ماشي اختيار", until="وحاجة أخرى: الزيادة", box=BIGMAP),
   dict(k="text", text="الدار والكونطو فالمغرب: كيتصرحو", at="هادا ماشي اختيار", until="وحاجة أخرى: الزيادة", y=890, size=42),
   dict(k="hub", at="وحاجة أخرى: الزيادة", until="وآخر حاجة فهاد الخبر", box=HUBB, center=["coin-euro", "الزيادات"],
        items=[["users", "الولد الثالث", "gold"], ["briefcase", "جوج خدامين", "blue"], ["user", "الولد القاصر", "green"]], gap=1.5),
   dict(k="calendar", at="وآخر حاجة فهاد الخبر", until="واللي دار طلب جديد", box=WIDE, day=16, month=12, sub="الأسينيو ديال دجنبر · بلا تبديل"),
   dict(k="people", at="واللي دار طلب جديد", until="وواش خاصك تعاود", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="درت طلب جديد", at=1.0), dict(who=1, text="فآخر الشهر", at=3.5, bg="gold")]),
   dict(k="people", at="وواش خاصك تعاود", until="وإلى ما كانش عندك", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="نعاود الطلب؟", at=1.0), dict(who=1, text="تسنى الدورية", at=5.0, bg="gold")]),
   dict(k="big", text="ISEE", sub="المفتاح ديال الأسينيو والبونسات", at="وإلى ما كانش عندك", until="سيفي هاد الجزء"),
   dict(k="cta", at="سيفي هاد الجزء", text="سيفي الفيديو", sub="ترجع ليه فيناير"),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · الكولي من برا أوروبا", src=S_PAC, items=[
   dict(k="chapter", num="03", title="الكولي من برا أوروبا", at=0.2, until="بزاف ديال المغاربة"),
   dict(k="people", at="بزاف ديال المغاربة", until="وكاين خلط كبير", box=FULL, people=["girl", "man"],
        say=[dict(who=0, text="شريت أونلاين", at=1.0), dict(who=1, text="شحال غادي نخلص؟", at=4.0, bg="gold")]),
   dict(k="warn", text="بزاف ديال الأخبار مخلطة · نوضحو بالترتيب", at="وكاين خلط كبير", until="أولا، القاعدة الأوروبية", y=600),
   dict(k="calendar", at="أولا، القاعدة الأوروبية", until="ثانيا، القاعدة الأوروبية", box=R_BOX, day=1, month=7, sub="الديوانة الأوروبية"),
   dict(k="big", text="3 €", sub="على كل نوع · تحت 150", at="أولا، القاعدة الأوروبية", until="ثانيا، القاعدة الأوروبية", x=560, size=200),
   dict(k="calendar", at="ثانيا، القاعدة الأوروبية", until="يعني اليوم، على كل نوع", box=R_BOX, day=1, month=11, sub="مصروف المعالجة"),
   dict(k="big", text="2 €", sub="على كل نوع · بلا حد", at="ثانيا، القاعدة الأوروبية", until="يعني اليوم، على كل نوع", x=560, size=200),
   dict(k="big", text="3 + 2 = 5 €", sub="على كل نوع ديال السلعة", at="يعني اليوم، على كل نوع", until="شنو معنى نوع؟"),
   dict(k="cards", at="شنو معنى نوع؟", until="وإلى كانت القيمة", box=WIDE, cols=2,
        cards=[["shopping-cart", "تيشورتات بحال بحال", "1 articolo · 5 €"], ["receipt", "تيشورت، سروال، صباط", "3 articoli · 15 €"]], gap=6.0, focus=1, focus_at=11.0),
   dict(k="vs", at="وإلى كانت القيمة", until="وشكون كيخلص؟", box=WIDE,
        right=dict(title="القيمة الصغيرة", value="5 €", sub="على كل نوع", icon="shopping-cart", color="gold"),
        left=dict(title="القيمة الكبيرة", value="الديوانة", sub="ومصروف المعالجة", icon="truck", color="red"), gap=3.0),
   dict(k="people", at="وشكون كيخلص؟", until="ثالثا، الضريبة الإيطالية", box=FULL, people=["office", "man"],
        say=[dict(who=0, text="البائع كيزيدها فالثمن", at=2.0, bg="gold"), dict(who=1, text="إذن أنا اللي كنخلص", at=6.0)]),
   dict(k="steps", at="ثالثا، الضريبة الإيطالية", until="إذن اليوم، الضريبة الإيطالية", box=WIDE, steps=[
     ["يوليوز", "تأجلات"], ["أكتوبر", "تأجلات"], ["دجنبر", "تأجلات"], ["يناير", "1/1/2027"]], gap=3.5, check_after=99),
   dict(k="text", text="DL 193/2026 · 23/10/2026", at="ولكن نهار تلاتة وعشرين", until="إذن اليوم، الضريبة الإيطالية", y=880, size=40),
   dict(k="big", text="0 €", sub="الضريبة الإيطالية اليوم", at="إذن اليوم، الضريبة الإيطالية", until="وزيد على هادشي"),
   dict(k="vs", at="وزيد على هادشي", until="ولكن رد البال: هادا باقي", box=WIDE,
        right=dict(title="المرسوم", value="1/1/2027", sub="تأجيل", icon="file-text", color="gold"),
        left=dict(title="مشروع الميزانية", value="إلغاء", sub="باقي ماشي قانون", icon="scale", color="blue"), gap=4.0),
   dict(k="map", view="italy", hl=["Lazio"], pins=["Roma"], labels=False, at="ولكن رد البال: هادا باقي", until="واش هادشي كيهمك؟", box=L_BOX),
   dict(k="people", at="ولكن رد البال: هادا باقي", until="واش هادشي كيهمك؟", box=R_BOX, people=["office"],
        say=[dict(who=0, text="التصويت قبل آخر العام", at=1.0, bg="gold")]),
   dict(k="map", view="north", hl=["Lombardia"], pins=["Milano"], labels=False, at="مثال حسبناه", until="نصيحة: قبل ما تخلص", box=L_BOX),
   dict(k="bars", at="مثال حسبناه", until="نصيحة: قبل ما تخلص", box=R_BOX, bars=[
     ["السلعة", 50, "50 €", "gold"], ["المصاريف", 25, "25 €", "red"]]),
   dict(k="icons", at="نصيحة: قبل ما تخلص", until="ورد البال من الميساجات", box=ICO, items=[
     ["receipt", "الثمن النهائي", "green"], ["shopping-cart", "الشرا أونلاين", "blue"]], gap=2.5),
   dict(k="people", at="ورد البال من الميساجات", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="كولي محبوس؟ خلص هنا!", at=1.0, bg="red"), dict(who=1, text="ما تكليكيش", at=4.0, bg="green")]),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الضو: التبديل فنهار", src=S_LUCE, items=[
   dict(k="chapter", num="04", title="الضو: التبديل فنهار", at=0.2, until="قبل، كان التبديل"),
   dict(k="vs", at="قبل، كان التبديل", until="والمدة كاملة، من الطلب", box=WIDE,
        right=dict(title="قبل", value="أسابيع", sub="غير أول الشهر", icon="clock", color="gold"),
        left=dict(title="من اليوم", value="24h", sub="أي نهار ديال الخدمة", icon="bolt", color="green"), gap=5.0),
   dict(k="big", text="3", sub="سيمانات ماكسيموم · من الطلب حتى للتبديل", at="والمدة كاملة، من الطلب", until="شكون كيستافد؟"),
   dict(k="hub", at="شكون كيستافد؟", until="الشركات والحوانت", box=HUBB, center=["home", "الدار"],
        items=[["users", "العائلة", "blue"], ["bolt", "الكونطور خدام", "gold"], ["receipt", "بلا ديون", "green"]], gap=1.2),
   dict(k="vs", at="الشركات والحوانت", until="وإلى عندك عقد واحد", box=WIDE,
        right=dict(title="الشركات والحوانت", value="ماشي داخلين", sub="غير الدار ديال السكنى", icon="building-store", color="red"),
        left=dict(title="الغاز", value="القاعدة القديمة", sub="من أول الشهر", icon="flame", color="gold"), gap=2.5),
   dict(k="people", at="وإلى عندك عقد واحد", until="شنو خاصك تعرف قبل", box=FULL, people=["man", "woman"],
        say=[dict(who=0, text="الضو والغاز مع بعض", at=1.0), dict(who=1, text="وقت مختلف", at=3.5, bg="gold")]),
   dict(k="doc", at="أولا، الكود ديال الكونطور", until="ثانيا، ما خاصكش", box=DOCB, title="BOLLETTA LUCE", rows=["CODICE POD", "OFFERTA", "PREZZO FISSO", "TOTALE DA PAGARE"],
        focus=0, tag="01 · CODICE POD", done=[], warn=[], doc_at=0.3),
   dict(k="icons", at="ثانيا، ما خاصكش", until="رابعا، إلى عندك عقد", box=ICO, items=[
     ["file-text", "ما تفسخش القديم", "gold"], ["user", "الموافقة ديالك", "blue"], ["chart-bar", "البوابة الرسمية", "green"], ["calculator", "الثمن ديال العام", "gold"]], cols=4, gap=4.0),
   dict(k="doc", at="رابعا، إلى عندك عقد", until="خامسا، إلى سنيتي", box=DOCB, title="BOLLETTA LUCE", rows=["CODICE POD", "OFFERTA", "PREZZO FISSO", "TOTALE DA PAGARE"],
        focus=2, tag="02 · PREZZO FISSO", done=[0], warn=[], doc_at=0.0),
   dict(k="big", text="14", sub="يوم باش ترجع فيه · التيليفون ولا برا المحل", at="خامسا، إلى سنيتي", until="وحفظ كل الوراق"),
   dict(k="icons", at="وحفظ كل الوراق", until="وجمعيات المستهلكين", box=ICO, items=[
     ["file-text", "العقد", "blue"], ["receipt", "العرض", "gold"], ["mail", "الإيميلات", "green"]], gap=1.0),
   dict(k="people", at="وجمعيات المستهلكين", until="ما تسنيش بالزربة", box=FULL, people=["clerk", "elder"],
        say=[dict(who=0, text="سني دابا، العرض غادي يسالي!", at=1.0, bg="red"), dict(who=1, text="عطيني بالكتابة", at=6.0, bg="green")]),
   dict(k="steps", at="ما تسنيش بالزربة", until="مثال: يوسف", box=WIDE, steps=[
     ["العرض بالكتابة", ""], ["ما تعطيش البود", ""], ["حفظ الوراق", ""]], gap=2.5, check_after=99),
   dict(k="map", view="north", hl=["Piemonte"], pins=["Torino"], labels=False, at="مثال: يوسف", until="وخبر صغير مرتبط", box=L_BOX),
   dict(k="steps", at="مثال: يوسف", until="وخبر صغير مرتبط", box=R_BOX, steps=[
     ["قارن", ""], ["سنا", ""], ["التحقق", ""], ["التبديل", "24h"]], gap=4.0, check_after=99),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="وخبر صغير مرتبط", until="إلى عندك سفر للمغرب", box=BIGMAP),
   dict(k="calendar", at="إلى عندك سفر للمغرب", box=WIDE, day=4, month=12, sub="الجمعة · إضراب عام"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الفلوس ديال دجنبر", src=S_DIC, items=[
   dict(k="chapter", num="05", title="الفلوس ديال دجنبر", at=0.2, until="نبداو بالبانسيون."),
   dict(k="calendar", at="نبداو بالبانسيون.", until="وللبانسيونات الصغيرة", box=R_BOX, day=1, month=12, sub="البانسيون · التريديتشيزيما"),
   dict(k="people", at="نبداو بالبانسيون.", until="وللبانسيونات الصغيرة", box=L_BOX, people=["elder"],
        say=[dict(who=0, text="اليوم الخلاص", at=1.0, bg="green")]),
   dict(k="big", text="154,94 €", sub="حتى لهاد المبلغ · بلا طلب", at="وللبانسيونات الصغيرة", until="كامل إلى كانت"),
   dict(k="bars", at="كامل إلى كانت", until="مثال حسبناه", box=BAR, bars=[
     ["المبلغ كامل حتى", 7954.05, "7.954 €", "green"], ["ناقص حتى", 8108.99, "8.109 €", "gold"]]),
   dict(k="text", text="البانسيون ديال العام كامل · ماشي مع الأسينيو سوسيالي", at="كامل إلى كانت", until="مثال حسبناه", y=880, size=40),
   dict(k="map", view="north", hl=["Lombardia"], pins=["Brescia"], labels=False, at="مثال حسبناه", until="إذن فدجنبر", box=L_BOX),
   dict(k="bars", at="مثال حسبناه", until="إذن فدجنبر", box=R_BOX, bars=[
     ["فالشهر", 600, "600 €", "gold"], ["فالعام", 7800, "7.800 €", "green"]]),
   dict(k="rows", at="إذن فدجنبر", until="ورد البال، الإينبس", y=300, gap=120, size=46, rows=[
     ("البانسيون", "600 €", "إذن فدجنبر"),
     ("التريديتشيزيما", "600 €", "إذن فدجنبر"),
     ("المبلغ الزايد", "154,94 €", "إذن فدجنبر"),
     ("المجموع خام", "≈ 1.355 €", "إذن فدجنبر"),
   ]),
   dict(k="doc", at="ورد البال، الإينبس", until="ودابا التواريخ ديال هاد", box=DOCB, title="CEDOLINO PENSIONE", rows=["RATA DI PENSIONE", "TREDICESIMA", "IMPORTO AGGIUNTIVO", "NETTO"],
        focus=2, tag="03 · IMPORTO AGGIUNTIVO", done=[0, 1], warn=[], doc_at=0.3),
   dict(k="steps", at="ودابا التواريخ ديال هاد", until="والطلب كيديرو المعلم", box=WIDE, steps=[
     ["الإضراب", "4/12"], ["الديكري فلوسي", "7/12 · 20:00"]], gap=2.5, check_after=99),
   dict(k="people", at="والطلب كيديرو المعلم", until="خمسطاش دجنبر: الخلاص", box=FULL, people=["worker", "office"],
        say=[dict(who=1, text="المعلم هو اللي كيطلب", at=0.8), dict(who=0, text="الطلب ما كيتشراش!", at=3.0, bg="red")]),
   dict(k="steps", at="خمسطاش دجنبر: الخلاص", until="ورد البال: اللي جدد", box=WIDE, steps=[
     ["الأدي · نوي با", "15/12"], ["الإيمو · الكارطا", "16/12"], ["الأسينيو", "16-17/12"], ["الأدي", "23/12"]], gap=5.0, check_after=99),
   dict(k="warn", text="الأدي: أول شهر من بعد التجديد = النص · الكارطا غير فإيطاليا", at="ورد البال: اللي جدد", until="واحد وتلاتين دجنبر: الإيزي", y=600),
   dict(k="calendar", at="واحد وتلاتين دجنبر: الإيزي", until="وفالخواص", box=WIDE, day=31, month=12, sub="الإيزي · بونس الماماوات"),
   dict(k="people", at="وفالخواص", until="وكيفاش تحسبها؟", box=FULL, people=["worker", "hijab"],
        say=[dict(who=0, text="والتريديتشيزيما ديالي؟", at=0.8), dict(who=1, text="على حساب الكونطرا", at=3.0, bg="green")]),
   dict(k="text", text="الخلصة × الشهور ÷ 12", at="وكيفاش تحسبها؟", until="هشام فبادوفا", y=500, size=110, font="Tajawal-Black"),
   dict(k="vs", at="هشام فبادوفا", until="وآخر حاجة: الميزانية", box=WIDE,
        right=dict(title="الخلصة خام", value="1.500 €", sub="من أبريل", icon="wallet", color="gold"),
        left=dict(title="التريديتشيزيما", value="≈ 1.125 €", sub="تسعة ديال الشهور · خام", icon="calculator", color="green"), gap=4.0),
   dict(k="chapter", num="06", title="الميزانية 2027: مشروع", at="وآخر حاجة: الميزانية", until="التصويت على التعديلات"),
   dict(k="steps", at="التصويت على التعديلات", until="وحتى حاجة ما كتولي", box=WIDE, steps=[
     ["اللجنة", "3/12"], ["القاعة", ""], ["مجلس الشيوخ", ""], ["الجريدة الرسمية", ""]], gap=2.5, check_after=99),
   dict(k="map", view="italy", hl=["Lazio"], pins=["Roma"], labels=False, at="وحتى حاجة ما كتولي", until="إذن، إلى شي واحد", box=L_BOX),
   dict(k="people", at="وحتى حاجة ما كتولي", until="إذن، إلى شي واحد", box=R_BOX, people=["office"],
        say=[dict(who=0, text="مشروع، ماشي قانون", at=1.0, bg="gold")]),
   dict(k="people", at="إذن، إلى شي واحد", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="بونس جديد من يناير!", at=0.8, bg="gold"), dict(who=1, text="واش ولا قانون؟", at=3.5, bg="green")]),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="07 · مثال عملي: عائلة فبيرغامو", src=S_CASE, items=[
   dict(k="chapter", num="07", title="مثال عملي: عائلة فبيرغامو", at=0.2, until="خدينا عائلة مغربية"),
   dict(k="map", view="north", hl=["Lombardia"], pins=["Bergamo"], labels=False, at="خدينا عائلة مغربية", until="أول حاجة: الأسينيو", box=L_BOX),
   dict(k="people", at="خدينا عائلة مغربية", until="أول حاجة: الأسينيو", box=R_BOX, people=["worker", "hijab", "child"],
        say=[dict(who=0, text="حمزة", at=2.0), dict(who=1, text="سلمى", at=4.0), dict(who=2, text="3 ولاد", at=6.0)]),
   dict(k="bars", at="أول حاجة: الأسينيو", until="ثاني حاجة: الإيزي", box=BAR, bars=[
     ["الأسينيو 2026", 710.5, "710,50 €", "gold"], ["الأسينيو 2027", 733.24, "≈ 733 €", "green"]]),
   dict(k="text", text="تقريبا 23 أورو فالشهر · 270 أورو فالعام", at="يعني تقريبا تلاتة وعشرين", until="ثاني حاجة: الإيزي", y=880, size=42),
   dict(k="people", at="ثاني حاجة: الإيزي", until="الفرق بين الحد الأعلى", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="ديما كندير الإيزي فمارس", at=1.0), dict(who=1, text="قبل 28 فبراير!", at=5.0, bg="red")]),
   dict(k="vs", at="الفرق بين الحد الأعلى", until="صحيح، إلى دار التصريح", box=WIDE,
        right=dict(title="الإيزي فالوقت", value="≈ 733 €", sub="الحد الأعلى", icon="coin-euro", color="green"),
        left=dict(title="بلا إيزي فمارس", value="الحد الأدنى", sub="فرق كبير فالشهر", icon="trending-down", color="red"), gap=2.0),
   dict(k="big", text="30/6", sub="آخر أجل باش يرجع الفرق", at="صحيح، إلى دار التصريح", until="إذن حمزة قرر"),
   dict(k="calendar", at="إذن حمزة قرر", until="ثالث حاجة: الدار", box=WIDE, day=5, month=1, sub="الكاف ولا أونلاين"),
   dict(k="map", **MED, route=["Bergamo", "Nador"], at="ثالث حاجة: الدار", until="هادا خاصو يتصرح", box=BIGMAP),
   dict(k="doc", at="هادا خاصو يتصرح", until="رابع حاجة: الكولي", box=DOCB, title="DSU · DOCUMENTI", rows=DSU_ROWS,
        focus=3, tag="IMMOBILI ALL'ESTERO · CONTI", done=[0, 1, 2], warn=[], doc_at=0.3),
   dict(k="cards", at="رابع حاجة: الكولي", until="سلمى شافت الثمن", box=WIDE, cols=2,
        cards=[["shopping-cart", "جاكيطات بحال بحال", "1 articolo · 5 €"], ["receipt", "قياسات وألوان مختلفة", "articoli diversi?"]], gap=5.0),
   dict(k="people", at="سلمى شافت الثمن", until="خامس حاجة: الضو", box=FULL, people=["hijab", "child"],
        say=[dict(who=0, text="شحال الثمن النهائي؟", at=1.0, bg="gold")]),
   dict(k="vs", at="خامس حاجة: الضو", until="وطلب من الشركة الجديدة", box=WIDE,
        right=dict(title="العقد القديم", value="الضو والغاز", sub="فيه تخفيض", icon="flame", color="gold"),
        left=dict(title="العرض الجديد", value="الضو بوحدو", sub="أرخص؟", icon="bolt", color="blue"), gap=3.0),
   dict(k="hub", at="وطلب من الشركة الجديدة", until="ومن بعد، حمزة دخل", box=HUBB, center=["calculator", "الحساب"],
        items=[["file-text", "العرض بالكتابة", "gold"], ["bolt", "الضو", "blue"], ["flame", "الغاز", "red"], ["coin-euro", "الفرق فالعام", "green"]], gap=1.5),
   dict(k="steps", at="ومن بعد، حمزة دخل", until="الأخطاء اللي العائلة", box=WIDE, steps=[
     ["MyINPS · SPID", ""], ["Assegno unico", ""], ["IBAN", ""]], gap=2.5, check_after=99),
   dict(k="steps", at="الأخطاء اللي العائلة", until="وإلى عندك حالة بحال", box=WIDE, bad=True, steps=[
     ["التسنا لمارس", ""], ["نسيان دار المغرب", ""], ["الكليك على الرابط", ""], ["السنيا فالتيليفون", ""]], gap=3.0, check_after=99),
   dict(k="people", at="وإلى عندك حالة بحال", box=FULL, people=["clerk", "worker"],
        say=[dict(who=0, text="كل عائلة عندها الحساب ديالها", at=1.0, bg="green")]),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="08 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="08", title="من المغرب", at=0.2, until="أول خبر: التحويلات"),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="أول خبر: التحويلات", until="فنفس الوقت ديال العام", box=BIGMAP),
   dict(k="bars", at="فنفس الوقت ديال العام", until="هادشي كيبين", box=BAR, bars=[
     ["آخر أكتوبر 2025", 103.18, "103,2", "gold"], ["آخر أكتوبر 2026", 116.8, "116,8", "green"]]),
   dict(k="text", text="مليار درهم · مكتب الصرف · تقريبا 13% زيادة", at="فنفس الوقت ديال العام", until="هادشي كيبين", y=880, size=42),
   dict(k="people", at="هادشي كيبين", until="ومن الجهة العملية", box=FULL, people=["elder", "woman"],
        say=[dict(who=0, text="الولد ديما كيعاوننا", at=1.0, bg="green")]),
   dict(k="hub", at="ومن الجهة العملية", until="يعني الفرق بين العامين", box=HUBB, center=["cash", "الصرف"],
        items=[["building-bank", "البنكة", "blue"], ["building-store", "الوكالة", "gold"], ["phone", "التطبيقات", "green"]], gap=0.8),
   dict(k="big", text="13,6", sub="مليار درهم زايدين فعشرة ديال الشهور", at="يعني الفرق بين العامين", until="ثاني خبر: الدرهم"),
   dict(k="vs", at="ثاني خبر: الدرهم", until="ولكن هادا ثمن مرجعي", box=WIDE,
        right=dict(title="قدام الأورو", value="0,6%", sub="الدرهم طاح شوية", icon="currency-euro", color="gold"),
        left=dict(title="قدام الدولار", value="1,7%", sub="طاح أكثر", icon="cash", color="blue"), gap=4.0),
   dict(k="people", at="ولكن هادا ثمن مرجعي", until="ثالث خبر: الميزانية", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="شحال غادي يوصل بالدرهم؟", at=1.0), dict(who=1, text="قارن جوج ولا تلاتة", at=4.0, bg="green")]),
   dict(k="map", **MED, pins=["Rabat"], at="ثالث خبر: الميزانية", until="وهاد السيمانة، نهار", box=BIGMAP),
   dict(k="steps", at="وهاد السيمانة، نهار", until="فالمشروع كاين مثلا", box=WIDE, steps=[
     ["مجلس النواب", "14/11"], ["المستشارين: النقاش", "الخميس"], ["المستشارين: التصويت", "الجمعة"]], gap=2.5, check_after=1),
   dict(k="bars", at="فالمشروع كاين مثلا", until="ولكن حتى هو باقي", box=BAR, bars=[
     ["الكرا المعفى قبل", 40000, "40.000 DH", "gold"], ["الكرا المعفى (مشروع)", 60000, "60.000 DH", "green"]]),
   dict(k="people", at="ولكن حتى هو باقي", until="وفنفس المشروع، للي", box=FULL, people=["elder", "man"],
        say=[dict(who=0, text="مكري دار فطنجة", at=1.0), dict(who=1, text="سول محاسب فالمغرب", at=4.0, bg="green")]),
   dict(k="vs", at="وفنفس المشروع، للي", until="رابع حاجة: الخدمات", box=WIDE,
        right=dict(title="العتبة", value="100.000 DH", sub="كانت 80.000", icon="briefcase", color="gold"),
        left=dict(title="فوق العتبة", value="20%", sub="كانت 30%", icon="percentage", color="green"), gap=4.0),
   dict(k="cards", at="رابع حاجة: الخدمات", until="وفإيطاليا القاعدة", box=WIDE, cols=2,
        cards=[["license", "البيرمي المغربي", "E-Rokhsati"], ["id", "الهوية الرقمية", "DGSN"]], gap=3.0),
   dict(k="warn", text="فإيطاليا: البيرمي المغربي عام واحد من الريزيدينسا", at="وفإيطاليا القاعدة", until="والفيش أنطروبومتريك", y=640),
   dict(k="calendar", at="والفيش أنطروبومتريك", until="خامس حاجة، للي ناوي", box=WIDE, day=9, month=11, sub="السوابق أونلاين · السحب فالقنصلية"),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="خامس حاجة، للي ناوي", until="سافر بالباسبور", box=BIGMAP),
   dict(k="icons", at="سافر بالباسبور", until="وإلى هاز معاك", box=ICO, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "البيرميسو القديم", "gold"], ["receipt", "الريسيفوطا", "green"]], gap=1.2),
   dict(k="vs", at="وإلى هاز معاك", until="ونصيحة أخيرة", box=WIDE,
        right=dict(title="الكاش", value="10.000 €", sub="كتصرح فالديوانة", icon="cash", color="gold"),
        left=dict(title="الطوموبيل", value="180", sub="يوم فالعام", icon="car", color="blue"), gap=4.0),
   dict(k="people", at="ونصيحة أخيرة", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="الموعد ديال القنصلية؟", at=1.0), dict(who=1, text="خوديه من دابا", at=4.0, bg="green")]),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="09 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="09", title="سؤال وجواب", at=0.2, until="السؤال الأول، من خديجة"),
   dict(k="people", at="السؤال الأول، من خديجة", until="السؤال الثاني، من رشيد", box=FULL, people=["hijab", "office"],
        say=[dict(who=0, text="الأسينيو كيطلع من يناير؟", at=1.0), dict(who=1, text="الجرائد: من فبراير", at=5.0, bg="gold")]),
   dict(k="cards", at="السؤال الثاني، من رشيد", until="السؤال الثالث، من سميرة", box=WIDE, cols=1,
        cards=[["shopping-cart", "4 ديال الكاشكولات بحال بحال", "1 articolo · 5 €"]], gap=0.5),
   dict(k="vs", at="السؤال الثالث، من سميرة", until="السؤال الرابع، من يوسف", box=WIDE,
        right=dict(title="الضريبة الإيطالية", value="0 €", sub="اليوم", icon="receipt-tax", color="green"),
        left=dict(title="الإلغاء", value="مشروع", sub="باقي ماشي قانون", icon="scale", color="gold"), gap=4.0),
   dict(k="people", at="السؤال الرابع، من يوسف", until="السؤال الخامس، من الحاجة", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="الضو والغاز مع بعض", at=1.0), dict(who=1, text="شوف الغرامة والتخفيض", at=6.0, bg="gold")]),
   dict(k="people", at="السؤال الخامس، من الحاجة", until="السؤال السادس، من كريم", box=FULL, people=["elder", "office"],
        say=[dict(who=0, text="خاصني نطلبو؟", at=1.0), dict(who=1, text="لا، كيتعطى بوحدو", at=4.0, bg="green")]),
   dict(k="calendar", at="السؤال السادس، من كريم", until="السؤال السابع، من نادية", box=WIDE, day=1, month=1, sub="الإيزي الجديد · ماشي قبل"),
   dict(k="map", **MED, pins=["Genova", "Oujda"], at="السؤال السابع، من نادية", until="السؤال الثامن، من عبد الله", box=BIGMAP),
   dict(k="people", at="السؤال الثامن، من عبد الله", until="السؤال التاسع، من سلمى", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="بغيت نجيب خويا", at=1.0), dict(who=1, text="المعلم · 7 دجنبر", at=5.0, bg="gold")]),
   dict(k="people", at="السؤال التاسع، من سلمى", until="السؤال العاشر، من حميد", box=FULL, people=["woman", "clerk"],
        say=[dict(who=1, text="الضو غادي يتقطع!", at=1.0, bg="red"), dict(who=0, text="بالكتابة عافاك", at=6.0, bg="green")]),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="السؤال العاشر، من حميد", until="السؤال الحادي عشر", box=BIGMAP),
   dict(k="people", at="السؤال الحادي عشر", until="وإلى عندك سؤال آخر", box=FULL, people=["girl", "student"],
        say=[dict(who=0, text="ولدي كمل 18 عام", at=1.0), dict(who=1, text="قراية ولا خدمة؟", at=6.0, bg="green")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب السؤال ديالك", sub="فالكومونتير"),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="10 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="10", title="الملخص والتواريخ", at=0.2, until="نعاودو بسرعة"),
   dict(k="rows", at="نعاودو بسرعة", until="ودابا التواريخ ديال الأيام", y=250, gap=100, size=42, rows=[
     ("الأسينيو 2027", "3,2%", "نعاودو بسرعة"),
     ("الإيزي الجديد قبل", "28/2", "جوج: العتبات"),
     ("الكولي: على كل نوع", "5 €", "تلاتة: الكولي"),
     ("الضو: التبديل", "24h", "ربعة: الضو"),
     ("البانسيون: حتى", "154,94 €", "خمسة: البانسيون"),
     ("التحويلات: مليار درهم", "116,8", "ستة: من المغرب"),
   ]),
   dict(k="steps", at="ودابا التواريخ ديال الأيام", until="خمسطاش دجنبر: الأدي", box=WIDE, steps=[
     ["البانسيون · الضو", "1/12"], ["الميزانية فاللجنة", "3/12"], ["الإضراب", "4/12"], ["الديكري فلوسي", "7/12"]], gap=3.0, check_after=99),
   dict(k="steps", at="خمسطاش دجنبر: الأدي", until="وحاجة مهمة بزاف", box=WIDE, steps=[
     ["الأدي · نوي با", "15/12"], ["الإيمو · الكارطا", "16/12"], ["الأسينيو", "16-17/12"], ["الأدي", "23/12"], ["الإيزي · الماماوات", "31/12"]], gap=3.0, check_after=99),
   dict(k="warn", text="المشاريع ماشي قانون حتى تخرج فالجريدة الرسمية", at="وحاجة مهمة بزاف", until="وحاجة عملية: كتب", y=600),
   dict(k="calendar", at="وحاجة عملية: كتب", until="وإلى فاتك شي فيديو", box=R_BOX, day=5, month=1, sub="الإيزي"),
   dict(k="people", at="وحاجة عملية: كتب", until="وإلى فاتك شي فيديو", box=L_BOX, people=["elder"],
        say=[dict(who=0, text="نجمع الوراق", at=2.0, bg="green")]),
   dict(k="icons", at="وإلى فاتك شي فيديو", until="وكل نهار كاين", box=ICO, cols=4, items=[
     ["license", "تبديل البيرمي", "blue"], ["id", "البيرميسو", "gold"], ["heart", "الجنسية", "green"], ["plane", "الفيزا", "blue"]], gap=2.0),
   dict(k="steps", at="وكل نهار كاين", until="وإلى كان عندك شي واحد", box=WIDE, steps=[
     ["فيديو قصير", "13:00"], ["النشرة الطويلة", "16:30"], ["فيديو قصير", "19:00"], ["الشرح الكامل", "20:30"]], gap=2.0, check_after=99),
   dict(k="people", at="وإلى كان عندك شي واحد", until="سيفي هاد الفيديو", box=FULL, people=["man", "elder"],
        say=[dict(who=1, text="كولي محبوس؟ لا!", at=3.0, bg="red")]),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="سيفي هاد الفيديو", until="وإلى عجبك هاد الفيديو", box=BIGMAP),
   dict(k="cta", at="وإلى عجبك هاد الفيديو", until="وكتب لينا فالكومونتير", text="ابوني فالقناة", sub="وفعل الجرس"),
   dict(k="people", at="وكتب لينا فالكومونتير", box=FULL, people=["worker", "elder", "hijab"],
        say=[dict(who=1, text="شنو فادك أكثر؟", at=2.0), dict(who=2, text="صيفطو لشي واحد", at=5.0, bg="green")]),
 ]),
]

THUMB = dict(
  title=[("الأسينيو ديال الولاد غادي يطلع", (236, 196, 96)), "شحال غادي تشد فالعام الجاي؟", "والكولي من برا: 5 أورو"],
  num="210 €", numsub="تقريبا · الحد الأعلى للولد فالشهر",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
