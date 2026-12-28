import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-28.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-28-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-28-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_MAN = "Quotidiano.net 25/12/2026 · Dire 22/12 · Il Sole/ilsussidiario 23/12 · Il Post 22/12 · NON ancora legge"
S_DIS = "INPS msg 4115 del 9/12/2026 via DottrinaLavoro 10/12 · ilDiritto 18/12 · D.Lgs. 62/2024"
S_ASS = "INPS msg 4258 del 18/12/2026 via Edotto 21/12 · ilDiritto 22/12 · GU n. 274 del 24/11/2026 (+3,2%)"
S_GEN = "PMI.it 21/12/2026 · Money.it 26/12 · registro 24/12 (ISEE/ADI) · calcoli nostri"
S_SCA = "INPS (bonus mamme, nido) · Edotto (acconto IVA) · D.M. MEF 14/12/2026 (3,40%) · Milleproroghe 22/12"
S_ISE = "Min. Lavoro pagina ISEE · Fiscal Focus · Centro Fiscale · CGN/Fisco7 (immobili esteri)"
S_CIT = "Prefettura «Istruzioni cittadinanza» 2024 · Prefettura di Verona guida · Arletti Partners · esempi di fantasia"
S_MAR = "Le Matin 4/12 e 7/12/2026 · APA 8/12 · Hespress 3/12 · Le Matin 23/12 · Le360 24/12 · Office des Changes"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
CIT = ["RESIDENZA LEGALE IN ITALIA", "PERMESSO DI SOGGIORNO VALIDO", "REDDITO MIN 8.263,31 €/ANNO", "GIURAMENTO ENTRO 6 MESI"]
ASS = ["DOMANDA ONLINE · ASSEGNO SOCIALE", "CONTROLLO CONTRIBUTI (UNEX)", "TABELLA REDDITI INPS", "INVIO DOMANDA"]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · الميزانية 2027 فمجلس الشيوخ", src=S_MAN, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="الإثنين 28 دجنبر 2026"),
   P(0.6, ["man", "woman", "elder"], [(0, "شنو كيتبدل فيناير؟"), (1, "شوف النشرة", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["scale", "الميزانية", "Senato 29/12"], ["heart", "الإعاقة", "1/1/2027"], ["wallet", "الأسينيو سوسيالي", "4/1"],
     ["coin-euro", "فلوس يناير", "4-5/1"], ["calendar", "الآجال", "31/12"], ["id", "الجنسية", "giuramento"]], gap=1.6),
   dict(k="map", view="north", pins=["Brescia", "Torino"], at="وفالفصل السادس، غادي نشرحو", box=BIGMAP),
   dict(k="map", **MED, route=["Roma", "Rabat", "plane"], at="ومن المغرب: قانون المالية", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["file-text", "المصادر فالوصف", "green"], ["users", "الكومونتير", "blue"], ["shield-check", "أخبار مفيدة", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الميزانية 2027", at="الخبر الأول: الميزانية"),
   dict(k="bars", at="ميتين وعشرة صوتو", box=BAR, bars=[["نعم", 210, "210"], ["لا", 139, "139"]]),
   dict(k="map", view="italy", pins=["Roma"], at="دابا النص عند مجلس الشيوخ", box=BIGMAP),
   dict(k="steps", at="حسب البرنامج اللي نشرو", box=WIDE, steps=[["اللجنة", "27/12"], ["القاعة", "28/12"], ["الثقة والتصويت", "29/12"], ["الاحتياط", "30/12"]], gap=1.4, check_after=99),
   dict(k="warn", text="باقي ماشي قانون", at="يعني إلى دابا، الميزانية"),
   dict(k="bars", at="أولا الضريبة على الدخل", box=BAR, bars=[["2026", 50000, "50.000 €"], ["2027", 55000, "55.000 €"]]),
   P("تانيا، الشباب تحت تلاتين", ["girl", "worker"], [(0, "خدمت بكونطرا دايمة"), (1, "70% · 2027", "green")]),
   dict(k="vs", at="تالتا، الماماوات الخدامات", box=WIDE,
        right=dict(title="2026", value="60 €", sub="فالشهر", icon="heart", color="blue"),
        left=dict(title="2027", value="100 €", sub="مشروع", icon="heart", color="gold"), gap=1.4),
   dict(k="big", at="رابعا، المتقاعدين", text="300 €", sub="75 عام · pensione ≤ 28.000 €"),
   dict(k="hub", at="وخامسا، كوطا أربعة وستين", box=HUBB, center=["briefcase", "كوطا 64"],
        items=[["user", "64 عام", "blue"], ["calendar", "39 · 38 عام", "green"], ["calculator", "contributivo", "gold"], ["clock", "ماي 2027", "red"]], gap=1.0),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · الإعاقة من 1 يناير · والأسينيو سوسيالي", src=S_DIS, items=seq([
   dict(k="chapter", num="02", title="الإعاقة: النظام الجديد", at=0.3),
   dict(k="map", view="italy", pins=["Roma", "Milano", "Napoli"], at="غادي يولي فإيطاليا كاملة", box=BIGMAP),
   dict(k="vs", at="شنو كيتبدل؟ الطريق", box=WIDE,
        right=dict(title="قبل", value="2", sub="شهادة + طلب", icon="file-text", color="red"),
        left=dict(title="من 1/1", value="1", sub="certificato introduttivo", icon="stethoscope", color="green"), gap=1.6),
   dict(k="calendar", at="والمهم دابا: فالأقاليم", box=WIDE, day=31, month=12, sub="الشهادة القديمة · آخر أجل"),
   dict(k="big", at="يعني باقي ليك تلاتة", text="3", sub="أيام"),
   dict(k="map", view="north", pins=["Bergamo"], at="مثال من عندنا: فاطمة فبيرغامو", box=BIGMAP),
   P("إلى ما كملاتش الطلب", ["hijab", "clerk"], [(0, "الشهادة ديال بابا؟"), (1, "كمل قبل 31/12", "gold")]),
   dict(k="hub", at="شكون غادي يدير التقييم؟", box=HUBB, center=["users", "اللجنة"],
        items=[["stethoscope", "طبيب الإينبس", "blue"], ["stethoscope", "الرئيس", "green"], ["heart", "الجمعيات", "gold"], ["user", "نفسي · اجتماعي", "red"]], gap=0.9),
   dict(k="chapter", num="03", title="الأسينيو سوسيالي", at="الخبر التالت: الأسينيو"),
   dict(k="bars", at="فعام ألفين وستة وعشرين، المبلغ", box=BAR, bars=[["2026", 546.24, "546,24 €"], ["2027", 563.72, "563,72 €"]]),
   dict(k="big", at="والسن من يناير", text="67 + 1", sub="عام · شهر"),
   dict(k="doc", at="الجديد: الإينبس نشرات", box=DOCB, title="INPS · ASSEGNO SOCIALE", rows=ASS, focus=0, tag="01"),
   dict(k="doc", at="أولا، كيشوف واش عندك", box=DOCB, title="INPS · ASSEGNO SOCIALE", rows=ASS, focus=1, tag="02", done=[0]),
   dict(k="doc", at="تانيا، كيبين ليك جدول", box=DOCB, title="INPS · ASSEGNO SOCIALE", rows=ASS, focus=2, tag="03", done=[0, 1]),
   dict(k="icons", at="والنصيحة ديالنا: قبل ما تطلب", box=ICO, cols=4, items=[["file-text", "مداخيل إيطاليا", "blue"], ["world", "مداخيل برا", "green"], ["users", "الباترونا", "gold"], ["check", "عاد صيفط", "red"]], gap=0.9),
   dict(k="map", view="south", pins=["Napoli"], at="مثال: الحاجة زهرة", box=BIGMAP),
   P("ملي تعمر الطلب", ["elder", "office"], [(0, "شنو هاد الجدول؟"), (1, "سولي قبل", "green")]),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="04 · الفلوس ديال يناير", src=S_GEN, items=seq([
   dict(k="chapter", num="04", title="الفلوس ديال يناير", at=0.3),
   dict(k="vs", at="البانسيون ديال يناير كتخلص", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="الإثنين", icon="mailbox", color="gold"),
        left=dict(title="البنك", value="5/1", sub="التلاتا", icon="building-bank", color="blue"), gap=1.4),
   dict(k="big", at="وفيها الزيادة المؤقتة", text="3,2%", sub="rivalutazione provvisoria"),
   dict(k="bars", at="شحال هادي فالجيب؟", box=BAR, bars=[["600 €", 19.2, "19,20 €"], ["900 €", 28.8, "28,80 €"], ["1.300 €", 41.6, "41,60 €"]]),
   dict(k="text", at="هادو أرقام خام", text="lordo · conguaglio IRPEF"),
   dict(k="map", view="north", pins=["Torino"], at="مثال: الحاج أحمد فطورينو", box=BIGMAP),
   P("نهار ربعة يناير يقدر", ["elder", "clerk"], [(0, "المبلغ تبدل؟"), (1, "الزيادة والتسويات", "gold")]),
   dict(k="calendar", at="عاوتاني، الأدي", box=WIDE, day=15, month=1, sub="ADI · متوقع"),
   dict(k="calendar", at="والمهم: خاصك الإيزي الجديد", box=WIDE, day=29, month=1, sub="ISEE 2027 · CAF"),
   dict(k="hub", at="النازبي: ما عندهاش تاريخ", box=HUBB, center=["wallet", "النازبي"],
        items=[["calendar", "تاريخ ديالك", "blue"], ["briefcase", "خدمة صغيرة", "green"], ["file-text", "NASpI-Com", "gold"], ["clock", "31/1", "red"]], gap=1.0),
   dict(k="cards", at="إذن، فيناير عندك تلاتة", box=WIDE, cols=3, cards=[["wallet", "البانسيون", "4-5/1"], ["file-certificate", "الإيزي", "29/1"], ["file-text", "النازبي كوم", "31/1"]], gap=1.4),
   dict(k="map", view="north", pins=["Milano"], at="ومثال آخر: سعيد فميلانو", box=BIGMAP),
   P("قبل واحد وتلاتين يناير، خاصو", ["worker", "office"], [(0, "خدمت شي ساعات"), (1, "صرح بالمدخول", "green")]),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="05 · الآجال ديال آخر العام", src=S_SCA, items=seq([
   dict(k="chapter", num="05", title="آجال آخر العام", at=0.3),
   dict(k="big", at="باقي غير تلاتة", text="31/12", sub="3 أيام"),
   dict(k="bars", at="الأول: بونوس الماماوات", box=BAR, bars=[["فالشهر", 60, "60 €"], ["فالعام", 720, "720 €"]]),
   dict(k="icons", at="للماما الخدامة اللي عندها", box=ICO, cols=4, items=[["users", "جوج ولاد", "blue"], ["school", "الصغير تحت 10", "green"], ["coin-euro", "40.000 €", "gold"], ["x", "الكولف لا", "red"]], gap=0.9),
   dict(k="map", view="north", pins=["Brescia"], at="مثال: نادية فبريشا", box=BIGMAP),
   P("إلى ما طلباتش، عندها", ["woman", "girl"], [(0, "عندي جوج ولاد"), (1, "طلبي قبل 31/12", "gold")]),
   dict(k="big", at="التاني: البونوس ديال الكريش", text="3.600 €", sub="nido · ISEE ≤ 40.000"),
   dict(k="map", view="north", pins=["Torino"], at="مثال: سلمى فطورينو", box=BIGMAP),
   dict(k="vs", at="التالت: اللي عندهم البارتيتا", box=WIDE,
        right=dict(title="27/12", value="الأحد", sub="domenica", icon="calendar", color="red"),
        left=dict(title="28/12", value="اليوم", sub="acconto IVA", icon="receipt-tax", color="green"), gap=1.4),
   dict(k="calendar", at="الرابع: الكارطا ديال الكاغط", box=WIDE, day=31, month=12, sub="carta cartacea · 2027"),
   dict(k="bars", at="الخامس: من واحد يناير", box=BAR, bars=[["2026", 1.6, "1,60%"], ["2027", 3.4, "3,40%"]]),
   dict(k="bars", at="مثال: ضمانة ديال", box=BAR, bars=[["2026", 28.8, "28,80 €"], ["2027", 61.2, "61,20 €"]]),
   dict(k="calendar", at="السادس: اللي عندو كولف", box=WIDE, day=11, month=1, sub="contributi colf · ott-dic"),
   dict(k="hub", at="إذن، شوف هاد الليستة", box=HUBB, center=["clipboard-check", "قبل 31/12"],
        items=[["heart", "الماماوات", "blue"], ["school", "الكريش", "green"], ["receipt-tax", "الإيفا", "gold"], ["id", "الكارطا", "red"]], gap=1.0),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="06 · الإيزي 2027 من 1 يناير", src=S_ISE, items=seq([
   dict(k="chapter", num="06", title="الإيزي 2027", at=0.3),
   dict(k="cards", at="علاش مهم؟ حيت بزاف", box=WIDE, cols=3, cards=[["users", "الأسينيو أونيكو", "AUU"], ["wallet", "الأدي", "ADI"], ["bolt", "الضو والغاز", "bonus"], ["school", "الكريش", "nido"], ["home", "الكوموني", "servizi"], ["heart", "الماماوات", "bonus"]], gap=1.0),
   dict(k="vs", at="شنو كيدخل فالإيزي", box=WIDE,
        right=dict(title="المداخيل", value="2025", sub="redditi", icon="report-money", color="blue"),
        left=dict(title="الكونطو", value="31/12/2025", sub="patrimonio", icon="building-bank", color="gold"), gap=1.6),
   dict(k="icons", at="والأوراق اللي خاصك توجد", box=ICO, cols=4, items=[["id", "الوثائق", "blue"], ["file-text", "CU · 730", "green"], ["home", "الكرا · الدار", "gold"], ["car", "الطوموبيل", "red"]], gap=0.9),
   dict(k="map", **MED, route=["Bologna", "Nador", "plane"], at="والنقطة اللي كتهمنا بزاف", box=BIGMAP),
   dict(k="warn", text="الدار والكونطو فالمغرب: صرح بيهم", at="هادي ماشي اختيار"),
   dict(k="vs", at="جوج طرق: الدي إس أو", box=WIDE,
        right=dict(title="بوحدك", value="SPID", sub="precompilata", icon="key", color="blue"),
        left=dict(title="الكاف", value="CAF", sub="sportello", icon="users", color="green"), gap=1.6),
   dict(k="steps", at="والتواريخ: للأدي", box=WIDE, steps=[["الأدي", "31/1"], ["الأسينيو أونيكو", "28/2"], ["الفرق", "30/6"]], gap=1.4, check_after=99),
   dict(k="map", view="north", pins=["Bologna"], at="مثال من عندنا: يوسف فبولونيا", box=BIGMAP),
   P("يمشي للكاف فالأسبوع", ["man", "clerk"], [(0, "عندي دار فالناظور"), (1, "صرح بيها", "gold")]),
   dict(k="steps", at="والأخطاء اللي كنشوفوها", box=WIDE, steps=[["تسنى مارس", "no"], ["الصولد ديال اليوم", "no"], ["نسا المغرب", "no"], ["ما شافش", "no"]], gap=1.4, bad=True, check_after=99),
   P("وحاجة أخرى: إلى تبدلات", ["woman", "child"], [(0, "تزاد ليا ولد"), (1, "عاود الإيزي", "green")]),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="07 · كتسنى الجنسية؟ 3 شروط حتى للجورامينطو", src=S_CIT, items=seq([
   dict(k="chapter", num="07", title="كتسنى الجنسية؟", at=0.3),
   P("بزاف ديال الناس كيحسابو", ["man", "office"], [(0, "صيفطت الطلب، صافي؟"), (1, "لا، حتى الجورامينطو", "gold")]),
   dict(k="bars", at="والمدة ديال الجواب", box=BAR, bars=[["عادة", 24, "24 شهر"], ["الماكسيموم", 36, "36 شهر"]]),
   dict(k="doc", at="الشرط الأول: الإقامة", box=DOCB, title="CITTADINANZA · REQUISITI", rows=CIT, focus=0, tag="01"),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="وما تنقلش الريزيدينسا", box=BIGMAP),
   dict(k="doc", at="الشرط التاني: البيرميسو", box=DOCB, title="CITTADINANZA · REQUISITI", rows=CIT, focus=1, tag="02", done=[0]),
   dict(k="doc", at="الشرط التالت: المدخول", box=DOCB, title="CITTADINANZA · REQUISITI", rows=CIT, focus=2, tag="03", done=[0, 1]),
   dict(k="vs", at="الحد الأدنى هو تمنية", box=WIDE,
        right=dict(title="بوحدك", value="8.263 €", sub="≈ 689 € × 12", icon="user", color="blue"),
        left=dict(title="مع الزوجة", value="11.362 €", sub="≈ 947 € × 12", icon="users", color="green"), gap=1.6),
   dict(k="map", view="north", pins=["Brescia"], at="الحالة الأولى: رشيد", box=BIGMAP),
   dict(k="steps", at="الجواب عادة كيكون", box=WIDE, steps=[["الطلب", "3/2025"], ["الكيت", "19/2/2027"], ["البيرميسو", "20/5/2027"], ["الماكسيموم", "3/2028"]], gap=1.4, check_after=99),
   P("ما يقولش: الجنسية جاية", ["man", "clerk"], [(0, "ما محتاجش البيرميسو؟"), (1, "لا، محتاجو", "red")]),
   dict(k="map", view="north", pins=["Torino", "Milano"], at="الحالة التانية: نادية", box=BIGMAP),
   dict(k="hub", at="خاصها تدير الريزيدينسا", box=HUBB, center=["home", "الدار الجديدة"],
        items=[["home", "الكوموني · 20 يوم", "blue"], ["mail", "البريفيتورا · PEC", "green"], ["mailbox", "الرسائل", "gold"], ["id", "الجورامينطو", "red"]], gap=1.0),
   dict(k="map", view="north", pins=["Bologna"], at="الحالة التالتة: كريم", box=BIGMAP),
   P("واش النازبي كتحسب", ["worker", "office"], [(0, "النازبي كتحسب؟"), (1, "سول الباترونا", "gold")]),
   dict(k="big", at="وفي الأخير، ملي يجي القرار", text="6", sub="شهور للجورامينطو"),
   dict(k="big", at="وتعاود تخلص ميتين", text="266 €", sub="250 + 16"),
   dict(k="icons", at="وتلاتة ديال النصائح", box=ICO, cols=3, items=[["mail", "الإيميل والبيك", "blue"], ["file-text", "أوراق المدخول", "green"], ["plane", "السفر الطويل", "red"]], gap=1.0),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="08 · من المغرب: قانون المالية 2027", src=S_MAR, items=seq([
   dict(k="chapter", num="08", title="من المغرب", at=0.3),
   dict(k="map", **MED, pins=["Rabat"], at="الخبر الأول: قانون المالية", box=BIGMAP),
   dict(k="bars", at="مجلس المستشارين صوت", box=BAR, bars=[["نعم", 47, "47"], ["لا", 15, "15"]]),
   dict(k="bars", at="ومن بعد، مجلس النواب", box=BAR, bars=[["نعم", 191, "191"], ["لا", 128, "128"]]),
   dict(k="calendar", at="وكيدخل فالتطبيق", box=WIDE, day=1, month=1, sub="loi de finances 2027"),
   dict(k="cards", at="والتوقعات ديال الحكومة", box=WIDE, cols=2, cards=[["trending-up", "النمو", "3,7%"], ["chart-bar", "العجز", "3%"]], gap=1.4),
   P("واش فيه شي حاجة خاصة", ["man", "woman"], [(0, "شي حاجة للجالية؟"), (1, "ما لقينا والو", "gold")]),
   dict(k="big", at="الخبر التاني: البانسيون الصغيرة", text="1.700 DH", sub="من 1/1/2027"),
   P("وهادي كتهم بزاف", ["elder", "man"], [(0, "الواليد فالمغرب"), (1, "1.700 درهم", "green")]),
   dict(k="hub", at="الخبر التالت، تفكير", box=HUBB, center=["license", "إي رخصتي"],
        items=[["phone", "أونلاين", "blue"], ["id", "الهوية الرقمية", "green"], ["license", "نسخة", "gold"], ["calendar", "عام فإيطاليا", "red"]], gap=1.0),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="وكاين اللي غادي يسافر", box=BIGMAP),
   dict(k="vs", at="جوج نصائح: إلى البيرميسو", box=WIDE,
        right=dict(title="مباشرة", value="دغري", sub="Italia → Marocco", icon="plane", color="green"),
        left=dict(title="الطوموبيل", value="180", sub="يوم فالعام", icon="car", color="blue"), gap=1.4),
   dict(k="bars", at="وخبر آخر على الفلوس", box=BAR, bars=[["2025", 92.6, "92,6 MMDH"], ["2026", 103, "103 MMDH"]]),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="09 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="09", title="سؤال وجواب", at=0.3),
   P("السؤال الأول: طلبت الجنسية", ["man", "office"], [(0, "البيرميسو غادي يسالي"), (1, "جددو 90 يوم قبل", "gold")]),
   P("السؤال التاني: عندي الأسينيو", ["elder", "clerk"], [(0, "المراقبة كتهمني؟"), (1, "الطلبات الجديدة", "green")]),
   P("السؤال التالت: الطبيب دار", ["hijab", "office"], [(0, "شهادة الواليدة؟"), (1, "قبل 31/12", "red")]),
   P("السؤال الرابع: واش البونوس", ["woman", "clerk"], [(0, "100 أورو بدا؟"), (1, "مشروع 2027", "gold")]),
   P("السؤال الخامس: البانسيون ديالي", ["elder", "office"], [(0, "علاش ما جاتش؟"), (1, "البنك 5/1", "green")]),
   P("السؤال السادس: الواليد ديالي", ["man", "elder"], [(0, "تلت مية أورو؟"), (1, "باقي ماشي قانون", "gold")]),
   dict(k="map", **MED, route=["Bologna", "Nador", "plane"], at="السؤال السابع: عندي دار", box=BIGMAP),
   P("السؤال التامن: كنخدم", ["worker", "clerk"], [(0, "فاتني الأكونتو"), (1, "التسوية", "green")]),
   P("السؤال التاسع: واش الكارطا", ["girl", "office"], [(0, "الكارطا للمغرب؟"), (1, "الباسبور", "red")]),
   P("السؤال العاشر: كنشد النازبي", ["worker", "office"], [(0, "خاصني النازبي كوم؟"), (1, "إلى عندك مدخول", "gold")]),
   dict(k="map", view="north", pins=["Bergamo", "Milano"], at="السؤال الحداش", box=BIGMAP),
   dict(k="bars", at="السؤال التناش", box=BAR, bars=[["دابا", 700, "700 €"], ["يناير", 722.4, "722,40 €"]]),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="10 · الملخص والتواريخ", src=S_QA, items=seq([
   dict(k="head", text="الملخص فدقيقة", at=0.2),
   dict(k="rows", at="واحد: الميزانية", rows=[
     ("الميزانية", "29/12", "واحد: الميزانية"),
     ("الإعاقة", "31/12 · 1/1", "جوج: الإعاقة"),
     ("الأسينيو سوسيالي", "4/1 · 563,72 €", "تلاتة: الأسينيو"),
     ("البانسيون", "4-5/1 · 3,2%", "ربعة: الفلوس"),
   ]),
   dict(k="rows", at="خمسة: الآجال", rows=[
     ("الماماوات والكريش", "31/12", "خمسة: الآجال"),
     ("الإيزي", "1/1", "ستة: الإيزي"),
     ("الجنسية", "giuramento", "سبعة: الجنسية"),
     ("المغرب", "1.700 DH", "وتمنية: من المغرب"),
   ]),
   dict(k="steps", at="والتواريخ ديال الأيام الجاية", box=WIDE, steps=[["الميزانية", "29/12"], ["الآجال", "31/12"], ["الإيزي", "1/1"], ["البانسيون", "4-5/1"]], gap=1.5, check_after=99),
   dict(k="steps", at="حداش يناير، المساهمات", box=WIDE, steps=[["الكولف", "11/1"], ["الإيزي للأدي", "29/1"]], gap=1.5, check_after=99),
   dict(k="hub", at="وتلاتة ديال النصائح ديال", box=HUBB, center=["clipboard-check", "3 نصائح"],
        items=[["calendar", "الآجال", "blue"], ["file-text", "أوراق الإيزي", "green"], ["id", "البيرميسو", "gold"], ["users", "الواليدين", "red"]], gap=1.3),
   P("إلى بغيتي ترجع لهاد", ["elder", "man"], [(0, "سيفي الفيديو"), (1, "وصيفطو", "green")]),
   dict(k="cta", at="ابوني فالقناة، كل", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="وفالنشرة الجاية، غادي", box=BIGMAP),
   dict(k="text", at="ونفكركم: كل رقم", text="جوج مصادر لكل رقم · المصادر فالوصف"),
   P("ونتا، شنو اللي غادي", ["woman", "man"], [(0, "شنو غادي دير؟"), (1, "كتب لينا", "gold")]),
 ])),
]

THUMB = dict(
  title=[("كتسنى الجنسية الإيطالية؟", (236, 196, 96)), "3 شروط حتى للجورامينطو", "والميزانية فمجلس الشيوخ"],
  num="36", numsub="شهر الماكسيموم ديال الجواب",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
