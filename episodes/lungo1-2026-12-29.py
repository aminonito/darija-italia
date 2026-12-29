import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-29.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-29-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-29-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_MAN = "Sky TG24 29/12/2026 · LaPresse 29/12 · Adnkronos/Canale Dieci 29/12 · ReportOnline 28/12 · NON ancora legge"
S_MIS = "Quotidiano.net 25/12 · ilSussidiario 23/12 e 28/12 · ilPoliticoWeb 27/12 · registro 22-28/12 · calcoli nostri"
S_BOL = "Sky TG24 25/12/2026 · QuiFinanza 29/12 · Affaritaliani 27/12 · QdS 25/12 · ilSussidiario 28/12 · Messaggero Veneto"
S_GEN = "ilSussidiario 28/12/2026 · ilPoliticoWeb 27/12 · CdM 22/12 (Milleproroghe) · PMI.it 21/12 · D.M. MEF 14/12"
S_SCA = "INPS (bonus mamme, nido, nuovi nati) · Min. Lavoro (ISEE) · BusinessOnline 20/12 · Money.it 3/12"
S_MED = "BusinessOnline 20/12/2026 · Money.it 3/12 e 14/4/2026 · LentePubblica 18/12 · PMI.it · art. 15 TUIR · calcoli nostri"
S_MAR = "Bladi 9/12/2026 · Immobiliernam 23/12 · Le Matin · Le Brief 10/12 · NARSA 6/9/2026 · Le Matin 23/12 · Le360 24/12"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
BOLL = ["OFFERTA / TIPO DI PREZZO", "PREZZO FISSO", "PREZZO VARIABILE (PUN)", "SPESA PER LA MATERIA ENERGIA"]
MEDR = ["DATA DEL PAGAMENTO", "PAGATO CON CARTA / BANCOMAT", "CODICE FISCALE", "IMPORTO"]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · الميزانية 2027: اليوم فمجلس الشيوخ", src=S_MAN, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="التلاتا 29 دجنبر 2026"),
   P(0.6, ["man", "woman", "elder"], [(0, "شنو كيتبدل فيناير؟"), (1, "شوف النشرة", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["scale", "الميزانية", "Senato 29/12"], ["bolt", "الضو والغاز", "2027"], ["calendar", "من 1 يناير", "1/1"],
     ["clock", "جوج أيام", "31/12"], ["stethoscope", "فاتورات الصحة", "19%"], ["car", "من المغرب", "MA"]], gap=1.5),
   dict(k="map", view="north", pins=["Torino", "Bologna"], at="وفالفصل السادس، غادي نشرحو", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Tanger", "plane"], at="ومن المغرب: اللي عندو دار", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["file-text", "المصادر فالوصف", "green"], ["users", "الكومونتير", "blue"], ["shield-check", "أخبار مفيدة", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الميزانية 2027", at="الخبر الأول: الميزانية"),
   dict(k="map", view="italy", pins=["Roma"], at="دابا النص عند مجلس الشيوخ", box=BIGMAP),
   dict(k="steps", at="حسب الجرائد اللي قريناها", box=WIDE, steps=[["التصريحات", "11:00"], ["الثقة", "≈ 13:00"], ["التصويت النهائي", "29/12"], ["الجريدة الرسمية", "قبل 1/1"]], gap=1.4, check_after=99),
   P("شنو هو التصويت على الثقة؟", ["office", "man"], [(0, "النص كيف ما هو"), (1, "ولا الحكومة كتطيح", "red")]),
   dict(k="vs", at="يعني إلى دوز اليوم", box=WIDE,
        right=dict(title="نفس النص", value="قانون", sub="بلا قراءة تالتة", icon="check", color="green"),
        left=dict(title="إلى تبدل", value="3", sub="قراءة تالتة · esercizio provvisorio", icon="alert-triangle", color="red"), gap=1.6),
   dict(k="big", at="كتصرف غير شهر بشهر", text="4", sub="شهور الماكسيموم"),
   dict(k="calendar", at="والنشر فالجريدة الرسمية قبل", box=WIDE, day=1, month=1, sub="legge di bilancio 2027"),
   dict(k="warn", text="حتى يتنشر: باقي ماشي قانون", at="ولكن، وردو البال لهاد النقطة"),
   dict(k="big", at="والمعارضة قدمات تمنطاش", text="18", sub="emendamenti dell'opposizione"),
   P("حنا ما كنعطيوش رأي", ["woman", "clerk"], [(0, "شنو كيتبدل فالجيب؟"), (1, "الفصل الجاي", "gold")]),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · شنو فالميزانية للعائلات", src=S_MIS, items=seq([
   dict(k="chapter", num="02", title="شنو فالميزانية؟", at=0.3),
   dict(k="bars", at="الشريحة ديال تلاتة وتلاتين", box=BAR, bars=[["2026", 50000, "50.000 €"], ["2027", 55000, "55.000 €"]]),
   dict(k="map", view="north", pins=["Torino"], at="مثال من عندنا: كريم", box=BIGMAP),
   dict(k="vs", at="الفرق عشرة فالمية", box=WIDE,
        right=dict(title="كريم", value="≈ 300 €", sub="53.000 € · فالعام", icon="user", color="green"),
        left=dict(title="30.000 €", value="0 €", sub="ما كاين فرق", icon="user", color="red"), gap=1.4),
   dict(k="map", view="north", pins=["Bergamo"], at="مثال: ياسين", box=BIGMAP),
   dict(k="bars", at="الحساب ديالنا ديال الضريبة", box=BAR, bars=[["IRPEF 100%", 5750, "5.750 €"], ["IRPEF 70%", 4025, "4.025 €"]]),
   P("التالت: الماماوات", ["woman", "girl"], [(0, "شحال البونوس؟"), (1, "من 60 لـ100 أورو", "gold")]),
   dict(k="bars", at="وشحال الفرق للعام الجاي؟", box=BAR, bars=[["2026", 720, "720 €"], ["2027", 1200, "1.200 €"]]),
   dict(k="big", at="الرابع: المتقاعدين", text="300 €", sub="over 75 · pensione max 28.000 €"),
   dict(k="hub", at="الخامس: كوطا ربعة", box=HUBB, center=["briefcase", "كوطا 64"],
        items=[["user", "64 عام", "blue"], ["calendar", "39 · 38 عام", "green"], ["calculator", "contributivo", "gold"], ["clock", "2027", "red"]], gap=1.0),
   dict(k="big", at="والسادس: الشباب تحت واحد", text="2.000 €", sub="fringe benefit · under 31"),
   P("وهنا نصيحة مهمة", ["worker", "office"], [(0, "نستاقل دابا؟"), (1, "تسنى النص الرسمي", "red")]),
   dict(k="icons", at="ونعاودو: كل هاد الأرقام", box=ICO, cols=3, items=[["calculator", "حسابات تقريبية", "gold"], ["receipt", "الفيش", "blue"], ["users", "لكل واحد", "green"]], gap=1.0),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · الضو والغاز فـ2027 · والبياج", src=S_BOL, items=seq([
   dict(k="chapter", num="03", title="الضو والغاز 2027", at=0.3),
   dict(k="hub", at="شنو فيه؟ واحد الحد", box=HUBB, center=["flame", "الغاز"],
        items=[["building-factory", "معامل الضو", "blue"], ["bolt", "ثمن الضو", "gold"], ["home", "ماشي دارك", "red"], ["clock", "18 شهر", "green"]], gap=1.0),
   dict(k="map", view="italy", pins=["Roma", "Milano"], at="حيت فإيطاليا، الثمن", box=BIGMAP),
   dict(k="big", at="شحال غادي يدوم؟", text="18", sub="شهر · من 2027"),
   dict(k="vs", at="شكون غادي يربح؟", box=WIDE,
        right=dict(title="ثمن متغير", value="كيربح", sub="variabile", icon="trending-down", color="green"),
        left=dict(title="ثمن ثابت", value="0", sub="fisso", icon="x", color="red"), gap=1.6),
   dict(k="bars", at="وشحال الربح؟", box=BAR, bars=[["الأقل", 7, "7 €"], ["الأكثر", 23, "23 €"]]),
   P("والوزير قال تقريبا", ["man", "clerk"], [(0, "غير هادشي؟"), (1, "ماشي بزاف", "gold")]),
   dict(k="doc", at="شد الفاتورة ديالك", box=DOCB, title="BOLLETTA LUCE", rows=BOLL, focus=0, tag="01"),
   dict(k="doc", at="فالفاتورة غالبا كتلقى", box=DOCB, title="BOLLETTA LUCE", rows=BOLL, focus=1, tag="02", done=[0]),
   dict(k="doc", at="إلى لقيتي بون", box=DOCB, title="BOLLETTA LUCE", rows=BOLL, focus=2, tag="03", done=[0, 1]),
   P("وإلى ما فهمتيش الفاتورة", ["hijab", "office"], [(0, "شكون نسول؟"), (1, "البوابة الرسمية", "green")]),
   dict(k="calendar", at="والإيزي ديالك كيموت", box=WIDE, day=31, month=12, sub="ISEE 2026 · bonus sociale"),
   dict(k="vs", at="ودابا خبر آخر على الطريق", box=WIDE,
        right=dict(title="2026", value="1,5%", sub="pedaggi", icon="car", color="blue"),
        left=dict(title="2027", value="؟", sub="باقي ما تقرر", icon="clock", color="gold"), gap=1.6),
   dict(k="map", view="north", pins=["Venezia", "Trieste"], at="وفالشمال الشرقي", box=BIGMAP),
   dict(k="map", **MED, route=["Genova", "Tanger", "ship"], at="واللي كيمشي للمغرب فالطوموبيل", box=BIGMAP),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · شنو كيتبدل من 1 يناير", src=S_GEN, items=seq([
   dict(k="chapter", num="04", title="من 1 يناير 2027", at=0.3),
   dict(k="cards", at="نبداو بالخطيات", box=WIDE, cols=3, cards=[["receipt", "الخطيات", "="], ["id", "الكارطا", "31/12/2027"], ["car", "البولو", "80 kW"],
     ["wallet", "البانسيون", "3,2%"], ["percentage", "الفايدة", "3,40%"], ["calendar", "1/1", "2027"]], gap=1.2),
   dict(k="vs", at="وقف هاد الزيادة", box=WIDE,
        right=dict(title="الخطيات", value="2027", sub="نفس الثمن", icon="receipt", color="green"),
        left=dict(title="الزيادة", value="2028", sub="ماشي قبل", icon="calendar", color="gold"), gap=1.6),
   P("والميلي بروروغي هو", ["office", "man"], [(0, "شنو هو هاد المرسوم؟"), (1, "60 يوم للبرلمان", "gold")]),
   dict(k="calendar", at="التاني: الكارطا ديال الكاغط", box=WIDE, day=31, month=12, sub="carta cartacea · 2027 · Italia"),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="ما بقاتش صالحة للسفر", box=BIGMAP),
   dict(k="icons", at="وأحسن حاجة: دير الكارطا", box=ICO, cols=3, items=[["home", "الكوموني", "blue"], ["e-passport", "الباسبور", "green"], ["id", "البيرميسو", "gold"]], gap=1.0),
   dict(k="big", at="التالت: البولو ديال", text="80 kW", sub="auto benzina / diesel · una"),
   dict(k="map", view="north", pins=["Bologna"], at="مثال: رشيد فبولونيا", box=BIGMAP),
   dict(k="vs", at="ولكن إلى كانت عندو طوموبيل", box=WIDE,
        right=dict(title="70 kW", value="معفي", sub="2027", icon="car", color="green"),
        left=dict(title="100 kW", value="كيخلص", sub="2027", icon="car", color="red"), gap=1.4),
   dict(k="vs", at="الرابع: البانسيون ديال يناير", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="lunedì", icon="mailbox", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="martedì", icon="building-bank", color="blue"), gap=1.4),
   dict(k="bars", at="مثال: بانسيون ديال تسع", box=BAR, bars=[["900 €", 900, "900 €"], ["2027", 928.8, "928,80 €"]]),
   dict(k="bars", at="الخامس: الفايدة القانونية", box=BAR, bars=[["2026", 1.6, "1,60%"], ["2027", 3.4, "3,40%"]]),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
   P("وإلى عندك سؤال على شي", ["girl", "man"], [(0, "سؤالي على البولو"), (1, "كتبو فالكومونتير", "green")]),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · الآجال ديال 31 دجنبر", src=S_SCA, items=seq([
   dict(k="chapter", num="05", title="باقي جوج أيام", at=0.3),
   dict(k="big", at="والأجل الكبير هو", text="31/12", sub="2 أيام"),
   dict(k="bars", at="الأول: البونوس ديال الماماوات", box=BAR, bars=[["فالشهر", 60, "60 €"], ["فالعام", 720, "720 €"]]),
   dict(k="icons", at="للماما الخدامة، سواء", box=ICO, cols=4, items=[["users", "جوج ولاد", "blue"], ["school", "الصغير تحت 10", "green"], ["coin-euro", "40.000 €", "gold"], ["x", "الكولف لا", "red"]], gap=0.9),
   dict(k="map", view="north", pins=["Brescia"], at="مثال: نادية فبريشا", box=BIGMAP),
   P("إلى ما طلباتش، كيضيعو", ["woman", "clerk"], [(0, "8 شهور"), (1, "480 أورو", "gold")]),
   dict(k="big", at="التاني: البونوس ديال الكريش", text="3.600 €", sub="nido · ISEE ≤ 40.000"),
   dict(k="calendar", at="التالت: الإيزي.", box=WIDE, day=31, month=12, sub="ISEE 2026 · scade"),
   dict(k="vs", at="من واحد يناير، كتقدر", box=WIDE,
        right=dict(title="المداخيل", value="2025", sub="redditi", icon="file-text", color="blue"),
        left=dict(title="الكونطو", value="31/12/2025", sub="patrimonio", icon="building-bank", color="green"), gap=1.4),
   dict(k="map", **MED, route=["Milano", "Nador", "plane"], at="واللي عندو دار ولا كونطو فالمغرب", box=BIGMAP),
   dict(k="steps", at="حيت اللي عندو الأدي", box=WIDE, steps=[["الأدي", "آخر يناير"], ["الأسينيو أونيكو", "آخر فبراير"], ["المبلغ كامل", "مارس"]], gap=1.4, check_after=99),
   dict(k="icons", at="شنو خاصك توجد للإيزي؟", box=ICO, cols=4, items=[["id", "الكارطا", "blue"], ["file-text", "المداخيل", "green"], ["home", "الكرا", "gold"], ["world", "المغرب", "red"]], gap=0.9),
   dict(k="big", at="الرابع، والمهم بزاف", text="19%", sub="spese mediche · 730/2027"),
   dict(k="big", at="وكاين حتى البونوس ديال المولود", text="1.000 €", sub="bonus nuovi nati · 120 giorni"),
   dict(k="calendar", at="والخامس، للي عندو كولف", box=WIDE, day=11, month=1, sub="contributi colf · ott-dic"),
   dict(k="hub", at="إذن هادو هما الآجال", box=HUBB, center=["clipboard-check", "قبل 31/12"],
        items=[["heart", "الماماوات", "blue"], ["school", "الكريش", "green"], ["file-certificate", "الإيزي", "gold"], ["stethoscope", "الصحة", "red"]], gap=1.0),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · فاتورات الصحة: كيفاش ترجع ليك 19%", src=S_MED, items=seq([
   dict(k="chapter", num="06", title="فاتورات الصحة", at=0.3),
   dict(k="vs", at="أولا، القاعدة:", box=WIDE,
        right=dict(title="الخصم", value="19%", sub="detrazione", icon="percentage", color="green"),
        left=dict(title="الحد", value="129,11 €", sub="franchigia annua", icon="calculator", color="gold"), gap=1.6),
   dict(k="bars", at="يعني إلى صرفتي ست", box=BAR, bars=[["المصاريف", 600, "600 €"], ["كترجع", 89.47, "≈ 89 €"]]),
   dict(k="doc", at="ثانيا: النهار اللي كيتحسب", box=DOCB, title="FATTURA SANITARIA", rows=MEDR, focus=0, tag="01"),
   dict(k="vs", at="إلى درتي الفيزيتا نهار", box=WIDE,
        right=dict(title="الفيزيتا", value="28/12", sub="2026", icon="stethoscope", color="blue"),
        left=dict(title="الخلاص", value="4/1", sub="730/2028", icon="calendar", color="red"), gap=1.4),
   dict(k="doc", at="ثالثا: كيفاش تخلص؟", box=DOCB, title="FATTURA SANITARIA", rows=MEDR, focus=1, tag="02", done=[0]),
   dict(k="hub", at="أما الدوا فالفارماسيا", box=HUBB, center=["cash", "الكاش مقبول"],
        items=[["pill", "الدوا", "green"], ["heart", "الأجهزة", "blue"], ["building-hospital", "العمومي", "gold"], ["certificate", "المتعاقدة", "green"]], gap=0.9),
   dict(k="doc", at="رابعا: فالفارماسيا", box=DOCB, title="FATTURA SANITARIA", rows=MEDR, focus=2, tag="03", done=[0, 1]),
   dict(k="icons", at="وخامسا: ماشي كلشي", box=ICO, cols=3, items=[["x", "الصالة ديال الرياضة", "red"], ["x", "المكملات", "red"], ["x", "التجميل", "red"]], gap=0.9),
   dict(k="map", view="north", pins=["Torino"], at="فاطمة فطورينو", box=BIGMAP),
   dict(k="vs", at="إلى خلصات الطبيب بالكارطا", box=WIDE,
        right=dict(title="بالكارطا", value="≈ 175 €", sub="1.050 €", icon="credit-card", color="green"),
        left=dict(title="بالكاش", value="≈ 4 €", sub="غير الدوا", icon="cash", color="red"), gap=1.8),
   dict(k="map", view="north", pins=["Bologna"], at="يوسف فبولونيا", box=BIGMAP),
   dict(k="bars", at="إلى خلصها بالكارطا قبل", box=BAR, bars=[["100 €", 0, "0 €"], ["400 €", 51.47, "≈ 51 €"]]),
   dict(k="big", at="وإلى كانت المصاريف ديالك كبار", text="4", sub="rate · oltre 15.493,71 €"),
   P("ونادية، اللي كتخلص", ["woman", "child"], [(0, "الفاتورة ديال ولدي؟"), (1, "فالتصريح ديالك", "green")]),
   P("وإلى كانت عندك التيسيرا", ["man", "clerk"], [(0, "730 precompilato"), (1, "شوف واش كلشي كاين", "gold")]),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب: الكرا والبلاكات", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب", at=0.3),
   dict(k="map", **MED, pins=["Rabat"], at="الخبر الأول: قانون المالية", box=BIGMAP),
   dict(k="icons", at="إلى المكتري ديالك شركة", box=ICO, cols=3, items=[["building-factory", "شركة", "blue"], ["building-bank", "إدارة", "green"], ["briefcase", "مهني", "gold"]], gap=1.0),
   dict(k="bars", at="من واحد يناير، هاد العتبة", box=BAR, bars=[["2026", 40000, "40.000 DH"], ["2027", 60000, "60.000 DH"]]),
   dict(k="map", **MED, route=["Milano", "Tanger", "plane"], at="حسن، ساكن فميلانو", box=BIGMAP),
   dict(k="vs", at="قبل، كانت الشركة كتقتطع", box=WIDE,
        right=dict(title="2027", value="48.000 DH", sub="ما كاينش اقتطاع", icon="home", color="green"),
        left=dict(title="قبل", value="> 40.000 DH", sub="retenue à la source", icon="receipt-tax", color="red"), gap=1.6),
   dict(k="warn", text="بلا اقتطاع، ماشي بلا ضريبة", at="ولكن ردو البال: ما كاينش"),
   P("وإلى عندك مداخيل من المغرب", ["man", "office"], [(0, "كيفاش نصرح هنا؟"), (1, "سول الكاف", "gold")]),
   dict(k="big", at="الخبر التاني: البلاكة", text="MA", sub="plaque · nouveau modèle"),
   dict(k="vs", at="البلاكات العادية القديمة", box=WIDE,
        right=dict(title="العادية", value="صالحة", sub="حتى البيع", icon="car", color="green"),
        left=dict(title="الدولية", value="31/12", sub="usage international", icon="alert-triangle", color="red"), gap=1.6),
   dict(k="map", view="maroc", pins=["Rabat", "Fes"], at="والوكالة الوطنية للسلامة", box=BIGMAP),
   dict(k="big", at="أما الطوموبيل بالماتريكولا", text="180", sub="يوم فالعام"),
   P("وهاد التبديل كيهم", ["elder", "man"], [(0, "الطوموبيل ديال الواليد"), (1, "شوف البلاكة", "red")]),
   dict(k="big", at="الحد الأدنى ديال البانسيون فالمغرب", text="1.700 DH", sub="من 1/1/2027"),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="وإلى كنتي غادي للمغرب فالعطلة", box=BIGMAP),
   P("وهاد الحد الأدنى كيهم", ["elder", "woman"], [(0, "البانسيون ديال الواليدة"), (1, "1.700 درهم", "green")]),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.3),
   P("السؤال الأول، من خديجة", ["hijab", "office"], [(0, "الميزانية قانون؟"), (1, "من بعد النشر", "gold")]),
   P("السؤال التاني، من محمد", ["man", "clerk"], [(0, "30.000 أورو"), (1, "لا، فوق 50.000", "red")]),
   P("السؤال التالت، من سعاد", ["woman", "office"], [(0, "خلصت بالكاش"), (1, "الطبيب الخاص: لا", "red")]),
   P("السؤال الرابع، من رشيد", ["worker", "clerk"], [(0, "الدوا بالكاش؟"), (1, "إيه، مع التيسيرا", "green")]),
   P("السؤال الخامس، من حنان", ["girl", "office"], [(0, "نخلص فيناير؟"), (1, "قبل 31/12", "gold")]),
   P("السؤال السادس، من عبد الله", ["elder", "clerk"], [(0, "ثمن ثابت"), (1, "ما كيتبدلش", "gold")]),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="السؤال السابع، من لطيفة", box=BIGMAP),
   P("السؤال التامن، من يونس", ["man", "office"], [(0, "جوج طوموبيلات"), (1, "وحدة برك", "red")]),
   P("السؤال التاسع، من مريم", ["woman", "clerk"], [(0, "الإيزي حتى مارس؟"), (1, "لا، 31/12", "red")]),
   dict(k="map", view="maroc", pins=["Oujda"], at="السؤال العاشر، من الحاج", box=BIGMAP),
   P("الجواب: الاقتطاع من المصدر", ["elder", "office"], [(0, "شخص عادي"), (1, "التصريح واجب", "gold")]),
   dict(k="vs", at="السؤال الحداش، من سلمى", box=WIDE,
        right=dict(title="ISEE ≤ 25.000", value="3.000 €", sub="nati prima del 2024", icon="school", color="green"),
        left=dict(title="25.000-40.000", value="2.500 €", sub="nati prima del 2024", icon="school", color="blue"), gap=1.6),
   P("السؤال الطناش، من أيوب", ["student", "clerk"], [(0, "70% كيف ناخدو؟"), (1, "تسنى التعليمات", "gold")]),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_QA, items=seq([
   dict(k="head", text="الملخص فدقيقة", at=0.2),
   dict(k="rows", at="واحد: الميزانية", rows=[
     ("الميزانية", "29/12", "واحد: الميزانية"),
     ("الضو", "7-23 €/anno", "جوج: الضو"),
     ("من 1 يناير", "1/1", "تلاتة: من واحد يناير"),
   ]),
   dict(k="rows", at="ربعة: الآجال", rows=[
     ("الآجال", "31/12", "ربعة: الآجال"),
     ("الصحة", "19%", "خمسة: الفاتورات"),
     ("المغرب", "60.000 DH", "ستة: من المغرب"),
   ]),
   dict(k="steps", at="والتواريخ ديال السيمانة الجاية", box=WIDE, steps=[["الميزانية", "29/12"], ["الآجال", "31/12"], ["القانون", "1/1"], ["البانسيون", "4-5/1"]], gap=1.5, check_after=99),
   dict(k="steps", at="حداش يناير: الكوتيزاسيون", box=WIDE, steps=[["الكولف", "11/1"], ["الإيزي للأدي", "آخر يناير"]], gap=1.5, check_after=99),
   P("وسبعة: كل هاد الأرقام", ["office", "man"], [(0, "النص الرسمي"), (1, "غادي نقولوها ليكم", "green")]),
   dict(k="hub", at="النصيحة الأخيرة", box=HUBB, center=["clipboard-check", "ربع ساعة"],
        items=[["receipt", "الفاتورات", "blue"], ["file-certificate", "الإيزي", "green"], ["heart", "البونوس", "gold"], ["users", "العائلة", "red"]], gap=1.2),
   P("سيفي هاد الفيديو", ["elder", "man"], [(0, "سيفي الفيديو"), (1, "وصيفطو", "green")]),
   dict(k="cta", at="وإلى ما زال ما مشترك", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="وكتب سؤالك فالكومونتير", box=BIGMAP),
   P("ونتا، شنو اللي غادي", ["woman", "man"], [(0, "شنو غادي دير؟"), (1, "كتب لينا", "gold")]),
   dict(k="text", at="سنة سعيدة", text="سنة سعيدة 2027 · مغاربة إيطاليا"),
 ])),
]

THUMB = dict(
  title=[("فاتورة الطبيب قبل 31 دجنبر", (236, 196, 96)), "والميزانية اليوم فمجلس الشيوخ", "الضو 2027 والبلاكات فالمغرب"],
  num="19%", numsub="كترجع ليك من الفاتورات ديال الصحة",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
