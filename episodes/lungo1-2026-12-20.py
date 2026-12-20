import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-20.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-20-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-20-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_MAN = "QuiFinanza 17/12/2026 · Sky TG24 17/12 · Tgcom24 19/12 · ilPoliticoWeb 18/12 · NON ancora legge"
S_COLF = "INPS circ. 9/2026 · LeggiOggi 11/2/2026 · Money.it 14/7/2026 · InvestireOggi 17/12 · Centro Fiscale 22/11"
S_INPS = "INPS Osservatorio stranieri 10/12/2026 · ANSA 10/12 · ANAP 16/12"
S_TARI = "D.Lgs. 147/2026 · Money.it 21/9/2026 · BusinessOnline 21/9 · D.Lgs. 117/2026 (TUIR) · QuiFinanza 11/9"
S_AGE = "INPS · AGI 20/10 · InformazioneFiscale · registro 16-19/12 · D.Lgs. 83/2026 · Min. Lavoro circ. 7185"
S_CASE = "Esempi di fantasia · calcoli nostri · tabella INPS 2026 (LeggiOggi, Money.it) · Centro Fiscale (1.549,37 €)"
S_MAR = "Bladi 11/12 e 12/12/2026 · BCE calendario TARGET · Bank Al-Maghrib · Office des changes (TelQuel, La Vie Éco 30/11)"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
AV = ["IMPORTO", "DATA DI SCADENZA", "CODICE AVVISO", "ENTE CREDITORE: INPS"]


def fmt(v):
    if float(v).is_integer():
        return f"{int(v):,}".replace(",", ".")
    return f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def BR(rows, unit=""):
    return [[l, v, (fmt(v) + (" " + unit if unit else "")).strip()] for l, v in rows]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · الميزانية: الثقة والتصويت", src=S_MAN, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="الحد 20 دجنبر 2026"),
   P(0.6, ["hijab", "elder", "worker"], [(0, "شنو الجديد؟"), (1, "والبانسيون؟", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["scale", "الميزانية", "21-22/12"], ["home", "الخدامة فالديور", "11/1"], ["users", "أرقام الإينبس", "4,77 mln"],
     ["trash", "التاري", "dal 1/1"], ["calendar", "الآجال", "31/12"], ["world", "المغرب", "DH · TARGET"]], gap=2.4),
   dict(k="map", view="italy", pins=["Bologna", "Torino"], labels=False, at="ومن بعد، مثال عملي", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="ومن المغرب، التحويلات", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["file-text", "المصادر", "green"], ["receipt-tax", "الكاف", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الميزانية: الثقة والتصويت", at="الخبر الأول: الميزانية"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="هاد السيمانة هي السيمانة", box=BIGMAP),
   dict(k="steps", at="المناقشة فالقاعة بدات", box=WIDE, steps=[
     ["القاعة", "20/12"], ["الثقة", "21/12"], ["التصويت", "22/12"], ["الشيوخ", "≤ 31/12"]], gap=2.2, check_after=99),
   dict(k="calendar", at="التصويت على الثقة مبرمج", box=WIDE, day=21, month=12, sub="fiducia · dalle 19:00"),
   dict(k="calendar", at="والتصويت الأخير فمجلس النواب نهار الثلاثاء، جوج", box=WIDE, day=22, month=12, sub="voto finale Camera"),
   dict(k="vs", at="كاين حل اسمو التسيير", box=WIDE,
        right=dict(title="قبل 31/12", value="OK", sub="legge di bilancio", icon="check", color="green"),
        left=dict(title="من بعد", value="4", sub="esercizio provvisorio · max mesi", icon="calendar", color="gold"), gap=1.5),
   P("وشنو هي الثقة؟", ["office", "man"], [(0, "شنو هي الثقة؟"), (1, "نعم ولا الحكومة تطيح", "gold")]),
   dict(k="warn", text="بونوس جديد؟ شوف واش فالنص النهائي", at="سول راسك: واش داخل"),
   dict(k="warn", text="بزاف ديال الحوايج باقي ماشي قانون", at="علاش هادشي كيهمك؟"),
   dict(k="bars", at="مثلا، الضريبة الجديدة", box=BAR, bars=BR([["التحت", 23], ["الوسط", 33], ["الفوق", 43]], "%")),
   P("يعني الخدام العادي", ["worker", "hijab"], [(0, "كنشد 1.500 أورو"), (1, "ما كيتبدل والو", "red")]),
   dict(k="cards", at="وكاين حتى الكوطا", box=WIDE, cols=3, cards=[
     ["user", "كوطا 64", "emendamento"], ["credit-card", "كارطا الكبار", "300 € · over 75"], ["clock", "15% الليل", "2027"]], gap=1.6),
   dict(k="warn", text="باقي مشروع حتى الجريدة الرسمية", at="كلشي هادا باقي مشروع"),
   P("النصيحة ديالنا: ما تاخد", ["elder", "clerk"], [(0, "نستقال دابا؟"), (1, "ستنا القانون", "red")]),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · الخدامة فالديور: الكونتريبوطي", src=S_COLF, items=seq([
   dict(k="chapter", num="02", title="الخدامة فالديور والبادانطي", at=0.2),
   P("إلى كنتي خدامة فدار", ["hijab", "elder"], [(0, "خدامة فالديور"), (1, "وأنا المعلم", "gold")]),
   dict(k="calendar", at="كيتخلصو عادة من واحد", box=WIDE, day=10, month=1, sub="di solito 1-10 gennaio"),
   dict(k="vs", at="ولكن هاد العام، عشرة يناير", box=WIDE,
        right=dict(title="10 يناير", value="الحد", sub="domenica", icon="x", color="red"),
        left=dict(title="الأجل الجديد", value="11/1", sub="lunedì 11 gennaio 2027", icon="calendar", color="green"), gap=2.0),
   dict(k="big", at="من اليوم، باقي", text="22", sub="يوم"),
   dict(k="hub", at="شكون اللي كيخلص؟", box=HUBB, center=["building-bank", "الإينبس"],
        items=[["home", "العائلة", "blue"], ["user", "الخدامة", "green"], ["cash", "الكونتريبوطي", "gold"]], gap=1.2),
   dict(k="head", text="الجدول ديال الإينبس 2026", at="شحال على كل ساعة؟"),
   dict(k="rows", at="إلى كانت الساعة كتخلص حتى", rows=[
     ("الشريحة الأولى", "≤ 9,61 € · 1,70 € (0,43)", "إلى كانت الساعة كتخلص حتى"),
     ("الشريحة الثانية", "≤ 11,70 € · 1,92 € (0,48)", "إلى كانت الساعة بين"),
     ("الشريحة الثالثة", "> 11,70 € · 2,34 € (0,59)", "وإلى كانت الساعة فوق")]),
   dict(k="big", at="وكاين حالة خاصة", text="> 24 h", sub="1,24 € (0,31) · ore/settimana stesso datore"),
   dict(k="vs", at="خود مثال ديال ساعة", box=WIDE,
        right=dict(title="العائلة", value="1,27 €", sub="datore", icon="home", color="blue"),
        left=dict(title="الخدامة", value="0,43 €", sub="lavoratore", icon="user", color="green"), gap=1.5),
   dict(k="steps", at="كيفاش كيتحسب؟", box=WIDE, steps=[["الساعات", "ore"], ["× الكونتريبوطي", "€/h"], ["المجموع", "€"]], gap=1.5, check_after=99),
   dict(k="icons", at="كيفاش كتخلص العائلة؟", box=ICO, cols=3, items=[
     ["world", "الموقع", "blue"], ["receipt", "باغوبا", "green"], ["phone", "إيو", "gold"]], gap=1.2),
   dict(k="bars", at="وشنو مع الخلاص ديال الخدامة", box=BAR, bars=BR([["CS", 1193.84], ["BS", 1053.39], ["B", 983.16]], "€")),
   dict(k="big", at="واللي ما ساكناش معاه", text="8,30 €", sub="CS · non convivente · ora"),
   dict(k="warn", text="أرقام 2027: ما زال ما خرجوش", at="الأرقام الجديدة ديال"),
   P("علاش هادشي مهم للخدامة؟", ["hijab", "woman"], [(0, "علاش مهم؟"), (1, "البانسيون ديالك", "green")]),
   dict(k="map", view="north", pins=["Bologna"], labels=False, at="وإلى كنتي خدامة، تقدري", box=BIGMAP),
   P("وإلى كنتي نتا المعلم", ["man", "elder"], [(0, "نخلص فآخر نهار؟"), (1, "لا، بكري", "red")]),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · الأجانب فالإينبس: المغاربة التالتين", src=S_INPS, items=seq([
   dict(k="chapter", num="03", title="الأجانب فالإينبس", at=0.2),
   dict(k="calendar", at="نهار عشرة دجنبر", box=WIDE, day=10, month=12, sub="Osservatorio stranieri INPS"),
   dict(k="big", at="الرقم الكبير", text="4.767.519", sub="مسجل فالإينبس · 2025"),
   dict(k="hub", at="شكون هوما هاد الناس؟", box=HUBB, center=["users", "الأجانب"],
        items=[["briefcase", "خدامين", "blue"], ["user", "متقاعدين", "gold"], ["wallet", "دعم الدخل", "green"]], gap=1.4),
   dict(k="vs", at="وشوف كيفاش تبدلات", box=WIDE,
        right=dict(title="2016", value="3,08 mln", sub="lavoratori", icon="users", color="blue"),
        left=dict(title="2025", value="4,10 mln", sub="lavoratori", icon="users", color="green"), gap=1.5),
   dict(k="bars", at="والمغاربة؟ المغاربة", box=BAR, bars=BR([["رومانيا", 684939], ["ألبانيا", 458719], ["المغرب", 385147], ["الشينوا", 234336], ["أوكرانيا", 229214]], "")),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="يعني تمنية فالمية", box=BIGMAP),
   dict(k="vs", at="عدد الأجانب المتقاعدين", box=WIDE,
        right=dict(title="2016", value="215.611", sub="pensionati", icon="user", color="blue"),
        left=dict(title="2025", value="417.269", sub="pensionati", icon="user", color="gold"), gap=1.5),
   P("يعني الجيل الأول", ["elder", "man"], [(0, "جيت من زمان"), (1, "ودابا البانسيون", "gold")]),
   P("شنو كيعني هادشي ليك؟", ["worker", "hijab"], [(0, "شحال عندي؟"), (1, "شوف الكشف", "green")]),
   dict(k="doc", at="النصيحة: دخل للموقع", box=DOCB, title="ESTRATTO CONTO", rows=["ANNO", "DATORE DI LAVORO", "SETTIMANE", "CONTRIBUTI"], focus=0, tag="03 · ANNO", done=[], warn=[]),
   dict(k="doc", at="شنو كتشوف فيه؟", box=DOCB, title="ESTRATTO CONTO", rows=["ANNO", "DATORE DI LAVORO", "SETTIMANE", "CONTRIBUTI"], focus=2, tag="02 · SETTIMANE", done=[0, 1], warn=[]),
   dict(k="doc", at="إلى لقيتي شي عام خاوي", box=DOCB, title="ESTRATTO CONTO", rows=["ANNO", "DATORE DI LAVORO", "SETTIMANE", "CONTRIBUTI"], focus=3, tag="01 · CONTRIBUTI", done=[0, 1, 2], warn=[3]),
   dict(k="icons", at="وكلما بكري", box=ICO, cols=3, items=[
     ["receipt", "البوسطا باغا", "blue"], ["file-text", "الكونطرا", "green"], ["users", "الباترونا", "gold"]], gap=1.0),
   dict(k="warn", text="بلا كونطرا = ما كيتحسبش فالبانسيون", at="وإلى كنتي خدمتي بلا كونطرا"),
   P("هادا علاش الكونطرا", ["worker", "office"], [(0, "غير ورقة؟"), (1, "الحق ديالك", "green")]),
   dict(k="cta", at="والرسالة واضحة", text="البانسيون ديالك", sub="كتبنى من دابا"),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · التاري والخطيات من يناير", src=S_TARI, items=seq([
   dict(k="chapter", num="04", title="التاري والخطيات من يناير", at=0.2),
   dict(k="head", text="D.Lgs. 147/2026", at="كاين مرسوم تشريعي جديد", sub="TARI · dal 1/1/2027"),
   dict(k="vs", at="وهادا قانون، ماشي مشروع", box=WIDE,
        right=dict(title="مشروع", value="ddl", sub="manovra", icon="file-text", color="gold"),
        left=dict(title="قانون", value="1/1/2027", sub="D.Lgs. 147/2026", icon="check", color="green"), gap=1.5),
   P("أول تبديل: الأجل", ["man", "clerk"], [(0, "كريت دار جديدة"), (1, "صرح للكوموني", "blue")]),
   dict(k="map", view="italy", pins=["Torino", "Bologna", "Bari"], labels=False, at="الأجل ولا واحد فكاع إيطاليا", box=BIGMAP),
   dict(k="big", at="تسعين يوم من النهار", text="90", sub="يوم باش تصرح"),
   dict(k="calendar", at="إلى دخلتي لدار جديدة", box=WIDE, day=15, month=4, sub="ingresso 15/1 + 90 giorni"),
   dict(k="head", text="الخطيات", at="تاني تبديل: الخطيات"),
   dict(k="vs", at="إلى ما صرحتيش كاع", box=WIDE,
        right=dict(title="قبل", value="200%", sub="omessa · fino a", icon="trending-up", color="red"),
        left=dict(title="من 2027", value="100%", sub="minimo 50 €", icon="trending-down", color="green"), gap=1.5),
   dict(k="vs", at="وإلى صرحتي ولكن بالغلط", box=WIDE,
        right=dict(title="قبل", value="50-100%", sub="infedele", icon="trending-up", color="red"),
        left=dict(title="من 2027", value="40%", sub="infedele", icon="trending-down", color="green"), gap=1.5),
   dict(k="bars", at="مثال صغير: عائلة", box=BAR, bars=BR([["التاري", 200], ["الخطية", 200]], "€")),
   dict(k="big", at="وإلى كانت التاري تلاتين", text="50 €", sub="الحد الأدنى ديال الخطية"),
   dict(k="icons", at="ولاحظ حاجة", box=ICO, cols=2, items=[["file-text", "التصريح", "blue"], ["calendar", "الأقساط: الكوموني", "gold"]], gap=1.2),
   dict(k="head", text="TUIR · D.Lgs. 117/2026", at="وكاين قانون آخر", sub="dal 1/1/2027"),
   P("ولكن ما تخافش منو", ["worker", "office"], [(0, "ضريبة جديدة؟"), (1, "لا، غير الترتيب", "green")]),
   dict(k="steps", at="النصيحة ديالنا: إلى بدلتي", box=WIDE, steps=[["بدلتي الدار", "casa"], ["صرح", "90 gg"], ["خلي النسخة", "copia"]], gap=1.5, check_after=99),
   P("وإلى كنتي كتكري", ["hijab", "man"], [(0, "شكون يخلص التاري؟"), (1, "شوف الكونطرا", "gold")]),
   dict(k="warn", text="ورقة من الكوموني؟ قراها ولا سير للكاف", at="وإلى جاتك شي ورقة"),
   dict(k="cta", at="وإلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="ودابا نمشيو للآجال", box=BIGMAP),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · الآجال ديال آخر العام", src=S_AGE, items=seq([
   dict(k="chapter", num="05", title="الآجال ديال آخر العام", at=0.2),
   dict(k="big", at="باقي حداش يوم", text="11", sub="يوم على آخر العام"),
   dict(k="calendar", at="أولا، الأدي", box=WIDE, day=23, month=12, sub="ADI · ricarica · ISEE ≤ 10.140 €"),
   P("تانيا، البونوس ديال الماماوات", ["hijab", "child"], [(0, "60 أورو فالشهر؟"), (1, "قبل 31 دجنبر", "green")]),
   dict(k="bars", at="ستين أورو فالشهر", box=BAR, bars=BR([["شهر واحد", 60], ["تمنية شهور", 480], ["العام كامل", 720]], "€")),
   dict(k="warn", text="الخدامات فالديور ما داخلينش", at="وما تنساش: الخدامات"),
   dict(k="calendar", at="تالتا، الإيزي", box=WIDE, day=31, month=12, sub="ISEE 2026 scade"),
   dict(k="map", **MED, route=["Bologna", "Nador", "plane"], at="وإلى عندك دار ولا جزء", box=BIGMAP),
   dict(k="big", at="وعلى ذكر الأسينيو أونيكو", text="3,2%", sub="assegno unico 2027 · da febbraio"),
   dict(k="vs", at="رابعا، البانسيون ديال يناير", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="lunedì", icon="mailbox", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="martedì", icon="building-bank", color="blue"), gap=1.5),
   dict(k="bars", at="مثلا، بانسيون ديال تسع مية", box=BAR, bars=BR([["2026", 900], ["2027", 928.8]], "€")),
   dict(k="calendar", at="خامسا، الكونتريبوطي", box=WIDE, day=11, month=1, sub="contributi colf ott-dic"),
   dict(k="steps", at="سادسا، الديكري فلوسي", box=WIDE, steps=[["الفلاحة", "12/1"], ["السياحة", "9/2"], ["العامة", "16/2"], ["العائلة", "18/2"]], gap=1.6, check_after=99),
   P("والطلب كيديرو المعلم", ["worker", "man"], [(0, "بغيت كونطرا بالفلوس"), (1, "راه نصاب!", "red")]),
   dict(k="calendar", at="سابعا، التجديد ديال البيرميسو", box=WIDE, day=20, month=3, sub="scade 20/3 · domanda entro il 20/12"),
   dict(k="bars", at="والتكلفة ديال الكيت", box=BAR, bars=BR([["عام", 116.46], ["عامين", 126.46]], "€")),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], labels=False, at="تامنا، إلى غادي تسافر", box=BIGMAP),
   dict(k="calendar", at="والصولد ديال الشتا", box=WIDE, day=5, month=1, sub="saldi invernali · molte regioni"),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="تاسعا، إلى غادي تسافر للمغرب", box=BIGMAP),
   dict(k="icons", at="وخود معاك الباسبور", box=ICO, cols=3, items=[["e-passport", "الباسبور", "blue"], ["id", "البيرميسو", "green"], ["receipt", "الريسيفوطا", "gold"]], gap=1.0),
   P("سيفي هاد الفيديو، باش", ["girl", "woman"], [(0, "اللائحة!"), (1, "سيفيها", "green")]),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال: نحسبو الكونتريبوطي", src=S_CASE, items=seq([
   dict(k="chapter", num="06", title="مثال: نحسبو الكونتريبوطي", at=0.2),
   dict(k="cards", at="عندنا تلاتة ديال الخدامات", box=WIDE, cols=3, cards=[
     ["home", "زينب", "Bologna · 20 h"], ["user", "حسن", "Torino · 30 h"], ["heart", "خديجة", "10 h"]], gap=1.4),
   dict(k="map", view="north", pins=["Bologna"], labels=False, at="المثال الأول: زينب", box=BIGMAP),
   P("كتخدم عشرين ساعة", ["hijab", "elder"], [(0, "20 ساعة · 9 أورو"), (1, "1,70 فالساعة", "gold")]),
   dict(k="steps", at="التلت شهور فيهم تقريبا", box=WIDE, steps=[["20 × 13", "260 h"], ["× 1,70 €", "442 €"]], gap=2.0, check_after=99),
   dict(k="big", at="هادا هو المجموع", text="442 €", sub="قبل 11 يناير"),
   dict(k="vs", at="منهم، الجزء ديال زينب", box=WIDE,
        right=dict(title="العائلة", value="330,20 €", sub="datore", icon="home", color="blue"),
        left=dict(title="زينب", value="111,80 €", sub="lavoratrice", icon="user", color="green"), gap=2.0),
   dict(k="big", at="وإلى بقات زينب", text="1.768 €", sub="فالعام"),
   dict(k="hub", at="وزيدها هادي", box=HUBB, center=["receipt-tax", "الضرائب"],
        items=[["home", "العائلة", "blue"], ["coin-euro", "1.549,37 €", "green"], ["receipt", "الإيصالات", "gold"]], gap=1.2),
   dict(k="map", view="north", pins=["Torino"], labels=False, at="المثال الثاني: حسن", box=BIGMAP),
   P("تلاتين ساعة فوق", ["man", "elder"], [(0, "30 ساعة"), (1, "1,24 تابت", "gold")]),
   dict(k="steps", at="تلاتين ضرب تلطاش", box=WIDE, steps=[["30 × 13", "390 h"], ["× 1,24 €", "483,60 €"]], gap=2.0, check_after=99),
   dict(k="big", at="الجزء ديال حسن", text="120,90 €", sub="على حسن"),
   P("المثال الثالث: خديجة", ["woman", "office"], [(0, "12 أورو فالساعة"), (1, "2,34 فالساعة", "gold")]),
   dict(k="bars", at="مية وتلاتين ساعة", box=BAR, bars=BR([["زينب", 442], ["حسن", 483.6], ["خديجة", 304.2]], "€")),
   dict(k="doc", at="كيفاش تقرا الإشعار", box=DOCB, title="AVVISO DI PAGAMENTO", rows=AV, focus=0, tag="04", done=[], warn=[]),
   dict(k="doc", at="السطر الأول: المبلغ", box=DOCB, title="AVVISO DI PAGAMENTO", rows=AV, focus=0, tag="04 · IMPORTO", done=[], warn=[]),
   dict(k="doc", at="السطر الثاني: التاريخ", box=DOCB, title="AVVISO DI PAGAMENTO", rows=AV, focus=1, tag="03 · SCADENZA", done=[0], warn=[]),
   dict(k="doc", at="السطر الثالث: الكود", box=DOCB, title="AVVISO DI PAGAMENTO", rows=AV, focus=2, tag="02 · CODICE", done=[0, 1], warn=[]),
   dict(k="doc", at="والسطر الرابع: الجهة", box=DOCB, title="AVVISO DI PAGAMENTO", rows=AV, focus=3, tag="01 · INPS", done=[0, 1, 2], warn=[]),
   dict(k="steps", at="والأخطاء اللي خاصك", box=WIDE, bad=True, steps=[["ساعات قل", "ore"], ["كاش بلا كونطرا", "nero"], ["من بعد الأجل", "ritardo"], ["سالات الخدمة", "10 gg"]], gap=2.4, check_after=99),
   P("ورابعا، إلى سالات", ["hijab", "clerk"], [(0, "سالات الخدمة"), (1, "10 أيام", "red")]),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب: التحويلات والدرهم", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب: التحويلات والدرهم", at=0.2),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="الخبر الأول: إلى باغي", box=BIGMAP),
   dict(k="cards", at="هاد العام، عيد الميلاد", box=WIDE, cols=2, cards=[["calendar", "25/12", "venerdì"], ["calendar", "1/1", "venerdì"]], gap=1.4),
   dict(k="vs", at="مسدود من الجمعة خمسة", box=WIDE,
        right=dict(title="مسدود", value="25-27/12", sub="TARGET chiuso", icon="x", color="red"),
        left=dict(title="مسدود", value="1-3/1", sub="TARGET chiuso", icon="x", color="red"), gap=2.5),
   dict(k="icons", at="أما أربعة وعشرين", box=ICO, cols=2, items=[["calendar", "24/12 خدمة", "green"], ["calendar", "31/12 خدمة", "green"]], gap=1.0),
   dict(k="steps", at="إلى صيفطتي الفلوس من البنكة", box=WIDE, steps=[["24/12 فالعشية", "ordine"], ["28/12", "lunedì"]], gap=2.0, check_after=99),
   dict(k="steps", at="وإلى صيفطتي نهار واحد", box=WIDE, steps=[["31/12 فالعشية", "ordine"], ["4/1", "lunedì"]], gap=2.0, check_after=99),
   P("والمغرب ماشي فالمنطقة", ["man", "clerk"], [(0, "علاش كيتعطل؟"), (1, "ماشي SEPA", "gold")]),
   dict(k="hub", at="النصيحة: صيفط قبل", box=HUBB, center=["cash", "قارن"],
        items=[["percentage", "الكومسيون", "red"], ["clock", "الوقت", "blue"], ["coin-euro", "السعر", "gold"]], gap=1.0),
   dict(k="icons", at="وخلي ديما الإيصال", box=ICO, cols=2, items=[["receipt", "الإيصال", "blue"], ["building-bank", "الحساب فالمغرب", "green"]], gap=1.5),
   dict(k="big", at="وعلى ذكر التحويلات", text="116,8", sub="mld DH · gen-ott 2026 · +13,2%"),
   dict(k="bars", at="يعني تلطاش فالمية", box=BAR, bars=BR([["2025", 103.18], ["2026", 116.8]], "")),
   dict(k="head", text="الأورو فات 11 درهم", at="الخبر الثاني: الأورو"),
   dict(k="bars", at="على حسب الأسعار المرجعية", box=BAR, bars=BR([["11/11", 10.892], ["9/12", 11.022]], "")),
   dict(k="vs", at="شنو كيعني هادشي فالجيب؟", box=WIDE,
        right=dict(title="11/11", value="54.460", sub="DH · 5.000 €", icon="coin-euro", color="blue"),
        left=dict(title="9/12", value="55.110", sub="DH · 5.000 €", icon="coin-euro", color="green"), gap=2.5),
   dict(k="big", at="يعني تقريبا ستة مية", text="650", sub="DH in più · 5.000 €"),
   dict(k="warn", text="سعر مرجعي: البنكة كتعطي أقل", at="ولكن رد البال: هادا"),
   dict(k="map", view="maroc", pins=["Casablanca"], labels=False, at="وحتى حاجة لكل واحد", box=BIGMAP),
   dict(k="vs", at="إلى عندك البيرميسو العادي", box=WIDE,
        right=dict(title="البيرميسو", value="6", sub="mesi fuori Italia · max", icon="id", color="gold"),
        left=dict(title="الكارطا", value="12", sub="mesi fuori UE · max", icon="id", color="blue"), gap=2.0),
   P("ونتمناو لكل اللي", ["man", "hijab", "child"], [(0, "طريق سالمة"), (2, "عطلة زوينة", "green")]),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2),
   P("السؤال الأول، من فاطمة", ["hijab", "clerk"], [(0, "جوج عائلات؟"), (1, "كل وحدة كتخلص", "green")]),
   dict(k="icons", at="والقاعدة ديال أكثر", box=ICO, cols=2, items=[["home", "عائلة 1", "blue"], ["home", "عائلة 2", "green"]], gap=1.0),
   P("السؤال الثاني، من يوسف", ["worker", "office"], [(0, "ما خلصش؟"), (1, "شوف الكشف", "gold")]),
   dict(k="steps", at="أولا شوف الكشف", box=WIDE, steps=[["الكشف", "INPS"], ["المعلم", "parla"], ["الباترونا", "aiuto"]], gap=1.8, check_after=99),
   P("السؤال الثالث، من نادية", ["woman", "elder"], [(0, "بديت فدجنبر"), (1, "قبل 11 يناير", "green")]),
   P("السؤال الرابع، من كريم", ["man", "clerk"], [(0, "1.800 أورو؟"), (1, "ما كيتبدل والو", "red")]),
   P("السؤال الخامس، من سعيد", ["elder", "office"], [(0, "الكوطا 64؟"), (1, "باقي مشروع", "gold")]),
   dict(k="warn", text="ما تستقالش قبل القانون", at="ما تستقالش، وما تقدم"),
   P("السؤال السادس، من هند", ["hijab", "clerk"], [(0, "دار جديدة"), (1, "سول الكوموني", "blue")]),
   dict(k="map", **MED, route=["Torino", "Casablanca", "plane"], at="السؤال السابع، من عمر"),
   dict(k="calendar", at="والجمعة خمسة وعشرين مسدودة", box=WIDE, day=25, month=12, sub="TARGET chiuso"),
   P("السؤال الثامن، من ليلى", ["hijab", "child"], [(0, "البونوس؟"), (1, "للأسف لا", "red")]),
   dict(k="bars", at="السؤال التاسع، من رشيد", box=BAR, bars=BR([["المغاربة فالإينبس", 385147]], "")),
   P("السؤال العاشر، من سناء", ["woman", "clerk"], [(0, "نسيت نصرح؟"), (1, "100% · 50 €", "red")]),
   P("السؤال الحاداش، من إدريس", ["elder", "clerk"], [(0, "علاش صغيرة؟"), (1, "شوف الكيدولينو", "gold")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الخلاصة والتواريخ", src=S_QA, items=seq([
   dict(k="chapter", num="09", title="الخلاصة والتواريخ", at=0.2),
   dict(k="rows", at="الخبر الأول: الميزانية", rows=[
     ("الميزانية", "21/12 · 22/12", "الخبر الأول: الميزانية"),
     ("الخدامة فالديور", "11/1 · 1,24-2,34 €", "الخبر الثاني: الكونتريبوطي"),
     ("الإينبس", "4,77 mln · 385.147", "الخبر الثالث: الإينبس"),
     ("التاري 2027", "90 gg · 100% / 40%", "الخبر الرابع: التاري"),
     ("الآجال", "23/12 · 31/12 · 4/1", "الخبر الخامس: الآجال"),
     ("المغرب", "TARGET · 11 DH", "ومن المغرب: التحويلات"),
   ]),
   dict(k="steps", at="والتواريخ بالترتيب", box=WIDE, steps=[
     ["الميزانية", "21-22/12"], ["الأدي", "23/12"], ["الإيزي", "31/12"], ["البانسيون", "4/1"], ["الخدامة", "11/1"], ["الكليك داي", "12/1"]], gap=1.6, check_after=99),
   dict(k="hub", at="تلاتة ديال النصائح", box=HUBB, center=["clipboard-check", "3 نصائح"],
        items=[["calculator", "حسب الساعات", "blue"], ["alert-triangle", "ستنا القانون", "red"], ["cash", "صيفط بكري", "green"]], gap=1.5),
   P("وإلى بغيتي ترجع", ["hijab", "elder"], [(0, "سيفي الفيديو"), (1, "وصيفطو", "green")]),
   dict(k="cta", at="ابوني فالقناة، كل", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="calendar", at="ونهار الثلاثاء، غادي", box=WIDE, day=22, month=12, sub="voto finale Camera"),
   dict(k="map", **MED, route=["Roma", "Casablanca", "plane"], at="ونتا، شنو أكثر"),
 ])),
]

THUMB = dict(
  title=[("عندك خدامة فالدار؟", (236, 196, 96)), "الكونتريبوطي قبل 11 يناير", "والميزانية: التصويت الثلاثاء"],
  num="1,70 €", numsub="فالساعة: الكونتريبوطي ديال الخدامة",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
