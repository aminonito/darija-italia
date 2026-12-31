import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-31.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-31-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-31-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_LEG = "GU n. 302 del 30/12/2026 S.O. 48 · Agimeg 30/12 · Dottrina Lavoro 30/12 · Centro Fiscale 31/12 · calcoli nostri"
S_FAM = "L. 242/2026 via Centro Fiscale 31/12 · ilPoliticoWeb 28/12 · registro 29-30/12 · calcoli nostri"
S_TAB = "FiscoeTasse 30/12 · QuiFinanza 29/12 · Ohga 30/12 · ARERA via Sky TG24 30/12 e ADI 31/12 · Sky TG24 18/12"
S_AUT = "Quattroruote 30/12 · Sbircia la Notizia 30/12 · Tom's Hardware · Motorionline · inSella 21/12 · Certifico"
S_CAR = "Governo.it CdM n. 203 · Scuolainforma 28/12 · PMI.it 23/12 · AscuolaOggi · Milano Finanza 17/12 · OK!Valdisieve"
S_CIE = "PMI.it 23/12/2026 · AscuolaOggi 21/12 · Comune di Como · Arletti Partners · LentePubblica · esempi nostri"
S_MAR = "LF 60-26, BO 7568 bis via Telquel, AAFIR, Verion, Nexora, ReaConsult · NARSA · Office des Changes via Hespress, Le360"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
CIEDOC = ["PASSAPORTO", "PERMESSO DI SOGGIORNO / RICEVUTA", "CODICE FISCALE", "FOTOTESSERA"]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · الميزانية ولات قانون", src=S_LEG, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="الخميس 31 دجنبر 2026"),
   P(0.6, ["man", "hijab", "elder"], [(0, "شنو كيتبدل من غدا؟"), (1, "شوف النشرة", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["scale", "الميزانية", "1/1"], ["users", "العائلات", "INPS"], ["bolt", "الكارو والضو", "-7,6%"],
     ["road", "الأوطوروت", "2,1%"], ["id", "الكارطا", "CIE"], ["world", "من المغرب", "MA"]], gap=1.3),
   dict(k="map", view="italy", pins=["Torino", "Brescia", "Napoli"], at="ومن بعد، فالفصل السادس", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Tanger", "plane"], at="وفالفصل السابع أخبار", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["file-text", "المصادر فالوصف", "green"], ["users", "الكومونتير", "blue"], ["shield-check", "أخبار مفيدة", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الميزانية ولات قانون", at="الخبر الأول: الميزانية"),
   dict(k="steps", at="مجلس الشيوخ صوت عليها", box=WIDE, steps=[["مجلس الشيوخ", "29/12"], ["الجريدة الرسمية", "GU 302"], ["القانون", "L. 242/2026"], ["حيز التنفيذ", "1/1/2027"]], gap=1.4, check_after=3),
   dict(k="map", view="italy", pins=["Roma"], at="القانون عندو الرقم", box=BIGMAP),
   dict(k="big", at="الشريحة ديال تلاتة وتلاتين", text="55.000 €", sub="IRPEF 33% · solo 2027"),
   P("البونس ديال الماماوات اللي", ["hijab", "child"], [(0, "مية أورو فالشهر؟"), (1, "بالطلب للإينبس", "gold")]),
   dict(k="calendar", at="والمتقاعدين اللي كملو", box=WIDE, day=31, month=5, sub="300 € · over 75 · domanda INPS"),
   dict(k="vs", at="والطوموبيل: الضريبة ديال البولو", box=WIDE,
        right=dict(title="تحت 80", value="0 €", sub="kW · bollo · 1 auto", icon="car", color="green"),
        left=dict(title="فوق 80", value="bollo", sub="kW · come prima", icon="car", color="red"), gap=1.4),
   dict(k="bars", at="والبانسيونات: من يناير", box=BAR, bars=[["2026", 900, "900 €"], ["2027", 928.8, "928,80 €"]]),
   dict(k="steps", at="والخلاص ديال يناير", box=WIDE, steps=[["البوسطا", "4/1"], ["البنكا", "5/1"]], gap=1.4, check_after=99),
   dict(k="warn", text="استنى التعليمات الرسمية", at="ولكن ردو البال: القانون موجود"),
   P("ما تصدقش اللي كيقول ليك", ["woman", "clerk"], [(0, "سير طلب دابا!", "red"), (1, "استنى الرسمي", "green")]),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · العائلات والخدامة", src=S_FAM, items=seq([
   dict(k="chapter", num="02", title="العائلات والخدامة", at=0.3),
   P("أول حاجة: الكونجي ديال الوالدين", ["woman", "man", "child"], [(0, "شحال من شهر بـ80%؟"), (1, "على حساب الولد", "gold")]),
   dict(k="bars", at="الجزء اللي كيتخلص بتمانين فالمية ولا أطول", box=BAR, bars=[["الولد الأول", 4, "4"], ["الولد التاني", 5, "5"], ["التالت وأكثر", 6, "6"]]),
   dict(k="map", view="north", pins=["Brescia"], at="مثال من عندنا: نادية، خدامة", box=BIGMAP),
   dict(k="vs", at="تمانين فالمية هي", box=WIDE,
        right=dict(title="الصالير", value="1.400 €", sub="al mese", icon="wallet", color="blue"),
        left=dict(title="الكونجي", value="1.120 €", sub="congedo 80%", icon="coin-euro", color="green"), gap=1.4),
   dict(k="hub", at="وزيد البونس ديال الماماوات", box=HUBB, center=["heart", "البونس"],
        items=[["users", "جوج ولاد", "blue"], ["calendar", "حتى 10 سنين", "gold"], ["wallet", "40.000 €", "green"], ["x", "الخدامات فالديور", "red"]], gap=0.9),
   dict(k="bars", at="فعام كامل كتشد", box=BAR, bars=[["2026", 720, "720 €"], ["2027", 1200, "1.200 €"]]),
   dict(k="calendar", at="تاني حاجة: الصالير", box=WIDE, day=1, month=7, sub="stipendio su conto intestato"),
   P("يعني كونط مشترك", ["man", "woman"], [(0, "الكونط باسمنا بجوج"), (1, "خاص باسمك نتا", "red")]),
   dict(k="icons", at="فالبنكا ولا فالبوسطا", box=ICO, cols=3, items=[["building-bank", "البنكا", "blue"], ["mailbox", "البوسطا", "gold"], ["x", "الكولف والبادانط", "red"]], gap=0.9),
   dict(k="cards", at="تالت حاجة: الولاد", box=WIDE, cols=3, cards=[
     ["heart", "تزاد من 1/1", "2027"], ["pig-money", "100 € فالعام", "INPS"], ["calendar", "حتى 18 عام", "18"]], gap=1.2),
   dict(k="big", at="تمنطاش عام ضرب مية", text="1.800 €", sub="18 × 100 € · senza interessi"),
   P("رابع حاجة للشباب", ["student", "worker"], [(0, "أول كونطرا ديالي"), (1, "الضريبة على جزء", "green")]),
   dict(k="steps", at="وخامس حاجة للي قريب", box=WIDE, steps=[["64 عام", "età"], ["39 / 38 عام", "contributi"], ["الشروط", "31/12/2026"], ["الطلب", "30/4"]], gap=1.4, check_after=99),
   dict(k="warn", text="سول الباترونا قبل أي قرار", at="نصيحة: إلى كنتي"),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · الكارو والضو", src=S_TAB, items=seq([
   dict(k="chapter", num="03", title="الكارو والضو", at=0.3),
   dict(k="bars", at="الجزء التابت ديالها كان", box=BAR, bars=[["2026", 32, "32 €"], ["1/1/2027", 35.5, "35,50 €"], ["1/7/2027", 38.5, "38,50 €"]]),
   dict(k="steps", at="يعني جوج زيادات", box=WIDE, steps=[["الزيادة الأولى", "1/1"], ["الزيادة التانية", "1/7"]], gap=1.4, check_after=99),
   dict(k="big", at="شحال هادشي فالباكية؟", text="7 cent", sub="3,50 € ÷ 50 pacchetti"),
   P("ولكن الثمن اللي كتشوف", ["man", "clerk"], [(0, "غدا كيغلا؟"), (1, "ملي تقبل الوكالة", "gold")]),
   dict(k="warn", text="ما كاينش ثمن رسمي لكل ماركة", at="التقديرات كتقول"),
   dict(k="vs", at="مثال من عندنا: اللي كيكمي", box=WIDE,
        right=dict(title="فالشهر", value="3 €", sub="+10 cent/giorno", icon="calendar", color="gold"),
        left=dict(title="فالعام", value="36 €", sub="stima nostra", icon="wallet", color="red"), gap=1.4),
   dict(k="map", view="italy", pins=["Roma"], at="دابا الضو. الهيئة", box=BIGMAP),
   dict(k="big", at="الثمن فالتلت شهور الأولى", text="-7,6%", sub="luce vulnerabili · gen-mar 2027"),
   dict(k="hub", at="شكون هما الهشين؟", box=HUBB, center=["bolt", "الهشين"],
        items=[["user", "فوق 75 عام", "blue"], ["receipt", "البونس", "green"], ["heart", "الإعاقة", "gold"], ["shield-check", "الخدمة المحمية", "red"]], gap=0.9),
   dict(k="bars", at="على عام كامل، من أبريل", box=BAR, bars=[["قبل", 590.73, "590 €"], ["دابا", 731.42, "731 €"]]),
   dict(k="vs", at="والبونس الاجتماعي ديال الضو", box=WIDE,
        right=dict(title="ISEE", value="9.796 €", sub="bonus automatico", icon="receipt", color="green"),
        left=dict(title="عائلة كبيرة", value="20.000 €", sub="famiglie numerose", icon="users", color="blue"), gap=1.4),
   dict(k="bars", at="والغاز؟ للزبناء الهشين", box=BAR, bars=[["شتنبر", 12.7, "12,7%"], ["أكتوبر", 9.1, "9,1%"], ["نونبر", 1.2, "1,2%"]]),
   P("وإلى كنتي فالسوق الحر", ["hijab", "office"], [(0, "تابت ولا متغير؟"), (1, "قارن قبل", "green")]),
   dict(k="icons", at="نصيحة: شوف الفاتورة", box=ICO, cols=3, items=[["file-text", "الفاتورة", "blue"], ["scale", "قارن", "green"], ["phone", "ما توقعش فالتيليفون", "red"]], gap=0.9),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · الأوطوروت والخطيات", src=S_AUT, items=seq([
   dict(k="chapter", num="04", title="الأوطوروت والخطيات", at=0.3),
   dict(k="map", view="italy", pins=["Milano", "Bologna", "Napoli"], at="كل عام ففاتح يناير", box=BIGMAP),
   dict(k="big", at="طلبات زيادة ديال", text="2,1%", sub="richiesta ASPI · non decisa"),
   dict(k="steps", at="ولكن هادشي غير طلب", box=WIDE, steps=[["الطلب", "ASPI"], ["المرسوم", "MIT-MEF"], ["الثمن الجديد", "?"]], gap=1.4, check_after=99),
   P("يعني اللي ما تقررش", ["worker", "man"], [(0, "البياج تزاد؟"), (1, "غير طلب حتى دابا", "gold")]),
   dict(k="bars", at="مثال بالحساب: إلى كنتي", box=BAR, bars=[["المشية", 0.21, "0,21 €"], ["الشهر", 4.2, "4,20 €"], ["العام", 50.4, "≈ 50 €"]]),
   dict(k="map", view="north", pins=["Venezia", "Trieste"], at="الشركة ديال الأوطوروت فالشمال", box=BIGMAP),
   dict(k="chapter", num="04", title="الخطيات", at="دابا الخطيات ديال قانون السير"),
   dict(k="vs", at="المرسوم ديال التمديدات", box=WIDE,
        right=dict(title="2027", value="=", sub="multe non aggiornate", icon="check", color="green"),
        left=dict(title="2028", value="+", sub="aggiornamento", icon="trending-up", color="gold"), gap=1.4),
   dict(k="warn", text="المرسوم باقي ما تنشرش", at="ولكن هاد المرسوم، حتى"),
   P("ولكن هادشي ما كيعنيش", ["clerk", "man"], [(0, "خلص فالوقت", "red"), (1, "واخا", "green")]),
   dict(k="icons", at="ومن غدا، اللي سافر", box=ICO, cols=3, items=[["road", "الخدمة فالطريق", "gold"], ["clock", "التعطال", "red"], ["cash", "جزء من البياج", "green"]], gap=0.9),
   dict(k="map", **MED, pins=["Casablanca"], at="وخلي البال على البيرمي المغربي", box=BIGMAP),
   dict(k="vs", at="وإلى كانت الريزيدينسا ديالك أقل", box=WIDE,
        right=dict(title="أقل من 6 سنين", value="ok", sub="conversione senza esame", icon="license", color="green"),
        left=dict(title="عام واحد", value="1", sub="poi multa e ritiro", icon="alert-triangle", color="red"), gap=1.4),
   dict(k="map", **MED, route=["Genova", "Tanger", "ship"], at="وجوج كلمات للي كيسافر", box=BIGMAP),
   dict(k="icons", at="خليك معاك الكارط كريز", box=ICO, cols=4, items=[["file-text", "الكارط كريز", "blue"], ["license", "البيرمي", "gold"], ["shield-check", "الكارطا الخضرا", "green"], ["calendar", "180 يوم", "red"]], gap=0.8),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · الكارطا ديال الكاغط والإيزي", src=S_CAR, items=seq([
   dict(k="chapter", num="05", title="الكارطا ديال الكاغط", at=0.3),
   dict(k="calendar", at="بالقانون اللي كاين اليوم", box=WIDE, day=31, month=1, sub="carta cartacea · oggi per legge"),
   dict(k="icons", at="غير لبعض الحوايج", box=ICO, cols=4, items=[["building-bank", "الإدارة", "blue"], ["stethoscope", "الصحة", "green"], ["mailbox", "البوسطا", "gold"], ["wallet", "البنكا", "red"]], gap=0.7),
   dict(k="steps", at="ومجلس الوزراء، نهار", box=WIDE, steps=[["مجلس الوزراء", "22/12"], ["الجريدة الرسمية", "?"], ["31/12/2027", "proroga"]], gap=1.4, check_after=99),
   dict(k="warn", text="التمديد ما كيبداش حتى يتنشر", at="ولكن، وهادي مهمة"),
   P("جوج حوايج ما كيتبدلوش", ["hijab", "elder"], [(0, "نسافر بيها للمغرب؟"), (1, "لا: الباسبور", "red")]),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="وحنا المغاربة، أصلا", box=BIGMAP),
   dict(k="icons", at="التانية: بالكارطا ديال الكاغط", box=ICO, cols=3, items=[["file-text", "كونطرا جديدة", "red"], ["key", "هوية رقمية", "red"], ["id", "الإلكترونية", "green"]], gap=0.9),
   dict(k="big", at="وخبر زوين للكبار", text="70+", sub="CIE validità illimitata"),
   dict(k="calendar", at="دابا الإيزي، حيت", box=WIDE, day=31, month=12, sub="ISEE 2026 · scade oggi"),
   dict(k="hub", at="من غدا، فاتح يناير، تقدر", box=HUBB, center=["file-certificate", "الديسو"],
        items=[["world", "الإينبس أونلاين", "blue"], ["users", "الكاف", "green"], ["briefcase", "الباترونا", "gold"], ["home", "الدار فالمغرب", "red"]], gap=0.9),
   dict(k="vs", at="وإلى سالات الكارطا ديالك", box=WIDE,
        right=dict(title="الباسبور", value="ok", sub="documento in Italia", icon="e-passport", color="green"),
        left=dict(title="مع البيرميسو", value="ok", sub="permesso", icon="id", color="blue"), gap=1.4),
   dict(k="steps", at="وعلاش هادشي مستعجل؟", box=WIDE, steps=[["يناير · فبراير", "ISEE 2026"], ["مارس بلا إيزي", "minimo"], ["الديسو قبل 30/6", "arretrati"]], gap=1.4, check_after=99),
   dict(k="bars", at="مثال من عندنا: جوج ولاد", box=BAR, bars=[["الحد الأقصى", 203.8, "203,80 €"], ["الحد الأدنى", 58.3, "58,30 €"]]),
   dict(k="big", at="يعني تقريبا ميتين وواحد وتسعين", text="291 €", sub="al mese · 2 figli"),
   P("الأرقام الجداد ديال العام", ["woman", "clerk"], [(0, "شفت أرقام فالفيسبوك"), (1, "غير تقديرات", "gold")]),
   dict(k="icons", at="نصيحة: جمع الوراق من دابا", box=ICO, cols=4, items=[["id", "الكود فيسكال", "blue"], ["home", "الكرا", "gold"], ["building-bank", "البنكا", "green"], ["world", "المغرب", "red"]], gap=0.8),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · الكارطا الإلكترونية خطوة بخطوة", src=S_CIE, items=seq([
   dict(k="chapter", num="06", title="الكارطا الإلكترونية خطوة بخطوة", at=0.3),
   P("اللولة: شكون يقدر يطلبها؟", ["man", "hijab", "clerk"], [(0, "حتى الأجنبي؟"), (2, "إيه، بالريزيدينسا", "green")]),
   dict(k="warn", text="ما كتصلحش للسفر للأجنبي", at="ولكن ردو البال: للأجنبي"),
   dict(k="steps", at="التانية: الرونديفو", box=WIDE, steps=[["الأجندة", "Agenda CIE"], ["التصويرة", "online"], ["الكوموني", "appuntamento"]], gap=1.4, check_after=99),
   dict(k="map", view="italy", pins=["Milano", "Firenze"], at="وبعض المدن الكبار", box=BIGMAP),
   dict(k="doc", at="التالتة: الوراق", box=DOCB, title="CIE · DOCUMENTI", rows=CIEDOC, focus=0, tag="01"),
   dict(k="doc", at="البيرميسو صالح ولا الريسيفوطا", box=DOCB, title="CIE · DOCUMENTI", rows=CIEDOC, focus=1, tag="02", done=[0]),
   dict(k="doc", at="الكود فيسكال ولا التيسيرا", box=DOCB, title="CIE · DOCUMENTI", rows=CIEDOC, focus=2, tag="03", done=[0, 1]),
   dict(k="doc", at="وتصويرة بحال ديال الباسبور", box=DOCB, title="CIE · DOCUMENTI", rows=CIEDOC, focus=3, tag="04", done=[0, 1, 2]),
   dict(k="icons", at="الرابعة: فالكوموني", box=ICO, cols=3, items=[["fingerprint", "البصمات", "blue"], ["heart", "التبرع", "red"], ["check", "بلا ضغط", "green"]], gap=0.9),
   dict(k="big", at="الخامسة: الثمن", text="≈ 22 €", sub="varia da Comune a Comune"),
   dict(k="big", at="السادسة: الكارطا كتوصلك", text="6", sub="giorni lavorativi circa"),
   dict(k="icons", at="ونصيحة صغيرة: قبل ما تمشي", box=ICO, cols=3, items=[["clock", "الساعة", "blue"], ["map-pin", "العنوان", "gold"], ["x", "لغي إلى ما مشيتيش", "red"]], gap=0.9),
   dict(k="map", view="north", pins=["Torino"], at="خديجة، ساكنة فطورينو", box=BIGMAP),
   P("خديجة باغية تفتح", ["hijab", "clerk"], [(0, "كونط جديد فمارس"), (1, "جيبي الإلكترونية", "gold")]),
   dict(k="steps", at="الحل: تدخل للأجندة", box=WIDE, steps=[["رونديفو", "gennaio"], ["≈ 22 €", "Comune"], ["6 أيام", "CIE"]], gap=1.3, check_after=99),
   P("الحاج عبد الله، تلاتة وسبعين", ["elder", "man"], [(0, "73 عام: ما كتساليش"), (1, "وللسفر الباسبور", "red")]),
   dict(k="map", view="south", pins=["Napoli"], at="سعيد، ساكن فنابولي", box=BIGMAP),
   dict(k="hub", at="وملي توصلك الكارطا", box=HUBB, center=["key", "الكود السري"],
        items=[["building-bank", "جزء فالكوموني", "blue"], ["mail", "جزء مع الكارطا", "gold"], ["camera", "صور الوراق", "green"], ["shield-check", "حفظهم مزيان", "red"]], gap=0.9),
   dict(k="steps", at="الأخطاء اللي خاصك تتفاداها", box=WIDE, steps=[["آخر يوم", "no"], ["تخلص للفيسبوك", "no"], ["للسفر", "no"], ["بلا البيرميسو", "no"]], gap=1.4, check_after=99, bad=True),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب", at=0.3),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], at="الخبر الأول: قانون المالية", box=BIGMAP),
   dict(k="steps", at="القانون رقم ستين", box=WIDE, steps=[["القانون", "60-26"], ["الجريدة الرسمية", "11/12"], ["حيز التنفيذ", "1/1/2027"]], gap=1.4, check_after=2),
   dict(k="warn", text="ما كاين حتى إجراء خاص بالمغاربة ديال الخارج", at="نقولوها من الأول"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], at="اللولة: الكرا.", box=BIGMAP),
   dict(k="bars", at="هاد الاقتطاع ما كيتطبقش", box=BAR, bars=[["2026", 40000, "40.000 DH"], ["2027", 60000, "60.000 DH"]]),
   dict(k="vs", at="مثال من عندنا: عندك دار فطنجة", box=WIDE,
        right=dict(title="الكرا فالعام", value="48.000 DH", sub="4.000 DH × 12", icon="home", color="blue"),
        left=dict(title="الاقتطاع", value="0", sub="sotto 60.000 DH", icon="check", color="green"), gap=1.4),
   P("ولكن ردو البال: هادشي ماشي", ["man", "office"], [(0, "ما بقيتش نصرح؟"), (1, "لا، التصريح واجب", "red")]),
   dict(k="bars", at="التانية: البيع ديال العقار", box=BAR, bars=[["قبل", 140000, "140.000 DH"], ["دابا", 200000, "200.000 DH"]]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Beni Mellal"], at="شي واحد باع بقعة", box=BIGMAP),
   dict(k="big", at="التالتة: الضريبة على الدخل", text="60.000 DH", sub="IR esente · reddito netto annuo"),
   P("هادشي كيهم اللي كيخدم فالمغرب", ["elder", "farmer"], [(0, "الواليدين والخوت"), (1, "ماشي الخدمة فإيطاليا", "gold")]),
   dict(k="vs", at="بحال المقاول الذاتي", box=WIDE,
        right=dict(title="العتبة", value="100.000 DH", sub="prima 80.000", icon="briefcase", color="blue"),
        left=dict(title="الاقتطاع", value="20%", sub="prima 30%", icon="percentage", color="green"), gap=1.4),
   dict(k="calendar", at="الخبر التاني: الماتريكولات", box=WIDE, day=31, month=12, sub="targhe uso internazionale"),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="والطوموبيل بالماتريكولا الإيطالية", box=BIGMAP),
   dict(k="big", at="الخبر التالت: التحويلات", text="116,8", sub="miliardi DH · fine ottobre · +13%"),
   dict(k="big", at="وخبر للواليدين اللي فالمغرب", text="1.700 DH", sub="pensione minima · 1/1/2027"),
   dict(k="icons", at="ونصيحة للعطلة", box=ICO, cols=3, items=[["plane", "طيارة مباشرة", "green"], ["receipt", "الريسيفوطا", "blue"], ["e-passport", "الباسبور", "gold"]], gap=0.9),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.3),
   P("السؤال الأول، من فاطمة", ["hijab", "clerk"], [(0, "نسافر بالكارطا ديال الكاغط؟"), (1, "لا: الباسبور والبيرميسو", "red")]),
   dict(k="map", view="north", pins=["Bologna"], at="من تلاتة غشت اللي فات", box=BIGMAP),
   P("السؤال التاني، من يوسف", ["man", "office"], [(0, "مية أورو بوحدهم؟"), (1, "لا، بالطلب", "gold")]),
   dict(k="calendar", at="كان الطلب ديالو حتى اليوم", box=WIDE, day=31, month=1, sub="bonus mamme 2026 · requisiti a dicembre"),
   P("السؤال التالت، من الحاجة زهرة", ["elder", "clerk"], [(0, "عندي 76 عام"), (1, "إيه، عندك الحق", "green")]),
   dict(k="calendar", at="الطلب حتى واحد وتلاتين ماي، والفلوس", box=WIDE, day=31, month=5, sub="domanda INPS · 300 €"),
   P("السؤال الرابع، من كريم", ["man", "woman"], [(0, "كونط مشترك"), (1, "حل كونط باسمك", "gold")]),
   P("السؤال الخامس، من سميرة", ["girl", "clerk"], [(0, "الإيزي صالح حتى ماي؟"), (1, "لا، كيموت اليوم", "red")]),
   P("السؤال السادس، من حميد", ["man", "office"], [(0, "كنكري لعائلة"), (1, "التصريح واجب", "gold")]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Fes"], at="الاقتطاع من المنبع كيهم", box=BIGMAP),
   P("السؤال السابع، من رشيد", ["worker", "clerk"], [(0, "110 kW"), (1, "كتخلص البولو", "red")]),
   P("السؤال التامن، من نادية", ["woman", "man"], [(0, "الكارو غدا؟"), (1, "ماشي بالضرورة", "gold")]),
   P("السؤال التاسع، من مصطفى", ["elder", "office"], [(0, "دار فالناظور"), (1, "صرح بيها", "red")]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Nador"], at="الجواب: إيه، الدار ولا الجزء", box=BIGMAP),
   P("السؤال العاشر، من خديجة", ["hijab", "worker"], [(0, "البياج تزاد؟"), (1, "غير طلب", "gold")]),
   dict(k="cta", at="إلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والمواعيد", src=S_QA, items=seq([
   dict(k="head", text="الملخص", at=0.2),
   dict(k="rows", at="الخلاصة ديال هاد النشرة", rows=[
     ("الميزانية", "L. 242/2026", "الخلاصة ديال هاد النشرة"),
     ("الكونجي", "80%", "الكونجي ديال الوالدين بتمانين"),
     ("الصالير", "1/7", "والصالير من يوليوز"),
   ]),
   dict(k="rows", at="الكارو كيغلا فجوج", rows=[
     ("الكارو", "1/1 · 1/7", "الكارو كيغلا فجوج"),
     ("الضو", "-7,6%", "الضو للزبناء الهشين"),
     ("البياج", "2,1% ?", "البياج ديال الأوطوروت"),
   ]),
   dict(k="rows", at="الكارطا ديال الكاغط: الأجل", rows=[
     ("الكارطا", "31/1", "الكارطا ديال الكاغط: الأجل"),
     ("المغرب", "60.000 DH", "والمغرب: قانون المالية"),
   ]),
   dict(k="steps", at="دابا المواعيد اللي خاصك", box=WIDE, steps=[["الإيزي · الماتريكولات", "31/12"], ["القانون", "1/1"], ["البانسيون", "4-5/1"], ["الكليك داي", "12/1"]], gap=1.6, check_after=99),
   dict(k="map", **MED, pins=["Casablanca"], at="والماتريكولات الدولية القديمة", box=BIGMAP),
   dict(k="steps", at="واحد وتلاتين يناير: آخر أجل", box=WIDE, steps=[["الكارطا", "31/1"], ["الديسو", "28/2"], ["الكوطا 64", "30/4"], ["300 €", "31/5"]], gap=1.6, check_after=99),
   dict(k="calendar", at="فاتح يوليوز: الزيادة", box=WIDE, day=1, month=7, sub="tabacchi · stipendio su conto"),
   dict(k="hub", at="وشي حوايج اللي كيجيو فيناير", box=HUBB, center=["calendar", "يناير"],
        items=[["users", "الأسينيو", "blue"], ["heart", "البونس", "red"], ["pig-money", "الولاد الجداد", "green"], ["file-text", "المراسيم", "gold"]], gap=1.0),
   dict(k="calendar", at="وتلاتين يونيو: آخر أجل", box=WIDE, day=30, month=6, sub="DSU · arretrati assegno unico"),
   dict(k="cta", at="إلى عجبتك هاد النشرة", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   P("وإلى كانت عندك شي حالة", ["man", "hijab"], [(0, "عندي سؤال"), (1, "كتب فالكومونتير", "green")]),
   dict(k="text", at="وبمناسبة العام الجديد", text="عام سعيد 2027 · مغاربة إيطاليا"),
 ])),
]

THUMB = dict(
  title=[("من غدا فاتح يناير", (236, 196, 96)), "الإيزي كيموت اليوم", "الكارو، الضو، الكارطا ديال الكاغط"],
  num="291 €", numsub="حتى هادا ناقص من الأسينيو بلا إيزي",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
