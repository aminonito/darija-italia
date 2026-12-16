import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-16.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-16-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
T2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-16-h2.json"), encoding="utf-8"))["blocks"]
T.update(T2)
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-16-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_AU = "QuiFinanza 16/12/2026 · LentePubblica 1/12 · Enac Informa 2/12 · INPS msg 3931/2025"
S_AU27 = "Money.it 30/11/2026 · InformazioneFiscale 26/11/2026 · decreto in GU 24/11/2026 · calcoli nostri"
S_INF = "ANSA 16/12/2026 · Investimenti Magazine 16/12 · Edotto 12/11 · MySolution 13/11 · Milano Finanza 15/12"
S_Q64 = "Sky TG24 15/12/2026 · Milano Finanza 15/12 · Fanpage 15/12 · proposta, NON legge"
S_AGE = "LentePubblica 1/12/2026 · Enac Informa 2/12 · registro 13-16/12 (Carta, IMU, ADI, colf)"
S_MUL = "Codice della strada artt. 201, 203, 204-bis · SicurAUTO · PMI.it · Motor1 · Altroconsumo · calcoli nostri"
S_MAR = "Telquel 15/12/2026 · Le Desk 15/12 · Médias24 15/12 · Financial Afrik 15/12 · registro (consigli viaggio)"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
VB = ["DATA VIOLAZIONE", "DATA NOTIFICA", "IMPORTO", "RICORSO"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · الأسينيو أونيكو ديال دجنبر", src=S_AU, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="إلى ما زال ما مشترك", sub="الأربعاء 16 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["hijab", "man", "child"],
        say=[dict(who=0, text="الأسينيو دخل؟", at=1.5), dict(who=1, text="شحال غادي يزيد؟", at=6.0, bg="gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=2, cards=[
     ["users", "الأسينيو أونيكو", "16-17/12"], ["trending-up", "الغلا", "5,4%"],
     ["briefcase", "كوطا 64", "proposta"], ["calendar", "الآجال", "16-31/12"]], gap=2.5),
   dict(k="doc", at="ومن بعد، مثال عملي", until="ومن المغرب، القرار", box=DOCB, title="VERBALE", rows=VB, focus=1, tag="06", done=[], warn=[], doc_at=0.3),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="ومن المغرب، القرار", until="وفالأخير، الأسئلة", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: الأسينيو", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["file-text", "المصادر", "green"], ["scale", "القانون", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الأسينيو أونيكو ديال دجنبر", at="الخبر الأول: الأسينيو", until="اللي كياخد الأسينيو أونيكو من قبل"),
   dict(k="calendar", at="اللي كياخد الأسينيو أونيكو من قبل", until="أما إلى كان عندك", box=WIDE, day=16, month=12, sub="16 e 17 dicembre · senza variazioni"),
   dict(k="icons", at="أما إلى كان عندك", until="واللي دار الطلب لأول", box=ICO, cols=3, items=[
     ["file-certificate", "إيزي جديد", "gold"], ["heart", "ولد تزاد", "green"], ["credit-card", "إيبان جديد", "blue"]], gap=1.5),
   dict(k="steps", at="واللي دار الطلب لأول", until="وكيفاش تعرف واش دخلو؟", box=WIDE, steps=[
     ["الطلب فنونبر", "1"], ["الدراسة", "2"], ["آخر دجنبر", "3"]], gap=1.8, check_after=99),
   dict(k="people", at="وكيفاش تعرف واش دخلو؟", until="فالتطبيق، الطريق هي", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="فين نشوف؟", at=0.4), dict(who=1, text="التطبيق بالسبيد", at=3.0, bg="green")]),
   dict(k="steps", at="فالتطبيق، الطريق هي", until="وإلى كانت عندك شي زيادة", box=WIDE, steps=[
     ["Fascicolo", "1"], ["Prestazioni", "2"], ["Pagamenti", "3"]], gap=1.5, check_after=99),
   dict(k="hub", at="وإلى كانت عندك شي زيادة", until="ورد البال: التاريخ", box=HUBB, center=["phone", "أونلاين"],
        items=[["calendar", "التاريخ", "gold"], ["currency-euro", "المبلغ", "green"], ["mail", "إيميل", "blue"], ["phone", "ميساج", "red"]], gap=1.5),
   dict(k="warn", text="التاريخ ماشي ضمانة", at="ورد البال: التاريخ", until="وتفكر حتى بلي البنكة"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="وتفكر حتى بلي البنكة", box=BIGMAP),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الزيادة ديال 2027 والإيزي", src=S_AU27, items=[
   dict(k="chapter", num="02", title="الزيادة ديال 2027 والإيزي", at=0.2, until="الحكومة نشرات فالجريدة"),
   dict(k="calendar", at="الحكومة نشرات فالجريدة", until="هاد الرقم مؤقت", box=WIDE, day=24, month=11, sub="decreto in Gazzetta Ufficiale"),
   dict(k="big", text="3,2%", sub="rivalutazione provvisoria 2027", at="هاد الرقم مؤقت", until="ولكن الحساب اللي دارو"),
   dict(k="vs", at="ولكن الحساب اللي دارو", until="والحد الأدنى كان", box=WIDE,
        right=dict(title="2026", value="203,80 €", sub="massimo per figlio minore", icon="currency-euro", color="blue"),
        left=dict(title="2027", value="210,32 €", sub="stima · mese", icon="trending-up", color="green"), gap=2.5),
   dict(k="vs", at="والحد الأدنى كان", until="وحتى العتبات ديال الإيزي", box=WIDE,
        right=dict(title="2026", value="58,30 €", sub="minimo per figlio minore", icon="currency-euro", color="blue"),
        left=dict(title="2027", value="60,17 €", sub="stima · mese", icon="trending-up", color="green"), gap=2.5),
   dict(k="bars", at="وحتى العتبات ديال الإيزي", until="خلينا ناخدو مثال", box=BAR, bars=[
     ["2026", 17468, "17.468 €", "blue"], ["2027", 18027, "18.027 €", "green"]]),
   dict(k="map", view="north", pins=["Torino"], labels=True, at="خلينا ناخدو مثال", until="اليوم كياخد تقريبا", box=BIGMAP),
   dict(k="people", at="اليوم كياخد تقريبا", until="مثال ثاني: سميرة", box=FULL, people=["man", "child", "girl"],
        say=[dict(who=0, text="زيادة تلطاش أورو", at=2.5, bg="green"), dict(who=1, text="فالشهر؟", at=6.0)]),
   dict(k="people", at="مثال ثاني: سميرة", until="وإمتى غادي تبان", box=FULL, people=["hijab", "child"],
        say=[dict(who=0, text="غير أورو وتمانين", at=2.0, bg="gold")]),
   dict(k="steps", at="وإمتى غادي تبان", until="ودابا أهم حاجة", box=WIDE, steps=[
     ["يناير: القديم", "1"], ["فبراير: الجديد", "2"], ["الفرق من بعد", "3"]], gap=2.0, check_after=99),
   dict(k="calendar", at="ودابا أهم حاجة", until="إلى درتيها قبل تمنية", box=WIDE, day=31, month=12, sub="scade l'ISEE 2026"),
   dict(k="cards", at="إلى درتيها قبل تمنية", until="وإلى عندك دار ولا جزء", box=WIDE, cols=3, cards=[
     ["check", "قبل 28/2", "importo pieno"], ["alert-triangle", "بلا إيزي", "solo minimo"], ["calendar", "قبل 30/6", "arretrati"]], gap=2.5),
   dict(k="map", **MED, route=["Torino", "Nador", "plane"], at="وإلى عندك دار ولا جزء", until="النصيحة ديالنا", box=BIGMAP),
   dict(k="icons", at="النصيحة ديالنا", box=ICO, cols=4, items=[
     ["file-text", "الكونطرا", "blue"], ["building-bank", "الكونطويات", "green"], ["home", "دار فالمغرب", "gold"], ["users", "الكاف", "red"]], gap=1.2),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · الغلا ديال نونبر والبانسيون", src=S_INF, items=[
   dict(k="chapter", num="03", title="الغلا ديال نونبر", at=0.2, until="اليوم الصباح، المعهد"),
   dict(k="big", text="5,4%", sub="inflazione novembre 2026 · dato definitivo Istat", at="اليوم الصباح، المعهد", until="فالأول، التقدير"),
   dict(k="bars", at="فالأول، التقدير", until="وعلى شهر واحد", box=BAR, bars=[
     ["أكتوبر", 5.5, "5,5%", "red"], ["نونبر مؤقت", 5.5, "5,5%", "gold"], ["نونبر نهائي", 5.4, "5,4%", "green"]]),
   dict(k="big", text="-0,4%", sub="novembre su ottobre", at="وعلى شهر واحد", until="شنو كيعني هادشي"),
   dict(k="people", at="شنو كيعني هادشي", until="إلى كانت العائلة كتصرف", box=FULL, people=["woman", "man"],
        say=[dict(who=0, text="شحال فالجيب؟", at=0.4), dict(who=1, text="نحسبو", at=2.5, bg="green")]),
   dict(k="vs", at="إلى كانت العائلة كتصرف", until="والسبب الكبير", box=WIDE,
        right=dict(title="نونبر 2025", value="2.000 €", sub="spesa del mese", icon="shopping-cart", color="blue"),
        left=dict(title="نونبر 2026", value="2.108 €", sub="+108 € · 5,4%", icon="trending-up", color="red"), gap=2.5),
   dict(k="hub", at="والسبب الكبير", until="وإلى كان الإيزي ديالك منخفض", box=HUBB, center=["bolt", "الطاقة"],
        items=[["bolt", "الضو", "gold"], ["flame", "الغاز", "red"], ["gas-station", "المحروقات", "blue"], ["home", "الدار", "green"]], gap=1.0),
   dict(k="big", text="9.796 €", sub="ISEE · bonus sociale luce e gas automatico", at="وإلى كان الإيزي ديالك منخفض", until="ولكن الخبر المزيان"),
   dict(k="people", at="ولكن الخبر المزيان", until="ودابا علاش هاد الرقم", box=FULL, people=["man", "woman"],
        say=[dict(who=0, text="ما زادش؟", at=0.4), dict(who=1, text="نقص شوية", at=2.5, bg="green")]),
   dict(k="cards", at="ودابا علاش هاد الرقم", until="وهنا ندخلو للخبر", box=WIDE, cols=2, cards=[
     ["user", "البانسيون", "perequazione"], ["users", "الأسينيو أونيكو", "importi 2027"]], gap=2.0),
   dict(k="chapter", num="03", title="البانسيون من يناير", at="وهنا ندخلو للخبر", until="الإينبس أعلنات فنونبر"),
   dict(k="calendar", at="الإينبس أعلنات فنونبر", until="والنسبة المؤقتة", box=WIDE, day=1, month=1, sub="rata di gennaio 2027 · per tutti"),
   dict(k="big", text="3,2%", sub="rivalutazione provvisoria · gennaio 2027", at="والنسبة المؤقتة", until="مثال بسيط: البانسيون"),
   dict(k="bars", at="مثال بسيط: البانسيون", until="هادشي بالنسبة", box=BAR, bars=[
     ["1.000 €", 1032, "1.032 €", "green"], ["1.500 €", 1548, "1.548 €", "blue"]]),
   dict(k="people", at="هادشي بالنسبة", until="مثلا، اللي البانسيون", box=FULL, people=["elder", "woman"],
        say=[dict(who=0, text="الزيادة كاملة؟", at=0.5), dict(who=1, text="تحت 4 مرات الحد الأدنى", at=3.5, bg="green")]),
   dict(k="steps", at="مثلا، اللي البانسيون", until="ورد البال لحاجة", box=WIDE, steps=[
     ["حتى 4 مرات", "100%"], ["من 4 حتى 5", "85%"], ["فوق 5", "أقل"]], gap=2.0, check_after=99),
   dict(k="warn", text="3,2% مؤقت · التصحيح من بعد", at="ورد البال لحاجة", until="إلى عندك الواليدين"),
   dict(k="map", view="north", pins=["Milano"], labels=True, at="إلى عندك الواليدين", box=BIGMAP),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · كوطا 64: باقي اقتراح", src=S_Q64, items=[
   dict(k="chapter", num="04", title="كوطا 64 فالميزانية", at=0.2, until="البارح، نهار خمسطاش"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="البارح، نهار خمسطاش", until="ولكن رد البال مزيان", box=BIGMAP),
   dict(k="warn", text="اقتراح · ماشي قانون", at="ولكن رد البال مزيان", until="شنو كيقول هاد الاقتراح"),
   dict(k="vs", at="شنو كيقول هاد الاقتراح", until="وخاصك تكون جمعتي", box=WIDE,
        right=dict(title="العادي", value="67", sub="pensione di vecchiaia", icon="user", color="blue"),
        left=dict(title="كوطا 64", value="64", sub="proposta 2027", icon="briefcase", color="gold"), gap=2.0),
   dict(k="cards", at="وخاصك تكون جمعتي", until="والشروط خاصها تكون", box=WIDE, cols=2, cards=[
     ["user", "الراجل", "64 · 39 anni"], ["users", "المرا", "64 · 38 anni"]], gap=2.0),
   dict(k="steps", at="والشروط خاصها تكون", until="وهي تجربة غير", box=WIDE, steps=[
     ["الشروط", "31/12/2026"], ["الطلب", "30/4/2027"], ["البانسيون", "1/5/2027"]], gap=2.5, check_after=99),
   dict(k="hub", at="وحسب المصادر، تقدر تجمع", until="شنو المشكل؟", box=HUBB, center=["building-bank", "الإينبس"],
        items=[["briefcase", "خدمة خاصة", "blue"], ["building-bank", "خدمة عمومية", "green"], ["tool", "حساب راسك", "gold"], ["pig-money", "2,4 مليار", "red"]], gap=1.5),
   dict(k="people", at="شنو المشكل؟", until="والنقابة الكبيرة", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="غادي تنقص البانسيون؟", at=0.5), dict(who=1, text="حسب المسار ديالك", at=4.0, bg="gold")]),
   dict(k="big", text="-10%", sub="stima CGIL · uomini · ricalcolo contributivo", at="والنقابة الكبيرة", until="وكاين حتى حد مؤقت"),
   dict(k="big", text="2.447 €", sub="4 × minimo 611,85 € · tetto temporaneo", at="وكاين حتى حد مؤقت", until="وشكون اللي ما داخلش"),
   dict(k="steps", at="وشكون اللي ما داخلش", until="مثال بسيط من الخيال", box=WIDE, steps=[
     ["العمر فالعام الجاي", "1"], ["السنين من بعد", "2"]], gap=2.0, check_after=99, bad=True),
   dict(k="map", view="north", pins=["Brescia"], labels=True, at="مثال بسيط من الخيال", until="إلى بقات الشروط", box=BIGMAP),
   dict(k="people", at="إلى بقات الشروط", until="وحتى من داخل", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="من 1987 كنخدم", at=0.5), dict(who=1, text="نحسبو قبل", at=4.0, bg="green")]),
   dict(k="steps", at="ودابا الوقت: الميزانية", until="النصيحة: ما تقدمش", box=WIDE, steps=[
     ["اللجنة", "1"], ["القاعة", "2"], ["مجلس الشيوخ", "3"], ["قبل 31/12", "4"]], gap=2.0, check_after=99),
   dict(k="warn", text="ما تستاقلش على حساب خبر", at="النصيحة: ما تقدمش", until="إلى عجبك هاد الشرح"),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الآجال ديال هاد الأيام", src=S_AGE, items=[
   dict(k="chapter", num="05", title="الآجال والفلوس", at=0.2, until="نبداو باليوم"),
   dict(k="calendar", at="نبداو باليوم", until="أولا، الكارطا ديال", box=WIDE, day=16, month=12, sub="oggi"),
   dict(k="big", text="500 €", sub="Carta Dedicata a te · ISEE ≤ 15.000 €", at="أولا، الكارطا ديال", until="إلى عندك هاد الكارطا"),
   dict(k="people", at="إلى عندك هاد الكارطا", until="ورد البال: هاد الكارطا", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="خبز وحليب", at=1.0), dict(who=1, text="اليوم آخر نهار", at=4.0, bg="red")]),
   dict(k="icons", at="ورد البال: هاد الكارطا", until="ثانيا، الإيمو", box=ICO, cols=3, items=[
     ["shopping-cart", "الماكلة", "green"], ["bolt", "الضو", "red"], ["gas-station", "البنزين", "red"]], gap=1.2),
   dict(k="vs", at="ثانيا، الإيمو", until="إلى نسيتي، كاين طريقة", box=WIDE,
        right=dict(title="الدار اللي ساكن فيها", value="0 €", sub="abitazione principale", icon="home", color="green"),
        left=dict(title="الدار الثانية", value="IMU", sub="saldo entro il 16/12", icon="home-dollar", color="red"), gap=3.0),
   dict(k="map", view="italy", pins=["Torino", "Napoli"], labels=False, at="إلى نسيتي، كاين طريقة", until="ثالثا، الأدي", box=BIGMAP),
   dict(k="cards", at="ثالثا، الأدي", until="رابعا، البونس ديال الماماوات", box=WIDE, cols=2, cards=[
     ["wallet", "الأدي الجديد", "15/12"], ["credit-card", "الشارجة", "23/12"]], gap=2.5),
   dict(k="big", text="720 €", sub="bonus mamme 2026 · 60 €/mese", at="رابعا، البونس ديال الماماوات", until="الخلصة كتجي فدجنبر"),
   dict(k="steps", at="الخلصة كتجي فدجنبر", until="إذن بقاو ليك", box=WIDE, steps=[
     ["الطلب", "31/12"], ["ولا", "31/1"], ["الخلصة", "12 · 1"]], gap=2.5, check_after=99),
   dict(k="big", text="15", sub="giorni al 31 dicembre", at="إذن بقاو ليك", until="خامسا، الإيزي"),
   dict(k="people", at="وسادسا، اللي عندو خدامة", until="باش ما يضيعش عليك", box=FULL, people=["elder", "woman"],
        say=[dict(who=0, text="الكونطريبوطي؟", at=0.5), dict(who=1, text="1-10 يناير", at=3.0, bg="gold")]),
   dict(k="hub", at="باش ما يضيعش عليك", until="وتفكير صغير", box=HUBB, center=["phone", "الليستة"],
        items=[["credit-card", "16/12", "gold"], ["wallet", "23/12", "green"], ["file-certificate", "31/12", "red"], ["users", "10/1", "blue"]], gap=1.2),
   dict(k="text", text="pensione 1/12 · tredicesima · fino a 154,94 € in più", at="وتفكير صغير", until="والنازبي ما عندهاش", y=540, size=54),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال: الخطية والريكورسو", src=S_MUL, items=[
   dict(k="chapter", num="06", title="الخطية: كيفاش تطعن", at=0.2, until="اليوم الصباح نشرنا"),
   dict(k="map", view="north", pins=["Bergamo"], labels=True, at="العائلة من الخيال", until="شنو يدير؟", box=BIGMAP),
   dict(k="people", at="شنو يدير؟", until="ودابا غادي نقراو", box=FULL, people=["man", "woman"],
        say=[dict(who=0, text="الخطية غالطة!", at=0.3), dict(who=1, text="ما تخلصش دغيا", at=2.5, bg="red")]),
   dict(k="doc", at="ودابا غادي نقراو", until="الحاجة الأولى: تاريخ", box=DOCB, title="VERBALE", rows=VB, focus=0, tag="04", done=[], warn=[], doc_at=0.2),
   dict(k="doc", at="الحاجة الأولى: تاريخ", until="الحاجة الثانية: تاريخ", box=DOCB, title="VERBALE", rows=VB, focus=0, tag="04 · VIOLAZIONE", done=[], warn=[], doc_at=0.0),
   dict(k="doc", at="الحاجة الثانية: تاريخ", until="ونحسبو مع يوسف", box=DOCB, title="VERBALE", rows=VB, focus=1, tag="03 · 90 GIORNI", done=[0], warn=[], doc_at=0.0),
   dict(k="steps", at="ونحسبو مع يوسف", until="هادا هو الغلط", box=WIDE, steps=[
     ["المخالفة", "2/9"], ["آخر أجل", "1/12"], ["وصلات", "10/12"]], gap=3.0, check_after=99),
   dict(k="warn", text="من بعد 90 يوم = حجة", at="هادا هو الغلط", until="الحاجة الثالثة: المبلغ"),
   dict(k="doc", at="الحاجة الثالثة: المبلغ", until="الحاجة الرابعة: الطعن", box=DOCB, title="VERBALE", rows=VB, focus=2, tag="02 · IMPORTO", done=[0, 1], warn=[2], doc_at=0.0),
   dict(k="doc", at="الحاجة الرابعة: الطعن", until="الطريق الأولى", box=DOCB, title="VERBALE", rows=VB, focus=3, tag="01 · RICORSO", done=[0, 1], warn=[2], doc_at=0.0),
   dict(k="cards", at="الطريق الأولى", until="حسبنا ليوسف", box=WIDE, cols=2, cards=[
     ["building-bank", "البريفيتورا", "60 GIORNI · 0 €"], ["scale", "قاضي السلم", "30 GIORNI · 43 €"]], gap=6.0),
   dict(k="vs", at="حسبنا ليوسف", until="ورد البال لحاجة مهمة", box=WIDE,
        right=dict(title="البريفيتورا", value="8/2/2027", sub="60 giorni", icon="building-bank", color="green"),
        left=dict(title="قاضي السلم", value="9/1/2027", sub="30 giorni", icon="scale", color="red"), gap=2.5),
   dict(k="big", text="× 2", sub="se il Prefetto respinge · almeno il doppio del minimo", at="ورد البال لحاجة مهمة", until="شنو هي الحجج"),
   dict(k="icons", at="شنو هي الحجج", until="والطلب ديال الطعن خاصو", box=ICO, cols=4, items=[
     ["calendar", "التاريخ", "gold"], ["car", "النمرة", "blue"], ["camera", "الصور", "green"], ["file-text", "الوراق", "red"]], gap=1.2),
   dict(k="hub", at="والطلب ديال الطعن خاصو", until="ويوسف يقدر يكتب", box=HUBB, center=["file-text", "الطلب"],
        items=[["user", "السمية", "blue"], ["receipt", "النمرة", "gold"], ["calendar", "التاريخ", "green"], ["mail", "الوصل", "red"]], gap=1.2),
   dict(k="people", at="ويوسف يقدر يكتب", until="وآخر حاجة", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="نكتب بوحدي؟", at=0.4), dict(who=1, text="إلى كبيرة، سول", at=3.5, bg="gold")]),
   dict(k="warn", text="القانون الجديد · باقي مشروع", at="وآخر حاجة"),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="البارح، نهار خمسطاش"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=True, at="البارح، نهار خمسطاش", until="القرار: السعر", box=BIGMAP),
   dict(k="big", text="2,25%", sub="tasso direttore Bank Al-Maghrib · invariato", at="القرار: السعر", until="شنو كيعني هادشي لينا"),
   dict(k="people", at="شنو كيعني هادشي لينا", until="ومن غير السعر", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="والكريدي؟", at=0.5), dict(who=1, text="ما تبدل والو", at=4.0, bg="green")]),
   dict(k="bars", at="الغلا فالمغرب هاد العام", until="وقارن مع إيطاليا", box=BAR, bars=[
     ["2026", 0.7, "0,7%", "green"], ["2027 قبل", 1.5, "1,5%", "blue"], ["2027 دابا", 2.0, "2%", "gold"]]),
   dict(k="vs", at="وقارن مع إيطاليا", until="والبنك قال حتى", box=WIDE,
        right=dict(title="إيطاليا", value="5,4%", sub="novembre 2026", icon="trending-up", color="red"),
        left=dict(title="المغرب", value="0,7%", sub="media 2026 (BAM)", icon="trending-down", color="green"), gap=2.5),
   dict(k="bars", at="والنمو ديال الاقتصاد", until="وكاين رقم آخر مهم", box=BAR, bars=[
     ["2026", 4.3, "4,3%", "green"], ["2027", 3.0, "3%", "gold"]]),
   dict(k="big", text="10,5%", sub="disoccupazione Marocco · 3° trimestre 2026", at="وكاين رقم آخر مهم", until="ودابا العطلة"),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="ودابا العطلة", until="أولا، إلى كان البيرميسو", box=BIGMAP),
   dict(k="hub", at="أولا، إلى كان البيرميسو", until="رابعا، شوف الباسبور", box=HUBB, center=["luggage", "السفر"],
        items=[["receipt", "الريسيفوطا", "gold"], ["plane", "مباشر", "blue"], ["cash", "10.000 €", "red"], ["car", "180 يوم", "green"]], gap=2.5),
   dict(k="icons", at="رابعا، شوف الباسبور", until="وإلى عندك موعد فالقنصلية", box=ICO, cols=3, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "الكارط ناسيونال", "green"], ["license", "البيرمي", "gold"]], gap=1.5),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], labels=True, at="وإلى عندك موعد فالقنصلية", box=BIGMAP),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول،"),
   dict(k="people", at="السؤال الأول،", until="السؤال الثاني،", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="ما دخلش ليا!", at=0.4), dict(who=1, text="واش بدلتي شي حاجة؟", at=5.0, bg="gold")]),
   dict(k="people", at="السؤال الثاني،", until="السؤال الثالث،", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="نعاود الطلب؟", at=0.4), dict(who=1, text="لا، غير الإيزي", at=4.0, bg="green")]),
   dict(k="people", at="السؤال الثالث،", until="السؤال الرابع،", box=FULL, people=["woman", "elder"],
        say=[dict(who=0, text="الواليد متقاعد", at=0.4), dict(who=1, text="3,2% من يناير", at=5.0, bg="green")]),
   dict(k="people", at="السؤال الرابع،", until="السؤال الخامس،", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="نخرج من ماي؟", at=0.4), dict(who=1, text="باقي اقتراح", at=4.5, bg="red")]),
   dict(k="people", at="السؤال الخامس،", until="السؤال السادس،", box=FULL, people=["girl", "clerk"],
        say=[dict(who=0, text="ما شريت والو", at=0.4), dict(who=1, text="اليوم آخر نهار", at=4.0, bg="red")]),
   dict(k="people", at="السؤال السادس،", until="السؤال السابع،", box=FULL, people=["man", "worker"],
        say=[dict(who=0, text="خلصت الخطية", at=0.4), dict(who=1, text="ما بقاش الطعن", at=4.0, bg="red")]),
   dict(k="map", **MED, route=["Padova", "Casablanca", "plane"], at="السؤال السابع،", until="السؤال الثامن،", box=BIGMAP),
   dict(k="people", at="السؤال الثامن،", until="السؤال التاسع،", box=FULL, people=["elder", "man"],
        say=[dict(who=0, text="الكريدي غادي يرخاص؟", at=0.4), dict(who=1, text="قارن البنوك", at=4.5, bg="gold")]),
   dict(k="people", at="السؤال التاسع،", until="السؤال العاشر،", box=FULL, people=["woman", "child"],
        say=[dict(who=0, text="إمتى البونس؟", at=0.4), dict(who=1, text="دجنبر ولا يناير", at=3.5, bg="green")]),
   dict(k="people", at="السؤال العاشر،", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="نطلب الكارطا؟", at=0.4), dict(who=1, text="ما كتطلبهاش", at=4.0, bg="gold")]),
 ]),
 dict(audio="H2.wav", text=T2["H2"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="head", text="أسئلة أخرى", at=0.2, until="السؤال الحادي عشر", sub="سؤال وجواب"),
   dict(k="people", at="السؤال الحادي عشر", until="السؤال الثاني عشر", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="طلب جديد فدجنبر", at=0.4), dict(who=1, text="آخر يناير", at=5.5, bg="green")]),
   dict(k="calendar", at="السؤال الثاني عشر", until="السؤال الثالث عشر", box=WIDE, day=1, month=1, sub="nuova DSU · ISEE 2027"),
   dict(k="people", at="السؤال الثالث عشر", until="السؤال الرابع عشر", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="38 عام ديال الخدمة", at=0.4), dict(who=1, text="باقي اقتراح", at=6.0, bg="red")]),
   dict(k="vs", at="السؤال الرابع عشر", until="السؤال الخامس عشر", box=WIDE,
        right=dict(title="الأجل", value="90", sub="giorni per la notifica", icon="calendar", color="green"),
        left=dict(title="وصلات", value="100", sub="giorni dopo · ricorso", icon="alert-triangle", color="red"), gap=2.5),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="السؤال الخامس عشر", until="السؤال السادس عشر", box=BIGMAP),
   dict(k="icons", at="السؤال السادس عشر", until="السؤال السابع عشر", box=ICO, cols=2, items=[
     ["shopping-cart", "الماكلة", "green"], ["gas-station", "البنزين", "red"]], gap=1.0),
   dict(k="people", at="السؤال السابع عشر", box=FULL, people=["woman", "child"],
        say=[dict(who=0, text="ولد واحد؟", at=0.4), dict(who=1, text="خاص جوج على الأقل", at=4.5, bg="gold")]),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الخلاصة والتواريخ", src=S_HOME if False else "مغاربة إيطاليا · خبار مفيدة بالدارجة", items=[
   dict(k="chapter", num="09", title="الخلاصة والتواريخ", at=0.2, until="الخبر الأول: الأسينيو"),
   dict(k="rows", at="الخبر الأول: الأسينيو", until="ودابا التواريخ", rows=[
     ("الأسينيو أونيكو", "16-17/12", "الخبر الأول: الأسينيو"),
     ("الغلا", "5,4%", "الخبر الثاني: الغلا"),
     ("كوطا 64", "proposta", "الخبر الثالث: كوطا"),
     ("الآجال", "16-31/12", "الخبر الرابع: اليوم"),
     ("الخطية", "60 / 30", "المثال العملي: الخطية"),
     ("بنك المغرب", "2,25%", "ومن المغرب: بنك المغرب"),
   ]),
   dict(k="calendar", at="ودابا التواريخ", until="غدا، سبعطاش", box=WIDE, day=16, month=12, sub="Carta · IMU · assegno unico"),
   dict(k="steps", at="غدا، سبعطاش", until="تلاتة ديال النصائح", box=WIDE, steps=[
     ["17/12", "1"], ["23/12", "2"], ["31/12", "3"], ["10/1", "4"], ["28/2", "5"]], gap=2.0, check_after=99),
   dict(k="hub", at="تلاتة ديال النصائح", until="سيفي هاد الفيديو", box=HUBB, center=["clipboard-check", "النصائح"],
        items=[["file-text", "وراق الإيزي", "gold"], ["scale", "القانون المنشور", "blue"], ["calendar", "تاريخ التبليغ", "green"], ["luggage", "وراق السفر", "red"]], gap=3.0),
   dict(k="people", at="سيفي هاد الفيديو", until="ابوني فالقناة، كل", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="سيفيتو", at=1.0), dict(who=1, text="صيفطو لختي", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، كل", until="ونتا، واش دخل", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="map", **MED, route=["Roma", "Casablanca", "plane"], at="ونتا، واش دخل", box=BIGMAP),
 ]),
]

THUMB = dict(
  title=[("الأسينيو أونيكو", (236, 196, 96)), "اليوم وغدا · وشحال غادي يزيد", "فـ2027"],
  num="210 €", numsub="لكل ولد فالشهر · تقدير 2027",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
