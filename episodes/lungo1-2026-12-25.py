import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-25.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-25-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-25-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_CI = "Dire 22/12/2026 · BusinessOnline 23/12/2026 · InformazioneFiscale 23/12/2026 · Quotidiano.net 22/12 · DL 108/2026"
S_MP = "Dire 22/12/2026 · BusinessOnline 23/12/2026 · Quotidiano.net 22/12/2026 · InformazioneFiscale 23/12/2026"
S_MAN = "Il Post 22/12/2026 · Quotidiano.net 22/12 · Il Sussidiario 23/12/2026 · Money.it 3/12 · NON ancora legge"
S_DS = "InformazioneFiscale (circ. INPS 149/2025) · Money.it 24/3/2026 · PMI.it 9/2/2026 · InvestireOggi 3/12/2026"
S_RAT = "Edotto 1/12/2026 · InformazioneFiscale · Trend Online 17/11/2026 · D.Lgs. 110/2024 · calcoli nostri"
S_EX = "InformazioneFiscale · Money.it · PMI.it · esempio di fantasia, calcoli nostri, cifre indicative"
S_MAR = "Hespress 15/12 e 23/12/2026 · APA 8/12 · Le Matin 4/12 e 16/12 · maroc.ma 16/12 · La Vie éco 15/12"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
CI = ["CARTA D'IDENTITÀ", "VALIDA IN ITALIA: 31/12/2027", "NON VALIDA PER L'ESPATRIO", "NON SCADUTA"]
DS = ["ELENCHI ANAGRAFICI", "102 CONTRIBUTI GIORNALIERI", "OTD 40% · OTI 30%", "IBAN INTESTATO"]


def P(at, people, says, until=None):
    say = []
    for i, s in enumerate(says):
        who, txt = s[0], s[1]
        d = dict(who=who, text=txt, at=0.4 if i == 0 else 3.0)
        if len(s) > 2:
            d["bg"] = s[2]
        say.append(d)
    d = dict(k="people", at=at, box=FULL, people=people, say=say)
    if until:
        d["until"] = until
    return d


def seq(items):
    for i, it in enumerate(items):
        if "until" not in it and i + 1 < len(items):
            it["until"] = items[i + 1]["at"]
    return items


BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · الكارطا ديال الكاغط حتى آخر 2027", src=S_CI, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="الجمعة 25 دجنبر 2026"),
   P(0.6, ["hijab", "man", "child"], [(0, "الكارطا ديال الكاغط؟"), (1, "تزادت ليها عام", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["id", "الكارطا ديال الكاغط", "31/12/2027"], ["file-text", "التأجيلات", "Milleproroghe"], ["scale", "الميزانية", "Senato"],
     ["tractor", "الشوماج الفلاحي", "31/3"], ["receipt-tax", "التقسيط", "96"], ["world", "المغرب", "1.700 DH"]], gap=1.8),
   dict(k="map", view="south", hl=["Puglia"], pins=["Bari"], at="وفالفصل السادس، غادي نحسبو", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["file-text", "المصادر فالوصف", "green"], ["users", "الباترونا", "blue"]], gap=0.8),
   dict(k="chapter", num="01", title="الكارطا ديال الكاغط", at="الخبر الأول: الكارطا ديال الكاغط"),
   P("عندك كارطا ديال التعريف قديمة", ["man", "clerk"], [(0, "الكارطا ديالي ديال الكاغط"), (1, "كانت حتى 31 يناير", "gold")]),
   dict(k="map", view="italy", pins=["Roma"], at="نهار تنين وعشرين دجنبر، مجلس الوزراء", box=BIGMAP),
   dict(k="calendar", at="تبقى صالحة فإيطاليا حتى", box=WIDE, day=31, month=12, sub="2027 · carta cartacea"),
   dict(k="vs", at="يعني تزادو ليها حداش", box=WIDE,
        right=dict(title="قبل", value="31/1/2027", sub="DL 108/2026", icon="calendar", color="red"),
        left=dict(title="دابا", value="31/12/2027", sub="Milleproroghe", icon="calendar", color="green"), gap=1.8),
   dict(k="doc", at="ولكن ردو البال لتلاتة", box=DOCB, title="CARTA D'IDENTITÀ CARTACEA", rows=CI, focus=1, tag="03"),
   dict(k="icons", at="الإدارة، والصحة، والإينبس", box=ICO, cols=4, items=[["building-bank", "الإدارة", "blue"], ["stethoscope", "الصحة", "green"], ["mail", "البوسطا", "gold"], ["wallet", "البنكة", "red"]], gap=0.9),
   dict(k="doc", at="التانية: الكارطا خاصها تكون", box=DOCB, title="CARTA D'IDENTITÀ CARTACEA", rows=CI, focus=3, tag="02", done=[1]),
   dict(k="doc", at="التالتة: للسفر برا إيطاليا", box=DOCB, title="CARTA D'IDENTITÀ CARTACEA", rows=CI, focus=2, tag="01", done=[1, 3]),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="يعني للمغرب، خاصك الباسبور", box=BIGMAP),
   dict(k="steps", at="باش يبدا يخدم، خاصو يتنشر", box=WIDE, steps=[["مجلس الوزراء", "22/12"], ["الجريدة الرسمية", "GU"], ["البرلمان", "60 يوم"]], gap=1.5, check_after=99),
   P("إذن شنو ندير أنا؟", ["woman", "clerk"], [(0, "نسنى؟"), (1, "لا، دير الإلكترونية", "green")]),
   dict(k="hub", at="وغالبا كيطلبو منك الكارطا القديمة", box=HUBB, center=["id", "الكارطا الإلكترونية"],
        items=[["id", "القديمة", "blue"], ["file-text", "الكود فيسكال", "gold"], ["camera", "التصويرة", "green"], ["home", "الكوموني", "red"]], gap=1.0),
   dict(k="map", view="north", pins=["Bologna"], at="وهادشي كيهم حتى الأجانب", box=BIGMAP),
   dict(k="cards", at="ما بقاتش مقبولة باش تحل كونطو", box=WIDE, cols=2, cards=[
     ["building-bank", "كونطو جديد", "×"], ["key", "السبيد", "×"], ["phone", "التيليفون", "×"], ["bolt", "الضو", "×"]], gap=1.0),
   dict(k="text", at="إذن الخلاصة: الكارطا", text="الكاغط: غير فإيطاليا · الإلكترونية: الحل الدائم"),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · الديكري ديال التأجيلات", src=S_MP, items=seq([
   dict(k="chapter", num="02", title="الديكري ديال التأجيلات", at=0.2),
   dict(k="hub", at="كل عام فآخر دجنبر", box=HUBB, center=["calendar", "التأجيلات"],
        items=[["id", "الكارطا", "blue"], ["car", "الخطيات", "gold"], ["briefcase", "الكونطرا", "green"], ["building-factory", "الكاسا", "red"]], gap=1.0),
   dict(k="calendar", at="هاد العام، وافق عليه", box=WIDE, day=22, month=12, sub="Consiglio dei ministri"),
   dict(k="chapter", num="02", title="الخطيات ديال الطريق", at="النقطة اللولة: الخطيات"),
   P("القانون كيقول بلي كل جوج سنين", ["man", "office"], [(0, "الخطيات غادي يطلعو؟"), (1, "ماشي فـ2027", "green")]),
   dict(k="steps", at="ولكن هاد الزيادة توقفات", box=WIDE, steps=[["2027", "نفس الثمن"], ["1/1/2028", "الأثمنة الجداد"]], gap=1.6, check_after=99),
   dict(k="big", at="وهادي خامس مرة", text="5", sub="مرات على التوالي"),
   dict(k="warn", text="الثمن ما طلعش، ولكن الخطية باقية", at="ولكن ردو البال: الثمن ما طلعش"),
   dict(k="cards", at="السرعة، والتيليفون فاليد", box=WIDE, cols=2, cards=[["road", "السرعة", "velocità"], ["phone", "التيليفون", "cellulare"], ["shield-check", "السمطة", "cintura"], ["car", "الأسورانس", "RC auto"]], gap=1.0),
   dict(k="chapter", num="02", title="الكونطرا ديال المدة", at="النقطة التانية: الكونطرا"),
   dict(k="map", view="north", pins=["Bologna"], at="مثلا كريم، خدام فمخزن", box=BIGMAP),
   dict(k="vs", at="إلى فات العام، خاص يكون", box=WIDE,
        right=dict(title="حتى 12 شهر", value="12", sub="senza causale", icon="calendar", color="blue"),
        left=dict(title="من بعد", value="24", sub="max · con causale", icon="file-text", color="gold"), gap=1.8),
   dict(k="calendar", at="تمددات حتى آخر ألفين وسبعة وعشرين", box=WIDE, day=31, month=12, sub="2027 · causali"),
   P("شوف واش مكتوب فيها السبب", ["worker", "clerk"], [(0, "جددو ليا الكونطرا"), (1, "شوف السبب", "gold")]),
   dict(k="chapter", num="02", title="الكاسا إنتيغراسيوني", at="النقطة التالتة: الكاسا"),
   dict(k="vs", at="عندها دابا تلاتين يوم", box=WIDE,
        right=dict(title="قبل", value="7", sub="giorni", icon="clock", color="red"),
        left=dict(title="دابا", value="30", sub="giorni · CIGS", icon="clock", color="green"), gap=1.6),
   dict(k="icons", at="وفيه حتى تمديد حتى آخر", box=ICO, cols=3, items=[["building-hospital", "الطبة", "blue"], ["school", "المدارس", "gold"], ["building-store", "الشركات الصغيرة", "green"]], gap=1.0),
   P("دابا السؤال اللي كيطرحو بزاف", ["hijab", "man"], [(0, "والبيرميسو؟"), (1, "ما لقينا والو جديد", "gold")]),
   dict(k="cards", at="يعني القواعد اللي شرحنا قبل باقيين", box=WIDE, cols=2, cards=[["id", "البيرميسو", "90 يوم قبل"], ["calendar", "الكليك داي", "12/1"]], gap=1.4),
   dict(k="steps", at="ونعاودو: هاد الديكري خاصو", box=WIDE, steps=[["الجريدة", "GU"], ["البرلمان", "60 يوم"], ["القانون", "legge"]], gap=1.5, check_after=99),
   dict(k="map", **MED, pins=["Roma", "Casablanca"], at="إلى تبدل شي حاجة كتهمكم", box=BIGMAP),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · الميزانية 2027 عند مجلس الشيوخ", src=S_MAN, items=seq([
   dict(k="chapter", num="03", title="الميزانية عند الشيوخ", at=0.2),
   dict(k="bars", at="ميتين وعشرة نعم", box=BAR, bars=[["نعم", 210, "210"], ["لا", 139, "139"]]),
   dict(k="map", view="italy", pins=["Roma"], at="دابا الملف عند مجلس الشيوخ", box=BIGMAP),
   dict(k="steps", at="والتصويت متوقع بين سبعة وعشرين", box=WIDE, steps=[["النواب", "22/12"], ["الشيوخ", "27-29/12"], ["الأجل", "31/12"]], gap=1.5, check_after=99),
   dict(k="text", at="كاين اللي كيسميوه التسيير المؤقت", text="التسيير المؤقت: حتى 4 شهور"),
   dict(k="warn", text="باقي مشروع، ماشي قانون", at="إذن ردو البال: حتى يصوت"),
   dict(k="chapter", num="03", title="الضريبة على الدخل", at="شنو فيها؟ النقطة اللولة"),
   dict(k="bars", at="غادي ينزل من تلاتة وأربعين", box=BAR, bars=[["دابا", 43, "43%"], ["المشروع", 33, "33%"]]),
   dict(k="map", view="north", pins=["Milano"], at="مثال من عندنا: كريم", box=BIGMAP),
   dict(k="big", at="هي تلت مية أورو تقريبا", text="≈ 300 €", sub="فالعام · مثال كريم"),
   P("ولكن اللي عندو أقل من خمسين", ["worker", "office"], [(0, "دخلي 30.000"), (1, "ما كيتبدل والو", "red")]),
   dict(k="bars", at="الريجيم فورفيتاريو", box=BAR, bars=[["دابا", 85000, "85.000 €"], ["المشروع", 100000, "100.000 €"]]),
   dict(k="hub", at="النقطة التالتة: الكوطا", box=HUBB, center=["clock", "الكوطا 64"],
        items=[["user", "64 عام", "blue"], ["briefcase", "39 · الرجال", "gold"], ["heart", "38 · العيالات", "green"], ["calendar", "ماي 2027", "red"]], gap=1.1),
   dict(k="cards", at="النقطة الرابعة: البولو", box=WIDE, cols=3, cards=[["car", "ليصانص", "benzina"], ["gas-station", "مازوط", "diesel"], ["bolt", "هيبريد", "ibrido"]], gap=1.1),
   dict(k="big", at="والقوة ديالها حتى تمانين", text="80 kW", sub="طوموبيل وحدة · مشروع"),
   dict(k="vs", at="النقطة الخامسة: البونوس ديال الماماوات", box=WIDE,
        right=dict(title="دابا", value="60 €", sub="al mese", icon="heart", color="blue"),
        left=dict(title="مشروع 2027", value="100 €", sub="al mese", icon="trending-up", color="green"), gap=1.8),
   dict(k="big", at="وفالعام كامل كتولي", text="480 €", sub="زايدين فالعام · إلى تصوت"),
   dict(k="calendar", at="هو قانون، والطلب ديالو", box=WIDE, day=31, month=12, sub="bonus mamme 2026"),
   P("إلى كنتي خدامة وعندك جوج ولاد", ["hijab", "child"], [(0, "باقي 6 أيام؟"), (1, "دير الطلب دابا", "green")]),
   dict(k="text", at="وواش فالميزانية شي حاجة خاصة", text="حتى إجراء خاص بالبيرميسو ما لقيناه"),
   P("والنصيحة ديالنا: ما تبنيش", ["man", "clerk"], [(0, "نبيع الطوموبيل؟"), (1, "تسنا القانون", "red")]),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · الشوماج ديال الفلاحة 2027", src=S_DS, items=seq([
   dict(k="chapter", num="04", title="الشوماج ديال الفلاحة", at=0.2),
   P("هاد الإعانة ديال الإينبس", ["farmer", "worker"], [(0, "خدمت فالفلاحة"), (1, "الطلب من 1 يناير", "green")]),
   dict(k="steps", at="والطلب ديالها كيتحل", box=WIDE, steps=[["الحلان", "1/1/2027"], ["الأجل", "31/3/2027"]], gap=1.6, check_after=99),
   dict(k="calendar", at="يعني على الخدمة ديال ألفين وستة", box=WIDE, day=31, month=3, sub="2027 · DS agricola"),
   dict(k="warn", text="إلى فاتك الأجل، كيضيع الحق", at="وهاد الأجل ماشي مرن"),
   dict(k="cards", at="شكون عندو الحق؟", box=WIDE, cols=2, cards=[["tractor", "بالمدة", "OTD"], ["calendar", "بلا مدة", "OTI"], ["users", "العائلة", "compartecipanti"], ["home", "الفلاحين الصغار", "51"]], gap=1.2),
   dict(k="vs", at="ورد البال: العمال بلا مدة ديال التعاونيات", box=WIDE,
        right=dict(title="الفيرمة", value="DS", sub="agricola", icon="tractor", color="green"),
        left=dict(title="التعاونيات", value="NASpI", sub="dal 2022", icon="building-factory", color="blue"), gap=1.8),
   dict(k="doc", at="والشروط الأساسية تلاتة", box=DOCB, title="DISOCCUPAZIONE AGRICOLA", rows=DS, focus=0, tag="01"),
   dict(k="big", at="على الأقل مية وجوج", text="102", sub="نهار · فجوج سنين"),
   dict(k="doc", at="والأيام ديال الولادة", box=DOCB, title="DISOCCUPAZIONE AGRICOLA", rows=DS, focus=1, tag="02", done=[0]),
   dict(k="map", view="south", hl=["Puglia"], pins=["Bari"], at="شكون ما عندوش الحق؟", box=BIGMAP),
   P("اللي عندو البيرميسو ديال الخدمة الموسمية", ["worker", "clerk"], [(0, "البيرميسو موسمي"), (1, "ما عندكش الحق", "red")]),
   dict(k="doc", at="شحال كتعطي؟", box=DOCB, title="DISOCCUPAZIONE AGRICOLA", rows=DS, focus=2, tag="03", done=[0, 1]),
   dict(k="bars", at="وللعامل بلا مدة، تلاتين", box=BAR, bars=[["بالمدة", 40, "40%"], ["بلا مدة", 30, "30%"], ["الاقتطاع", 9, "9%"]]),
   dict(k="text", at="وغالبا كتوصل فالصيف", text="الفلوس مرة وحدة · فالصيف عادة"),
   dict(k="icons", at="وزايدة على الفلوس", box=ICO, cols=2, items=[["clock", "البانسيون", "blue"], ["users", "العائلة", "green"]], gap=1.2),
   dict(k="hub", at="كيفاش كتدير الطلب؟", box=HUBB, center=["file-text", "الطلب"],
        items=[["key", "السبيد", "blue"], ["id", "الكارطا", "gold"], ["users", "الباترونا", "green"], ["phone", "الكونطاكت سانتر", "red"]], gap=1.0),
   dict(k="doc", at="ورد البال: الإيبان خاصو", box=DOCB, title="DISOCCUPAZIONE AGRICOLA", rows=DS, focus=3, tag="04", done=[0, 1, 2]),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · التقسيط حتى 96 قسط وتواريخ يناير", src=S_RAT, items=seq([
   dict(k="chapter", num="05", title="التقسيط ديال الضرائب", at=0.2),
   P("الأقساط ديال الضرائب اللي ما تخلصاتش", ["man", "office"], [(0, "عندي كارطيلا"), (1, "من يناير 96 قسط", "green")]),
   dict(k="bars", at="تقدر توصل حتى ستة وتسعين", box=BAR, bars=[["2025-2026", 84, "84"], ["2027-2028", 96, "96"]]),
   dict(k="big", at="يعني تمنية ديال السنين", text="96", sub="قسط · 8 سنين"),
   dict(k="steps", at="وشنو خاصك؟ غير تصرح", box=WIDE, steps=[["حتى 120.000 €", "تصريح"], ["فوق 96", "وراق"], ["فوق 120.000 €", "وراق"]], gap=1.5, check_after=99),
   dict(k="vs", at="والقسط الصغير ما يقدرش", box=WIDE,
        right=dict(title="القسط الصغير", value="50 €", sub="minimo", icon="coin-euro", color="blue"),
        left=dict(title="الخطر", value="8", sub="rate non pagate", icon="alert-triangle", color="red"), gap=1.8),
   dict(k="map", view="north", pins=["Torino"], at="نحسبو مثال من عندنا", box=BIGMAP),
   dict(k="bars", at="بربعة وتمانين قسط، كيخلص تقريبا مية", box=BAR, bars=[["84 قسط", 142.86, "≈ 142,86 €"], ["96 قسط", 125, "125 €"]]),
   dict(k="big", at="يعني تقريبا تمنطاش", text="≈ 18 €", sub="أقل فالشهر · بلا الفوائد"),
   dict(k="bars", at="ومثال آخر: حسن", box=BAR, bars=[["84 قسط", 357.14, "≈ 357 €"], ["96 قسط", 312.5, "312,50 €"]]),
   dict(k="vs", at="ومثال تالت: نادية", box=WIDE,
        right=dict(title="4.000 / 96", value="≈ 41 €", sub="sotto il minimo", icon="x", color="red"),
        left=dict(title="4.000 / 50", value="80", sub="rate max", icon="calculator", color="green"), gap=1.8),
   P("ممكن يكون مزيان تسنا حتى يناير", ["woman", "clerk"], [(0, "نطلب دابا؟"), (1, "سول الكاف قبل", "gold")]),
   dict(k="warn", text="التقسيط فيه الفوائد", at="وردو البال: التقسيط فيه"),
   dict(k="chapter", num="05", title="تواريخ يناير", at="ودابا شي تواريخ ديال يناير"),
   dict(k="steps", at="أولا: الإيزي ديال ألفين", box=WIDE, steps=[["الإيزي القديم", "31/12"], ["الإيزي الجديد", "1/1"], ["الأدي", "31/1"], ["الأسينيو", "28/2"]], gap=1.4, check_after=99),
   dict(k="vs", at="تانيا: البانسيون ديال يناير", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="Poste", icon="mail", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="banca · +3,2%", icon="building-bank", color="blue"), gap=1.6),
   dict(k="calendar", at="تالتا: إلى عندك خدامة", box=WIDE, day=11, month=1, sub="contributi colf · ott-dic"),
   dict(k="map", **MED, route=["Casablanca", "Roma", "plane"], at="رابعا: الكليك داي", box=BIGMAP),
   P("وخامسا: إلى البيرميسو ديالك", ["man", "clerk"], [(0, "كيسالي فمارس"), (1, "جدد دابا", "red")]),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال كامل: الشوماج الفلاحي بالأرقام", src=S_EX, items=seq([
   dict(k="chapter", num="06", title="مثال كامل بالأرقام", at=0.2),
   dict(k="text", at="والأسماء والأرقام من عندنا", text="مثال من عندنا · الحساب تقريبي"),
   dict(k="map", view="south", hl=["Puglia"], pins=["Bari"], at="يوسف، ساكن فبولية", box=BIGMAP),
   P("فألفين وستة وعشرين، خدم", ["farmer", "office"], [(0, "خدمت 120 نهار"), (1, "نحسبو مع بعض", "green")]),
   dict(k="steps", at="الخطوة اللولة: نشوفو الشروط", box=WIDE, steps=[["اللائحة", "elenchi"], ["جوج سنين", "2"], ["الأيام", "160"]], gap=1.5, check_after=99),
   dict(k="bars", at="أربعين نهار فألفين وخمسة", box=BAR, bars=[["2025", 40, "40"], ["2026", 120, "120"], ["المجموع", 160, "160"], ["الشرط", 102, "102"]]),
   dict(k="chapter", num="06", title="الحساب", at="الخطوة التانية: الحساب"),
   dict(k="text", at="مية وعشرين نهار، ضرب ستين", text="120 × 60 € × 40% = 2.880 €"),
   dict(k="vs", at="ومن بعد كيتقطع تسعة فالمية", box=WIDE,
        right=dict(title="قبل الاقتطاع", value="2.880 €", sub="lordo · esempio", icon="calculator", color="blue"),
        left=dict(title="بعد 9%", value="≈ 2.620 €", sub="esempio", icon="wallet", color="green"), gap=1.8),
   dict(k="warn", text="مثال تقريبي · الإينبس هي اللي كتحسب", at="ورد البال: هادا مثال تقريبي"),
   dict(k="icons", at="الخطوة التالتة: الوراق", box=ICO, cols=4, items=[["file-text", "الكود فيسكال", "blue"], ["e-passport", "الباسبور", "gold"], ["receipt", "البوست باغا", "green"], ["building-bank", "الإيبان", "red"]], gap=0.9),
   dict(k="hub", at="الخطوة الرابعة: الطلب", box=HUBB, center=["calendar", "من 1 يناير"],
        items=[["key", "السبيد", "blue"], ["users", "الباترونا", "green"], ["clock", "ما تسناش مارس", "red"]], gap=1.0),
   dict(k="calendar", at="اللي جا نهار الأربعاء", box=WIDE, day=31, month=3, sub="mercoledì · 2027"),
   P("ونصيحة: قبل ما تدير الطلب", ["farmer", "clerk"], [(0, "الأيام مسجلين؟"), (1, "شوف الموقع ديال الإينبس", "gold")]),
   dict(k="steps", at="الخطوة الخامسة: التسنية", box=WIDE, steps=[["الطلب", "1/1-31/3"], ["المراجعة", "INPS"], ["الفلوس", "estate"]], gap=1.5, check_after=99),
   dict(k="map", view="italy", pins=["Roma"], at="فاطمة، ساكنة حدا روما", box=BIGMAP),
   dict(k="vs", at="والفرق بين يوسف وفاطمة", box=WIDE,
        right=dict(title="يوسف · بالمدة", value="40%", sub="−9%", icon="tractor", color="blue"),
        left=dict(title="فاطمة · بلا مدة", value="30%", sub="senza trattenuta", icon="user", color="gold"), gap=1.8),
   dict(k="map", view="north", pins=["Verona"], at="وحميد، جا من المغرب", box=BIGMAP),
   P("حسب المصادر، حميد ما عندوش", ["worker", "clerk"], [(0, "والموسمي؟"), (1, "ما عندوش الحق", "red")]),
   dict(k="steps", at="والأغلاط اللي خاصك تهرب منهم", box=WIDE, bad=True, steps=[["بعد 31/3", "×"], ["إيبان ماشي باسمك", "×"], ["الأيام ما شفتيهمش", "×"], ["الاستقالة", "×"], ["الخلاص لشي واحد", "×"]], gap=1.1, check_after=99),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب: قانون المالية والبانسيونات", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب", at=0.2),
   dict(k="map", view="maroc", pins=["Rabat"], at="الخبر اللول: قانون المالية", box=BIGMAP),
   dict(k="steps", at="مجلس المستشارين صوت عليه", box=WIDE, steps=[["المستشارين", "3/12"], ["النواب", "7/12"], ["الجريدة الرسمية", "BO"], ["التطبيق", "1/1/2027"]], gap=1.4, check_after=99),
   dict(k="bars", at="سبعة وأربعين صوتو نعم", box=BAR, bars=[["نعم", 47, "47"], ["لا", 15, "15"]]),
   dict(k="cards", at="شنو فيه؟ الضريبة على الدخل", box=WIDE, cols=3, cards=[["receipt-tax", "الضريبة على الدخل", "2030"], ["phone", "الديوانة", "smartphone"], ["home", "الدار فالعروبية", "aide"]], gap=1.4),
   P("وشنو كيهمنا حنا اللي ساكنين", ["man", "hijab"], [(0, "وحنا ديال الخارج؟"), (1, "حتى إجراء خاص", "gold")]),
   dict(k="map", **MED, route=["Genova", "Tanger", "ship"], at="يعني الدار والكرا والطوموبيل", box=BIGMAP),
   dict(k="chapter", num="07", title="البانسيونات", at="الخبر التاني، وهو مهم"),
   P("البانسيونات. البرلمان", ["elder", "woman"], [(0, "البانسيون ديالي صغيرة"), (1, "الحد الأدنى غادي يطلع", "green")]),
   dict(k="big", at="غادي يطلع لألف وسبع مية", text="1.700", sub="درهم فالشهر · الحد الأدنى"),
   dict(k="bars", at="يعني اللي كان كياخد ألف درهم", box=BAR, bars=[["قبل", 1000, "1.000 DH"], ["من بعد", 1700, "1.700 DH"]]),
   dict(k="vs", at="والأرملة: إلى كانت هي الوحيدة", box=WIDE,
        right=dict(title="قبل", value="50%", sub="vedova", icon="heart", color="blue"),
        left=dict(title="من بعد", value="100%", sub="sola beneficiaria", icon="heart", color="green"), gap=1.8),
   dict(k="cards", at="وحسب الأرقام اللي تقدمو", box=WIDE, cols=2, cards=[["users", "الحد الأدنى", "557.472"], ["heart", "الأرامل", "431.334"]], gap=1.4),
   dict(k="steps", at="ولكن ردو البال: مجلس المستشارين صوت", box=WIDE, steps=[["المستشارين", "15/12"], ["لجنة النواب", "23/12"], ["التصويت الأخير", "؟"]], gap=1.4, check_after=1),
   P("إذن إلى الواليدين ديالك", ["man", "elder"], [(0, "شنو نقول للواليدة؟"), (1, "تتبع مع الصندوق", "green")]),
   dict(k="chapter", num="07", title="نصائح العطلة", at="ودابا شي نصائح ديال العطلة"),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="الأولى: إلى كنتي فالتجديد", box=BIGMAP),
   dict(k="big", at="تقدر تبقى فالمغرب مية وتمانين", text="180", sub="يوم فالعام · الماتريكولا الإيطالية"),
   dict(k="icons", at="التالتة: الكارطا ديال الكاغط ما كتصلحش", box=ICO, cols=3, items=[["e-passport", "الباسبور", "blue"], ["home", "وراق الدار", "green"], ["id", "الكارطا الوطنية", "gold"]], gap=1.1),
   dict(k="map", view="maroc", pins=["Casablanca"], at="والخامسة: شوف التاريخ", box=BIGMAP),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2),
   P("السؤال اللول، من خديجة", ["hijab", "clerk"], [(0, "نسافر بالكاغط؟"), (1, "لا، الباسبور", "red")]),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="وأصلا، للمغرب خاصك", box=BIGMAP),
   P("السؤال التاني، من يوسف", ["man", "office"], [(0, "سالات فنونبر"), (1, "دير الإلكترونية", "gold")]),
   P("السؤال التالت، من رشيد", ["worker", "clerk"], [(0, "الخطية رخصات؟"), (1, "لا، نفس الثمن", "gold")]),
   P("السؤال الرابع، من سعاد", ["woman", "office"], [(0, "الكوطا 64 دابا؟"), (1, "تسناي القانون", "red")]),
   dict(k="big", at="السؤال الخامس، من عبد الرحيم", text="100 kW", sub="فوق الحد ديال المشروع"),
   P("السؤال السادس، من حسن", ["farmer", "clerk"], [(0, "70 و30 نهار"), (1, "ناقصينك جوج", "red")]),
   dict(k="bars", at="الجواب: سبعين وتلاتين كيعطيو", box=BAR, bars=[["حسن", 100, "100"], ["الشرط", 102, "102"]]),
   P("السؤال الإضافي، من محمد", ["worker", "office"], [(0, "تعاونية ديال الفواكه"), (1, "غالبا النازبي", "gold")]),
   P("السؤال السابع، من فاطمة", ["hijab", "clerk"], [(0, "كل شهر؟"), (1, "لا، مرة وحدة", "green")]),
   dict(k="bars", at="السؤال التامن، من مصطفى", box=BAR, bars=[["6.000 / 96", 62.5, "≈ 62,50 €"], ["القسط الصغير", 50, "50 €"]]),
   P("وسؤال آخر، من مريم", ["girl", "clerk"], [(0, "الإلكترونية للأجانب؟"), (1, "إيه، فالكوموني", "green")]),
   P("السؤال التاسع، من إيمان", ["girl", "elder"], [(0, "الواليد 1.100 درهم"), (1, "يولي 1.700", "green")]),
   dict(k="map", view="maroc", pins=["Fes"], at="خليه يتبع مع الصندوق", box=BIGMAP),
   P("السؤال العاشر، من عبد الله", ["man", "clerk"], [(0, "الميزانية والبيرميسو؟"), (1, "حتى حاجة", "gold")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الخلاصة والتواريخ", src=S_QA, items=seq([
   dict(k="chapter", num="09", title="الخلاصة والتواريخ", at=0.2),
   dict(k="rows", at="الخبر الأول: الكارطا", rows=[
     ("الكارطا ديال الكاغط", "31/12/2027", "الخبر الأول: الكارطا"),
     ("التأجيلات", "2028 · 2027", "الخبر التاني: الديكري"),
     ("الميزانية", "27-29/12", "الخبر التالت: الميزانية"),
     ("الشوماج الفلاحي", "1/1 - 31/3", "الخبر الرابع: الشوماج"),
     ("التقسيط", "96 · 50 €", "الخبر الخامس: التقسيط"),
   ]),
   dict(k="map", view="south", hl=["Puglia"], pins=["Bari"], at="والمثال ديال يوسف فبولية", box=BIGMAP),
   dict(k="map", view="maroc", pins=["Rabat"], at="ومن المغرب: قانون المالية من", box=BIGMAP),
   dict(k="steps", at="والتواريخ بالترتيب", box=WIDE, steps=[
     ["الشيوخ", "27-29/12"], ["الماماوات", "31/12"], ["الإيزي الجديد", "1/1"], ["البانسيون", "4-5/1"]], gap=1.5, check_after=99),
   dict(k="steps", at="حداش يناير: الكونتريبوطي", box=WIDE, steps=[["الخدامة", "11/1"], ["الكليك داي", "12/1"], ["الأدي", "31/1"], ["الفلاحة", "31/3"]], gap=1.5, check_after=99),
   dict(k="hub", at="وتلاتة ديال النصائح", box=HUBB, center=["clipboard-check", "3 نصائح"],
        items=[["id", "الكارطا الإلكترونية", "blue"], ["tractor", "الطلب فيناير", "green"], ["alert-triangle", "تسنا القانون", "red"]], gap=1.4),
   P("إلى بغيتي ترجع لهاد", ["hijab", "farmer"], [(0, "سيفي الفيديو"), (1, "وصيفطو", "green")]),
   dict(k="cta", at="ابوني فالقناة، كل", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="text", at="ونفكركم: كل رقم", text="جوج مصادر لكل رقم · المصادر فالوصف"),
   dict(k="map", **MED, route=["Bari", "Casablanca", "plane"], at="ونتا، شنو أكثر", box=BIGMAP),
 ])),
]

THUMB = dict(
  title=[("الكارطا ديال الكاغط", (236, 196, 96)), "صالحة حتى آخر", "والشوماج ديال الفلاحة"],
  num="2027", numsub="غير فإيطاليا، ماشي للسفر",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
