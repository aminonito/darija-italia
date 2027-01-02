import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2027-01-02.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2027-01-02-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2027-01-02-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_AUU = "INPS msg 4388/2026 via Money.it 30/12 e InformazioneFiscale 30/12 · Sky TG24 29/12 e 1/1 · calcoli nostri"
S_GAS = "ARERA DCO 494/2026/R/gas (16/12) · Switcho 21/12 · GreenMe 22/12 · Sky TG24 18/12 · QuiFinanza 18/12 · ilPoliticoWeb"
S_PEN = "Sky TG24 1/1 · Dottrina Lavoro 2/1 · Affaritaliani 31/12 (circ. INPS 134/2026) · QuiFinanza 29/12 · calcoli nostri"
S_LAV = "Circ. 7185/2026 via ConsulenzaAgricola, PMI.it 3/12, RepertorioSalute · Fanpage 30/12 · Centro Fiscale 27/12"
S_FAM = "MIM nota 222952/2026 · saldi e canone: registro 26/12 e 1/1 (Codice del consumo art. 17-bis) · esempi nostri"
S_ISE = "Money.it 30/12 · InformazioneFiscale 30/12 · Sky TG24 29/12 · registro 17/11 (ISEE e immobili esteri) · calcoli nostri"
S_MAR = "LF 2027 Maroc (BO 7568 bis) via Wafir · Bladi 9/12 · Le Matin 31/12 e 9/8 · Industries.ma · Le Brief 10/12"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
MAROC = dict(view="maroc", hl=["MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
BOLL = ["OFFERTA / SERVIZIO", "SERVIZIO DI TUTELA DELLA VULNERABILITÀ", "PDR", "SPESA PER LA VENDITA"]
ISEE = ["NUCLEO FAMILIARE", "REDDITI 2025", "PATRIMONIO ESTERO", "ISEE"]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · الأسينيو ديال يناير", src=S_AUU, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="السبت 2 يناير 2027"),
   P("وهادي نشرة السيمانة الأولى", ["man", "hijab", "elder"], [(0, "شنو الجديد؟"), (1, "الفلوس والمواعيد", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="عندنا تسعة ديال الفصول", box=WIDE, cols=3, cards=[
     ["users", "الأسينيو", "18-20/1"], ["flame", "الغاز", "ARERA"], ["wallet", "البانسيون", "4-5/1"],
     ["tractor", "الكليك داي", "12/1"], ["school", "المدرسة", "12/1"], ["world", "من المغرب", "vignette"]], gap=1.6),
   dict(k="map", view="italy", pins=["Torino", "Bologna"], at="وفالفصل السادس غادي", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="وفالفصل السابع أخبار", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["file-text", "المصادر فالوصف", "green"], ["users", "الكومونتير", "blue"]], gap=0.8),
   dict(k="chapter", num="01", title="الأسينيو ديال يناير", at="الخبر الأول: الأسينيو"),
   dict(k="big", at="الإينبس نشر الرسالة", text="4388", sub="messaggio INPS · 30/12/2026"),
   dict(k="calendar", at="غادي يتخلص بين تمنطاش", box=WIDE, day="18", month=1, sub="fino al 20 gennaio · chi lo riceve già"),
   P("واللي دار طلب جديد", ["woman", "clerk"], [(0, "بدلت الإيبان"), (1, "آخر سيمانة فالشهر", "gold")]),
   dict(k="steps", at="شنو مع الزيادة؟", box=WIDE, steps=[["يناير", "importi 2026"], ["فبراير", "+3,2%"], ["مارس", "arretrati"]], gap=2.2, check_after=99),
   dict(k="warn", text="الدورية ديال الأرقام الجداد ما زال ما خرجاتش", at="ولكن الإينبس ما زال ما نشرش"),
   dict(k="bars", at="بشحال؟ الماكسيموم", box=BAR, bars=[["2026", 203.80, "203,80 €"], ["2027", 210.32, "≈ 210,32 €"]]),
   dict(k="vs", at="والمينيموم كان تمنية", box=WIDE,
        right=dict(title="المينيموم 2026", value="58,30 €", sub="per figlio", icon="users", color="blue"),
        left=dict(title="المينيموم 2027", value="≈ 60,17 €", sub="stima +3,2%", icon="users", color="green"), gap=1.2),
   P("مثال ديالنا: عائلة عندها", ["man", "woman", "child"], [(0, "جوج ولاد"), (1, "تقريبا 13 أورو زايدين", "green")]),
   dict(k="big", at="وعائلة أخرى عندها ولد", text="≈ 2 €", sub="al mese · importo minimo"),
   dict(k="icons", at="وكيفاش تشوف واش تخلصتي؟", box=ICO, cols=3, items=[["phone", "التطبيق", "blue"], ["id", "السبيد", "gold"], ["receipt", "الخلاصات", "green"]], gap=1.0),
   dict(k="map", view="north", pins=["Torino"], at="وشي حاجة مهمة بزاف", box=BIGMAP),
   dict(k="warn", text="الإيزي ديال 2026 سالا", at="والإيزي ديال العام اللي فات سالا"),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · الغاز والفئات الهشة", src=S_GAS, items=seq([
   dict(k="chapter", num="02", title="الضو والغاز", at=0.3),
   P("بزاف ديال الناس شافو", ["man", "hijab"], [(0, "الغاز غادي يزيد 221؟"), (1, "خلينا نشرحو", "gold")]),
   dict(k="big", at="هاد الرقم جا من دراسة", text="221 €", sub="simulazione europea IEEFA · non è un aumento deciso"),
   dict(k="vs", at="يعني هادا حساب تقريبي", box=WIDE,
        right=dict(title="دراسة أوروبية", value="EU", sub="famiglia media 10.000 kWh", icon="world", color="gold"),
        left=dict(title="الفاتورة ديالك", value="ARERA", sub="dati italiani", icon="receipt", color="green"), gap=2.5),
   dict(k="head", text="الاقتراح ديال أريرا", at="ودابا الخبر المفيد", sub="DCO 494/2026/R/gas"),
   dict(k="hub", at="شكون هوما هاد الناس؟", box=HUBB, center=["flame", "الفئات الهشة"],
        items=[["user", "75 عام", "gold"], ["wallet", "البونس", "green"], ["heart", "الإعاقة · 104", "red"], ["home", "دار الطوارئ", "blue"]], gap=1.6),
   dict(k="icons", at="شنو كيقول الاقتراح؟", box=ICO, cols=3, items=[["building-store", "مصاريف الشركة", "blue"], ["x", "بلا الإشهار", "red"], ["scale", "جزء ثابت", "green"]], gap=1.4),
   dict(k="bars", at="والتوفير؟ على حساب", box=BAR, bars=[["دابا", 52, "≈ 52 €"], ["الاقتراح", 39, "≈ 39 €"]]),
   dict(k="calendar", at="من إمتا؟ الاقتراح", box=WIDE, day="1", month=4, sub="proposta · dall'aprile 2027"),
   dict(k="warn", text="باقي استشارة · الملاحظات حتى 20 يناير", at="ولكن رد البال: هادا باقي"),
   dict(k="doc", at="كيفاش تعرف واش نتا", box=DOCB, title="BOLLETTA GAS", rows=BOLL, focus=1, tag="TUTELA"),
   dict(k="vs", at="وإلى لقيتي السوق الحر", box=WIDE,
        right=dict(title="خدمة الحماية", value="tutela", sub="vulnerabili", icon="shield-check", color="green"),
        left=dict(title="السوق الحر", value="mercato libero", sub="offerta del fornitore", icon="building-store", color="gold"), gap=2.0),
   P("واللي عندو إعاقة خاصو", ["elder", "office"], [(0, "كيفاش نطلب؟"), (1, "الاستمارة + الوثيقة", "green")]),
   dict(k="big", at="كاين رقم أخضر مجاني", text="800.166.654", sub="numero verde · gratuito"),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], at="قارن قبل ما تبدل", box=BIGMAP),
   dict(k="bars", at="العتبة ديال الإيزي للبونس", box=BAR, bars=[["العائلة", 9796, "9.796 €"], ["4 ولاد", 20000, "20.000 €"]]),
   dict(k="vs", at="والتخفيض تقريبا تلاتين", box=WIDE,
        right=dict(title="الضو", value="≈ 30%", sub="bonus sociale luce", icon="bolt", color="gold"),
        left=dict(title="الغاز", value="≈ 15%", sub="bonus sociale gas", icon="flame", color="blue"), gap=2.0),
   P("ورد البال من الناس اللي", ["woman", "man"], [(0, "بدل دابا ولا تخلص دوبل!", "red"), (1, "ما تعطي حتى رقم", "green")]),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · البانسيون ديال يناير", src=S_PEN, items=seq([
   dict(k="chapter", num="03", title="البانسيون ديال يناير", at=0.3),
   dict(k="vs", at="اليوم السبت، والبوسطا خدامة", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="lunedì", icon="mail", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="martedì", icon="building-bank", color="blue"), gap=2.5),
   dict(k="big", at="كاين حد: ما تقدرش", text="1.000 €", sub="limite contanti · netto"),
   dict(k="head", text="الزيادة المؤقتة", at="الحاجة الثانية: الزيادة", sub="perequazione 2027"),
   dict(k="big", at="هاد العام الزيادة المؤقتة", text="3,2%", sub="piena fino a 4 volte il minimo · 2.447 €"),
   P("مثال ديالنا: الحاجة فاطمة", ["elder", "woman"], [(0, "700 أورو خام"), (1, "ولات 722,40", "green")]),
   dict(k="map", view="north", pins=["Bergamo"], at="من يناير، غادي يولي سبعمية", box=BIGMAP),
   dict(k="bars", at="والحاج عبد الله فنابولي", box=BAR, bars=[["2026", 1100, "1.100 €"], ["2027", 1135.2, "1.135,20 €"]]),
   dict(k="map", view="south", pins=["Napoli"], at="هادو أرقام خام", box=BIGMAP),
   dict(k="doc", at="الصافي اللي كيوصلك", box=DOCB, title="CEDOLINO PENSIONE", rows=["LORDO", "IRPEF", "ADDIZIONALI", "NETTO"], focus=2, tag="ADDIZIONALI"),
   dict(k="cards", at="الحاجة الثالثة: الأرقام الجداد", box=WIDE, cols=3, cards=[
     ["wallet", "الحد الأدنى", "631,43 €"], ["user", "الأسينيو سوسيالي", "563,72 €"], ["heart", "الإعاقة", "351,61 €"]], focus=0, focus_at=4.5, gap=1.2),
   dict(k="bars", at="الحد الأدنى ديال البانسيون ولا", box=BAR, bars=[["2026", 611.85, "611,85 €"], ["2027", 631.43, "631,43 €"]]),
   P("كيفاش تشوف الكيدولينو", ["elder", "clerk"], [(0, "فين نشوف؟"), (1, "التطبيق ديال الإينبس", "green")]),
   dict(k="big", at="مثال آخر: اللي عندو غير", text="≈ 8.208 €", sub="631,43 € × 13 · all'anno"),
   dict(k="warn", text="مؤقتة: تسوية فآخر العام", at="وتذكير: الزيادة ديال"),
   dict(k="calendar", at="خاصكم تصرحو بالمداخيل", box=WIDE, day="1", month=3, sub="RED · dichiarazione redditi"),
   dict(k="map", **MED, pins=["Oujda"], at="والمداخيل اللي جات من المغرب", box=BIGMAP),
   P("وإلى كنتي كتقضي شهور", ["elder", "man"], [(0, "كنقضي الشتا فالمغرب"), (1, "شوف الرسائل فالتطبيق", "gold")]),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · الكليك داي والخدامات فالديور", src=S_LAV, items=seq([
   dict(k="chapter", num="04", title="الكليك داي والخدامات فالديور", at=0.3),
   dict(k="calendar", at="نهار التلات طناش يناير", box=WIDE, day="12", month=1, sub="ore 9 · stagionali agricoli"),
   dict(k="steps", at="من بعد، نهار تسعود", box=WIDE, steps=[["الفلاحة", "12/1"], ["السياحة", "9/2"], ["الخدمة العادية", "16/2"], ["الديور", "18/2"]], gap=1.8, check_after=99),
   dict(k="big", at="العدد الكامل ديال هاد العام", text="165.850", sub="quote 2027 · 89.000 stagionali"),
   dict(k="warn", text="غير الطلبات المعمرة قبل 7 دجنبر", at="ولكن رد البال لحاجة"),
   P("وشكون اللي كيدير الطلب؟", ["office", "farmer"], [(0, "أنا المعلم"), (1, "السبيد + بيك", "green")]),
   dict(k="icons", at="خاصو السبيد ولا", box=ICO, cols=3, items=[["id", "SPID / CIE", "blue"], ["mail", "PEC", "gold"], ["file-text", "da inviare", "green"]], gap=1.0),
   dict(k="steps", at="وشنو كيوقع من بعد؟", box=WIDE, steps=[["النولا أوسطا", "20 giorni"], ["الفيزا", "consolato"], ["التأكيد", "15 giorni"], ["الكونطرا", "15 giorni"]], gap=2.6, check_after=99),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], pins=["Rabat"], at="الخدام كيمشي للقنصلية", box=BIGMAP),
   P("ونصيحة ديالنا: الطلب", ["man", "worker"], [(0, "خلص ونجيب ليك كونطرا", "red"), (1, "هادي نصبة", "green")]),
   dict(k="vs", at="وبالنسبة للخدمة العادية", box=WIDE,
        right=dict(title="الموسمية", value="20", sub="giorni · nulla osta", icon="tractor", color="green"),
        left=dict(title="العادية", value="60", sub="giorni · + verifica CPI", icon="briefcase", color="blue"), gap=3.0),
   dict(k="head", text="الخدامات فالديور", at="الخبر الثاني: الخدامات", sub="colf e badanti"),
   dict(k="calendar", at="الأجل العادي هو عشرة", box=WIDE, day="10", month=1, sub="domenica · meglio pagare prima"),
   P("النصيحة ديالنا: خلص قبل", ["elder", "hijab"], [(0, "إمتا نخلص؟"), (1, "قبل الحد", "gold")]),
   dict(k="big", at="زيادة ثابتة ديال تلاتين", text="+30 €", sub="lordi al mese · livello BS convivente"),
   dict(k="warn", text="الزيادة مع الغلا ما زال ما تقرراتش", at="وكاين حتى زيادة مربوطة"),
   dict(k="map", view="north", pins=["Genova"], at="يعني إلى كنتي خدامة", box=BIGMAP),
   dict(k="bars", at="مثال ديالنا: تلاتين أورو", box=BAR, bars=[["فالشهر", 30, "30 €"], ["فالعام", 360, "360 €"]]),
   dict(k="doc", at="وما تنساش: كل تبديل", box=DOCB, title="BUSTA PAGA COLF", rows=["LIVELLO", "RETRIBUZIONE", "CONTRIBUTI", "NETTO"], focus=1, tag="RETRIBUZIONE"),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · المواعيد ديال العائلة", src=S_FAM, items=seq([
   dict(k="chapter", num="05", title="المواعيد ديال العائلة", at=0.3),
   dict(k="vs", at="من التمنية الصباح", box=WIDE,
        right=dict(title="البداية", value="12/1", sub="ore 8", icon="calendar", color="green"),
        left=dict(title="النهاية", value="16/2", sub="ore 20", icon="calendar", color="red"), gap=2.5),
   dict(k="cards", at="هادا التسجيل كيهم", box=WIDE, cols=3, cards=[
     ["school", "الابتدائي", "prima"], ["school", "الإعدادي", "prima"], ["school", "الثانوي", "prima"]], gap=1.2),
   dict(k="icons", at="التسجيل كيكون أونلاين", box=ICO, cols=3, items=[["world", "Piattaforma Unica", "blue"], ["id", "SPID / CIE", "gold"], ["file-text", "الروض: ورقة", "green"]], gap=1.5),
   P("وإلى ما عندكش السبيد", ["hijab", "clerk"], [(0, "ما عنديش السبيد"), (1, "السكريتارية تعاونك", "green")]),
   dict(k="icons", at="والجواب كيوصلك بالإيميل", box=ICO, cols=3, items=[["mail", "الإيميل", "blue"], ["phone", "App IO", "gold"], ["heart", "الإعاقة · INPS", "red"]], gap=1.4),
   dict(k="map", view="north", pins=["Brescia"], at="مثال ديالنا: نادية", box=BIGMAP),
   dict(k="steps", at="من نهار طناش، تقدر", box=WIDE, steps=[["المدرسة 1", "scelta"], ["المدرسة 2", "scelta"], ["المدرسة 3", "scelta"]], gap=1.6, check_after=99),
   dict(k="head", text="الصولد ديال الشتا", at="الموعد الثاني: الصولد", sub="saldi invernali 2027"),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Palermo"], at="فأغلب الجهات كيبداو", box=BIGMAP),
   dict(k="hub", at="الحقوق ديالك فالصولد", box=HUBB, center=["receipt", "الصولد"],
        items=[["ticket", "الثمن الأصلي", "gold"], ["percentage", "النسبة", "blue"], ["calendar", "30 يوم", "green"]], gap=1.4),
   dict(k="vs", at="مثال ديالنا: كبوط", box=WIDE,
        right=dict(title="قبل", value="120 €", sub="-30%", icon="shopping-cart", color="gold"),
        left=dict(title="من بعد", value="84 €", sub="prezzo scontato", icon="shopping-cart", color="green"), gap=2.5),
   P("ولكن إلى كان نفس الكبوط", ["woman", "man"], [(0, "كان بـ80 الشهر اللي فات"), (1, "تخفيض كذاب", "red")]),
   dict(k="calendar", at="والصولد كيطول شهرين", box=WIDE, day="5", month=3, sub="Lombardia · fine saldi"),
   dict(k="icons", at="إلى كانت السلعة فيها عيب", box=ICO, cols=3, items=[["tool", "العيب: تبديل", "green"], ["receipt", "التيكيت", "gold"], ["world", "أونلاين: 14 يوم", "blue"]], gap=1.5),
   dict(k="doc", at="الموعد الثالث: الكانوني", box=DOCB, title="CANONE RAI · DICHIARAZIONE", rows=["NON DETENZIONE", "ENTRO 31 GENNAIO", "RINNOVO OGNI ANNO", "SMART TV = TV"], focus=1, tag="29/1"),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · الحساب: الإيزي والأسينيو", src=S_ISE, items=seq([
   dict(k="chapter", num="06", title="الحساب: الإيزي والأسينيو", at=0.3),
   dict(k="steps", at="حيت الإيزي ديال العام", box=WIDE, steps=[["يناير", "ISEE 2026"], ["فبراير", "ISEE 2026"], ["مارس", "nuovo ISEE"]], gap=2.0, check_after=99),
   dict(k="warn", text="بلا إيزي جديد: المينيموم من مارس", at="ولكن من مارس، إلى"),
   dict(k="map", view="north", pins=["Torino"], at="العائلة الأولى: يوسف", box=BIGMAP),
   P("عندهم جوج ولاد صغار", ["man", "woman", "child"], [(0, "الماكسيموم"), (1, "إلى نسينا الإيزي؟", "gold")]),
   dict(k="vs", at="إلى ما دارو الإيزي الجديد", box=WIDE,
        right=dict(title="مع الإيزي", value="203,80 €", sub="per figlio", icon="users", color="green"),
        left=dict(title="بلا إيزي", value="58,30 €", sub="per figlio", icon="users", color="red"), gap=2.5),
   dict(k="big", at="الفرق هو مية وخمسة وأربعين", text="291 €", sub="al mese per 2 figli · 145,50 € × 2"),
   dict(k="calendar", at="الحل: يديرو الديسو", box=WIDE, day="28", month=2, sub="domenica · meglio prima"),
   dict(k="hub", at="الإيزي الجديد ماشي غير", box=HUBB, center=["file-text", "الإيزي 2027"],
        items=[["users", "الأسينيو", "blue"], ["bolt", "بونس الضو", "gold"], ["baby-carriage", "الكريش", "green"], ["school", "المطعم", "red"]], gap=1.2),
   dict(k="map", view="north", pins=["Bologna"], at="العائلة الثانية: كريم", box=BIGMAP),
   dict(k="calendar", at="إلى درتي الديسو قبل تلاتين", box=WIDE, day="30", month=6, sub="arretrati da marzo"),
   dict(k="bars", at="يعني بالنسبة لكريم", box=BAR, bars=[["شهر", 145.5, "145,50 €"], ["3 شهور", 436.5, "≈ 436,50 €"]]),
   dict(k="map", **MED, pins=["Bergamo", "Nador"], at="العائلة الثالثة: سعيد", box=BIGMAP),
   dict(k="doc", at="الدار اللي فالمغرب، ولا", box=DOCB, title="DSU · ISEE 2027", rows=ISEE, focus=2, tag="PATRIMONIO ESTERO"),
   P("إلى ما صرحتيش وتكشف", ["hijab", "office"], [(0, "الدار فالناظور؟"), (1, "صرح بيها", "green")]),
   dict(k="vs", at="كيفاش تدير الديسو؟ جوج", box=WIDE,
        right=dict(title="أونلاين", value="INPS", sub="precompilata · SPID / CIE", icon="phone", color="blue"),
        left=dict(title="الكاف", value="CAF", sub="con i documenti", icon="building-store", color="gold"), gap=3.5),
   dict(k="icons", at="الطريقة الثانية: الكاف", box=ICO, cols=4, items=[["id", "الهوية", "blue"], ["file-text", "المداخيل", "gold"], ["credit-card", "الكونطوات", "green"], ["home", "الكرا", "red"]], gap=1.0),
   dict(k="steps", at="الخطوات: أولا", box=WIDE, steps=[["جمع الوراق", "1"], ["الديسو", "gen-feb"], ["حمل الإيزي", "3"], ["شوف الأسينيو", "4"]], gap=1.8, check_after=99),
   P("والأخطاء اللي خاصك تبعد", ["man", "clerk"], [(0, "نستنا مارس؟", "red"), (1, "لا، دابا", "green")]),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب", at=0.3),
   dict(k="map", **MAROC, pins=["Casablanca"], at="وأول خبر هو الفينيت", box=BIGMAP),
   dict(k="vs", at="الثمن ما تبدلش", box=WIDE,
        right=dict(title="ليصانص", value="350 DH", sub="meno di 8 CV", icon="car", color="gold"),
        left=dict(title="مازوط", value="700 DH", sub="meno di 8 CV", icon="car", color="blue"), gap=2.5),
   dict(k="head", text="قانون المالية 2027", at="والخبر الجديد ف قانون", sub="BO 7568 bis"),
   dict(k="hub", at="الطوموبيلات اللي عندهم أكثر", box=HUBB, center=["car", "+10 سنين"],
        items=[["x", "الديون القديمة", "red"], ["x", "الخطايا", "red"], ["calendar", "خلص فـ2027", "green"]], gap=1.5),
   dict(k="warn", text="الفينيت ديال 2026 باقية واجبة", at="ولكن الفينيت ديال العام"),
   dict(k="bars", at="مثال ديالنا: طوموبيل مازوط", box=BAR, bars=[["عام", 1500, "1.500 DH"], ["4 سنين", 6000, "6.000 DH"]]),
   dict(k="icons", at="الطوموبيلات الكهربائية", box=ICO, cols=3, items=[["bolt", "الكهربائية: معفية", "green"], ["alert-triangle", "التعطال: 100 DH", "red"], ["phone", "البنكة · الكيشي", "blue"]], gap=1.5),
   dict(k="map", **MAROC, pins=["Fes"], at="الخبر الثاني: شريتي دار", box=BIGMAP),
   P("وما سجلتيش العقد؟", ["man", "elder"], [(0, "العقد ما تسجلش"), (1, "دابا تقدر، بلا خطايا", "green")]),
   dict(k="vs", at="والرسوم كتحسب بالنسبة", box=WIDE,
        right=dict(title="الرسوم", value="oggi", sub="tasso attuale", icon="receipt-tax", color="gold"),
        left=dict(title="الخطايا", value="0", sub="niente penalità", icon="x", color="green"), gap=2.5),
   dict(k="steps", at="ورد البال: التسجيل عند الضرائب", box=WIDE, steps=[["الضرائب", "enregistrement"], ["المحافظة العقارية", "conservation"]], gap=2.5, check_after=99),
   dict(k="map", **MAROC, pins=["Tanger"], at="الخبر الثالث: الكرا", box=BIGMAP),
   dict(k="bars", at="العتبة اللي تحتها ما كاينش", box=BAR, bars=[["قبل", 40000, "40.000 DH"], ["2027", 60000, "60.000 DH"], ["طنجة", 48000, "48.000 DH"]]),
   dict(k="warn", text="ماشي إعفاء: التصريح باقي", at="ولكن هادا ماشي إعفاء"),
   dict(k="head", text="البلاكة الجديدة", at="الخبر الرابع: البلاكة", sub="immatricolazione 2027"),
   dict(k="cards", at="البلاكات الجداد فيهم", box=WIDE, cols=3, cards=[
     ["car", "البلاكة الجديدة", "MA"], ["car", "القديمة", "fino alla vendita"], ["scooter-electric", "الموطورات", "dal 1/1/2027"]], gap=1.8),
   P("وإلى كنتي باغي تدير", ["man", "clerk"], [(0, "شنو الوراق؟"), (1, "سول النارسا", "gold")]),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.3),
   P("السؤال الأول، من سميرة", ["hijab", "clerk"], [(0, "الأسينيو ما جانيش"), (1, "حتى لعشرين", "gold")]),
   dict(k="calendar", at="الخلاص كيكون بين", box=WIDE, day="20", month=1, sub="ultimo giorno · variazioni: fine mese"),
   P("السؤال الثاني، من الحاج محمد", ["elder", "office"], [(0, "عندي 80 عام"), (1, "إيه، عندك الحق", "green")]),
   dict(k="doc", at="شوف الفاتورة ديالك", box=DOCB, title="BOLLETTA GAS", rows=BOLL, focus=0, tag="MERCATO LIBERO?"),
   P("السؤال الثالث، من رشيد", ["man", "farmer"], [(0, "نجيب خويا نهار 12؟"), (1, "غير إلى كان الطلب معمر", "gold")]),
   dict(k="map", **MED, route=["Casablanca", "Venezia", "plane"], at="الطلب خاصو يديرو المعلم", box=BIGMAP),
   P("السؤال الرابع، من حنان", ["woman", "clerk"], [(0, "الأجرة غادي تطلع؟"), (1, "30 أورو خام", "green")]),
   P("السؤال الخامس، من عبد الرحيم", ["man", "elder"], [(0, "طوموبيل قديمة فوجدة"), (1, "الديون القديمة كتمسح", "green")]),
   dict(k="map", **MAROC, pins=["Oujda"], at="إلى كان عندها أكثر", box=BIGMAP),
   P("السؤال السادس، من لطيفة", ["hijab", "girl"], [(0, "ما عنديش السبيد"), (1, "المدرسة تعاونك", "green")]),
   P("السؤال السابع، من يونس", ["man", "office"], [(0, "الكرا 4.000 درهم"), (1, "صرح، ديما", "gold")]),
   dict(k="bars", at="اللي تبدل هو غير العتبة", box=BAR, bars=[["الكرا", 48000, "48.000 DH"], ["العتبة", 60000, "60.000 DH"]]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والمواعيد", src=S_QA, items=seq([
   dict(k="head", text="الملخص", at=0.2),
   dict(k="rows", at="الخلاصة ديال هاد النشرة", rows=[
     ("الأسينيو", "18-20/1", "الخلاصة ديال هاد النشرة"),
     ("الزيادة", "da febbraio", "الطلبات الجديدة والتبديلات"),
     ("الإيزي", "entro fine febbraio", "الإيزي ديال العام اللي فات سالا"),
   ]),
   dict(k="rows", at="الغاز: أريرا حطات", rows=[
     ("الغاز", "≈ 13 €", "الغاز: أريرا حطات"),
     ("221 €", "EU", "والرقم ديال ميتين"),
     ("البانسيون", "3,2%", "البانسيون: ربعة يناير"),
   ]),
   dict(k="rows", at="الديكري فلوسي: الكليك", rows=[
     ("الكليك داي", "12/1 · ore 9", "الديكري فلوسي: الكليك"),
     ("الديور", "+30 €", "الخدامات فالديور: الكوتيزاسيون"),
     ("المدرسة", "12/1 - 16/2", "المدرسة: التسجيل"),
   ]),
   dict(k="map", **MAROC, pins=["Casablanca"], at="وفالمغرب: الفينيت", box=BIGMAP),
   dict(k="steps", at="ودابا المواعيد اللي خاصك", box=WIDE, steps=[["البانسيون", "4-5/1"], ["الصولد", "5/1"], ["الكولف", "10/1"], ["الكليك داي", "12/1"]], gap=2.5, check_after=99),
   dict(k="steps", at="من تمنطاش حتى عشرين", box=WIDE, steps=[["الأسينيو", "18-20/1"], ["أريرا", "20/1"], ["الكانوني", "29/1"], ["الإيزي", "fine feb"], ["الريد", "1/3"]], gap=2.2, check_after=99),
   dict(k="icons", at="ونصيحة للعام الجديد", box=ICO, cols=4, items=[["id", "البيرميسو", "blue"], ["e-passport", "الباسبور", "gold"], ["file-text", "الكونطرا", "green"], ["camera", "صور الوراق", "red"]], gap=1.0),
   dict(k="cta", at="إلى عجبتك هاد النشرة", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   P("كتب سؤالك فالكومونتير", ["man", "hijab"], [(0, "عندي سؤال"), (1, "كتب فالكومونتير", "green")]),
   dict(k="text", at="وسيفي هاد الفيديو", text="سيفي الفيديو · وصيفطو لشي واحد"),
 ])),
]

THUMB = dict(
  title=[("الأسينيو ديال يناير", (236, 196, 96)), "بين 18 و20 يناير", "والزيادة من فبراير"],
  num="210 €", numsub="تقريبا: الماكسيموم لكل ولد",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
