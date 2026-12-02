import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-02.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-02-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-02-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_MUL = "Strade & Autostrade 2/12 · IlFaroOnline 1/12 · Quattroruote 18/11 · art. 195 CdS · calcoli nostri"
S_IMU = "FiscoeTasse 27/11 · InformazioneFiscale 21/9 · Comuni di Verona e Livorno (IMU 2026)"
S_LAV = "Istat 2/12 · ANSA 2/12 · Il Diario del Lavoro 2/12 · registro 15/11, 18/11, 21/11"
S_INPS = "Money.it 1/12 · Enac Informa 25/11 · INPS msg 214/2026 · registro 21-24/11"
S_MAN = "ANSA 28/11 · Il Giornale 30/11 · Jamma 29/11 · PublicPolicy 1/12 · Min. Lavoro circ. 7185/2026"
S_CASE = "Calcoli nostri (famiglie di fantasia) · regola IMU: FiscoeTasse 27/11 · InformazioneFiscale"
S_MAR = "Le Desk 1/12 · Le360 1/12 · Hespress 1/12 · EcoActu 1/12 · Yabiladi 30/11 · Biladi.ma 30/11"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
F24_ROWS = ["SEZIONE: EL (ENTI LOCALI)", "CODICE ENTE / COMUNE", "CODICE TRIBUTO", "ANNO DI RIFERIMENTO", "IMPORTI A DEBITO"]
VIS_ROWS = ["COMUNE", "CATEGORIA", "QUOTA DI POSSESSO", "RENDITA"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="00 · أخبار اليوم", src=S_HOME, items=[
   dict(k="head", text="نشرة اليوم", at=0.2, until="شنو كاين فهاد النشرة؟", sub="الأربعاء 2 دجنبر 2026"),
   dict(k="people", at=0.6, until="شنو كاين فهاد النشرة؟", box=FULL, people=["man", "woman", "elder"],
        say=[dict(who=0, text="الخطيات غادي يغلاو؟", at=0.8), dict(who=2, text="خبار بالحساب", at=6.0, bg="green")]),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["car", "الخطيات", "multe 2027"], ["home", "الإيمو", "saldo 16/12"], ["chart-bar", "الخدمة", "Istat"],
     ["coin-euro", "الإينبس", "dicembre"], ["file-text", "الميزانية", "manovra 2027"]], gap=4.5),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="ومن بعد، مثال عملي", until="قبل ما نبداو، جوج", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: الخطيات", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "الكاف", "green"], ["file-text", "الأرقام", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الخطيات ديال الطريق فـ2027", at="الخبر الأول: الخطيات", until="فقانون الطريق الإيطالي"),
   dict(k="people", at="فقانون الطريق الإيطالي", until="والمرة الجاية ديال", box=R_BOX, people=["office"],
        say=[dict(who=0, text="كل جوج سنين", at=1.0)]),
   dict(k="icons", at="فقانون الطريق الإيطالي", until="والمرة الجاية ديال", box=L_BOX, items=[
     ["car", "الخطيات", "gold"], ["trending-up", "الغلا", "red"]], gap=2.5),
   dict(k="calendar", at="والمرة الجاية ديال", until="ولكن رد البال", box=WIDE, day=1, month=1, sub="2027 · الزيادة ممكنة"),
   dict(k="vs", at="ولكن رد البال", until="وشحال غادي تكون", box=WIDE,
        right=dict(title="الزيادة", value="ممكنة", sub="القانون", icon="trending-up", color="gold"),
        left=dict(title="البلوكاج", value="باقي ما تدارش", sub="مرسوم آخر العام", icon="file-text", color="blue"), gap=4.0),
   dict(k="bars", at="وشحال غادي تكون", until="إذن خليني نعطيك", box=BAR, bars=[
     ["حساب 1", 4.8, "4,8%", "gold"], ["حساب 2", 6.5, "6,5%", "red"]]),
   dict(k="text", text="الرقم النهائي: من بعد الأرقام ديال الغلا ديال نونبر", at="والرقم النهائي كيتعرف", until="إذن خليني نعطيك", y=880, size=40),
   dict(k="vs", at="إذن خليني نعطيك", until="الخطية ديال السمطة", box=WIDE,
        right=dict(title="الباركينغ · دابا", value="42 €", sub="الحد الأدنى", icon="car", color="gold"),
        left=dict(title="فـ2027؟", value="44-45 €", sub="حساب ديالنا", icon="trending-up", color="red"), gap=3.0),
   dict(k="bars", at="الخطية ديال السمطة", until="والطوموبيل اللي ما دازتش", box=BAR, bars=[
     ["السمطة · دابا", 83, "83 €", "gold"], ["السمطة · 2027؟", 88, "87-88 €", "red"],
     ["الضو الحمر · دابا", 167, "167 €", "gold"], ["الضو الحمر · 2027؟", 178, "175-178 €", "red"]]),
   dict(k="big", text="173 €", sub="بلا ريفيزيون · فـ2027 ممكن 181-184 €", at="والطوموبيل اللي ما دازتش", until="يعني الفرق ماشي كبير"),
   dict(k="people", at="يعني الفرق ماشي كبير", until="شنو كيعني هادشي ليك؟ إلى", box=FULL, people=["worker", "man"],
        say=[dict(who=0, text="كنسوق كل نهار", at=1.0), dict(who=1, text="الفرق كيبان", at=4.0, bg="gold")]),
   dict(k="steps", at="شنو كيعني هادشي ليك؟ إلى", until="وخليني نعاود نقول", box=WIDE, steps=[
     ["خطية ديال 2026", "دابا"], ["الخطيات الجديدة", "2027"], ["النقط ديال البيرمي", "=" ]], gap=4.0, check_after=99),
   dict(k="warn", text="قانون الطريق الجديد · تجديد البيرمي حتى 65 عام: باقي مشروع", at="وخليني نعاود نقول", until="والبيرمي المغربي، إلى", y=620),
   dict(k="map", **MED, route=["Casablanca", "Torino", "plane"], at="والبيرمي المغربي، إلى", until="النصيحة ديالنا بسيطة", box=L_BOX),
   dict(k="people", at="والبيرمي المغربي، إلى", until="النصيحة ديالنا بسيطة", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="عام واحد من الريزيدينسا", at=1.5, bg="red")]),
   dict(k="hub", at="النصيحة ديالنا بسيطة", box=HUBB, center=["car", "النصيحة"],
        items=[["clock", "سوق بشوية", "green"], ["receipt", "خلص فالوقت", "gold"], ["phone", "تابع معانا", "blue"], ["license", "البيرمي", "red"]], gap=1.2),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الإيمو قبل 16 دجنبر", src=S_IMU, items=[
   dict(k="chapter", num="02", title="الإيمو: الباقي قبل 16 دجنبر", at=0.2, until="آخر أجل باش تخلص"),
   dict(k="calendar", at="آخر أجل باش تخلص", until="شكون اللي خاصو يخلص؟", box=WIDE, day=16, month=12, sub="الباقي ديال الإيمو 2026"),
   dict(k="cards", at="شكون اللي خاصو يخلص؟", until="والدار اللي ساكن فيها", box=WIDE, cols=2, cards=[
     ["home", "دار ثانية", "seconda casa"], ["key", "دار مكرية", "immobile locato"],
     ["tractor", "أرض", "terreno"], ["tool", "أرض للبني", "area edificabile"]], gap=1.6),
   dict(k="vs", at="والدار اللي ساكن فيها", until="وإلى كانت الدار ديال جوج", box=WIDE,
        right=dict(title="الدار اللي ساكن فيها", value="0 €", sub="abitazione principale", icon="home", color="green"),
        left=dict(title="ديور الرفاهية", value="IMU", sub="A/1 · A/8 · A/9", icon="alert-triangle", color="red"), gap=5.0),
   dict(k="people", at="وإلى كانت الدار ديال جوج", until="وحاجة مهمة للمغاربة", box=FULL, people=["woman", "man"],
        say=[dict(who=0, text="النص ديالي", at=0.8, bg="green"), dict(who=1, text="والنص ديالي", at=2.5, bg="green")]),
   dict(k="map", **MED, pins=["Nador"], route=["Bologna", "Nador"], at="وحاجة مهمة للمغاربة", until="كيفاش كيتحسب المبلغ؟", box=BIGMAP),
   dict(k="text", text="الإيمو: غير الديور اللي فإيطاليا", at="وحاجة مهمة للمغاربة", until="كيفاش كيتحسب المبلغ؟", y=890, size=42),
   dict(k="doc", at="كيفاش كيتحسب المبلغ؟", until="كتزيد عليه خمسة فالمية", box=DOCB, title="VISURA CATASTALE", rows=VIS_ROWS,
        focus=3, tag="01 · RENDITA", done=[], warn=[], doc_at=0.4),
   dict(k="steps", at="كتزيد عليه خمسة فالمية", until="ومن بعد كتضرب الأساس", box=WIDE, steps=[
     ["الدخل ديال الكاداسطو", "R"], ["ضرب", "1,05"], ["ضرب · الديور", "160"]], gap=3.0, check_after=99),
   dict(k="steps", at="ومن بعد كتضرب الأساس", until="والنسبة ماشي بحال بحال", box=WIDE, steps=[
     ["النسبة ديال الكوموني", "%"], ["الجزء ديالك", "50% ..."], ["الشهور", "12/12"]], gap=3.0, check_after=99),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Bari"], labels=False, at="والنسبة ماشي بحال بحال", until="علاش كنهضرو على الباقي؟", box=L_BOX),
   dict(k="people", at="والنسبة ماشي بحال بحال", until="علاش كنهضرو على الباقي؟", box=R_BOX, people=["clerk"],
        say=[dict(who=0, text="كل كوموني بالنسبة ديالو", at=1.0)]),
   dict(k="vs", at="علاش كنهضرو على الباقي؟", until="يعني إلى الكوموني بدل", box=WIDE,
        right=dict(title="يونيو", value="النص", sub="acconto", icon="calendar", color="blue"),
        left=dict(title="دجنبر", value="الباقي", sub="saldo", icon="receipt-tax", color="gold"), gap=3.0),
   dict(k="text", text="الباقي = الإيمو ديال العام − داكشي اللي تخلص فيونيو", at="والباقي كيتحسب بالنسبة", until="كيفاش كتخلص؟", y=880, size=40),
   dict(k="icons", at="كيفاش كتخلص؟", until="وفهاد الورقة خاصك", box=ICO, cols=3, items=[
     ["building-bank", "البنكة", "blue"], ["mailbox", "البوسطا", "gold"], ["phone", "التطبيق", "green"]], gap=1.2),
   dict(k="doc", at="وفهاد الورقة خاصك", until="وإلى فاتك الأجل", box=DOCB, title="F24 · IMU", rows=F24_ROWS,
        focus=1, tag="02 · CODICE ENTE", done=[0], warn=[], doc_at=0.3),
   dict(k="warn", text="الرافيدمينتو: خطية صغيرة وفوائد · كلما تعطلتي كتزيد", at="وإلى فاتك الأجل", until="وحاجة أخرى: الكوموني", y=600),
   dict(k="people", at="وحاجة أخرى: الكوموني", until="شي واحد غادي يقول: أنا مكري", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="ما جاتني حتى ورقة", at=1.0), dict(who=1, text="الحساب عليك نتا", at=4.5, bg="red")]),
   dict(k="vs", at="شي واحد غادي يقول: أنا مكري", until="وشي واحد آخر غادي يقول", box=WIDE,
        right=dict(title="المكري", value="لا", sub="ما كيخلصش الإيمو", icon="user", color="green"),
        left=dict(title="المالك", value="IMU", sub="proprietario", icon="key", color="gold"), gap=3.0),
   dict(k="calendar", at="وشي واحد آخر غادي يقول", until="وفالجزء السادس", box=R_BOX, day=1, month=7, sub="شرا فوسط العام"),
   dict(k="people", at="وشي واحد آخر غادي يقول", until="وفالجزء السادس", box=L_BOX, people=["man"],
        say=[dict(who=0, text="غير الشهور ديالي", at=2.0, bg="green")]),
   dict(k="hub", at="وفالجزء السادس", box=HUBB, center=["calculator", "المثال"],
        items=[["home", "يوسف", "gold"], ["users", "نادية وحميد", "blue"], ["key", "كريم", "green"], ["receipt-tax", "F24", "red"]], gap=1.0),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · الخدمة والبطالة فأكتوبر", src=S_LAV, items=[
   dict(k="chapter", num="03", title="الخدمة والبطالة: أرقام أكتوبر", at=0.2, until="شنو قالت هاد الأرقام؟"),
   dict(k="big", text="24.314.000", sub="الناس اللي خدامين فإيطاليا · أكتوبر 2026", at="شنو قالت هاد الأرقام؟", until="يعني ربعطاش ألف"),
   dict(k="bars", at="يعني ربعطاش ألف", until="والنسبة ديال الناس اللي خدامين", box=BAR, bars=[
     ["على شتنبر", 14, "+14.000", "green"], ["على أكتوبر 2025", 152, "+152.000", "green"]]),
   dict(k="big", text="63,0%", sub="نسبة الخدمة · بقات كيف ما هي", at="والنسبة ديال الناس اللي خدامين", until="ولكن البطالة طلعات"),
   dict(k="vs", at="ولكن البطالة طلعات", until="وعدد الناس اللي كيقلبو", box=WIDE,
        right=dict(title="على شتنبر", value="+0,1", sub="نقطة", icon="chart-bar", color="gold"),
        left=dict(title="أكتوبر", value="6,5%", sub="البطالة", icon="trending-up", color="red"), gap=3.0),
   dict(k="big", text="1.673.000", sub="كيقلبو على الخدمة · +22.000 على شتنبر", at="وعدد الناس اللي كيقلبو", until="والشباب هوما اللي"),
   dict(k="people", at="والشباب هوما اللي", until="وفهاد الشهر، الرجال", box=R_BOX, people=["student"],
        say=[dict(who=0, text="باغي نخدم", at=1.0, bg="gold")]),
   dict(k="big", text="21,8%", sub="البطالة عند الشباب", at="والشباب هوما اللي", until="وفهاد الشهر، الرجال", x=560, size=190),
   dict(k="bars", at="وفهاد الشهر، الرجال", until="وكاين حتى رقم آخر", box=BAR, bars=[
     ["الرجال", 56, "+56.000", "green"], ["العيالات", 42, "-42.000", "red"]]),
   dict(k="big", text="32,5%", sub="ما خدامين وما كيقلبوش · نقصات", at="وكاين حتى رقم آخر", until="شنو كيعني هادشي ليك؟ هادي"),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], labels=False, at="شنو كيعني هادشي ليك؟ هادي", until="إلى كنتي خدام وتحيدتي", box=L_BOX),
   dict(k="people", at="شنو كيعني هادشي ليك؟ هادي", until="إلى كنتي خدام وتحيدتي", box=R_BOX, people=["worker", "woman"],
        say=[dict(who=0, text="كاين الخدمة", at=1.0, bg="green"), dict(who=1, text="ولكن المنافسة", at=4.0, bg="gold")]),
   dict(k="calendar", at="إلى كنتي خدام وتحيدتي", until="والطلب كيتدار فالموقع", box=WIDE, day="68", month="يوم", sub="NASpI · من نهار سالات الخدمة"),
   dict(k="cards", at="والطلب كيتدار فالموقع", until="ومن بعد الطلب، خاصك", box=WIDE, cols=2, cards=[
     ["user", "أونلاين", "INPS · SPID"], ["users", "الباترونا", "patronato · gratis"]], gap=1.5),
   dict(k="steps", at="ومن بعد الطلب، خاصك", until="وإلى كنتي كتقلب على الخدمة", box=WIDE, steps=[
     ["الطلب ديال النازبي", "1"], ["مركز التشغيل", "CPI"], ["المواعيد", "!"]], gap=3.0, check_after=99),
   dict(k="hub", at="وإلى كنتي كتقلب على الخدمة", until="وللعيالات اللي باغين", box=HUBB, center=["building-factory", "مركز التشغيل"],
        items=[["school", "التكوين", "blue"], ["briefcase", "الخدمة", "green"], ["file-text", "التسجيل", "gold"], ["users", "الشباب", "red"]], gap=1.0),
   dict(k="people", at="وللعيالات اللي باغين", until="وحاجة مهمة للي عندو", box=FULL, people=["hijab", "child"],
        say=[dict(who=0, text="بغيت نرجع نخدم · والكريش؟", at=1.0)]),
   dict(k="map", **MED, route=["Casablanca", "Bergamo", "plane"], at="وحاجة مهمة للي عندو", until="والتجديد ديال البيرميسو", box=BIGMAP),
   dict(k="text", text="تحيدتي من الخدمة؟ البيرميسو ما كيتحيدش", at="وحاجة مهمة للي عندو", until="والتجديد ديال البيرميسو", y=890, size=42),
   dict(k="calendar", at="والتجديد ديال البيرميسو", until="وللشباب: إلى ولدك", box=WIDE, day="90", month="يوم", sub="قبل ما يسالي البيرميسو"),
   dict(k="icons", at="وللشباب: إلى ولدك", until="والنصيحة ديالنا: ما تقبلش", box=ICO, cols=3, items=[
     ["building-factory", "مركز التشغيل", "blue"], ["file-text", "سيرة ذاتية", "gold"], ["school", "الطاليانية", "green"]], gap=1.5),
   dict(k="vs", at="والنصيحة ديالنا: ما تقبلش", until="وإلى كنتي خدام بلا كونطرا", box=WIDE,
        right=dict(title="بلا كونطرا", value="0", sub="نازبي · تقاعد · بيرميسو", icon="x", color="red"),
        left=dict(title="بالكونطرا", value="الحقوق", sub="contratto", icon="file-certificate", color="green"), gap=3.0),
   dict(k="people", at="وإلى كنتي خدام بلا كونطرا", box=FULL, people=["worker", "clerk"],
        say=[dict(who=1, text="سول السانديكا", at=1.0, bg="green")]),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الفلوس ديال الإينبس فدجنبر", src=S_INPS, items=[
   dict(k="chapter", num="04", title="الإينبس: التواريخ ديال دجنبر", at=0.2, until="دابا نشوفو الباقي"),
   dict(k="cards", at="دابا نشوفو الباقي", until="أولا، الأسينيو أونيكو", box=WIDE, cols=3, cards=[
     ["users", "الأسينيو", "16-17/12"], ["credit-card", "الأدي", "15 · 23/12"], ["heart", "الماماوات", "720 €"],
     ["shopping-cart", "الكارطا", "16/12"], ["wallet", "الطريديتشيزيما", "15/12"]], gap=0.6),
   dict(k="calendar", at="أولا، الأسينيو أونيكو", until="واللي دار طلب جديد", box=WIDE, day="16-17", month=12, sub="الأسينيو أونيكو · بلا تبديل"),
   dict(k="people", at="واللي دار طلب جديد", until="ثانيا، الأدي", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="بدلت الإيبان", at=1.0), dict(who=1, text="آخر سيمانة", at=4.5, bg="gold")]),
   dict(k="steps", at="ثانيا، الأدي", until="وتفكر: الكارطا ديال الأدي", box=WIDE, steps=[
     ["الطلبات الجديدة", "15/12"], ["الشحن ديال الكارطا", "23/12"]], gap=4.0, check_after=99),
   dict(k="map", **MED, pins=["Casablanca"], at="وتفكر: الكارطا ديال الأدي", until="ثالثا، البونوس ديال الماماوات", box=L_BOX),
   dict(k="people", at="وتفكر: الكارطا ديال الأدي", until="ثالثا، البونوس ديال الماماوات", box=R_BOX, people=["elder"],
        say=[dict(who=0, text="الكارطا فالمغرب؟ لا", at=1.0, bg="red")]),
   dict(k="big", text="720 €", sub="البونوس ديال الماماوات 2026 · 60 € فالشهر", at="ثالثا، البونوس ديال الماماوات", until="اللي دارت الطلب، الخلاص"),
   dict(k="vs", at="اللي دارت الطلب، الخلاص", until="وإلى باقي ما درتيش", box=WIDE,
        right=dict(title="دجنبر", value="مرة وحدة", sub="إلى سالات المراجعة", icon="calendar", color="green"),
        left=dict(title="يناير", value="ولا من بعد", sub="إلى تعطلات", icon="clock", color="gold"), gap=3.0),
   dict(k="calendar", at="وإلى باقي ما درتيش", until="رابعا، الكارطا ديال الماكلة", box=WIDE, day=31, month=12, sub="آخر أجل للطلب"),
   dict(k="big", text="500 €", sub="Carta Dedicata a te · ISEE 15.000 €", at="رابعا، الكارطا ديال الماكلة", until="إلى كانت عندك هاد الكارطا"),
   dict(k="calendar", at="إلى كانت عندك هاد الكارطا", until="خامسا، الطريديتشيزيما", box=R_BOX, day=16, month=12, sub="أول خلاص بالكارطا"),
   dict(k="people", at="إلى كانت عندك هاد الكارطا", until="خامسا، الطريديتشيزيما", box=L_BOX, people=["hijab"],
        say=[dict(who=0, text="نشري الخبز بيها", at=2.0, bg="green")]),
   dict(k="vs", at="خامسا، الطريديتشيزيما", until="والخدامة اللي فالنازبي", box=WIDE,
        right=dict(title="خدامة الدولة", value="15/12", sub="NoiPA", icon="building-bank", color="blue"),
        left=dict(title="الشركات الخاصة", value="CCNL", sub="غالبا قبل العيد", icon="building-factory", color="gold"), gap=4.0),
   dict(k="text", text="النازبي: ما فيهاش طريديتشيزيما", at="والخدامة اللي فالنازبي", until="شنو خاصك تدير دابا؟", y=600, size=50),
   dict(k="doc", at="شنو خاصك تدير دابا؟", until="بزاف ديال الناس ما كيشدوش", box=DOCB, title="MyINPS", rows=["DATI ANAGRAFICI", "IBAN", "MESSAGGI", "DOCUMENTI RICHIESTI"],
        focus=1, tag="01 · IBAN", done=[0], warn=[], doc_at=0.4),
   dict(k="doc", at="بزاف ديال الناس ما كيشدوش", until="وتفكر حتى الإيزي", box=DOCB, title="MyINPS", rows=["DATI ANAGRAFICI", "IBAN", "MESSAGGI", "DOCUMENTI RICHIESTI"],
        focus=2, tag="02 · MESSAGGI", done=[0, 1], warn=[], doc_at=0.0),
   dict(k="steps", at="وتفكر حتى الإيزي", until="وما تنساش تصرح", box=WIDE, steps=[
     ["الإيزي 2026 كيموت", "31/12"], ["التصريح الجديد", "1/1"], ["الأسينيو كامل من مارس", "28/2"]], gap=3.5, check_after=99),
   dict(k="map", **MED, pins=["Nador"], route=["Torino", "Nador"], at="وما تنساش تصرح", until="وإلى كاين شي واحد كبير", box=BIGMAP),
   dict(k="text", text="الدار والكونط فالمغرب: فالإيزي", at="وما تنساش تصرح", until="وإلى كاين شي واحد كبير", y=890, size=42),
   dict(k="people", at="وإلى كاين شي واحد كبير", box=FULL, people=["elder", "girl"],
        say=[dict(who=1, text="نعاونك ألواليد", at=1.0, bg="green"), dict(who=0, text="الله يرضي عليك", at=4.0)]),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الميزانية ديال 2027", src=S_MAN, items=[
   dict(k="chapter", num="05", title="الميزانية 2027: شنو الجديد", at=0.2, until="كيولي قانون غير ملي"),
   dict(k="warn", text="مشروع · ماشي قانون حتى يخرج فالجريدة الرسمية", at="كيولي قانون غير ملي", until="شنو الجديد؟ النواب", y=600),
   dict(k="big", text="172", sub="تعديل مهم بزاف ديال الأغلبية", at="شنو الجديد؟ النواب", until="وغدا، الخميس تلاتة"),
   dict(k="steps", at="وغدا، الخميس تلاتة", until="شنو كاين فالاقتراحات", box=WIDE, steps=[
     ["التصويت فاللجنة", "3/12"], ["تعديلات الحكومة", "10/12"], ["القاعة ديال النواب", "18/12"], ["مجلس الشيوخ", "31/12"]], gap=3.5, check_after=99),
   dict(k="people", at="شنو كاين فالاقتراحات", until="أولا، صندوق ديال الولاد", box=FULL, people=["woman", "man"],
        say=[dict(who=0, text="شنو كاين للعائلات؟", at=0.5)]),
   dict(k="cards", at="أولا، صندوق ديال الولاد", until="رابعا، البانسيونات", box=WIDE, cols=3, cards=[
     ["users", "الولاد الجداد", "100 € / anno"], ["heart", "الماماوات 2027", "100 € / mese"], ["home", "الدار للكبار", "50-75%"]],
        gap=5.5, focus=1, focus_at=11.0),
   dict(k="text", text="غير اقتراحات · الشروط يقدرو يتبدلو", at="ثالثا، اقتراح ديال تخفيض", until="رابعا، البانسيونات", y=900, size=40),
   dict(k="bars", at="رابعا، البانسيونات", until="وفالنص حتى زيادة", box=BAR, bars=[
     ["فالنص · 4 مرات", 2450, "≈ 2.450 €", "gold"], ["اقتراح · 5 مرات", 3060, "5x", "blue"], ["اقتراح · 6 مرات", 3670, "6x", "blue"]]),
   dict(k="vs", at="وفالنص حتى زيادة", until="شنو كيعني هادشي ليك؟ اليوم", box=WIDE,
        right=dict(title="2027", value="+1", sub="شهر للتقاعد", icon="clock", color="gold"),
        left=dict(title="2028", value="+2", sub="شهور للتقاعد", icon="clock", color="red"), gap=3.0),
   dict(k="people", at="شنو كيعني هادشي ليك؟ اليوم", until="وحتى الشي اللي كيطلب", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="بونوس جديد؟ نطلبو؟", at=1.5), dict(who=1, text="باقي ماشي قانون", at=5.5, bg="red")]),
   dict(k="hub", at="وحتى الشي اللي كيطلب", until="وحاجة أخرى مهمة هاد السيمانة", box=HUBB, center=["alert-triangle", "نصاب"],
        items=[["cash", "كيطلب الفلوس", "red"], ["id", "كيطلب السبيد", "red"], ["phone", "رسالة فالواتساب", "red"], ["mail", "رابط غريب", "red"]], gap=1.0),
   dict(k="calendar", at="وحاجة أخرى مهمة هاد السيمانة", until="والطلب كيديرو المعلم", box=R_BOX, day=7, month=12, sub="الديكري فلوسي · 20:00"),
   dict(k="map", **MED, route=["Beni Mellal", "Brescia", "plane"], at="وحاجة أخرى مهمة هاد السيمانة", until="والطلب كيديرو المعلم", box=L_BOX),
   dict(k="vs", at="والطلب كيديرو المعلم", until="ومن بعد، الكليك داي", box=WIDE,
        right=dict(title="المعلم", value="الطلب", sub="datore di lavoro", icon="building-factory", color="green"),
        left=dict(title="الخدام", value="لا", sub="lavoratore", icon="user", color="red"), gap=3.0),
   dict(k="calendar", at="ومن بعد، الكليك داي", until="والطلب ما كيتشراش", box=WIDE, day=16, month=2, sub="الكليك داي · 9:00"),
   dict(k="people", at="والطلب ما كيتشراش", until="وغدا، الخميس، كاين التصويت", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="عطيني الفلوس ونجيب ليك الكونطرا", at=0.5, bg="red"), dict(who=1, text="لا، هادا نصاب", at=4.0, bg="green")]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=False, at="وغدا، الخميس، كاين التصويت", box=BIGMAP),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · المثال العملي: الإيمو", src=S_CASE, items=[
   dict(k="chapter", num="06", title="الإيمو خطوة بخطوة: 3 عائلات", at=0.2, until="العائلة الأولى: يوسف"),
   dict(k="map", view="north", pins=["Bergamo"], labels=False, at="العائلة الأولى: يوسف", until="الخطوة الأولى: يجبد", box=L_BOX),
   dict(k="people", at="العائلة الأولى: يوسف", until="الخطوة الأولى: يجبد", box=R_BOX, people=["man"],
        say=[dict(who=0, text="عندي دار ثانية مكرية", at=1.0)]),
   dict(k="doc", at="الخطوة الأولى: يجبد", until="الخطوة الثانية: يحسب", box=DOCB, title="VISURA CATASTALE", rows=VIS_ROWS,
        focus=3, tag="01 · RENDITA 700 €", done=[0, 1], warn=[], doc_at=0.4),
   dict(k="big", text="117.600 €", sub="700 × 1,05 × 160 · الأساس", at="الخطوة الثانية: يحسب", until="الخطوة الثالثة: يقلب"),
   dict(k="big", text="1.246,56 €", sub="117.600 × 1,06% · الإيمو ديال العام", at="الخطوة الثالثة: يقلب", until="الخطوة الرابعة: إلى خلص"),
   dict(k="vs", at="الخطوة الرابعة: إلى خلص", until="وإلى الكوموني بدل النسبة", box=WIDE,
        right=dict(title="يونيو", value="623,28 €", sub="النص", icon="calendar", color="blue"),
        left=dict(title="دجنبر", value="623,28 €", sub="الباقي", icon="receipt-tax", color="gold"), gap=3.0),
   dict(k="warn", text="الكوموني بدل النسبة؟ الباقي كيتبدل", at="وإلى الكوموني بدل النسبة", until="العائلة الثانية: نادية", y=600),
   dict(k="map", view="north", pins=["Torino"], labels=False, at="العائلة الثانية: نادية", until="الأساس هو خمسة وسبعين", box=L_BOX),
   dict(k="people", at="العائلة الثانية: نادية", until="الأساس هو خمسة وسبعين", box=R_BOX, people=["hijab", "man"],
        say=[dict(who=0, text="النص ديالي", at=1.0, bg="green"), dict(who=1, text="والنص ديالي", at=3.0, bg="green")]),
   dict(k="bars", at="الأساس هو خمسة وسبعين", until="والباقي ديال دجنبر لكل واحد", box=BAR, bars=[
     ["الإيمو ديال العام", 725.76, "725,76 €", "gold"], ["نادية · النص", 362.88, "362,88 €", "blue"], ["حميد · النص", 362.88, "362,88 €", "blue"]]),
   dict(k="big", text="181,44 €", sub="الباقي ديال دجنبر لكل واحد", at="والباقي ديال دجنبر لكل واحد", until="وحميد ساكن فالمغرب"),
   dict(k="map", **MED, route=["Torino", "Fes", "plane"], at="وحميد ساكن فالمغرب", until="العائلة الثالثة: كريم", box=BIGMAP),
   dict(k="text", text="الدار فإيطاليا: حتى اللي ساكن فالمغرب كيخلص الجزء ديالو", at="وحميد ساكن فالمغرب", until="العائلة الثالثة: كريم", y=890, size=40),
   dict(k="calendar", at="العائلة الثالثة: كريم", until="الدخل ديال الكاداسطو خمس مية", box=R_BOX, day=1, month=7, sub="شرا الدار"),
   dict(k="people", at="العائلة الثالثة: كريم", until="الدخل ديال الكاداسطو خمس مية", box=L_BOX, people=["worker"],
        say=[dict(who=0, text="ستة ديال الشهور", at=2.0)]),
   dict(k="vs", at="الدخل ديال الكاداسطو خمس مية", until="وحيت شرا من بعد يونيو", box=WIDE,
        right=dict(title="العام كامل", value="806,40 €", sub="12 شهر", icon="calendar", color="gold"),
        left=dict(title="كريم", value="403,20 €", sub="6 شهور", icon="key", color="green"), gap=5.0),
   dict(k="text", text="يونيو: 0 € · دجنبر: كلشي", at="وحيت شرا من بعد يونيو", until="الخطوة الأخيرة لكل واحد", y=600, size=54),
   dict(k="doc", at="الخطوة الأخيرة لكل واحد", until="والأخطاء اللي خاصك تبعد", box=DOCB, title="F24 · IMU", rows=F24_ROWS,
        focus=4, tag="03 · IMPORTO", done=[0, 1, 2, 3], warn=[], doc_at=0.3),
   dict(k="steps", at="والأخطاء اللي خاصك تبعد", box=WIDE, bad=True, steps=[
     ["نفس المبلغ ديال يونيو", ""], ["تنسى الجزء ديال خوك", ""], ["العام كامل فبلاصة الشهور", ""], ["تسنى الورقة ديال الكوموني", ""]], gap=3.5, check_after=99),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="الخبر الأول: الميزانية ديال المغرب"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=False, at="الخبر الأول: الميزانية ديال المغرب", until="غدا الخميس تلاتة دجنبر", box=BIGMAP),
   dict(k="steps", at="غدا الخميس تلاتة دجنبر", until="وشنو تبدل فاللجنة؟", box=WIDE, steps=[
     ["المناقشة العامة", "3/12"], ["التصويت فالمستشارين", "4/12"], ["القراءة الثانية فالنواب", "..."]], gap=4.0, check_after=99),
   dict(k="vs", at="وشنو تبدل فاللجنة؟", until="أما الأجزاء اللي كيتركبو", box=WIDE,
        right=dict(title="دابا", value="2,5%", sub="التيليفون المستورد", icon="phone", color="gold"),
        left=dict(title="اقتراح", value="10%", sub="التيليفون المستورد", icon="phone", color="red"), gap=4.0),
   dict(k="text", text="الأجزاء اللي كيتركبو فالمغرب: نفس النسبة", at="أما الأجزاء اللي كيتركبو", until="واش هادشي كيهم", y=880, size=44),
   dict(k="people", at="واش هادشي كيهم", until="ومن الميزانية، تفكر", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="والتيليفون اللي فالصاك؟", at=1.0), dict(who=1, text="سول الديوانة", at=6.0, bg="green")]),
   dict(k="bars", at="ومن الميزانية، تفكر", until="يعني إلى عندك دار فطنجة", box=BAR, bars=[
     ["الحد دابا", 40000, "40.000 DH", "gold"], ["الحد المقترح", 60000, "60.000 DH", "green"]]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], labels=False, at="يعني إلى عندك دار فطنجة", until="ولكن هادشي باقي مشروع", box=L_BOX),
   dict(k="big", text="48.000 DH", sub="4.000 × 12 · الكرا ديال العام", at="يعني إلى عندك دار فطنجة", until="ولكن هادشي باقي مشروع", x=1360, size=130),
   dict(k="warn", text="باقي مشروع · سول محاسب فالمغرب", at="ولكن هادشي باقي مشروع", until="الخبر الثاني: التحويلات", y=600),
   dict(k="big", text="116,8", sub="مليار درهم · التحويلات حتى آخر أكتوبر", at="الخبر الثاني: التحويلات", until="يعني تقريبا تلطاش"),
   dict(k="bars", at="يعني تقريبا تلطاش", until="وهادا كيبين شحال", box=BAR, bars=[
     ["أكتوبر 2025", 103.18, "103,2", "gold"], ["أكتوبر 2026", 116.8, "116,8", "green"]]),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="وهادا كيبين شحال", until="والنصيحة ديالنا ملي كتصيفط", box=BIGMAP),
   dict(k="hub", at="والنصيحة ديالنا ملي كتصيفط", until="الخبر الثالث: نصائح للعطلة", box=HUBB, center=["cash", "التحويل"],
        items=[["building-bank", "البنكة", "blue"], ["building-store", "الوكالة", "gold"], ["percentage", "السعر", "green"], ["clock", "الوقت", "red"]], gap=1.0),
   dict(k="people", at="الخبر الثالث: نصائح للعطلة", until="إلى كان البيرميسو ديالك", box=FULL, people=["woman", "child", "man"],
        say=[dict(who=0, text="العطلة فالمغرب!", at=0.8, bg="green"), dict(who=2, text="شوف البيرميسو", at=4.0, bg="gold")]),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="إلى كان البيرميسو ديالك", until="وجيب معاك الباسبور", box=BIGMAP),
   dict(k="text", text="بالوصل: غير طيارة مباشرة · بلا ما تدوز من أوروبا", at="إلى كان البيرميسو ديالك", until="وجيب معاك الباسبور", y=890, size=40),
   dict(k="icons", at="وجيب معاك الباسبور", until="وإلى كنتي هاز معاك", box=ICO, cols=3, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "البيرميسو القديم", "gold"], ["receipt", "الوصل", "green"]], gap=1.2),
   dict(k="big", text="10.000 €", sub="الكاش: كتصرح بيه فالديوانة", at="وإلى كنتي هاز معاك", until="وإلى غادي بالطوموبيل"),
   dict(k="map", **MED, route=["Genova", "Tanger", "ship"], at="وإلى غادي بالطوموبيل", until="وشوف الباسبور المغربي", box=L_BOX),
   dict(k="big", text="180", sub="يوم فالعام · الطوموبيل الإيطالية", at="وإلى غادي بالطوموبيل", until="وشوف الباسبور المغربي", x=1380, size=170),
   dict(k="people", at="وشوف الباسبور المغربي", until="والقنصليات المغربية", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="الباسبور غادي يسالي", at=1.0), dict(who=1, text="الموعد من دابا", at=5.0, bg="green")]),
   dict(k="map", view="italy", pins=["Milano", "Roma"], labels=False, at="والقنصليات المغربية", box=BIGMAP),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول، من سعيد"),
   dict(k="people", at="السؤال الأول، من سعيد", until="السؤال الثاني، من فاطمة", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="خطية دجنبر نخلصها فيناير؟", at=1.0), dict(who=1, text="المبلغ ديال النهار ديال المخالفة", at=8.0, bg="green")]),
   dict(k="map", **MED, pins=["Nador"], route=["Milano", "Nador"], at="السؤال الثاني، من فاطمة", until="السؤال الثالث، من رشيد", box=L_BOX),
   dict(k="people", at="السؤال الثاني، من فاطمة", until="السؤال الثالث، من رشيد", box=R_BOX, people=["hijab", "clerk"],
        say=[dict(who=0, text="الإيمو على دار الناظور؟", at=1.0), dict(who=1, text="لا · غير فإيطاليا", at=6.0, bg="green")]),
   dict(k="people", at="السؤال الثالث، من رشيد", until="السؤال الرابع، من خديجة", box=FULL, people=["worker", "elder"],
        say=[dict(who=1, text="عاوني فالإيمو", at=1.0, bg="red"), dict(who=0, text="الإيمو على المالك", at=6.0, bg="green")]),
   dict(k="people", at="السؤال الرابع، من خديجة", until="السؤال الخامس، من ياسين", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="ما وصلني الأسينيو", at=1.0), dict(who=1, text="آخر سيمانة", at=6.0, bg="gold")]),
   dict(k="calendar", at="السؤال الخامس، من ياسين", until="السؤال السادس، من نجاة", box=R_BOX, day=30, month=11, sub="سالات الخدمة · 68 يوم"),
   dict(k="people", at="السؤال الخامس، من ياسين", until="السؤال السادس، من نجاة", box=L_BOX, people=["student"],
        say=[dict(who=0, text="شحال عندي؟", at=1.0)]),
   dict(k="people", at="السؤال السادس، من نجاة", until="السؤال السابع، من عبد الله", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="البونوس باقي ما جا", at=1.0), dict(who=1, text="دجنبر ولا يناير", at=6.0, bg="gold")]),
   dict(k="map", **MED, route=["Bergamo", "Casablanca", "plane"], at="السؤال السابع، من عبد الله", until="السؤال الثامن، من حسناء", box=L_BOX),
   dict(k="people", at="السؤال السابع، من عبد الله", until="السؤال الثامن، من حسناء", box=R_BOX, people=["man", "office"],
        say=[dict(who=0, text="تيليفون لخويا", at=1.0), dict(who=1, text="سول الديوانة", at=8.0, bg="green")]),
   dict(k="people", at="السؤال الثامن، من حسناء", until="السؤال التاسع، من مصطفى", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="نجيب خويا يخدم؟", at=1.0), dict(who=1, text="المعلم · 7 دجنبر", at=5.0, bg="gold")]),
   dict(k="people", at="السؤال التاسع، من مصطفى", until="السؤال العاشر، من إبراهيم", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="البيرميسو كيسالي فمارس", at=1.0), dict(who=1, text="90 يوم قبل", at=8.0, bg="green")]),
   dict(k="people", at="السؤال العاشر، من إبراهيم", until="وإلى عندك سؤال آخر", box=FULL, people=["elder", "man"],
        say=[dict(who=1, text="الزيادة ديال البانسيون؟", at=1.0), dict(who=0, text="كتجي بوحدها", at=6.0, bg="green")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب السؤال ديالك", sub="فالكومونتير"),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص والتواريخ", at=0.2, until="نعاودو بسرعة"),
   dict(k="rows", at="نعاودو بسرعة", until="ودابا التواريخ ديال الأيام", y=250, gap=100, size=42, rows=[
     ("الخطيات فـ2027؟", "4,8-6,5%", "نعاودو بسرعة"),
     ("الإيمو: الباقي قبل", "16/12", "جوج: الإيمو"),
     ("البطالة فأكتوبر", "6,5%", "تلاتة: البطالة"),
     ("الأسينيو أونيكو", "16-17/12", "ربعة: الفلوس"),
     ("الميزانية: اللجنة", "3/12", "خمسة: الميزانية"),
     ("المغرب: التصويت", "4/12", "ستة: فالمغرب"),
   ]),
   dict(k="steps", at="ودابا التواريخ ديال الأيام", until="عشرة دجنبر: التعديلات", box=WIDE, steps=[
     ["الميزانية · المستشارين", "3/12"], ["الإضراب · التصويت فالمغرب", "4/12"], ["الديكري فلوسي · 20:00", "7/12"]], gap=4.0, check_after=99),
   dict(k="steps", at="عشرة دجنبر: التعديلات", until="وحاجة مهمة بزاف", box=WIDE, steps=[
     ["تعديلات الحكومة", "10/12"], ["الأدي · NoiPA", "15/12"], ["الإيمو · الكارطا", "16/12"], ["الأسينيو", "16-17/12"], ["الأدي", "23/12"], ["الإيزي · الماماوات", "31/12"]], gap=3.0, check_after=99),
   dict(k="warn", text="المشاريع ماشي قوانين حتى تخرج فالجريدة الرسمية", at="وحاجة مهمة بزاف", until="وحاجة عملية: هاد السيمانة", y=600),
   dict(k="hub", at="وحاجة عملية: هاد السيمانة", until="وإلى فاتك شي فيديو", box=HUBB, center=["clipboard-check", "هاد السيمانة"],
        items=[["credit-card", "الإيبان", "blue"], ["home", "النسبة ديال الكوموني", "gold"], ["building-bank", "الكاف", "green"], ["calendar", "16 دجنبر", "red"]], gap=1.2),
   dict(k="icons", at="وإلى فاتك شي فيديو", until="وكل نهار كاين", box=ICO, cols=4, items=[
     ["license", "تبديل البيرمي", "blue"], ["id", "البيرميسو", "gold"], ["heart", "الجنسية", "green"], ["plane", "الفيزا", "blue"]], gap=1.5),
   dict(k="steps", at="وكل نهار كاين", until="وإلى كان عندك شي واحد", box=WIDE, steps=[
     ["فيديو قصير", "13:00"], ["النشرة الطويلة", "16:30"], ["فيديو قصير", "19:00"], ["الشرح الكامل", "20:30"]], gap=2.0, check_after=99),
   dict(k="people", at="وإلى كان عندك شي واحد", until="سيفي هاد الفيديو", box=FULL, people=["man", "elder", "hijab"],
        say=[dict(who=0, text="كنسوق", at=1.0), dict(who=1, text="عندي دار ثانية", at=2.5), dict(who=2, text="كنقلب على الخدمة", at=4.0)]),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="سيفي هاد الفيديو", until="وإلى عجبك هاد الفيديو", box=BIGMAP),
   dict(k="cta", at="وإلى عجبك هاد الفيديو", until="وكتب لينا فالكومونتير", text="ابوني فالقناة", sub="وفعل الجرس"),
   dict(k="people", at="وكتب لينا فالكومونتير", box=FULL, people=["worker", "elder", "woman"],
        say=[dict(who=1, text="شنو فادك أكثر؟", at=2.0), dict(who=2, text="صيفطو لشي واحد", at=6.0, bg="green")]),
 ]),
]

THUMB = dict(
  title=[("الخطيات ديال الطريق غادي يغلاو؟", (236, 196, 96)), "من أول يناير ممكن · والإيمو قبل 16 دجنبر", "والبطالة فإيطاليا طلعات"],
  num="44 €", numsub="الباركينغ الممنوع فـ2027؟ · دابا 42 أورو",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
