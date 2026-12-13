import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-13.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-13-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-13-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_AU = "InformazioneFiscale 26/11/2026 · Money.it 25-30/11/2026 · QuiFinanza 24/11/2026 · D.M. MEF 13/11/2026 (GU 24/11)"
S_MAN = "InformazioneFiscale 11/12/2026 · BusinessOnline 9/12/2026 · OrizzonteScuola 3/12/2026 · QuiFinanza 9/12/2026"
S_PAY = "BusinessOnline 10/12/2026 · RDS 1/12/2026 (msg INPS 3923) · Studenti.it 11/12 · msg INPS 3649/2026"
S_SCAD = "Studenti.it 11/12/2026 · BusinessOnline 10/12 · Min. Lavoro circ. 7185 · Comuni di Verona e Livorno (IMU)"
S_ROAD = "ANSA/L'Adige 2/12/2026 · ANSA/SoldiOnline 10/12/2026 (MIMIT) · Money.it · Studenti.it · Reg. CE 261/2004"
S_CASE = "Esempio di fantasia · calcoli nostri · stime +3,2% (InformazioneFiscale, Money.it)"
S_MAR = "Hespress 7/12/2026 (BAM) · Bladi 10/12/2026 · registro 11/12 (rimesse) · CGN, InvestireOggi (IVIE)"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
ISEE = ["VALORE ISEE", "ISEE MINORENNI", "NUCLEO FAMILIARE", "SCADENZA"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · الأسينيو أونيكو 2027", src=S_AU, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="إلى ما زال ما مشترك", sub="الحد 13 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["hijab", "man", "child"],
        say=[dict(who=0, text="الأسينيو غادي يزيد؟", at=1.5), dict(who=1, text="وإيمتا؟", at=7.0, bg="gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["users", "الأسينيو", "assegno unico 2027"], ["pig-money", "الميزانية", "manovra · pensioni"], ["building-bank", "الإينبس", "pagamenti"],
     ["calendar", "الآجال", "31/12"], ["gas-station", "المازوط", "prezzi · scioperi"], ["home", "المغرب", "ISEE · DH"]], gap=3.0),
   dict(k="map", view="north", pins=["Torino"], labels=True, at="ومن بعد، مثال عملي", until="ومن المغرب، الدار", box=BIGMAP),
   dict(k="map", **MED, route=["Torino", "Casablanca", "plane"], at="ومن المغرب، الدار", until="وفالأخير، الأسئلة", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: الأسينيو", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "الكاف", "green"], ["scale", "القانون", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الأسينيو أونيكو 2027", at="الخبر الأول: الأسينيو", until="كل عام، المبالغ"),
   dict(k="big", text="3,2%", sub="stima · adeguamento 2027", at="كل عام، المبالغ", until="هاد النسبة خرجات"),
   dict(k="calendar", at="هاد النسبة خرجات", until="ولكن رد البال", box=WIDE, day=24, month=11, sub="D.M. MEF · Gazzetta Ufficiale"),
   dict(k="warn", text="تقدير · الرقم النهائي فالسيركولار ديال الإينبس", at="ولكن رد البال", until="إلى تأكدات هاد النسبة"),
   dict(k="vs", at="إلى تأكدات هاد النسبة", until="والمينيموم، دابا", box=WIDE,
        right=dict(title="2026", value="203,80 €", sub="massimo · figlio", icon="coin-euro", color="gold"),
        left=dict(title="2027", value="210,32 €", sub="stima", icon="trending-up", color="green"), gap=4.0),
   dict(k="vs", at="والمينيموم، دابا", until="والعتبة ديال الإيزي", box=WIDE,
        right=dict(title="2026", value="58,30 €", sub="minimo", icon="coin-euro", color="gold"),
        left=dict(title="2027", value="60,17 €", sub="stima", icon="trending-up", color="green"), gap=3.0),
   dict(k="bars", at="والعتبة ديال الإيزي", until="وحتى الزيادات للولاد", box=BAR, bars=[
     ["2026", 17468, "17.468 €", "gold"], ["2027", 18027, "18.027 €", "green"]]),
   dict(k="people", at="وحتى الزيادات للولاد", until="والعتبة الفوقانية", box=FULL, people=["woman", "child"],
        say=[dict(who=0, text="وولدي عندو إعاقة؟", at=0.5), dict(who=1, text="حتى هي كتزاد", at=4.0, bg="green")]),
   dict(k="text", text="soglia minimo: da 46.582 € a ~48.073 € (stima)", at="والعتبة الفوقانية", until="شحال هادشي فالجيب؟", y=540, size=60),
   dict(k="bars", at="شحال هادشي فالجيب؟", until="ودابا السؤال المهم", box=BAR, bars=[
     ["2026", 611, "611 €", "gold"], ["2027", 631, "631 €", "green"]]),
   dict(k="people", at="ودابا السؤال المهم", until="المصادر كتقول", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="إيمتا الزيادة؟", at=0.3), dict(who=1, text="من فبراير", at=2.0, bg="green")]),
   dict(k="steps", at="المصادر كتقول", box=WIDE, steps=[
     ["يناير · القديم", "01"], ["فبراير · الجديد", "02"], ["مارس · الفرق", "03"]], gap=3.0, check_after=99),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الميزانية والبانسيونات", src=S_MAN, items=[
   dict(k="chapter", num="02", title="الميزانية والبانسيونات", at=0.2, until="القانون ديال الميزانية"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="القانون ديال الميزانية", until="الحكومة دخلات", box=BIGMAP),
   dict(k="vs", at="الحكومة دخلات", until="والتصويت فاللجنة", box=WIDE,
        right=dict(title="3 دجنبر", value="20", sub="emendamenti", icon="file-text", color="blue"),
        left=dict(title="10 دجنبر", value="5", sub="emendamenti", icon="file-text", color="gold"), gap=3.5),
   dict(k="steps", at="والتصويت فاللجنة", until="أشنو اللي كيهمنا؟", box=WIDE, steps=[
     ["اللجنة", "15/12"], ["القاعة", "18/12"], ["الشيوخ", "..."], ["القانون", "31/12"]], gap=2.0, check_after=99),
   dict(k="hub", at="أشنو اللي كيهمنا؟", until="المشكل كان", box=HUBB, center=["building-bank", "الآبي سوسيال"],
        items=[["briefcase", "النازبي سالات", "gold"], ["heart", "كتعتني بشي واحد", "green"], ["user", "الإعاقة", "blue"], ["tool", "خدمة صعيبة", "red"]], gap=1.6),
   dict(k="big", text="1.500 €", sub="APE sociale · massimo", at="المشكل كان", until="وهادشي كيهم بزاف"),
   dict(k="people", at="وهادشي كيهم بزاف", until="دابا، الحكومة قدمات", box=FULL, people=["worker", "elder"],
        say=[dict(who=0, text="بديت فـ2002", at=0.5), dict(who=1, text="حتى أنا من بعد 96", at=4.0, bg="gold")]),
   dict(k="vs", at="دابا، الحكومة قدمات", until="ثانيا، الزيادة", box=WIDE,
        right=dict(title="دابا", value="لا", sub="contributivi puri", icon="x", color="red"),
        left=dict(title="التعديل", value="؟", sub="emendamento · da votare", icon="file-text", color="gold"), gap=3.0),
   dict(k="warn", text="تعديل · ماشي قانون", at="ولكن رد البال: هذا", until="وإلى دخل، غادي"),
   dict(k="text", text="requisiti e soglia: circolare INPS dopo la legge", at="وإلى دخل، غادي", until="ثانيا، الزيادة", y=880, size=46),
   dict(k="vs", at="ثانيا، الزيادة", until="هاد الزيادة كاملة", box=WIDE,
        right=dict(title="2026", value="1.000 €", sub="lordi", icon="coin-euro", color="gold"),
        left=dict(title="2027", value="1.032 €", sub="+3,2%", icon="trending-up", color="green"), gap=3.5),
   dict(k="bars", at="هاد الزيادة كاملة", until="ثالثا، شنو ما دخلش؟", box=BAR, bars=[
     ["4×", 2447, "2.447 €", "green"], ["5×", 3059, "3.059 € ?", "gold"]]),
   dict(k="text", text="oltre 10 volte il minimo: 32% dell'adeguamento", at="وكلما كانت البانسيون", until="وكاين اقتراح", y=880, size=46),
   dict(k="cards", at="ثالثا، شنو ما دخلش؟", until="ورابعا، بونوس", box=WIDE, cols=2, cards=[
     ["clock", "الكوطا 64", "rinviata"], ["user", "أوبسيون دونا", "fuori dal testo"]], gap=2.5),
   dict(k="vs", at="ورابعا، بونوس", until="وفالمدرسة، الحكومة", box=WIDE,
        right=dict(title="2026 · قانون", value="60 €", sub="domanda 31/12", icon="heart", color="green"),
        left=dict(title="2027 · مشروع", value="100 €", sub="proposta", icon="clock", color="gold"), gap=3.0),
   dict(k="map", view="italy", pins=["Roma", "Milano", "Napoli"], labels=False, at="وفالمدرسة، الحكومة", until="أما البونوس ديال هاد العام", box=BIGMAP),
   dict(k="calendar", at="أما البونوس ديال هاد العام", until="نصيحة: ما تصدقش", box=WIDE, day=31, month=12, sub="bonus mamme 2026 · domanda"),
   dict(k="people", at="نصيحة: ما تصدقش", box=FULL, people=["girl", "office"],
        say=[dict(who=0, text="شفت فيديو بونوس جديد", at=0.3), dict(who=1, text="تسنى الجريدة الرسمية", at=2.8, bg="red")]),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · فلوس الإينبس فهاد السيمانة", src=S_PAY, items=[
   dict(k="chapter", num="03", title="فلوس الإينبس", at=0.2, until="نبداو بالأسينيو"),
   dict(k="calendar", at="نبداو بالأسينيو", until="واللي عندهم طلب جديد", box=WIDE, day=16, month=12, sub="16-17/12 · assegno unico"),
   dict(k="people", at="واللي عندهم طلب جديد", until="ثانيا، الأدي", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="بدلت الإيبان", at=0.5), dict(who=1, text="آخر الشهر", at=4.0, bg="gold")]),
   dict(k="calendar", at="ثانيا، الأدي", until="العتبة ديال الإيزي ديال الأدي", box=WIDE, day=15, month=12, sub="ADI · prima rata"),
   dict(k="big", text="10.140 €", sub="ISEE · ADI", at="العتبة ديال الإيزي ديال الأدي", until="وللشباب ما بين"),
   dict(k="cards", at="وللشباب ما بين", until="ثالثا، النازبي", box=WIDE, cols=2, cards=[
     ["school", "التكوين", "SFL · 18-59"], ["coin-euro", "500 €", "al mese · 12 mesi"]], gap=2.0),
   dict(k="people", at="ثالثا، النازبي", until="وإلى ما وصلاتكش", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="النازبي إيمتا؟", at=0.5), dict(who=1, text="شوف الفاسيكولو", at=4.0)]),
   dict(k="icons", at="وإلى ما وصلاتكش", until="ولكن كاين خبر مزيان", box=ICO, cols=3, items=[
     ["credit-card", "IBAN", "blue"], ["mail", "الرسائل", "gold"], ["phone", "IO", "green"]], gap=1.0),
   dict(k="big", text="20.000 €", sub="NASpI · CIG · reddito massimo", at="ولكن كاين خبر مزيان", until="النسبة هي سبعة"),
   dict(k="bars", at="النسبة هي سبعة", until="هادشي كيتعطى أوطوماتيكي", box=BAR, bars=[
     ["8.500 €", 7.1, "7,1%", "green"], ["15.000 €", 5.3, "5,3%", "gold"], ["20.000 €", 4.8, "4,8%", "blue"]]),
   dict(k="steps", at="هادشي كيتعطى أوطوماتيكي", until="رد البال: الديس كول", box=WIDE, steps=[
     ["أوطوماتيكي", "1"], ["من يناير", "2"], ["من بعد 9/12", "3"]], gap=2.0, check_after=99),
   dict(k="warn", text="DIS-COLL ماشي داخلة", at="رد البال: الديس كول", until="رابعا، البانسيونات"),
   dict(k="calendar", at="رابعا، البانسيونات", until="وبعض المتقاعدين", box=WIDE, day=1, month=12, sub="pensione + tredicesima"),
   dict(k="big", text="154,94 €", sub="importo aggiuntivo · max", at="وبعض المتقاعدين", until="هاد الزيادة كتعطى"),
   dict(k="bars", at="هاد الزيادة كتعطى", until="وماشي للناس", box=BAR, bars=[
     ["كاملة", 7954, "7.954 €", "green"], ["ناقصة", 8108, "8.108 €", "gold"]]),
   dict(k="people", at="وماشي للناس", until="وخامسا، الخدامين", box=FULL, people=["elder", "office"],
        say=[dict(who=0, text="أنا عندي غير السوسيالي", at=0.3), dict(who=1, text="ماشي داخل", at=3.0, bg="red")]),
   dict(k="map", view="italy", pins=["Roma", "Torino", "Bari"], labels=False, at="وخامسا، الخدامين", until="وشوف الفيشا", box=BIGMAP),
   dict(k="doc", at="وشوف الفيشا", box=DOCB, title="BUSTA PAGA", rows=["TREDICESIMA", "CONGUAGLIO", "NETTO"], focus=1, tag="CONGUAGLIO", done=[0], warn=[], doc_at=0.3),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الآجال قبل آخر العام", src=S_SCAD, items=[
   dict(k="chapter", num="04", title="الآجال قبل آخر العام", at=0.2, until="باقيين تمنطاش يوم"),
   dict(k="big", text="18", sub="يوم باقيين فـ2026", at="باقيين تمنطاش يوم", until="أول حاجة، وهادي"),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="أول حاجة، وهادي", until="اليوم، نهار تلطاش", box=BIGMAP),
   dict(k="calendar", at="اليوم، نهار تلطاش", until="والكليك داي غادي", box=R_BOX, day=13, month=12, sub="20:00 · decreto flussi"),
   dict(k="steps", at="والكليك داي غادي", until="الحاجة الثانية", box=WIDE, steps=[
     ["12/1", "01"], ["9/2", "02"], ["16/2", "03"], ["18/2", "04"]], gap=1.5, check_after=99),
   dict(k="warn", text="الطلب ما كيتشراش · نصب", at="عاود نقولها", until="الحاجة الثانية"),
   dict(k="calendar", at="الحاجة الثانية", until="ماشي خاصك تخسر", box=WIDE, day=16, month=12, sub="Carta Dedicata a te · 500 €"),
   dict(k="hub", at="ماشي خاصك تخسر", until="الحاجة الثالثة", box=HUBB, center=["credit-card", "الكارطا"],
        items=[["shopping-cart", "شرية صغيرة", "green"], ["calendar", "حتى أكتوبر", "blue"], ["file-text", "الإيزي 15.000", "gold"], ["building-store", "الكوموني", "red"]], gap=1.4),
   dict(k="vs", at="الحاجة الثالثة", until="والخدامات فالديور", box=WIDE,
        right=dict(title="فالشهر", value="60 €", sub="bonus mamme", icon="heart", color="green"),
        left=dict(title="الطلب", value="31/12", sub="INPS · patronato", icon="calendar", color="gold"), gap=3.0),
   dict(k="people", at="والخدامات فالديور", until="مثال: ماما", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="أنا خدامة فالديور", at=0.3), dict(who=1, text="ماشي داخلة", at=2.0, bg="red")]),
   dict(k="text", text="10 mesi × 60 € = 600 €", at="مثال: ماما", until="الحاجة الرابعة", y=540, size=72),
   dict(k="cards", at="الحاجة الرابعة", until="الحاجة الخامسة", box=WIDE, cols=2, cards=[
     ["baby-carriage", "الكريش", "bonus nido"], ["calendar", "31/12", "domanda 2026"]], gap=2.0),
   dict(k="calendar", at="الحاجة الخامسة", until="والحاجة السادسة", box=WIDE, day=31, month=12, sub="ISEE 2026 · scade"),
   dict(k="map", view="north", pins=["Verona"], labels=True, at="والحاجة السادسة", until="مثال حسبناه", box=BIGMAP),
   dict(k="text", text="500 € × 1,05 × 160 × 0,86% = 722,40 €", at="مثال حسبناه", until="نصيحة: دير ليستة", y=540, size=60),
   dict(k="icons", at="نصيحة: دير ليستة", until="وإلى عجبك هاد الشرح", box=ICO, cols=3, items=[
     ["phone", "التيليفون", "blue"], ["calendar", "قبل بيومين", "gold"], ["check", "دير الخطوة", "green"]], gap=1.0),
   dict(k="cta", at="وإلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · المازوط والإضرابات", src=S_ROAD, items=[
   dict(k="chapter", num="05", title="المازوط والإضرابات", at=0.2, until="الخبر مزيان شوية"),
   dict(k="bars", at="حسب الأرقام ديال الوزارة", until="فالأوطوروت، الثمن", box=BAR, bars=[
     ["2/12", 1906, "1,906 €", "gold"], ["10/12", 1888, "1,888 €", "green"]]),
   dict(k="text", text="gasolio self: da 2,179 a 2,165 €/l", at="والمازوط لجوج أورو وستطاش", until="فالأوطوروت، الثمن", y=880, size=50),
   dict(k="vs", at="فالأوطوروت، الثمن", until="شحال هادشي فالجيب؟", box=WIDE,
        right=dict(title="البنزين", value="1,924 €", sub="autostrada", icon="gas-station", color="gold"),
        left=dict(title="المازوط", value="2,202 €", sub="autostrada", icon="gas-station", color="red"), gap=2.5),
   dict(k="vs", at="شحال هادشي فالجيب؟", until="الهبوط صغير", box=WIDE,
        right=dict(title="2/12", value="95,30 €", sub="50 l benzina", icon="car", color="gold"),
        left=dict(title="10/12", value="94,40 €", sub="50 l benzina", icon="trending-down", color="green"), gap=3.5),
   dict(k="people", at="الهبوط صغير", until="والفرق بين البلايص", box=FULL, people=["man", "worker"],
        say=[dict(who=0, text="غادي نسافر بالطوموبيل", at=0.5), dict(who=1, text="قارن الأثمنة", at=4.0, bg="green")]),
   dict(k="text", text="50 l × 0,10 € = 5 €", at="والفرق بين البلايص", until="ودابا الإضرابات", y=880, size=60),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="ودابا الإضرابات", until="نهار خمسطاش دجنبر، إضراب", box=BIGMAP),
   dict(k="steps", at="نهار خمسطاش دجنبر، إضراب", until="الخبر المزيان: من", box=WIDE, steps=[
     ["فيوميتشينو · تشامبينو", "14/12"], ["الطاكسي · بولونيا", "15/12"], ["إيطالو", "16/12"]], gap=2.0, check_after=99),
   dict(k="calendar", at="الخبر المزيان: من", until="ولكن الكالندريي", box=WIDE, day=18, month=12, sub="franchigia · fino al 7/1"),
   dict(k="people", at="ولكن الكالندريي", until="وإلى التران ديالك", box=FULL, people=["student", "clerk"],
        say=[dict(who=0, text="التران ديالي؟", at=0.3), dict(who=1, text="شوف السيت", at=2.5, bg="gold")]),
   dict(k="icons", at="وإلى التران ديالك", until="وإلى الطيارة ديالك", box=ICO, cols=3, items=[
     ["train", "تبدل التران", "blue"], ["cash", "ترجع الفلوس", "green"], ["clock", "ترانات مضمونة", "gold"]], gap=1.2),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="وإلى الطيارة ديالك", until="مثلا طيارة من ميلانو", box=BIGMAP),
   dict(k="big", text="400 €", sub="ritardo da 3 ore · Milano-Casablanca", at="مثلا طيارة من ميلانو", until="احتافظ بالكارطا"),
   dict(k="hub", at="وللي غادي للمغرب", box=HUBB, center=["luggage", "السفر"],
        items=[["e-passport", "الباسبور", "blue"], ["id", "البيرميسو", "green"], ["plane", "مباشرة", "gold"], ["cash", "10.000 €", "red"]], gap=1.5),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: عائلة نادية", src=S_CASE, items=[
   dict(k="chapter", num="06", title="مثال عملي: عائلة نادية", at=0.2, until="نادية وكريم، ساكنين"),
   dict(k="map", view="north", pins=["Torino"], labels=True, at="نادية وكريم، ساكنين", until="الإيزي ديالهم ديال", box=BIGMAP),
   dict(k="people", at="الإيزي ديالهم ديال", until="نادية جابت الورقة", box=FULL, people=["hijab", "man", "child"],
        say=[dict(who=0, text="الإيزي 15.000", at=0.5), dict(who=1, text="407,60 فالشهر", at=6.0, bg="green")]),
   dict(k="doc", at="نادية جابت الورقة", until="الحاجة الأولى، الفالور", box=DOCB, title="ATTESTAZIONE ISEE", rows=ISEE, focus=0, tag="04", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="الحاجة الأولى، الفالور", until="الحاجة الثانية، الإيزي", box=DOCB, title="ATTESTAZIONE ISEE", rows=ISEE, focus=0, tag="04 · VALORE ISEE", done=[], warn=[], doc_at=0.0),
   dict(k="doc", at="الحاجة الثانية، الإيزي", until="الحاجة الثالثة، النوكليو", box=DOCB, title="ATTESTAZIONE ISEE", rows=ISEE, focus=1, tag="03 · ISEE MINORENNI", done=[0], warn=[], doc_at=0.0),
   dict(k="doc", at="الحاجة الثالثة، النوكليو", until="والحاجة الرابعة، والمهمة", box=DOCB, title="ATTESTAZIONE ISEE", rows=ISEE, focus=2, tag="02 · NUCLEO", done=[0, 1], warn=[], doc_at=0.0),
   dict(k="doc", at="والحاجة الرابعة، والمهمة", until="دابا، شنو غادي يوقع", box=DOCB, title="ATTESTAZIONE ISEE", rows=ISEE, focus=3, tag="01 · SCADENZA 31/12", done=[0, 1, 2], warn=[3], doc_at=0.0),
   dict(k="bars", at="دابا، شنو غادي يوقع", until="وحاجة أخرى", box=BAR, bars=[
     ["2026", 407.6, "407,60 €", "gold"], ["2027", 420.64, "420,64 €", "green"]]),
   dict(k="text", text="+13,04 €/mese · ~156 €/anno (stima)", at="يعني تلطاش أورو", until="وحاجة أخرى", y=880, size=52),
   dict(k="vs", at="وحاجة أخرى", until="فيناير، غادي يشدو", box=WIDE,
        right=dict(title="2026", value="17.468 €", sub="soglia", icon="x", color="red"),
        left=dict(title="2027", value="18.027 €", sub="ISEE 17.800 · ok", icon="check", color="green"), gap=3.5),
   dict(k="steps", at="فيناير، غادي يشدو", until="ولكن، كاين شرط", box=WIDE, steps=[
     ["يناير", "407,60"], ["فبراير", "420,64"], ["مارس", "+13,04"]], gap=2.0, check_after=99),
   dict(k="calendar", at="ولكن، كاين شرط", until="ولكن إلى تعطلو", box=WIDE, day=28, month=2, sub="DSU 2027 · importo pieno"),
   dict(k="vs", at="ولكن إلى تعطلو", until="إلى دارو الإيزي قبل", box=WIDE,
        right=dict(title="فالوقت", value="420 €", sub="ISEE entro febbraio", icon="check", color="green"),
        left=dict(title="تعطلو", value="120 €", sub="minimo da marzo", icon="x", color="red"), gap=3.5),
   dict(k="calendar", at="إلى دارو الإيزي قبل", until="شنو خاص نادية", box=WIDE, day=30, month=6, sub="arretrati da marzo"),
   dict(k="icons", at="شنو خاص نادية", until="ثانيا، من نهار واحد", box=ICO, cols=4, items=[
     ["id", "الكارطا", "blue"], ["file-text", "الكود فيسكال", "gold"], ["home", "الكرا", "green"], ["building-bank", "الكونطوات", "red"]], gap=1.0),
   dict(k="steps", at="ثانيا، من نهار واحد", until="ورابعا، الدار ديال", box=WIDE, steps=[
     ["1/1 · SPID", "INPS"], ["الكاف", "CAF"], ["الإيبان", "IBAN"]], gap=2.0, check_after=99),
   dict(k="map", **MED, route=["Torino", "Nador", "plane"], at="ورابعا، الدار ديال", until="أربعة ديال الأخطاء", box=BIGMAP),
   dict(k="steps", at="أربعة ديال الأخطاء", box=WIDE, steps=[
     ["تسنى مارس", "1"], ["صولد اليوم", "2"], ["نسيان شي واحد", "3"], ["بلا ما تشوف", "4"]], gap=2.5, check_after=99, bad=True),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="بزاف ديال المغاربة"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Nador"], labels=True, at="بزاف ديال المغاربة", until="الجواب هو إيه", box=BIGMAP),
   dict(k="people", at="الجواب هو إيه", until="والكونطو فالبنكة", box=FULL, people=["elder", "office"],
        say=[dict(who=0, text="الدار ديال البلاد؟", at=0.2), dict(who=1, text="إيه · كتدخل", at=2.5, bg="green")]),
   dict(k="hub", at="والكونطو فالبنكة", until="علاش هادشي مهم؟", box=HUBB, center=["file-text", "الإيزي 2027"],
        items=[["home", "الدار فالمغرب", "gold"], ["building-bank", "الكونطو", "blue"], ["briefcase", "دخل 2025", "green"], ["calendar", "31/12/2025", "red"]], gap=1.5),
   dict(k="warn", text="إلى ما صرحتيش: ترجع الفلوس + عقوبات", at="علاش هادشي مهم؟", until="وجيب معاك الوراق"),
   dict(k="icons", at="وجيب معاك الوراق", until="الخبر الثاني: الدرهم", box=ICO, cols=3, items=[
     ["file-certificate", "عقد الملكية", "gold"], ["home", "المساحة", "blue"], ["building-bank", "صولد 31/12", "green"]], gap=1.2),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="الخبر الثاني: الدرهم", until="حسب الأرقام ديال بنك", box=BIGMAP),
   dict(k="vs", at="حسب الأرقام ديال بنك", until="نصيحة: ماشي غير الكورس", box=WIDE,
        right=dict(title="الأورو", value="=", sub="quasi stabile", icon="currency-euro", color="green"),
        left=dict(title="الدولار", value="-0,8%", sub="26/11 - 2/12", icon="trending-down", color="red"), gap=3.0),
   dict(k="people", at="نصيحة: ماشي غير الكورس", until="الخبر الثالث", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="شحال الكوميسيون؟", at=0.5), dict(who=1, text="قارن قبل", at=3.0, bg="gold")]),
   dict(k="big", text="116,8 Mld DH", sub="rimesse MRE · fine ottobre", at="الخبر الثالث", until="الخبر الرابع"),
   dict(k="cards", at="الخبر الرابع", until="ولكن رد البال: الباسبور", box=WIDE, cols=2, cards=[
     ["calendar", "المواعيد", "online"], ["file-text", "الطلبات", "piattaforma"]], gap=2.0),
   dict(k="warn", text="الباسبور: الحضور شخصيا", at="ولكن رد البال: الباسبور", until="إذن، إلى غادي تجدد"),
   dict(k="map", view="italy", pins=["Milano", "Roma"], labels=False, at="إذن، إلى غادي تجدد", until="والخبر الخامس", box=BIGMAP),
   dict(k="hub", at="والخبر الخامس", box=HUBB, center=["world", "قبل السفر"],
        items=[["license", "إي روخصتي", "blue"], ["file-certificate", "الفيش", "gold"], ["car", "180 يوم", "green"], ["cash", "10.000 €", "red"]], gap=1.5),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول:"),
   dict(k="people", at="السؤال الأول:", until="السؤال الثاني:", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="الزيادة تقررات؟", at=0.4), dict(who=1, text="تقدير · السيركولار", at=4.0, bg="gold")]),
   dict(k="steps", at="السؤال الثاني:", until="السؤال الثالث:", box=WIDE, steps=[
     ["يناير", "="], ["فبراير", "+"], ["مارس", "+ يناير"]], gap=1.5, check_after=99),
   dict(k="people", at="السؤال الثالث:", until="السؤال الرابع:", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="الأسينيو غادي يتقطع؟", at=0.4), dict(who=1, text="لا · حتى فبراير", at=3.5, bg="green")]),
   dict(k="people", at="السؤال الرابع:", until="السؤال الخامس:", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="بديت فـ2002", at=0.4), dict(who=1, text="تعديل · تسنى", at=4.0, bg="gold")]),
   dict(k="vs", at="السؤال الخامس:", until="السؤال السادس:", box=WIDE,
        right=dict(title="2026", value="1.500 €", sub="lordi", icon="coin-euro", color="gold"),
        left=dict(title="2027", value="1.548 €", sub="+3,2%", icon="trending-up", color="green"), gap=2.5),
   dict(k="people", at="السؤال السادس:", until="السؤال السابع:", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="فلوس زايدة مع النازبي؟", at=0.4), dict(who=1, text="شوف الفاسيكولو", at=4.0, bg="green")]),
   dict(k="calendar", at="السؤال السابع:", until="السؤال التامن:", box=WIDE, day=16, month=12, sub="Carta · prima spesa"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Nador"], labels=True, at="السؤال التامن:", until="السؤال التاسع:", box=BIGMAP),
   dict(k="people", at="السؤال التاسع:", until="السؤال العاشر:", box=FULL, people=["student", "clerk"],
        say=[dict(who=0, text="الطيارة من روما", at=0.4), dict(who=1, text="شوف السيت", at=3.0, bg="gold")]),
   dict(k="people", at="السؤال العاشر:", until="السؤال الحادي عشر:", box=FULL, people=["hijab", "office"],
        say=[dict(who=0, text="خدامة فالديور", at=0.4), dict(who=1, text="ماشي داخلة", at=3.0, bg="red")]),
   dict(k="people", at="السؤال الحادي عشر:", until="السؤال التاني عشر:", box=FULL, people=["man", "worker"],
        say=[dict(who=0, text="عطيني الفلوس", at=0.4, bg="red"), dict(who=1, text="هادا نصب", at=3.5, bg="gold")]),
   dict(k="vs", at="السؤال التاني عشر:", until="السؤال التالت عشر:", box=WIDE,
        right=dict(title="2026", value="60 €", sub="legge", icon="heart", color="green"),
        left=dict(title="2027", value="100 €", sub="proposta", icon="clock", color="gold"), gap=2.5),
   dict(k="cards", at="السؤال التالت عشر:", until="السؤال الربعطاش:", box=WIDE, cols=2, cards=[
     ["users", "الأسينيو", "figli · ISEE"], ["home", "الأدي", "ISEE 10.140"]], gap=2.0),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="السؤال الربعطاش:", box=BIGMAP),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص والتواريخ", at=0.2, until="الخبر الأول: الأسينيو"),
   dict(k="rows", at="الخبر الأول: الأسينيو", until="والمثال العملي", rows=[
     ("الأسينيو 2027", "~210 €", "الخبر الأول: الأسينيو"),
     ("البانسيونات", "3,2%", "الخبر الثاني: الميزانية"),
     ("الإينبس", "15-17/12", "الخبر الثالث: الأسينيو"),
     ("الآجال", "31/12", "الخبر الرابع: الآجال"),
     ("المازوط", "2,165 €", "الخبر الخامس: المازوط"),
   ]),
   dict(k="vs", at="والمثال العملي", until="ومن المغرب: الدار", box=WIDE,
        right=dict(title="فالوقت", value="+13 €", sub="al mese", icon="check", color="green"),
        left=dict(title="تعطلو", value="-300 €", sub="al mese", icon="x", color="red"), gap=2.0),
   dict(k="map", **MED, route=["Torino", "Casablanca", "plane"], at="ومن المغرب: الدار", until="وشنو ما زال", box=BIGMAP),
   dict(k="cards", at="وشنو ما زال", until="ودابا التواريخ", box=WIDE, cols=2, cards=[
     ["users", "الأسينيو", "stima"], ["building-bank", "الآبي سوسيال", "emendamento"], ["pig-money", "5×", "proposta"], ["heart", "100 €", "proposta"]], gap=1.5),
   dict(k="steps", at="ودابا التواريخ", until="نهار خمسطاش دجنبر: الأدي", box=WIDE, steps=[
     ["الديكري · 20:00", "13/12"], ["الإضرابات", "14-16/12"]], gap=2.5, check_after=99),
   dict(k="steps", at="نهار خمسطاش دجنبر: الأدي", until="من تمنطاش دجنبر: الميزانية", box=WIDE, steps=[
     ["الأدي", "15/12"], ["الكارطا · الإيمو", "16/12"], ["الأسينيو", "16-17/12"]], gap=2.5, check_after=99),
   dict(k="steps", at="من تمنطاش دجنبر: الميزانية", until="تلاتة ديال النصائح", box=WIDE, steps=[
     ["الميزانية · الهدنة", "18/12"], ["الماماوات · الكريش", "31/12"], ["الإيزي الجديد", "1/1"]], gap=2.5, check_after=99),
   dict(k="hub", at="تلاتة ديال النصائح", until="سيفي هاد الفيديو", box=HUBB, center=["clipboard-check", "النصائح"],
        items=[["calendar", "الإيزي فيناير", "gold"], ["home", "دار المغرب", "green"], ["alert-triangle", "غير القانون", "red"], ["id", "البيرميسو", "blue"]], gap=1.5),
   dict(k="people", at="سيفي هاد الفيديو", until="ابوني فالقناة، كل", box=FULL, people=["hijab", "man", "elder"],
        say=[dict(who=0, text="سيفيتو", at=1.0), dict(who=1, text="صيفطو ليا", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، كل", until="ونتا، واش درتي", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="people", at="ونتا، واش درتي", box=FULL, people=["woman", "girl"],
        say=[dict(who=0, text="درت الإيزي", at=0.5, bg="green"), dict(who=1, text="كتب فالكومونتير", at=3.0)]),
 ]),
]

THUMB = dict(
  title=[("الأسينيو أونيكو 2027", (236, 196, 96)), "شحال غادي يولي؟", "والزيادة من فبراير"],
  num="210 €", numsub="للولد فالشهر · تقدير",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
