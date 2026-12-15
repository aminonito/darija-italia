import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-15.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-15-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-15-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_104 = "INPS msg 3267 del 14/10/2026 · L. 199/2025 c. 724 · BusinessOnline 15/12 e 26/10 · Invaliditaweb 6/11"
S_MAN = "Sky TG24 15/12/2026 · PMI.it 14/12 · registro 13-14/12 (ilSicilia, InformazioneFiscale, BusinessOnline)"
S_AGE = "registro 13-14/12 · SoldiOnline 10/12 + ANSA/L'Adige 9/12 (MIMIT) · Sky TG24 + ANSA 30/11 (Istat) · CGIL 13/12"
S_CON = "Ministero del Lavoro «Congedo parentale» · InformazioneFiscale · L. 199/2025 · calcoli nostri"
S_CASE = "Famiglia di fantasia · calcoli nostri · INPS msg 3267 · Ministero del Lavoro"
S_MAR = "Telquel 14/12 · Hespress 13/12 · La Vie éco 12/12 · MAP 22/9 · Lembra Conseil · LesMRE · Office des Changes"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
BP = ["PERMESSI L. 104", "TREDICESIMA", "TRATTENUTE", "NETTO"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · القانون 104 والكونجي", src=S_104, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="إلى ما زال ما مشترك", sub="الثلاثاء 15 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["man", "elder", "hijab"],
        say=[dict(who=0, text="كنعاون الواليد", at=1.5), dict(who=2, text="والكونجي ديال الولد؟", at=7.0, bg="gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=2, cards=[
     ["heart", "القانون 104", "controlli INPS"], ["pig-money", "الميزانية", "manovra 2027"],
     ["calendar", "الآجال", "15-31/12"], ["users", "الكونجي", "80%"]], gap=2.5),
   dict(k="map", view="north", pins=["Bologna"], labels=True, at="ومن بعد، مثال عملي", until="ومن المغرب، بنك المغرب", box=BIGMAP),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="ومن المغرب، بنك المغرب", until="وفالأخير، الأسئلة", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: القانون", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["briefcase", "مكتب الموظفين", "green"], ["scale", "القانون", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="القانون 104 تحت العين", at="الخبر الأول: القانون", until="نبداو بالأساس."),
   dict(k="people", at="نبداو بالأساس.", until="هاد الأيام كيخلصهم", box=FULL, people=["worker", "elder"],
        say=[dict(who=0, text="نهار مع الواليد", at=1.0, bg="green"), dict(who=1, text="الله يرضي عليك", at=5.0)]),
   dict(k="steps", at="هاد الأيام كيخلصهم", until="القانون ديال الميزانية ديال", box=WIDE, steps=[
     ["الخدام", "1"], ["المعلم كيخلص", "2"], ["الإينبس كترجع", "3"]], gap=2.0, check_after=99),
   dict(k="hub", at="القانون ديال الميزانية ديال", until="ونهار ربعطاش أكتوبر", box=HUBB, center=["building-bank", "المراقبة"],
        items=[["heart", "الأيام 104", "gold"], ["user", "الكونجي الطويل", "red"], ["users", "كونجي الولاد", "green"]], gap=1.5),
   dict(k="calendar", at="ونهار ربعطاش أكتوبر", until="شكون المعني؟", box=WIDE, day=14, month=10, sub="messaggio INPS 3267"),
   dict(k="cards", at="شكون المعني؟", until="والبداية هي التصريح", box=WIDE, cols=2, cards=[
     ["building-bank", "الوزارات", "Stato"], ["school", "المدارس", "scuola"], ["map-pin", "الكومونات", "enti locali"], ["building-hospital", "الصحة", "sanità"]], gap=1.2),
   dict(k="big", text="12/2026", sub="denuncia di dicembre · UNIEMENS / ListaPosPA", at="والبداية هي التصريح", until="شنو غادي يتكتب فيه؟"),
   dict(k="icons", at="شنو غادي يتكتب فيه؟", until="وإلى كنتي نتا اللي", box=ICO, cols=3, items=[
     ["calendar", "كل نهار", "gold"], ["clock", "الساعات", "blue"], ["id", "الكود فيسكال", "green"]], gap=1.8),
   dict(k="vs", at="وإلى كنتي نتا اللي", until="يعني الإينبس غادي", box=WIDE,
        right=dict(title="كتعاون", value="CF", sub="codice fiscale dell'assistito", icon="users", color="gold"),
        left=dict(title="عندك نتا", value="CF", sub="il tuo codice fiscale", icon="user", color="green"), gap=2.5),
   dict(k="warn", text="التصويرة كاملة · شهر بشهر", at="يعني الإينبس غادي"),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · تلاتة ديال الأيام: شنو دير", src=S_104, items=[
   dict(k="chapter", num="02", title="تلاتة ديال الأيام", at=0.2, until="القانون مية وربعة كيعطي"),
   dict(k="big", text="3", sub="giorni al mese · per persona assistita", at="القانون مية وربعة كيعطي", until="يعني إلى كانو جوج"),
   dict(k="people", at="يعني إلى كانو جوج", until="وهنا كاين المشكل", box=FULL, people=["man", "elder", "woman"],
        say=[dict(who=0, text="أنا جوج", at=0.6), dict(who=2, text="وأنا جوج", at=3.0, bg="red")]),
   dict(k="vs", at="وهنا كاين المشكل", until="وتقدر تشوف حتى", box=WIDE,
        right=dict(title="قبل", value="؟", sub="ogni lavoro separato", icon="briefcase", color="gold"),
        left=dict(title="دابا", value="+", sub="somma per codice fiscale", icon="calculator", color="green"), gap=3.0),
   dict(k="hub", at="وتقدر تشوف حتى", until="مثال: الواليد ديال سعيد", box=HUBB, center=["building-bank", "الإينبس"],
        items=[["calculator", "المجموع", "gold"], ["calendar", "نفس النهار", "red"], ["file-certificate", "الإعاقة", "green"]], gap=1.2),
   dict(k="map", view="north", pins=["Brescia"], labels=True, at="مثال: الواليد ديال سعيد", until="فهاد الشهر، سعيد", box=BIGMAP),
   dict(k="bars", at="فهاد الشهر، سعيد", until="وشي حاجة مهمة", box=BAR, bars=[
     ["سعيد", 2, "2", "blue"], ["حنان", 2, "2", "gold"], ["المجموع", 4, "4", "red"]]),
   dict(k="warn", text="كود فيسكال غالط = توضيح", at="وشي حاجة مهمة", until="إذن، شنو خاصك دير؟"),
   dict(k="steps", at="إذن، شنو خاصك دير؟", until="والأحسن تكتبو", box=WIDE, steps=[
     ["مكتب الموظفين", "1"], ["الكود فيسكال", "2"], ["الأيام والساعات", "3"], ["تفاهم العائلة", "4"]], gap=4.0, check_after=99),
   dict(k="people", at="والأحسن تكتبو", until="ورابعا، خلي عندك", box=FULL, people=["hijab", "man"],
        say=[dict(who=0, text="نكتبو الكالاندريي", at=0.5, bg="green"), dict(who=1, text="فكرة مزيانة", at=4.0)]),
   dict(k="icons", at="ورابعا، خلي عندك", until="وفالشركات الخاصة؟", box=ICO, cols=3, items=[
     ["file-certificate", "الفيربال", "gold"], ["file-text", "الطلبات", "blue"], ["mail", "الأجوبة", "green"]], gap=1.0),
   dict(k="vs", at="وفالشركات الخاصة؟", until="وعلاش هادشي كيهم", box=WIDE,
        right=dict(title="الشركات", value="؟", sub="messaggio separato", icon="building-factory", color="gold"),
        left=dict(title="القاعدة", value="3", sub="giorni al mese per tutti", icon="check", color="green"), gap=3.0),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="وعلاش هادشي كيهم", until="والأيام ديال مية وربعة حق", box=BIGMAP),
   dict(k="cards", at="والأيام ديال مية وربعة حق", until="وحتى الكونجيات ديال الولاد", box=WIDE, cols=2, cards=[
     ["scale", "حق", "diritto"], ["file-text", "وراق نقية", "documenti in ordine"]], gap=2.0),
   dict(k="cards", at="وحتى الكونجيات ديال الولاد", box=WIDE, cols=3, cards=[
     ["users", "80%", "congedo"], ["users", "30%", "congedo"], ["x", "0 €", "non retribuito"]], gap=1.5),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · الميزانية 2027 فاللجنة", src=S_MAN, items=[
   dict(k="chapter", num="03", title="الميزانية: التصويت رجع", at=0.2, until="اليوم، خمسطاش دجنبر، اللجنة"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="اليوم، خمسطاش دجنبر، اللجنة", until="وعاود نقولها", box=BIGMAP),
   dict(k="warn", text="مشروع · ماشي قانون", at="وعاود نقولها", until="شنو هو البرنامج؟"),
   dict(k="steps", at="شنو هو البرنامج؟", until="والأجل هو واحد", box=WIDE, steps=[
     ["اللجنة", "15-16/12"], ["القاعة", "18/12"], ["الشيوخ", "28-29/12"]], gap=2.5, check_after=99),
   dict(k="calendar", at="والأجل هو واحد", until="وشنو كيعني هادشي", box=WIDE, day=31, month=12, sub="Gazzetta Ufficiale · 1/1/2027"),
   dict(k="people", at="وشنو كيعني هادشي", until="شنو كاين فالتعديلات", box=FULL, people=["elder", "office"],
        say=[dict(who=0, text="البانسيون تبدلات؟", at=0.5), dict(who=1, text="حتى يخرج القانون", at=4.0, bg="gold")]),
   dict(k="cards", at="شنو كاين فالتعديلات", until="كاين قريب من ربعة", box=WIDE, cols=3, cards=[
     ["home", "الكوندونو", "condono"], ["school", "المدارس", "6.974 posti"], ["user", "الآبي", "dal 1996"]], gap=1.5),
   dict(k="big", text="4,26 M", sub="pratiche di condono pendenti (1985 · 1994 · 2003)", at="كاين قريب من ربعة", until="والفكرة هي يكون"),
   dict(k="vs", at="والفكرة هي يكون", until="ولكن التعديل باقي", box=WIDE,
        right=dict(title="الأجل", value="12", sub="mesi (proposta)", icon="clock", color="gold"),
        left=dict(title="بلا جواب", value="OK", sub="silenzio-assenso", icon="check", color="green"), gap=3.0),
   dict(k="big", text="~7.000", sub="posti nella scuola · taglio da stralciare", at="ثانيا، المدارس", until="ثالثا، الآبي سوسيال"),
   dict(k="people", at="ثالثا، الآبي سوسيال", until="ولكن، باقي ما تصوتش", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="جيت فالتسعينات", at=0.5), dict(who=1, text="تعديل · تسنى", at=4.5, bg="gold")]),
   dict(k="bars", at="رابعا، الطوموبيلات", until="وخامسا، الإيمو", box=BAR, bars=[
     ["دابا", 185, "185 kW", "gold"], ["2027", 200, "200 kW", "green"]]),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], labels=False, at="وخامسا، الإيمو", until="وشنو ما زال ما واضحش؟", box=BIGMAP),
   dict(k="vs", at="وشنو ما زال ما واضحش؟", until="والحاجة الأكيدة", box=WIDE,
        right=dict(title="مصدر 1", value="؟", sub="Quota 64 in manovra", icon="file-text", color="gold"),
        left=dict(title="مصدر 2", value="؟", sub="provvedimento separato", icon="file-text", color="red"), gap=3.0),
   dict(k="vs", at="والحاجة الأكيدة", until="ونصيحة: إلى شفتي", box=WIDE,
        right=dict(title="2026", value="1.000 €", sub="lordi", icon="coin-euro", color="gold"),
        left=dict(title="2027", value="1.032 €", sub="+3,2%", icon="trending-up", color="green"), gap=3.0),
   dict(k="warn", text="غير الجريدة الرسمية", at="ونصيحة: إلى شفتي"),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الفلوس والآجال ديال السيمانة", src=S_AGE, items=[
   dict(k="chapter", num="04", title="الفلوس والآجال", at=0.2, until="نبداو باليوم"),
   dict(k="calendar", at="نبداو باليوم", until="والعتبة ديال الإيزي", box=WIDE, day=15, month=12, sub="ADI · NoiPA"),
   dict(k="cards", at="والعتبة ديال الإيزي", until="وغدا، سطاش دجنبر", box=WIDE, cols=2, cards=[
     ["home", "الأدي", "ISEE ≤ 10.140 €"], ["building-bank", "نوي با", "tredicesima"]], gap=2.5),
   dict(k="calendar", at="وغدا، سطاش دجنبر", until="الأول، الكارطا", box=WIDE, day=16, month=12, sub="Carta · IMU"),
   dict(k="hub", at="الأول، الكارطا", until="الثاني، الصولد", box=HUBB, center=["credit-card", "الكارطا"],
        items=[["shopping-cart", "أول شرية", "green"], ["coin-euro", "500 €", "gold"], ["file-text", "ISEE 15.000", "blue"], ["clock", "حتى أكتوبر", "red"]], gap=1.5),
   dict(k="vs", at="الثاني، الصولد", until="مثال حسبناه", box=WIDE,
        right=dict(title="الدار ديالك", value="0 €", sub="abitazione principale", icon="home", color="green"),
        left=dict(title="الدار الثانية", value="IMU", sub="saldo 16/12", icon="home-dollar", color="gold"), gap=3.0),
   dict(k="text", text="500 € × 1,05 × 160 × 0,86% = 722,40 € · saldo ≈ 361 €", at="مثال حسبناه", until="ونهار سطاش وسبعطاش", y=540, size=56),
   dict(k="calendar", at="ونهار سطاش وسبعطاش", until="والتران؟", box=WIDE, day=17, month=12, sub="assegno unico 16-17/12"),
   dict(k="people", at="والتران؟", until="والليصانس؟", box=FULL, people=["student", "clerk"],
        say=[dict(who=0, text="مسافر غدا", at=0.5), dict(who=1, text="شوف الموقع", at=3.5, bg="gold")]),
   dict(k="bars", at="والليصانس؟", until="يعني خمسين لتر", box=BAR, bars=[
     ["البنزين", 1888, "1,888 €/l", "green"], ["المازوط", 2165, "2,165 €/l", "gold"]]),
   dict(k="vs", at="يعني خمسين لتر", until="والغلا؟", box=WIDE,
        right=dict(title="البنزين", value="94,40 €", sub="50 litri self", icon="gas-station", color="green"),
        left=dict(title="المازوط", value="108,25 €", sub="50 litri self", icon="gas-station", color="gold"), gap=3.0),
   dict(k="big", text="5,5%", sub="inflazione novembre · stima preliminare Istat", at="والغلا؟", until="يعني اللي كان كيخلص"),
   dict(k="bars", at="يعني اللي كان كيخلص", until="وشنو باقي حتى آخر", box=BAR, bars=[
     ["2025", 2000, "2.000 €", "blue"], ["2026", 2110, "2.110 €", "red"]]),
   dict(k="cards", at="وشنو باقي حتى آخر", until="وفيناير، من واحد", box=WIDE, cols=3, cards=[
     ["heart", "الماماوات", "720 €"], ["school", "الكريش", "2026"], ["file-text", "الإيزي", "scade 31/12"]], gap=2.0),
   dict(k="calendar", at="وفيناير، من واحد", until="إذن، دير ليستة", box=WIDE, day=10, month=1, sub="contributi colf · ott-dic"),
   dict(k="icons", at="إذن، دير ليستة", until="إلى عجبك هاد الشرح", box=ICO, cols=4, items=[
     ["calendar", "15/12", "gold"], ["calendar", "16/12", "red"], ["calendar", "17/12", "blue"], ["calendar", "31/12", "green"]], gap=0.8),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الكونجي الباريونطال", src=S_CON, items=[
   dict(k="chapter", num="05", title="الكونجي الباريونطال", at=0.2, until="هاد الموضوع درنا عليه"),
   dict(k="people", at="هاد الموضوع درنا عليه", until="هاد الحق كاين", box=FULL, people=["woman", "man", "child"],
        say=[dict(who=0, text="نبقى مع الولد", at=0.6), dict(who=1, text="وحتى أنا", at=4.0, bg="green")]),
   dict(k="icons", at="هاد الحق كاين", until="شحال ديال الوقت؟", box=ICO, cols=2, items=[
     ["briefcase", "بالكونطرا", "green"], ["building-bank", "الإينبس كتخلص", "blue"]], gap=1.0),
   dict(k="bars", at="شحال ديال الوقت؟", until="وحتى لشحال من عمر", box=BAR, bars=[
     ["الأم", 6, "6", "gold"], ["الأب", 6, "6", "blue"], ["الجوج", 10, "10 (11)", "green"]]),
   dict(k="big", text="14", sub="anni del figlio · dal 2026 (L. 199/2025)", at="وحتى لشحال من عمر", until="وشحال كتشد؟"),
   dict(k="vs", at="وشحال كتشد؟", until="مثال حسبناه: خلاص", box=WIDE,
        right=dict(title="قبل 6 سنين", value="80%", sub="3 mesi in tutto", icon="trending-up", color="green"),
        left=dict(title="الباقي", value="30%", sub="fino a 14 anni", icon="trending-down", color="gold"), gap=4.0),
   dict(k="bars", at="مثال حسبناه: خلاص", until="الفرق فشهر واحد", box=BAR, bars=[
     ["80%", 1200, "1.200 €", "green"], ["30%", 450, "450 €", "gold"]]),
   dict(k="big", text="2.250 €", sub="differenza in 3 mesi · stipendio 1.500 €", at="الفرق فشهر واحد", until="وهادشي كيبين"),
   dict(k="big", text="6", sub="anni del figlio · limite per l'80%", at="وهادشي كيبين", until="ورد البال: التلاتة"),
   dict(k="vs", at="ورد البال: التلاتة", until="كيفاش كتطلبو؟", box=WIDE,
        right=dict(title="من 2025", value="3", sub="mesi all'80%", icon="check", color="green"),
        left=dict(title="قبل 2025", value="؟", sub="chiedi al patronato", icon="users", color="gold"), gap=4.0),
   dict(k="steps", at="كيفاش كتطلبو؟", until="ونصيحة: الأب والأم", box=WIDE, steps=[
     ["SPID · CIE", "1"], ["الطلب فالإينبس", "2"], ["علم المعلم", "3"], ["الكونجي", "4"]], gap=2.5, check_after=99),
   dict(k="hub", at="ونصيحة: الأب والأم", until="مثال آخر حسبناه", box=HUBB, center=["users", "3 شهور"],
        items=[["user", "الأم 1,5", "gold"], ["user", "الأب 1,5", "blue"], ["check", "المجموع 3", "green"]], gap=1.5),
   dict(k="vs", at="مثال آخر حسبناه", until="والكونجي حق ديالك", box=WIDE,
        right=dict(title="80%", value="1.600 €", sub="stipendio 2.000 €", icon="coin-euro", color="green"),
        left=dict(title="30%", value="600 €", sub="stipendio 2.000 €", icon="coin-euro", color="gold"), gap=3.0),
   dict(k="people", at="والكونجي حق ديالك", until="ومن بعد، كما قلنا", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="شحال خديت من قبل؟", at=0.5), dict(who=1, text="شوفي الملف فالإينبس", at=6.0, bg="green")]),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="ومن بعد، كما قلنا", box=BIGMAP),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: عائلة رشيد", src=S_CASE, items=[
   dict(k="chapter", num="06", title="مثال عملي: عائلة رشيد", at=0.2, until="رشيد عندو تمنية"),
   dict(k="map", view="north", pins=["Bologna"], labels=True, at="رشيد عندو تمنية", until="المرا ديالو نادية", box=BIGMAP),
   dict(k="people", at="المرا ديالو نادية", until="والواليد ديال رشيد", box=FULL, people=["man", "hijab", "child"],
        say=[dict(who=0, text="رشيد · مدرسة", at=0.4), dict(who=1, text="نادية · 1.300 €", at=2.5, bg="gold")]),
   dict(k="people", at="والواليد ديال رشيد", until="الحالة الأولى", box=FULL, people=["elder", "woman"],
        say=[dict(who=0, text="عندي 104", at=0.5), dict(who=1, text="سلمى · مودينا", at=4.0, bg="green")]),
   dict(k="bars", at="الحالة الأولى", until="ولكن فدجنبر", box=BAR, bars=[
     ["رشيد", 2, "2", "blue"], ["سلمى", 1, "1", "gold"], ["نونبر", 3, "3", "green"]]),
   dict(k="vs", at="ولكن فدجنبر", until="ودابا، رشيد جاب", box=WIDE,
        right=dict(title="الفكرة", value="4", sub="2 + 2", icon="x", color="red"),
        left=dict(title="الاتفاق", value="3", sub="2 + 1", icon="check", color="green"), gap=3.0),
   dict(k="doc", at="ودابا، رشيد جاب", until="الحاجة الأولى: السطر", box=DOCB, title="BUSTA PAGA", rows=BP, focus=0, tag="04", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="الحاجة الأولى: السطر", until="الحاجة الثانية: الطريديسيما", box=DOCB, title="BUSTA PAGA", rows=BP, focus=0, tag="04 · L. 104", done=[], warn=[], doc_at=0.0),
   dict(k="doc", at="الحاجة الثانية: الطريديسيما", until="الحاجة الثالثة: الاقتطاعات", box=DOCB, title="BUSTA PAGA", rows=BP, focus=1, tag="03 · 13ª", done=[0], warn=[], doc_at=0.0),
   dict(k="doc", at="الحاجة الثالثة: الاقتطاعات", until="والحاجة الرابعة: النيتو", box=DOCB, title="BUSTA PAGA", rows=BP, focus=2, tag="02 · TRATTENUTE", done=[0, 1], warn=[], doc_at=0.0),
   dict(k="doc", at="والحاجة الرابعة: النيتو", until="ومن بعد، رشيد مشا", box=DOCB, title="BUSTA PAGA", rows=BP, focus=3, tag="01 · NETTO", done=[0, 1, 2], warn=[], doc_at=0.0),
   dict(k="people", at="ومن بعد، رشيد مشا", until="الحالة الثانية", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="الكود فيسكال ديال الواليد؟", at=0.5), dict(who=1, text="صحيح", at=4.0, bg="green")]),
   dict(k="big", text="2025", sub="آدم · nato a marzo 2025", at="الحالة الثانية", until="الحساب: ألف وتلات"),
   dict(k="bars", at="الحساب: ألف وتلات", until="الفرق فالشهر", box=BAR, bars=[
     ["80%", 1040, "1.040 €", "green"], ["30%", 390, "390 €", "gold"]]),
   dict(k="big", text="1.950 €", sub="differenza in 3 mesi · stipendio 1.300 €", at="الفرق فالشهر", until="ونادية خدامة فشركة"),
   dict(k="icons", at="وشنو خاصها تحضر؟", until="ورشيد، حيت خدام", box=ICO, cols=4, items=[
     ["id", "SPID · CIE", "blue"], ["file-text", "الكود فيسكال", "green"], ["calendar", "التواريخ", "gold"], ["receipt", "الريسيفوطا", "red"]], gap=1.0),
   dict(k="warn", text="القطاع العمومي: سول مكتب الموظفين", at="ورشيد، حيت خدام", until="وأربعة ديال الأخطاء"),
   dict(k="steps", at="وأربعة ديال الأخطاء", until="وفالأخير، رشيد سيفا", box=WIDE, steps=[
     ["بلا تفاهم", "1"], ["كود غالط", "2"], ["فات 6 سنين", "3"], ["بلا طلب", "4"]], gap=2.5, check_after=99, bad=True),
   dict(k="people", at="وفالأخير، رشيد سيفا", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="سيفيت الحسابات", at=0.5, bg="green")]),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="الخبر الأول: اليوم"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=True, at="الخبر الأول: اليوم", until="فهاد الاجتماع كيقررو", box=BIGMAP),
   dict(k="calendar", at="فهاد الاجتماع كيقررو", until="السعر دابا", box=WIDE, day=15, month=12, sub="Consiglio Bank Al-Maghrib"),
   dict(k="big", text="2,25%", sub="tasso direttore · attese: invariato", at="السعر دابا", until="وعلاش كيتكلمو"),
   dict(k="big", text="1,9%", sub="inflazione Marocco · ottobre 2026 (HCP)", at="وعلاش كيتكلمو", until="وبنك المغرب كان متوقع"),
   dict(k="big", text="4,4%", sub="crescita 2026 · previsione BAM (settembre)", at="وبنك المغرب كان متوقع", until="علاش كيهمك نتا؟"),
   dict(k="people", at="علاش كيهمك نتا؟", until="الخبر الثاني: الكريدي", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="الكريدي ديال الدار؟", at=0.5), dict(who=1, text="كل بنكة وشروطها", at=4.5, bg="gold")]),
   dict(k="map", **MED, route=["Torino", "Casablanca", "plane"], at="الخبر الثاني: الكريدي", until="يعني خاصك تجيب", box=BIGMAP),
   dict(k="vs", at="يعني خاصك تجيب", until="مثال حسبناه: دار", box=WIDE,
        right=dict(title="الكريدي", value="80%", sub="massimo · IGOC 2026", icon="building-bank", color="green"),
        left=dict(title="من جيبك", value="20%", sub="apporto", icon="wallet", color="gold"), gap=3.0),
   dict(k="bars", at="مثال حسبناه: دار", until="وشنو هي الشروط؟", box=BAR, bars=[
     ["الدار", 800000, "800.000 DH", "blue"], ["الكريدي", 640000, "640.000 DH", "green"], ["من جيبك", 160000, "160.000 DH", "gold"]]),
   dict(k="hub", at="وشنو هي الشروط؟", until="ولكن رد البال: هاد التمانين", box=HUBB, center=["home", "الشروط"],
        items=[["home", "السكن", "gold"], ["file-text", "وراق مترجمين", "blue"], ["currency-euro", "العملة الصعبة", "green"], ["building-bank", "تحويل كل شهر", "red"]], gap=2.0),
   dict(k="warn", text="الحد الأقصى · البنكة هي اللي كتقرر", at="ولكن رد البال: هاد التمانين", until="ونصيحة مهمة"),
   dict(k="icons", at="ونصيحة مهمة", until="وللناس اللي غادي يسافرو", box=ICO, cols=3, items=[
     ["chart-bar", "الكورس", "blue"], ["building-bank", "3 بنكات", "gold"], ["file-text", "الكونطرا", "green"]], gap=1.5),
   dict(k="hub", at="وللناس اللي غادي يسافرو", until="والبيرمي الإيطالي ديال", box=HUBB, center=["luggage", "السفر"],
        items=[["e-passport", "الباسبور", "blue"], ["receipt", "الريسيفوطا", "gold"], ["cash", "10.000 €", "red"], ["car", "180 يوم", "green"]], gap=1.5),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], labels=True, at="والبيرمي الإيطالي ديال", box=BIGMAP),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول:"),
   dict(k="people", at="السؤال الأول:", until="السؤال الثاني:", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="شركة خاصة؟", at=0.4), dict(who=1, text="3 أيام للجميع", at=4.0, bg="green")]),
   dict(k="people", at="السؤال الثاني:", until="السؤال الثالث:", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="طلب جديد؟", at=0.4), dict(who=1, text="لا", at=2.5, bg="green")]),
   dict(k="bars", at="السؤال الثالث:", until="السؤال الرابع:", box=BAR, bars=[
     ["أنا", 2, "2", "blue"], ["ختي", 1, "1", "gold"], ["الواليدة", 3, "3", "green"]]),
   dict(k="vs", at="السؤال الرابع:", until="السؤال الخامس:", box=WIDE,
        right=dict(title="قبل 6 سنين", value="80%", sub="3 mesi", icon="check", color="green"),
        left=dict(title="7 سنين", value="30%", sub="fino a 14", icon="x", color="red"), gap=2.0),
   dict(k="people", at="السؤال الخامس:", until="السؤال السادس:", box=FULL, people=["man", "child"],
        say=[dict(who=0, text="الأب حتى هو", at=0.4, bg="green")]),
   dict(k="people", at="السؤال السادس:", until="السؤال السابع:", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="خدامة فالدار", at=0.4), dict(who=1, text="سولي الباترونا", at=3.0, bg="gold")]),
   dict(k="people", at="السؤال السابع:", until="السؤال التامن:", box=FULL, people=["elder", "office"],
        say=[dict(who=0, text="الآبي تصادقات؟", at=0.4), dict(who=1, text="باقي لا", at=3.0, bg="red")]),
   dict(k="warn", text="كوطا 64: المصادر ما متفقينش", at="السؤال التامن:", until="السؤال التاسع:"),
   dict(k="big", text="1.032 €", sub="pensione 1.000 € · +3,2% (lordi)", at="السؤال التاسع:", until="السؤال العاشر:"),
   dict(k="map", **MED, route=["Milano", "Nador", "plane"], at="السؤال العاشر:", until="السؤال الحادي عشر:", box=BIGMAP),
   dict(k="calendar", at="السؤال الحادي عشر:", until="السؤال التاني عشر:", box=WIDE, day=16, month=12, sub="Carta · prima spesa"),
   dict(k="big", text="2,25%", sub="decisione BAM oggi", at="السؤال التاني عشر:", until="السؤال التالت عشر:"),
   dict(k="people", at="السؤال التالت عشر:", until="السؤال الربعطاش:", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="80% مضمونة؟", at=0.4), dict(who=1, text="البنكة كتقرر", at=3.5, bg="gold")]),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], labels=False, at="السؤال الربعطاش:", until="السؤال الخمسطاش:", box=BIGMAP),
   dict(k="calendar", at="السؤال الخمسطاش:", until="السؤال السطاش:", box=WIDE, day=28, month=2, sub="DSU 2027 · assegno pieno"),
   dict(k="people", at="السؤال السطاش:", until="السؤال السبعطاش:", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="الواليد فالمغرب", at=0.4), dict(who=1, text="سول الباترونا", at=3.5, bg="gold")]),
   dict(k="people", at="السؤال السبعطاش:", until="السؤال التمنطاش:", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="بالأيام؟", at=0.4), dict(who=1, text="حسب الكونطرا", at=3.0, bg="gold")]),
   dict(k="vs", at="السؤال التمنطاش:", box=WIDE,
        right=dict(title="الدار ديالك", value="0 €", sub="abitazione principale", icon="home", color="green"),
        left=dict(title="الدار الثانية", value="16/12", sub="saldo IMU", icon="home-dollar", color="gold"), gap=2.0),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص والتواريخ", at=0.2, until="الخبر الأول: من التصريح"),
   dict(k="rows", at="الخبر الأول: من التصريح", until="ودابا التواريخ", rows=[
     ("القانون 104", "3/mese", "الخبر الأول: من التصريح"),
     ("الميزانية", "18/12", "الخبر الثاني: الميزانية"),
     ("الفلوس", "15-17/12", "الخبر الثالث: الفلوس"),
     ("الكونجي", "80%", "الخبر الرابع: الكونجي"),
     ("المغرب", "2,25%", "ومن المغرب: بنك المغرب"),
   ]),
   dict(k="steps", at="ودابا التواريخ", until="غدا، سطاش دجنبر: الكارطا", box=WIDE, steps=[
     ["الأدي · نوي با", "15/12"], ["بنك المغرب", "15/12"]], gap=2.0, check_after=99),
   dict(k="steps", at="غدا، سطاش دجنبر: الكارطا", until="نهار واحد وتلاتين: الماماوات", box=WIDE, steps=[
     ["الكارطا · الإيمو", "16/12"], ["الأسينيو", "16-17/12"], ["القاعة", "18/12"]], gap=2.0, check_after=99),
   dict(k="steps", at="نهار واحد وتلاتين: الماماوات", until="تلاتة ديال النصائح", box=WIDE, steps=[
     ["الماماوات · الكريش", "31/12"], ["الخدامة فالدار", "10/1"]], gap=2.5, check_after=99),
   dict(k="hub", at="تلاتة ديال النصائح", until="سيفي هاد الفيديو", box=HUBB, center=["clipboard-check", "النصائح"],
        items=[["users", "تفاهم العائلة", "gold"], ["calculator", "حسب الشهور", "green"], ["scale", "الجريدة الرسمية", "red"]], gap=2.5),
   dict(k="people", at="سيفي هاد الفيديو", until="ابوني فالقناة، كل", box=FULL, people=["hijab", "man", "elder"],
        say=[dict(who=0, text="سيفيتو", at=1.0), dict(who=1, text="صيفطو لختي", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، كل", until="ونتا، واش كتاخد", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="people", at="ونتا، واش كتاخد", box=FULL, people=["woman", "girl"],
        say=[dict(who=0, text="كنعاون الواليدة", at=0.5, bg="gold"), dict(who=1, text="كتب فالكومونتير", at=3.0)]),
 ]),
]

THUMB = dict(
  title=[("القانون 104 والكونجي", (236, 196, 96)), "الإينبس كتشوف كل نهار", "و3 شهور بـ80 فالمية"],
  num="3", numsub="أيام فالشهر · ماشي لكل واحد",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
