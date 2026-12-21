import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-21.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-21-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-21-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_RIC = "Art. 29 D.Lgs. 286/1998 · GU n. 274 del 24/11/2026 (+3,2% provvisorio) · QuiFinanza 29/11 · PMI.it 7/12 · calcoli nostri"
S_AS = "QuiFinanza 29/11/2026 · PMI.it 7/12/2026 · Finanza.com 30/11 · InvestireOggi · L. 199/2025 · stime +3,2%"
S_MAN = "Tgcom24 20/12 · QuiFinanza 17/12 e 21/12 · Giornale di Puglia 21/12 · The Social Post 21/12 · NON ancora legge"
S_FIN = "L. 199/2025 · Studio Garbelli 2/11 · Money.it 3/12 · D.Lgs. 117/2026 (TUIR) · D.Lgs. 147/2026 (TARI) · registro 19-20/12"
S_GAS = "ARERA dco 494/2026 · Sky TG24 18/12 · QuiFinanza 18/12 · Il Politico Web 18/12 · IEEFA (media UE) · ARERA bonus sociale"
S_CASE = "Esempi di fantasia · calcoli nostri · art. 29 TUI · Assolombarda · InfoImmigrazione · registro 12/11"
S_MAR = "finances.gov.ma 7/12 · L-Frii 11/12 · Auditus 9/12 · Bladi 9/12 e 17/12 · Le360 16/12 · Alyaoum24 2/12 (Office des changes)"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
CU = ["ANNO", "GIORNI DI LAVORO", "REDDITI DI LAVORO DIPENDENTE", "RITENUTE IRPEF"]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · التجمع العائلي 2027: الدخل الجديد", src=S_RIC, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="الاثنين 21 دجنبر 2026"),
   P(0.6, ["man", "hijab", "elder"], [(0, "باغي نجيب المرا"), (1, "شحال خاص؟", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["users", "التجمع العائلي", "2027"], ["wallet", "الأسينيو سوسيالي", "563 €"], ["scale", "الميزانية", "21-22/12"],
     ["calendar", "شنو كيسالي", "31/12"], ["flame", "الغاز", "ARERA"], ["world", "المغرب", "LF 2027"]], gap=2.2),
   dict(k="map", **MED, route=["Brescia", "Khouribga", "plane"], at="ومن بعد، مثال عملي", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["file-text", "المصادر", "green"], ["receipt-tax", "الكاف", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="التجمع العائلي 2027", at="الخبر الأول: التجمع العائلي"),
   P("إلى باغي تجيب المرا، ولا الراجل", ["man", "hijab", "child"], [(0, "نجيب العائلة"), (1, "شحال الدخل؟", "gold")]),
   dict(k="hub", at="القاعدة هي هادي", box=HUBB, center=["wallet", "الأسينيو"],
        items=[["user", "النص للمرا", "blue"], ["users", "النص للولد", "green"], ["home", "السكن", "gold"]], gap=1.4),
   dict(k="warn", text="جوج ولاد ولا كثر تحت 14 عام: × 2", at="وإلى جبتي جوج ولاد"),
   dict(k="calendar", at="الحكومة نشرات فالجريدة الرسمية", box=WIDE, day=24, month=11, sub="GU n. 274 · +3,2% provvisorio"),
   dict(k="vs", at="الأسينيو سوسيالي كان", box=WIDE,
        right=dict(title="2026", value="546,24 €", sub="al mese", icon="wallet", color="blue"),
        left=dict(title="2027", value="563,72 €", sub="al mese · stima", icon="wallet", color="green"), gap=1.8),
   dict(k="big", at="يعني فالعام، على تلطاش", text="7.328 €", sub="فالعام · 13 شهر"),
   dict(k="bars", at="إلى باغي تجيب غير المرا", box=BAR, bars=BR([["2026", 10651.68], ["2027", 10992.54]], "€")),
   dict(k="big", at="يعني تقريبا تسع مية وستاش", text="916 €", sub="فالشهر · 12 شهر"),
   dict(k="vs", at="وإلى باغي تجيب المرا وولد", box=WIDE,
        right=dict(title="المرا", value="10.993 €", sub="coniuge · 2027", icon="user", color="blue"),
        left=dict(title="المرا وولد", value="14.657 €", sub="o 2 figli < 14", icon="users", color="gold"), gap=1.8),
   dict(k="warn", text="أرقام محسوبين: الرسمي كينشرو الإينبس", at="رد البال: هاد الأرقام"),
   dict(k="icons", at="ومن غير الدخل", box=ICO, cols=2, items=[["home", "السكن", "blue"], ["certificate", "الإيدونيتا", "green"]], gap=1.2),
   dict(k="map", view="north", pins=["Brescia"], labels=False, at="وفالفصل السادس", box=BIGMAP),
   P("وعلاش هاد الخبر مهم دابا؟", ["worker", "woman"], [(0, "نجمع الوراق فالشتا"), (1, "والعائلة فالصيف", "green")]),
   dict(k="big", at="الفرق ديال تلت مية", text="+341 €", sub="2026 · 2027"),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · الأسينيو سوسيالي 2027", src=S_AS, items=seq([
   dict(k="chapter", num="02", title="الأسينيو سوسيالي 2027", at=0.2),
   P("اللي كيهم بزاف ديال الواليدين", ["elder", "woman"], [(0, "ما عنديش بانسيون"), (1, "كاين الأسينيو", "green")]),
   dict(k="hub", at="شنو هو؟ هو مساعدة", box=HUBB, center=["building-bank", "الإينبس"],
        items=[["user", "الكبار", "blue"], ["wallet", "دخل قليل", "gold"], ["home", "فإيطاليا", "green"]], gap=1.2),
   dict(k="big", at="الزيادة من يناير", text="17,48 €", sub="فالشهر"),
   dict(k="big", at="يعني تقريبا ميتين وسبعة", text="227 €", sub="فالعام"),
   dict(k="warn", text="زيادة مؤقتة: من بعد التصحيح", at="وهاد الزيادة مؤقتة"),
   dict(k="cards", at="شكون عندو الحق؟", box=WIDE, cols=3, cards=[
     ["calendar", "السن", "67 + 1 mese"], ["home", "الإقامة", "10 anni"], ["wallet", "الدخل", "≤ 7.328 €"]], gap=2.5),
   dict(k="vs", at="أولا، السن", box=WIDE,
        right=dict(title="2026", value="67", sub="anni", icon="user", color="blue"),
        left=dict(title="2027", value="67 + 1", sub="anni + mese", icon="user", color="gold"), gap=1.8),
   dict(k="map", view="italy", pins=["Torino", "Roma"], labels=False, at="تانيا، الإقامة", box=BIGMAP),
   dict(k="bars", at="تالتا، الدخل", box=BAR, bars=BR([["ما مزوجش", 7328.36], ["مزوجين", 14656.72]], "€")),
   dict(k="text", at="وقبل الحساب، ما تخلطش", text="البانسيون = الخدمة · الأسينيو = الحاجة"),
   dict(k="map", view="north", pins=["Torino"], labels=False, at="خود مثال: الحاج أحمد", box=BIGMAP),
   P("ما مزوجش، عندو دخل", ["elder", "clerk"], [(0, "عندي 3.000 أورو"), (1, "كتاخد الفرق", "green")]),
   dict(k="steps", at="نحسبو: سبعة آلاف", box=WIDE, steps=[["7.328 − 3.000", "4.328 €"], ["÷ 13", "332,95 €"]], gap=2.0, check_after=99),
   dict(k="vs", at="كتعطينا تقريبا تلت مية", box=WIDE,
        right=dict(title="2026", value="315 €", sub="al mese", icon="wallet", color="blue"),
        left=dict(title="2027", value="333 €", sub="al mese", icon="wallet", color="green"), gap=1.5),
   dict(k="steps", at="واش كيجي بوحدو؟", box=WIDE, steps=[["الطلب", "INPS · SPID"], ["الباترونا", "aiuto"], ["الخلاص", "mese dopo"]], gap=2.2, check_after=99),
   dict(k="calendar", at="إلى درتي الطلب فدجنبر", box=WIDE, day=1, month=1, sub="domanda dicembre · pagamento gennaio"),
   dict(k="hub", at="وعلاش هاد الرقم كيهم حتى الشباب؟", box=HUBB, center=["wallet", "الأسينيو"],
        items=[["users", "التجمع العائلي", "blue"], ["id", "الكارطا", "green"]], gap=1.5),
   P("النصيحة ديالنا: إلى عندك الواليدين", ["man", "elder"], [(0, "بابا عندو الحق؟"), (1, "سير للباترونا", "green")]),
   dict(k="icons", at="وزيد خلي معاك ديما", box=ICO, cols=2, items=[["receipt", "البوسطا باغا", "blue"], ["file-text", "السي أو", "green"]], gap=1.0),
   dict(k="cta", at="وإلى عندك سؤال على الحالة", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · الميزانية: الثقة اليوم", src=S_MAN, items=seq([
   dict(k="chapter", num="03", title="الميزانية: الثقة اليوم", at=0.2),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="هاد السيمانة هي السيمانة", box=BIGMAP),
   dict(k="calendar", at="والتصويت على الثقة مبرمج", box=WIDE, day=21, month=12, sub="fiducia · voto dalle 19:00"),
   P("شنو هي الثقة؟", ["office", "man"], [(0, "شنو هي الثقة؟"), (1, "نعم ولا الحكومة تطيح", "gold")]),
   dict(k="steps", at="ومن بعد، نهار الثلاثاء", box=WIDE, steps=[
     ["الثقة", "21/12"], ["النواب", "22/12"], ["الشيوخ", "dopo Natale"], ["القانون", "≤ 31/12"]], gap=2.0, check_after=99),
   dict(k="vs", at="كاين حل اسمو التسيير", box=WIDE,
        right=dict(title="قبل 31/12", value="OK", sub="legge di bilancio", icon="check", color="green"),
        left=dict(title="من بعد", value="4", sub="esercizio provvisorio · max mesi", icon="calendar", color="gold"), gap=1.5),
   dict(k="big", at="وصححات سبعة ديال القواعد", text="7", sub="correzioni · domenica 20/12"),
   dict(k="icons", at="مثلا، تعديل على الأثمنة", box=ICO, cols=2, items=[["building-hospital", "دور الرعاية: تحيد", "red"], ["receipt-tax", "التسوية: الكومونات", "gold"]], gap=1.8),
   dict(k="cards", at="بحال الإيمو والتاري", box=WIDE, cols=3, cards=[["home", "الإيمو", "IMU"], ["trash", "التاري", "TARI"], ["car", "الخطيات", "multe"]], gap=1.0),
   P("يعني إلى عندك ديون قديمة", ["man", "clerk"], [(0, "عندي ديون للكوموني"), (1, "تبع الكوموني ديالك", "gold")]),
   dict(k="head", text="شنو فالنص؟", at="وشنو كاين فالنص"),
   dict(k="bars", at="أولا الضريبة على الدخل", box=BAR, bars=BR([["التحت", 23], ["الوسط", 33], ["الفوق", 43]], "%")),
   P("يعني الخدام العادي", ["worker", "hijab"], [(0, "كنشد 1.500 أورو"), (1, "ما كيتبدل والو", "red")]),
   dict(k="cards", at="تانيا، البونوس ديال الماماوات ديال ميات", box=WIDE, cols=3, cards=[
     ["heart", "الماماوات", "100 € · 2027"], ["user", "الآبي سوسيالي", "2027"], ["briefcase", "التشغيل", "incentivi"]], gap=1.6),
   dict(k="warn", text="باقي مشروع حتى الجريدة الرسمية", at="ولكن العبرة هي هادي"),
   P("ما تبني حتى قرار", ["elder", "clerk"], [(0, "شفتها فالواتساب"), (1, "شوف المصدر", "red")]),
   dict(k="steps", at="حنا كنتبعو المراحل", box=WIDE, steps=[["النواب", "22/12"], ["الشيوخ", "Senato"], ["الجريدة", "GU"]], gap=1.6, check_after=99),
   dict(k="vs", at="ونفكرك بحاجة", box=WIDE,
        right=dict(title="2026 · قانون", value="60 €", sub="domanda entro 31/12", icon="check", color="green"),
        left=dict(title="2027 · مشروع", value="100 €", sub="ddl bilancio", icon="file-text", color="gold"), gap=1.8),
   dict(k="calendar", at="وفالنشرة الجاية", box=WIDE, day=22, month=12, sub="voto finale Camera · sera"),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · شنو كيسالي فـ31 دجنبر", src=S_FIN, items=seq([
   dict(k="chapter", num="04", title="شنو كيسالي وشنو كيبقى", at=0.2),
   dict(k="big", at="باقي عشرة ديال الأيام", text="10", sub="أيام على آخر العام"),
   dict(k="doc", at="أولا، الضريبة ديال خمسطاش", box=DOCB, title="BUSTA PAGA", rows=["MAGGIORAZIONE NOTTURNA", "IMPOSTA SOSTITUTIVA 15%", "IMPOSTA SOSTITUTIVA 5%", "NETTO"], focus=1, tag="15% · 31/12", done=[0], warn=[]),
   dict(k="vs", at="الميزانية الجديدة بغات تمددها", box=WIDE,
        right=dict(title="2026", value="15%", sub="fino a 1.500 €", icon="check", color="green"),
        left=dict(title="2027", value="؟", sub="ddl · art. 7", icon="file-text", color="gold"), gap=1.6),
   P("وإلى كنتي خدام فالمطاعم", ["worker", "office"], [(0, "خدام فالمطعم"), (1, "باقي مشروع", "gold")]),
   dict(k="doc", at="تانيا، الضريبة ديال خمسة", box=DOCB, title="BUSTA PAGA", rows=["MAGGIORAZIONE NOTTURNA", "IMPOSTA SOSTITUTIVA 15%", "IMPOSTA SOSTITUTIVA 5%", "NETTO"], focus=2, tag="5% · 31/12", done=[0, 1], warn=[]),
   dict(k="bars", at="تالتا، البونوس ديال الماماوات", box=BAR, bars=BR([["شهر واحد", 60], ["العام كامل", 720]], "€")),
   dict(k="calendar", at="الطلب كيسالي واحد وتلاتين", box=WIDE, day=31, month=12, sub="bonus mamme 2026 · domanda"),
   dict(k="warn", text="الخدامات فالديور ما داخلينش", at="والخدامات فالديور ما داخلينش"),
   P("رابعا، الإعفاء ديال الكونتريبوطي", ["hijab", "child"], [(0, "عندي 3 ولاد"), (1, "كيسالي 31/12", "red")]),
   dict(k="head", text="شنو كيبقى فـ2027", at="وشنو اللي كيبقى؟"),
   dict(k="bars", at="الشرائح ديال الضريبة على الدخل باقيين", box=BAR, bars=BR([["حتى 28.000", 23], ["حتى 50.000", 33], ["الفوق", 43]], "%")),
   dict(k="cards", at="الضريبة ديال واحد فالمية", box=WIDE, cols=2, cards=[["chart-bar", "البريمات", "1% · ≤ 5.000 €"], ["credit-card", "البونات", "1.000 / 2.000 €"]], gap=2.4),
   dict(k="head", text="TUIR · D.Lgs. 117/2026", at="وكاين قانون جديد من واحد يناير", sub="dal 1/1/2027"),
   P("هادا كيبدل الترتيب", ["man", "clerk"], [(0, "ضريبة جديدة؟"), (1, "لا، غير الترتيب", "green")]),
   dict(k="vs", at="وحتى فالتاري", box=WIDE,
        right=dict(title="التصريح", value="90", sub="giorni · dal 1/1/2027", icon="calendar", color="blue"),
        left=dict(title="الخطية", value="100%", sub="minimo 50 €", icon="alert-triangle", color="red"), gap=1.8),
   dict(k="map", view="italy", pins=["Bologna", "Napoli"], labels=False, at="النصيحة ديالنا: شوف البوسطا", box=BIGMAP),
   dict(k="steps", at="وقارنهم سطر بسطر", box=WIDE, steps=[["دجنبر", "busta"], ["يناير", "busta"], ["قارن", "NETTO"]], gap=1.6, check_after=99),
   P("ونتي، إلى كنتي ماما", ["hijab", "woman"], [(0, "جوج ولاد"), (1, "قبل 31 دجنبر", "green")]),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · الغاز والآجال", src=S_GAS, items=seq([
   dict(k="chapter", num="05", title="الغاز والآجال", at=0.2),
   dict(k="calendar", at="نبداو بالغاز", box=WIDE, day=16, month=12, sub="ARERA · dco 494/2026"),
   dict(k="hub", at="شكون هوما؟ تقريبا", box=HUBB, center=["flame", "2,3 mln"],
        items=[["user", "فوق 75", "blue"], ["wallet", "البونوس", "green"], ["heart", "الإعاقة", "gold"]], gap=1.2),
   dict(k="big", at="التخفيض: تقريبا تلطاش", text="13 €", sub="فالعام · لكل عداد"),
   dict(k="vs", at="من واحد أبريل", box=WIDE,
        right=dict(title="الملاحظات", value="20/1", sub="consultazione", icon="file-text", color="gold"),
        left=dict(title="البداية", value="1/4/2027", sub="se approvato", icon="calendar", color="blue"), gap=1.6),
   dict(k="map", **MED, at="وعلاش كيهضرو على الزيادة؟", box=BIGMAP),
   dict(k="bars", at="واحد المعهد ديال دراسات", box=BAR, bars=BR([["2026", 1103], ["2027", 1324]], "€")),
   dict(k="warn", text="متوسط أوروبي ومحاكاة: ماشي ثمن فإيطاليا", at="ولكن رد البال: هادا متوسط"),
   dict(k="vs", at="البونوس سوسيالي ديال الضو والغاز", box=WIDE,
        right=dict(title="الإيزي", value="9.796 €", sub="automatico", icon="check", color="green"),
        left=dict(title="4 ولاد ولا كثر", value="20.000 €", sub="ISEE", icon="users", color="blue"), gap=1.8),
   dict(k="doc", at="تانيا، شوف فالفاتورة", box=DOCB, title="BOLLETTA GAS", rows=["PREZZO FISSO / VARIABILE", "SCADENZA OFFERTA", "SPESA MATERIA GAS", "TOTALE"], focus=0, tag="02 · PREZZO", done=[], warn=[]),
   dict(k="doc", at="وإمتى كيسالي العقد", box=DOCB, title="BOLLETTA GAS", rows=["PREZZO FISSO / VARIABILE", "SCADENZA OFFERTA", "SPESA MATERIA GAS", "TOTALE"], focus=1, tag="01 · SCADENZA", done=[0], warn=[]),
   dict(k="icons", at="تالتا، قارن العروض", box=ICO, cols=3, items=[["world", "البوابة", "blue"], ["calendar", "14 يوم", "green"], ["phone", "ما توقعش", "red"]], gap=1.4),
   P("ورابعا، إلى بغيتي تبدل", ["man", "woman"], [(0, "نبدل الشركة؟"), (1, "غالبا بالمجان", "green")]),
   dict(k="head", text="الآجال", at="ودابا الآجال"),
   dict(k="calendar", at="أولا، الإيزي ديالك", box=WIDE, day=31, month=12, sub="ISEE 2026 scade"),
   dict(k="map", **MED, route=["Bologna", "Nador", "plane"], at="وما تنساش الدار", box=BIGMAP),
   dict(k="vs", at="تالتا، البانسيون ديال يناير", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="lunedì", icon="mailbox", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="martedì", icon="building-bank", color="blue"), gap=1.5),
   dict(k="calendar", at="رابعا، الكونتريبوطي", box=WIDE, day=11, month=1, sub="contributi colf ott-dic"),
   dict(k="steps", at="خامسا، الكليك داي", box=WIDE, steps=[["الفلاحة", "12/1"], ["السياحة", "9/2"], ["العادية", "16/2"], ["العائلة", "18/2"]], gap=1.6, check_after=99),
   dict(k="calendar", at="سادسا، التجديد ديال البيرميسو", box=WIDE, day=21, month=3, sub="scade entro 21/3: rinnova ora"),
   P("سيفي هاد الفيديو، باش", ["girl", "woman"], [(0, "اللائحة!"), (1, "سيفيها", "green")]),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال: التجمع العائلي خطوة بخطوة", src=S_CASE, items=seq([
   dict(k="chapter", num="06", title="مثال: التجمع العائلي خطوة بخطوة", at=0.2),
   dict(k="cards", at="الأسماء ديال الخيال", box=WIDE, cols=3, cards=[
     ["user", "يوسف", "Brescia"], ["users", "كريم", "Torino"], ["heart", "نادية", "Bologna"]], gap=1.4),
   dict(k="map", **MED, route=["Brescia", "Khouribga", "plane"], at="المثال الأول: يوسف", box=BIGMAP),
   dict(k="bars", at="الدخل ديالو فالسي أو", box=BAR, bars=BR([["الحد", 10992.54], ["يوسف", 12400]], "€")),
   P("يعني يوسف فوق الحد", ["worker", "hijab"], [(0, "فوق الحد"), (1, "مزيان!", "green")]),
   dict(k="map", view="north", pins=["Torino"], labels=False, at="المثال الثاني: كريم", box=BIGMAP),
   dict(k="bars", at="الحد: تقريبا ربعطاش", box=BAR, bars=BR([["الحد", 14656.72], ["كريم", 13900]], "€")),
   P("شنو يدير؟ يقدر يستنى", ["man", "clerk"], [(0, "ناقصني 757 أورو"), (1, "ما تقدمش دابا", "red")]),
   dict(k="map", **MED, route=["Bologna", "Oujda", "plane"], at="المثال التالت: نادية", box=BIGMAP),
   dict(k="vs", at="الدخل ديال نادية", box=WIDE,
        right=dict(title="الحد", value="10.993 €", sub="coniuge", icon="scale", color="gold"),
        left=dict(title="نادية", value="11.200 €", sub="reddito", icon="user", color="green"), gap=1.6),
   dict(k="head", text="الخطوات", at="ودابا الخطوات"),
   dict(k="icons", at="الخطوة الأولى: الشروط", box=ICO, cols=2, items=[["id", "البيرميسو", "blue"], ["calendar", "عامين", "green"]], gap=1.4),
   dict(k="doc", at="كيفاش تقرا السي أو؟", box=DOCB, title="CERTIFICAZIONE UNICA", rows=CU, focus=0, tag="03 · ANNO", done=[], warn=[]),
   dict(k="doc", at="من بعد السطر ديال الأيام", box=DOCB, title="CERTIFICAZIONE UNICA", rows=CU, focus=1, tag="02 · GIORNI", done=[0], warn=[]),
   dict(k="doc", at="ومن بعد السطر ديال الدخل", box=DOCB, title="CERTIFICAZIONE UNICA", rows=CU, focus=2, tag="01 · REDDITI", done=[0, 1], warn=[]),
   dict(k="icons", at="الخطوة الثالثة: السكن", box=ICO, cols=2, items=[["home", "السكن", "blue"], ["certificate", "الإيدونيتا", "green"]], gap=1.0),
   dict(k="icons", at="الخطوة الرابعة: الوراق من المغرب", box=ICO, cols=4, items=[["file-text", "عقد الزواج", "blue"], ["file-certificate", "الازدياد", "green"], ["certificate", "الأبوستيل", "gold"], ["world", "الترجمة", "red"]], gap=1.0),
   dict(k="steps", at="الخطوة الخامسة", box=WIDE, steps=[["الطلب", "SPID"], ["النولا أوسطا", "150 gg"], ["الفيزا", "consolato"], ["8 أيام", "SUI"]], gap=2.6, check_after=99),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="الخطوة السابعة", box=BIGMAP),
   dict(k="calendar", at="مثال ديال التواريخ", box=WIDE, day=14, month=6, sub="15/1 + 150 giorni"),
   dict(k="warn", text="يناير: شمن رقم؟ سول الباترونا", at="وزيد عليها حاجة"),
   dict(k="steps", at="والأخطاء اللي خاصك تتفاداها", box=WIDE, bad=True, steps=[["بلا أبوستيل", "atti"], ["تحت الحد", "reddito"], ["بلا إيدونيتا", "casa"], ["8 أيام", "SUI"]], gap=2.0, check_after=99),
   P("وما تعطي فلوس لحتى واحد", ["elder", "man"], [(0, "نسرع ليك الملف"), (1, "هادا نصاب!", "red")]),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب: قانون المالية والبنوك", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب: قانون المالية والبنوك", at=0.2),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=False, at="الخبر الأول: قانون المالية", box=BIGMAP),
   dict(k="bars", at="مية وواحد وتسعين مع", box=BAR, bars=BR([["مع", 191], ["ضد", 128], ["امتنعو", 8]], "")),
   dict(k="steps", at="وباقي خاصو يخرج", box=WIDE, steps=[["التصويت", "7/12"], ["الجريدة الرسمية", "BO"], ["التطبيق", "1/1/2027"]], gap=1.8, check_after=1),
   P("شنو فيه للمغاربة اللي ساكنين برا؟", ["man", "hijab"], [(0, "عندي محل فطنجة"), (1, "شوف الحد الجديد", "gold")]),
   dict(k="vs", at="الحد اللي تحتو ما كيقطعوش", box=WIDE,
        right=dict(title="قبل", value="40.000", sub="DH · anno", icon="trending-down", color="blue"),
        left=dict(title="2027", value="60.000", sub="DH · anno", icon="trending-up", color="green"), gap=1.8),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], labels=False, at="مثال: عندك محل فطنجة", box=BIGMAP),
   dict(k="bars", at="يعني تمنية وأربعين ألف", box=BAR, bars=BR([["الكرا", 48000], ["الحد", 60000]], "DH")),
   dict(k="warn", text="ماشي إعفاء: خاصك تصرح", at="ولكن رد البال: هادا ماشي"),
   dict(k="big", at="وكاين حاجة للعائلة", text="60.000", sub="DH · IR 0% · 2027"),
   dict(k="head", text="البنوك المغربية فأوروبا", at="الخبر الثاني: البنوك"),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="كاين قانون أوروبي جديد", box=BIGMAP),
   dict(k="calendar", at="عبد اللطيف الجواهري", box=WIDE, day=15, month=12, sub="Bank Al-Maghrib · Rabat"),
   dict(k="vs", at="المشكل مع فرنسا", box=WIDE,
        right=dict(title="فرنسا", value="OK", sub="risolto", icon="check", color="green"),
        left=dict(title="إيطاليا", value="؟", sub="dialogo non avviato", icon="clock", color="gold"), gap=2.5),
   P("شنو كيعني هادشي ليك؟", ["worker", "clerk"], [(0, "التحويلات تبدلات؟"), (1, "حتى لدابا لا", "green")]),
   dict(k="big", at="الخبر التالت: التحويلات", text="116,8", sub="mld DH · gen-ott 2026"),
   dict(k="bars", at="يعني زيادة ديال تلطاش", box=BAR, bars=BR([["2025", 103.18], ["2026", 116.79]], "")),
   dict(k="hub", at="صيفط بكري، حيت البنوك", box=HUBB, center=["cash", "قارن"],
        items=[["percentage", "الكومسيون", "red"], ["coin-euro", "السعر", "gold"], ["receipt", "الإيصال", "blue"]], gap=1.0),
   dict(k="icons", at="وما تنساش: الباسبور", box=ICO, cols=3, items=[["e-passport", "الباسبور", "blue"], ["id", "البيرميسو", "green"], ["plane", "طيارة مباشرة", "gold"]], gap=1.0),
   dict(k="icons", at="أولا، إلى محتاج الفيش", box=ICO, cols=2, items=[["world", "أونلاين", "blue"], ["building-bank", "القنصلية", "green"]], gap=1.2),
   dict(k="big", at="عندك مية وتمانين يوم", text="180", sub="يوم فالعام · الطوموبيل"),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2),
   P("السؤال الأول، من سعاد", ["hijab", "clerk"], [(0, "10.000 أورو؟"), (1, "تحت الحد", "red")]),
   P("السؤال الثاني، من حسن", ["man", "elder"], [(0, "الواليد 67 عام؟"), (1, "67 + شهر", "gold")]),
   P("السؤال الثالث، من نادية", ["woman", "office"], [(0, "ولات قانون؟"), (1, "باقي لا", "red")]),
   dict(k="steps", at="اليوم الثقة، غدا التصويت", box=WIDE, steps=[["الثقة", "21/12"], ["النواب", "22/12"], ["الشيوخ", "Senato"], ["الجريدة", "GU"]], gap=1.2, check_after=99),
   P("السؤال الرابع، من رشيد", ["worker", "clerk"], [(0, "كنخدم فالليل"), (1, "قارن البوسطا باغا", "gold")]),
   P("السؤال الخامس، من خديجة", ["hijab", "child"], [(0, "فاتني البونوس؟"), (1, "باقي حتى 31/12", "green")]),
   P("السؤال السادس، من عمر", ["man", "woman"], [(0, "221 أورو؟"), (1, "متوسط أوروبي", "gold")]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False, at="السؤال السابع، من ليلى", box=BIGMAP),
   P("السؤال التامن، من سعيد", ["elder", "clerk"], [(0, "كيسالي فمارس"), (1, "جدد دابا", "red")]),
   P("السؤال التاسع، من إيمان", ["girl", "office"], [(0, "التحويلات غادي تحبس؟"), (1, "لا", "green")]),
   dict(k="calendar", at="السؤال العاشر، من يونس", box=WIDE, day=1, month=1, sub="nuova DSU · entro 28/2"),
   P("السؤال الحاداش، من فاطمة", ["hijab", "clerk"], [(0, "عندي الكارطا"), (1, "ما كيتبدل والو", "green")]),
   P("السؤال الطناش، من مصطفى", ["elder", "man"], [(0, "ديون التاري؟"), (1, "باقي مشروع", "gold")]),
   dict(k="big", at="السؤال التلطاش، من أمال", text="563 €", sub="فالشهر · 2027"),
   P("السؤال الربعطاش، من عبد الرحيم", ["man", "elder"], [(0, "الواليدين؟"), (1, "شروط زايدة", "gold")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الخلاصة والتواريخ", src=S_QA, items=seq([
   dict(k="chapter", num="09", title="الخلاصة والتواريخ", at=0.2),
   dict(k="rows", at="الخبر الأول: التجمع العائلي", rows=[
     ("التجمع العائلي", "10.993 · 14.657 €", "الخبر الأول: التجمع العائلي"),
     ("الأسينيو سوسيالي", "563,72 € · 67 + 1", "الخبر الثاني: الأسينيو"),
     ("الميزانية", "21/12 · 22/12", "الخبر التالت: الميزانية"),
     ("كيسالي", "15% · 5% · 31/12", "الخبر الرابع: شنو كيسالي"),
     ("الغاز", "13 € · 1/4/2027", "الخبر الخامس: الغاز"),
     ("المغرب", "60.000 DH · +13%", "ومن المغرب: قانون المالية"),
   ]),
   dict(k="steps", at="والتواريخ بالترتيب", box=WIDE, steps=[
     ["الثقة", "21/12"], ["التصويت", "22/12"], ["الإيزي", "31/12"], ["البانسيون", "4/1"], ["الخدامة", "11/1"], ["الكليك داي", "12/1"]], gap=1.6, check_after=99),
   dict(k="hub", at="تلاتة ديال النصائح", box=HUBB, center=["clipboard-check", "3 نصائح"],
        items=[["calculator", "حسب الدخل", "blue"], ["alert-triangle", "ستنا القانون", "red"], ["calendar", "جدد فالوقت", "green"]], gap=1.5),
   P("وإلى بغيتي ترجع", ["hijab", "man"], [(0, "سيفي الفيديو"), (1, "وصيفطو", "green")]),
   dict(k="cta", at="ابوني فالقناة، كل", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="text", at="ونفكركم: كل رقم", text="جوج مصادر لكل رقم · المصادر فالوصف"),
   dict(k="calendar", at="وفالنشرة الجاية، غادي نشوفو", box=WIDE, day=22, month=12, sub="voto finale Camera"),
   dict(k="map", **MED, route=["Roma", "Casablanca", "plane"], at="ونتا، شنو أكثر", box=BIGMAP),
 ])),
]

THUMB = dict(
  title=[("باغي تجيب المرا من المغرب؟", (236, 196, 96)), "الدخل اللي خاصك فـ2027", "والأسينيو سوسيالي من يناير"],
  num="11.000 €", numsub="تقريبا فالعام: باش تجيب المرا",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
