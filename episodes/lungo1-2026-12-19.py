import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-19.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-19-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-19-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_TAX = "L. 199/2025 c. 10-11 · AdE circ. 2/E 2026 · ticonsiglio 10/12/2026 · PMI.it 26/11 · Fanpage 24/11 · calcoli nostri"
S_MAN = "Agimeg 17/12/2026 · ilPoliticoWeb 18/12 · Sky TG24 17/12 · Tgcom24 19/12 · NON ancora legge"
S_PEN = "ascuolaoggi 19/12/2026 · ticonsiglio 8/12 · ANAP 25/11 · DM MEF, GU n. 274/2026 · calcoli nostri"
S_PAY = "ddl Bilancio 2027 artt. 6-8 · PMI.it 26/11/2026 · Fanpage 24/11 · ticonsiglio 10/12 · HospitalityBusiness 3/11"
S_ENE = "Switcho 9/12/2026 · PMI.it 17/12 · Sky TG24 18/12 · ARERA del. 397/2026 · DL 207/2026"
S_AGE = "INPS · AGI 20/10 · InformazioneFiscale · registro 16-18/12 · D.Lgs. 83/2026 · Min. Lavoro circ. 7185"
S_CASE = "Famiglia di fantasia · calcoli nostri · fonti dei capitoli 01-04"
S_MAR = "Bladi 12/12 e 8/12/2026 · Bank Al-Maghrib 15/12 · Hespress 1/12 · CNRST · Le Matin 24/11 (NARSA)"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
BP = ["MAGGIORAZIONE NOTTURNA", "IMPOSTA SOSTITUTIVA 15%", "IRPEF", "NETTO"]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · ضريبة الليل والعيد", src=S_TAX, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="السبت 19 دجنبر 2026"),
   P(0.6, ["worker", "hijab", "elder"], [(0, "خدام فالليل"), (2, "والبانسيون ديالي؟", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["clock", "الليل والعيد", "15%"], ["scale", "الميزانية", "21-22/12"], ["user", "البانسيون", "4-5/1"],
     ["report-money", "الخلاص 2027", "busta paga"], ["flame", "الغاز والآجال", "31/12"], ["world", "المغرب", "DH · CNRST"]], gap=2.4),
   dict(k="map", view="north", pins=["Bergamo"], labels=False, at="ومن بعد، مثال عملي", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="ومن المغرب، الأورو", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["file-text", "المصادر", "green"], ["receipt-tax", "الكاف", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="ضريبة الليل والعيد", at="الخبر الأول: الزيادات"),
   dict(k="hub", at="بزاف ديال المغاربة فإيطاليا", box=HUBB, center=["clock", "التورنو"],
        items=[["building-factory", "المعامل", "blue"], ["building-hospital", "الكلينيكات", "green"], ["truck", "النقل", "gold"], ["key", "الحراسة", "red"]], gap=0.9),
   P("هاد الناس، ملي كيخدمو", ["worker", "office"], [(0, "خدمت نهار العيد"), (1, "عندك زيادة", "green")]),
   dict(k="vs", at="هاد العام، هاد الزيادات", box=WIDE,
        right=dict(title="عادي", value="IRPEF", sub="23% · 33% · 43%", icon="receipt-tax", color="red"),
        left=dict(title="الزيادات", value="15%", sub="imposta sostitutiva 2026", icon="percentage", color="green"), gap=1.5),
   dict(k="rows", at="شكون اللي كيستافد؟", rows=[
     ("القطاع", "privato", "شكون اللي كيستافد؟"), ("الدخل من الخدمة", "≤ 40.000 €", "شكون اللي كيستافد؟"), ("السقف فالعام", "1.500 €", "والسقف هو")]),
   dict(k="icons", at="شنو اللي داخل؟", box=ICO, cols=3, items=[
     ["clock", "الليل", "blue"], ["calendar", "العيد والراحة", "green"], ["users", "التورنو", "gold"]], gap=1.4),
   dict(k="vs", at="والساعات الزايدة اللي كتخدمها", box=WIDE,
        right=dict(title="فالليل والعيد", value="15%", sub="straordinario notturno / festivo", icon="clock", color="green"),
        left=dict(title="عادية فالنهار", value="IRPEF", sub="straordinario feriale diurno", icon="x", color="red"), gap=2.5),
   dict(k="cards", at="وشكون اللي خارج؟", box=WIDE, cols=2, cards=[
     ["building-store", "الريسطورات والسياحة", "altra misura"], ["building-bank", "الدولة", "regole diverse"]], gap=1.5),
   dict(k="steps", at="والمزيان: ما كاين حتى طلب", box=WIDE, steps=[
     ["بلا طلب", "0"], ["فالبوستا باغا", "auto"], ["التنازل بالكتابة", "opz."]], gap=1.8, check_after=99),
   dict(k="map", view="north", pins=["Torino"], labels=False, at="مثال من عندنا: نادية"),
   dict(k="bars", at="بالخمسطاش فالمية، كتخلص", box=BAR, bars=[
     ["15%", 162, "162 €", "green"], ["23%", 248.4, "248,40 €", "red"]]),
   dict(k="big", text="86 €", sub="risparmio l'anno · 1.080 € di maggiorazioni · calcolo nostro", at="الفرق تقريبا ستة"),
   dict(k="calendar", at="ودابا الجديد: فالمشروع", box=WIDE, day=1, month=1, sub="2027 · stessa regola nel ddl (art. 7)"),
   dict(k="warn", text="العام الجاي: باقي مشروع، ماشي قانون", at="ولكن ردو البال"),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · الميزانية: الثقة والتصويت", src=S_MAN, items=seq([
   dict(k="chapter", num="02", title="الميزانية: الثقة والتصويت", at=0.2),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="اللجنة ديال الميزانية"),
   dict(k="steps", at="غدا، الحد، كاين النقاش", box=WIDE, steps=[
     ["اللجنة", "19/12"], ["القاعة", "20/12"], ["الثقة", "21/12"], ["التصويت", "22/12"]], gap=1.8, check_after=99),
   dict(k="calendar", at="من بعد، كيمشي النص", box=WIDE, day=31, month=12, sub="Senato · Gazzetta Ufficiale · poi esercizio provvisorio"),
   P("وشنو الفرق بين الثقة", ["man", "office"], [(0, "شنو هي الثقة؟"), (1, "النص كما هو", "gold")]),
   dict(k="cards", at="شنو اللي دخل فاللجنة", box=WIDE, cols=3, cards=[
     ["user", "كوطا 64", "emendamento"], ["trending-up", "البانسيونات", "da 85% a 90%"], ["heart", "الكارطا للكبار", "300 € · over 75"]], gap=2.0),
   dict(k="rows", at="الفكرة: تخرج للبانسيون", rows=[
     ("العمر", "64", "الفكرة: تخرج"), ("المساهمات: الرجال", "39", "مع تسعة وتلاتين"), ("المساهمات: العيالات", "38", "وتمنية وتلاتين"), ("الخروج", "5/2027", "الطلب قبل أبريل")]),
   dict(k="calendar", at="الطلب قبل أبريل", box=WIDE, day=1, month=5, sub="2027 · uscita prevista (proposta)"),
   P("مثال: إلى كان واحد", ["elder", "clerk"], [(0, "تزاديت ف1962"), (1, "ستنا القانون", "gold")]),
   dict(k="bars", at="ثانيا، الزيادة ديال البانسيونات", box=BAR, bars=[
     ["4-5 × min.", 90, "da 85% a 90%", "blue"], ["5-6 × min.", 60, "da 53% a 60%", "gold"]]),
   dict(k="big", text="2.447 €", sub="4 volte il minimo · rivalutazione piena 3,2%", at="مثال: البانسيون ديال ألفين"),
   dict(k="icons", at="ثالثا، الكارطا ديال تلت مية", box=ICO, cols=3, items=[
     ["user", "فوق 75 عام", "blue"], ["file-text", "بالطلب", "gold"], ["stethoscope", "للصحة", "green"]], gap=1.2),
   dict(k="warn", text="التعديل ماشي قانون: النص يقدر يتبدل", at="واش هادشي قانون؟"),
   P("وهادي نصيحة كنعاودوها", ["worker", "office"], [(0, "نستقال دابا؟"), (1, "لا! ستنا القانون", "red")]),
   dict(k="hub", at="وكيفاش تعرف واش", box=HUBB, center=["file-text", "قانون؟"],
        items=[["file-certificate", "الجريدة الرسمية", "green"], ["building-bank", "الإينبس", "blue"], ["scale", "الوزارة", "gold"], ["phone", "التيكتوك: لا", "red"]], gap=1.2),
   dict(k="calendar", at="ونهار الاثنين، فالنشرة", box=WIDE, day=21, month=12, sub="la prossima notizia: il voto della Camera"),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · البانسيون ديال يناير", src=S_PEN, items=seq([
   dict(k="chapter", num="03", title="البانسيون ديال يناير", at=0.2),
   dict(k="calendar", at="فاتح يناير عطلة", box=WIDE, day=1, month=1, sub="2027 · venerdì festivo"),
   dict(k="vs", at="فالبوسطة، السبت كيتحسب", box=WIDE,
        right=dict(title="البوسطة", value="4/1", sub="lunedì · Poste", icon="mailbox", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="martedì · banca", icon="building-bank", color="blue"), gap=3.5),
   dict(k="big", text="1.000 €", sub="limite per il ritiro in contanti", at="واللي كيشد الفلوس كاش"),
   dict(k="steps", at="وفباقي العام، الخلاص", box=WIDE, steps=[
     ["فبراير", "1/2"], ["مارس", "1/3"], ["أبريل", "1/4"], ["ماي", "3/5"]], gap=1.2, check_after=99),
   dict(k="big", text="+3,2%", sub="perequazione provvisoria 2027 · DM MEF, GU n. 274/2026", at="والزيادة: من يناير"),
   dict(k="map", view="italy", pins=["Roma", "Milano", "Napoli"], labels=False, at="والزيادة كاملة كتطبق"),
   dict(k="bars", at="خلينا نحسبو أمثلة", box=BAR, bars=[
     ["600 €", 619.2, "619,20 €", "green"], ["900 €", 928.8, "928,80 €", "blue"], ["1.300 €", 1341.6, "1.341,60 €", "gold"], ["2.000 €", 2064, "2.064 €", "red"]]),
   dict(k="vs", at="والحد الأدنى ديال البانسيون؟", box=WIDE,
        right=dict(title="2026", value="611,85 €", sub="trattamento minimo", icon="user", color="blue"),
        left=dict(title="2027", value="≈ 631 €", sub="stima nostra · INPS pubblicherà", icon="trending-up", color="green"), gap=3.0),
   P("ودابا ردو البال", ["elder", "hijab"], [(0, "علاش نقصات؟"), (1, "شوف الكيدولينو", "gold")]),
   dict(k="icons", at="علاش؟ أولا، دجنبر", box=ICO, cols=3, items=[
     ["cash", "التريديتشيزيما", "gold"], ["receipt-tax", "الحساب ديال الضرائب", "red"], ["home", "الجهة والكوموني", "blue"]], gap=3.5),
   dict(k="big", text="11", sub="rate di addizionali 2026 · gennaio-novembre", at="ثالثا، الضرائب المحلية"),
   dict(k="rows", at="والشرائح ديال الإيربيف", rows=[
     ("الشريحة الأولى", "23% · 28.000 €", "والشرائح ديال الإيربيف"), ("الشريحة الثانية", "33% · 50.000 €", "والشرائح ديال الإيربيف"), ("الشريحة الثالثة", "43%", "والشرائح ديال الإيربيف")]),
   dict(k="doc", at="كيفاش تشوف شحال", box=DOCB, title="CEDOLINO PENSIONE", rows=["IMPORTO LORDO", "PEREQUAZIONE", "CONGUAGLIO IRPEF", "NETTO"], focus=1, tag="CEDOLINO · INPS", done=[], warn=[]),
   P("ونصيحة للي عندو الواليدين", ["man", "elder"], [(0, "نشوفو بجوج"), (1, "قبل 4 يناير", "green")]),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · الخلاص ديال 2027: المشروع", src=S_PAY, items=seq([
   dict(k="chapter", num="04", title="الخلاص ديال 2027: المشروع", at=0.2),
   dict(k="warn", text="كلشي فهاد الفصل: مشروع، ماشي قانون", at="وعاود نقولها"),
   dict(k="vs", at="أولا، الضريبة على الدخل", box=WIDE,
        right=dict(title="2026", value="50.000 €", sub="33% fino a", icon="receipt-tax", color="blue"),
        left=dict(title="2027", value="55.000 €", sub="33% fino a (ddl)", icon="trending-up", color="green"), gap=2.5),
   P("شكون كيربح؟ غير", ["worker", "office"], [(0, "عندي 30.000"), (1, "ما كيتبدل والو", "gold")]),
   dict(k="cards", at="ثانيا، الزيادات اللي كتجي", box=WIDE, cols=2, cards=[
     ["file-text", "التجديد ديال الكونطرا", "5%"], ["wallet", "الدخل 2026", "≤ 33.000 €"]], gap=2.0),
   dict(k="bars", at="مثال من عندنا: إلى التجديد", box=BAR, bars=[
     ["5%", 2.5, "2,50 €", "green"], ["23%", 11.5, "11,50 €", "red"]]),
   dict(k="icons", at="ثالثا، المزايا", box=ICO, cols=2, items=[
     ["shopping-cart", "بلا ولاد", "blue"], ["users", "مع الولاد", "green"]], gap=1.5),
   dict(k="vs", at="معفيين حتى لألف أورو", box=WIDE,
        right=dict(title="بلا ولاد", value="1.000 €", sub="fringe benefit 2027 (ddl)", icon="shopping-cart", color="blue"),
        left=dict(title="مع الولاد", value="2.000 €", sub="fringe benefit 2027 (ddl)", icon="users", color="green"), gap=1.5),
   dict(k="map", view="north", pins=["Venezia"], labels=False, at="رابعا، الخدامة ديال الريسطورات"),
   dict(k="hub", at="مساعدة خاصة، خمسطاش", box=HUBB, center=["building-store", "الريسطورات"],
        items=[["clock", "الليل", "blue"], ["calendar", "1-9/2027", "gold"], ["wallet", "≤ 40.000 €", "green"], ["file-text", "طلب مكتوب", "red"]], gap=1.4),
   dict(k="vs", at="هادي ماشي ضريبة", box=WIDE,
        right=dict(title="الخدامة العاديين", value="15%", sub="imposta sostitutiva", icon="receipt-tax", color="blue"),
        left=dict(title="الريسطورات", value="+15%", sub="trattamento integrativo speciale", icon="building-store", color="gold"), gap=2.5),
   dict(k="big", text="≈ 45 €", sub="al mese · 300 € lordi di notturno · calcolo nostro", at="مثال: إلى كانت الخدمة"),
   P("وهادشي كيعني شنو", ["woman", "office"], [(0, "خاصني ورقة؟"), (1, "إيه، طلب مكتوب", "red")]),
   dict(k="big", text="1% · 5.000 €", sub="premi di produttività · con accordo aziendale", at="خامسا، الجوائز"),
   dict(k="rows", at="وخلي فبالك جوج", rows=[
     ("التجديد", "5% · 33.000 €", "وخلي فبالك"), ("الليل والعيد", "15% · 40.000 €", "وربعين ألف، للخمسطاش")]),
   dict(k="icons", at="ونصيحة: احتافظ", box=ICO, cols=2, items=[
     ["receipt", "البوستا باغا", "blue"], ["file-certificate", "السي يو", "green"]], gap=1.2),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · الغاز والضو، والآجال", src="Switcho 9/12 · PMI.it 17/12 · ARERA 397/2026 · DL 207/2026 · INPS · D.Lgs. 83/2026", items=seq([
   dict(k="chapter", num="05", title="الغاز والضو، والآجال", at=0.2),
   dict(k="big", text="+1,2%", sub="gas · clienti vulnerabili · dicembre 2026", at="الثمن ديال الغاز"),
   dict(k="steps", at="والمرسوم ديال الفواتير", box=WIDE, steps=[
     ["المرسوم", "13/11"], ["الشيوخ", "sì"], ["النواب", "..."], ["الأجل", "12/1"]], gap=1.6, check_after=99),
   P("وخاصو يتحول لقانون", ["hijab", "clerk"], [(0, "ولا قانون؟"), (1, "باقي ما ولاش", "gold")]),
   dict(k="hub", at="والضو: كاين دعم", box=HUBB, center=["bolt", "≈ 60 €"],
        items=[["calendar", "يناير-فبراير", "blue"], ["file-text", "ISEE < 25.000", "gold"], ["x", "بلا البونوس", "red"], ["building-store", "المزود", "green"]], gap=1.0),
   dict(k="icons", at="ونصيحة عامة للشتا", box=ICO, cols=3, items=[
     ["file-text", "قرا الفاتورة", "blue"], ["percentage", "ثابت ولا متغير", "gold"], ["bolt", "الكيلوواط", "green"]], gap=1.2),
   dict(k="big", text="12", sub="giorni alla fine dell'anno", at="ودابا الآجال. بقاو"),
   dict(k="cards", at="واحد وتلاتين دجنبر: آخر نهار باش", box=WIDE, cols=3, cards=[
     ["heart", "الماماوات", "720 €"], ["baby-carriage", "الكريش", "bonus nido"], ["file-text", "الإيزي", "ISEE 2026"]], gap=2.6),
   dict(k="calendar", at="من يناير دير الجديد", box=WIDE, day=28, month=2, sub="DSU · assegno unico pieno da marzo"),
   dict(k="map", **MED, route=["Bologna", "Nador", "plane"], at="وما تنساش: الدار"),
   dict(k="big", text="≈ 210 €", sub="assegno unico 2027 · massimo per figlio minore · +3,2% (stima)", at="والأسينيو أونيكو ديال العام"),
   dict(k="rows", at="من واحد حتى عشرة يناير", rows=[
     ("الكولف والبادانتي", "1-10/1", "من واحد حتى عشرة"), ("الكليك داي", "12/1", "تناش يناير: أول"), ("البيرميسو: 90 يوم", "19/3", "والبيرميسو: اليوم")]),
   dict(k="calendar", at="يعني إلى البيرميسو ديالك", box=WIDE, day=19, month=3, sub="2027 · oggi + 90 giorni · calcolo nostro"),
   dict(k="big", text="1.000 €", sub="bonus nuovi nati · entro 120 giorni", at="وزيد واحد الحاجة"),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], labels=False, at="والترانات: من تمنطاش"),
   dict(k="map", **MED, route=["Torino", "Casablanca", "plane"], at="وإلى غادي تسافر للمغرب"),
   dict(k="cta", at="وإلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال: عائلة من برغامو", src=S_CASE, items=seq([
   dict(k="chapter", num="06", title="مثال: عائلة من برغامو", at=0.2),
   dict(k="map", view="north", pins=["Bergamo"], labels=False, at="عائلة من الخيال"),
   P("رشيد، خدام فمعمل", ["worker", "woman", "elder"], [(0, "التورنو"), (1, "الريسطورا", "gold")]),
   dict(k="big", text="1.680 €", sub="140 € × 12 · maggiorazioni notturne · esempio", at="نبداو برشيد"),
   dict(k="bars", at="أول ألف وخمس مية", box=BAR, bars=[
     ["1.500 € × 15%", 225, "225 €", "green"], ["180 € × 33%", 59.4, "≈ 59 €", "gold"]]),
   dict(k="vs", at="وبلا هاد القاعدة", box=WIDE,
        right=dict(title="بلا القاعدة", value="≈ 554 €", sub="1.680 € × 33%", icon="receipt-tax", color="red"),
        left=dict(title="مع القاعدة", value="≈ 284 €", sub="225 € + 59 €", icon="percentage", color="green"), gap=2.0),
   dict(k="big", text="≈ 270 €", sub="risparmio l'anno · senza addizionali · calcolo nostro", at="الفرق تقريبا ميتين"),
   dict(k="doc", at="كيفاش رشيد يتأكد؟", box=DOCB, title="BUSTA PAGA", rows=BP, focus=0, tag="04", done=[], warn=[]),
   dict(k="doc", at="السطر الأول: الزيادة", box=DOCB, title="BUSTA PAGA", rows=BP, focus=0, tag="04 · NOTTURNO", done=[], warn=[]),
   dict(k="doc", at="السطر الثاني: الضريبة", box=DOCB, title="BUSTA PAGA", rows=BP, focus=1, tag="03 · 15%", done=[0], warn=[]),
   dict(k="doc", at="السطر الثالث: الإيربيف", box=DOCB, title="BUSTA PAGA", rows=BP, focus=2, tag="02 · IRPEF", done=[0, 1], warn=[]),
   dict(k="doc", at="السطر الرابع: النيتو", box=DOCB, title="BUSTA PAGA", rows=BP, focus=3, tag="01 · NETTO", done=[0, 1, 2], warn=[]),
   dict(k="icons", at="ونصيحة: صور البوستا", box=ICO, cols=2, items=[
     ["camera", "صور كل شهر", "blue"], ["file-certificate", "السي يو", "green"]], gap=1.2),
   dict(k="steps", at="وإلى ما لقيتيش الضريبة", box=WIDE, steps=[
     ["المعلم", "1"], ["الكونطرا", "2"], ["≤ 40.000 €", "3"], ["السانديكا", "4"]], gap=1.6, check_after=99),
   dict(k="cards", at="ودابا سميرة", box=WIDE, cols=2, cards=[
     ["x", "2026", "esclusa: ristorante"], ["file-text", "2027", "domanda scritta (ddl)"]], gap=2.5),
   dict(k="vs", at="والحاج أحمد؟", box=WIDE,
        right=dict(title="دجنبر", value="900 €", sub="pensione lorda", icon="user", color="blue"),
        left=dict(title="يناير", value="928,80 €", sub="+3,2% · Poste 4/1", icon="trending-up", color="green"), gap=2.5),
   P("وباش يكون مرتاح", ["man", "elder"], [(0, "نشوفو الكيدولينو"), (1, "مزيان", "green")]),
   dict(k="hub", at="هكا العائلة كلها", box=HUBB, center=["users", "العائلة"],
        items=[["clock", "رشيد", "blue"], ["building-store", "سميرة", "gold"], ["user", "الحاج أحمد", "green"], ["home", "برغامو", "red"]], gap=0.8),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب", at=0.2),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=False, at="نبداو بالأورو والدرهم"),
   dict(k="big", text="≈ 11 DH", sub="1 € · cambio di riferimento Bank Al-Maghrib · inizio dicembre", at="فبداية دجنبر، الأورو"),
   dict(k="vs", at="يعني ألف أورو تقريبا", box=WIDE,
        right=dict(title="كتصيفط", value="1.000 €", sub="Italia", icon="coin-euro", color="blue"),
        left=dict(title="المرجع", value="≈ 11.000 DH", sub="prima di spese e commissioni", icon="cash", color="green"), gap=2.0),
   dict(k="hub", at="قبل ما تصيفط الفلوس", box=HUBB, center=["cash", "التحويل"],
        items=[["percentage", "الكومسيون", "red"], ["coin-euro", "السعر", "gold"], ["building-bank", "البنكة", "blue"], ["building-store", "الوكالة", "green"]], gap=1.0),
   dict(k="big", text="≈ 116,8 MMDH", sub="rimesse MRE · 10 mesi 2026 · +13%", at="والتحويلات ديال المغاربة"),
   dict(k="vs", at="والبنك المركزي المغربي", box=WIDE,
        right=dict(title="الفائدة", value="2,25%", sub="Bank Al-Maghrib · 15/12", icon="building-bank", color="blue"),
        left=dict(title="الاجتماع الجاي", value="03/2027", sub="prossimo consiglio", icon="calendar", color="gold"), gap=2.0),
   dict(k="map", **MED, route=["Milano", "Rabat", "plane"], at="الخبر الثاني من المغرب"),
   dict(k="bars", at="المغرب حط ميتين مليون", box=BAR, bars=[
     ["Charif Al Idrissi", 200, "200 MDH", "blue"], ["1° appello", 100, "100 MDH", "green"]]),
   dict(k="calendar", at="أول طلب ديال المشاريع", box=WIDE, day=21, month=12, sub="masharie.cnrst.ma · apertura"),
   P("شكون يقدر يشارك؟", ["office", "student"], [(0, "أنا مهندس فميلانو"), (1, "مع جامعة مغربية", "green")]),
   dict(k="cards", at="والمجالات: الذكاء", box=WIDE, cols=3, cards=[
     ["chart-bar", "الذكاء الاصطناعي", "IA"], ["droplet", "الماء", "acqua"], ["tractor", "الأمن الغذائي", "cibo"],
     ["bolt", "الطاقات", "rinnovabili"], ["pill", "الأدوية", "pharma"], ["world", "الهجرة", "migrazioni"]], gap=0.6),
   dict(k="warn", text="ما تخلص حتى وسيط: الطلب فالمنصة الرسمية", at="والتاريخ ديال الإغلاق"),
   dict(k="head", text="نصائح للعطلة", at="ودابا شوية ديال النصائح", sub="viaggio in Marocco"),
   dict(k="big", text="10.000 €", sub="contanti: da dichiarare in dogana", at="أولا، الفلوس الكاش"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], labels=False, at="ثانيا، الطوموبيل"),
   P("ثالثا، الباسبور والبطاقة", ["hijab", "clerk"], [(0, "الباسبور قرب يسالي"), (1, "الموعد أونلاين", "gold")]),
   dict(k="icons", at="رابعا، البيرمي المغربي", box=ICO, cols=3, items=[
     ["license", "التجديد أونلاين", "blue"], ["id", "الهوية الرقمية", "gold"], ["receipt", "وصل فيه كود", "green"]], gap=1.2),
   dict(k="warn", text="فإيطاليا: البيرمي المغربي عام واحد من الريزيدينسا", at="ولكن ما تنساش: فإيطاليا"),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="خامسا، الريسيفوطا"),
   dict(k="icons", at="وواحد النصيحة الأخيرة", box=ICO, cols=4, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "البيرميسو", "gold"], ["stethoscope", "البطاقة الصحية", "green"], ["car", "الطوموبيل", "red"]], gap=1.0),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2),
   P("السؤال الأول، من حميد", ["man", "clerk"], [(0, "السبيطار العمومي؟"), (1, "لا، غير الخاص", "red")]),
   P("السؤال الثاني، من سلمى", ["hijab", "office"], [(0, "نطلبها؟"), (1, "أوتوماتيك", "green")]),
   P("السؤال الثالث، من كريم", ["worker", "clerk"], [(0, "عندي 44 ألف"), (1, "فوق الحد", "red")]),
   dict(k="vs", at="السؤال الرابع، من نادية", box=WIDE,
        right=dict(title="العيد والليل", value="15%", sub="straordinario festivo/notturno", icon="calendar", color="green"),
        left=dict(title="النهار العادي", value="IRPEF", sub="straordinario diurno", icon="x", color="red"), gap=2.0),
   P("السؤال الخامس، من يوسف", ["man", "office"], [(0, "الريسطورا؟"), (1, "مشروع 2027", "gold")]),
   dict(k="vs", at="السؤال السادس، من الحاجة", box=WIDE,
        right=dict(title="البوسطة", value="4/1", sub="lunedì", icon="mailbox", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="martedì", icon="building-bank", color="blue"), gap=1.5),
   P("السؤال السابع، من عبد الله", ["elder", "clerk"], [(0, "جات صغيرة"), (1, "شوف الكيدولينو", "gold")]),
   P("السؤال التامن، من سعيد", ["elder", "office"], [(0, "واش نخرج؟"), (1, "باقي مشروع", "red")]),
   dict(k="calendar", at="السؤال التاسع، من زينب", box=WIDE, day=31, month=12, sub="bonus mamme 2026 · ultimo giorno"),
   dict(k="calendar", at="السؤال العاشر، من ليلى", box=WIDE, day=28, month=2, sub="DSU · ISEE 2027"),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="السؤال الحاداش، من عمر"),
   P("السؤال التناش، من رشيدة", ["woman", "clerk"], [(0, "وصلو أقل"), (1, "الكومسيون", "gold")]),
   P("السؤال التلطاش، من مهدي", ["office", "student"], [(0, "مهندس فميلانو"), (1, "21 دجنبر", "green")]),
   P("السؤال الربعطاش، من حسن", ["elder", "clerk"], [(0, "الكارطا ديال الكبار؟"), (1, "باقي مشروع", "gold")]),
   dict(k="icons", at="السؤال الخمسطاش، من خديجة", box=ICO, cols=2, items=[
     ["shopping-cart", "1.000 €", "blue"], ["users", "2.000 €", "green"]], gap=1.0),
   P("السؤال السطاش، من ياسين", ["worker", "office"], [(0, "ما طبقهاش"), (1, "اكتب ليه", "gold")]),
   dict(k="hub", at="السؤال السبعطاش، من سناء", box=HUBB, center=["cash", "قارن"],
        items=[["coin-euro", "الدرهم", "gold"], ["percentage", "الكومسيون", "red"], ["clock", "الوقت", "blue"], ["building-bank", "البنكة", "green"]], gap=0.8),
   P("السؤال التمنطاش، من إدريس", ["man", "clerk"], [(0, "الإيزي؟"), (1, "سول الكاف", "blue")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الخلاصة والتواريخ", src=S_QA, items=seq([
   dict(k="chapter", num="09", title="الخلاصة والتواريخ", at=0.2),
   dict(k="rows", at="الخبر الأول: الزيادات", rows=[
     ("الليل والعيد", "15% · 1.500 €", "الخبر الأول: الزيادات"),
     ("الثقة · التصويت", "21/12 · 22/12", "الخبر الثاني: الميزانية"),
     ("البانسيون", "4/1 · 5/1 · +3,2%", "الخبر الثالث: البانسيون"),
     ("التجديد 2027", "5%", "الخبر الرابع: الخلاص"),
     ("الآجال", "31/12", "الخبر الخامس: الغاز"),
     ("المغرب", "≈ 11 DH · 21/12", "ومن المغرب: الأورو"),
   ]),
   dict(k="steps", at="والتواريخ بالترتيب", box=WIDE, steps=[
     ["الثقة", "21/12"], ["التصويت", "22/12"], ["الآجال", "31/12"], ["البانسيون", "4/1"], ["الكليك داي", "12/1"], ["البيرميسو", "19/3"]], gap=1.6, check_after=99),
   dict(k="hub", at="تلاتة ديال النصائح", box=HUBB, center=["clipboard-check", "3 نصائح"],
        items=[["receipt", "البوستا باغا", "blue"], ["user", "الكيدولينو", "green"], ["alert-triangle", "ستنا القانون", "red"], ["calendar", "التواريخ", "gold"]], gap=1.5),
   P("وإلى بغيتي ترجع", ["worker", "elder"], [(0, "سيفي الفيديو"), (1, "وصيفطو", "green")]),
   dict(k="cta", at="ابوني فالقناة، كل", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="calendar", at="ونهار الاثنين، غادي", box=WIDE, day=21, month=12, sub="risultato del voto della Camera"),
   dict(k="warn", text="الباترونا والكاف: خد الموعد من دابا", at="وهاد السيمانة الجاية"),
   dict(k="map", **MED, route=["Roma", "Casablanca", "plane"], at="ونتا، شنو أكثر"),
 ])),
]

THUMB = dict(
  title=[("خدام فالليل ولا فالعيد؟", (236, 196, 96)), "الزيادات بضريبة صغيرة", "والبانسيون 4 يناير"],
  num="15%", numsub="ضريبة على الزيادات حتى 1.500 أورو",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
