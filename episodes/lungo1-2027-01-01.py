import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2027-01-01.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2027-01-01-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2027-01-01-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_MAM = "L. 242/2026 (GU 302) · LeggeInChiaro 31/12 · Altroconsumo 24/12 · Pillitteri 31/12 · Younipa 30/12"
S_MIL = "DL 244/2026, GU n. 303 del 31/12/2026 · Diario del Web · Money.it 1/1 · ilPoliticoWeb 31/12 · Fisco7"
S_AUT = "MIT-MEF via Sky TG24 1/1 · ANSA 1/1 · DIRE 31/12 · BusinessOnline 31/12 · HDmotori 1/1 · MIMIT · calcoli nostri"
S_PEN = "Pillitteri 31/12 · Younipa 30/12 · QuiFinanza 29/12 · INPS msg 4115/2026 · calcoli nostri"
S_CAS = "DM MEF 14/12/2026 (GU 291) · Edotto · InformazioneFiscale · Condominioweb · Money.it · BusinessOnline"
S_CAL = "L. 242/2026 via LeggeInChiaro 31/12 e Altroconsumo 24/12 · esempi e calcoli nostri"
S_MAR = "Le360 · Le Matin · SNRT · Belpresse (ASD 600 DH) · Telquel 23/12 · Bladi 9/12 · Le Brief 10/12 · registro 31/12"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
RAIDOC = ["QUADRO A · NON DETENZIONE", "ENTRO 31 GENNAIO", "1 FEB - 30 GIUGNO", "RINNOVO OGNI ANNO"]


def P(at, people, says, until=None):
    say = []
    for i, s in enumerate(says):
        d = dict(who=s[0], text=s[1], at=0.4 if i == 0 else 3.0)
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
 dict(audio="A.wav", text=T["A"], chapter="01 · البونس ديال الماماوات", src=S_MAM, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="الجمعة 1 يناير 2027"),
   P("عام سعيد لكم كاملين", ["man", "hijab", "elder"], [(0, "شنو تبدل اليوم؟"), (1, "شوف النشرة", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["heart", "الماماوات", "100 €"], ["id", "التمديدات", "DL 244"], ["road", "البياج", "+2,1%"],
     ["users", "البانسيون", "4/1"], ["home", "الكوسيون", "3,40%"], ["world", "من المغرب", "600 DH"]], gap=1.4),
   dict(k="map", view="italy", pins=["Bergamo", "Bologna", "Torino", "Genova"], at="ومن بعد، فالفصل السادس", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="وفالفصل السابع أخبار", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["file-text", "المصادر فالوصف", "green"], ["users", "الكومونتير", "blue"], ["shield-check", "أخبار مفيدة", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="البونس ديال الماماوات", at="الخبر الأول: البونس"),
   dict(k="steps", at="القانون ديال الميزانية، رقم", box=WIDE, steps=[["القانون", "L. 242/2026"], ["الجريدة الرسمية", "GU 302"], ["حيز التنفيذ", "1/1/2027"]], gap=1.4, check_after=3),
   dict(k="big", at="مية أورو فالشهر، يعني", text="100 €", sub="al mese · bonus mamme 2027"),
   dict(k="bars", at="العام اللي فات كان ستين", box=BAR, bars=[["2026", 720, "720 €"], ["2027", 1200, "1.200 €"]]),
   dict(k="hub", at="شكون عندها الحق؟", box=HUBB, center=["heart", "الماما"],
        items=[["briefcase", "خدامة", "blue"], ["users", "جوج ولاد", "gold"], ["wallet", "40.000 €", "green"], ["x", "الكولف", "red"]], gap=1.0),
   dict(k="vs", at="إلى عندها جوج ولاد، البونس", box=WIDE,
        right=dict(title="جوج ولاد", value="10", sub="anni del più piccolo · 40.000 €", icon="users", color="blue"),
        left=dict(title="تلاتة ولا كثر", value="18", sub="anni · senza limite", icon="users", color="green"), gap=2.5),
   P("ولكن كاين استثناء مهم", ["woman", "clerk"], [(0, "خدامة فالديور؟"), (1, "ما عندهاش الحق", "red")]),
   dict(k="calendar", at="والخلاص؟ ماشي مرة", box=WIDE, day="3", month="شهور", sub="pagamento trimestrale · 300 €"),
   dict(k="icons", at="وشنو هو المدخول ديال الخدمة؟", box=ICO, cols=3, items=[["briefcase", "الخدمة ديالك", "green"], ["user", "ماشي الراجل", "red"], ["users", "ماشي العائلة", "red"]], gap=0.9),
   dict(k="map", view="north", pins=["Milano"], at="وهادشي كيهم بزاف", box=BIGMAP),
   dict(k="warn", text="التعليمات ديال الإينبس ما زال ما خرجوش", at="وشنو خاصك دير دابا؟"),
   P("يعني ما تصدقش اللي", ["man", "hijab"], [(0, "خلص ونطلبو ليك", "red"), (1, "استنى الرسمي", "green")]),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · المرسوم ديال التمديدات", src=S_MIL, items=seq([
   dict(k="chapter", num="02", title="المرسوم ديال التمديدات", at=0.3),
   dict(k="steps", at="الحكومة صادقات عليه", box=WIDE, steps=[["مجلس الوزراء", "22/12"], ["الجريدة الرسمية", "GU 303 · 31/12"], ["حيز التنفيذ", "1/1"], ["البرلمان", "60 giorni"]], gap=1.5, check_after=3),
   dict(k="map", view="italy", pins=["Roma"], at="غادي نشوفو تلاتة", box=BIGMAP),
   dict(k="cards", at="اللولة: الكارطا ديال الكاغط", box=WIDE, cols=3, cards=[["id", "الكارطا", "31/12/2027"], ["receipt", "الخطيات", "2027 ="], ["file-text", "الكونطرا", "causali"]], gap=0.9, focus=0, focus_at=3.0),
   dict(k="vs", at="القانون القديم كان كيقول", box=WIDE,
        right=dict(title="قبل", value="31/1/2027", sub="carta cartacea", icon="id", color="red"),
        left=dict(title="دابا", value="31/12/2027", sub="DL 244/2026", icon="id", color="green"), gap=2.5),
   dict(k="big", at="يعني عندك حداش", text="+11", sub="mesi · solo se non scaduta"),
   dict(k="icons", at="الحد الأول: الكارطا", box=ICO, cols=3, items=[["building-bank", "الإدارة", "blue"], ["stethoscope", "الصحة", "green"], ["scale", "الحقوق", "gold"]], gap=0.9),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="الحد التاني، وهو مهم", box=BIGMAP),
   P("وحنا المغاربة، أصلا", ["hijab", "elder"], [(0, "نسافر بيها؟"), (1, "لا: الباسبور", "red")]),
   dict(k="steps", at="نصيحة: التمديد ماشي", box=WIDE, steps=[["الرونديفو", "Comune"], ["الكارطا الإلكترونية", "CIE"]], gap=1.4, check_after=99),
   dict(k="chapter", num="02", title="الخطيات", at="التانية: الخطيات"),
   dict(k="bars", at="يعني الخطيات بقاو", box=BAR, bars=[["2026", 100, "="], ["2027", 100, "="]]),
   dict(k="warn", text="خلص بالزربة: كاين تخفيض", at="ولكن هادشي ما كيعنيش"),
   dict(k="chapter", num="02", title="الكونطرا ديال المدة المحددة", at="التالتة: الكونطرا"),
   dict(k="bars", at="الكونطرا اللي أقل من اطناش", box=BAR, bars=[["بلا سبب", 12, "12"], ["بسبب مكتوب", 24, "24"]]),
   dict(k="calendar", at="هاد الإمكانية كانت كتسالي", box=WIDE, day=31, month=12, sub="causali · proroga al 2027"),
   P("مثال من عندنا: سعيد", ["worker", "office"], [(0, "6 شهور ومن بعد 6؟"), (1, "12 شهر: بلا سبب", "green")]),
   dict(k="steps", at="بدا بكونطرا ديال ستة", box=WIDE, steps=[["6 شهور", "1"], ["6 شهور", "2"], ["التجديد التالت", "causale"]], gap=1.5, check_after=2),
   P("شنو كيعني هادشي ليك؟", ["worker", "office"], [(0, "فيها سبب مكتوب؟"), (1, "سول النقابة", "gold")]),
   dict(k="icons", at="وعلاش هادشي مهم للبيرميسو؟", box=ICO, cols=3, items=[["file-text", "الكونطرا", "blue"], ["id", "البيرميسو", "green"], ["shield-check", "الحماية", "gold"]], gap=0.9),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · البياج والليصانص", src=S_AUT, items=seq([
   dict(k="chapter", num="03", title="البياج والليصانص", at=0.3),
   dict(k="big", at="وهاد العام تأكد", text="+2,1%", sub="pedaggi dal 1/1/2027 · MIT-MEF"),
   dict(k="map", view="italy", pins=["Milano", "Bologna", "Napoli"], at="القرار خرج من وزارة", box=BIGMAP),
   dict(k="map", view="north", hl=["Veneto", "Friuli-Venezia Giulia"], pins=["Venezia"], at="ولكن ماشي كل الأوطوروتات", box=BIGMAP),
   dict(k="map", view="italy", pins=["Civitavecchia"], at="الطريق بين تاركوينيا", box=BIGMAP),
   P("بالحساب: شحال غادي", ["worker", "man"], [(0, "شحال زايد عليا؟"), (1, "نحسبو", "gold")]),
   dict(k="map", view="north", pins=["Bergamo", "Milano"], at="مثال من عندنا: يوسف", box=BIGMAP),
   dict(k="bars", at="مع الزيادة، كيخلص", box=BAR, bars=[["الشهر", 160, "160 €"], ["الزيادة فالشهر", 3.36, "3,36 €"], ["الزيادة فالعام", 40.32, "≈ 40 €"]]),
   dict(k="map", **MED, route=["Genova", "Tanger", "ship"], at="ومثال آخر للي كيسافر", box=BIGMAP),
   dict(k="vs", at="وكان البياج ربعين", box=WIDE,
        right=dict(title="قبل", value="40 €", sub="pedaggio", icon="road", color="blue"),
        left=dict(title="دابا", value="40,84 €", sub="+2,1%", icon="road", color="gold"), gap=1.6),
   dict(k="icons", at="وإلى كنتي كتخلص بالتيليباس", box=ICO, cols=3, items=[["receipt", "الفاتورة", "blue"], ["calendar", "يناير · فبراير", "gold"], ["calculator", "الحساب", "green"]], gap=0.9),
   dict(k="chapter", num="03", title="الليصانص", at="دابا الليصانص."),
   dict(k="vs", at="الحد كان تحت جوج", box=WIDE,
        right=dict(title="البنزين", value="1,99 €", sub="tetto Eni fino al 31/12", icon="gas-station", color="blue"),
        left=dict(title="المازوط", value="2,25 €", sub="tetto Eni fino al 31/12", icon="gas-station", color="gold"), gap=1.6),
   P("واش غادي يغلا الليصانص", ["man", "clerk"], [(0, "غادي يغلا؟"), (1, "ماشي بالضرورة", "gold")]),
   dict(k="bars", at="حسب الأرقام الرسمية", box=BAR, bars=[["البنزين", 1.863, "1,863 €"], ["المازوط", 2.116, "2,116 €"]]),
   dict(k="bars", at="بالحساب: التعميرة", box=BAR, bars=[["المازوط", 105.8, "105,80 €"], ["البنزين", 93.15, "93,15 €"]]),
   dict(k="hub", at="نصيحة: قبل ما تعمر", box=HUBB, center=["gas-station", "قبل ما تعمر"],
        items=[["phone", "التطبيق", "blue"], ["map-pin", "المحطة", "gold"], ["road", "الأوطوروت", "red"], ["train", "التران", "green"]], gap=1.0),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · البانسيونات والإعاقة", src=S_PEN, items=seq([
   dict(k="chapter", num="04", title="البانسيونات ديال يناير", at=0.3),
   dict(k="steps", at="اللولة: التاريخ", box=WIDE, steps=[["البوسطا", "4/1"], ["البنكا", "5/1"]], gap=1.5, check_after=99),
   dict(k="big", at="هاد العام الزيادة المؤقتة", text="3,2%", sub="perequazione provvisoria 2027"),
   dict(k="warn", text="مؤقتة: تعديل من بعد", at="علاش مؤقتة؟"),
   dict(k="map", view="north", pins=["Torino"], at="مثال من عندنا: الحاج أحمد", box=BIGMAP),
   dict(k="bars", at="مع تلاتة فاصلة جوج", box=BAR, bars=[["2026", 800, "800 €"], ["2027", 825.6, "825,60 €"]]),
   dict(k="map", **MED, route=["Torino", "Casablanca", "plane"], at="وهاد الزيادة كتطبق حتى", box=BIGMAP),
   dict(k="vs", at="التالتة: البانسيون الأدنى", box=WIDE,
        right=dict(title="2026", value="611,85 €", sub="trattamento minimo", icon="wallet", color="blue"),
        left=dict(title="2027", value="631,43 €", sub="trattamento minimo", icon="wallet", color="green"), gap=2.0),
   dict(k="calendar", at="اللي كيسميوه الريد", box=WIDE, day=1, month=3, sub="RED · dichiarazione redditi"),
   dict(k="doc", at="ونصيحة: فالورقة ديال", box=DOCB, title="CEDOLINO PENSIONE", rows=["LORDO", "TRATTENUTE IRPEF", "CONGUAGLIO", "NETTO"], focus=2, tag="CONGUAGLIO"),
   dict(k="chapter", num="04", title="الإصلاح ديال الإعاقة", at="دابا الخبر التاني"),
   dict(k="vs", at="شنو تبدل؟ قبل", box=WIDE,
        right=dict(title="قبل", value="2", sub="certificato + domanda", icon="file-text", color="red"),
        left=dict(title="دابا", value="1", sub="certificato introduttivo", icon="stethoscope", color="green"), gap=2.5),
   dict(k="bars", at="ومستوى الدعم اللي", box=BAR, bars=[["خفيف", 1, "1"], ["متوسط", 2, "2"], ["عالي", 3, "3"], ["عالي بزاف", 4, "4"]]),
   P("واللي عندو شي حق", ["elder", "clerk"], [(0, "نضيع الحق ديالي؟"), (1, "لا، كيبقى", "green")]),
   dict(k="map", view="north", pins=["Brescia"], at="مثال من عندنا: عائشة", box=BIGMAP),
   dict(k="steps", at="الخطوة اللولة: الطبيب", box=WIDE, steps=[["الطبيب", "online"], ["الإينبس", "visita"], ["القرار", "livello"]], gap=1.8, check_after=99),
   dict(k="hub", at="نصيحة: إلى عندك فالعائلة", box=HUBB, center=["stethoscope", "التقييم"],
        items=[["user", "الطبيب", "blue"], ["briefcase", "الباترونا", "gold"], ["building-bank", "الإينبس", "green"], ["file-text", "الوراق", "red"]], gap=1.0),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · الفائدة، الكوسيون والتلفزة", src=S_CAS, items=seq([
   dict(k="chapter", num="05", title="الفلوس ديال الدار", at=0.3),
   dict(k="bars", at="من اليوم، فاتح يناير، طلعات", box=BAR, bars=[["2026", 1.6, "1,60%"], ["2027", 3.4, "3,40%"]]),
   dict(k="calendar", at="والمرسوم تنشر", box=WIDE, day=15, month=12, sub="DM MEF 14/12 · GU n. 291"),
   P("اللولة: الكوسيون ديال الكرا", ["man", "office"], [(0, "الكوسيون فيها فائدة؟"), (1, "إيه، كل عام", "green")]),
   dict(k="vs", at="فألفين وستة وعشرين، الفائدة", box=WIDE,
        right=dict(title="2026", value="28,80 €", sub="1.800 € × 1,6%", icon="home", color="blue"),
        left=dict(title="2027", value="61,20 €", sub="1.800 € × 3,4%", icon="home", color="green"), gap=2.5),
   dict(k="map", view="north", pins=["Verona"], at="التانية: إلى تأخرتي", box=BIGMAP),
   dict(k="bars", at="ضريبة ديال ألف أورو", box=BAR, bars=[["2026", 16, "16 €"], ["2027", 34, "34 €"]]),
   dict(k="chapter", num="05", title="الكانوني راي", at="الخبر التاني: الضريبة ديال التلفزة"),
   dict(k="cards", at="هاد العام بقات تسعين", box=WIDE, cols=3, cards=[["receipt", "90 €", "2027"], ["bolt", "فاتورة الضو", "bolletta"], ["calendar", "10 × 9 €", "gen-ott"]], gap=1.0),
   dict(k="doc", at="خاصك تصيفط تصريح", box=DOCB, title="CANONE RAI · DICHIARAZIONE", rows=RAIDOC, focus=0, tag="01"),
   dict(k="doc", at="إلى صيفطتيه قبل آخر", box=DOCB, title="CANONE RAI · DICHIARAZIONE", rows=RAIDOC, focus=1, tag="02", done=[0]),
   dict(k="doc", at="وإلى صيفطتيه من فبراير", box=DOCB, title="CANONE RAI · DICHIARAZIONE", rows=RAIDOC, focus=2, tag="03", done=[0, 1]),
   dict(k="doc", at="وخاصك تعاودو", box=DOCB, title="CANONE RAI · DICHIARAZIONE", rows=RAIDOC, focus=3, tag="04", done=[0, 1, 2]),
   dict(k="calendar", at="ولكن النصيحة: صيفطو", box=WIDE, day=29, month=1, sub="consiglio: prima della scadenza"),
   dict(k="vs", at="وشنو كيتحسب تلفزة؟", box=WIDE,
        right=dict(title="Smart TV", value="TV", sub="canone", icon="device-tv", color="red"),
        left=dict(title="التيليفون", value="no", sub="senza sintonizzatore", icon="phone", color="green"), gap=2.0),
   dict(k="map", view="italy", pins=["Roma", "Milano"], at="الخبر التالت، للي عندو", box=BIGMAP),
   dict(k="bars", at="الضريبة على الكرا فيه", box=BAR, bars=[["cedolare", 5, "5%"], ["< 36 anni", 1, "1%"]]),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · البونس بالحساب", src=S_CAL, items=seq([
   dict(k="chapter", num="06", title="البونس ديال الماماوات بالحساب", at=0.3),
   dict(k="cards", at="غادي نشوفو ربعة", box=WIDE, cols=4, cards=[["heart", "نادية", "Bergamo"], ["heart", "هند", "Bologna"], ["heart", "سلمى", "Torino"], ["heart", "خديجة", "Genova"]], gap=1.0),
   dict(k="map", view="north", pins=["Bergamo"], at="العائلة اللولة: نادية", box=BIGMAP),
   P("عندها جوج ولاد: واحد", ["hijab", "child", "girl"], [(0, "عندي الحق؟"), (1, "إيه، 1.200 أورو", "green")]),
   dict(k="calendar", at="كتوصلها تلت مية أورو", box=WIDE, day="300 €", month="كل 3 شهور", sub="4 × 300 € = 1.200 €"),
   dict(k="map", view="north", pins=["Bologna"], at="العائلة التانية: هند", box=BIGMAP),
   dict(k="bars", at="يعني من يناير حتى يونيو", box=BAR, bars=[["هند", 600, "≈ 600 €"], ["عام كامل", 1200, "1.200 €"]]),
   dict(k="map", view="north", pins=["Torino"], at="العائلة التالتة: سلمى", box=BIGMAP),
   P("واش فاتت الربعين", ["woman", "clerk"], [(0, "45.000 أورو؟"), (1, "تلاتة ولاد: بلا حد", "green")]),
   dict(k="map", view="north", pins=["Genova"], at="العائلة الرابعة: خديجة", box=BIGMAP),
   P("للأسف، الخدامات فالديور", ["hijab", "elder"], [(0, "حتى أنا؟"), (1, "البادانت: لا", "red")]),
   dict(k="steps", at="ودابا الخطوات.", box=WIDE, steps=[["الشروط", "check"], ["السبيد · الإيبان", "SPID"], ["التعليمات", "INPS"], ["الطلب", "online"]], gap=2.2, check_after=2),
   dict(k="steps", at="والأخطاء اللي خاصك تتفاداها", box=WIDE, steps=[["تخلصي شي واحد", "no"], ["60 ولا 100", "no"], ["مدخول العائلة", "no"], ["ما تشوفيش الإيميل", "no"]], gap=2.2, check_after=99, bad=True),
   dict(k="bars", at="وإلى جمعنا الحسابات", box=BAR, bars=[["نادية", 1200, "1.200 €"], ["هند", 600, "600 €"], ["سلمى", 1200, "1.200 €"], ["خديجة", 0.01, "0 €"]]),
   dict(k="warn", text="ولد تاني فهاد العام؟ ما تستناش", at="ونصيحة أخيرة: إلى تزاد"),
   dict(k="icons", at="وللي ما عندهاش الحق", box=ICO, cols=3, items=[["heart", "الكريش", "blue"], ["users", "الأسينيو", "green"], ["receipt-tax", "الضرائب", "gold"]], gap=0.9),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب", at=0.3),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], at="حتى فالمغرب، فاتح", box=BIGMAP),
   dict(k="warn", text="ما كاين حتى إجراء خاص بالمغاربة ديال الخارج", at="ومن الأول نقولوها"),
   dict(k="bars", at="الخبر الأول: الدعم الاجتماعي", box=BAR, bars=[["2026", 500, "500 DH"], ["2027", 600, "600 DH"]]),
   dict(k="big", at="يعني ألف ومتين درهم", text="+1.200 DH", sub="all'anno · aide sociale directe"),
   P("إلى عندك الواليدين", ["elder", "man"], [(0, "رسالة فالتيليفون؟"), (1, "غير الرسمي", "red")]),
   dict(k="bars", at="الخبر التاني: الضريبة على الدخل", box=BAR, bars=[["قبل", 40000, "40.000 DH"], ["2027", 60000, "60.000 DH"]]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], at="الخبر التالت: الكرا", box=BIGMAP),
   dict(k="vs", at="مثال من عندنا: دار فطنجة", box=WIDE,
        right=dict(title="الكرا فالعام", value="48.000 DH", sub="4.000 DH × 12", icon="home", color="blue"),
        left=dict(title="الاقتطاع", value="0", sub="sotto 60.000 DH", icon="check", color="green"), gap=2.0),
   P("ولكن ردو البال، وهادي", ["man", "office"], [(0, "ما بقيتش نصرح؟"), (1, "لا، التصريح واجب", "red")]),
   dict(k="big", at="وحتى التحويلات", text="116,8", sub="miliardi DH · fine ottobre"),
   dict(k="big", at="الخبر الرابع: البانسيون", text="1.700 DH", sub="pensione minima · annunciata"),
   dict(k="cards", at="الخبر الخامس: الماتريكولات", box=WIDE, cols=2, cards=[["car", "الجديدة", "MA"], ["car", "القديمة", "ok"]], gap=1.2),
   dict(k="map", **MED, route=["Genova", "Tanger", "ship"], at="ونصيحة للي كيسافر", box=BIGMAP),
   dict(k="icons", at="والباسبور، والكارطا الوطنية", box=ICO, cols=4, items=[["e-passport", "الباسبور", "blue"], ["id", "الكارطا الوطنية", "green"], ["id", "البيرميسو", "gold"], ["plane", "طيارة مباشرة", "red"]], gap=0.8),
   dict(k="calendar", at="ومع العطلة ديال الصيف", box=WIDE, day="موعد", month="القنصلية", sub="prenota presto"),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.3),
   P("السؤال الأول، من فاطمة", ["hijab", "clerk"], [(0, "نسافر بالكاغط؟"), (1, "لا: الباسبور", "red")]),
   P("السؤال التاني، من يوسف", ["man", "office"], [(0, "كتجي بوحدها؟"), (1, "لا، بالطلب", "gold")]),
   P("السؤال التالت، من الحاجة زهرة", ["elder", "clerk"], [(0, "فوقاش البوسطا؟"), (1, "من 4 يناير", "green")]),
   dict(k="calendar", at="الجواب: من نهار الاثنين", box=WIDE, day=4, month=1, sub="pensioni · Poste Italiane"),
   P("السؤال الرابع، من رشيد", ["worker", "clerk"], [(0, "الخطية تزادت؟"), (1, "لا", "green")]),
   P("السؤال الخامس، من سميرة", ["girl", "office"], [(0, "ما كنتفرجش"), (1, "كتخلص على الجهاز", "red")]),
   P("السؤال السادس، من حميد", ["man", "clerk"], [(0, "كوسيون 2.400 أورو"), (1, "قريب من 82 أورو", "green")]),
   P("السؤال السابع، من كريم", ["worker", "office"], [(0, "عشرة شهور ومن بعد؟"), (1, "فوق 12: سبب", "gold")]),
   P("السؤال التامن، من مصطفى", ["elder", "man"], [(0, "الدعم ديال بابا؟"), (1, "600 درهم", "green")]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Fes"], at="إلى كان كياخد الحد الأدنى", box=BIGMAP),
   P("السؤال التاسع، من نادية", ["woman", "worker"], [(0, "المازوط غادي يغلا؟"), (1, "قارني قبل", "gold")]),
   P("السؤال العاشر، من سعاد", ["hijab", "office"], [(0, "الفائدة ما جاتنيش"), (1, "شوفي الكونطرا", "gold")]),
   P("السؤال الحداش، من ليلى", ["woman", "clerk"], [(0, "بارتيتا إيفا؟"), (1, "إيه، عندك الحق", "green")]),
   dict(k="cta", at="إلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والمواعيد", src=S_QA, items=seq([
   dict(k="head", text="الملخص", at=0.2),
   dict(k="rows", at="الخلاصة ديال هاد النشرة", rows=[
     ("الماماوات", "100 €", "الخلاصة ديال هاد النشرة"),
     ("الكارطا", "31/12/2027", "المرسوم ديال التمديدات دخل"),
     ("البياج", "+2,1%", "البياج ديال الأوطوروت طلع"),
   ]),
   dict(k="rows", at="البانسيون زاد تلاتة", rows=[
     ("البانسيون", "3,2%", "البانسيون زاد تلاتة"),
     ("الإعاقة", "INPS", "الإصلاح ديال الإعاقة ولا"),
     ("الفائدة", "3,40%", "الفائدة القانونية ولات"),
   ]),
   dict(k="map", **MED, pins=["Casablanca"], at="وفالمغرب: الدعم", box=BIGMAP),
   dict(k="steps", at="دابا المواعيد اللي خاصك", box=WIDE, steps=[["البانسيون", "4-5/1"], ["الكولف", "1-10/1"], ["الكليك داي", "12/1"]], gap=2.5, check_after=99),
   dict(k="steps", at="تسعة وعشرين يناير: النصيحة", box=WIDE, steps=[["الكانوني", "29/1"], ["الأدي · الديسو", "31/1"], ["الأسينيو", "28/2"], ["البرلمان", "60 giorni"]], gap=2.5, check_after=99),
   dict(k="hub", at="وشي حوايج اللي كنتسناوهم", box=HUBB, center=["calendar", "يناير"],
        items=[["heart", "الماماوات", "red"], ["users", "الأسينيو", "blue"], ["user", "300 € للكبار", "gold"], ["file-text", "التعليمات", "green"]], gap=1.2),
   dict(k="icons", at="ونصيحة للعام الجديد", box=ICO, cols=4, items=[["id", "البيرميسو", "blue"], ["e-passport", "الباسبور", "gold"], ["file-text", "الكونطرا", "green"], ["camera", "صور الوراق", "red"]], gap=1.0),
   dict(k="cta", at="إلى عجبتك هاد النشرة", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   P("كتب سؤالك فالكومونتير", ["man", "hijab"], [(0, "عندي سؤال"), (1, "كتب فالكومونتير", "green")]),
   dict(k="text", at="ومرة أخرى، عام سعيد", text="عام سعيد 2027 · مغاربة إيطاليا"),
 ])),
]

THUMB = dict(
  title=[("بدا اليوم، فاتح يناير", (236, 196, 96)), "البونس ديال الماماوات", "البياج، الكارطا، البانسيون"],
  num="1.200 €", numsub="فالعام للماما الخدامة",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
