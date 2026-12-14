import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-14.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-14-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-14-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_DIS = "msg INPS 4115 del 9/12/2026 · Enasc 10/12 · Money.it 10/12 · Invaliditaweb 10/12 · Sbircialanotizia 13/12"
S_WAL = "SicurAUTO 11/12/2026 · SmartWorld 30/11 · Trend Online 25/11 · L'Automobile ACI 25/11"
S_CDS = "ItaliaOggi 10/12/2026 · SicurAUTO 11/12 · Virgilio 11/11 · Avvenire 20/11 · A.G. 448"
S_MAN = "ilSicilia 14/12/2026 · Adnkronos 14/12 · QuiFinanza 9/12 · BusinessOnline 26/11 · D.M. MEF 13/11"
S_AGE = "registro 12-13/12 (Money.it, Studenti.it, Fiscal Focus, Finanza.com) · Comuni di Verona e Livorno (IMU)"
S_CASE = "Famiglia di fantasia · calcoli nostri · msg INPS 4115 (Enasc, Money.it, Invaliditaweb)"
S_MAR = "bkam.ma (agenda) · Bladi 12/12/2026 · registro 9-12/12 (Office des Changes, CNRST, Tamwilcom)"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
CERT = ["NUMERO CERTIFICATO", "DATA RILASCIO", "MEDICO CERTIFICATORE", "VALIDITA"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · الإعاقة: أجل 31 دجنبر", src=S_DIS, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="إلى ما زال ما مشترك", sub="الاثنين 14 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["elder", "man", "hijab"],
        say=[dict(who=1, text="باه عندو شهادة طبية", at=1.5), dict(who=2, text="شحال باقي ليها؟", at=7.0, bg="gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["stethoscope", "الإعاقة", "31/12"], ["license", "البيرمي", "IT-Wallet"], ["car", "الكود", "Codice strada"],
     ["pig-money", "الميزانية", "manovra 2027"], ["calendar", "الأجندة", "14-31/12"], ["world", "المغرب", "BAM · DH"]], gap=3.0),
   dict(k="map", view="north", hl=["Liguria"], labels=True, at="ومن بعد، مثال عملي", until="ومن المغرب، بنك المغرب", box=BIGMAP),
   dict(k="map", **MED, route=["Genova", "Casablanca", "plane"], at="ومن المغرب، بنك المغرب", until="وفالأخير، الأسئلة", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: الإعاقة", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["stethoscope", "الطبيب", "green"], ["scale", "القانون", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الإعاقة والشهادة الطبية", at="الخبر الأول: الإعاقة", until="نهار تسعود دجنبر"),
   dict(k="calendar", at="نهار تسعود دجنبر", until="الرسالة كتقول", box=WIDE, day=9, month=12, sub="messaggio INPS 4115"),
   dict(k="calendar", at="الرسالة كتقول", until="شنو معنى هادشي؟", box=WIDE, day=1, month=1, sub="2027 · in tutta Italia"),
   dict(k="steps", at="الطريق كانت فجوج", until="من العام الجاي، هاد", box=WIDE, steps=[
     ["الشهادة الطبية", "1"], ["الطلب الإداري", "2"], ["الفيزيطا", "3"]], gap=2.5, check_after=99),
   dict(k="vs", at="من العام الجاي، هاد", until="والشهادة كيديرها طبيب", box=WIDE,
        right=dict(title="دابا", value="2", sub="certificato + domanda", icon="file-text", color="gold"),
        left=dict(title="2027", value="1", sub="solo certificato", icon="check", color="green"), gap=3.0),
   dict(k="hub", at="وهادشي كيشمل", until="هاد الطريقة الجديدة", box=HUBB, center=["building-bank", "الإينبس"],
        items=[["user", "الإنفاليديتا", "gold"], ["heart", "القانون 104", "green"], ["school", "المدرسة", "blue"], ["briefcase", "الخدمة", "red"]], gap=1.2),
   dict(k="people", at="والشهادة كيديرها طبيب", until="والناس اللي عندهم سبعين", box=FULL, people=["clerk", "elder"],
        say=[dict(who=0, text="صيفطتها أونلاين", at=0.5, bg="green"), dict(who=1, text="وأنا شنو ندير؟", at=3.5)]),
   dict(k="big", text="70+", sub="regole speciali · msg INPS 1750/2026", at="والناس اللي عندهم سبعين", until="وهادشي كيشمل"),
   dict(k="bars", at="هاد الطريقة الجديدة", until="هاد البلايص كيبقاو", box=BAR, bars=[
     ["1/2025", 9, "9", "blue"], ["9/2025", 20, "20", "gold"], ["3/2026", 60, "60", "green"]]),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Torino", "Bologna"], labels=False, at="هاد البلايص كيبقاو", until="ولكن إلى كنتي ساكن", box=BIGMAP),
   dict(k="warn", text="بلايص أخرى: أجل قبل 31 دجنبر", at="ولكن إلى كنتي ساكن", until="وعلاش كنهضرو"),
   dict(k="people", at="وعلاش كنهضرو", box=FULL, people=["woman", "elder"],
        say=[dict(who=0, text="الواليدين كبار", at=0.5), dict(who=1, text="والأجل قريب", at=3.5, bg="red")]),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الأجل والبيرمي فالتيليفون", src="msg INPS 4115 · Enasc · Money.it · Invaliditaweb · IT-Wallet: SicurAUTO, SmartWorld, L'Automobile ACI, BusinessOnline", items=[
   dict(k="chapter", num="02", title="الأجل والبيرمي الرقمي", at=0.2, until="كاين بلايص ما دخلاتش"),
   dict(k="big", text="47", sub="sedi INPS fuori sperimentazione", at="كاين بلايص ما دخلاتش", until="فيهم سبعة فطوسكانا"),
   dict(k="bars", at="فيهم سبعة فطوسكانا", until="فهاد البلايص، إلى", box=BAR, bars=[
     ["توسكانا", 7, "7", "gold"], ["لومبارديا", 5, "5", "blue"], ["صقلية", 5, "5", "green"], ["بوليا", 4, "4", "red"]]),
   dict(k="calendar", at="فهاد البلايص، إلى", until="عادة، الشهادة كتبقى", box=WIDE, day=31, month=12, sub="domanda amministrativa"),
   dict(k="vs", at="عادة، الشهادة كتبقى", until="وإلى ما قدمتيش", box=WIDE,
        right=dict(title="عادة", value="90", sub="giorni", icon="clock", color="gold"),
        left=dict(title="هاد العام", value="31/12", sub="ultimo giorno", icon="calendar", color="red"), gap=3.0),
   dict(k="warn", text="من بعد آخر العام: الشهادة القديمة ما بقاتش صالحة", at="وإلى ما قدمتيش", until="يعني مثلا، شهادة"),
   dict(k="vs", at="يعني مثلا، شهادة", until="والطلب كيتدار أونلاين", box=WIDE,
        right=dict(title="عادة", value="5/3", sub="certificato del 5/12", icon="clock", color="gold"),
        left=dict(title="هنا", value="31/12", sub="domanda", icon="alert-triangle", color="red"), gap=3.0),
   dict(k="icons", at="والطلب كيتدار أونلاين", until="والنصيحة: ما تسناش", box=ICO, cols=3, items=[
     ["phone", "SPID", "blue"], ["id", "CIE", "green"], ["users", "الباترونا", "gold"]], gap=1.0),
   dict(k="people", at="والنصيحة: ما تسناش", until="والمكاتب بالضبط", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="صيفطتي الشهادة؟", at=0.4), dict(who=1, text="إيه · خود الرقم", at=3.0, bg="green")]),
   dict(k="map", view="italy", hl=["Toscana", "Liguria", "Sicilia", "Puglia"], labels=False, at="والمكاتب بالضبط", until="ورد البال: الحقوق", box=BIGMAP),
   dict(k="cards", at="ورد البال: الحقوق", until="الخبر الثاني: البيرمي", box=WIDE, cols=2, cards=[
     ["file-certificate", "الفيربال", "resta valido"], ["heart", "القانون 104", "resta"]], gap=2.0),
   dict(k="chapter", num="03", title="البيرمي فالتيليفون", at="الخبر الثاني: البيرمي", until="من تلاتة وعشرين نونبر"),
   dict(k="calendar", at="من تلاتة وعشرين نونبر", until="فيه تقدر تحط", box=WIDE, day=23, month=11, sub="IT-Wallet · app IO"),
   dict(k="hub", at="فيه تقدر تحط", until="وكيفاش تفعلو؟", box=HUBB, center=["phone", "إيتي واليت"],
        items=[["license", "البيرمي", "gold"], ["stethoscope", "الكارطا الصحية", "green"], ["home", "الريزيدينسا", "blue"], ["school", "الديبلومات", "red"]], gap=1.2),
   dict(k="steps", at="وكيفاش تفعلو؟", until="وكاين ناس ما بان", box=WIDE, steps=[
     ["بدل إيو", "1"], ["إيتي واليت", "2"], ["CIE", "3"], ["البيرمي", "4"]], gap=2.0, check_after=99),
   dict(k="calendar", at="والبلاصة القديمة ديال", until="يعني إلى وقفك البوليس", box=WIDE, day=31, month=7, sub="2027 · Documenti su IO"),
   dict(k="people", at="يعني إلى وقفك البوليس", until="والبوليس عندهم تطبيق", box=FULL, people=["office", "man"],
        say=[dict(who=0, text="البيرمي عافاك", at=0.5), dict(who=1, text="ها هو فالتيليفون", at=4.0, bg="green")]),
   dict(k="icons", at="والبوليس عندهم تطبيق", until="ولكن عندنا تلاتة", box=ICO, cols=3, items=[
     ["check", "صالح", "green"], ["clock", "مسالي", "gold"], ["x", "موقوف", "red"]], gap=1.0),
   dict(k="vs", at="الملاحظة الأولى", until="الملاحظة الثانية", box=WIDE,
        right=dict(title="CIE", value="إيه", sub="carta d'identità elettronica", icon="id", color="green"),
        left=dict(title="الكاغط", value="لا", sub="carta cartacea", icon="x", color="red"), gap=3.0),
   dict(k="vs", at="الملاحظة الثانية", until="الملاحظة الثالثة", box=WIDE,
        right=dict(title="الإيطالي", value="إيه", sub="patente italiana", icon="license", color="green"),
        left=dict(title="المغربي", value="لا", sub="1 anno dalla residenza", icon="x", color="red"), gap=3.0),
   dict(k="map", **MED, route=["Genova", "Tanger", "ship"], at="الملاحظة الثالثة", until="والتصويرة ديال الشاشة", box=BIGMAP),
   dict(k="warn", text="السكرين ما عندها حتى قيمة", at="والتصويرة ديال الشاشة"),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="04 · الكود الجديد ديال الطريق", src=S_CDS, items=[
   dict(k="chapter", num="04", title="الكود الجديد ديال الطريق", at=0.2, until="تفكرو، الحكومة"),
   dict(k="warn", text="مشروع · ماشي قانون", at="تفكرو، الحكومة", until="هاد السيمانة كاين جديد"),
   dict(k="calendar", at="نهار عشرة دجنبر، كان", until="وفيه، الجمعية", box=WIDE, day=10, month=12, sub="Conferenza unificata"),
   dict(k="people", at="وفيه، الجمعية", until="علاش؟ الكومونات", box=FULL, people=["office", "clerk"],
        say=[dict(who=0, text="رأي سلبي", at=0.5, bg="red"), dict(who=1, text="البرلمان يصلح", at=4.0, bg="gold")]),
   dict(k="icons", at="علاش؟ الكومونات", until="وحتى فالفلوس ديال", box=ICO, cols=3, items=[
     ["map-pin", "ZTL", "red"], ["car", "الباركينغ", "gold"], ["world", "البيشكليت", "green"]], gap=1.2),
   dict(k="vs", at="وحتى فالفلوس ديال", until="وكاين تقدير كيقول", box=WIDE,
        right=dict(title="دابا", value="50%", sub="libero uso", icon="wallet", color="gold"),
        left=dict(title="المشروع", value="30%", sub="almeno · strade e sicurezza", icon="tool", color="blue"), gap=3.0),
   dict(k="big", text="740 M€", sub="proventi liberi · stima 2024", at="وكاين تقدير كيقول", until="وشنو كاين فالمشروع"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="وشنو كاين فالمشروع", until="الكومونات عطاو مثال", box=BIGMAP),
   dict(k="bars", at="الكومونات عطاو مثال", until="والأجل باش توصلك", box=BAR, bars=[
     ["دابا", 173, "173 €", "red"], ["المشروع", 75, "75 €", "gold"]]),
   dict(k="vs", at="والأجل باش توصلك", until="ولكن رد البال، وعاود", box=WIDE,
        right=dict(title="دابا", value="90", sub="giorni notifica", icon="mail", color="gold"),
        left=dict(title="المشروع", value="45", sub="giorni (proposta)", icon="clock", color="blue"), gap=3.0),
   dict(k="warn", text="اليوم: القانون والخطيات القديمة", at="ولكن رد البال، وعاود", until="وكاين حوايج أخرى"),
   dict(k="cards", at="وكاين حوايج أخرى", until="شنو غادي يوقع من بعد؟", box=WIDE, cols=2, cards=[
     ["license", "10 سنين", "rinnovo fino a 65 (proposta)"], ["phone", "فالتيليفون", "documenti digitali"]], gap=2.0),
   dict(k="steps", at="شنو غادي يوقع من بعد؟", until="والتطبيق ديال الكود", box=WIDE, steps=[
     ["الكومونات", "10/12"], ["مجلس الدولة", "dicembre"], ["البرلمان", "..."], ["القانون", "?"]], gap=2.5, check_after=99),
   dict(k="big", text="2028", sub="applicazione · data non certa", at="والتطبيق ديال الكود", until="إذن، شنو دير"),
   dict(k="people", at="إذن، شنو دير", until="والحاجة اللي ما تبدلاتش", box=FULL, people=["worker", "man"],
        say=[dict(who=0, text="الخطيات تبدلات؟", at=0.5), dict(who=1, text="باقي لا", at=3.0, bg="red")]),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="والحاجة اللي ما تبدلاتش", until="وإلى بغيتي التفاصيل", box=BIGMAP),
   dict(k="hub", at="وإلى بغيتي التفاصيل", until="وحتى الكوموني ديالك", box=HUBB, center=["license", "البيرمي المغربي"],
        items=[["calendar", "عام", "gold"], ["clock", "أقل من 6", "green"], ["check", "قبل الريزيدينسا", "blue"], ["file-text", "A.G. 448", "red"]], gap=1.2),
   dict(k="people", at="وحتى الكوموني ديالك", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="والزيتيإيل؟", at=0.5), dict(who=1, text="سول الكوموني", at=3.0, bg="green")]),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="05 · الميزانية: شنو تزاد", src=S_MAN, items=[
   dict(k="chapter", num="05", title="الميزانية: شنو تزاد", at=0.2, until="القانون ديال الميزانية"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="القانون ديال الميزانية", until="شنو تزاد هاد السيمانة؟", box=BIGMAP),
   dict(k="big", text="34", sub="emendamenti dei relatori", at="شنو تزاد هاد السيمانة؟", until="والتصويت فاللجنة كيرجع"),
   dict(k="steps", at="والتصويت فاللجنة كيرجع", until="والأجل هو واحد", box=WIDE, steps=[
     ["اللجنة", "15/12"], ["آخر أجل", "16/12"], ["القاعة", "18/12"], ["الشيوخ", "..."]], gap=2.0, check_after=99),
   dict(k="calendar", at="والأجل هو واحد", until="شنو كاين فالتعديلات؟", box=WIDE, day=31, month=12, sub="o esercizio provvisorio"),
   dict(k="cards", at="شنو كاين فالتعديلات؟", until="ثانيا، الإيمو", box=WIDE, cols=2, cards=[
     ["car", "السوبربولو", "200 kW · 2027"], ["file-text", "اقتراح", "emendamento"]], gap=2.0),
   dict(k="hub", at="ثانيا، الإيمو", until="رابعا، الآبي سوسيال", box=HUBB, center=["file-text", "التعديلات"],
        items=[["home", "الإيمو 2028", "gold"], ["building-hospital", "الصحة 2027", "green"], ["car", "200 kW", "blue"], ["users", "الآبي", "red"]], gap=1.5),
   dict(k="people", at="رابعا، الآبي سوسيال", until="وكاين حتى تعديلات أخرى", box=FULL, people=["worker", "elder"],
        say=[dict(who=0, text="جيت فالتسعينات", at=0.5), dict(who=1, text="تسنى التصويت", at=4.0, bg="gold")]),
   dict(k="icons", at="وكاين حتى تعديلات أخرى", until="وشنو باقي ما تحسمش؟", box=ICO, cols=3, items=[
     ["receipt", "14 € فالنهار", "blue"], ["world", "الجنوب", "gold"], ["map-pin", "الشمال", "green"]], gap=1.2),
   dict(k="bars", at="وشنو باقي ما تحسمش؟", until="شنو كيهمك نتا", box=BAR, bars=[
     ["4×", 2447, "2.447 €", "green"], ["5× ؟", 3059, "3.059 €", "gold"]]),
   dict(k="warn", text="الكوندونو: ما كاين حتى نص متفق عليه", at="والكوندونو ديال البني", until="والحاجة الأكيدة"),
   dict(k="vs", at="والحاجة الأكيدة", until="وإلى شفتي فيديو", box=WIDE,
        right=dict(title="2026", value="1.000 €", sub="lordi", icon="coin-euro", color="gold"),
        left=dict(title="2027", value="1.032 €", sub="+3,2%", icon="trending-up", color="green"), gap=3.0),
   dict(k="people", at="وإلى شفتي فيديو", until="وإلى عجبك هاد الشرح", box=FULL, people=["girl", "office"],
        say=[dict(who=0, text="بونوس جديد؟", at=0.4), dict(who=1, text="تسنى الجريدة الرسمية", at=2.5, bg="red")]),
   dict(k="cards", at="شنو كيهمك نتا", until="والكوندونو ديال البني", box=WIDE, cols=3, cards=[
     ["coin-euro", "البانسيون", "pensioni"], ["building-hospital", "الصحة", "precari"], ["car", "الطوموبيل", "superbollo"]], gap=2.0),
   dict(k="cta", at="وإلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="06 · الأجندة حتى آخر العام", src=S_AGE, items=[
   dict(k="chapter", num="06", title="الأجندة حتى آخر العام", at=0.2, until="اليوم، ربعطاش دجنبر"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="اليوم، ربعطاش دجنبر", until="غدا، نهار خمسطاش", box=BIGMAP),
   dict(k="calendar", at="غدا، نهار خمسطاش", until="الأولى، الأدي", box=WIDE, day=15, month=12, sub="ADI · NoiPA · taxi"),
   dict(k="cards", at="الأولى، الأدي", until="نهار سطاش دجنبر، جوج", box=WIDE, cols=3, cards=[
     ["home", "الأدي", "15/12"], ["building-bank", "NoiPA", "tredicesima"], ["car", "الطاكسي", "8-22"]], gap=2.5),
   dict(k="calendar", at="نهار سطاش دجنبر، جوج", until="الأول: الكارطا", box=WIDE, day=16, month=12, sub="Carta · IMU"),
   dict(k="hub", at="الأول: الكارطا", until="الثاني: الصولد", box=HUBB, center=["credit-card", "الكارطا"],
        items=[["shopping-cart", "أول شرية", "green"], ["coin-euro", "500 €", "gold"], ["calendar", "قبل 16/12", "red"], ["clock", "حتى أكتوبر", "blue"]], gap=1.5),
   dict(k="vs", at="الثاني: الصولد", until="مثال حسبناه", box=WIDE,
        right=dict(title="الدار ديالك", value="0 €", sub="abitazione principale", icon="home", color="green"),
        left=dict(title="الدار الثانية", value="IMU", sub="saldo 16/12", icon="home-dollar", color="gold"), gap=3.0),
   dict(k="text", text="500 € × 1,05 × 160 × 0,86% = 722,40 € · saldo ≈ 361 €", at="مثال حسبناه", until="ونفس النهار، إضراب", y=540, size=56),
   dict(k="calendar", at="ونهار سطاش وسبعطاش", until="واللي عندهم طلب جديد", box=WIDE, day=17, month=12, sub="assegno unico 16-17/12"),
   dict(k="people", at="واللي عندهم طلب جديد", until="ومن تمنطاش دجنبر حتى", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="بدلت الإيبان", at=0.4), dict(who=1, text="آخر الشهر", at=3.0, bg="gold")]),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="ومن تمنطاش دجنبر حتى", until="ونهار واحد وعشرين دجنبر", box=BIGMAP),
   dict(k="calendar", at="ونهار واحد وعشرين دجنبر", until="ونهار واحد وتلاتين دجنبر، بزاف", box=WIDE, day=21, month=12, sub="Charif Al Idrissi"),
   dict(k="cards", at="ونهار واحد وتلاتين دجنبر، بزاف", until="وفيناير، من واحد", box=WIDE, cols=2, cards=[
     ["heart", "الماماوات", "720 €"], ["baby-carriage", "الكريش", "3.600 €"], ["file-text", "الإيزي", "scade"], ["stethoscope", "الشهادة", "invalidità"]], gap=2.5),
   dict(k="calendar", at="وفيناير، من واحد", until="نصيحة: دير ليستة", box=WIDE, day=10, month=1, sub="contributi colf · ott-dic"),
   dict(k="icons", at="نصيحة: دير ليستة", box=ICO, cols=3, items=[
     ["phone", "الليستة", "blue"], ["clock", "قبل بيومين", "gold"], ["check", "دير الخطوة", "green"]], gap=1.0),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="07 · مثال عملي: الحاج محمد", src=S_CASE, items=[
   dict(k="chapter", num="07", title="مثال عملي: الحاج محمد", at=0.2, until="الحاج محمد، عندو"),
   dict(k="map", view="north", hl=["Liguria"], labels=True, at="الحاج محمد، عندو", until="وكيفاش عرف يوسف", box=BIGMAP),
   dict(k="people", at="وكيفاش عرف يوسف", until="الحاج محمد عندو مرض", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="إمبيريا فالليستة؟", at=0.4), dict(who=1, text="إيه", at=3.0, bg="red")]),
   dict(k="calendar", at="الحاج محمد عندو مرض", until="عادة، الشهادة كتبقى صالحة", box=WIDE, day=20, month=11, sub="certificato medico"),
   dict(k="vs", at="عادة، الشهادة كتبقى صالحة", until="يعني من اليوم", box=WIDE,
        right=dict(title="يوسف حسب", value="18/2", sub="90 giorni", icon="x", color="red"),
        left=dict(title="الصحيح", value="31/12", sub="msg INPS 4115", icon="check", color="green"), gap=4.0),
   dict(k="big", text="17", sub="يوم باقيين", at="يعني من اليوم", until="دابا، يوسف جاب"),
   dict(k="doc", at="دابا، يوسف جاب", until="الحاجة الأولى: الرقم", box=DOCB, title="CERTIFICATO MEDICO", rows=CERT, focus=0, tag="04", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="الحاجة الأولى: الرقم", until="الحاجة الثانية: التاريخ", box=DOCB, title="CERTIFICATO MEDICO", rows=CERT, focus=0, tag="04 · NUMERO", done=[], warn=[], doc_at=0.0),
   dict(k="doc", at="الحاجة الثانية: التاريخ", until="الحاجة الثالثة: الطبيب", box=DOCB, title="CERTIFICATO MEDICO", rows=CERT, focus=1, tag="03 · DATA", done=[0], warn=[], doc_at=0.0),
   dict(k="doc", at="الحاجة الثالثة: الطبيب", until="والحاجة الرابعة، والمهمة", box=DOCB, title="CERTIFICATO MEDICO", rows=CERT, focus=2, tag="02 · MEDICO", done=[0, 1], warn=[], doc_at=0.0),
   dict(k="doc", at="والحاجة الرابعة، والمهمة", until="شنو خاص يوسف يدير؟", box=DOCB, title="CERTIFICATO MEDICO", rows=CERT, focus=3, tag="01 · 31/12", done=[0, 1, 2], warn=[3], doc_at=0.0),
   dict(k="icons", at="شنو خاص يوسف يدير؟", until="ثانيا، ياخد الريسيفوطا", box=ICO, cols=4, items=[
     ["file-certificate", "الورقة", "gold"], ["id", "الكارطا", "blue"], ["file-text", "الكود فيسكال", "green"], ["license", "البيرميسو", "red"]], gap=1.0),
   dict(k="steps", at="ثانيا، ياخد الريسيفوطا", until="ورابعا، يوسف استغل", box=WIDE, steps=[
     ["الطلب", "1"], ["الريسيفوطا", "2"], ["الفيزيطا", "3"]], gap=2.0, check_after=99),
   dict(k="people", at="ورابعا، يوسف استغل", until="ودابا مقارنة", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="فعلت إيتي واليت", at=0.5, bg="green"), dict(who=1, text="خاصني الكارطا", at=5.0, bg="gold")]),
   dict(k="map", view="north", pins=["Torino"], labels=True, at="ودابا مقارنة", until="والفرق بيناتهم", box=BIGMAP),
   dict(k="vs", at="والفرق بيناتهم", until="وأربعة ديال الأخطاء", box=WIDE,
        right=dict(title="إمبيريا", value="2", sub="certificato + domanda", icon="file-text", color="gold"),
        left=dict(title="طورينو", value="1", sub="certificato = domanda", icon="check", color="green"), gap=3.0),
   dict(k="steps", at="وأربعة ديال الأخطاء", box=WIDE, steps=[
     ["90 يوم", "1"], ["الأيام الأخيرة", "2"], ["بلا ما تسول", "3"], ["خلصني", "4"]], gap=2.5, check_after=99, bad=True),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="08 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="08", title="من المغرب", at=0.2, until="الخبر الأول: غدا"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=True, at="الخبر الأول: غدا", until="فهاد الاجتماع، كيقررو", box=BIGMAP),
   dict(k="calendar", at="فهاد الاجتماع، كيقررو", until="إلى عندك مشروع", box=WIDE, day=15, month=12, sub="Consiglio Bank Al-Maghrib"),
   dict(k="people", at="إلى عندك مشروع", until="الخبر الثاني: الدرهم", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="الكريدي ديال الدار؟", at=0.5), dict(who=1, text="البنكة كتقرر", at=4.0, bg="gold")]),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="الخبر الثاني: الدرهم", until="يعني ألف أورو كتساوي", box=BIGMAP),
   dict(k="vs", at="يعني ألف أورو كتساوي", until="ولكن نعاودو النصيحة", box=WIDE,
        right=dict(title="الأورو", value="1.000 €", sub="riferimento", icon="currency-euro", color="gold"),
        left=dict(title="الدرهم", value="~11.000", sub="DH · prima delle spese", icon="cash", color="green"), gap=3.0),
   dict(k="icons", at="ولكن نعاودو النصيحة", until="والدرهم مربوط بسلة", box=ICO, cols=3, items=[
     ["percentage", "الكوميسيون", "red"], ["chart-bar", "الكورس", "blue"], ["building-store", "الوكالة", "gold"]], gap=1.0),
   dict(k="bars", at="والدرهم مربوط بسلة", until="الخبر الثالث: التحويلات", box=BAR, bars=[
     ["الأورو", 60, "60%", "gold"], ["الدولار", 40, "40%", "green"]]),
   dict(k="big", text="116,8 Mld DH", sub="rimesse MRE · fine ottobre · +13%", at="الخبر الثالث: التحويلات", until="الخبر الرابع: قانون"),
   dict(k="steps", at="الخبر الرابع: قانون", until="الخبر الخامس: البرنامج", box=WIDE, steps=[
     ["البرلمان", "OK"], ["الجريدة الرسمية", "..."]], gap=2.5, check_after=99),
   dict(k="cards", at="الخبر الخامس: البرنامج", until="الخبر السادس: تمويلكم", box=WIDE, cols=3, cards=[
     ["school", "الشريف الإدريسي", "ricerca"], ["coin-euro", "200 MDH", "budget"], ["calendar", "21/12", "CNRST"]], gap=2.0),
   dict(k="people", at="الخبر السادس: تمويلكم", until="ودابا، نصائح للسفر", box=FULL, people=["office", "man"],
        say=[dict(who=0, text="مشروع فالبلاد", at=0.4), dict(who=1, text="عن بعد", at=3.0, bg="green")]),
   dict(k="hub", at="ودابا، نصائح للسفر", until="رابعا، البيرمي الرقمي", box=HUBB, center=["luggage", "السفر"],
        items=[["receipt", "الريسيفوطا", "blue"], ["plane", "مباشرة", "gold"], ["cash", "10.000 €", "red"], ["car", "180 يوم", "green"]], gap=1.5),
   dict(k="warn", text="فالمغرب: البيرمي ديال الكارطون", at="رابعا، البيرمي الرقمي", until="خامسا، شوف الباسبور"),
   dict(k="icons", at="خامسا، شوف الباسبور", until="وإلى البيرمي المغربي ديالك", box=ICO, cols=3, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "الكارطا الوطنية", "green"], ["calendar", "الموعد", "gold"]], gap=1.0),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Casablanca"], labels=True, at="وإلى البيرمي المغربي ديالك", box=BIGMAP),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="09 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="09", title="سؤال وجواب", at=0.2, until="السؤال الأول:"),
   dict(k="people", at="السؤال الأول:", until="السؤال الثاني:", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="الفيربال غادي يتعاود؟", at=0.4), dict(who=1, text="لا · الحقوق كتبقى", at=4.0, bg="green")]),
   dict(k="map", view="north", pins=["Milano"], labels=True, at="السؤال الثاني:", until="السؤال الثالث:", box=BIGMAP),
   dict(k="map", view="italy", hl=["Toscana"], labels=True, at="السؤال الثالث:", until="السؤال الرابع:", box=BIGMAP),
   dict(k="vs", at="السؤال الرابع:", until="السؤال الخامس:", box=WIDE,
        right=dict(title="CIE", value="إيه", sub="IT-Wallet", icon="id", color="green"),
        left=dict(title="SPID", value="لا", sub="secondo le fonti", icon="x", color="red"), gap=2.0),
   dict(k="people", at="السؤال الخامس:", until="السؤال السادس:", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="نسيت الكارطون", at=0.4), dict(who=1, text="التيليفون كيكفي", at=3.5, bg="green")]),
   dict(k="people", at="السؤال السادس:", until="السؤال السابع:", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="الخطية نقصات؟", at=0.4), dict(who=1, text="مشروع", at=2.5, bg="red")]),
   dict(k="big", text="+3,2%", sub="pensioni · gennaio 2027", at="السؤال السابع:", until="السؤال التامن:"),
   dict(k="people", at="السؤال التامن:", until="السؤال التاسع:", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="بديت فـ2002", at=0.4), dict(who=1, text="تعديل · تسنى", at=3.5, bg="gold")]),
   dict(k="calendar", at="السؤال التاسع:", until="السؤال العاشر:", box=WIDE, day=16, month=12, sub="Carta · prima spesa"),
   dict(k="people", at="السؤال العاشر:", until="السؤال الحادي عشر:", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="ساكنة فالدار ديالي", at=0.4), dict(who=1, text="ما كاينش الإيمو", at=3.0, bg="green")]),
   dict(k="map", **MED, route=["Roma", "Casablanca", "plane"], at="السؤال الحادي عشر:", until="السؤال التاني عشر:", box=BIGMAP),
   dict(k="people", at="السؤال التاني عشر:", until="السؤال التالت عشر:", box=FULL, people=["man", "worker"],
        say=[dict(who=0, text="خلصني ونزرب ليك", at=0.4, bg="red"), dict(who=1, text="هادا نصب", at=3.5, bg="gold")]),
   dict(k="people", at="السؤال التالت عشر:", until="السؤال الربعطاش:", box=FULL, people=["student", "clerk"],
        say=[dict(who=0, text="11.000 درهم؟", at=0.4), dict(who=1, text="ناقص المصاريف", at=3.5, bg="gold")]),
   dict(k="hub", at="السؤال الربعطاش:", until="السؤال الخمسطاش:", box=HUBB, center=["license", "البيرمي المغربي"],
        items=[["calendar", "عام", "gold"], ["clock", "أقل من 6", "green"], ["check", "بلا امتحان", "blue"], ["alert-triangle", "تبدلو", "red"]], gap=1.2),
   dict(k="vs", at="السؤال الخمسطاش:", until="السؤال السطاش:", box=WIDE,
        right=dict(title="البيرمي", value="إيه", sub="IT-Wallet", icon="license", color="green"),
        left=dict(title="البيرميسو", value="لا", sub="non indicato", icon="x", color="red"), gap=2.0),
   dict(k="people", at="السؤال السطاش:", box=FULL, people=["girl", "office"],
        say=[dict(who=0, text="والإيزي؟", at=0.4), dict(who=1, text="ما زال", at=2.5, bg="gold")]),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="10 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="10", title="الملخص والتواريخ", at=0.2, until="الخبر الأول: الإعاقة. من"),
   dict(k="rows", at="الخبر الأول: الإعاقة. من", until="الكارطا قبل سطاش", rows=[
     ("الإعاقة", "31/12", "الخبر الأول: الإعاقة. من"),
     ("البيرمي الرقمي", "CIE", "الخبر الثاني: البيرمي"),
     ("الكود ديال الطريق", "?", "الخبر الثالث: الكود"),
     ("الميزانية", "18/12", "الخبر الرابع: الميزانية"),
     ("الأجندة", "16/12", "الخبر الخامس: الأجندة"),
   ]),
   dict(k="map", view="north", hl=["Liguria"], labels=True, at="والمثال العملي: الحاج", until="ومن المغرب: مجلس", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="ومن المغرب: مجلس", until="وشنو باقي مشروع؟", box=BIGMAP),
   dict(k="cards", at="وشنو باقي مشروع؟", until="ودابا التواريخ", box=WIDE, cols=2, cards=[
     ["car", "الكود", "progetto"], ["coin-euro", "5×", "proposta"], ["users", "الآبي", "emendamento"], ["home", "الكوندونو", "?"]], gap=1.5),
   dict(k="steps", at="ودابا التواريخ", until="نهار سطاش دجنبر: الكارطا", box=WIDE, steps=[
     ["الأدي · نوي با", "15/12"], ["بنك المغرب", "15/12"]], gap=2.5, check_after=99),
   dict(k="steps", at="نهار سطاش دجنبر: الكارطا", until="نهار واحد وعشرين: الشريف", box=WIDE, steps=[
     ["الكارطا · الإيمو", "16/12"], ["الأسينيو", "16-17/12"], ["الهدنة · القاعة", "18/12"]], gap=2.5, check_after=99),
   dict(k="steps", at="نهار واحد وعشرين: الشريف", until="تلاتة ديال النصائح", box=WIDE, steps=[
     ["الشريف الإدريسي", "21/12"], ["الماماوات · الشهادة", "31/12"], ["الإيزي الجديد", "1/1"]], gap=2.5, check_after=99),
   dict(k="hub", at="تلاتة ديال النصائح", until="سيفي هاد الفيديو", box=HUBB, center=["clipboard-check", "النصائح"],
        items=[["file-certificate", "تاريخ الشهادة", "gold"], ["scale", "غير القانون", "red"], ["license", "الكارطون", "blue"], ["calendar", "الليستة", "green"]], gap=1.5),
   dict(k="people", at="سيفي هاد الفيديو", until="ابوني فالقناة، كل", box=FULL, people=["hijab", "man", "elder"],
        say=[dict(who=0, text="سيفيتو", at=1.0), dict(who=1, text="صيفطو لخويا", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، كل", until="ونتا، واش عندك", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="people", at="ونتا، واش عندك", box=FULL, people=["woman", "girl"],
        say=[dict(who=0, text="عندي شهادة كتسنى", at=0.5, bg="gold"), dict(who=1, text="كتب فالكومونتير", at=3.0)]),
 ]),
]

THUMB = dict(
  title=[("الإعاقة: الشهادة الطبية", (236, 196, 96)), "الطلب قبل آخر العام", "والبيرمي فالتيليفون"],
  num="31/12", numsub="آخر أجل · الإنفاليديتا",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
