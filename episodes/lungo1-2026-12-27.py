import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-27.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-27-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-27-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_RED = "INPS msg 4328 del 23/12/2026 · ANSA 22/12/2026 · PMI.it 23/12 · TuttoLavoro24 25/12 · ZON 26/12"
S_BCE = "BCE 17/12/2026 via Open 17/12 · QuiFinanza 17/12 · ComparaSemplice 22/12 · calcoli nostri"
S_LEG = "D.M. MEF 14/12/2026 (GU n. 291 del 15/12) · Edotto · InformazioneFiscale · calcoli nostri"
S_MAN = "Agimeg 24/12/2026 · PMI.it 23/12 · Lavorosì 21/12 · Money.it 26/12 · NON ancora legge"
S_TRU = "CERT-AgID via Punto Informatico 23/12/2026 · Sbircia la Notizia 26/12 · INPS news 26/11/2026"
S_PEN = "Money.it 26/12/2026 · Diario del Web 26/12 (SEND) · INPS msg 3801/2026 · calcoli nostri"
S_DOM = "D.Lgs. 286/1998 art. 6 c. 7-8 (esteri.it, Brocardi) · ANPR · Comune di Marostica · PMI.it · esempi di fantasia"
S_MAR = "maroc.ma 7/12/2026 (MAP) · La Vie éco 7/12 · Le Matin 23/12 · Le360 24/12"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
RED = ["SOLLECITO RED · REDDITI 2024", "PRESTAZIONI LEGATE AL REDDITO", "SCADENZA 1/3/2027", "RED PRECOMPILATO · CAF"]
DOM = ["RESIDENZA · COMUNE · 20 GIORNI", "DOMICILIO · QUESTURA · 15 GIORNI", "PERMESSO DI SOGGIORNO", "INDIRIZZO PER LE LETTERE"]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · الريد: 785.000 متقاعد قبل 1 مارس", src=S_RED, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="الأحد 27 دجنبر 2026"),
   P(0.6, ["elder", "woman", "man"], [(0, "وصلاتني رسالة من الإينبس؟"), (1, "شوف الريد", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["mail", "الريد", "1/3/2027"], ["building-bank", "الفائدة", "BCE 2,75%"], ["scale", "الميزانية", "Senato"],
     ["alert-triangle", "النصب", "730 €"], ["wallet", "البانسيون", "2027"], ["world", "المغرب", "200 MDH"]], gap=1.8),
   dict(k="map", view="north", pins=["Bergamo", "Torino"], at="وفالفصل السادس، غادي نشرحو", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["file-text", "المصادر فالوصف", "green"], ["users", "الكومونتير", "blue"], ["shield-check", "أخبار مفيدة", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الريد ديال المتقاعدين", at="الخبر الأول: الريد"),
   dict(k="map", view="italy", pins=["Roma"], at="الإينبس علنات نهار تنين", box=BIGMAP),
   dict(k="big", at="الحملة كتهم سبع مية", text="785.000", sub="متقاعد · redditi 2024"),
   dict(k="doc", at="علاش؟ حيت بعض الفلوس", box=DOCB, title="INPS · CAMPAGNA RED", rows=RED, focus=1, tag="01"),
   dict(k="icons", at="بحال التكملة للحد الأدنى", box=ICO, cols=4, items=[["coin-euro", "التكملة", "blue"], ["users", "الزيادة الاجتماعية", "green"], ["calendar", "الشهرية 14", "gold"], ["heart", "مساعدة العائلة", "red"]], gap=0.9),
   P("الإينبس ما عندهاش المداخيل", ["elder", "clerk"], [(0, "علاش كيطلبو مني؟"), (1, "ناقص المدخول ديال 2024", "gold")]),
   dict(k="doc", at="آخر أجل باش تصرح", box=DOCB, title="INPS · CAMPAGNA RED", rows=RED, focus=2, tag="02", done=[1]),
   dict(k="calendar", at="غادي توصلك رسالة ديال الكاغط", box=WIDE, day=8, month=1, sub="lettera con QR code · entro"),
   dict(k="hub", at="وكاين حتى إشعار فالمساحة", box=HUBB, center=["phone", "الإشعار"],
        items=[["file-text", "MyINPS", "blue"], ["phone", "INPS Mobile", "green"], ["mail", "App IO", "gold"], ["mailbox", "البوسطا", "red"]], gap=1.0),
   dict(k="text", at="والجديد هاد المرة: فيديو", text="فيديو شخصي · كيتفتح بالكود QR"),
   dict(k="map", **MED, route=["Torino", "Casablanca", "plane"], at="وكاين اللي كيقضي جزء", box=BIGMAP),
   P("إلى كنتي ولا الوالدين ديالك", ["man", "elder"], [(0, "بابا فالمغرب دابا"), (1, "شوف التطبيق", "green")]),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · الريد بلا تصريح · والفائدة ديال البنك الأوروبي", src=S_RED, items=seq([
   dict(k="warn", text="بلا تصريح: توقيف الزيادات", at=0.3),
   dict(k="steps", at="ومن بعد، إلى بقيتي", box=WIDE, steps=[["التوقيف", "sospensione"], ["تحياد الحق", "revoca"], ["رجوع الفلوس", "restituzione"]], gap=1.5, bad=True, check_after=99),
   dict(k="vs", at="وكيفاش تصرح؟ كاين جوج", box=WIDE,
        right=dict(title="بوحدك", value="SPID", sub="RED precompilato", icon="key", color="blue"),
        left=dict(title="الكاف", value="CAF", sub="lettera + documento", icon="users", color="green"), gap=1.8),
   dict(k="doc", at="خود معاك الكارطا ديالك", box=DOCB, title="INPS · CAMPAGNA RED", rows=RED, focus=3, tag="03", done=[1, 2]),
   dict(k="map", view="north", pins=["Torino"], at="مثال من عندنا: الحاج أحمد", box=BIGMAP),
   P("وصلاتو الرسالة", ["elder", "clerk"], [(0, "صرحت قبل 1 مارس"), (1, "البانسيون كتبقى", "green")]),
   dict(k="map", **MED, route=["Torino", "Tanger", "plane"], at="إلى كان عندك شي مدخول من المغرب", box=BIGMAP),
   dict(k="chapter", num="02", title="الفائدة طلعات", at="الخبر التاني: الفائدة طلعات"),
   dict(k="big", at="يطلع الفوائد بربع نقطة", text="+0,25", sub="BCE · 17/12/2026"),
   dict(k="bars", at="الفائدة على الإيداع ولات", box=BAR, bars=[["الإيداع", 2.75, "2,75%"], ["الرئيسية", 2.90, "2,90%"], ["الهامشية", 3.15, "3,15%"]]),
   dict(k="text", at="والسبب حسب البنك", text="السبب: الطاقة · shock energetico"),
   P("أولا اللي عندو كريدي", ["man", "woman"], [(0, "الكريدي ديالي متغير"), (1, "القسط يقدر يطلع", "red")]),
   dict(k="big", at="تقريبا تلطاش حتى ربعطاش", text="13-14 €", sub="فالشهر · لكل 100.000 €"),
   dict(k="bars", at="مثال: كريدي ديال مية ألف", box=BAR, bars=[["100.000 € · 20", 12.76, "+12,76 €"], ["150.000 € · 25", 20.26, "+20,26 €"]]),
   dict(k="vs", at="أما اللي عندو فائدة ثابتة", box=WIDE,
        right=dict(title="المتغير", value="+", sub="variabile", icon="trending-up", color="red"),
        left=dict(title="الثابت", value="=", sub="fisso", icon="shield-check", color="green"), gap=1.6),
   dict(k="steps", at="حسب الكونطرا: كل شهر", box=WIDE, steps=[["كل شهر", "1"], ["كل 3 شهور", "3"], ["كل 6 شهور", "6"]], gap=1.2, check_after=99),
   dict(k="map", view="north", pins=["Brescia"], at="مثال آخر من عندنا، بالحساب: فاطمة", box=BIGMAP),
   P("ماشي كارثة، ولكن", ["hijab", "office"], [(0, "15,62 € زايدين"), (1, "حسبها فالميزانية", "gold")]),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · الفائدة القانونية الجديدة · والميزانية فمجلس الشيوخ", src=S_LEG, items=seq([
   dict(k="hub", at=0.3, box=HUBB, center=["home", "كريدي جديد"],
        items=[["building-bank", "3 بنوك", "blue"], ["file-text", "الورقة الأوروبية", "green"], ["calculator", "التكلفة", "gold"], ["x", "ما توقعش بالزربة", "red"]], gap=1.0),
   dict(k="chapter", num="03", title="الفائدة القانونية", at="وهنا كاين خبر تاني"),
   dict(k="vs", at="والفائدة القانونية غادي تطلع", box=WIDE,
        right=dict(title="2026", value="1,60%", sub="tasso legale", icon="calendar", color="blue"),
        left=dict(title="1/1/2027", value="3,40%", sub="D.M. 14/12/2026", icon="trending-up", color="red"), gap=1.8),
   dict(k="cards", at="هاد الفائدة كتستعمل فبزاف", box=WIDE, cols=3, cards=[["receipt-tax", "الرافيديمينتو", "ravvedimento"], ["home", "الضمانة ديال الكرا", "cauzione"], ["scale", "الديون", "ritardi"]], gap=1.6),
   P("ففيديو سابق، شرحنا", ["man", "woman"], [(0, "الضمانة ديالي"), (1, "عندك فوائد", "green")]),
   dict(k="bars", at="ضمانة ديال ألف وتمن مية", box=BAR, bars=[["2026", 28.8, "28,80 €"], ["2027", 61.2, "61,20 €"]]),
   dict(k="text", at="وكيفاش كتحسب إلى كان", text="جوج حسابات: أيام 2026 وأيام 2027"),
   dict(k="bars", at="ألف أورو على عام كامل", box=BAR, bars=[["1,60%", 16, "16 €"], ["3,40%", 34, "34 €"]]),
   P("إلى كنتي مكتري، شوف", ["hijab", "office"], [(0, "شنو كاين فالكونطرا؟"), (1, "شوف الفوائد", "gold")]),
   dict(k="chapter", num="04", title="الميزانية 2027", at="الخبر التالت: الميزانية"),
   dict(k="bars", at="بميتين وعشرة ديال الأصوات", box=BAR, bars=[["مع", 210, "210"], ["ضد", 139, "139"]]),
   dict(k="steps", at="اللجنة ديال الميزانية كتشتغل", box=WIDE, steps=[["اللجنة", "27/12"], ["القاعة", "28/12"], ["الثقة والتصويت", "29/12"], ["الاحتياط", "30/12"]], gap=1.4, check_after=99),
   P("وإلى بدل مجلس الشيوخ", ["man", "office"], [(0, "وإلى بدلو شي حاجة؟"), (1, "كترجع للنواب", "gold")]),
   dict(k="warn", text="باقي مشروع، ماشي قانون", at="إذن، حتى لدابا"),
   dict(k="hub", at="وشنو هو التصويت ديال الثقة؟", box=HUBB, center=["scale", "الثقة"],
        items=[["clock", "أسرع", "blue"], ["x", "بلا تعديلات", "red"], ["calendar", "قبل 31/12", "gold"], ["file-text", "الجريدة الرسمية", "green"]], gap=1.2),
   dict(k="calendar", at="وبعد التصويت الأخير، كيتنشر", box=WIDE, day=31, month=12, sub="آخر أجل · 2026"),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · شنو فالميزانية · والنصب باسم الإينبس", src=S_MAN, items=seq([
   dict(k="cards", at=0.3, box=WIDE, cols=2, cards=[["percentage", "الضريبة", "33%"], ["clock", "الكوطا 64", "64 + 39/38"], ["briefcase", "الفورفيتاريو", "100.000 €"], ["flame", "الليل والأعياد", "15%"]], gap=1.4),
   dict(k="bars", at="الشريحة ديال تلاتة وتلاتين", box=BAR, bars=[["دابا", 50000, "50.000 €"], ["المشروع", 55000, "55.000 €"]]),
   P("اللي كيشد ألف وخمس مية", ["worker", "office"], [(0, "1.500 € فالشهر"), (1, "ما كيتبدل والو", "red")]),
   dict(k="vs", at="ثانيا: الكوطا ستين وربعة", box=WIDE,
        right=dict(title="الرجال", value="64 · 39", sub="anni · contributi", icon="user", color="blue"),
        left=dict(title="العيالات", value="64 · 38", sub="anni · contributi", icon="user", color="green"), gap=1.6),
   dict(k="bars", at="ثالثا: اللي خدامين بالفورفيتاريو", box=BAR, bars=[["دابا", 85000, "85.000 €"], ["المشروع", 100000, "100.000 €"]]),
   dict(k="big", at="رابعا: ضريبة ديال خمسطاش", text="15%", sub="notturno · festivo · turni"),
   P("ونصيحة مهمة: ما تبني", ["man", "clerk"], [(0, "نستقال دابا؟"), (1, "تسنى الجريدة الرسمية", "red")]),
   dict(k="calendar", at="بونوس الماماوات ديال ألفين", box=WIDE, day=31, month=12, sub="bonus mamme 2026 · 60 €/mese"),
   P("إلى كنتي معنية وما درتيهش", ["hijab", "child"], [(0, "باقي 4 أيام"), (1, "دير الطلب دابا", "green")]),
   dict(k="chapter", num="05", title="النصب باسم الإينبس", at="الخبر الرابع: النصب"),
   dict(k="doc", at="الإيميل كيقول ليك", box=DOCB, title="EMAIL FALSA · «INPS-IT»", rows=["RIMBORSO 730,00 €", "ACCEDI ALL'AREA RISERVATA", "NUMERO CARTA · CVV", "CODICE OTP · SMS"], focus=0, tag="01", warn=[0]),
   dict(k="doc", at="من بعد، الرقم ديال الكارطا", box=DOCB, title="EMAIL FALSA · «INPS-IT»", rows=["RIMBORSO 730,00 €", "ACCEDI ALL'AREA RISERVATA", "NUMERO CARTA · CVV", "CODICE OTP · SMS"], focus=2, tag="02", warn=[0, 1, 2]),
   dict(k="doc", at="ومن بعد كيطلبو منك تقبل", box=DOCB, title="EMAIL FALSA · «INPS-IT»", rows=["RIMBORSO 730,00 €", "ACCEDI ALL'AREA RISERVATA", "NUMERO CARTA · CVV", "CODICE OTP · SMS"], focus=3, tag="03", warn=[0, 1, 2, 3]),
   dict(k="warn", text="شخص حقيقي كيتبعك من اللور", at="والخطير: كاين شخص"),
   dict(k="icons", at="كيفاش تعرف بلي الإيميل مزور؟", box=ICO, cols=3, items=[["mail", "العنوان ديال اللي صيفط", "blue"], ["clock", "الاستعجال", "red"], ["map-pin", "الرابط", "gold"]], gap=1.0),
   dict(k="map", view="south", pins=["Napoli"], at="ومثال من عندنا: خديجة", box=BIGMAP),
   P("كانت غادي تدخل الكارطا", ["woman", "man"], [(0, "730 أورو ليا؟"), (1, "ما تعطيش الكارطا", "red")]),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · قاعدة النصب · سيند · البانسيون 2027", src=S_TRU, items=seq([
   dict(k="vs", at=0.3, box=WIDE,
        right=dict(title="عمرها ما كتطلب", value="CVV · OTP", sub="carta · codici", icon="x", color="red"),
        left=dict(title="الموقع الرسمي", value="SPID", sub="inps.it · CIE", icon="shield-check", color="green"), gap=1.8),
   dict(k="text", at="وكاين حتى تطبيقات مزورة", text="التطبيق غير من المتجر الرسمي"),
   dict(k="steps", at="وإلى عطيتي المعلومات ديال الكارطا", box=WIDE, steps=[["عيط للبنك", "blocca"], ["حيد العمليات", "contesta"], ["بلغ", "segnala"]], gap=1.3, check_after=99),
   dict(k="chapter", num="05", title="سيند من يناير", at="وحاجة أخرى غادي تبدا فيناير"),
   dict(k="hub", at="عبر المنصة الرسمية ديال الإشعارات", box=HUBB, center=["mailbox", "SEND"],
        items=[["phone", "App IO", "blue"], ["mail", "PEC", "green"], ["file-text", "notifichedigitali", "gold"], ["mailbox", "رسالة مضمونة", "red"]], gap=1.0),
   P("والتنبيه بوحدو ماشي هو", ["elder", "girl"], [(0, "مسحت الميساج"), (1, "المشكل باقي", "red")]),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
   dict(k="chapter", num="06", title="البانسيون 2027", at="الخبر الخامس: البانسيون"),
   dict(k="vs", at="أولا العمر: من واحد يناير", box=WIDE,
        right=dict(title="العمر", value="67 + 1", sub="anni · mese", icon="calendar", color="blue"),
        left=dict(title="المساهمات", value="20", sub="anni minimo", icon="briefcase", color="green"), gap=1.6),
   dict(k="vs", at="ثانيا التاريخ: البانسيون", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="lunedì · Poste", icon="mail", color="gold"),
        left=dict(title="البنك", value="5/1", sub="martedì · banca", icon="building-bank", color="blue"), gap=1.6),
   dict(k="big", at="ثالثا الزيادة: الزيادة المؤقتة", text="+3,2%", sub="مؤقتة · 2027"),
   dict(k="bars", at="بانسيون ديال تمن مية أورو", box=BAR, bars=[["800 €", 25.6, "+25,60 €"], ["1.200 €", 38.4, "+38,40 €"], ["700 + 650 €", 43.2, "+43,20 €"]]),
   P("وعلاش كنقولو مؤقتة؟", ["elder", "woman"], [(0, "علاش مؤقتة؟"), (1, "كتصحح من بعد", "gold")]),
   dict(k="text", at="والزيادة كاملة غير للبانسيونات", text="كاملة حتى 4 × الحد الأدنى"),
   dict(k="icons", at="وبالنسبة للإشعارات الرقمية", box=ICO, cols=3, items=[["mail", "رسالة مضمونة", "blue"], ["map-pin", "فين تشدها", "gold"], ["users", "التوكيل", "green"]], gap=1.0),
   dict(k="map", view="italy", pins=["Roma", "Milano"], at="ولكن خاصو يكون العنوان", box=BIGMAP),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · بدلتي الدار؟ 15 يوم للكويستورا", src=S_DOM, items=seq([
   dict(k="steps", at=0.3, box=WIDE, steps=[["رجوع", "credito"], ["خصم", "gen · feb"], ["أقساط", "rate"]], gap=1.3, check_after=99),
   dict(k="chapter", num="07", title="بدلتي الدار؟ 15 يوم", at="والفصل السادس: بدلتي الدار؟"),
   P("هادا هو الموضوع اللي", ["man", "woman"], [(0, "رحلنا لدار جديدة"), (1, "والبيرميسو؟", "gold")]),
   dict(k="doc", at="القانون ديال الهجرة فإيطاليا", box=DOCB, title="D.LGS. 286/1998 · ART. 6", rows=DOM, focus=0, tag="01"),
   dict(k="map", view="north", pins=["Milano"], at="والمكتب ديال الريزيدينسا فالكوموني هو", box=BIGMAP),
   dict(k="doc", at="ثانيا: فغير هاد الحالة", box=DOCB, title="D.LGS. 286/1998 · ART. 6", rows=DOM, focus=1, tag="02", done=[0]),
   dict(k="vs", at="يعني إلى بدلتي الريزيدينسا", box=WIDE,
        right=dict(title="بدلتي الريزيدينسا", value="Comune", sub="avvisa la Questura", icon="building-bank", color="green"),
        left=dict(title="ما بدلتيهاش", value="15", sub="giorni · tu", icon="user", color="gold"), gap=1.8),
   dict(k="hub", at="حيت كل الرسائل ديال البيرميسو", box=HUBB, center=["mailbox", "العنوان"],
        items=[["mail", "الرسائل", "blue"], ["fingerprint", "البصمات", "gold"], ["file-certificate", "التجديد", "green"], ["calendar", "الموعد", "red"]], gap=1.0),
   dict(k="big", at="عندك عشرين يوم من نهار", text="20", sub="يوم · الريزيدينسا فالكوموني"),
   dict(k="icons", at="كتقدر دير الطلب أونلاين", box=ICO, cols=3, items=[["key", "ANPR · SPID", "blue"], ["building-store", "الشباك", "gold"], ["id", "نسخة البيرميسو", "green"]], gap=1.0),
   dict(k="steps", at="الكوموني كيسجل الطلب", box=WIDE, steps=[["التسجيل", "2"], ["التأكد", "45"], ["مقبول", "ok"]], gap=1.4, check_after=99),
   dict(k="map", view="north", pins=["Bergamo"], at="الحالة الأولى: يوسف", box=BIGMAP),
   dict(k="calendar", at="رحل لدار جديدة فنفس", box=WIDE, day=4, month=1, sub="trasloco · 2027"),
   P("صرح بالريزيدينسا أونلاين", ["worker", "clerk"], [(0, "صرحت نهار 10 يناير"), (1, "الأجل: 24 يناير", "green")]),
   dict(k="icons", at="ونصيحة أخرى ليوسف", box=ICO, cols=4, items=[["briefcase", "المعلم", "blue"], ["building-bank", "البنك", "green"], ["file-text", "الإينبس", "gold"], ["mail", "البوسطا", "red"]], gap=0.9),
   dict(k="cards", at="وعلاش الريزيدينسا مهمة", box=WIDE, cols=2, cards=[["file-certificate", "الإيزي", "ISEE"], ["users", "الأسينيو", "AUU"], ["id", "الجنسية", "10 anni"], ["car", "البيرمي", "1 anno"]], gap=1.2),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · 3 حالات · والمغرب: برنامج الشريف الإدريسي", src=S_DOM, items=seq([
   dict(k="map", view="north", pins=["Torino", "Milano"], at=0.3, box=BIGMAP),
   P("هنا الكوموني ما عندو ما يعلم", ["hijab", "clerk"], [(0, "ما بدلتش الريزيدينسا"), (1, "علمي الكويستورا", "gold")]),
   dict(k="calendar", at="فخمسطاش يوم، يعني حتى", box=WIDE, day=16, month=1, sub="Questura · 15 giorni"),
   dict(k="map", view="north", pins=["Bologna"], at="الحالة التالتة: كريم", box=BIGMAP),
   dict(k="steps", at="خاصو يدير بجوج", box=WIDE, steps=[["الريزيدينسا", "9/2"], ["الكويستورا", "indirizzo"], ["البصمات", "convocazione"]], gap=1.4, check_after=99),
   P("وكيفاش كتعلم الكويستورا؟", ["man", "office"], [(0, "فين نمشي؟"), (1, "شوف موقع الكويستورا", "gold")]),
   dict(k="map", **MED, route=["Casablanca", "Bologna", "plane"], at="وحاجة أخرى: إلى كنتي مستضيف", box=BIGMAP),
   dict(k="big", at="خاصو يصرح بالاستضافة فتمنية", text="48", sub="ساعة · ospitalità"),
   dict(k="chapter", num="07", title="الأخطاء", at="الأخطاء اللي خاصك تبعد"),
   dict(k="steps", at="أولا، تبدل الدار وتقول", box=WIDE, steps=[["الكوموني بوحدو؟", "no"], ["البوسطا القديمة", "no"], ["البنك والمعلم", "no"], ["البيرمي والجنسية", "!"]], gap=1.5, bad=True, check_after=99),
   P("السكوت هو اللي كيخسر", ["worker", "clerk"], [(0, "فاتني الموعد"), (1, "طلب موعد جديد", "green")]),
   dict(k="chapter", num="08", title="من المغرب", at="ومن المغرب: برنامج جديد"),
   dict(k="map", **MED, pins=["Rabat"], at="نهار سبعة دجنبر، وزارة", box=BIGMAP),
   dict(k="bars", at="الميزانية: ميتين مليون", box=BAR, bars=[["المجموع", 200, "200 MDH"], ["الطلب الأول", 100, "100 MDH"]]),
   dict(k="text", at="الطلبات عبر منصة رقمية", text="Masharie · masharie.cnrst.ma"),
   dict(k="hub", at="شكون يقدر يشارك؟", box=HUBB, center=["school", "المشروع"],
        items=[["school", "جامعة عمومية", "blue"], ["building-factory", "شركة · شريك", "gold"], ["world", "الكفاءات فالخارج", "green"], ["file-text", "منصة مشاريع", "red"]], gap=1.0),
   dict(k="cards", at="وكاين تلاتة ديال الأشكال", box=WIDE, cols=3, cards=[["users", "مشاريع كبيرة", "consorzio"], ["briefcase", "شراكة", "partenariato"], ["school", "ما بعد الدكتوراه", "post-doc"]], gap=1.4),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · المغرب · سؤال وجواب", src=S_MAR, items=seq([
   dict(k="icons", at=0.3, box=ICO, cols=4, items=[["droplet", "الما والفلاحة", "blue"], ["stethoscope", "الصحة", "green"], ["ship", "البحر", "gold"], ["bolt", "الطاقة", "red"]], gap=0.8),
   P("يعني إلى كنتي باحث", ["man", "woman"], [(0, "أنا مهندس فميلانو"), (1, "تواصل مع جامعة", "green")]),
   dict(k="big", at="الحد الأدنى ديال البانسيون فالمغرب", text="1.700 DH", sub="من 1/1/2027 · 5 سنين"),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="وإلى كنتي غادي تسافر للمغرب", box=BIGMAP),
   dict(k="chapter", num="09", title="سؤال وجواب", at="ودابا، سؤال وجواب"),
   P("السؤال الأول: ما وصلاتنيش", ["elder", "office"], [(0, "ما وصلاتني رسالة"), (1, "تسنى حتى 8 يناير", "gold")]),
   P("السؤال التاني: عندي بانسيون", ["woman", "clerk"], [(0, "بانسيون عادية؟"), (1, "شوف المساحة ديالك", "green")]),
   P("السؤال التالت: الكريدي ديالي", ["man", "office"], [(0, "الفائدة الثابتة؟"), (1, "ما كتبدلش", "green")]),
   P("السؤال الرابع: وصلني إيميل", ["hijab", "girl"], [(0, "730 أورو؟"), (1, "نصب، مسحو", "red")]),
   P("السؤال الخامس: الميزانية", ["worker", "clerk"], [(0, "تصوتات؟"), (1, "منتظرة 29/12", "gold")]),
   P("السؤال السادس: بدلت الدار", ["girl", "clerk"], [(0, "ما عنديش السبيد"), (1, "الشباك ديال الكوموني", "green")]),
   P("السؤال السابع: مول الدار", ["man", "elder"], [(0, "الفوائد ديال الضمانة؟"), (1, "حق ديالك", "green")]),
   P("السؤال التامن: واش البانسيون", ["elder", "woman"], [(0, "نفس النهار؟"), (1, "4 و5 يناير", "gold")]),
   dict(k="map", **MED, route=["Torino", "Casablanca", "plane"], at="السؤال التاسع: الوالد ديالي", box=BIGMAP),
   P("السؤال العاشر: واش الفيديو", ["woman", "office"], [(0, "الفيديو حقيقي؟"), (1, "غير بالكود QR", "green")]),
   P("السؤال الحادي عشر", ["hijab", "clerk"], [(0, "عندي الكارطا"), (1, "حتى نتي معنية", "gold")]),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_QA, items=seq([
   dict(k="head", text="الملخص فدقيقة", at=0.2),
   dict(k="rows", at="واحد: الريد", rows=[
     ("الريد", "785.000 · 1/3", "واحد: الريد"),
     ("الفائدة", "BCE 2,75%", "جوج: البنك المركزي"),
     ("الفائدة القانونية", "3,40%", "والفائدة القانونية كتطلع"),
     ("الميزانية", "29/12", "تلاتة: الميزانية"),
     ("النصب", "730 €", "ربعة: الإيميل"),
   ]),
   dict(k="rows", at="خمسة: البانسيون", rows=[
     ("البانسيون", "67 + 1 · 4-5/1", "خمسة: البانسيون"),
     ("الدار الجديدة", "20 · 15", "ستة: بدلتي الدار؟"),
     ("المغرب", "200 MDH · 1.700 DH", "سبعة: من المغرب"),
     ("الماماوات", "31/12", "وتمنية: بونوس"),
   ]),
   dict(k="steps", at="والتواريخ ديال الأيام الجاية", box=WIDE, steps=[["الميزانية", "28-29/12"], ["الماماوات", "31/12"], ["الإيزي الجديد", "1/1"], ["البانسيون", "4-5/1"]], gap=1.5, check_after=99),
   dict(k="steps", at="تمنية يناير، آخر أجل", box=WIDE, steps=[["رسائل الريد", "8/1"], ["آخر أجل الريد", "1/3"]], gap=1.5, check_after=99),
   dict(k="hub", at="وتلاتة ديال النصائح", box=HUBB, center=["clipboard-check", "3 نصائح"],
        items=[["mail", "البوسطا والتطبيق", "blue"], ["calculator", "القسط الجديد", "green"], ["calendar", "20 · 15", "gold"], ["users", "الوالدين", "red"]], gap=1.4),
   P("إلى بغيتي ترجع لهاد", ["elder", "man"], [(0, "سيفي الفيديو"), (1, "وصيفطو", "green")]),
   dict(k="cta", at="ابوني فالقناة، كل", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="text", at="ونفكركم: كل رقم", text="جوج مصادر لكل رقم · المصادر فالوصف"),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="وفالنشرة الجاية، غادي", box=BIGMAP),
   P("ونتا، واش وصلاتك", ["woman", "man"], [(0, "وصلاتك رسالة؟"), (1, "كتب لينا", "gold")]),
 ])),
]

THUMB = dict(
  title=[("عندك بانسيون من الإينبس؟", (236, 196, 96)), "صرح بالريد قبل 1 مارس", "والفائدة طلعات"],
  num="1/3", numsub="آخر أجل · 785.000 متقاعد",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
