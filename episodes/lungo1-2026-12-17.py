import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-17.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-17-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-17-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_MAN = "ANSA 15/12/2026 · Sky TG24 16/12 · QuiFinanza 15/12 · PMI.it 16/12 · emendamenti, NON legge"
S_PEN = "GU n. 274 del 24/11/2026 · Fanpage 10/12 · ANSA 15/12 · Sky TG24 16/12 · calcoli nostri"
S_BCE = "Sky TG24 17/12/2026 · QuiFinanza 14/12 · MIMIT via Primapagina 17/12 · Teleborsa 16/12 · QuiFinanza 30/11"
S_AGE = "PMI.it 23/11/2026 · Lavoroediritti 27/11 · Fisco7 30/11 · registro 22-24/11 (bonus mamme, ISEE, colf)"
S_FLU = "PMI.it 3/12/2026 · Min. Lavoro circ. 7185 · D.Lgs. 83/2026 · InfoImmigrazione · Money.it"
S_PAT = "Art. 126 CdS · Automoto 21/7/2026 · QuotidianoMotori 23/9 · Autosupermarket 2/12 · calcoli nostri"
S_MAR = "Hespress 15/12/2026 · Le Matin 15/12 · Medi1 11/12 · H24info 12/12 · La Vie Éco 30/11 · Hespress 1/12"
S_QA = "Fonti dei capitoli 01-07"
FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
PR = ["4a RILASCIO", "4b SCADENZA", "5 NUMERO", "9 CATEGORIE"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · الميزانية: فين وصلات؟", src=S_MAN, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="إلى ما زال ما مشترك", sub="الخميس 17 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["man", "hijab", "elder"],
        say=[dict(who=0, text="الميزانية تصوتات؟", at=1.5), dict(who=2, text="والبانسيون ديالي؟", at=6.0, bg="gold")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["scale", "الميزانية", "legge di bilancio"], ["user", "البانسيون", "+3,2%"], ["building-bank", "البنك الأوروبي", "BCE"],
     ["calendar", "الآجال", "31/12"], ["briefcase", "الكليك داي", "12/1"], ["license", "البيرمي", "rinnovo"]], gap=2.0),
   dict(k="doc", at="ومن بعد، مثال عملي", until="ومن المغرب، قانون", box=DOCB, title="PATENTE", rows=PR, focus=1, tag="06", done=[], warn=[], doc_at=0.3),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="ومن المغرب، قانون", until="وفالأخير، الأسئلة", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: الميزانية", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["file-text", "المصادر", "green"], ["scale", "القانون", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الميزانية: فين وصلات؟", at="الخبر الأول: الميزانية", until="دابا باقي فمجلس النواب"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="دابا باقي فمجلس النواب", until="نهار خمسطاش دجنبر", box=BIGMAP),
   dict(k="calendar", at="نهار خمسطاش دجنبر", until="شنو الخطوة الجاية؟", box=WIDE, day=15, month=12, sub="emendamenti del governo in commissione"),
   dict(k="steps", at="شنو الخطوة الجاية؟", until="والأجل الأخير هو", box=WIDE, steps=[
     ["اللجنة", "1"], ["مجلس النواب", "23/12"], ["مجلس الشيوخ", "3"]], gap=3.0, check_after=99),
   dict(k="calendar", at="والأجل الأخير هو", until="علاش هادشي مهم ليك؟", box=WIDE, day=31, month=12, sub="ultimo giorno · poi esercizio provvisorio"),
   dict(k="people", at="علاش هادشي مهم ليك؟", until="التعديل ماشي قانون.", box=FULL, people=["woman", "man"],
        say=[dict(who=0, text="شفتها فالتيكتوك!", at=0.5), dict(who=1, text="باقي اقتراح", at=3.0, bg="gold")]),
   dict(k="steps", at="التعديل ماشي قانون.", until="إلى شي واحد قال ليك", box=WIDE, steps=[
     ["اللجنة", "1"], ["القاعة", "2"], ["الشيوخ", "3"], ["الجريدة الرسمية", "4"]], gap=1.5, check_after=99),
   dict(k="people", at="إلى شي واحد قال ليك", until="وكيفاش تعرف واش شي", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="الزيادة دخلات!", at=0.4), dict(who=1, text="فين تنشر؟", at=3.0, bg="green")]),
   dict(k="hub", at="وكيفاش تعرف واش شي", until="والتعديل اللي كيهضرو", box=HUBB, center=["file-text", "قانون؟"],
        items=[["file-certificate", "الجريدة الرسمية", "green"], ["building-bank", "الإينبس", "blue"], ["scale", "الوزارة", "gold"], ["phone", "الفيسبوك؟", "red"]], gap=1.5),
   dict(k="big", text="64", sub="quota 64 · emendamento del governo", at="والتعديل اللي كيهضرو", until="ولكن من دابا، حفظ"),
   dict(k="warn", text="ما تقدمش الاستقالة على قبل اقتراح", at="ولكن من دابا، حفظ"),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · البانسيون ديال يناير وكوطا 64", src=S_PEN, items=[
   dict(k="chapter", num="02", title="البانسيون ديال يناير وكوطا 64", at=0.2, until="نبداو بالحاجة اللي أكيدة"),
   dict(k="calendar", at="نبداو بالحاجة اللي أكيدة", until="هاد الزيادة كتبدا", box=WIDE, day=24, month=11, sub="decreto MEF in Gazzetta Ufficiale"),
   dict(k="big", text="3,2%", sub="rivalutazione provvisoria · gennaio 2027", at="هاد الزيادة كتبدا", until="مثال: إلى كتشد"),
   dict(k="bars", at="مثال: إلى كتشد", until="والحد الأدنى ديال البانسيون", box=BAR, bars=[
     ["700 €", 722.4, "722,40 €", "green"], ["1.200 €", 1238.4, "1.238,40 €", "blue"]]),
   dict(k="vs", at="والحد الأدنى ديال البانسيون", until="فين تشوف الزيادة؟", box=WIDE,
        right=dict(title="2026", value="611,85 €", sub="trattamento minimo", icon="currency-euro", color="blue"),
        left=dict(title="2027", value="≈ 631 €", sub="stima · cifra ufficiale INPS", icon="trending-up", color="green"), gap=2.5),
   dict(k="people", at="فين تشوف الزيادة؟", until="وفالميزانية، الحكومة", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="فين نشوف؟", at=0.4), dict(who=1, text="الموقع بالسبيد", at=2.5, bg="green")]),
   dict(k="steps", at="وفالميزانية، الحكومة", until="هادا تعديل، باقي", box=WIDE, steps=[
     ["حتى 4 مرات", "100%"], ["من 4 حتى 5", "90% (85%)"], ["من 5 حتى 6", "60% (53%)"]], gap=2.5, check_after=99),
   dict(k="warn", text="تعديل · باقي خاصو يتصوت", at="هادا تعديل، باقي", until="وعندنا جوج تعديلات"),
   dict(k="cards", at="وعندنا جوج تعديلات", until="حتى هادو، باقي", box=WIDE, cols=2, cards=[
     ["wallet", "الكارطا", "300 € · over 75"], ["user", "الآبي سوسيال", "contributivi puri"]], gap=3.0),
   dict(k="chapter", num="02", title="كوطا 64: الشروط", at="ودابا كوطا أربعة", until="التعديل ديال الحكومة كيقول"),
   dict(k="vs", at="التعديل ديال الحكومة كيقول", until="الشروط خاصها تكون كاملة قبل واحد", box=WIDE,
        right=dict(title="الرجال", value="64 + 39", sub="anni · anni di contributi", person="man", color="blue"),
        left=dict(title="العيالات", value="64 + 38", sub="anni · anni di contributi", person="woman", color="green"), gap=2.0),
   dict(k="steps", at="الشروط خاصها تكون كاملة قبل واحد", until="والحساب ديال البانسيون", box=WIDE, steps=[
     ["الشروط", "31/12/2026"], ["الطلب", "30/4/2027"], ["البانسيون", "1/5/2027"]], gap=2.0, check_after=99),
   dict(k="big", text="≈ -10%", sub="stima CGIL · uomini · calcolo contributivo", at="والحساب ديال البانسيون", until="مثال من عندنا"),
   dict(k="map", view="north", pins=["Torino"], labels=True, at="مثال من عندنا", until="فآخر هاد العام، عندو", box=BIGMAP),
   dict(k="people", at="فآخر هاد العام، عندو", until="وشكون اللي ما داخلش؟", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="39 عام خدمة", at=0.5), dict(who=1, text="نحسبو قبل", at=5.0, bg="gold")]),
   dict(k="icons", at="وشكون اللي ما داخلش؟", until="وبزاف ديال الناس كيسولو", box=ICO, cols=2, items=[
     ["check", "64 فهاد العام", "green"], ["x", "64 العام الجاي", "red"]], gap=2.0),
   dict(k="people", at="وبزاف ديال الناس كيسولو", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="نقدم الاستقالة؟", at=0.4), dict(who=1, text="لا! تسنى القانون", at=2.5, bg="red")]),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · البنك الأوروبي والمازوط", src=S_BCE, items=[
   dict(k="chapter", num="03", title="البنك الأوروبي والمازوط", at=0.2, until="اليوم، سبعطاش دجنبر"),
   dict(k="calendar", at="اليوم، سبعطاش دجنبر", until="هاد البنك هو اللي", box=WIDE, day=17, month=12, sub="BCE · ultima riunione del 2026"),
   dict(k="hub", at="هاد البنك هو اللي", until="الفائدة على الودائع", box=HUBB, center=["building-bank", "الفائدة"],
        items=[["home", "قرض الدار", "gold"], ["credit-card", "الكريدي", "blue"], ["pig-money", "الادخار", "green"], ["percentage", "الأسعار", "red"]], gap=1.0),
   dict(k="vs", at="الفائدة على الودائع", until="القرار كيخرج فالعشية", box=WIDE,
        right=dict(title="دابا", value="2,50%", sub="tasso sui depositi", icon="building-bank", color="blue"),
        left=dict(title="المتوقع", value="2,75%", sub="attese · da verificare", icon="trending-up", color="gold"), gap=3.0),
   dict(k="warn", text="شوف الرقم الرسمي فالموقع ديال البنك", at="القرار كيخرج فالعشية", until="شنو كيعني هادشي ليك؟"),
   dict(k="people", at="شنو كيعني هادشي ليك؟", until="إلى عندك قرض بفائدة متغيرة", box=FULL, people=["man", "woman"],
        say=[dict(who=0, text="القسط ديالي؟", at=0.4), dict(who=1, text="ثابت: ما كيتبدلش", at=2.5, bg="green")]),
   dict(k="cards", at="إلى عندك قرض بفائدة متغيرة", until="وإلى عندك قرض ومتقلق", box=WIDE, cols=2, cards=[
     ["key", "ثابت", "tasso fisso"], ["trending-up", "متغير", "tasso variabile"]], focus=1, focus_at=2.0, gap=1.0),
   dict(k="icons", at="وإلى عندك قرض ومتقلق", until="وكيفاش تعرف واش القرض", box=ICO, cols=2, items=[
     ["building-bank", "سول البنكة", "blue"], ["key", "فائدة ثابتة", "green"]], gap=2.0),
   dict(k="doc", at="وكيفاش تعرف واش القرض", until="هاد الشرح ماشي نصيحة", box=DOCB, title="CONTRATTO DI MUTUO", rows=["IMPORTO", "DURATA", "TASSO FISSO / VARIABILE", "TAEG"], focus=2, tag="TASSO", done=[], warn=[], doc_at=0.3),
   dict(k="warn", text="ماشي نصيحة ديال الشرا ولا الاستثمار", at="هاد الشرح ماشي نصيحة", until="دابا المازوط والبنزين"),
   dict(k="chapter", num="03", title="المازوط والبنزين", at="دابا المازوط والبنزين", until="حسب الأرقام ديال وزارة"),
   dict(k="bars", at="حسب الأرقام ديال وزارة", until="الأسعار نزلات شوية", box=BAR, bars=[
     ["البنزين", 1.873, "1,873 €/l", "green"], ["المازوط", 2.138, "2,138 €/l", "red"]]),
   dict(k="big", text="1,873 €", sub="benzina self 17/12 · 16/12: 1,876 €", at="الأسعار نزلات شوية", until="مثال: خمسين لتر"),
   dict(k="vs", at="مثال: خمسين لتر", until="وفالأوطوسترادا", box=WIDE,
        right=dict(title="المازوط", value="106,90 €", sub="50 litri self", icon="gas-station", color="red"),
        left=dict(title="البنزين", value="93,65 €", sub="50 litri self", icon="gas-station", color="green"), gap=2.5),
   dict(k="map", view="north", pins=["Genova"], labels=True, at="وفالأوطوسترادا", until="ودابا الإضراب.", box=BIGMAP),
   dict(k="calendar", at="ودابا الإضراب.", until="أما الترانات والطيارات", box=WIDE, day=18, month=12, sub="sciopero autotrasporto merci · 24 ore"),
   dict(k="icons", at="أما الترانات والطيارات", until="وإلى عندك طيارة للمغرب", box=ICO, cols=3, items=[
     ["truck", "السلعة: إضراب", "red"], ["train", "الترانات: لا", "green"], ["plane", "الطيارات: لا", "green"]], gap=1.5),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="وإلى عندك طيارة للمغرب", box=BIGMAP),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الآجال ديال آخر العام", src=S_AGE, items=[
   dict(k="chapter", num="04", title="الآجال ديال آخر العام", at=0.2, until="نبداو بالأدي"),
   dict(k="steps", at="نبداو بالأدي", until="وتفكر، الأدي للعائلات", box=WIDE, steps=[
     ["الطلب الجديد", "15/12"], ["الشحنة العادية", "23/12"]], gap=3.0, check_after=99),
   dict(k="big", text="10.140 €", sub="ISEE massimo · assegno di inclusione", at="وتفكر، الأدي للعائلات", until="التاني: بونوس الماماوات"),
   dict(k="cards", at="التاني: بونوس الماماوات", until="مثال: سميرة", box=WIDE, cols=3, cards=[
     ["currency-euro", "60 € فالشهر", "bonus mamme 2026"], ["coin-euro", "حتى 720 €", "all'anno"], ["calendar", "قبل 31/12", "domanda"]], gap=2.0),
   dict(k="map", view="north", pins=["Bologna"], labels=True, at="مثال: سميرة", until="إلى خدامة العام كامل", box=BIGMAP),
   dict(k="bars", at="إلى خدامة العام كامل", until="والخدامات فالديور", box=BAR, bars=[
     ["12 شهر", 720, "720 €", "green"], ["8 شهور", 480, "480 €", "blue"]]),
   dict(k="warn", text="الكولف والبادانتي ما داخلينش", at="والخدامات فالديور", until="التالت: الإيزي"),
   dict(k="calendar", at="التالت: الإيزي", until="شنو خاصك للإيزي الجديد؟", box=WIDE, day=31, month=12, sub="scade l'ISEE 2026 · nuova DSU da gennaio"),
   dict(k="icons", at="شنو خاصك للإيزي الجديد؟", until="والأسينيو أونيكو، إلى", box=ICO, cols=4, items=[
     ["id", "الهوية", "blue"], ["file-text", "السي أو", "green"], ["home", "الكرا", "gold"], ["building-bank", "الكونطوات", "red"]], gap=1.2),
   dict(k="cards", at="والأسينيو أونيكو، إلى", until="وما تنساش: الدار", box=WIDE, cols=2, cards=[
     ["check", "قبل 28/2", "importo pieno"], ["alert-triangle", "بلا إيزي", "solo minimo"]], gap=2.5),
   dict(k="map", **MED, route=["Bologna", "Nador", "plane"], at="وما تنساش: الدار", until="الرابع: اللي عندو", box=BIGMAP),
   dict(k="people", at="الرابع: اللي عندو", until="الإينبس ما بقاش", box=FULL, people=["elder", "hijab"],
        say=[dict(who=1, text="الكونطريبوطي ديالي؟", at=2.0, bg="gold")]),
   dict(k="steps", at="الإينبس ما بقاش", until="والخدامة، هي الأولى", box=WIDE, steps=[
     ["الأفيزو أونلاين", "1"], ["pagoPA", "2"], ["قبل 10/1", "3"]], gap=1.8, check_after=99),
   dict(k="hub", at="والخدامة، هي الأولى", until="الخامس: البانسيون", box=HUBB, center=["user", "الخدامة"],
        items=[["user", "البانسيون", "green"], ["scale", "الحقوق", "blue"], ["id", "البيرميسو", "gold"], ["heart", "الصحة", "red"]], gap=1.2),
   dict(k="calendar", at="الخامس: البانسيون", until="إذن، الخلاصة ديال", box=WIDE, day=1, month=1, sub="pensioni di gennaio · primi giorni"),
   dict(k="steps", at="إذن، الخلاصة ديال", until="وإلى عجبك هاد الشرح", box=WIDE, steps=[
     ["الأدي", "23/12"], ["الماماوات والإيزي", "31/12"], ["الخدامة: قبل", "10/1"]], gap=2.0, check_after=99),
   dict(k="cta", at="وإلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الديكري فلوسي والبيرميسو", src=S_FLU, items=[
   dict(k="chapter", num="05", title="الديكري فلوسي والبيرميسو", at=0.2, until="نبداو بالديكري فلوسي"),
   dict(k="calendar", at="نبداو بالديكري فلوسي", until="ودابا التواريخ ديال", box=WIDE, day=7, month=12, sub="precompilazione chiusa"),
   dict(k="steps", at="ودابا التواريخ ديال", until="والعدد الكامل", box=WIDE, steps=[
     ["الفلاحة", "12/1"], ["السياحة", "9/2"], ["الخدمة العادية", "16/2"], ["العائلة", "18/2"]], gap=3.0, check_after=99),
   dict(k="bars", at="والعدد الكامل", until="وشنو خاص المعلم", box=BAR, bars=[
     ["موسميين", 89000, "89.000", "green"], ["عادية", 76200, "76.200", "blue"], ["منهم العائلة", 14000, "14.000", "gold"]]),
   dict(k="hub", at="وشنو خاص المعلم", until="إذن الدقائق الأولى", box=HUBB, center=["briefcase", "المعلم"],
        items=[["id", "SPID / CIE", "blue"], ["mail", "PEC", "green"], ["key", "الكود", "gold"], ["clock", "الساعة 9", "red"]], gap=1.5),
   dict(k="people", at="تفكر: الطلب كيديرو", until="إلى شي واحد طلب منك", box=FULL, people=["office", "worker"],
        say=[dict(who=0, text="أنا اللي كندير الطلب", at=0.4, bg="green")]),
   dict(k="people", at="إلى شي واحد طلب منك", until="ودابا البيرميسو.", box=FULL, people=["man", "woman"],
        say=[dict(who=0, text="عطيني الفلوس للكونطرا", at=0.5), dict(who=1, text="نصبة!", at=3.0, bg="red")]),
   dict(k="chapter", num="05", title="البيرميسو: 90 يوم قبل", at="ودابا البيرميسو.", until="من ماي اللي فات"),
   dict(k="vs", at="من ماي اللي فات", until="مثال: اليوم سبعطاش", box=WIDE,
        right=dict(title="قبل", value="60", sub="giorni prima", icon="calendar", color="red"),
        left=dict(title="دابا", value="90", sub="giorni prima · D.Lgs. 83/2026", icon="calendar", color="green"), gap=2.0),
   dict(k="calendar", at="مثال: اليوم سبعطاش", until="الكيت ديال البوسطا", box=WIDE, day=17, month=3, sub="17/12 + 90 giorni"),
   dict(k="icons", at="الكيت ديال البوسطا", until="والتكلفة؟", box=ICO, cols=3, items=[
     ["users", "الباترونا", "blue"], ["mailbox", "البوسطا", "gold"], ["fingerprint", "الكويستورا", "green"]], gap=1.5),
   dict(k="bars", at="والتكلفة؟", until="ومن بعد كتاخد", box=BAR, bars=[
     ["1 عام", 116.46, "116,46 €", "green"], ["2 سنين", 126.46, "126,46 €", "blue"], ["الكارطا", 176.46, "176,46 €", "gold"]]),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="ودابا السفر للمغرب", until="خود معاك الباسبور", box=BIGMAP),
   dict(k="icons", at="خود معاك الباسبور", until="والطيارة خاصها تكون", box=ICO, cols=3, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "البيرميسو القديم", "gold"], ["receipt", "الريسيفوتا", "green"]], gap=1.2),
   dict(k="map", view="med", hl=["ITA", "MAR"], labels=False, route=["Roma", "Tanger", "plane"], at="والطيارة خاصها تكون", until="وإلى كان البيرميسو ديالك أول", box=BIGMAP),
   dict(k="warn", text="حتى سكال فإسبانيا ولا فرنسا", at="حتى سكال", until="وإلى كان البيرميسو ديالك أول"),
   dict(k="people", at="وإلى كان البيرميسو ديالك أول", until="وشي حاجة أخرى", box=FULL, people=["student", "clerk"],
        say=[dict(who=0, text="أول بيرميسو؟", at=0.4), dict(who=1, text="سول الكويستورا", at=2.5, bg="gold")]),
   dict(k="people", at="وشي حاجة أخرى", box=FULL, people=["man", "hijab"],
        say=[dict(who=1, text="الباسبور صالح؟", at=0.6, bg="gold"), dict(who=0, text="والبيرمي؟", at=6.0)]),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال: تجديد البيرمي", src=S_PAT, items=[
   dict(k="chapter", num="06", title="مثال: تجديد البيرمي الإيطالي", at=0.2, until="ومعانا تلاتة ديال الناس"),
   dict(k="people", at="ومعانا تلاتة ديال الناس", until="وغادي نقراو مع بعض", box=FULL, people=["man", "worker", "elder"],
        say=[dict(who=0, text="48 عام", at=1.0), dict(who=1, text="55 عام", at=3.0), dict(who=2, text="72 عام", at=5.0, bg="gold")]),
   dict(k="map", view="italy", pins=["Verona", "Bari"], labels=False, at="وغادي نقراو مع بعض", until="شوف القدام ديال البيرمي", box=BIGMAP),
   dict(k="doc", at="شوف القدام ديال البيرمي", until="الرقم أربعة باء", box=DOCB, title="PATENTE", rows=PR, focus=0, tag="04", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="الرقم أربعة باء", until="الرقم خمسة، هو", box=DOCB, title="PATENTE", rows=PR, focus=1, tag="03 · SCADENZA", done=[0], warn=[], doc_at=0.0),
   dict(k="doc", at="الرقم خمسة، هو", until="والرقم تسعة", box=DOCB, title="PATENTE", rows=PR, focus=2, tag="02", done=[0, 1], warn=[], doc_at=0.0),
   dict(k="doc", at="والرقم تسعة", until="أشحال كيبقى صالح", box=DOCB, title="PATENTE", rows=PR, focus=3, tag="01 · B", done=[0, 1, 2], warn=[], doc_at=0.0),
   dict(k="bars", at="أشحال كيبقى صالح", until="والبيرمي عادة كيسالي", box=BAR, bars=[
     ["تحت 50", 10, "10", "green"], ["50 - 70", 5, "5", "blue"], ["70 - 80", 3, "3", "gold"], ["فوق 80", 2, "2", "red"]]),
   dict(k="calendar", at="والبيرمي عادة كيسالي", until="كريم، البيرمي ديالو", box=WIDE, day=20, month=3, sub="scadenza = compleanno · rinnovo da 4 mesi prima"),
   dict(k="map", view="north", pins=["Verona"], labels=True, at="كريم، البيرمي ديالو", until="نحسبو ربعة ديال الشهور", box=BIGMAP),
   dict(k="vs", at="نحسبو ربعة ديال الشهور", until="حميد، عندو خمسة وخمسين، كيجدد", box=WIDE,
        right=dict(title="الصلاحية", value="20/3/2027", sub="scadenza", icon="calendar", color="red"),
        left=dict(title="التجديد من", value="20/11/2026", sub="4 mesi prima", icon="check", color="green"), gap=2.0),
   dict(k="people", at="حميد، عندو خمسة وخمسين، كيجدد", until="ولاحظ: الصلاحية", box=FULL, people=["worker", "elder"],
        say=[dict(who=0, text="5 سنين", at=0.5, bg="blue"), dict(who=1, text="3 سنين", at=3.0, bg="gold")]),
   dict(k="warn", text="الصلاحية على حساب العمر نهار التجديد", at="ولاحظ: الصلاحية", until="كيفاش كيدار التجديد؟"),
   dict(k="steps", at="كيفاش كيدار التجديد؟", until="الخطوة التانية", box=WIDE, steps=[
     ["الطبيب المعتمد", "1"], ["pagoPA", "2"], ["الفيزيتا", "3"], ["الريسيفوتا", "4"], ["البوسطا", "5"]], gap=1.0, check_after=99),
   dict(k="bars", at="الخطوة التانية", until="الخطوة التالتة", box=BAR, bars=[
     ["الحقوق", 10.20, "10,20 €", "blue"], ["التنبر", 16, "16 €", "gold"], ["المجموع", 26.20, "26,20 €", "green"]]),
   dict(k="icons", at="الخطوة التالتة", until="الخطوة الرابعة", box=ICO, cols=4, items=[
     ["license", "البيرمي", "blue"], ["id", "الهوية", "green"], ["file-text", "الكودتشي", "gold"], ["camera", "التصاور", "red"]], gap=1.2),
   dict(k="people", at="الخطوة الرابعة", until="الخطوة الخامسة", box=FULL, people=["doctor", "man"],
        say=[dict(who=0, text="هادي الريسيفوتا", at=1.5, bg="green"), dict(who=1, text="غير فإيطاليا؟", at=6.0)]),
   dict(k="steps", at="الخطوة الخامسة", until="وما تنساش: البيرمي", box=WIDE, steps=[
     ["الريسيفوتا", "1"], ["البيرمي الجديد", "2"]], gap=2.0, check_after=99),
   dict(k="icons", at="وما تنساش: البيرمي", until="وهنا الفخ", box=ICO, cols=2, items=[
     ["mailbox", "العنوان", "blue"], ["home", "الدار الجديدة", "gold"]], gap=1.5),
   dict(k="map", **MED, route=["Verona", "Casablanca", "plane"], at="وهنا الفخ", until="وشنو كيوقع إلى سالا", box=BIGMAP),
   dict(k="vs", at="وشنو كيوقع إلى سالا", until="وإلى سقتي من بعد", box=WIDE,
        right=dict(title="الخطية", value="158 - 638 €", sub="art. 126 CdS", icon="receipt", color="red"),
        left=dict(title="النقط", value="0", sub="nessun punto tolto · ritiro della patente", icon="license", color="gold"), gap=2.5),
   dict(k="steps", at="تلاتة ديال الأخطاء", until="وشي حاجة أخيرة", box=WIDE, bad=True, steps=[
     ["تسنى حتى يسالي", "1"], ["تضيع ريسيفوتا الخلاص", "2"], ["تسافر بالريسيفوتا", "3"]], gap=2.0, check_after=99),
   dict(k="warn", text="كود الطريق الجديد: باقي مشروع", at="وشي حاجة أخيرة", until="والبيرمي المغربي؟"),
   dict(k="map", **MED, route=["Casablanca", "Verona", "plane"], at="والبيرمي المغربي؟", box=BIGMAP),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="الخبر الأول: قانون المالية"),
   dict(k="calendar", at="الخبر الأول: قانون المالية", until="شنو كيبدل من فاتح يناير؟", box=WIDE, day=11, month=12, sub="Bulletin officiel · loi de finances 2027"),
   dict(k="bars", at="شنو كيبدل من فاتح يناير؟", until="مثال: خوك فكازا", box=BAR, bars=[
     ["2026", 40000, "40.000 DH", "blue"], ["2027", 60000, "60.000 DH", "green"]]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False, at="مثال: خوك فكازا", until="ثانيا، النسبة العليا", box=BIGMAP),
   dict(k="big", text="30%", sub="aliquota massima IR · entro il 2030", at="ثانيا، النسبة العليا", until="ثالثا، كاين تبديلات"),
   dict(k="icons", at="ثالثا، كاين تبديلات", until="واش كاين شي حاجة", box=ICO, cols=2, items=[
     ["phone", "التيليفونات", "blue"], ["car", "قطع الغيار", "gold"]], gap=1.5),
   dict(k="people", at="واش كاين شي حاجة", until="الخبر التاني: الدرهم", box=FULL, people=["man", "woman"],
        say=[dict(who=0, text="وحنا الجالية؟", at=0.5), dict(who=1, text="سول محاسب", at=6.0, bg="gold")]),
   dict(k="big", text="-0,5%", sub="dirham vs euro · 3-9/12/2026 · Bank Al-Maghrib", at="الخبر التاني: الدرهم", until="يعني الأورو ولا"),
   dict(k="vs", at="يعني الأورو ولا", until="ولكن الثمن اللي كتعطيك", box=WIDE,
        right=dict(title="1.000 €", value="+≈ 50 DH", sub="stima · settimana", icon="currency-euro", color="green"),
        left=dict(title="الكوميسيون", value="?", sub="banca / agenzia", icon="building-bank", color="gold"), gap=2.5),
   dict(k="hub", at="ولكن الثمن اللي كتعطيك", until="وما تنساش: الدرهم", box=HUBB, center=["cash", "قارن"],
        items=[["building-bank", "البنكة", "blue"], ["building-store", "الوكالة", "gold"], ["phone", "التطبيق", "green"], ["receipt", "الكوميسيون", "red"]], gap=1.5),
   dict(k="chapter", num="07", title="التحويلات ديال الجالية", at="الخبر التالت: التحويلات", until="حسب مكتب الصرف"),
   dict(k="bars", at="حسب مكتب الصرف", until="يعني الجالية باقية", box=BAR, bars=[
     ["2025", 103.18, "103,2 mld DH", "blue"], ["2026", 116.8, "116,8 mld DH", "green"]]),
   dict(k="map", **MED, route=["Milano", "Casablanca", "plane"], at="يعني الجالية باقية", until="ودابا شوية ديال النصائح", box=BIGMAP),
   dict(k="cards", at="ودابا شوية ديال النصائح", until="وخامسا، البيرمي", box=WIDE, cols=2, cards=[
     ["e-passport", "الوراق", "passaporto · CNIE"], ["car", "الطوموبيل", "180 giorni"], ["cash", "10.000 €", "dichiarare"], ["calendar", "القنصلية", "online"]], gap=4.0),
   dict(k="people", at="وخامسا، البيرمي", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="الريسيفوتا فالمغرب؟", at=0.4), dict(who=1, text="لا", at=3.0, bg="red")]),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول، من فاطمة"),
   dict(k="people", at="السؤال الأول، من فاطمة", until="السؤال التاني، من عبد", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="كوطا 64 دابا؟", at=0.4), dict(who=1, text="باقي تعديل", at=4.0, bg="gold")]),
   dict(k="people", at="السؤال التاني، من عبد", until="السؤال التالت، من نادية", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="البانسيون شحال تزيد؟", at=0.4), dict(who=1, text="3,2% مؤقت", at=4.0, bg="green")]),
   dict(k="people", at="السؤال التالت، من نادية", until="السؤال الرابع، من يوسف", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="القسط غادي يطلع؟", at=0.4), dict(who=1, text="ثابت: لا", at=4.0, bg="green")]),
   dict(k="bars", at="السؤال الرابع، من يوسف", until="السؤال الخامس، من خديجة", box=BAR, bars=[
     ["البنزين", 1.873, "1,873 €", "green"], ["المازوط", 2.138, "2,138 €", "red"]]),
   dict(k="people", at="السؤال الخامس، من خديجة", until="السؤال السادس، من سعيد", box=FULL, people=["hijab", "child"],
        say=[dict(who=0, text="البونوس ما دخلش!", at=0.4, bg="gold")]),
   dict(k="calendar", at="السؤال السادس، من سعيد", until="السؤال السابع، من حنان", box=WIDE, day=10, month=1, sub="contributi colf · ottobre-dicembre"),
   dict(k="calendar", at="السؤال السابع، من حنان", until="السؤال التامن، من رشيد", box=WIDE, day=31, month=12, sub="scade l'ISEE"),
   dict(k="people", at="السؤال التامن، من رشيد", until="السؤال التاسع، من سلمى", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="نجيب خويا؟", at=0.4), dict(who=1, text="الطلب ديال المعلم", at=4.0, bg="gold")]),
   dict(k="people", at="السؤال التاسع، من سلمى", until="السؤال العاشر، من كريم", box=FULL, people=["girl", "clerk"],
        say=[dict(who=0, text="كيسالي فمارس", at=0.4), dict(who=1, text="جدد دابا", at=2.5, bg="green")]),
   dict(k="map", view="med", hl=["ITA", "MAR"], labels=False, route=["Milano", "Casablanca", "plane"], at="السؤال العاشر، من كريم", until="السؤال الحاداش، من عبد", box=BIGMAP),
   dict(k="people", at="السؤال الحاداش، من عبد", until="السؤال التناش، من مريم", box=FULL, people=["elder", "doctor"],
        say=[dict(who=0, text="نجدد دابا؟", at=0.4), dict(who=1, text="4 شهور قبل", at=3.0, bg="green")]),
   dict(k="people", at="السؤال التناش، من مريم", until="السؤال التلطاش، من حميد", box=FULL, people=["woman", "man"],
        say=[dict(who=0, text="نسوق فالمغرب؟", at=0.4), dict(who=1, text="غير فإيطاليا", at=3.0, bg="red")]),
   dict(k="big", text="158 €", sub="multa minima · patente scaduta", at="السؤال التلطاش، من حميد", until="السؤال الربعطاش، من زينب"),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], labels=False, at="السؤال الربعطاش، من زينب", until="السؤال الخمسطاش، من عمر", box=BIGMAP),
   dict(k="people", at="السؤال الخمسطاش، من عمر", until="السؤال السطاش، من ليلى", box=FULL, people=["man", "worker"],
        say=[dict(who=0, text="الأورو طلع؟", at=0.4), dict(who=1, text="قارن البنكة", at=3.0, bg="gold")]),
   dict(k="icons", at="السؤال السطاش، من ليلى", until="وإلى عندك سؤال آخر", box=ICO, cols=2, items=[
     ["train", "الترانات", "green"], ["plane", "الطيارات", "green"]], gap=1.5),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الخلاصة والتواريخ", src="مغاربة إيطاليا · خبار مفيدة بالدارجة", items=[
   dict(k="chapter", num="09", title="الخلاصة والتواريخ", at=0.2, until="الخبر الأول: الميزانية"),
   dict(k="rows", at="الخبر الأول: الميزانية", until="ودابا التواريخ", rows=[
     ("الميزانية", "31/12", "الخبر الأول: الميزانية"),
     ("البانسيون", "3,2%", "الخبر الثاني: البانسيونات"),
     ("البنك الأوروبي", "BCE", "الخبر الثالث: البنك"),
     ("الآجال", "31/12", "الخبر الرابع: تلاتة"),
     ("الكليك داي", "12/1", "الخبر الخامس: الكليك"),
     ("البيرمي", "26,20 €", "المثال العملي: البيرمي"),
     ("المغرب", "60.000 DH", "ومن المغرب: قانون"),
   ]),
   dict(k="steps", at="ودابا التواريخ", until="وفالربيع، ما تنساش", box=WIDE, steps=[
     ["الإضراب", "18/12"], ["مجلس النواب", "23/12"], ["الأدي", "23/12"], ["الماماوات والإيزي", "31/12"], ["الخدامة", "10/1"], ["الكليك داي", "12/1"]], gap=2.5, check_after=99),
   dict(k="calendar", at="وفالربيع، ما تنساش", until="وتلاتة ديال النصائح", box=WIDE, day=16, month=2, sub="click day · non stagionali"),
   dict(k="hub", at="وتلاتة ديال النصائح", until="سيفي هاد الفيديو", box=HUBB, center=["clipboard-check", "النصائح"],
        items=[["scale", "القانون المنشور", "blue"], ["file-text", "الإيزي فيناير", "gold"], ["e-passport", "وراق السفر", "green"], ["car", "السلامة", "red"]], gap=3.0),
   dict(k="people", at="سيفي هاد الفيديو", until="ابوني فالقناة، كل", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="سيفيتو", at=1.0), dict(who=1, text="صيفطو لختي", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، كل", until="ونتا، شنو أكثر", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="map", **MED, route=["Roma", "Casablanca", "plane"], at="ونتا، شنو أكثر", box=BIGMAP),
 ]),
]

THUMB = dict(
  title=[("كوطا 64", (236, 196, 96)), "والبانسيون ديال يناير", "وتجديد البيرمي"],
  num="3,2%", numsub="الزيادة ديال البانسيون فيناير",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
