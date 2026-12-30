import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-30.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-30-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-30-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_MAN = "Adnkronos 29/12/2026 · il Giornale 29/12 · alanews 29/12 · Sky TG24 29/12 · quotidiano.net 27/12"
S_MIS = "Adnkronos 29/12/2026 · BlogSicilia 22/12 · quotidiano.net 27/12 · Finanza.com 21/12 · calcoli nostri"
S_ALT = "Adnkronos 29/12 · BlogSicilia 22/12 · Finanza.com 21/12 · ilSussidiario 28/12 · PMI.it 21/12 · Pillitteri 23/12"
S_GEN = "PMI.it 21/12/2026 · BlogSicilia 28/12 · Centro Fiscale 22/12 · Pillitteri 23/12 · Min. Lavoro (ISEE) · stime"
S_FLU = "Min. Lavoro circ. 7185/2026 · InformazioneFiscale 19/10 · Edotto 2/10 · ilSussidiario 28/12 · registro 25/12"
S_ATT = "D.Lgs. 286/1998 art. 22 c. 11 · Assolombarda · FiscoeTasse (circ. Min. Interno 40579/2016) · Enac Informa · calcoli nostri"
S_MAR = "Office des Changes via Hespress 1/12 e Le360 16/12/2026 · Bladi 12/8 · NARSA via Le Brief · Le Matin 23/12 · Le360 24/12"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
CED = ["RATA DI GENNAIO", "PEREQUAZIONE 3,2%", "TRATTENUTE IRPEF", "NETTO"]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · الميزانية 2027 تصادقات", src=S_MAN, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="الأربع 30 دجنبر 2026"),
   P(0.6, ["man", "woman", "elder"], [(0, "شنو كيتبدل فيناير؟"), (1, "شوف النشرة", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["scale", "الميزانية", "29/12"], ["wallet", "فلوس يناير", "INPS"], ["users", "الكليك داي", "12/1"],
     ["briefcase", "الكونطرا سالات", "permesso"], ["world", "من المغرب", "MA"], ["mail", "سؤال وجواب", "12"]], gap=1.4),
   dict(k="map", view="north", pins=["Bergamo", "Bologna"], at="ورابعا، فالفصل السادس", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="ومن المغرب: التحويلات", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["file-text", "المصادر فالوصف", "green"], ["users", "الكومونتير", "blue"], ["shield-check", "أخبار مفيدة", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الميزانية 2027", at="الخبر الأول: الميزانية"),
   dict(k="map", view="italy", pins=["Roma"], at="مجلس الشيوخ صوت على قانون", box=BIGMAP),
   dict(k="bars", at="فالأول، الحكومة طلبات", box=BAR, bars=[["الثقة · مع", 112, "112"], ["الثقة · ضد", 66, "66"]]),
   dict(k="vs", at="جا التصويت النهائي", box=WIDE,
        right=dict(title="مع", value="107", sub="voto finale", icon="check", color="green"),
        left=dict(title="ضد", value="60", sub="0 astenuti", icon="x", color="red"), gap=1.4),
   P("شنو هو التصويت على الثقة؟", ["office", "man"], [(0, "النص كيف ما هو"), (1, "ولا الحكومة كتطيح", "red")]),
   dict(k="big", at="والقيمة ديال هاد الميزانية", text="26", sub="مليار أورو · miliardi"),
   dict(k="steps", at="باقي جوج خطوات", box=WIDE, steps=[["مجلس النواب", "22/12"], ["مجلس الشيوخ", "29/12"], ["التوقيع", "Quirinale"], ["الجريدة الرسمية", "GU"]], gap=1.4, check_after=2),
   dict(k="warn", text="الأرقام النهائية فالنص المنشور", at="ما لقيناش باقي النشر"),
   P("حنا هنا ما كنعطيوش", ["woman", "clerk"], [(0, "شنو كيتبدل فالجيب؟"), (1, "الفصل الجاي", "gold")]),
   dict(k="icons", at="ردو البال: بزاف ديالها", box=ICO, cols=3, items=[["phone", "الواتساب", "red"], ["alert-triangle", "أرقام غالطة", "gold"], ["file-text", "شوف المصدر", "green"]], gap=0.9),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · شنو فالميزانية للعائلات", src=S_MIS, items=seq([
   dict(k="chapter", num="02", title="شنو فالميزانية؟", at=0.3),
   dict(k="bars", at="الشريحة ديال تلاتة وتلاتين", box=BAR, bars=[["2026", 50000, "50.000 €"], ["2027", 55000, "55.000 €"]]),
   P("شنو كيعني هادشي؟", ["worker", "man"], [(0, "أنا تحت 50.000"), (1, "ما كيتبدل والو", "gold")]),
   dict(k="map", view="north", pins=["Torino"], at="مثال من عندنا: كريم", box=BIGMAP),
   dict(k="vs", at="الفرق عشرة فالمية", box=WIDE,
        right=dict(title="كريم", value="≈ 300 €", sub="53.000 € · فالعام", icon="user", color="green"),
        left=dict(title="30.000 €", value="0 €", sub="ما كاين فرق", icon="user", color="red"), gap=1.4),
   dict(k="big", at="والربح الأقصى", text="500 €", sub="max · 55.000 € e oltre"),
   dict(k="bars", at="التاني: البونوس ديال الماماوات", box=BAR, bars=[["2026", 720, "720 €"], ["2027", 1200, "1.200 €"]]),
   P("الشروط بالتفصيل", ["hijab", "clerk"], [(0, "فوقاش نطلبو؟"), (1, "المنشور ديال الإينبس", "gold")]),
   dict(k="big", at="التالت: المتقاعدين", text="300 €", sub="over 75 · pensione ≤ 28.000 €"),
   dict(k="calendar", at="والطلب كيتدار للإينبس", box=WIDE, day=31, month=5, sub="domanda INPS · 300 €"),
   dict(k="cards", at="الرابع: كل دري", box=WIDE, cols=2, cards=[["heart", "دري جديد", "nati dal 1/1/2027"], ["pig-money", "100 €", "ogni anno · 18 anni"]], gap=1.2),
   dict(k="hub", at="الخامس: كوطا ربعة", box=HUBB, center=["briefcase", "كوطا 64"],
        items=[["user", "64 عام", "blue"], ["calendar", "39 · 38 عام", "green"], ["calculator", "contributivo", "gold"], ["clock", "30/4", "red"]], gap=1.0),
   P("وهنا نصيحة مهمة", ["elder", "office"], [(0, "نخرج للتقاعد؟"), (1, "طلب الحساب ديالك", "green")]),
   dict(k="map", view="north", pins=["Brescia"], at="نادية، ساكنة فبريشا", box=BIGMAP),
   dict(k="vs", at="الفرق ربع مية", box=WIDE,
        right=dict(title="2027", value="1.200 €", sub="100 € × 12", icon="heart", color="green"),
        left=dict(title="2026", value="720 €", sub="60 € × 12", icon="heart", color="blue"), gap=1.4),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · البارتيتا إيفا، البولو، والبانسيون", src=S_ALT, items=seq([
   dict(k="chapter", num="03", title="البولو والبانسيون", at=0.3),
   dict(k="bars", at="السقف ديال المداخيل", box=BAR, bars=[["2026", 85000, "85.000 €"], ["2027", 100000, "100.000 €"]]),
   dict(k="map", view="north", pins=["Milano"], at="مثال: حمزة", box=BIGMAP),
   dict(k="big", at="الحد ديال خمسة وتلاتين", text="35.000 €", sub="lavoro dipendente · invariato"),
   dict(k="big", at="التاني: البولو", text="80 kW", sub="bollo auto · una per persona"),
   dict(k="map", view="north", pins=["Padova"], at="مثال: سمير", box=BIGMAP),
   dict(k="vs", at="ولكن إلى كانت عندو طوموبيل كبيرة", box=WIDE,
        right=dict(title="51 kW", value="معفية", sub="2027", icon="car", color="green"),
        left=dict(title="110 kW", value="كيخلص", sub="2027", icon="car", color="red"), gap=1.4),
   dict(k="calendar", at="التالت، وهادي مهمة", box=WIDE, day=1, month=7, sub="stipendio su conto intestato"),
   P("يعني إلى كان الكونطو مشترك", ["man", "woman"], [(0, "الكونطو مشترك"), (1, "تسنى النص النهائي", "gold")]),
   dict(k="vs", at="ودابا البانسيون.", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="lunedì", icon="mailbox", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="martedì", icon="building-bank", color="blue"), gap=1.4),
   dict(k="big", at="اللي هي مؤقتة", text="3,2%", sub="perequazione provvisoria"),
   dict(k="bars", at="نحسبو مع بعض", box=BAR, bars=[["2026", 900, "900 €"], ["2027", 928.8, "928,80 €"]]),
   dict(k="doc", at="ومن بعد كيبان كلشي", box=DOCB, title="CEDOLINO PENSIONE", rows=CED, focus=0, tag="01"),
   dict(k="doc", at="وهاد الزيادة كتهم", box=DOCB, title="CEDOLINO PENSIONE", rows=CED, focus=1, tag="02", done=[0]),
   dict(k="doc", at="إلى لقيتي شي رقم", box=DOCB, title="CEDOLINO PENSIONE", rows=CED, focus=3, tag="03", done=[0, 1]),
   P("والواليدين ديالك", ["elder", "girl"], [(0, "ما عرفتش ندخل"), (1, "نعاونك", "green")]),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · فلوس يناير والإيزي الجديد", src=S_GEN, items=seq([
   dict(k="chapter", num="04", title="فلوس يناير", at=0.3),
   dict(k="cards", at="نبداو بالأسينيو أونيكو", box=WIDE, cols=3, cards=[["users", "الأسينيو أونيكو", "gennaio"], ["wallet", "الأدي", "15 · 27"], ["briefcase", "النازبي", "31/1"],
     ["file-certificate", "الإيزي", "1/1"], ["heart", "الماماوات", "31/1"], ["calendar", "فبراير", "28/2"]], gap=1.0),
   dict(k="vs", at="شحال غادي تشد فيناير؟", box=WIDE,
        right=dict(title="يناير", value="2026", sub="importi 2026", icon="calendar", color="blue"),
        left=dict(title="فبراير", value="+", sub="aumento · arretrati a marzo", icon="trending-up", color="green"), gap=1.4),
   dict(k="bars", at="وشحال الزيادة؟", box=BAR, bars=[["2026", 203.8, "203,80 €"], ["2027 (stima)", 210.3, "≈ 210 €"]]),
   dict(k="map", view="north", pins=["Bologna"], at="مثال: عائلة عندها جوج", box=BIGMAP),
   dict(k="bars", at="بالزيادة المقدرة", box=BAR, bars=[["2026", 407.6, "407,60 €"], ["stima", 420.6, "≈ 420 €"]]),
   dict(k="steps", at="التاني: الأدي", box=WIDE, steps=[["الخلاص الأول", "≈ 15/1"], ["الشحن", "≈ 27/1"], ["أول شهر ف التجديد", "50%"]], gap=1.4, check_after=99),
   P("التالت: النازبي.", ["worker", "clerk"], [(0, "خدام شوية مع النازبي"), (1, "صرح قبل 31 يناير", "red")]),
   dict(k="calendar", at="ودابا الأهم: الإيزي.", box=WIDE, day=31, month=12, sub="ISEE 2026 · scade"),
   dict(k="vs", at="والتصريح الجديد كيعتمد", box=WIDE,
        right=dict(title="المداخيل", value="2025", sub="redditi", icon="file-text", color="blue"),
        left=dict(title="الكونطو", value="31/12/2025", sub="patrimonio", icon="building-bank", color="green"), gap=1.4),
   dict(k="map", **MED, route=["Torino", "Nador", "plane"], at="والمهم بزاف للمغاربة", box=BIGMAP),
   dict(k="steps", at="شنو هما الآجال؟", box=WIDE, steps=[["الأدي", "29/1"], ["الأسينيو أونيكو", "28/2"], ["المبلغ كامل", "marzo"], ["الفرق", "30/6"]], gap=1.4, check_after=99),
   dict(k="calendar", at="وفالأخير، البونوس", box=WIDE, day=31, month=1, sub="bonus mamme 2026 · requisiti a dicembre"),
   P("نصيحتنا: خد موعد", ["hijab", "office"], [(0, "فيناير كاين الزحام"), (1, "خد موعد دابا", "green")]),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · الكليك داي 12 يناير والميلي بروروغي", src=S_FLU, items=seq([
   dict(k="chapter", num="05", title="الكليك داي", at=0.3),
   dict(k="calendar", at="الكليك داي الأول", box=WIDE, day=12, month=1, sub="ore 9 · stagionali agricoli"),
   dict(k="big", at="يعني باقي تلطاش", text="13", sub="يوم"),
   dict(k="steps", at="ومن بعد، تسعة فبراير", box=WIDE, steps=[["الفلاحة", "12/1"], ["السياحة", "9/2"], ["غير موسمي", "16/2"], ["المساعدة العائلية", "18/2"]], gap=1.2, check_after=99),
   dict(k="big", at="والعدد الإجمالي", text="165.850", sub="ingressi 2027"),
   dict(k="icons", at="والكود باش يتفعل", box=ICO, cols=3, items=[["mail", "البيك", "blue"], ["id", "السبيد", "green"], ["file-text", "التعمار المسبق", "gold"]], gap=0.9),
   P("شنو خاصك تعرف؟", ["man", "worker"], [(0, "نطلب أنا من المغرب؟"), (1, "المعلم اللي كيطلب", "gold")]),
   dict(k="map", **MED, route=["Casablanca", "Bergamo", "plane"], at="الطلب ما كيديروش الخدام", box=BIGMAP),
   dict(k="vs", at="ثانيا: الطلبات اللي", box=WIDE,
        right=dict(title="عمر قبل", value="7/12", sub="ore 20", icon="check", color="green"),
        left=dict(title="ما عمرش", value="لا", sub="niente click day", icon="x", color="red"), gap=1.4),
   P("ورابعا، وهادي أهم", ["elder", "man"], [(0, "عطيني 3.000 أورو"), (1, "راه نصاب!", "red")]),
   dict(k="warn", text="الطلب ما كيتشراش", at="راه نصاب"),
   dict(k="steps", at="وحتى ملي كيخرج", box=WIDE, steps=[["النولا أوسطا", "nulla osta"], ["الفيزا", "consolato"], ["الكونطرا ديال الإقامة", "Italia"]], gap=1.2, check_after=99),
   dict(k="calendar", at="الأول: الكارطا ديال الكاغط", box=WIDE, day=31, month=12, sub="carta cartacea · 2027 · solo Italia"),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="ولكن للسفر، ما بقاتش", box=BIGMAP),
   dict(k="icons", at="خود معاك الباسبور", box=ICO, cols=3, items=[["e-passport", "الباسبور", "blue"], ["id", "البيرميسو", "green"], ["file-text", "الكود فيسكال", "gold"]], gap=0.9),
   dict(k="vs", at="التاني: الخطيات", box=WIDE,
        right=dict(title="الخطيات", value="2027", sub="stesso importo", icon="receipt", color="green"),
        left=dict(title="البرلمان", value="60", sub="giorni per convertire", icon="scale", color="gold"), gap=1.6),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · الكونطرا سالات: البيرميسو ديال انتظار الخدمة", src=S_ATT, items=seq([
   dict(k="chapter", num="06", title="الكونطرا سالات", at=0.3),
   P("والسؤال اللي كيجينا", ["worker", "woman"], [(0, "البيرميسو كيتحيد؟"), (1, "لا!", "green")]),
   dict(k="big", at="القانون، يعني الفصل", text="art. 22", sub="c. 11 · D.Lgs. 286/1998"),
   dict(k="vs", at="المدة ديالو:", box=WIDE,
        right=dict(title="على الأقل", value="12", sub="شهر", icon="calendar", color="green"),
        left=dict(title="ولا", value="NASpI", sub="إلى كانت أطول", icon="clock", color="blue"), gap=1.4),
   dict(k="map", view="north", pins=["Bergamo"], at="المثال الأول: يوسف", box=BIGMAP),
   dict(k="bars", at="تلت سنين هي تقريبا", box=BAR, bars=[["خدمة", 156, "156 سيمانة"], ["النازبي", 78, "78 ≈ 18 شهر"]]),
   dict(k="calendar", at="ويوسف خاصو يطلب", box=WIDE, day=9, month=3, sub="NASpI · 68 giorni dal 31/12"),
   dict(k="map", view="north", pins=["Bologna"], at="المثال التاني: خديجة", box=BIGMAP),
   dict(k="vs", at="ربع شهور قل من عام", box=WIDE,
        right=dict(title="البيرميسو", value="12", sub="شهر على الأقل", icon="id", color="green"),
        left=dict(title="النازبي", value="≈ 4", sub="شهور", icon="wallet", color="blue"), gap=1.4),
   dict(k="map", view="north", pins=["Torino"], at="المثال التالت: فاطمة", box=BIGMAP),
   P("فهاد الحالة، النازبي", ["hijab", "clerk"], [(0, "استاقلت"), (1, "البيرميسو باقي", "gold")]),
   dict(k="big", at="وردو البال لقاعدة", text="13", sub="settimane nel nuovo lavoro"),
   dict(k="vs", at="وكاين استثناء مهم", box=WIDE,
        right=dict(title="موسمي", value="لا", sub="stagionale · escluso", icon="tractor", color="red"),
        left=dict(title="باقي الخدمات", value="12", sub="شهر على الأقل", icon="briefcase", color="green"), gap=1.4),
   dict(k="steps", at="شنو خاصك تدير، خطوة", box=WIDE, steps=[["السونطرو", "CPI"], ["النازبي", "68 يوم"], ["التجديد", "90 يوم قبل"], ["السفر", "انتبه"]], gap=1.6, check_after=99),
   dict(k="icons", at="ومن بعد المدة", box=ICO, cols=2, items=[["coin-euro", "الأسينيو سوسيال", "gold"], ["users", "دخل العائلة", "blue"]], gap=1.0),
   dict(k="hub", at="ونصيحة عملية", box=HUBB, center=["file-text", "خلي الوراق"],
        items=[["file-certificate", "نهاية الخدمة", "blue"], ["receipt", "الفيش", "green"], ["wallet", "النازبي", "gold"], ["mailbox", "البوسطا", "red"]], gap=1.0),
   P("وإلى خدمتي من جديد", ["worker", "office"], [(0, "لقيت خدمة قصيرة"), (1, "قول للإينبس", "red")]),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب: التحويلات والبلاكات والبانسيون", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب", at=0.3),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="الخبر الأول: التحويلات", box=BIGMAP),
   dict(k="bars", at="حسب مكتب الصرف", box=BAR, bars=[["2025", 103.2, "103,2 MMDH"], ["2026", 116.8, "116,8 MMDH"]]),
   dict(k="big", at="يعني زيادة ديال", text="13,2%", sub="gennaio-ottobre 2026"),
   P("شنو كيعني هادشي لينا؟", ["man", "elder"], [(0, "كل شهر كنصيفط"), (1, "الواليدين", "green")]),
   dict(k="map", **MED, pins=["Rabat"], at="البنوك المغربية فأوروبا", box=BIGMAP),
   dict(k="vs", at="مع فرنسا، المشكل", box=WIDE,
        right=dict(title="فرنسا", value="تحل", sub="Bank Al-Maghrib", icon="check", color="green"),
        left=dict(title="الدول الأخرى", value="؟", sub="negoziati", icon="clock", color="gold"), gap=1.4),
   dict(k="icons", at="قارن الثمن ديال التحويل", box=ICO, cols=3, items=[["receipt", "الثمن", "blue"], ["percentage", "الصرف", "gold"], ["building-bank", "البلاصة", "green"]], gap=0.9),
   dict(k="big", at="الخبر التاني، وهادا", text="MA", sub="plaque · nouveau modèle"),
   dict(k="vs", at="البلاكات العادية القديمة", box=WIDE,
        right=dict(title="العادية", value="صالحة", sub="حتى البيع", icon="car", color="green"),
        left=dict(title="الدولية", value="31/12", sub="usage international", icon="alert-triangle", color="red"), gap=1.6),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], at="هادا التوضيح جا", box=BIGMAP),
   dict(k="big", at="مية وتمانين يوم", text="180", sub="يوم فالعام"),
   dict(k="big", at="الخبر التالت: البانسيون", text="1.700 DH", sub="pensione minima · 1/1/2027"),
   P("إذن إلى كان الواليد", ["elder", "woman"], [(0, "البانسيون ديال الواليدة"), (1, "شوف يناير وفبراير", "gold")]),
   dict(k="bars", at="الخبر الرابع: قانون", box=BAR, bars=[["2026", 40000, "40.000 DH"], ["2027", 60000, "60.000 DH"]]),
   dict(k="warn", text="بلا اقتطاع، ماشي بلا تصريح", at="ولكن بلا اقتطاع"),
   dict(k="map", **MED, route=["Bologna", "Tanger", "plane"], at="وإلى كنتي غادي للمغرب", box=BIGMAP),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.3),
   P("السؤال الأول، من سناء", ["woman", "clerk"], [(0, "100 أورو من يناير؟"), (1, "تسناي المنشور", "gold")]),
   P("السؤال التاني، من عبد الرحيم", ["man", "office"], [(0, "عندي 30.000 أورو"), (1, "والو", "red")]),
   P("السؤال التالت، من الحاج محمد", ["elder", "clerk"], [(0, "البانسيون فيها زيادة؟"), (1, "إيه، مؤقتة", "green")]),
   P("السؤال الرابع، من سعيد", ["man", "hijab"], [(0, "الكونطو مشترك"), (1, "ما تسدوش دابا", "gold")]),
   P("السؤال الخامس، من نعيمة", ["hijab", "office"], [(0, "الأسينيو ديال يناير؟"), (1, "الزيادة من فبراير", "green")]),
   P("السؤال السادس، من حميد", ["farmer", "clerk"], [(0, "موسمي فالفلاحة"), (1, "ما داخلش", "red")]),
   P("السؤال السابع، من رشيد", ["worker", "man"], [(0, "نجيب خويا؟"), (1, "المعلم كيطلب", "gold")]),
   P("السؤال التامن، من سلمى", ["girl", "office"], [(0, "خدمت عام ونص"), (1, "≈ 9 شهور", "green")]),
   P("السؤال التاسع، من ياسين", ["student", "clerk"], [(0, "سبعين كيلوواط"), (1, "معفية", "green")]),
   P("السؤال العاشر، من خالد", ["man", "elder"], [(0, "الدار ديال الواليد"), (1, "إلى كانت فسميتك", "gold")]),
   P("السؤال الحداش، من مريم", ["woman", "clerk"], [(0, "بالكارطا ديال الكاغط؟"), (1, "لا، الباسبور", "red")]),
   P("السؤال التناش، من يونس", ["worker", "office"], [(0, "الكونطرا الجديدة"), (1, "دي للنقابة", "green")]),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_QA, items=seq([
   dict(k="head", text="الملخص فدقيقة", at=0.2),
   dict(k="rows", at="نعاودو بسرعة. واحد", rows=[
     ("الميزانية", "107 · 60", "نعاودو بسرعة. واحد"),
     ("الإيربيف", "max ≈ 500 €", "جوج: الضريبة"),
     ("الماماوات", "100 €/mese", "تلاتة: البونوس"),
   ]),
   dict(k="rows", at="ربعة: البانسيون", rows=[
     ("البانسيون", "3,2%", "ربعة: البانسيون"),
     ("الإيزي", "1/1", "خمسة: الإيزي"),
     ("انتظار الخدمة", "12 mesi", "ستة: الكونطرا"),
   ]),
   dict(k="rows", at="سبعة: من المغرب", rows=[
     ("المغرب", "1.700 DH", "سبعة: من المغرب"),
     ("الكليك داي", "12/1", "تمنية: الكليك داي"),
   ]),
   dict(k="steps", at="ودابا التواريخ", box=WIDE, steps=[["الإيزي · البلاكات", "31/12"], ["القانون", "1/1"], ["البانسيون", "4-5/1"], ["الكليك داي", "12/1"]], gap=1.6, check_after=99),
   dict(k="steps", at="تقريبا خمسطاش يناير", box=WIDE, steps=[["الأدي", "≈ 15/1"], ["الإيزي للأدي", "29/1"], ["الماماوات", "31/1"], ["النازبي", "9/3"]], gap=1.6, check_after=99),
   dict(k="calendar", at="وواحد وتلاتين ماي", box=WIDE, day=31, month=5, sub="300 € · over 75"),
   dict(k="warn", text="ما تعطي فلوس لحتى واحد", at="ونعاودو التحذير"),
   dict(k="hub", at="النصيحة الأخيرة", box=HUBB, center=["clipboard-check", "ربع ساعة"],
        items=[["calendar", "التواريخ", "blue"], ["phone", "التيليفون", "green"], ["users", "العائلة", "gold"], ["heart", "الكبار", "red"]], gap=1.2),
   dict(k="cta", at="إلى عجبك هاد الفيديو", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="text", at="سنة سعيدة", text="سنة سعيدة 2027 · مغاربة إيطاليا"),
 ])),
]

THUMB = dict(
  title=[("الميزانية 2027 تصادقات", (236, 196, 96)), "شنو كيتبدل فجيبك من يناير", "والكونطرا سالات؟ البيرميسو"],
  num="100 €", numsub="فالشهر للماما الخدامة",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
