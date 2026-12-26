import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-26.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-26-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-26-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_SC = "MIM nota prot. 222952 del 22/12/2026 · Orizzonte Scuola 23/12/2026 · Studenti.it 23/12 · Tecnica della Scuola 22/12"
S_SA = "Regione Lombardia (saldi 2027) · Regione Siciliana · Money.it 30/11/2026 · Studenti.it 21/12/2026"
S_MAN = "Il Post 22/12/2026 · Notizie.it 24/12/2026 · Quotidiano.net 22/12 · NON ancora legge"
S_PEN = "QuiFinanza (cedolino gennaio 2027) · Ticonsiglio 20/12/2026 · Trend Online 21/12 · calcoli nostri"
S_GEN = "INPS · Min. Lavoro circ. 7185/2026 · Edotto 1/12/2026 · D.Lgs. 83/2026 · calcoli nostri"
S_EX = "MIM nota 222952/2026 · Orizzonte Scuola 23/12/2026 · esempio di fantasia"
S_MAR = "Le Matin 23/12/2026 · APA 23/12 · Le360 24/12 · Mediaterranee 23/12 · Hespress FR 15/12"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
SC = ["ISCRIZIONI 2027/2028", "DAL 12/1 ORE 8 AL 16/2 ORE 20", "PIATTAFORMA UNICA · SPID / CIE", "INFANZIA: MODULO CARTACEO"]
CED = ["CEDOLINO GENNAIO 2027", "RIVALUTAZIONE +3,2%", "CONGUAGLIO IRPEF", "IMPORTO NETTO"]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · التسجيل فالمدرسة 2027/2028", src=S_SC, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="السبت 26 دجنبر 2026"),
   P(0.6, ["hijab", "man", "child"], [(0, "ولدنا غادي يقرا؟"), (1, "التسجيل من 12 يناير", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["school", "المدرسة", "12/1"], ["shopping-cart", "الصولد", "5/1"], ["scale", "الميزانية", "Senato"],
     ["wallet", "البانسيون", "+3,2%"], ["calendar", "تواريخ يناير", "2027"], ["world", "المغرب", "1.700 DH"]], gap=1.8),
   dict(k="map", view="north", pins=["Bergamo"], at="وفالفصل السادس، غادي نديرو", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["file-text", "المصادر فالوصف", "green"], ["users", "الباترونا", "blue"]], gap=0.8),
   dict(k="chapter", num="01", title="التسجيل فالمدرسة", at="الخبر الأول: التسجيل فالمدرسة"),
   P("عندك ولد غادي يدخل للمدرسة", ["woman", "child"], [(0, "شتنبر الجاي؟"), (1, "التسجيل فيناير", "green")]),
   dict(k="map", view="italy", pins=["Roma"], at="وزارة التعليم خرجات نوطة", box=BIGMAP),
   dict(k="doc", at="الطلبات كيتحلو من تمنية", box=DOCB, title="ISCRIZIONI A.S. 2027/2028", rows=SC, focus=1, tag="01"),
   dict(k="steps", at="باقي سبعطاش يوم", box=WIDE, steps=[["اليوم", "26/12"], ["الحلان", "12/1"], ["الأجل", "16/2"]], gap=1.4, check_after=99),
   dict(k="doc", at="والطلب كيتدار أونلاين", box=DOCB, title="ISCRIZIONI A.S. 2027/2028", rows=SC, focus=2, tag="02", done=[1]),
   dict(k="icons", at="وباش تدخل ليها، خاصك", box=ICO, cols=4, items=[["key", "السبيد", "blue"], ["id", "الكارطا الإلكترونية", "green"], ["credit-card", "CNS", "gold"], ["world", "eIDAS", "red"]], gap=0.9),
   dict(k="cards", at="شكون اللي كيتسجل أونلاين؟", box=WIDE, cols=3, cards=[["school", "الابتدائي", "1ª"], ["school", "الإعدادي", "1ª"], ["school", "الثانوي", "1ª"]], gap=1.2),
   dict(k="doc", at="أما الماترنيل،", box=DOCB, title="ISCRIZIONI A.S. 2027/2028", rows=SC, focus=3, tag="03", done=[1, 2]),
   P("إلى ما عندكش السبيد ولا", ["man", "clerk"], [(0, "ما عنديش السبيد"), (1, "السيكريطاريا كتعاونك", "green")]),
   dict(k="hub", at="وقبل ما تختار، كاين موقع", box=HUBB, center=["school", "قبل وبعد الطلب"],
        items=[["file-text", "Scuola in Chiaro", "blue"], ["mail", "الإيميل", "gold"], ["phone", "App IO", "green"]], gap=1.0),
   dict(k="text", at="الطلبات الأخرى كيطيحو", text="مدرسة وحدة قبلات · الطلبات الأخرى كيطيحو"),
   dict(k="vs", at="وإلى الولد عندو إعاقة", box=WIDE,
        right=dict(title="قبل", value="ASL", sub="certificazione", icon="building-hospital", color="blue"),
        left=dict(title="من 1/1/2027", value="INPS", sub="anche", icon="file-certificate", color="green"), gap=1.6),
   dict(k="text", at="وغادي نرجعو لهاد الموضوع", text="الفصل 06 · مثال كامل بالأعمار"),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · الصولد ديال الشتا 2027", src=S_SA, items=seq([
   dict(k="chapter", num="02", title="الصولد ديال الشتا", at=0.2),
   dict(k="calendar", at="الصولد كيبداو نهار التلاتا", box=WIDE, day=5, month=1, sub="2027 · saldi invernali"),
   P("علاش خمسة؟", ["woman", "office"], [(0, "علاش ماشي 2 يناير؟"), (1, "قبل العيد ديال 6", "gold")]),
   dict(k="map", view="north", hl=["Valle d'Aosta"], pins=[], at="والجهة اللي كتبدا قبل", box=BIGMAP),
   dict(k="map", view="north", hl=["Trentino-Alto Adige"], pins=[], at="وفالإقليم ديال ترينتو", box=BIGMAP),
   dict(k="bars", at="مثلا فلومبارديا، من خمسة", box=BAR, bars=[["لاتسيو", 55, "1/3"], ["لومبارديا", 59, "5/3"], ["صقلية", 69, "15/3"]]),
   dict(k="chapter", num="02", title="الحقوق ديالك", at="ودابا الحقوق ديالك فالصولد"),
   dict(k="cards", at="الحق الأول: المحل خاصو", box=WIDE, cols=2, cards=[["receipt", "الثمن الأصلي", "prezzo"], ["percentage", "التخفيض", "%"]], gap=1.4),
   dict(k="text", at="جاكيطة كانت بمية وعشرين", text="120 € − 30% = 84 €"),
   P("حسبها بوحدك قبل", ["hijab", "office"], [(0, "84 أورو؟"), (1, "حسبتها، صحيح", "green")]),
   dict(k="vs", at="الحق التاني: الثمن الأصلي", box=WIDE,
        right=dict(title="ماشي أي ثمن", value="?", sub="prezzo alto", icon="x", color="red"),
        left=dict(title="أرخص ثمن", value="30", sub="giorni prima", icon="calendar", color="green"), gap=1.6),
   dict(k="bars", at="صباط كان بستين", box=BAR, bars=[["نونبر", 60, "60 €"], ["دجنبر", 80, "80 €"], ["الصولد", 60, "60 €"]]),
   dict(k="warn", text="هادا ماشي تخفيض حقيقي", at="هادا ماشي تخفيض حقيقي"),
   dict(k="hub", at="الحق التالت: إلى شريتي", box=HUBB, center=["shield-check", "فيها عيب"],
        items=[["tool", "التبديل", "blue"], ["cash", "الفلوس", "green"], ["receipt", "التيكي", "gold"], ["calendar", "جوج سنين", "red"]], gap=1.0),
   P("ولكن ردو البال: إلى السلعة", ["man", "clerk"], [(0, "بدلت رأيي"), (1, "على حساب المحل", "red")]),
   dict(k="vs", at="الحق الرابع: إلى شريتي أونلاين", box=WIDE,
        right=dict(title="الحانوت", value="—", sub="regole del negozio", icon="building-store", color="gold"),
        left=dict(title="أونلاين", value="14", sub="giorni · recesso", icon="truck", color="green"), gap=1.6),
   dict(k="map", view="north", hl=["Lombardia"], pins=["Milano"], at="وكل هاد الحقوق كتبقى", box=BIGMAP),
   dict(k="steps", at="دير لائحة ديال الحوايج", box=WIDE, steps=[["اللائحة", "lista"], ["قارن", "2 negozi"], ["التيكي", "foto"]], gap=1.4, check_after=99),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · الميزانية 2027: التصويت الأخير", src=S_MAN, items=seq([
   dict(k="chapter", num="03", title="الميزانية عند الشيوخ", at=0.2),
   dict(k="bars", at="بميتين وعشرة نعم", box=BAR, bars=[["نعم", 210, "210"], ["لا", 139, "139"]]),
   dict(k="map", view="italy", pins=["Roma"], at="ودابا الملف عند مجلس الشيوخ", box=BIGMAP),
   dict(k="steps", at="حسب البرنامج اللي تنشر", box=WIDE, steps=[["اللجنة", "27/12"], ["القاعة", "28/12"], ["الثقة والتصويت", "29/12"], ["الأجل", "31/12"]], gap=1.3, check_after=99),
   dict(k="text", at="كاين اللي كيسميوه التسيير المؤقت", text="التسيير المؤقت: حتى 4 شهور"),
   P("إلى مجلس الشيوخ بدل حتى كلمة", ["man", "office"], [(0, "وإلى بدلو شي حاجة؟"), (1, "كترجع للنواب", "gold")]),
   dict(k="warn", text="باقي مشروع، ماشي قانون", at="والصحافة كتسنى الموافقة"),
   dict(k="chapter", num="03", title="شنو فيها؟", at="شنو فيها اللي كيهمنا؟"),
   dict(k="bars", at="النقطة اللولة، الضريبة على الدخل", box=BAR, bars=[["دابا", 43, "43%"], ["المشروع", 33, "33%"]]),
   P("واللي الدخل ديالو تحت خمسين", ["worker", "office"], [(0, "دخلي 30.000"), (1, "ما كيتبدل والو", "red")]),
   dict(k="vs", at="النقطة التانية، البونوس", box=WIDE,
        right=dict(title="دابا", value="60 €", sub="al mese", icon="heart", color="blue"),
        left=dict(title="مشروع 2027", value="100 €", sub="al mese", icon="trending-up", color="green"), gap=1.8),
   dict(k="bars", at="النقطة التالتة، الريجيم", box=BAR, bars=[["دابا", 85000, "85.000 €"], ["المشروع", 100000, "100.000 €"]]),
   dict(k="cards", at="النقطة الرابعة، الكوطا", box=WIDE, cols=2, cards=[["clock", "الكوطا", "64"], ["car", "البولو", "1 auto"]], gap=1.6),
   dict(k="calendar", at="فهادا قانون ديال دابا", box=WIDE, day=31, month=12, sub="bonus mamme 2026"),
   P("إلى كنتي خدامة، وعندك", ["hijab", "child"], [(0, "باقي 5 أيام؟"), (1, "دير الطلب دابا", "green")]),
   dict(k="text", at="واش فالميزانية شي إجراء", text="حتى إجراء خاص بالبيرميسو ما لقيناه"),
   dict(k="vs", at="والسؤال اللي كيطرحو بزاف", box=WIDE,
        right=dict(title="البونوس ديال دابا", value="2026", sub="subito", icon="check", color="green"),
        left=dict(title="الجديد", value="2027", sub="aspetta la GU", icon="clock", color="gold"), gap=1.6),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · البانسيون ديال يناير 2027", src=S_PEN, items=seq([
   dict(k="chapter", num="04", title="البانسيون ديال يناير", at=0.2),
   P("إلى عندك بانسيون من الإينبس", ["elder", "woman"], [(0, "إمتى كتخلص؟"), (1, "4 و5 يناير", "green")]),
   dict(k="vs", at="فالبوسطا كتوصل نهار", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="lunedì · Poste", icon="mail", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="martedì · banca", icon="building-bank", color="blue"), gap=1.6),
   dict(k="big", at="الزيادة المؤقتة ديال ألفين", text="+3,2%", sub="مؤقتة · 2027"),
   dict(k="doc", at="حسب الديكري اللي تنشر", box=DOCB, title="PENSIONE GENNAIO 2027", rows=CED, focus=1, tag="01"),
   dict(k="text", at="والزيادة كاملة كتكون", text="الزيادة كاملة حتى 4 × الحد الأدنى ≈ 2.447 €"),
   dict(k="map", view="north", pins=["Torino"], at="نحسبو مثال من عندنا: بانسيون", box=BIGMAP),
   dict(k="bars", at="ديال تمن مية أورو فالشهر", box=BAR, bars=[["800 €", 25.6, "+25,60 €"], ["1.200 €", 38.4, "+38,40 €"]]),
   dict(k="big", at="والحد الأدنى ديال البانسيون، حسب", text="≈ 631 €", sub="الحد الأدنى · حساب تقريبي"),
   dict(k="map", view="south", pins=["Napoli"], at="ومثال تالت: الواليد", box=BIGMAP),
   dict(k="bars", at="الزيادة ديال جوج تقريبا", box=BAR, bars=[["700 €", 22.4, "+22,40 €"], ["650 €", 20.8, "+20,80 €"], ["المجموع", 43.2, "+43,20 €"]]),
   dict(k="big", at="مع الشهر التلطاش", text="≈ 561 €", sub="فالعام · 13 شهر"),
   dict(k="doc", at="فيها حتى الحسابات ديال الضرائب", box=DOCB, title="PENSIONE GENNAIO 2027", rows=CED, focus=2, tag="02", done=[1]),
   dict(k="steps", at="الإينبس كترجع ليك الفرق", box=WIDE, steps=[["كثار", "rimborso 1/2027"], ["قلال", "1-2/2027"], ["تحت 18.000 €", "11 rate"]], gap=1.4, check_after=99),
   P("ما تقلقش ديريكت", ["elder", "office"], [(0, "علاش ناقصة؟"), (1, "شوف الشيدولينو", "gold")]),
   dict(k="doc", at="فيها كل سطر", box=DOCB, title="PENSIONE GENNAIO 2027", rows=CED, focus=3, tag="03", done=[1, 2]),
   dict(k="hub", at="ونصيحة للي كيعاون الواليدين", box=HUBB, center=["users", "عاون الواليدين"],
        items=[["key", "السبيد", "blue"], ["phone", "الأبليكاسيون", "green"], ["users", "الباترونا", "gold"], ["calendar", "قبل 4/1", "red"]], gap=1.0),
   dict(k="map", **MED, pins=["Roma", "Casablanca"], at="إلى الواليدين عايشين فالمغرب", box=BIGMAP),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · التواريخ المهمة ديال يناير", src=S_GEN, items=seq([
   dict(k="chapter", num="05", title="تواريخ يناير", at=0.2),
   dict(k="calendar", at="واحد وتلاتين دجنبر: آخر نهار", box=WIDE, day=31, month=12, sub="bonus mamme · ISEE 2026"),
   dict(k="steps", at="من واحد يناير، تقدر دير", box=WIDE, steps=[["الإيزي الجديد", "1/1"], ["الأدي", "31/1"], ["الأسينيو", "28/2"]], gap=1.4, check_after=99),
   dict(k="cards", at="والإيزي الجديد كيتحسب", box=WIDE, cols=2, cards=[["report-money", "المداخيل", "2025"], ["building-bank", "الكونطو", "31/12/2025"]], gap=1.4),
   dict(k="icons", at="إذن وجد من دابا", box=ICO, cols=4, items=[["id", "الكارطا", "blue"], ["file-text", "الكود فيسكال", "gold"], ["receipt", "السي أو", "green"], ["home", "الكرا", "red"]], gap=0.9),
   dict(k="map", **MED, pins=["Casablanca"], at="الدار ولا الكونطو اللي عندك فالمغرب", box=BIGMAP),
   dict(k="calendar", at="حداش يناير: آخر نهار", box=WIDE, day=11, month=1, sub="contributi colf · ott-dic"),
   P("حيت عشرة يناير جا نهار الحد", ["woman", "elder"], [(0, "الخدامة ديالي"), (1, "خلص قبل 11", "gold")]),
   dict(k="steps", at="تناش يناير: الحلان", box=WIDE, steps=[["الفلاحة", "12/1"], ["السياحة", "9/2"], ["غير موسمي", "16/2"], ["الديور", "18/2"]], gap=1.3, check_after=99),
   dict(k="warn", text="الطلب كيديرو المعلم · ما كيتشراش", at="ورد البال: الطلب ديال الديكري"),
   dict(k="calendar", at="وواحد وتلاتين مارس", box=WIDE, day=31, month=3, sub="DS agricola 2026"),
   dict(k="big", at="يقدر يوصل حتى ستة وتسعين", text="96", sub="قسط · حتى 120.000 €"),
   P("وما تنساش البيرميسو", ["man", "clerk"], [(0, "كيسالي 25 مارس"), (1, "كان الأجل البارح", "red")]),
   dict(k="vs", at="نحسبو مثال: إلى البيرميسو", box=WIDE,
        right=dict(title="كيسالي", value="25/3", sub="2027", icon="id", color="blue"),
        left=dict(title="ناقص 90 يوم", value="25/12", sub="2026", icon="calendar", color="red"), gap=1.6),
   dict(k="icons", at="ولكن وجد الوراق من دابا", box=ICO, cols=4, items=[["e-passport", "الباسبور", "blue"], ["briefcase", "الكونطرا", "gold"], ["receipt", "البوست باغا", "green"], ["home", "الكرا", "red"]], gap=0.9),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="وإلى كنتي باغي تمشي للمغرب", box=BIGMAP),
   dict(k="text", at="ونصيحة: دير هاد التواريخ", text="التواريخ فالتيليفون · تذكير قبل بجوج أيام"),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال كامل: 3 ولاد و3 تسجيلات", src=S_EX, items=seq([
   dict(k="chapter", num="06", title="مثال كامل", at=0.2),
   dict(k="map", view="north", pins=["Bergamo"], at="كريم ونادية، ساكنين", box=BIGMAP),
   dict(k="cards", at="ياسين، تزاد نهار", box=WIDE, cols=3, cards=[["user", "ياسين", "10/1/2014"], ["user", "آدم", "15/3/2021"], ["heart", "لينا", "20/2/2024"]], gap=1.8),
   dict(k="chapter", num="06", title="الأعمار", at="الخطوة اللولة: نشوفو الأعمار"),
   dict(k="calendar", at="القاعدة ديال الابتدائي", box=WIDE, day=31, month=12, sub="2027 · 6 anni"),
   P("آدم كيكمل ستة سنين", ["man", "child"], [(0, "آدم للابتدائي؟"), (1, "إيه، خاصو يتسجل", "green")]),
   dict(k="vs", at="واللي كيكمل ستة سنين من واحد", box=WIDE,
        right=dict(title="حتى 30/4/2028", value="إيه", sub="anticipo", icon="calendar", color="green"),
        left=dict(title="من بعد 30/4", value="لا", sub="no", icon="x", color="red"), gap=1.6),
   dict(k="vs", at="والقاعدة ديال الماترنيل", box=WIDE,
        right=dict(title="3 سنين", value="31/12/2027", sub="infanzia", icon="calendar", color="green"),
        left=dict(title="قبل الوقت", value="30/4/2028", sub="se ci sono posti", icon="alert-triangle", color="gold"), gap=1.6),
   P("ولينا كتكمل تلت سنين", ["hijab", "child"], [(0, "لينا للماترنيل؟"), (1, "إيه، بالورقة", "green")]),
   dict(k="chapter", num="06", title="نختارو المدارس", at="الخطوة التانية: نختارو"),
   dict(k="bars", at="كاين بزاف ديال الأنظمة", box=BAR, bars=[["24", 24, "24h"], ["27", 27, "27h"], ["30", 30, "30h"], ["الوقت الكامل", 40, "40h"]]),
   dict(k="bars", at="وفالماترنيل، خمسة وعشرين", box=BAR, bars=[["الصباح", 25, "25h"], ["عادي", 40, "40h"], ["حتى", 50, "50h"]]),
   dict(k="chapter", num="06", title="الطلب", at="الخطوة التالتة: الطلب"),
   dict(k="steps", at="المدرسة اللي بغا هي اللولة", box=WIDE, steps=[["المدرسة 1", "scelta"], ["المدرسة 2", "subordine"], ["المدرسة 3", "subordine"]], gap=1.3, check_after=99),
   P("ولينا، نادية كتعمر الورقة", ["woman", "clerk"], [(0, "الورقة ديال لينا"), (1, "عطيها للمدرسة", "green")]),
   dict(k="calendar", at="الاختيار ديال النشاط البديل", box=WIDE, day=24, month=5, sub="24/5 - 30/6/2027 · alternativa IRC"),
   dict(k="hub", at="الخطوة الرابعة: إلى كانت", box=HUBB, center=["school", "المعايير"],
        items=[["home", "القرب من الدار", "blue"], ["briefcase", "الخدمة ديال الواليدين", "gold"], ["x", "الوقت ديال الطلب", "red"]], gap=1.0),
   dict(k="cards", at="وياسين؟ هو فالتالتة", box=WIDE, cols=2, cards=[["school", "ليسي تكنولوجي", "tecnico"], ["tool", "ليسي مهني", "professionale"]], gap=1.4),
   dict(k="steps", at="والأغلاط اللي خاصك تهرب", box=WIDE, bad=True, steps=[["الأيام الأخيرة", "×"], ["الماترنيل أونلاين", "×"], ["مدرسة وحدة", "×"], ["الإيميل", "×"]], gap=1.1, check_after=99),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب: البانسيون 1.700 درهم", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب", at=0.2),
   dict(k="map", view="maroc", pins=["Rabat"], at="نهار الأربعاء تلاتة وعشرين", box=BIGMAP),
   dict(k="steps", at="ومجلس المستشارين كان صوت", box=WIDE, steps=[["المستشارين", "15/12"], ["النواب", "23/12"], ["التطبيق", "1/1/2027"]], gap=1.4, check_after=99),
   P("النقطة اللولة: الحد الأدنى", ["elder", "woman"], [(0, "البانسيون ديالي صغيرة"), (1, "1.700 درهم من يناير", "green")]),
   dict(k="big", at="غادي يولي ألف وسبع مية درهم فالشهر", text="1.700", sub="درهم فالشهر · من 1/1/2027"),
   dict(k="bars", at="قبل، الحد الأدنى كان", box=BAR, bars=[["الخاص قبل", 1000, "1.000 DH"], ["العام قبل", 1500, "1.500 DH"], ["من بعد", 1700, "1.700 DH"]]),
   dict(k="text", at="والشرط: على الأقل خمسة", text="الشرط: 5 سنين ديال الخدمة الفعلية"),
   dict(k="vs", at="النقطة التانية: الأرملة", box=WIDE,
        right=dict(title="قبل", value="50%", sub="vedova", icon="heart", color="blue"),
        left=dict(title="من بعد", value="100%", sub="sola beneficiaria", icon="heart", color="green"), gap=1.8),
   dict(k="text", at="الزوج كان كياخد ألفين", text="2.000 DH: قبل 1.000 · دابا 2.000"),
   dict(k="cards", at="وحسب الأرقام اللي تقدمو", box=WIDE, cols=2, cards=[["users", "الحد الأدنى", "557.472"], ["heart", "الأرامل", "431.334"]], gap=1.4),
   dict(k="big", at="والتكلفة تقريبا عشرة مليار", text="10,6", sub="مليار درهم · 2027"),
   P("وواش خاص الواليدين يديرو", ["man", "elder"], [(0, "نديرو طلب؟"), (1, "كتتراجع بوحدها", "green")]),
   dict(k="warn", text="3.000 درهم ف2031: هدف، ماشي قانون", at="ولكن هادا هدف، ماشي قانون"),
   dict(k="map", **MED, pins=["Bologna", "Fes"], at="وعايش معاك فإيطاليا", box=BIGMAP),
   dict(k="chapter", num="07", title="قانون المالية", at="الخبر التاني: قانون المالية"),
   dict(k="vs", at="ونفكركم: البانسيونات ديال الإينبس", box=WIDE,
        right=dict(title="إيطاليا", value="INPS", sub="pensione", icon="building-bank", color="blue"),
        left=dict(title="المغرب", value="CNSS · CMR", sub="RCAR", icon="building-bank", color="green"), gap=1.6),
   dict(k="chapter", num="07", title="نصائح العطلة", at="ودابا نصائح العطلة"),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="الأولى: إلى البيرميسو ديالك", box=BIGMAP),
   dict(k="big", at="تقدر تبقى فالمغرب مية وتمانين", text="180", sub="يوم فالعام · الماتريكولا الإيطالية"),
   dict(k="icons", at="التالتة: الكارطا ديال الكاغط", box=ICO, cols=3, items=[["e-passport", "الباسبور", "blue"], ["home", "وراق الدار", "green"], ["key", "السبيد", "gold"]], gap=1.1),
   dict(k="map", view="maroc", pins=["Casablanca"], at="والخامسة: إلى غادي تكون", box=BIGMAP),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2),
   P("السؤال اللول، من خديجة", ["hijab", "clerk"], [(0, "تزاد فماي 2022"), (1, "عام آخر فالماترنيل", "gold")]),
   dict(k="map", view="north", pins=["Torino"], at="كيكمل ستة سنين فماي", box=BIGMAP),
   P("السؤال التاني، من يوسف", ["man", "office"], [(0, "ما عنديش السبيد"), (1, "سير للسيكريطاريا", "green")]),
   P("السؤال التالت، من سعاد", ["woman", "clerk"], [(0, "اللول عندو الأولوية؟"), (1, "لا", "red")]),
   P("السؤال الرابع، من رشيد", ["worker", "office"], [(0, "الماترنيل فأونيكا؟"), (1, "لا، بالورقة", "gold")]),
   dict(k="map", view="italy", hl=["Lazio"], pins=["Roma"], at="السؤال الخامس، من حسن", box=BIGMAP),
   P("السؤال السادس، من فاطمة", ["hijab", "clerk"], [(0, "سروال ما عجبنيش"), (1, "على حساب المحل", "gold")]),
   dict(k="bars", at="السؤال السابع، من عبد الله", box=BAR, bars=[["قبل", 1000, "1.000 €"], ["من بعد", 1032, "≈ 1.032 €"]]),
   P("السؤال التامن، من مريم", ["girl", "elder"], [(0, "علاش ناقصة؟"), (1, "الحساب ديال الضرائب", "gold")]),
   P("السؤال التاسع، من إيمان", ["girl", "elder"], [(0, "1.100 درهم"), (1, "تولي 1.700", "green")]),
   dict(k="calendar", at="السؤال العاشر، من محمد", box=WIDE, day=29, month=12, sub="Senato · voto finale atteso"),
   P("السؤال الحاداش، من نادية", ["woman", "child"], [(0, "باقي الوقت؟"), (1, "حتى 31 دجنبر", "green")]),
   P("وسؤال آخر، من عزيز", ["man", "clerk"], [(0, "التلفزة ناقص 50%؟"), (1, "شوف الثمن الأصلي", "gold")]),
   P("السؤال التناش، من سلمى", ["woman", "student"], [(0, "باغي ليسي"), (1, "النصيحة ماشي ملزمة", "green")]),
   dict(k="map", view="south", pins=["Napoli"], at="والسؤال الأخير، من كمال", box=BIGMAP),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الخلاصة والتواريخ", src=S_QA, items=seq([
   dict(k="chapter", num="09", title="الخلاصة والتواريخ", at=0.2),
   dict(k="rows", at="الخبر الأول: التسجيل", rows=[
     ("التسجيل فالمدرسة", "12/1 - 16/2", "الخبر الأول: التسجيل"),
     ("الصولد", "5/1", "الخبر التاني: الصولد"),
     ("الميزانية", "29/12", "الخبر التالت: الميزانية"),
     ("البانسيون", "4-5/1 · +3,2%", "الخبر الرابع: البانسيون"),
     ("المغرب", "1.700 DH", "ومن المغرب: الحد الأدنى"),
   ]),
   dict(k="map", view="north", pins=["Bergamo"], at="والمثال ديال كريم ونادية", box=BIGMAP),
   dict(k="steps", at="والتواريخ بالترتيب", box=WIDE, steps=[
     ["الميزانية", "29/12"], ["الماماوات", "31/12"], ["الإيزي الجديد", "1/1"], ["البانسيون", "4-5/1"]], gap=1.5, check_after=99),
   dict(k="steps", at="خمسة يناير، الصولد", box=WIDE, steps=[["الصولد", "5/1"], ["الخدامة", "11/1"], ["المدرسة", "12/1"], ["الأدي", "31/1"], ["آخر أجل", "16/2"]], gap=1.3, check_after=99),
   dict(k="hub", at="وتلاتة ديال النصائح", box=HUBB, center=["clipboard-check", "3 نصائح"],
        items=[["key", "السبيد قبل 12/1", "blue"], ["calculator", "حسب فالصولد", "green"], ["users", "الشيدولينو", "gold"]], gap=1.4),
   dict(k="icons", at="وهادي لائحة صغيرة ديال الوراق", box=ICO, cols=4, items=[["key", "السبيد", "blue"], ["file-text", "الكود فيسكال", "gold"], ["file-certificate", "الإيزي", "green"], ["wallet", "الشيدولينو", "red"]], gap=0.9),
   P("إلى بغيتي ترجع لهاد", ["hijab", "child"], [(0, "سيفي الفيديو"), (1, "وصيفطو", "green")]),
   dict(k="cta", at="ابوني فالقناة، كل", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="text", at="ونفكركم: كل رقم", text="جوج مصادر لكل رقم · المصادر فالوصف"),
   dict(k="map", **MED, route=["Bergamo", "Casablanca", "plane"], at="وفالنشرة الجاية، غادي", box=BIGMAP),
 ])),
]

THUMB = dict(
  title=[("التسجيل فالمدرسة", (236, 196, 96)), "من 12 يناير", "والصولد والبانسيون"],
  num="12/1", numsub="حتى 16 فبراير · أونلاين",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
