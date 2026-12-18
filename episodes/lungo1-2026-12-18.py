import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-18.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-18-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-18-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_BCE = "BCE 17/12/2026 via AGI · Money.it 17/12 · Sky TG24 17/12 · calcoli nostri"
S_MAN = "InformazioneFiscale 17/12/2026 · Agipronews 15/12 · GU n. 274/2026 · NON ancora legge"
S_INP = "INPS msg 3649/2026 · BusinessOnline 19/11 · Lavoroediritti 17/12 · PensionieFisco 27/11"
S_TRA = "Studenti.it 26/11 · Pixidia 17/12 · Moveo 1/12 · Selectra 31/10 · PMI.it 17/12"
S_AGE = "INPS · AGI 20/10 · LentePubblica · Min. Lavoro circ. 7185 · D.Lgs. 83/2026"
S_PER = "DPR 394/1999 art. 13 c. 4 · D.Lgs. 286/1998 art. 9 · DL 48/2023 · calcoli nostri"
S_PE2 = "InfoImmigrazione · Money.it · Prefettura · L. 91/1992 art. 9"
S_MAR = "Bank Al-Maghrib 15/12/2026 · Le360 · FNH · Hespress · Hespress 1/12 · La Vie Éco"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)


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
    """until mancante = at dell'elemento successivo (scene in fila, una alla volta)."""
    for i, it in enumerate(items):
        if "until" not in it and i + 1 < len(items):
            it["until"] = items[i + 1]["at"]
    return items


BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · البنك الأوروبي طلع الفائدة", src=S_BCE, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="الجمعة 18 دجنبر 2026"),
   P(0.6, ["man", "hijab", "elder"], [(0, "الكريدي غادي يغلا؟"), (2, "والبانسيون؟", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["building-bank", "البنك الأوروبي", "BCE 2,75%"], ["scale", "الميزانية", "legge di bilancio"], ["mail", "الإينبس", "NASpI · truffe"],
     ["train", "السفر والضو", "Natale · luce"], ["calendar", "الآجال", "31/12"], ["plane", "الغياب على إيطاليا", "permesso"]], gap=2.2),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="ومن بعد، مثال عملي", box=BIGMAP),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=False, at="ومن المغرب، البنك المركزي", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["file-text", "المصادر", "green"], ["scale", "القانون", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="البنك الأوروبي طلع الفائدة", at="الخبر الأول: البنك"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="البارح، الخميس سبعطاش", box=BIGMAP),
   dict(k="vs", at="الفائدة على الودائع ولات", box=WIDE,
        right=dict(title="قبل", value="2,50%", sub="tasso sui depositi", icon="building-bank", color="blue"),
        left=dict(title="دابا", value="2,75%", sub="dal 23/12/2026", icon="trending-up", color="red"), gap=1.5),
   dict(k="rows", at="والفائدة الرئيسية ديال القروض", rows=[
     ("الودائع", "2,75%", "والفائدة الرئيسية ديال القروض"), ("القروض الرئيسية", "2,90%", "والفائدة الرئيسية ديال القروض"), ("البداية", "23/12", "والقرار كيبدا")]),
   dict(k="calendar", at="والقرار كيبدا يخدم", box=WIDE, day=23, month=12, sub="i nuovi tassi BCE valgono da qui"),
   P("علاش طلعها؟", ["man", "office"], [(0, "علاش طلعها؟"), (1, "باش يحبس الغلا", "gold")]),
   dict(k="icons", at="شكون اللي كيتأثر؟", box=ICO, cols=2, items=[
     ["home-dollar", "الكريدي المتغير: كيتأثر", "red"], ["home", "الكريدي الثابت: لا", "green"]], gap=1.5),
   dict(k="map", view="north", pins=["Milano"], labels=False, at="ياسين، فميلانو", box=BIGMAP),
   dict(k="bars", at="القسط كيطلع من سبع", box=BAR, bars=[
     ["3%", 711.32, "711 €", "blue"], ["3,25%", 730.97, "731 €", "red"]]),
   dict(k="big", text="+20 €", sub="al mese · 150.000 € · 25 anni · calcolo nostro", at="يعني تقريبا عشرين"),
   dict(k="map", view="north", pins=["Brescia"], labels=False, at="ومثال آخر: خديجة", box=BIGMAP),
   dict(k="bars", at="القسط ديالها كيطلع", box=BAR, bars=[
     ["100.000 € · 20", 12.6, "+12,60 €", "gold"], ["150.000 € · 25", 19.66, "+19,66 €", "blue"], ["200.000 € · 30", 27.2, "+27,20 €", "red"]]),
   dict(k="steps", at="علاش كنقولو تقريبا؟", box=WIDE, steps=[
     ["كل شهر", "1"], ["كل 3 شهور", "3"], ["كل 6 شهور", "6"]], gap=2.0, check_after=99),
   dict(k="vs", at="وإلى كان الكريدي ديالك بالفائدة الثابتة؟", box=WIDE,
        right=dict(title="متغير", value="+", sub="tasso variabile", icon="trending-up", color="red"),
        left=dict(title="ثابت", value="=", sub="tasso fisso", icon="home", color="green"), gap=1.5),
   dict(k="hub", at="شنو تقدر دير إلى كان", box=HUBB, center=["file-text", "الكريدي ديالك"],
        items=[["file-text", "الكونطرا", "blue"], ["building-bank", "قارن البنوك", "green"], ["users", "سول مستشار", "gold"], ["calculator", "حسب القسط", "red"]], gap=2.5),
   dict(k="warn", text="حتى واحد ما كيعرف شنو غادي يدير البنك فالعام الجاي", at="وما كاينش شي واحد كيعرف"),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · الميزانية فالبرلمان", src=S_MAN, items=seq([
   dict(k="chapter", num="02", title="الميزانية فالبرلمان", at=0.2),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="فين وصلات؟", box=BIGMAP),
   dict(k="steps", at="من بعد، الحكومة غادي تطلب", box=WIDE, steps=[
     ["اللجنة", "19/12"], ["الثقة", "20/12"], ["مجلس النواب", "22/12"], ["مجلس الشيوخ", "31/12"]], gap=2.0, check_after=99),
   dict(k="calendar", at="والأجل الأخير هو", box=WIDE, day=31, month=12, sub="ultimo giorno · poi esercizio provvisorio"),
   dict(k="warn", text="ما دام ما تنشرش فالجريدة الرسمية: باقي مشروع", at="عاود نقولها"),
   dict(k="cards", at="ولكن هادي بعض الحوايج", box=WIDE, cols=3, cards=[
     ["heart", "300 € للكبار", "over 75"], ["user", "كوطا 64", "emendamento"], ["baby-carriage", "الماماوات 2027", "100 €/mese?"]], gap=2.5),
   P("علاش كنعاودو هادشي؟", ["woman", "man"], [(0, "شفتها فالتيكتوك!"), (1, "باقي مشروع", "gold")]),
   dict(k="hub", at="وكيفاش تعرف؟ ساهل", box=HUBB, center=["file-text", "قانون؟"],
        items=[["file-certificate", "الجريدة الرسمية", "green"], ["building-bank", "الإينبس", "blue"], ["scale", "الوزارة", "gold"], ["users", "الباترونا", "red"]], gap=1.5),
   dict(k="warn", text="ما تقدمش الاستقالة على قبل اقتراح", at="وما تقدمش الاستقالة"),
   dict(k="big", text="+3,2%", sub="pensioni da gennaio · DM MEF, GU n. 274/2026", at="والبانسيونات؟ هنا"),
   dict(k="bars", at="يعني اللي عندو بانسيون", box=BAR, bars=[
     ["700 €", 722.4, "722,40 €", "green"], ["1.200 €", 1238.4, "1.238,40 €", "blue"]]),
   dict(k="rows", at="وشنو كاين آخر فالمشروع؟", rows=[
     ("الشريحة الثانية", "33% · 55.000 €", "الضريبة على الدخل"), ("الفايدة كتبان", "> 50.000 €", "ولكن الفايدة كتبان"), ("بطاقة الكبار", "≤ 28.000 €", "والبطاقة ديال تلت مية"), ("إصلاح الدار", "50%", "والبونوس ديال إصلاح")]),
   P("يعني أغلبية الخدامة", ["worker", "clerk"], [(0, "أنا غادي نربح؟"), (1, "تحت 50.000: لا", "gold")]),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="ودابا حاجة كتهم اللي كيشريو", box=BIGMAP),
   dict(k="vs", at="ولكن حتى هادي، باقي مشروع", box=WIDE,
        right=dict(title="إيطاليا", value="2 €", sub="contributo nazionale · da togliere?", icon="mailbox", color="gold"),
        left=dict(title="أوروبا", value="2 + 3 €", sub="per categoria · restano", icon="world", color="red"), gap=1.5),
   dict(k="icons", at="الخلاصة ديال هاد الخبر", box=ICO, cols=2, items=[
     ["check", "البانسيون: مؤكدة", "green"], ["clock", "الباقي: نتسناو", "gold"]], gap=1.5),
   dict(k="cta", at="وإلى عندك سؤال على شي", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · الإينبس: فلوس زايدين ورسايل مزورة", src=S_INP, items=seq([
   dict(k="chapter", num="03", title="الإينبس: فلوس ورسايل", at=0.2),
   P("نبداو بالفلوس.", ["worker", "woman"], [(0, "كناخد النازبي"), (1, "عندك فلوس زايدين", "green")]),
   dict(k="cards", at="هاد المبلغ ولا كيتعطى", box=WIDE, cols=3, cards=[
     ["briefcase", "النازبي", "NASpI"], ["building-factory", "الكاسا", "CIG"], ["tractor", "الفلاحة", "DS agricola"]], gap=1.8),
   dict(k="bars", at="شحال؟ نسبة من الفلوس", box=BAR, bars=[
     ["≤ 8.500 €", 7.1, "7,1%", "green"], ["8.500-15.000 €", 5.3, "5,3%", "blue"], ["15.000-20.000 €", 4.8, "4,8%", "gold"]]),
   dict(k="big", text="0", sub="nessuna domanda · pagamento d'ufficio con arretrati da gennaio", at="والمهم: ما خاصكش"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="والإينبس بدا كيخلصها", box=BIGMAP),
   dict(k="steps", at="كيفاش تشوفها؟", box=WIDE, steps=[
     ["SPID", "1"], ["الخلاصات", "2"], ["المبلغ", "3"]], gap=2.0, check_after=99),
   P("وإلى عرفتي بلي الدخل", ["man", "office"], [(0, "لقيت خدمة مزيانة"), (1, "فوق 20.000؟ رد البال", "gold")]),
   dict(k="vs", at="وما تخلطش بين هاد المبلغ", box=WIDE,
        right=dict(title="النازبي", value="%", sub="somma non imponibile", icon="briefcase", color="blue"),
        left=dict(title="الفيشة", value="100 €", sub="trattamento integrativo", icon="receipt", color="gold"), gap=1.5),
   dict(k="head", text="الرسايل المزورة", at="ودابا الجزء التاني، وهو مهم بزاف", sub="INPS non chiede mai dati via link"),
   P("الإينبس صيفط واحد الإيميل", ["girl", "clerk"], [(0, "جاني إيميل"), (1, "الحقيقي ما كيطلبش والو", "green")]),
   P("ولكن المحتالين كيستغلو", ["elder", "worker"], [(0, "أكد الإيبان؟"), (1, "نصب!", "red")]),
   dict(k="icons", at="الإينبس ما كيصيفطش رسالة", box=ICO, cols=4, items=[
     ["credit-card", "الإيبان", "red"], ["key", "الكود", "red"], ["id", "الباسورد", "red"], ["x", "الرابط", "red"]], gap=1.0),
   dict(k="hub", at="كيفاش تحمي راسك؟", box=HUBB, center=["alert-triangle", "حمي راسك"],
        items=[["x", "ما تكليكيش", "red"], ["world", "كتب الموقع بيدك", "green"], ["file-text", "شوف الاسم", "gold"], ["phone", "عيط للبنكة", "blue"]], gap=2.5),
   dict(k="warn", text="الكولي واقف؟ خلص 2 €؟ ما تخلص والو من رابط", at="ونفس الشي للميساجات"),
   dict(k="calendar", at="والأدي؟ الخلاص الشهري", box=WIDE, day=23, month=12, sub="ADI · ricarica mensile"),
   dict(k="big", text="10.140 €", sub="soglia ISEE ADI", at="والعتبة ديال الإيزي باقية"),
   P("والبانسيون ديال يناير", ["elder", "clerk"], [(0, "البانسيون نهار 1؟"), (1, "الأيام الأولى", "gold")]),
   dict(k="cta", at="وإلى عندك شي شك", text="سول قبل ما تكليكي", sub="الباترونا"),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · السفر فالعطلة والضو", src=S_TRA, items=seq([
   dict(k="chapter", num="04", title="السفر فالعطلة والضو", at=0.2),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], labels=False, at="نبداو بالسفر", box=BIGMAP),
   dict(k="calendar", at="هاد العام، الترانات", box=WIDE, day=18, month=12, sub="treni: niente scioperi fino al 7/1/2027"),
   dict(k="vs", at="والطوبيسات والميترو", box=WIDE,
        right=dict(title="الترانات", value="18/12", sub="fino al 7/1", icon="train", color="green"),
        left=dict(title="الطوبيسات", value="17/12", sub="fino al 7/1", icon="bus", color="blue"), gap=1.5),
   dict(k="icons", at="ولكن رد البال: اليوم", box=ICO, cols=2, items=[
     ["truck", "الكاميوات: إضراب اليوم", "red"], ["train", "الترانات: لا", "green"]], gap=1.5),
   P("نصيحة: قبل ما تخرج", ["man", "hijab"], [(0, "الطيارة فالوقت؟"), (1, "شوف التطبيق", "green")]),
   dict(k="head", text="الضو: الدعم ديال يناير", at="ودابا الضو.", sub="contributo volontario dei fornitori"),
   dict(k="big", text="≈ 60 €", sub="sconto sui consumi di gennaio-febbraio 2027", at="الناس كيسميوه البونوس"),
   dict(k="cards", at="خاص أربعة ديال الشروط", box=WIDE, cols=2, cards=[
     ["file-text", "الإيزي", "9.796 - 25.000 €"], ["home", "دار السكنى", "residenza"], ["bolt", "استهلاك صغير", "< 3.000 kWh"], ["briefcase", "المزود داخل", "fornitore aderente"]], gap=2.5),
   dict(k="bars", at="الشرط الثالث: الاستهلاك", box=BAR, bars=[
     ["يناير + فبراير", 500, "< 500 kWh", "gold"], ["العام", 3000, "< 3.000 kWh", "blue"]]),
   dict(k="icons", at="وكيفاش تعرف شحال كتستهلك؟", box=ICO, cols=2, items=[
     ["receipt", "الفاتورة", "blue"], ["users", "عائلة صغيرة", "green"]], gap=1.5),
   dict(k="big", text="9.796 €", sub="soglia ISEE bonus sociale (automatico)", at="واللي الإيزي ديالو تحت"),
   P("واش خاصك تدير الطلب؟", ["woman", "clerk"], [(0, "خاصني طلب؟"), (1, "لا، غير الإيزي", "green")]),
   dict(k="warn", text="بدلتي المزود بين يناير ويوليوز؟ كتخسر الدعم", at="وكاين واحد الفخ"),
   dict(k="map", view="north", pins=["Torino"], labels=False, at="هند، فتورينو", box=BIGMAP),
   dict(k="rows", at="كريم، الإيزي ديالو", rows=[
     ("هند", "15.000 € · OK", "هند، فتورينو"), ("كريم", "8.000 € · bonus sociale", "كريم، الإيزي ديالو"), ("فاطمة", "20.000 € · NO", "وفاطمة، الإيزي")]),
   dict(k="vs", at="ومرسوم الفواتير التاني؟", box=WIDE,
        right=dict(title="المرسوم", value="12/1", sub="DL 207/2026 · conversione", icon="file-text", color="gold"),
        left=dict(title="الحالة", value="?", sub="in Parlamento", icon="scale", color="blue"), gap=1.5),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · الآجال ديال آخر العام", src=S_AGE, items=seq([
   dict(k="chapter", num="05", title="الآجال ديال آخر العام", at=0.2),
   dict(k="big", text="13", sub="giorni alla fine dell'anno", at="بقاو لينا تلتاش يوم"),
   P("أولا، البونوس ديال الماماوات", ["hijab", "clerk"], [(0, "جوج ولاد وخدامة"), (1, "قبل 31/12", "gold")]),
   dict(k="calendar", at="الطلب خاصو يتدار قبل", box=WIDE, day=31, month=12, sub="bonus mamme 2026 · domanda"),
   dict(k="bars", at="مثال: سلمى", box=BAR, bars=[
     ["12 شهر", 720, "720 €", "green"], ["8 شهور", 480, "480 €", "blue"]]),
   dict(k="cards", at="ثانيا، الإيزي.", box=WIDE, cols=3, cards=[
     ["users", "الأسينيو", "assegno unico"], ["wallet", "الأدي", "ADI"], ["bolt", "الضو", "bonus luce"]], gap=2.0),
   dict(k="vs", at="والأسينيو أونيكو ديال", box=WIDE,
        right=dict(title="2026", value="203,80 €", sub="massimo per figlio", icon="users", color="blue"),
        left=dict(title="2027", value="≈ 210 €", sub="stima +3,2%", icon="trending-up", color="green"), gap=1.5),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="ونعاودو: الدار ولا الكونطو", box=BIGMAP),
   P("ثالثا، الخدامة فالدار", ["elder", "woman"], [(0, "الكونطريبوطي؟"), (1, "قبل 10 يناير", "gold")]),
   dict(k="calendar", at="وعشرة يناير جات", box=WIDE, day=10, month=1, sub="domenica · paga prima"),
   dict(k="big", text="90", sub="giorni prima della scadenza del permesso", at="رابعا، البيرميسو."),
   dict(k="calendar", at="إلى زدنا تسعين يوم", box=WIDE, day=18, month=3, sub="oggi + 90 giorni"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="خامسا، الديكري فلوسي", box=BIGMAP),
   dict(k="steps", at="ومن بعد تسعود فبراير", box=WIDE, steps=[
     ["الفلاحة", "12/1"], ["السياحة", "9/2"], ["الخدمة", "16/2"], ["الديور", "18/2"]], gap=2.0, check_after=99),
   dict(k="warn", text="الطلب كيديرو المعلم. اللي كيبيع الكونطرا نصاب", at="الطلب كيديرو المعلم"),
   dict(k="big", text="1.000 €", sub="bonus nuovi nati · entro 120 giorni", at="وسابعا، إلى تزاد"),
   dict(k="calendar", at="يعني إلى تزاد فشتنبر", box=WIDE, day=13, month=1, sub="nato il 15/9 · 120 giorni"),
   P("سادسا، الكارطا ديال الماكلة", ["man", "girl"], [(0, "الكارطا ديال 500؟"), (1, "الجزء الجاي فأبريل", "blue")]),
   dict(k="cta", at="سيفي هاد الفيديو", text="سيفي الفيديو", sub="وصيفطو"),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال: غادي تطول فالمغرب؟", src=S_PER, items=seq([
   dict(k="chapter", num="06", title="غادي تطول فالمغرب؟", at=0.2),
   P(0.8, ["man", "hijab"], [(0, "غادي نطول فالمغرب"), (1, "والبيرميسو؟", "red")]),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="القانون الإيطالي عندو قواعد", box=BIGMAP),
   dict(k="warn", text="الشهور المتتابعة: من نهار الخروج حتى نهار الرجوع", at="وقبل ما نبداو، عاود"),
   dict(k="hub", at="ولكن ما تلعبش بهادشي", box=HUBB, center=["building-bank", "الكويستورا"],
        items=[["briefcase", "الخدمة", "blue"], ["home", "الدار", "green"], ["school", "الولاد", "gold"], ["plane", "السفريات", "red"]], gap=1.2),
   dict(k="head", text="القاعدة 1: البيرميسو العادي", at="القاعدة الأولى:", sub="DPR 394/1999 art. 13 c. 4"),
   dict(k="big", text="6", sub="mesi continuativi fuori dall'Italia", at="إلى بقيتي برا إيطاليا أكثر"),
   dict(k="map", view="north", pins=["Bologna"], labels=False, at="مثال: نادية، فبولونيا", box=BIGMAP),
   dict(k="calendar", at="الستة شهور كيكملو", box=WIDE, day=20, month=6, sub="partenza 20/12/2026 · limite 20/6/2027"),
   dict(k="head", text="القاعدة 2: جوج سنين ولا كثر", at="القاعدة الثانية:", sub="metà della validità"),
   dict(k="bars", at="هنا الحد ماشي ستة شهور", box=BAR, bars=[
     ["بيرميسو عام", 6, "6", "gold"], ["بيرميسو جوج سنين", 12, "12", "blue"]]),
   P("مثال: يوسف، فبيرغامو", ["worker", "clerk"], [(0, "عندي جوج سنين"), (1, "الحد: 22/12/2027", "gold")]),
   dict(k="head", text="القاعدة 3: الكارطا", at="القاعدة الثالثة:", sub="D.Lgs. 286/1998 art. 9 c. 7"),
   dict(k="vs", at="يقدرو يحيدوها ليك إلى بقيتي", box=WIDE,
        right=dict(title="البيرميسو", value="6", sub="mesi fuori dall'Italia", icon="id", color="gold"),
        left=dict(title="الكارطا", value="12", sub="mesi fuori dall'UE", icon="certificate", color="red"), gap=1.5),
   dict(k="map", view="north", pins=["Torino"], labels=False, at="مثال: رشيد، فتورينو", box=BIGMAP),
   dict(k="cards", at="واش كاين استثناء؟", box=WIDE, cols=2, cards=[
     ["stethoscope", "مرض خطير", "gravi motivi"], ["file-text", "الوراق", "prove"], ["x", "عطلة طويلة: لا", "non basta"], ["home", "البني: لا", "non basta"]], gap=2.0),
   dict(k="steps", at="وواحد الحاجة مهمة للي باغي", box=WIDE, steps=[
     ["5 سنين", "1"], ["أكثر من 6 شهور", "2"], ["أكثر من 10 شهور", "3"]], gap=2.5, check_after=99),
   P("ودابا حاجة كينساوها", ["elder", "office"], [(0, "كناخد الأدي"), (1, "الحد: شهرين", "red")]),
   dict(k="big", text="2", sub="mesi continuativi · ADI (o 4 mesi in 18)", at="القانون كيقول بلي الغياب"),
   dict(k="calendar", at="يعني مصطفى، اللي كياخد", box=WIDE, day=20, month=2, sub="ADI · partenza 20/12"),
   P("والنازبي؟ النازبي", ["man", "clerk"], [(0, "النازبي كتوقف؟"), (1, "لا، ولكن جاوب المواعيد", "gold")]),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · قبل ما تسافر: الحالات واللائحة", src=S_PE2, items=seq([
   dict(k="chapter", num="07", title="قبل ما تسافر: اللائحة", at=0.2),
   P("الحالة الأولى: البيرميسو", ["woman", "clerk"], [(0, "كيسالي وأنا فالمغرب؟"), (1, "جدد قبل ما تخرج", "red")]),
   dict(k="steps", at="الحل؟ دير الطلب قبل", box=WIDE, steps=[
     ["الكيط", "1"], ["البوسطا", "2"], ["الريسيفوطا", "3"]], gap=1.5, check_after=99),
   dict(k="icons", at="الحالة الثانية: السفر بالريسيفوطا", box=ICO, cols=3, items=[
     ["e-passport", "الباسبور", "green"], ["id", "البيرميسو القديم", "blue"], ["receipt", "الريسيفوطا", "gold"]], gap=1.5),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="والطيارة خاصها تكون مباشرة", box=BIGMAP),
   dict(k="warn", text="بلا توقف فإسبانيا ولا فرنسا", at="حتى إلى غير بدلتي"),
   dict(k="cards", at="هادي لائحة صغيرة من عندنا", box=WIDE, cols=4, cards=[
     ["calendar", "التاريخ", "scadenza"], ["calculator", "الحد", "6 / 12"], ["wallet", "الأدي", "2 mesi"], ["ticket", "التذكرة", "prove"],
     ["stethoscope", "الطبيب", "certificati"], ["e-passport", "الباسبور", "CNIE"], ["users", "الولاد", "documenti"], ["building-bank", "الكويستورا", "prima"]], gap=1.6),
   dict(k="icons", at="وملي ترجع، خلي البطاقات", box=ICO, cols=3, items=[
     ["plane", "الطيارة", "blue"], ["ship", "البابور", "green"], ["car", "الطوموبيل", "gold"]], gap=1.2),
   P("وشنو كيوقع إلى رجعتي", ["man", "office"], [(0, "رجعت معطل"), (1, "بين الأسباب بالوراق", "gold")]),
   dict(k="vs", at="وإلى جاك رفض", box=WIDE,
        right=dict(title="الرفض", value="!", sub="diniego del rinnovo", icon="alert-triangle", color="red"),
        left=dict(title="الطعن", value="TAR", sub="termini brevi · patronato/avvocato", icon="scale", color="blue"), gap=1.5),
   dict(k="icons", at="وخلي حتى نسخة من الكونطرا", box=ICO, cols=2, items=[
     ["file-text", "الكونطرا", "blue"], ["receipt", "الفيشة ديال الخلاص", "green"]], gap=1.2),
   dict(k="big", text="10", sub="anni di residenza legale senza interruzioni · cittadinanza", at="والجنسية؟ حتى هي"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="الإقامة كتحسب بالبيرميسو", box=BIGMAP),
   dict(k="warn", text="ما تحيدش الريزيدينسا ملي تسافر", at="وما تحيدش الريزيدينسا"),
   P("وواحد الحاجة أخيرة: هاد", ["worker", "office"], [(0, "العطلة الطويلة؟"), (1, "شوفها مع المعلم", "blue")]),
   dict(k="rows", at="الخلاصة ديال المثال", rows=[
     ("البيرميسو العادي", "6", "الخلاصة ديال المثال"), ("جوج سنين", "12", "الخلاصة ديال المثال"), ("الكارطا (UE)", "12", "الخلاصة ديال المثال"), ("الأدي", "2", "الخلاصة ديال المثال")]),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · من المغرب", src=S_MAR, items=seq([
   dict(k="chapter", num="08", title="من المغرب", at=0.2),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=False, at="بنك المغرب، البنك المركزي", box=BIGMAP),
   dict(k="big", text="2,25%", sub="taux directeur Bank Al-Maghrib · inchangé 15/12", at="وخلى الفائدة الرئيسية"),
   dict(k="vs", at="يعني فالوقت اللي البنك", box=WIDE,
        right=dict(title="أوروبا", value="2,75%", sub="BCE · +0,25", icon="trending-up", color="red"),
        left=dict(title="المغرب", value="2,25%", sub="BAM · =", icon="building-bank", color="green"), gap=1.5),
   dict(k="bars", at="شنو قال على الغلا؟", box=BAR, bars=[
     ["2026", 0.7, "0,7%", "green"], ["2027", 2.0, "2%", "gold"]]),
   dict(k="bars", at="والنمو ديال الاقتصاد", box=BAR, bars=[
     ["2026", 4.3, "4,3%", "blue"], ["2027", 3.0, "3%", "gold"]]),
   dict(k="big", text="533 MMDH", sub="riserve in valuta previste a fine 2026", at="والاحتياطي ديال العملة"),
   dict(k="calendar", at="والاجتماع الجاي ديالو", box=WIDE, day=23, month=3, sub="prossimo consiglio BAM 2027"),
   P("شنو كيعني هادشي ليك؟", ["man", "elder"], [(0, "كريدي فالمغرب؟"), (1, "الفائدة ما تبدلاتش", "green")]),
   dict(k="hub", at="والتحويلات؟ ملي كتصيفط", box=HUBB, center=["cash", "التحويل"],
        items=[["percentage", "الكومسيون", "red"], ["coin-euro", "السعر", "gold"], ["building-bank", "البنكة", "blue"], ["building-store", "الوكالة", "green"]], gap=1.2),
   dict(k="big", text="116,8 MMDH", sub="rimesse MRE · 10 mesi 2026 · +13%", at="والتحويلات ديال المغاربة"),
   dict(k="big", text="10,5%", sub="disoccupazione Marocco · III trim. 2026", at="والبطالة فالمغرب"),
   dict(k="head", text="نصائح للعطلة", at="ودابا شوية ديال النصائح", sub="viaggio in Marocco"),
   dict(k="big", text="10.000 €", sub="contanti: da dichiarare in dogana", at="أولا، الفلوس الكاش"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], labels=False, at="ثانيا، الطوموبيل", box=BIGMAP),
   dict(k="vs", at="والخطية إلى فاتو", box=WIDE,
        right=dict(title="المدة", value="180", sub="giorni l'anno", icon="car", color="blue"),
        left=dict(title="الخطية", value="1.000-10.000", sub="DH", icon="alert-triangle", color="red"), gap=1.5),
   P("ثالثا، الباسبور والبطاقة", ["hijab", "clerk"], [(0, "نجدد الباسبور"), (1, "الموعد أونلاين", "gold")]),
   dict(k="icons", at="رابعا، الفيشة ديال السوابق", box=ICO, cols=2, items=[
     ["world", "الطلب أونلاين", "blue"], ["building-bank", "القنصلية", "green"]], gap=1.2),
   dict(k="warn", text="الريسيفوطا: ما تدوزش من بلاد أوروبية أخرى", at="وزيد، اللي غادي يسافر"),
   dict(k="big", text="60.000 DH", sub="esenzione IR dal 1/1/2027 · LF 2027", at="وخامسا، قانون المالية"),
   P("وإلى عندك شي دخل فالمغرب", ["man", "office"], [(0, "عندي الكرا فالمغرب"), (1, "سول محاسب تما", "blue")]),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · سؤال وجواب والخلاصة", src=S_QA, items=seq([
   dict(k="chapter", num="09", title="سؤال وجواب والخلاصة", at=0.2),
   P("السؤال الأول، من حميد", ["man", "clerk"], [(0, "الفائدة ثابتة؟"), (1, "القسط ما كيتبدلش", "green")]),
   dict(k="calendar", at="السؤال الثاني، من سلمى", box=WIDE, day=23, month=12, sub="BCE · nuovi tassi"),
   P("السؤال الثالث، من كريم", ["woman", "office"], [(0, "100 € دخلات؟"), (1, "باقي مشروع", "gold")]),
   P("السؤال الرابع، من فاطمة", ["hijab", "clerk"], [(0, "نطلبها؟"), (1, "كتجي بوحدها", "green")]),
   P("السؤال الخامس، من يوسف", ["worker", "office"], [(0, "نكليكي؟"), (1, "لا! نصب", "red")]),
   dict(k="map", view="italy", pins=["Milano", "Roma"], labels=False, at="السؤال السادس، من نادية", box=BIGMAP),
   P("السؤال السابع، من عبد الله", ["elder", "clerk"], [(0, "شهر فالمغرب"), (1, "تحت شهرين", "gold")]),
   P("السؤال التامن، من ريم", ["girl", "office"], [(0, "نبدل المزود؟"), (1, "ما تبدلش حتى يوليوز", "red")]),
   dict(k="map", **MED, route=["Torino", "Casablanca", "plane"], at="السؤال التاسع، من عمر", box=BIGMAP),
   P("السؤال العاشر، من ليلى", ["woman", "clerk"], [(0, "كيسالي فمارس"), (1, "جدد دابا", "green")]),
   dict(k="big", text="10.000 €", sub="contanti · dichiarazione in dogana", at="السؤال الحاداش، من سعيد"),
   P("السؤال التناش، من زينب", ["hijab", "office"], [(0, "شحال باقي؟"), (1, "حتى 31/12", "gold")]),
   P("السؤال التلطاش، من حسن", ["man", "office"], [(0, "قربت للجنسية"), (1, "سول البريفيتورا", "blue")]),
   P("السؤال الربعطاش، من خديجة", ["woman", "clerk"], [(0, "عندي البونوس الاجتماعي"), (1, "هو أكبر", "green")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
   dict(k="rows", at="ودابا الخلاصة.", rows=[
     ("البنك الأوروبي", "2,75%", "الخبر الأول: البنك الأوروبي"),
     ("البانسيون", "+3,2%", "الخبر الثاني: الميزانية"),
     ("النازبي", "≤ 20.000 €", "الخبر الثالث: الفلوس"),
     ("الترانات", "7/1", "الخبر الرابع: النقل"),
     ("الآجال", "31/12", "الخبر الخامس: آجال"),
     ("البيرميسو", "6 · 12", "والمثال: ستة"),
     ("المغرب", "2,25%", "ومن المغرب: الفائدة"),
   ]),
   dict(k="cta", at="ابوني فالقناة، كل", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="map", **MED, route=["Roma", "Casablanca", "plane"], at="ونتا، شنو أكثر", box=BIGMAP),
 ])),
]

THUMB = dict(
  title=[("غادي تطول فالمغرب؟", (236, 196, 96)), "6 شهور والبيرميسو", "والكريدي غلا"],
  num="20 €", numsub="زيادة فالشهر على الكريدي المتغير",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
