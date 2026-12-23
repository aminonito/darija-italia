import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-23.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-23-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-23-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_SSN = "AUSL Modena · Fiscomania 10/11/2026 · BusinessOnline · Quotidiano Sanità · L. 213/2023 c. 240-241 · art. 34 TUI"
S_MAN = "Sky TG24 22/12 · Firenze Post 22/12 · Il Politico Web 23/12 · News Istruzione 22/12 · NON ancora legge"
S_MIL = "CdM n. 203 del 22/12/2026 · Redigo 23/12 · FiscoeTasse · Sky TG24 22/12 · Enac Informa · Lavoro e Diritti · Scuolainforma"
S_SCAD = "INPS · Enac Informa 22/12 · Centro Fiscale 22/12 · Fiscal Focus 10/12 · Min. Lavoro circ. 7185 · D.Lgs. 83/2026"
S_CASE = "Esempi di fantasia · AUSL Modena · Fiscomania · BusinessOnline · calcoli nostri"
S_MAR = "Medi1 · Le360 · Hespress 22/12 (DGM) · Médias24 15/12 · Aujourd'hui le Maroc (BAM) · Farnesina/Ambasciata Rabat · Bladi 10/12"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
SSN = ["ISCRIZIONE VOLONTARIA", "CONTRIBUTO MIN. 2.000 €", "1/1 - 31/12", "F24 · COD. 8846"]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · الصحة ديال الواليدين فوق 65", src=S_SSN, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="الأربعاء 23 دجنبر 2026"),
   P(0.6, ["elder", "man", "hijab"], [(0, "والطبيب بالمجان؟"), (1, "ماشي ديما", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["building-hospital", "صحة الواليدين", "2.000 €"], ["scale", "الميزانية", "210 نعم"], ["file-text", "التأجيلات", "22/12"],
     ["wallet", "البانسيون", "4-5/1"], ["calendar", "شنو كيسالي", "31/12"], ["world", "المغرب", "الجو والسفر"]], gap=2.0),
   dict(k="map", view="north", pins=["Bologna"], at="مثال عملي خطوة بخطوة", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["building-hospital", "الآ إس إل", "blue"], ["file-text", "المصادر", "green"], ["users", "الباترونا", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الصحة ديال الواليدين", at="الخبر الأول: الصحة"),
   dict(k="map", **MED, route=["Casablanca", "Bologna", "plane"], at="جابو الأب والأم", box=BIGMAP),
   P("وبزاف كيحسبو بلي", ["man", "elder"], [(0, "بحال الولاد؟"), (1, "لا، القاعدة مختالفة", "red")]),
   dict(k="calendar", at="من بعد خمسة نونبر", box=WIDE, day=5, month=11, sub="2008 · ricongiungimento"),
   dict(k="cards", at="عندهم جوج طرق", box=WIDE, cols=2, cards=[["building-hospital", "التسجيل الطوعي", "ISCRIZIONE SSN"], ["shield-check", "أسورانس خاصة", "POLIZZA"]], gap=2.0),
   dict(k="doc", at="شحال كيكلف التسجيل", box=DOCB, title="SSN · OVER 65", rows=SSN, focus=1, tag="MINIMO"),
   dict(k="big", at="حط حد أدنى", text="2.000 €", sub="فالعام · على الأقل"),
   dict(k="bars", at="سبعة ونص فالمية على", box=BAR, bars=[["حتى 20.658", 7.5, "7,5%"], ["فوق 20.658", 4, "4%"]]),
   dict(k="bars", at="إلى كان الدخل تلاتين", box=BAR, bars=[["الحساب", 1923, "1.923 €"], ["اللي كتخلص", 2000, "2.000 €"]]),
   dict(k="big", at="وإلى كان الدخل خمسة", text="2.523 €", sub="دخل 45.000 أورو"),
   dict(k="text", at="يعني الحد الأدنى كيتجاوز", text="الحد الأدنى كيتجاوز غير فوق 31.900 أورو ديال الدخل"),
   dict(k="doc", at="والنقطة اللي بزاف", box=DOCB, title="SSN · OVER 65", rows=SSN, focus=2, tag="ANNO SOLARE", done=[1]),
   dict(k="big", at="الألفين أورو كيغطيو غير", text="9", sub="أيام برك إلى خلصتي اليوم"),
   P("هادشي علاش الوقت", ["man", "office"], [(0, "نخلص دابا؟"), (1, "تسنا المثال", "gold")]),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · الميزانية 2027 دازت فمجلس النواب", src=S_MAN, items=seq([
   dict(k="chapter", num="02", title="الميزانية: مجلس النواب", at=0.2),
   dict(k="map", view="italy", pins=["Roma"], at="البارح فالليل", box=BIGMAP),
   dict(k="bars", at="ميتين وعشرة قالو", box=BAR, bars=[["نعم", 210, "210"], ["لا", 139, "139"]]),
   dict(k="steps", at="دابا النص مشى", box=WIDE, steps=[["الثقة", "21/12"], ["النواب", "22/12"], ["السيناتو", "آخر دجنبر"], ["الأجل", "31/12"]], gap=1.6, check_after=1),
   dict(k="calendar", at="وكتبدا تخدم من واحد", box=WIDE, day=1, month=1, sub="2027"),
   dict(k="warn", text="باقي ماشي قانون", at="يعني: باقي ماشي قانون"),
   dict(k="vs", at="نبداو بالضريبة على", box=WIDE,
        right=dict(title="دابا", value="43%", sub="50.000 - 55.000 €", icon="receipt-tax", color="red"),
        left=dict(title="فـ2027", value="33%", sub="solo 2027", icon="trending-down", color="green"), gap=2.0),
   P("يعني اللي الدخل ديالو", ["worker", "clerk"], [(0, "عندي 30 ألف"), (1, "ما كيتبدل والو", "gold")]),
   dict(k="cards", at="التانية: الشباب تحت", box=WIDE, cols=2, cards=[
     ["user", "تحت 30 عام", "under 30"], ["briefcase", "أول كونطرا دائمة", "2026 / 2027"]], gap=1.8),
   dict(k="big", at="غير على سبعين فالمية", text="70%", sub="من الصالير · حتى 40.000 أورو"),
   dict(k="chapter", num="02", title="الكوطا 64", at="التالتة: الكوطا"),
   dict(k="hub", at="شكون؟ اللي عندو ربعة", box=HUBB, center=["clock", "الكوطا 64"],
        items=[["user", "64 عام", "blue"], ["briefcase", "39 عام · الرجال", "gold"], ["heart", "38 عام · العيالات", "green"], ["calendar", "قبل 31/12/2026", "red"]], gap=1.2),
   dict(k="steps", at="الطلب للإينبس قبل", box=WIDE, steps=[["الشروط", "31/12/2026"], ["الطلب", "30/4"], ["البانسيون", "5/2027"]], gap=1.6, check_after=99),
   dict(k="map", view="north", pins=["Brescia"], at="مثال: كريم", box=BIGMAP),
   P("أما إلى كان ناقصو", ["man", "elder"], [(0, "ناقصني عام"), (1, "ما كتدخلش", "red")]),
   dict(k="bars", at="الرابعة: الزيادة ديال", box=BAR, bars=[["4-5 مرات · قبل", 85, "85%"], ["4-5 مرات · دابا", 90, "90%"], ["5-6 مرات · قبل", 53, "53%"], ["5-6 مرات · دابا", 60, "60%"]]),
   dict(k="icons", at="وكاين حوايج أخرى", box=ICO, cols=3, items=[["heart", "الماماوات 2027", "gold"], ["wallet", "الكارطا 300 أورو", "blue"], ["car", "البولو", "red"]], gap=1.2),
   dict(k="text", at="الجرائد ما متفقينش", text="التفاصيل مختالفة فالجرائد · نتسناو النص النهائي"),
   P("نصيحة وحدة: ما تبنيش", ["worker", "office"], [(0, "نستاقل دابا؟"), (1, "لا، تسنا القانون", "red")]),
   dict(k="map", view="north", pins=["Milano"], at="سير للباترونا يحسب", box=BIGMAP),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · التأجيلات والبانسيون ديال يناير", src=S_MIL, items=seq([
   dict(k="chapter", num="03", title="ديكري التأجيلات", at=0.2),
   dict(k="doc", at="كل عام فآخر دجنبر", box=DOCB, title="DL MILLEPROROGHE 2027", rows=["CdM n. 203 · 22/12", "GAZZETTA UFFICIALE", "60 GIORNI PARLAMENTO"], focus=0, tag="DECRETO-LEGGE"),
   dict(k="big", at="البرلمان عندو ستين", text="60", sub="يوم للبرلمان"),
   dict(k="hub", at="شنو فيه؟ فالمصادر", box=HUBB, center=["file-text", "التأجيلات"],
        items=[["id", "البيرميسو: والو", "green"], ["briefcase", "الفلوسي: والو", "green"], ["users", "الخدامة الأجانب: والو", "green"], ["building-factory", "الشركات", "gold"]], gap=1.2),
   dict(k="vs", at="الشركة اللي بغات تطلب", box=WIDE,
        right=dict(title="قبل", value="7", sub="giorni · CIGS", icon="clock", color="red"),
        left=dict(title="دابا", value="30", sub="giorni · CIGS", icon="calendar", color="green"), gap=1.8),
   dict(k="chapter", num="03", title="البانسيون ديال يناير", at="والخبر الرابع: البانسيون"),
   dict(k="calendar", at="واحد يناير جا نهار", box=WIDE, day=1, month=1, sub="venerdì · festivo"),
   dict(k="vs", at="نهار الاثنين ربعة", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="Poste", icon="mailbox", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="banche", icon="building-bank", color="blue"), gap=1.5),
   dict(k="big", at="ما تقدرش تشد كاش", text="1.000 €", sub="كاش فالبوسطا · ماكسيموم"),
   dict(k="big", at="الزيادة المؤقتة ديال", text="+3,2%", sub="provvisorio · 2027"),
   dict(k="bars", at="مثال: بانسيون ديال", box=BAR, bars=[["700 €", 722.4, "722,40 €"], ["1.000 €", 1032, "1.032 €"]]),
   dict(k="doc", at="تانيا، الحسابات ديال الضرائب", box=DOCB, title="CEDOLINO GENNAIO 2027", rows=["RIVALUTAZIONE 3,2%", "CONGUAGLIO IRPEF", "ADDIZIONALI"], focus=1, tag="CONGUAGLIO"),
   dict(k="vs", at="ولكن إلى كانت البانسيون ديالك حتى", box=WIDE,
        right=dict(title="العادة", value="1-2", sub="gennaio · febbraio", icon="calendar", color="red"),
        left=dict(title="حتى 18.000 أورو", value="11", sub="rate fino a novembre", icon="shield-check", color="green"), gap=1.8),
   P("مثال: الحاجة زهرة", ["elder", "clerk"], [(0, "خاصني نرجع 150"), (1, "مقسومين حتى نونبر", "green")]),
   dict(k="big", at="يعني تقريبا ربعطاش", text="≈ 14 €", sub="فالشهر"),
   dict(k="steps", at="وهادو التواريخ ديال الشهور", box=WIDE, steps=[["فبراير", "1/2"], ["مارس", "1/3"], ["أبريل", "1/4"], ["ماي", "3/5"], ["غشت", "2/8"]], gap=1.2, check_after=99),
   dict(k="text", at="ممكن يتبدلو إلى جابت", text="التواريخ ممكن يتبدلو مع الميزانية"),
   dict(k="map", view="north", pins=["Genova"], at="ما تخلعش", box=BIGMAP),
   P("شوف الكيدولينو فالسيت", ["elder", "office"], [(0, "ناقصة شوية؟"), (1, "شوف الكيدولينو", "gold")]),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · شنو كيسالي مع 31 دجنبر", src=S_SCAD, items=seq([
   dict(k="chapter", num="04", title="شنو كيسالي مع 31/12", at=0.2),
   dict(k="big", at="من هنا تمنية", text="8", sub="أيام"),
   dict(k="calendar", at="الأول: الإيزي ديال", box=WIDE, day=31, month=12, sub="ISEE scade"),
   dict(k="icons", at="وهاد الإيزي الجديد", box=ICO, cols=4, items=[["receipt", "مداخيل 2025", "blue"], ["building-bank", "الكونطو 31/12", "gold"], ["home", "الدار فالمغرب", "green"], ["users", "العائلة", "red"]], gap=1.2),
   dict(k="map", **MED, pins=["Bologna", "Nador"], at="وما تنساش الدار", box=BIGMAP),
   dict(k="vs", at="والأدي ديال دجنبر", box=WIDE,
        right=dict(title="العادة", value="27/12", sub="ricarica ADI", icon="calendar", color="blue"),
        left=dict(title="هاد العام", value="22-23/12", sub="anticipata", icon="credit-card", color="green"), gap=1.8),
   dict(k="steps", at="والأسينيو أونيكو؟", box=WIDE, steps=[["يناير وفبراير", "ISEE 2026"], ["الإيزي الجديد", "28/2"], ["كامل من مارس", "3/2027"], ["الفرق", "30/6"]], gap=1.6, check_after=99),
   dict(k="cards", at="التاني: البونوس ديال الماماوات", box=WIDE, cols=2, cards=[["heart", "60 أورو فالشهر", "bonus mamme 2026"], ["wallet", "حتى 720 أورو", "all'anno"]], gap=1.5),
   P("للماما اللي كتخدم", ["hijab", "child", "girl"], [(0, "عندي جوج ولاد"), (1, "الطلب حتى 31/12", "gold")]),
   dict(k="warn", text="الخدامات فالديور ما داخلينش", at="والخدامات فالديور"),
   dict(k="big", at="التالت: البونوس ديال الكريش", text="3.600 €", sub="فالعام · ماكسيموم"),
   dict(k="big", at="الرابع: الضريبة ديال خمسطاش", text="15%", sub="الليل · العطل · التورني"),
   dict(k="calendar", at="ومن بعد العيد", box=WIDE, day=11, month=1, sub="contributi colf"),
   dict(k="steps", at="والكليك داي ديال", box=WIDE, steps=[["الفلاحة", "12/1"], ["السياحة", "9/2"], ["غير موسمية", "16/2"], ["فالديور", "18/2"]], gap=1.5, check_after=99),
   P("ونفكركم: الطلب كيديرو", ["man", "office"], [(0, "نشري الكونطرا؟"), (1, "لا، نصب", "red")]),
   dict(k="calendar", at="والبيرميسو؟ دابا", box=WIDE, day=23, month=3, sub="oggi + 90 giorni"),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="وإلى كنتي غادي تسافر", box=BIGMAP),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · التسجيل الطوعي بالتفصيل", src=S_SSN, items=seq([
   dict(k="chapter", num="05", title="التسجيل الطوعي بالتفصيل", at=0.2),
   dict(k="hub", at="شكون اللي معني؟", box=HUBB, center=["user", "شكون؟"],
        items=[["users", "الأب ولا الأم", "blue"], ["calendar", "فوق 65 عام", "gold"], ["home", "التجمع العائلي", "green"], ["file-text", "بعد 5/11/2008", "red"]], gap=1.0),
   P("وإلى ما عرفتيش شنو", ["man", "elder"], [(0, "شنو السبب؟"), (1, "مكتوب فالبيرميسو", "green")]),
   dict(k="vs", at="وشكون اللي عندو التسجيل", box=WIDE,
        right=dict(title="الواليدين +65", value="2.000 €", sub="volontaria", icon="wallet", color="red"),
        left=dict(title="البيرميسو ديال الخدمة", value="0 أورو", sub="obbligatoria", icon="briefcase", color="green"), gap=2.0),
   dict(k="big", at="بحال الطلبة: سبع", text="700 €", sub="الطلبة"),
   dict(k="doc", at="شنو كيعطيك التسجيل", box=DOCB, title="SSN · OVER 65", rows=SSN, focus=0, tag="ACCESSO SSN"),
   dict(k="map", view="north", pins=["Modena"], at="فبعض الجهات", box=BIGMAP),
   dict(k="bars", at="يعني الأب والأم", box=BAR, bars=[["الأب", 2000, "2.000 €"], ["الأم", 2000, "2.000 €"], ["المجموع", 4000, "4.000 €"]]),
   P("ولهذا سول الآ إس إل ديالك", ["man", "doctor"], [(0, "جوج خلاصات؟"), (1, "سول الآ إس إل", "gold")]),
   dict(k="map", **MED, pins=["Khouribga"], at="عندو بانسيون من المغرب", box=BIGMAP),
   dict(k="doc", at="كيفاش كتخلص؟", box=DOCB, title="SSN · OVER 65", rows=SSN, focus=3, tag="F24", done=[0, 1, 2]),
   dict(k="steps", at="أول حاجة كتخلص", box=WIDE, steps=[["الخلاص", "F24"], ["الريسيفو", "RICEVUTA"], ["الآ إس إل", "ASL"]], gap=1.4, check_after=99),
   dict(k="icons", at="والوراق اللي خاصك؟", box=ICO, cols=4, items=[["id", "الكارطا", "blue"], ["file-text", "البيرميسو", "gold"], ["license", "الكود فيسكال", "green"], ["receipt", "الريسيفو", "red"]], gap=1.0),
   dict(k="text", at="وكل عام خاصك تعاود", text="كل عام · تسجيل جديد"),
   dict(k="chapter", num="05", title="الأسورانس الخاصة", at="والطريق التانية هي"),
   dict(k="cards", at="خاصها تغطي المرض", box=WIDE, cols=2, cards=[["stethoscope", "المرض", "malattia"], ["alert-triangle", "الحوادث", "infortunio"]], gap=1.4),
   dict(k="warn", text="الأسورانس ما كتدخلكش للصحة العمومية", at="ما كتدخلكش للسيستيم"),
   dict(k="icons", at="قبل ما توقع", box=ICO, cols=3, items=[["heart", "الأمراض اللي كانو", "red"], ["cash", "الحد ديال الفلوس", "gold"], ["building-hospital", "الخلاص مباشرة؟", "blue"]], gap=1.4),
   P("هادو أسئلة مهمة", ["elder", "woman"], [(0, "عندي سبعين عام"), (1, "قرا العقد مزيان", "gold")]),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: حسن والواليدين", src=S_CASE, items=seq([
   dict(k="chapter", num="06", title="مثال عملي: حسن", at=0.2),
   dict(k="map", view="north", pins=["Bologna"], at="خدام فبولونيا", box=BIGMAP),
   dict(k="map", **MED, route=["Khouribga", "Bologna", "plane"], at="بالتجمع العائلي من خريبكة", box=BIGMAP),
   P("الواليد عندو بانسيون", ["elder", "woman"], [(0, "بانسيون صغيرة"), (1, "وأنا والو", "gold")]),
   dict(k="bars", at="الحساب ديال الواليد", box=BAR, bars=[["الحساب", 180, "180 €"], ["اللي كيخلص", 2000, "2.000 €"]]),
   dict(k="big", at="يعني المجموع ربعة", text="4.000 €", sub="فالعام · تقريبا 333 أورو فالشهر"),
   dict(k="calendar", at="إمتى يخلص؟", box=WIDE, day=23, month=12, sub="9 giorni"),
   dict(k="vs", at="نحسبوها: ألفين", box=WIDE,
        right=dict(title="9 أيام", value="222 €", sub="al giorno", icon="alert-triangle", color="red"),
        left=dict(title="العام كامل", value="5,5 €", sub="al giorno", icon="calendar", color="green"), gap=2.0),
   dict(k="calendar", at="يخلص فبداية يناير", box=WIDE, day=1, month=1, sub="1/1 - 31/12/2027"),
   P("وإلى كانو محتاجين", ["man", "doctor"], [(0, "محتاجين الطبيب"), (1, "سير للآ إس إل", "gold")]),
   dict(k="steps", at="وهادي الخطوات ديال حسن", box=WIDE, steps=[["الكود فيسكال", "CF"], ["الدخل", "reddito"], ["الإف 24", "8846"], ["الآ إس إل", "ASL"], ["الطبيب", "medico"], ["كل عام", "1/2027"]], gap=1.8, check_after=99),
   dict(k="doc", at="الرابعة، يمشي", box=DOCB, title="SSN · OVER 65", rows=SSN, focus=3, tag="ASL BOLOGNA", done=[0, 1, 2]),
   dict(k="cards", at="وإلى قلب على أسورانس", box=WIDE, cols=3, cards=[["cash", "الثمن", "prezzo"], ["shield-check", "شنو كتغطي", "copertura"], ["heart", "الأمراض اللي كانو", "pregresse"]], gap=1.2),
   dict(k="text", at="حيت الثمن الرخيص", text="الرخيص بوحدو ما كافيش"),
   dict(k="icons", at="وشنو الأخطاء اللي", box=ICO, cols=4, items=[["x", "بالمجان؟", "red"], ["calendar", "فآخر العام", "red"], ["world", "بانسيون المغرب", "red"], ["users", "واحد لجوج", "red"]], gap=1.4),
   P("وفالأخير، حسن قرر", ["man", "hijab"], [(0, "نخلص فـ5 يناير"), (1, "وتذكير فالتيليفون", "green")]),
   dict(k="text", at="وإلى تبدل البيرميسو", text="بيرميسو جديد = سول الآ إس إل"),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب: الجو والسفر وبنك المغرب", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب", at=0.2),
   dict(k="map", **MED, route=["Genova", "Tanger", "ship"], at="غادي يسافرو للبلاد", box=BIGMAP),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], at="كانت معلنة على برد", box=BIGMAP),
   dict(k="bars", at="والحرارة الدنيا فالجبال", box=BAR, bars=[["الجبال", 4, "-2 / 4 °C"], ["البلايص الأخرى", 12, "6 / 12 °C"]]),
   dict(k="icons", at="النصيحة: قبل ما تخرج", box=ICO, cols=3, items=[["road", "الطريق ديال الجبال", "blue"], ["ship", "البابور", "gold"], ["clock", "النشرة الجوية", "green"]], gap=1.2),
   dict(k="big", at="مية وتمانين يوم", text="180", sub="يوم فالعام · الطوموبيل الإيطالية"),
   dict(k="chapter", num="07", title="الواليدين فالزيارة", at="الخبر التاني: الواليدين"),
   P("إلى بغيتي تجيبهم غير", ["elder", "hijab"], [(0, "جاين للزيارة"), (1, "الفيزا والأسورانس", "gold")]),
   dict(k="big", at="أسورانس صحية على الأقل", text="30.000 €", sub="أسورانس الفيزا · على الأقل"),
   dict(k="steps", at="والطلب كيتدار فالمركز", box=WIDE, steps=[["الموعد", "online"], ["الطلب", "6 أشهر قبل"], ["الأجل", "15 يوم قبل"]], gap=1.6, check_after=99),
   dict(k="chapter", num="07", title="بنك المغرب", at="الخبر التالت: البنك"),
   dict(k="big", at="خلا السعر الرئيسي", text="2,25%", sub="بنك المغرب · 15/12"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], at="هادشي كيهم اللي عندو كريدي", box=BIGMAP),
   dict(k="big", at="وصلات تقريبا مية وستطاش", text="116,8", sub="مليار درهم · 10 شهور"),
   dict(k="icons", at="قارن السعر والكوميسيون", box=ICO, cols=3, items=[["building-bank", "البنكة", "blue"], ["building-store", "الوكالة", "gold"], ["percentage", "الكوميسيون", "red"]], gap=1.2),
   dict(k="hub", at="والخبر الخامس: القنصليات", box=HUBB, center=["e-passport", "القنصلية"],
        items=[["calendar", "الموعد أونلاين", "green"], ["file-certificate", "الحالة المدنية", "blue"], ["fingerprint", "الفيش أونلاين", "gold"], ["user", "الباسبور بنفسك", "red"]], gap=1.2),
   dict(k="warn", text="أكثر من 6 شهور برا إيطاليا: مشكل فالتجديد", at="ما تبقاش برا إيطاليا"),
   dict(k="icons", at="ودير نسخة ديال الوراق", box=ICO, cols=4, items=[["e-passport", "الباسبور", "green"], ["file-text", "البيرميسو", "gold"], ["id", "الكارطا", "blue"], ["car", "الطوموبيل", "red"]], gap=1.0),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2),
   P("السؤال الأول، من يوسف", ["worker", "clerk"], [(0, "نخلص 2.000؟"), (1, "لا، بالمجان", "green")]),
   P("السؤال التاني، من خديجة", ["hijab", "doctor"], [(0, "دابا ولا يناير؟"), (1, "يناير أحسن", "gold")]),
   P("السؤال التالت، من رشيد", ["man", "clerk"], [(0, "بانسيون المغرب؟"), (1, "إيه، كتحسب", "gold")]),
   P("السؤال الرابع، من نادية", ["woman", "office"], [(0, "عندي 61 عام"), (1, "خاص 64", "red")]),
   P("السؤال الخامس، من الحاج", ["elder", "clerk"], [(0, "البانسيون ناقصة؟"), (1, "ممكن، مقسومة", "gold")]),
   dict(k="calendar", at="السؤال السادس، من سلمى", box=WIDE, day=31, month=12, sub="ISEE scade"),
   dict(k="map", **MED, route=["Casablanca", "Bologna", "plane"], at="السؤال السابع، من عمر", box=BIGMAP),
   P("السؤال التامن، من إيمان", ["girl", "office"], [(0, "كونطرا محدودة"), (1, "لا، غير الدائمة", "red")]),
   P("السؤال التاسع، من عبد الرحيم", ["man", "clerk"], [(0, "البيرميسو تبدل؟"), (1, "لا، 90 يوم", "green")]),
   P("السؤال العاشر، من عبد الله", ["elder", "hijab"], [(0, "الأدي ما وصلش"), (1, "شوف السيت", "gold")]),
   P("السؤال الحاداش، من حنان", ["woman", "child"], [(0, "فاتني الأجل؟"), (1, "باقي حتى 31/12", "green")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الخلاصة والتواريخ", src=S_QA, items=seq([
   dict(k="chapter", num="09", title="الخلاصة والتواريخ", at=0.2),
   dict(k="rows", at="الخبر الأول: الصحة", rows=[
     ("صحة الواليدين", "2.000 € · 1/1 - 31/12", "الخبر الأول: الصحة"),
     ("الميزانية", "210 · 31/12", "الخبر التاني: الميزانية"),
     ("التأجيلات", "CdM 22/12", "الخبر التالت: الديكري"),
     ("البانسيون", "4/1 · 5/1 · +3,2%", "الخبر الرابع: البانسيون"),
     ("31 دجنبر", "ISEE · bonus", "الخبر الخامس: واحد"),
     ("المغرب", "2,25% · 30.000 €", "ومن المغرب: البرد"),
   ]),
   P("وما تنساش: الأسورانس", ["man", "elder"], [(0, "جوج ديال الواليدين"), (1, "سول الآ إس إل", "gold")]),
   dict(k="steps", at="والتواريخ بالترتيب", box=WIDE, steps=[
     ["السيناتو", "31/12"], ["الإيزي", "31/12"], ["الصحة", "1/1"], ["البانسيون", "4/1"], ["الخدامة", "11/1"], ["الكليك داي", "12/1"]], gap=1.6, check_after=99),
   dict(k="steps", at="تمنية وعشرين فبراير", box=WIDE, steps=[["الأسينيو أونيكو", "28/2"], ["الكوطا 64", "30/4"]], gap=1.4, check_after=99),
   dict(k="hub", at="وتلاتة ديال النصائح", box=HUBB, center=["clipboard-check", "3 نصائح"],
        items=[["building-hospital", "سول الآ إس إل", "blue"], ["alert-triangle", "تسنا القانون", "red"], ["calendar", "كتب التواريخ", "green"], ["heart", "الواليدين", "gold"]], gap=1.5),
   P("إلى بغيتي ترجع", ["hijab", "man"], [(0, "سيفي الفيديو"), (1, "وصيفطو", "green")]),
   dict(k="cta", at="ابوني فالقناة، كل", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="calendar", at="وغدا، إن شاء الله", box=WIDE, day=24, month=12, sub="النشرة الجاية"),
   dict(k="text", at="ونفكركم: كل رقم", text="جوج مصادر لكل رقم · المصادر فالوصف"),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="ونتا، شنو أكثر", box=BIGMAP),
 ])),
]

THUMB = dict(
  title=[("جبتي الواليدين؟", (236, 196, 96)), "الصحة ديالهم ماشي بالمجان", "والميزانية دازت فمجلس النواب"],
  num="2.000 €", numsub="فالعام لكل واحد فوق 65",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
