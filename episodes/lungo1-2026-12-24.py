import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-24.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-24-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-24-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_ADI = "QuiFinanza 14/12/2026 · PMI.it 21/12/2026 · Il Sussidiario 22/12/2026 · Money.it · Min. Lavoro (ADI)"
S_AUU = "QuiFinanza 16/12/2026 · Money.it 25/11/2026 · Trend Online 18/12/2026 · InvestireOggi · stime, non ufficiali"
S_MAN = "Milano Finanza 22/12/2026 · Agenzia DIRE 22-23/12/2026 · NON ancora legge"
S_INPS = "Edotto 22/12/2026 · Orizzonte Scuola 22/12/2026 (INPS circ. 127/2026) · PMI.it 21/12 · INPS"
S_SCI = "SicurAUTO 18/12/2026 · Missionline 22/12/2026 · Pixidia 21/12/2026 · MIT scioperi · Min. Lavoro circ. 7185"
S_DSU = "QuiFinanza 14/12/2026 · Il Sussidiario 22/12/2026 · Min. Lavoro ISEE · esempio di fantasia, calcoli nostri"
S_MAR = "Hespress 1/12/2026 · La Vie éco 30/11/2026 (Office des changes) · Médias24 / BAM 15/12 · ADII · Ambasciata Rabat"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860)
DOCB = (560, 190, 1360, 880)
ISEE = ["REDDITI 2025", "SALDO AL 31/12/2025", "GIACENZA MEDIA 2025", "IMMOBILI · ESTERO"]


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
 dict(audio="A.wav", text=T["A"], chapter="01 · الأدي والإيزي الجديد 2027", src=S_ADI, items=seq([
   dict(k="head", text="نشرة السيمانة", at=0.2, sub="الخميس 24 دجنبر 2026"),
   P(0.6, ["hijab", "man", "child"], [(0, "الأدي غادي يتوقف؟"), (1, "إلى ما جددتيش الإيزي", "gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", box=WIDE, cols=3, cards=[
     ["wallet", "الأدي والإيزي", "31/1"], ["users", "الأسينيو أونيكو", "+3,2%"], ["scale", "الميزانية", "210 نعم"],
     ["percentage", "فوائد الإينبس", "23/12"], ["train", "الإضرابات", "15/1 · 19/1"], ["world", "المغرب", "التحويلات"]], gap=2.0),
   dict(k="map", view="north", pins=["Torino"], at="مع مثال ديال عائلة فطورينو", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["building-bank", "الكاف", "blue"], ["file-text", "المصادر", "green"], ["users", "الباترونا", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الأدي والإيزي الجديد", at="الخبر الأول: الأدي"),
   dict(k="calendar", at="عندك تاريخ واحد خاصك تحفظو", box=WIDE, day=31, month=1, sub="2027 · ADI"),
   dict(k="steps", at="كيموت نهار واحد وتلاتين دجنبر", box=WIDE, steps=[["الإيزي القديم", "31/12"], ["الإيزي الجديد", "1/1"], ["الأجل", "31/1"], ["الخطر", "فبراير"]], gap=1.6, check_after=99),
   dict(k="cards", at="وهادشي كيهم كاع العائلات", box=WIDE, cols=2, cards=[["wallet", "الأدي", "Assegno di inclusione"], ["school", "الإس إف إل", "SFL"]], gap=1.5),
   dict(k="vs", at="واحد وتلاتين يناير جا نهار الحد", box=WIDE,
        right=dict(title="الأحد", value="31/1", sub="domenica", icon="calendar", color="red"),
        left=dict(title="الجمعة", value="29/1", sub="ultimo giorno CAF", icon="building-bank", color="green"), gap=1.8),
   P("وحنا كننصحوك ما تسناش", ["woman", "clerk"], [(0, "نمشي فآخر يناير؟"), (1, "لا، بكري", "red")]),
   dict(k="hub", at="حيت الإينبس كيشوف فيه", box=HUBB, center=["file-text", "الإيزي"],
        items=[["receipt", "الدخل", "blue"], ["building-bank", "الفلوس", "gold"], ["home", "الدار", "green"], ["users", "العائلة", "red"]], gap=1.0),
   dict(k="big", at="العتبة ديال الأدي هي", text="10.140 €", sub="الإيزي · العتبة ديال الأدي"),
   dict(k="doc", at="وشنو كيدخل فالإيزي ديال", box=DOCB, title="ATTESTAZIONE ISEE 2027", rows=ISEE, focus=0, tag="REDDITI 2025"),
   dict(k="doc", at="والفلوس اللي كانو فالكونطو", box=DOCB, title="ATTESTAZIONE ISEE 2027", rows=ISEE, focus=1, tag="31/12/2025", done=[0]),
   P("وهادي نقطة بزاف", ["man", "office"], [(0, "الكونطو ديال اليوم؟"), (1, "لا، 31 دجنبر 2025", "red")]),
   dict(k="map", **MED, pins=["Torino", "Nador"], at="وإلى عندك دار ولا كونطو فالمغرب", box=BIGMAP),
   dict(k="warn", text="اللي ما صرحش يقدر يرجع الفلوس", at="الإينبس كيدير الكونترول"),
   dict(k="steps", at="إذن الرسالة الأولى بسيطة", box=WIDE, steps=[["جمع الوراق", "2-3/1"], ["الإيزي", "يناير"], ["قبل الأجل", "29/1"]], gap=1.5, check_after=99),
 ])),
 dict(audio="B.wav", text=T["B"], chapter="02 · الأسينيو أونيكو 2027", src=S_AUU, items=seq([
   dict(k="chapter", num="02", title="الأسينيو أونيكو 2027", at=0.2),
   P("كاين زيادة جاية", ["woman", "child", "man"], [(0, "شحال الزيادة؟"), (1, "تقريبا 3,2", "green")]),
   dict(k="big", at="هو تلاتة وجوج من عشرة فالمية", text="+3,2%", sub="مؤقت · ماشي نهائي"),
   dict(k="text", at="هاد الرقم ماشي نهائي", text="الرقم النهائي كيخرج فالمنشور ديال الإينبس"),
   dict(k="bars", at="الماكسيموم لكل ولد صغير", box=BAR, bars=[["الماكسيموم 2026", 203.80, "203,80 €"], ["الماكسيموم 2027", 210.32, "≈ 210,32 €"]]),
   dict(k="bars", at="والمينيموم، اللي هو دابا", box=BAR, bars=[["المينيموم 2026", 58.30, "58,30 €"], ["المينيموم 2027", 60.17, "≈ 60,17 €"]]),
   dict(k="vs", at="وللولاد اللي عندهم من تمنطاش", box=WIDE,
        right=dict(title="2026", value="99,10 €", sub="18-21 anni", icon="user", color="blue"),
        left=dict(title="2027", value="≈ 102 €", sub="stima", icon="trending-up", color="green"), gap=1.8),
   dict(k="steps", at="ولكن وقتاش توصل الزيادة؟", box=WIDE, steps=[["يناير", "importi 2026"], ["فبراير", "importi 2027"], ["مارس", "arretrati"]], gap=1.8, check_after=99),
   dict(k="map", view="north", pins=["Milano"], at="مثال بالأرقام", box=BIGMAP),
   dict(k="bars", at="دابا كتشد ربع مية وسبعة", box=BAR, bars=[["2026", 407.60, "407,60 €"], ["2027", 420.64, "≈ 420,64 €"]]),
   dict(k="big", at="يعني تقريبا تلطاش أورو", text="≈ 13 €", sub="زايدين فالشهر"),
   dict(k="calendar", at="ولكن من مارس، إلى ما عندكش", box=WIDE, day=1, month=3, sub="senza ISEE = minimo"),
   dict(k="vs", at="نفس العائلة ديال جوج ولاد", box=WIDE,
        right=dict(title="بلا إيزي", value="≈ 120 €", sub="minimo · 2 figli", icon="trending-down", color="red"),
        left=dict(title="بالإيزي", value="≈ 420 €", sub="massimo · 2 figli", icon="wallet", color="green"), gap=1.8),
   dict(k="big", at="يعني كتخسر تقريبا تلت مية", text="≈ 300 €", sub="كل شهر"),
   dict(k="steps", at="والأجل باش تشد العادي", box=WIDE, steps=[["الإيزي", "28/2"], ["آخر فرصة", "30/6"]], gap=1.6, check_after=99),
   P("وما خاصكش دير طلب جديد", ["hijab", "clerk"], [(0, "طلب جديد؟"), (1, "لا، غير الإيزي", "green")]),
   dict(k="calendar", at="والأسينيو ديال دجنبر تخلص", box=WIDE, day=16, month=12, sub="16-17/12"),
   dict(k="hub", at="إلى كان عندك الأدي والأسينيو", box=HUBB, center=["file-text", "إيزي واحد"],
        items=[["wallet", "الأدي", "gold"], ["users", "الأسينيو أونيكو", "green"], ["heart", "البونوس", "blue"]], gap=1.0),
 ])),
 dict(audio="C.wav", text=T["C"], chapter="03 · الميزانية 2027: مجلس النواب", src=S_MAN, items=seq([
   dict(k="chapter", num="03", title="الميزانية: مجلس النواب", at=0.2),
   dict(k="map", view="italy", pins=["Roma"], at="يوم التلات، جوج وعشرين", box=BIGMAP),
   dict(k="bars", at="ميتين وعشرة قالو نعم", box=BAR, bars=[["نعم", 210, "210"], ["لا", 139, "139"]]),
   dict(k="steps", at="ودابا النص مشى لمجلس الشيوخ", box=WIDE, steps=[["النواب", "22/12"], ["الشيوخ", "28-29/12"], ["الأجل", "31/12"], ["الجريدة", "GU"]], gap=1.5, check_after=1),
   dict(k="warn", text="باقي ماشي قانون", at="حيت باقي ماشي قانون"),
   P("شنو كاين فالنص اللي دوز", ["worker", "office"], [(0, "شنو فيه؟"), (1, "غير اللي فجوج مصادر", "gold")]),
   dict(k="hub", at="اللولة: الكوطا ربعة وستين", box=HUBB, center=["clock", "الكوطا 64"],
        items=[["user", "64 عام", "blue"], ["briefcase", "39 · الرجال", "gold"], ["heart", "38 · العيالات", "green"], ["calendar", "31/12/2026", "red"]], gap=1.2),
   dict(k="steps", at="والطلب للإينبس حتى تلاتين أبريل", box=WIDE, steps=[["الشروط", "31/12/2026"], ["الطلب", "30/4"], ["البانسيون", "5/2027"]], gap=1.5, check_after=99),
   dict(k="map", view="north", pins=["Bergamo"], at="سير للباترونا من دابا", box=BIGMAP),
   dict(k="vs", at="التانية: البونوس ديال الماماوات", box=WIDE,
        right=dict(title="2026", value="60 €", sub="bonus mamme", icon="heart", color="blue"),
        left=dict(title="2027 · مشروع", value="100 €", sub="ddl Bilancio", icon="trending-up", color="green"), gap=1.8),
   dict(k="calendar", at="الطلب ديالو حتى واحد وتلاتين دجنبر", box=WIDE, day=31, month=12, sub="bonus mamme 2026"),
   dict(k="cards", at="التالتة: الضريبة ديال الطوموبيل", box=WIDE, cols=3, cards=[["car", "ليصانص", "benzina"], ["gas-station", "مازوط", "diesel"], ["bolt", "هيبريد", "ibrido"]], gap=1.2),
   dict(k="big", at="حتى تمانين كيلوواط", text="80 kW", sub="BOLLO · progetto 2027"),
   P("الرابعة: الشهرية ديال الخدام", ["worker", "woman"], [(0, "الكونطو مع المرا؟"), (1, "غير باسمك", "red")]),
   dict(k="doc", at="الصالير خاصو يدخل فكونطو", box=DOCB, title="CONTO CORRENTE", rows=["INTESTATARIO", "SOLO IL LAVORATORE", "NO CONTO COINTESTATO"], focus=1, tag="STIPENDIO"),
   dict(k="bars", at="الخامسة: للناس اللي عندهم البارتيتا", box=BAR, bars=[["دابا", 85000, "85.000 €"], ["المشروع", 100000, "100.000 €"]]),
   dict(k="icons", at="وفيها حوايج أخرى", box=ICO, cols=4, items=[["receipt-tax", "الضريبة 33%", "blue"], ["building-hospital", "الصحة", "green"], ["heart", "الولاد الجداد", "gold"], ["clock", "الآبي سوسيال", "red"]], gap=1.0),
   dict(k="text", at="وما لقينا فهاد النص حتى إجراء", text="حتى إجراء خاص بالبيرميسو ما لقيناه فالنص"),
   P("النصيحة: ما تبنيش قرار", ["man", "clerk"], [(0, "نستاقل؟"), (1, "لا، تسنا القانون", "red")]),
 ])),
 dict(audio="D.wav", text=T["D"], chapter="04 · فوائد الإينبس والبانسيون ديال يناير", src=S_INPS, items=seq([
   dict(k="chapter", num="04", title="فوائد الإينبس", at=0.2),
   dict(k="big", at="البنك المركزي الأوروبي طلع", text="+0,25", sub="BCE · dal 23/12/2026"),
   dict(k="calendar", at="وهادشي دخل حيز التنفيذ", box=WIDE, day=23, month=12, sub="INPS · circ. 127/2026"),
   dict(k="cards", at="الفوائد على التقسيط", box=WIDE, cols=2, cards=[["percentage", "التقسيط", "dilazione"], ["alert-triangle", "العقوبات", "sanzioni"]], gap=1.5),
   P("شكون اللي كيهمو هادشي؟", ["worker", "elder"], [(0, "عندي البارتيتا"), (1, "خلص فالوقت", "gold")]),
   dict(k="vs", at="واللي عندو تقسيط قديم", box=WIDE,
        right=dict(title="التقسيط القديم", value="=", sub="non cambia", icon="shield-check", color="green"),
        left=dict(title="الطلب الجديد", value="+", sub="nuovi tassi", icon="trending-up", color="red"), gap=1.8),
   dict(k="text", at="إذن النصيحة واضحة: خلص فالوقت", text="خلص فالوقت · التأخير كيكلف كثر"),
   P("وإلى ما عندكش الفلوس كاملين", ["man", "office"], [(0, "ما عنديش دابا"), (1, "سير للباترونا", "green")]),
   dict(k="map", view="north", pins=["Bologna"], at="للعائلات اللي عندها خدامة", box=BIGMAP),
   dict(k="steps", at="أكتوبر ونونبر ودجنبر", box=WIDE, steps=[["أكتوبر - دجنبر", "trimestre 4"], ["من 1 حتى 10", "gennaio"], ["10/1 الأحد", "→ 11/1"]], gap=1.5, check_after=99),
   dict(k="calendar", at="آخر أجل هو التنين حداش يناير", box=WIDE, day=11, month=1, sub="contributi colf"),
   P("وإلى كنتي نتا خدام فالدار", ["hijab", "elder"], [(0, "الكونطريبوتي ديالي؟"), (1, "شوفهم بالسبيد", "green")]),
   dict(k="chapter", num="04", title="البانسيون ديال يناير", at="دابا البانسيون ديال يناير"),
   dict(k="vs", at="نهار التنين ربعة يناير", box=WIDE,
        right=dict(title="البوسطا", value="4/1", sub="Poste", icon="mailbox", color="gold"),
        left=dict(title="البنكة", value="5/1", sub="banche", icon="building-bank", color="blue"), gap=1.5),
   dict(k="bars", at="البانسيون ديال سبع مية أورو", box=BAR, bars=[["2026", 700, "700 €"], ["2027", 722.4, "≈ 722,40 €"]]),
   dict(k="doc", at="ولكن ما تتخلعش", box=DOCB, title="CEDOLINO GENNAIO 2027", rows=["RIVALUTAZIONE 3,2%", "CONGUAGLIO IRPEF", "ADDIZIONALI"], focus=1, tag="CONGUAGLIO"),
   dict(k="doc", at="الضرائب ديال الجهة والكوموني كيتقسمو", box=DOCB, title="CEDOLINO GENNAIO 2027", rows=["RIVALUTAZIONE 3,2%", "CONGUAGLIO IRPEF", "ADDIZIONALI"], focus=2, tag="11 RATE"),
   dict(k="steps", at="والتواريخ ديال الشهور الجاية", box=WIDE, steps=[["فبراير", "1/2"], ["مارس", "1/3"], ["أبريل", "1/4"]], gap=1.3, check_after=99),
   dict(k="big", at="الفلوس كاش فالبوسطا", text="1.000 €", sub="كاش فالبوسطا · ماكسيموم"),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="ونكملو مع الخبر الخامس", box=BIGMAP),
 ])),
 dict(audio="E.wav", text=T["E"], chapter="05 · الإضرابات ديال يناير", src=S_SCI, items=seq([
   dict(k="chapter", num="05", title="الإضرابات ديال يناير", at=0.2),
   dict(k="map", **MED, route=["Casablanca", "Bologna", "plane"], at="بزاف ديال العائلات المغربية مشاو", box=BIGMAP),
   dict(k="calendar", at="التاريخ الأول: الجمعة خمسطاش", box=WIDE, day=15, month=1, sub="ENAV · 24 ore"),
   dict(k="icons", at="شي رحلات يقدرو يتلغاو", box=ICO, cols=3, items=[["plane", "رحلات ملغية", "red"], ["clock", "تأخير", "gold"], ["shield-check", "رحلات محمية", "green"]], gap=1.2),
   dict(k="vs", at="من السبعة حتى العشرة ديال الصباح", box=WIDE,
        right=dict(title="الصباح", value="07-10", sub="voli garantiti", icon="clock", color="green"),
        left=dict(title="الليل", value="18-21", sub="voli garantiti", icon="clock", color="green"), gap=1.5),
   dict(k="map", **MED, route=["Tanger", "Milano", "plane"], pins=["Casablanca"], at="إذن إلى كانت عندك طيارة", box=BIGMAP),
   P("وإلى تلغات الرحلة، عندك حقوق", ["man", "clerk"], [(0, "تلغات الطيارة!"), (1, "رحلة أخرى ولا الفلوس", "green")]),
   dict(k="icons", at="خلي الكارطا ديال الطيارة", box=ICO, cols=2, items=[["ticket", "الكارطا ديال الطيارة", "blue"], ["mail", "الميساجات", "gold"]], gap=1.2),
   dict(k="steps", at="التاريخ التاني: من التلات تسعطاش", box=WIDE, steps=[["البداية", "19/1 · 21:00"], ["النهاية", "20/1 · 20:59"]], gap=1.6, check_after=99),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], at="إضراب وطني فالتران", box=BIGMAP),
   dict(k="calendar", at="نهار السبت عشرة يناير", box=WIDE, day=10, month=1, sub="RFI manutenzione · 24 ore"),
   P("فالإضرابات ديال التران، كاين قطارات", ["worker", "woman"], [(0, "التران غادي يمشي؟"), (1, "شوف الليستة", "gold")]),
   dict(k="text", at="الوزارة ديال النقل عندها صفحة", text="scioperi.mit.gov.it · الكالوندريي الرسمي"),
   dict(k="chapter", num="05", title="الكليك داي والبيرميسو", at="ودابا جوج ديال التواريخ الأخرى"),
   dict(k="steps", at="الأول: الكليك داي", box=WIDE, steps=[["فلاحة", "12/1"], ["سياحة", "9/2"], ["خدمة", "16/2"], ["الدار", "18/2"]], gap=1.4, check_after=99),
   dict(k="warn", text="الطلب ما كيتشراش", at="إلى شي واحد طلب منك فلوس"),
   dict(k="big", at="التجديد ديال البيرميسو ديال الخدمة", text="90", sub="يوم قبل ما يسالي"),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="وإلى سافرتي للمغرب بالريسيفوطا", box=BIGMAP),
   dict(k="icons", at="مع الباسبور والبيرميسو القديم", box=ICO, cols=3, items=[["e-passport", "الباسبور", "blue"], ["id", "البيرميسو القديم", "gold"], ["receipt", "الريسيفوطا", "green"]], gap=1.2),
 ])),
 dict(audio="F.wav", text=T["F"], chapter="06 · الإيزي 2027 خطوة بخطوة", src=S_DSU, items=seq([
   dict(k="chapter", num="06", title="الإيزي خطوة بخطوة", at=0.2),
   dict(k="map", view="north", pins=["Torino"], at="رشيد وسميرة، عايشين فطورينو", box=BIGMAP),
   P("رشيد كيخدم، وسميرة فالدار", ["man", "hijab", "child"], [(0, "شنو نجمعو؟"), (1, "ستة ديال الوراق", "green")]),
   dict(k="steps", at="الخطوة اللولة: جمع الوراق", box=WIDE, steps=[["الوراق", "1"], ["الطريق", "2"], ["التاريخ", "3"], ["المراجعة", "4"]], gap=1.2, check_after=99),
   dict(k="icons", at="واحد: الوثائق ديال الهوية", box=ICO, cols=2, items=[["id", "الهوية", "blue"], ["file-text", "الكود فيسكال", "gold"]], gap=1.0),
   dict(k="doc", at="جوج: المداخيل ديال", box=DOCB, title="DSU 2027 · DOCUMENTI", rows=["CU 2026 / 730", "SALDO + GIACENZA MEDIA", "CONTRATTO AFFITTO", "TARGHE VEICOLI"], focus=0, tag="REDDITI 2025"),
   dict(k="doc", at="تلاتة: الكونطو", box=DOCB, title="DSU 2027 · DOCUMENTI", rows=["CU 2026 / 730", "SALDO + GIACENZA MEDIA", "CONTRATTO AFFITTO", "TARGHE VEICOLI"], focus=1, tag="31/12/2025", done=[0]),
   dict(k="icons", at="البنكة، والبوسطا، والكارطا المشحونة", box=ICO, cols=4, items=[["building-bank", "البنكة", "blue"], ["mailbox", "البوسطا", "gold"], ["credit-card", "الكارطا", "green"], ["pig-money", "الادخار", "red"]], gap=0.9),
   dict(k="doc", at="ربعة: الدار", box=DOCB, title="DSU 2027 · DOCUMENTI", rows=["CU 2026 / 730", "SALDO + GIACENZA MEDIA", "CONTRATTO AFFITTO", "TARGHE VEICOLI"], focus=2, tag="AFFITTO / MUTUO", done=[0, 1]),
   dict(k="doc", at="خمسة: الطوموبيل والموطور", box=DOCB, title="DSU 2027 · DOCUMENTI", rows=["CU 2026 / 730", "SALDO + GIACENZA MEDIA", "CONTRATTO AFFITTO", "TARGHE VEICOLI"], focus=3, tag="TARGHE", done=[0, 1, 2]),
   dict(k="map", **MED, pins=["Torino", "Nador"], at="ستة: أي حاجة فالمغرب", box=BIGMAP),
   dict(k="cards", at="الخطوة التانية: اختار الطريق", box=WIDE, cols=2, cards=[["phone", "أونلاين", "ISEE precompilato"], ["building-store", "الكاف", "CAF"]], gap=1.8),
   P("وكل واحد كبير ساكن معاك", ["man", "woman"], [(0, "خاصك الموافقة ديالي"), (1, "واخا", "green")]),
   dict(k="calendar", at="رشيد مشى للكاف نهار سبعة", box=WIDE, day=7, month=1, sub="DSU · 2027"),
   dict(k="vs", at="يعني تقريبا واحد وعشرين يناير", box=WIDE,
        right=dict(title="الإيزي", value="≈ 21/1", sub="10 giorni lavorativi", icon="file-certificate", color="green"),
        left=dict(title="الأجل", value="31/1", sub="ADI", icon="calendar", color="gold"), gap=1.6),
   dict(k="doc", at="الخطوة الرابعة: شوف الورقة", box=DOCB, title="ATTESTAZIONE ISEE 2027", rows=["VALORE ISEE", "OMISSIONI / DIFFORMITÀ", "NUCLEO FAMILIARE"], focus=1, tag="CONTROLLA"),
   dict(k="bars", at="وشنو كيربح رشيد؟", box=BAR, bars=[["بلا إيزي", 120.34, "≈ 120 €"], ["بالإيزي", 420.64, "≈ 420 €"]]),
   dict(k="vs", at="إلى سالاو التمنطاش شهر", box=WIDE,
        right=dict(title="الأدي", value="600 €", sub="esempio", icon="wallet", color="blue"),
        left=dict(title="أول شهر فالتجديد", value="≈ 300 €", sub="50%", icon="trending-down", color="gold"), gap=1.6),
   dict(k="steps", at="والأغلاط اللي خاصك تهرب منهم", box=WIDE, bad=True, steps=[["آخر يوم", "×"], ["الكونطو ديال اليوم", "×"], ["المغرب منسي", "×"], ["بلا مراجعة", "×"]], gap=1.2, check_after=99),
 ])),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب: التحويلات ونصائح العطلة", src=S_MAR, items=seq([
   dict(k="chapter", num="07", title="من المغرب", at=0.2),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="الخبر اللول: الفلوس", box=BIGMAP),
   dict(k="big", at="التحويلات وصلات تقريبا", text="116,8", sub="مليار درهم · 10 شهور 2026"),
   dict(k="bars", at="فنفس الوقت ديال العام اللي فات", box=BAR, bars=[["2025", 103.18, "103,18"], ["2026", 116.8, "116,8"]]),
   dict(k="big", at="يعني زيادة ديال تلطاش", text="+13,2%", sub="Office des changes"),
   dict(k="text", at="وإلى حسبناها", text="تقريبا 11,7 مليار درهم فالشهر"),
   P("شنو كيعني هادشي لينا؟", ["man", "elder"], [(0, "صيفطتي للواليدين؟"), (1, "كل شهر", "green")]),
   dict(k="vs", at="قارن ديما بين البنكة والوكالات", box=WIDE,
        right=dict(title="السعر", value="DH", sub="cambio", icon="coin-euro", color="blue"),
        left=dict(title="العمولة", value="€", sub="commissione", icon="receipt", color="gold"), gap=1.6),
   dict(k="icons", at="صيفط من كونطو باسمك", box=ICO, cols=2, items=[["building-bank", "كونطو باسمك", "blue"], ["receipt", "الإيصالات", "green"]], gap=1.2),
   dict(k="warn", text="الكاش فوق 10.000 أورو: صرح فالديوانة", at="وإلى رجعتي من المغرب بالكاش"),
   dict(k="map", view="maroc", pins=["Rabat"], at="الخبر التاني: بنك المغرب", box=BIGMAP),
   dict(k="big", at="جوج وربع فالمية", text="2,25%", sub="Bank Al-Maghrib · 15/12"),
   dict(k="chapter", num="07", title="نصائح العطلة", at="دابا نصائح العطلة"),
   dict(k="big", at="تقدر تبقى فالمغرب مية وتمانين", text="180", sub="يوم فالعام · الطوموبيل الإيطالية"),
   dict(k="calendar", at="من واحد دجنبر ولا من بعد", box=WIDE, day=1, month=12, sub="+ 6 شهور"),
   P("وما تخليش شي واحد ساكن", ["man", "worker"], [(0, "نسلفك الطوموبيل؟"), (1, "غير معايا", "red")]),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="التانية: إلى كنتي فالتجديد", box=BIGMAP),
   dict(k="cards", at="التالتة: إلى بغيتي تجيب الواليدين", box=WIDE, cols=3, cards=[["calendar", "ماشي قبل 6 شهور", "domanda"], ["shield-check", "30.000 أورو", "assicurazione"], ["wallet", "90 أورو", "visto"]], gap=1.3),
   P("الرابعة: إلى عندك دار", ["hijab", "elder"], [(0, "الوراق ديال الدار؟"), (1, "جيبهم من دابا", "green")]),
   dict(k="icons", at="والخامسة: قبل ما ترجع", box=ICO, cols=2, items=[["e-passport", "الباسبور", "blue"], ["id", "الكارطا الوطنية", "gold"]], gap=1.2),
 ])),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=seq([
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2),
   P("السؤال اللول، من فاطمة", ["hijab", "office"], [(0, "الأدي ديال يناير؟"), (1, "الخطر فبراير", "gold")]),
   P("السؤال التاني، من يوسف", ["man", "clerk"], [(0, "نهار 1 يناير؟"), (1, "المهم قبل آخر الشهر", "green")]),
   dict(k="map", **MED, pins=["Bologna", "Fes"], at="السؤال التالت، من خديجة", box=BIGMAP),
   P("وإلى كانت غير سمية الواليدين", ["woman", "elder"], [(0, "الدار ديال الواليدين؟"), (1, "الجزء ديالك برك", "gold")]),
   P("السؤال الرابع، من عبد الرحيم", ["worker", "office"], [(0, "الزيادة فيناير؟"), (1, "لا، من فبراير", "red")]),
   P("السؤال الخامس، من نادية", ["woman", "child"], [(0, "مية أورو دابا؟"), (1, "لا، باقي مشروع", "red")]),
   dict(k="vs", at="دابا كاين البونوس ديال ألفين وستة", box=WIDE,
        right=dict(title="الطلب", value="31/12", sub="bonus mamme 2026", icon="calendar", color="gold"),
        left=dict(title="حالات دجنبر", value="31/1", sub="requisiti a dicembre", icon="calendar", color="blue"), gap=1.6),
   P("السؤال السادس، من حميد", ["man", "clerk"], [(0, "طيارة 15 يناير"), (1, "شوف الرحلة المحمية", "gold")]),
   dict(k="map", **MED, route=["Casablanca", "Torino", "plane"], at="وإلى تلغات، عندك الحق", box=BIGMAP),
   P("السؤال السابع، من سعاد", ["hijab", "woman"], [(0, "الصالير فكونطو راجلي"), (1, "حل كونطو باسمك", "green")]),
   P("السؤال التامن، من مصطفى", ["elder", "office"], [(0, "نخلص البولو؟"), (1, "ما تخليش الأجل يفوتك", "red")]),
   P("السؤال التاسع، من إيمان", ["girl", "clerk"], [(0, "النازبي والإيزي؟"), (1, "ما محتاجاش", "green")]),
   P("السؤال العاشر، من عبد الله", ["man", "elder"], [(0, "نديرو من المغرب؟"), (1, "أونلاين بالسبيد", "green")]),
   dict(k="map", view="maroc", pins=["Agadir"], at="ولكن ما تخليهش لآخر يوم", box=BIGMAP),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ])),
 dict(audio="I.wav", text=T["I"], chapter="09 · الخلاصة والتواريخ", src=S_QA, items=seq([
   dict(k="chapter", num="09", title="الخلاصة والتواريخ", at=0.2),
   dict(k="rows", at="الخبر الأول: الأدي", rows=[
     ("الأدي والإيزي", "31/1 · 10.140 €", "الخبر الأول: الأدي"),
     ("الأسينيو أونيكو", "+3,2% · 28/2", "الخبر التاني: الأسينيو"),
     ("الميزانية", "210 · 28-29/12", "الخبر التالت: الميزانية"),
     ("الإينبس", "23/12 · 11/1", "الخبر الرابع: الفوائد"),
     ("الإضرابات", "15/1 · 19-20/1", "الخبر الخامس: الإضرابات"),
     ("المغرب", "116,8 · 2,25%", "ومن المغرب: التحويلات"),
   ]),
   P("وتذكر: المداخيل ديال", ["man", "office"], [(0, "مداخيل 2025"), (1, "والكونطو 31/12/2025", "gold")]),
   dict(k="map", view="italy", pins=["Roma"], at="ومجلس الشيوخ غادي يصوت", box=BIGMAP),
   dict(k="steps", at="والتواريخ بالترتيب", box=WIDE, steps=[
     ["الإيزي القديم", "31/12"], ["الشيوخ", "28-29/12"], ["الإيزي الجديد", "1/1"], ["البانسيون", "4/1"], ["الخدامة", "11/1"], ["الكليك داي", "12/1"]], gap=1.6, check_after=99),
   dict(k="steps", at="خمسطاش يناير: الطيارة", box=WIDE, steps=[["الطيارة", "15/1"], ["التران", "19-20/1"], ["الأدي", "29/1"], ["الأسينيو", "28/2"]], gap=1.5, check_after=99),
   dict(k="hub", at="وتلاتة ديال النصائح", box=HUBB, center=["clipboard-check", "3 نصائح"],
        items=[["home", "وراق المغرب", "green"], ["calendar", "الإيزي بكري", "blue"], ["alert-triangle", "تسنا القانون", "red"]], gap=1.5),
   P("إلى بغيتي ترجع لهاد", ["hijab", "man"], [(0, "سيفي الفيديو"), (1, "وصيفطو", "green")]),
   dict(k="cta", at="ابوني فالقناة، كل", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="text", at="ونفكركم: كل رقم", text="جوج مصادر لكل رقم · المصادر فالوصف"),
   dict(k="map", **MED, route=["Torino", "Casablanca", "plane"], at="ونتا، شنو أكثر", box=BIGMAP),
 ])),
]

THUMB = dict(
  title=[("عندك الأدي؟", (236, 196, 96)), "جدد الإيزي قبل آخر يناير", "باش ما يتوقفش فبراير"],
  num="31/1", numsub="آخر أجل للإيزي الجديد",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
