import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-22.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-22-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-22-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_MON = "MIT/MIMIT 22/4/2026 · L'Automobile ACI 15/5/2026 · Money.it 16/7/2026 · Dueruote 17/7/2026"
S_MAN = "Sky TG24 22/12 · AGIMEG 21/12 · FIRSTonline 22/12 · L'Altra Notizia 21/12 · QuiFinanza 13/12 · Edotto 18/12 · NON ancora legge"
S_INPS = "INPS circ. 127 del 21/12/2026 · Edotto 22/12 · Redigo 22/12 · BCE 17/12 · calcoli nostri"
S_SOLDI = "TuttoLavoro24 21/12 · Centro Fiscale 22/12 · GU n. 274 del 24/11/2026 (+3,2%) · INPS (ISEE, assegno unico)"
S_SCAD = "INPS bonus mamme · L. 199/2025 · D.Lgs. 83/2026 · Min. Lavoro circ. 7185 · Reg. CE 261/2004 · registro 18-21/12"
S_CASE = "Esempi di fantasia · MIT · ACI · Money.it · Dueruote · calcoli nostri"
S_MAR = "Bladi 10/12 · Siliconvalley.ma 10/12 · Hespress 1/12 (Office des changes) · Alyaoum24 · finances.gov.ma 7/12 · Le360"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
POL = ["CONTRASSEGNO", "ASSICURAZIONE RC", "CASCO", "STRADE URBANE"]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · التروتينيت: البلاكة والأسورانس", src=S_MON, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="التلات 22 دجنبر 2026"),
   P(0.6, ["man", "hijab", "worker"], [(0, "عندي تروتينيت"), (1, "شنو خاصك؟", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["scooter-electric", "التروتينيت", "100-400 €"], ["scale", "الميزانية", "22/12"], ["percentage", "الإينبس", "4,90%"],
     ["wallet", "الفلوس", "يناير"], ["calendar", "شنو كيسالي", "31/12"], ["world", "المغرب", "القنصليات"]], gap=2.0),
   dict(k="map", view="north", pins=["Milano"], at="ومن بعد، مثال عملي", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["file-text", "المصادر", "green"], ["receipt-tax", "الكاف", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="التروتينيت الكهربائية", at="الخبر الأول: التروتينيت"),
   dict(k="map", view="north", pins=["Milano", "Torino", "Bologna"], at="خصوصا فالمدن الكبار", box=BIGMAP),
   dict(k="hub", at="ولكن بزاف ما عارفينش", box=HUBB, center=["scooter-electric", "التروتينيت"],
        items=[["sticker", "البلاكة", "gold"], ["shield-check", "الأسورانس", "blue"], ["helmet", "الكاسك", "green"], ["road", "الطريق", "red"]], gap=1.2),
   dict(k="doc", at="القاعدة الأولى هي البلاكة", box=DOCB, title="MONOPATTINO", rows=POL, focus=0, tag="01 · CONTRASSEGNO"),
   dict(k="calendar", at="هادي ولات واجبة على كل", box=WIDE, day=16, month=5, sub="contrassegno · 2026"),
   dict(k="steps", at="كتطلبها أونلاين", box=WIDE, steps=[["البورطال", "online"], ["السبيد", "SPID / CIE"], ["الكود فيسكال", "CF"], ["تلصقها", "visibile"]], gap=1.6, check_after=99),
   dict(k="doc", at="القاعدة التانية هي الأسورانس", box=DOCB, title="MONOPATTINO", rows=POL, focus=1, tag="02 · ASSICURAZIONE", done=[0]),
   dict(k="vs", at="كانت غادي تبدا فماي", box=WIDE,
        right=dict(title="كانت", value="16/5", sub="data prevista", icon="calendar", color="red"),
        left=dict(title="ولات", value="16/7", sub="assicurazione RC", icon="shield-check", color="green"), gap=2.2),
   dict(k="bars", at="والخطية؟ بلا بلاكة", box=BAR, bars=[["بلا بلاكة", 400, "100-400 €"], ["بلا أسورانس", 400, "100-400 €"], ["بلا جوج", 800, "200-800 €"]]),
   dict(k="doc", at="الكاسك ولا واجب", box=DOCB, title="MONOPATTINO", rows=POL, focus=2, tag="03 · CASCO", done=[0, 1]),
   P("وعلاش الأسورانس مهمة؟", ["man", "elder"], [(0, "ضربتي شي واحد؟"), (1, "الأسورانس كتخلص", "green")]),
   P("وإلى عندك ولد عندو تروتينيت", ["man", "child"], [(0, "التروتينيت ديالي"), (1, "الأسورانس باسمك", "gold")]),
   dict(k="cards", at="وشكون ما خاصوش يدير", box=WIDE, cols=2, cards=[["user", "التروتينيت ديالك", "contrassegno + RC"], ["phone", "ديال الكرا", "sharing"]], focus=1, focus_at=2.5),
   dict(k="doc", at="وفين تقدر تسوق؟", box=DOCB, title="MONOPATTINO", rows=POL, focus=3, tag="04 · STRADE URBANE", done=[0, 1, 2]),
   dict(k="vs", at="برا المدينة ممنوع", box=WIDE,
        right=dict(title="داخل المدينة", value="50 km/h", sub="strade urbane", icon="road", color="green"),
        left=dict(title="برا المدينة", value="X", sub="vietato", icon="x", color="red"), gap=1.0),
   P("وغادي نرجعو لهادشي", ["worker", "woman"], [(0, "فالمثال العملي"), (1, "خطوة بخطوة", "green")]),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · الميزانية 2027: الثقة والشباب", src=S_MAN, items=seq([
   dict(k="chapter", num="02", title="الميزانية ديال 2027", at=0.2),
   dict(k="map", view="italy", pins=["Roma"], at="البارح، الاثنين", box=BIGMAP),
   dict(k="bars", at="وخداتها: ميتين", box=BAR, bars=[["نعم", 216, "216"], ["لا", 134, "134"], ["ما صوتوش", 4, "4"]]),
   dict(k="hub", at="شنو معنى الثقة؟", box=HUBB, center=["scale", "الثقة"],
        items=[["file-text", "النص كيفما هو", "blue"], ["x", "بلا تبديلات", "red"], ["alert-triangle", "ولا الحكومة كتطيح", "gold"], ["users", "البرلمان", "green"]], gap=1.4),
   dict(k="steps", at="واليوم، التلات تنين", box=WIDE, steps=[["الثقة", "21/12"], ["التصويت", "22/12"], ["الشيوخ", "بعد العيد"], ["الأجل", "31/12"]], gap=1.8, check_after=1),
   dict(k="warn", text="باقي ماشي قانون", at="رد البال: حتى يتصوت"),
   dict(k="chapter", num="02", title="الشباب تحت 30 عام", at="أول حاجة، الشباب"),
   dict(k="cards", at="كاين إجراء جديد للشباب", box=WIDE, cols=2, cards=[
     ["user", "تحت 30 عام", "under 30"], ["briefcase", "أول كونطرا دائمة", "tempo indeterminato"],
     ["calendar", "2026 ولا 2027", "assunzione"], ["building-factory", "القطاع الخاص", "privati"]], gap=1.8),
   dict(k="vs", at="غير سبعين فالمية", box=WIDE,
        right=dict(title="فالضريبة", value="70%", sub="imponibile IRPEF", icon="receipt-tax", color="gold"),
        left=dict(title="بلا ضريبة", value="30%", sub="fino a 40.000 €", icon="pig-money", color="green"), gap=2.0),
   dict(k="vs", at="وهاد الإجراء جا بلاصة", box=WIDE,
        right=dict(title="المشروع الأول", value="1%", sub="sugli aumenti", icon="file-text", color="red"),
        left=dict(title="دابا", value="30%", sub="meno imponibile", icon="check", color="green"), gap=1.8),
   P("مثال من عندنا: ياسين", ["man", "office"], [(0, "أول كونطرا دائمة"), (1, "شحال كنربح؟", "gold")]),
   dict(k="map", view="north", pins=["Bergamo"], at="خدام فبيرغامو", box=BIGMAP),
   dict(k="bars", at="الضريبة الخام بلا", box=BAR, bars=[["بلا الإجراء", 5750, "5.750 €"], ["مع الإجراء", 4025, "4.025 €"]]),
   dict(k="big", at="الفرق: ألف", text="1.725 €", sub="فالعام · قبل التخفيضات"),
   dict(k="bars", at="ومثال تاني: كريم", box=BAR, bars=[["25.000 €", 1725, "1.725 €"], ["30.000 €", 2270, "2.270 €"], ["40.000 €", 3960, "3.960 €"]]),
   dict(k="text", at="هادو حسابات خام", text="حسابات خام · الرقم الحقيقي فالبوسطا باي"),
   P("وشي حاجة مهمة", ["hijab", "clerk"], [(0, "والجنسية؟"), (1, "ما كاين شرط فالمصادر", "green")]),
   P("وعلاش هاد الخبر مهم", ["student", "girl"], [(0, "أول خدمة ديالي"), (1, "رد البال للحد", "gold")]),
   dict(k="icons", at="شنو كاين أخرى فالنص؟", box=ICO, cols=3, items=[["clock", "الكوطا 64", "blue"], ["heart", "الماماوات", "green"], ["users", "الولادة", "gold"]], gap=1.4),
   dict(k="text", at="حنا ما كنعطيوش الرأي", text="ما كنعطيوش الرأي فالسياسة · غير شنو كيبدل فجيبك"),
   dict(k="calendar", at="والنتيجة ديال التصويت", box=WIDE, day=23, month=12, sub="النشرة الجاية"),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · الإينبس: الفوائد الجداد", src=S_INPS, items=seq([
   dict(k="chapter", num="03", title="الإينبس والفوائد", at=0.2),
   dict(k="vs", at="البنك المركزي الأوروبي", box=WIDE,
        right=dict(title="قبل", value="2,65%", sub="BCE", icon="building-bank", color="blue"),
        left=dict(title="من 23/12", value="2,90%", sub="BCE", icon="trending-up", color="red"), gap=2.0),
   dict(k="doc", at="ودابا، الإينبس خرج", box=DOCB, title="CIRCOLARE INPS 127", rows=["DILAZIONE", "SANZIONI CIVILI", "RAVVEDIMENTO"], focus=0, tag="21/12/2026"),
   dict(k="big", at="أولا، إلى طلبتي تقسيط", text="4,90%", sub="التقسيط · فالعام"),
   dict(k="big", at="تانيا، إلى ما خلصتيش", text="8,40%", sub="العقوبة · فالعام"),
   dict(k="big", at="تالتا، إلى صلحتي", text="2,90%", sub="إلى صلحتي فـ120 يوم"),
   dict(k="bars", at="مثال من عندنا: خلي نقولو", box=BAR, bars=[["العقوبة", 84, "84 €"], ["التقسيط", 49, "49 €"]]),
   dict(k="big", at="وإلى كانو ألفين", text="168 €", sub="على 2.000 € · عام"),
   dict(k="warn", text="كل ما تعطلتي، كل ما غلا", at="الحسابات الحقيقية كيديرها"),
   dict(k="hub", at="شكون كيهمو هادشي؟", box=HUBB, center=["building-bank", "الإينبس"],
        items=[["briefcase", "المعلمين", "blue"], ["receipt", "البارتيتا إيفا", "gold"], ["building-store", "الكوميرسانتي", "green"], ["tool", "الأرتيجانا", "red"]], gap=1.0),
   P("والعائلات اللي عندهم خدامة", ["elder", "hijab"], [(0, "والخدامة فالدار؟"), (1, "سول الباترونا", "gold")]),
   dict(k="calendar", at="وعندنا تاريخ قريب", box=WIDE, day=11, month=1, sub="contributi colf · ott-dic"),
   dict(k="big", at="يعني من اليوم، عندك عشرين", text="20", sub="يوم"),
   dict(k="vs", at="والكريدي ديال الدار؟", box=WIDE,
        right=dict(title="متغيرة", value="+", sub="tasso variabile", icon="trending-up", color="red"),
        left=dict(title="ثابتة", value="=", sub="tasso fisso", icon="home", color="green"), gap=2.0),
   P("وإلى عندك ديون مع الإينبس", ["man", "clerk"], [(0, "جاتني رسالة"), (1, "قراها دابا", "red")]),
   dict(k="steps", at="وكيفاش تعرف واش عليك", box=WIDE, steps=[["الموقع", "INPS"], ["السبيد", "SPID / CIE"], ["الوضعية", "debiti"]], gap=1.6, check_after=99),
   dict(k="map", view="north", pins=["Padova"], at="مثال: عبد الحق", box=BIGMAP),
   dict(k="vs", at="إلى خلصهم دابا", box=WIDE,
        right=dict(title="دابا", value="2,90%", sub="ravvedimento", icon="check", color="green"),
        left=dict(title="من بعد", value="8,40%", sub="sanzione", icon="alert-triangle", color="red"), gap=2.0),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · الفلوس: الأدي والبانسيون ديال يناير", src=S_SOLDI, items=seq([
   dict(k="chapter", num="04", title="فلوس آخر العام ويناير", at=0.2),
   dict(k="cards", at="نبداو بالأدي", box=WIDE, cols=3, cards=[["credit-card", "الأدي", "22-23/12"], ["wallet", "البانسيون", "4-5/1"], ["file-text", "الإيزي", "31/12"]], focus=0, focus_at=2.5),
   dict(k="vs", at="بدل سبعة وعشرين دجنبر", box=WIDE,
        right=dict(title="العادة", value="27/12", sub="ricarica ADI", icon="calendar", color="blue"),
        left=dict(title="هاد العام", value="22-23/12", sub="anticipata", icon="credit-card", color="green"), gap=1.8),
   dict(k="map", view="south", pins=["Napoli"], at="مثال: مينة فنابولي", box=BIGMAP),
   P("وما تنساش: الكارطا", ["hijab", "clerk"], [(0, "نخدمها فالمغرب؟"), (1, "لا، غير فإيطاليا", "red")]),
   dict(k="calendar", at="ودابا البانسيون ديال يناير", box=WIDE, day=1, month=1, sub="venerdì · festivo"),
   dict(k="vs", at="حسب القاعدة ديال القانون", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="Poste · stima", icon="mailbox", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="banche · stima", icon="building-bank", color="blue"), gap=1.5),
   dict(k="text", at="هادو تواريخ متوقعة", text="تواريخ متوقعة · الكالاندريي الرسمي ما زال"),
   dict(k="map", view="north", pins=["Brescia"], at="مثال: الحاج محمد", box=BIGMAP),
   dict(k="bars", at="من يناير، غادي تولي", box=BAR, bars=[["2026", 700, "700 €"], ["2027", 722.4, "722 €"]]),
   dict(k="text", at="والزيادة كاملة كتكون", text="+3,2% provvisorio · pieno sulle pensioni basse"),
   dict(k="calendar", at="والأسينيو أونيكو ديال الولاد", box=WIDE, day=31, month=12, sub="ISEE scade"),
   dict(k="steps", at="من واحد يناير، دير", box=WIDE, steps=[["الإيزي الجديد", "1/1"], ["قبل آخر فبراير", "28/2"], ["كامل من مارس", "3/2027"]], gap=1.8, check_after=99),
   dict(k="icons", at="وشنو كيدخل فالإيزي", box=ICO, cols=4, items=[["receipt", "مداخيل 2025", "blue"], ["building-bank", "الكونطو 31/12", "gold"], ["key", "الكرا", "green"], ["users", "العائلة", "red"]], gap=1.2),
   dict(k="map", **MED, pins=["Bologna", "Nador"], at="وما تنساش: الدار ولا الطرف", box=BIGMAP),
   P("مثال: حسن فبولونيا", ["man", "office"], [(0, "الدار فالناظور"), (1, "كتبها فالإيزي", "green")]),
   dict(k="doc", at="والصالير ديال دجنبر؟", box=DOCB, title="BUSTA PAGA DICEMBRE", rows=["TREDICESIMA", "CONGUAGLIO IRPEF", "NETTO"], focus=1, tag="CONGUAGLIO"),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · شنو كيسالي مع آخر العام", src=S_SCAD, items=seq([
   dict(k="chapter", num="05", title="شنو كيسالي مع 31/12", at=0.2),
   dict(k="big", at="بقاو تسعة ديال", text="9", sub="أيام فهاد العام"),
   dict(k="cards", at="أولا، البونوس ديال الماماوات", box=WIDE, cols=2, cards=[["heart", "60 أورو فالشهر", "bonus mamme 2026"], ["wallet", "حتى 720 أورو", "all'anno"]], gap=1.5),
   P("هادا للماما اللي خدامة", ["hijab", "child", "girl"], [(0, "عندي جوج ولاد"), (1, "الطلب حتى 31/12", "gold")]),
   dict(k="warn", text="الخدامات فالديور ما داخلينش", at="والخدامات فالديور"),
   dict(k="vs", at="والبونوس ديال ألفين وسبعة", box=WIDE,
        right=dict(title="2026", value="60 €", sub="legge", icon="check", color="green"),
        left=dict(title="2027", value="100 €", sub="NON ancora legge", icon="alert-triangle", color="gold"), gap=1.8),
   dict(k="big", at="تانيا، الضريبة ديال خمسطاش", text="15%", sub="الليل · العطل · التورني"),
   dict(k="calendar", at="رابعا، البيرميسو", box=WIDE, day=22, month=3, sub="oggi + 90 giorni"),
   P("يعني إلى البيرميسو ديالك", ["worker", "clerk"], [(0, "كيسالي فمارس"), (1, "جدد دابا", "red")]),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="خامسا، السفر للمغرب", box=BIGMAP),
   dict(k="icons", at="ودي معاك الباسبور", box=ICO, cols=3, items=[["e-passport", "الباسبور", "green"], ["id", "البيرميسو القديم", "blue"], ["receipt", "الريسيفوتا", "gold"]], gap=1.0),
   dict(k="warn", text="أكثر من 6 شهور برا إيطاليا: مشكل فالتجديد", at="وإلى بقيتي بزاف فالمغرب"),
   dict(k="big", at="سادسا، الطوموبيل", text="180", sub="يوم فالعام"),
   dict(k="steps", at="سابعا، الديكري فلوسي", box=WIDE, steps=[["الفلاحة", "12/1"], ["السياحة", "9/2"], ["غير موسمية", "16/2"], ["فالديور", "18/2"]], gap=1.5, check_after=99),
   P("والطلب كيديرو المعلم", ["man", "office"], [(0, "نشري الكونطرا؟"), (1, "لا، نصب", "red")]),
   dict(k="map", view="italy", pins=["Milano", "Roma"], route=["Milano", "Roma", "train"], at="وإلى غادي تسافر بالتران", box=BIGMAP),
   dict(k="bars", at="عندك الحق فخمسة وعشرين", box=BAR, bars=[["1 ساعة", 25, "25%"], ["2 سوايع", 50, "50%"]]),
   dict(k="big", at="ووصلتي متعطل تلاتة", text="3", sub="سوايع ديال التعطال"),
   dict(k="calendar", at="وتامنا، الخدامة فالدار", box=WIDE, day=11, month=1, sub="contributi colf"),
   dict(k="text", at="كتب هاد التواريخ", text="كتب التواريخ فالتيليفون"),
   P("وإلى عندك شي سؤال", ["elder", "clerk"], [(0, "الباترونا مسدودة؟"), (1, "سير قبل 25/12", "gold")]),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: يوسف والتروتينيت", src=S_CASE, items=seq([
   dict(k="chapter", num="06", title="مثال عملي: يوسف", at=0.2),
   dict(k="map", view="north", pins=["Milano"], at="ساكن فميلانو", box=BIGMAP),
   P("كل نهار كيمشي بالتروتينيت", ["worker", "man"], [(0, "التروتينيت ديالي"), (1, "شنو خاصك تدير؟", "gold")]),
   dict(k="steps", at="الخطوة الأولى: يشوف", box=WIDE, steps=[["مطابق", "1"], ["البلاكة", "2"], ["الأسورانس", "3"], ["الكاسك", "4"], ["الطريق", "5"], ["الباركينغ", "6"]], gap=0.8, check_after=0),
   dict(k="icons", at="خاص الفرانات", box=ICO, cols=3, items=[["tool", "الفرانات", "blue"], ["bolt", "الإشارات", "gold"], ["flame", "الضو", "green"]], gap=1.2),
   dict(k="big", at="الخطية من ميتين حتى", text="200-800 €", sub="تروتينيت ماشي مطابق"),
   dict(k="steps", at="الخطوة التانية: البلاكة", box=WIDE, steps=[["البورطال", "online"], ["الطلب", "SPID"], ["الخلاص", "online"], ["تلصقها", "OK"]], gap=1.4, check_after=99),
   dict(k="cards", at="الخطوة التالتة: الأسورانس", box=WIDE, cols=3, cards=[["shield-check", "الشركة 1", "preventivo"], ["shield-check", "الشركة 2", "preventivo"], ["shield-check", "الشركة 3", "preventivo"]], gap=1.0),
   dict(k="warn", text="قارن وقرا شنو كتغطي", at="إذن، ما تشريش"),
   dict(k="hub", at="الخطوة الرابعة: الكاسك", box=HUBB, center=["helmet", "الكاسك"],
        items=[["check", "مطابق", "green"], ["clock", "ديما", "blue"], ["users", "كل الأعمار", "gold"], ["shield-check", "السلامة", "red"]], gap=1.0),
   dict(k="vs", at="الخطوة الخامسة: الطريق", box=WIDE,
        right=dict(title="مسموح", value="50 km/h", sub="urbane · ciclabili", icon="road", color="green"),
        left=dict(title="ممنوع", value="X", sub="extraurbane", icon="x", color="red"), gap=1.6),
   dict(k="icons", at="وفالتروطوار، خاصو ينزل", box=ICO, cols=3, items=[["user", "بيدو فالتروطوار", "blue"], ["users", "بلا راكب", "red"], ["id", "من 14 عام", "gold"]], gap=1.6),
   dict(k="icons", at="الخطوة السادسة: الباركينغ", box=ICO, cols=2, items=[["parking", "بلايص البشكليطات", "green"], ["map-pin", "اللي حددها الكوموني", "blue"]], gap=1.4),
   dict(k="bars", at="دابا نحسبو", box=BAR, bars=[["أقل شي", 200, "200 €"], ["أكثر شي", 800, "800 €"], ["مع ماشي مطابق", 1600, "1.600 €"]]),
   dict(k="text", at="وشي حاجة مزيانة تعرفها", text="الأسورانس: الخطية نعم · الحجز لا (دابا)"),
   dict(k="map", view="north", pins=["Torino"], at="ودابا فاطمة", box=BIGMAP),
   P("وكتستعمل التروتينيت ديال الكرا", ["hijab", "worker"], [(0, "خاصني الأسورانس؟"), (1, "غير الكاسك", "green")]),
   dict(k="icons", at="الأخطاء اللي خاصك", box=ICO, cols=4, items=[["x", "بلا قانون", "red"], ["sticker", "بلاكة مخبعة", "red"], ["file-text", "بلا قراية", "red"], ["road", "برا المدينة", "red"]], gap=1.2),
   dict(k="doc", at="ودابا، الوراق", box=DOCB, title="MONOPATTINO", rows=POL, focus=1, tag="DOCUMENTI", done=[0, 1, 2, 3]),
   P("وإلى كنتي نتا الواليد", ["man", "child"], [(0, "ولدي عندو 15 عام"), (1, "شري ليه كاسك", "green")]),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب: القنصليات والتحويلات", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب", at=0.2),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], at="الخبر الأول: القنصليات", box=BIGMAP),
   dict(k="big", at="قالت بلي خمسة وتمانين", text="85%", sub="وثائق الحالة المدنية رقمية"),
   dict(k="map", **MED, pins=["Milano"], at="شنو معنى هادشي لينا", box=BIGMAP),
   dict(k="steps", at="كتصاوب الحساب", box=WIDE, steps=[["الحساب", "1"], ["الخدمة", "2"], ["الوراق", "3"], ["الموعد", "4"]], gap=1.0, check_after=99),
   dict(k="warn", text="الرقمنة ماشي كلشي فدقيقة", at="ولكن رد البال: الرقمنة"),
   P("والباسبور البيومتري؟", ["girl", "clerk"], [(0, "نجدد أونلاين؟"), (1, "الحضور بنفسك", "gold")]),
   dict(k="hub", at="النصيحة ديالنا: إلى باغي", box=HUBB, center=["e-passport", "قبل الصيف"],
        items=[["calendar", "الموعد دابا", "green"], ["id", "الكارطا", "blue"], ["clock", "شوف التاريخ", "gold"], ["file-text", "الوراق", "red"]], gap=1.2),
   dict(k="icons", at="والوثائق ديال الحالة المدنية", box=ICO, cols=2, items=[["file-certificate", "تزاد فالمغرب: أونلاين", "green"], ["heart", "تزاد فإيطاليا: القنصلية", "blue"]], gap=1.8),
   dict(k="chapter", num="07", title="التحويلات", at="الخبر التاني: التحويلات"),
   dict(k="bars", at="فنفس الوقت ديال العام", box=BAR, bars=[["2025", 103.18, "103,2 mld DH"], ["2026", 116.8, "116,8 mld DH"]]),
   dict(k="big", at="يعني زادت تقريبا", text="13%", sub="زيادة · حتى أكتوبر"),
   dict(k="map", **MED, route=["Torino", "Casablanca", "plane"], at="وهادا كيبين شحال", box=BIGMAP),
   dict(k="icons", at="قارن الثمن والسعر", box=ICO, cols=3, items=[["cash", "الثمن", "gold"], ["percentage", "السعر", "blue"], ["receipt", "الكوميسيون", "red"]], gap=1.2),
   dict(k="chapter", num="07", title="قانون المالية 2027", at="الخبر التالت: قانون المالية"),
   dict(k="calendar", at="اللي تصوت عليه نهائيا", box=WIDE, day=7, month=12, sub="Loi de finances 2027"),
   dict(k="big", at="طلعات لستين ألف", text="60.000 DH", sub="فالعام · الكرا"),
   dict(k="text", at="هادا ماشي إعفاء", text="ماشي إعفاء من الضريبة · غير طريقة الخلاص"),
   dict(k="map", view="med", hl=["ITA", "MAR"], labels=False, at="وكاين خبر آخر على البنوك", box=BIGMAP),
   P("يعني صيفط عادي", ["man", "elder"], [(0, "التحويلات غادي تتبدل؟"), (1, "لا، صيفط عادي", "green")]),
   dict(k="icons", at="ونفكركم: الفيش", box=ICO, cols=2, items=[["fingerprint", "الفيش أونلاين", "blue"], ["car", "180 يوم", "gold"]], gap=1.6),
   dict(k="icons", at="شوف الوراق ديالك كاملين", box=ICO, cols=4, items=[["e-passport", "الباسبور", "green"], ["id", "الكارطا", "blue"], ["file-text", "البيرميسو", "gold"], ["car", "الطوموبيل", "red"]], gap=1.0),
   P("وإلى كنتي غادي تبقى", ["hijab", "elder"], [(0, "نبقى شهور؟"), (1, "رد البال للستة", "red")]),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2),
   P("السؤال الأول، من حمزة", ["man", "clerk"], [(0, "شريتها من عامين"), (1, "إيه، جوج واجبين", "green")]),
   P("السؤال التاني، من سلمى", ["girl", "office"], [(0, "غير ديال الكرا"), (1, "الكاسك عليك", "gold")]),
   P("السؤال التالت، من رشيد", ["worker", "clerk"], [(0, "غادي ياخدوها؟"), (1, "الخطية، بلا حجز", "gold")]),
   P("السؤال الرابع، من نادية", ["woman", "office"], [(0, "كونطرا محدودة"), (1, "لا، غير الدائمة", "red")]),
   P("السؤال الخامس، من مصطفى", ["elder", "clerk"], [(0, "تعطلت فالكونطريبوتي"), (1, "خلص دابا", "red")]),
   dict(k="vs", at="السؤال السادس، من الحاجة", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="stima", icon="mailbox", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="stima", icon="building-bank", color="blue"), gap=1.5),
   P("السؤال السابع، من عبد القادر", ["man", "hijab"], [(0, "الأدي ما وصلش"), (1, "تسنا غدا", "gold")]),
   dict(k="map", **MED, route=["Bologna", "Fes", "plane"], at="السؤال التامن، من كريمة", box=BIGMAP),
   P("السؤال التاسع، من يونس", ["student", "clerk"], [(0, "نجدد الباسبور؟"), (1, "الموعد أونلاين", "green")]),
   dict(k="calendar", at="السؤال العاشر، من إيمان", box=WIDE, day=31, month=12, sub="ISEE scade"),
   P("السؤال الحاداش، من سعيد", ["elder", "child"], [(0, "ولدي 16 عام"), (1, "إيه، بالكاسك", "green")]),
   P("السؤال الطناش، من خديجة", ["woman", "clerk"], [(0, "من يناير؟"), (1, "باقي ما عرفناش", "gold")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الخلاصة والتواريخ", src=S_QA, items=seq([
   dict(k="chapter", num="09", title="الخلاصة والتواريخ", at=0.2),
   dict(k="rows", at="الخبر الأول: التروتينيت", rows=[
     ("التروتينيت", "16/5 · 16/7 · 100-400 €", "الخبر الأول: التروتينيت"),
     ("الميزانية", "21/12 · 22/12 · 31/12", "الخبر التاني: الميزانية"),
     ("الإينبس", "4,90% · 8,40%", "الخبر التالت: الإينبس"),
     ("الفلوس", "ADI · 4/1 · 5/1", "الخبر الرابع: الفلوس"),
     ("كيسالي", "31/12", "الخبر الخامس: شنو كيسالي"),
     ("المغرب", "85% · 116,8 mld DH", "ومن المغرب: القنصليات"),
   ]),
   dict(k="steps", at="والتواريخ بالترتيب", box=WIDE, steps=[
     ["التصويت", "22/12"], ["الإينبس", "23/12"], ["الماماوات", "31/12"], ["البانسيون", "4/1"], ["الخدامة", "11/1"], ["الكليك داي", "12/1"]], gap=1.6, check_after=99),
   dict(k="hub", at="تلاتة ديال النصائح", box=HUBB, center=["clipboard-check", "3 نصائح"],
        items=[["scooter-electric", "البلاكة والأسورانس", "blue"], ["alert-triangle", "ستنا القانون", "red"], ["calendar", "كتب التواريخ", "green"], ["file-text", "الإيزي", "gold"]], gap=1.5),
   dict(k="icons", at="والإيزي ديال ألفين وسبعة", box=ICO, cols=3, items=[["receipt", "مداخيل 2025", "blue"], ["building-bank", "الكونطو", "gold"], ["home", "الدار فالمغرب", "green"]], gap=1.2),
   P("وإلى بغيتي ترجع", ["hijab", "man"], [(0, "سيفي الفيديو"), (1, "وصيفطو", "green")]),
   dict(k="cta", at="ابوني فالقناة، كل", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="text", at="وإلى ما شفتيش الفيديو", text="الريل ديال التروتينيت · فالصفحة ديالنا"),
   dict(k="text", at="ونفكركم: كل رقم", text="جوج مصادر لكل رقم · المصادر فالوصف"),
   dict(k="calendar", at="وفالنشرة الجاية، غادي", box=WIDE, day=23, month=12, sub="esito voto Camera"),
   dict(k="map", **MED, route=["Roma", "Casablanca", "plane"], at="ونتا، شنو أكثر", box=BIGMAP),
 ])),
]

THUMB = dict(
  title=[("عندك تروتينيت؟", (236, 196, 96)), "البلاكة والأسورانس واجبين", "وأخبار الميزانية والإينبس"],
  num="400 €", numsub="خطية بلا بلاكة ولا أسورانس",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
