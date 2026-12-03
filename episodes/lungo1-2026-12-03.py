import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-03.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-03-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-03-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_PEN = "D.M. MEF 13/11/2026 (GU n. 274 del 24/11) · ItaliaOggi · Money.it · Affaritaliani · calcoli nostri"
S_SCI = "RFI avviso 3/12 · Money.it 30/11 · BusinessOnline 26/11 · QuiFinanza 25/11 · Studenti.it 30/11"
S_AUU = "QuiFinanza 24/11 · Trend Online 25/11 · Finanza.com 28/11 · InformazioneFiscale 26/11 · calcoli nostri"
S_MAN = "ItaliaOggi 27/11 · BusinessOnline 26/11 · QuiFinanza 25/11 · Finanza.com 28/11 · registro 30/11-2/12"
S_FLU = "Min. Lavoro circ. 7185 dell'1/10/2026 · InformazioneFiscale 19/10 · Edotto 2/10 · registro 15/11-2/12"
S_CASE = "Calcoli nostri (famiglia di fantasia) · regole: fonti dei capitoli 01-05"
S_MAR = "finances.gov.ma 14/11 · La Vie éco 15/11 · Le Desk, Le360, Hespress 1/12 · Yabiladi, Biladi.ma 30/11"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
CED_ROWS = ["IMPORTO LORDO", "PEREQUAZIONE 2027", "TRATTENUTE IRPEF", "IMPORTO NETTO"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="00 · أخبار اليوم", src=S_HOME, items=[
   dict(k="head", text="نشرة اليوم", at=0.2, until="إلى ما زال ما مشترك", sub="الخميس 3 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["elder", "woman", "man"],
        say=[dict(who=0, text="البانسيون غادي تزيد؟", at=0.8), dict(who=2, text="والتران غدا؟", at=5.0)]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["coin-euro", "البانسيون", "+3,2% · 2027"], ["train", "الإضراب", "sciopero 4/12"], ["users", "الأسينيو", "assegno unico"],
     ["file-text", "الميزانية", "manovra 2027"], ["briefcase", "الديكري فلوسي", "7/12 · 20:00"]], gap=4.0),
   dict(k="map", **MED, route=["Torino", "Casablanca"], at="ومن بعد، مثال عملي", until="قبل ما نبداو، جوج", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: البانسيون", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "الكاف", "green"], ["file-text", "الأرقام", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="البانسيون كتزيد من يناير", at="الخبر الأول: البانسيون", until="وزارة الاقتصاد وقعات"),
   dict(k="calendar", at="وزارة الاقتصاد وقعات", until="المرسوم كيقول بلي", box=WIDE, day=24, month=11, sub="الجريدة الرسمية · المرسوم"),
   dict(k="big", text="3,2%", sub="الزيادة ديال البانسيون · من 1 يناير 2027", at="المرسوم كيقول بلي", until="شكون كياخد الزيادة كاملة؟"),
   dict(k="people", at="شكون كياخد الزيادة كاملة؟", until="علاش كاينة هاد الزيادة؟", box=R_BOX, people=["elder"],
        say=[dict(who=0, text="شكون كياخدها كاملة؟", at=0.5)]),
   dict(k="vs", at="اللي البانسيون ديالو حتى", until="علاش كاينة هاد الزيادة؟", box=L_BOX,
        right=dict(title="الحد", value="2.447 €", sub="4 مرات الحد الأدنى", icon="coin-euro", color="gold"),
        left=dict(title="الزيادة", value="كاملة", sub="3,2%", icon="trending-up", color="green"), gap=2.0),
   dict(k="icons", at="علاش كاينة هاد الزيادة؟", until="خليني نعطيك أمثلة", box=ICO, cols=3, items=[
     ["shopping-cart", "الأسعار", "red"], ["scale", "القانون", "blue"], ["chart-bar", "الإستات", "gold"]], gap=2.0),
   dict(k="bars", at="خليني نعطيك أمثلة", until="والحد الأدنى ديال البانسيون، اللي", box=BAR, bars=[
     ["بانسيون ألف", 32, "+32 €", "gold"], ["ألف وخمس مية", 48, "+48 €", "green"], ["ألفين وربع مية", 76.8, "+76,80 €", "blue"]]),
   dict(k="vs", at="والحد الأدنى ديال البانسيون، اللي", until="ورد البال لتلاتة", box=WIDE,
        right=dict(title="الحد الأدنى · دابا", value="611,85 €", sub="2026", icon="coin-euro", color="gold"),
        left=dict(title="من يناير", value="631,43 €", sub="2027", icon="trending-up", color="green"), gap=3.0),
   dict(k="doc", at="ورد البال لتلاتة", until="الثانية، هاد النسبة مؤقتة", box=DOCB, title="CEDOLINO PENSIONE", rows=CED_ROWS,
        focus=0, tag="03 · LORDO", done=[], warn=[], doc_at=0.4),
   dict(k="doc", at="الثانية، هاد النسبة مؤقتة", until="الثالثة، اللي البانسيون", box=DOCB, title="CEDOLINO PENSIONE", rows=CED_ROWS,
        focus=1, tag="02 · PEREQUAZIONE", done=[0], warn=[], doc_at=0.2),
   dict(k="warn", text="فوق 4 مرات الحد الأدنى: كتسنى الميزانية · باقي ماشي قانون", at="الثالثة، اللي البانسيون", until="إذن إلى كان الواليد", y=600),
   dict(k="doc", at="إذن إلى كان الواليد", box=DOCB, title="CEDOLINO PENSIONE", rows=CED_ROWS,
        focus=3, tag="01 · NETTO", done=[0, 1], warn=[], doc_at=0.2),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الإضراب العام غدا", src=S_SCI, items=[
   dict(k="chapter", num="02", title="الإضراب العام · الجمعة 4 دجنبر", at=0.2, until="عيطو ليه نقابات"),
   dict(k="people", at="عيطو ليه نقابات", until="أهم حاجة: التران.", box=FULL, people=["worker", "office", "woman"],
        say=[dict(who=0, text="زيادة فالخلصة", at=0.6), dict(who=2, text="وأنا خدامة غدا؟", at=5.0, bg="green")]),
   dict(k="cards", at="أهم حاجة: التران.", until="التران الجهوي، يعني", box=WIDE, cols=2, cards=[
     ["train", "البداية", "3/12 · 21:00"], ["clock", "النهاية", "4/12 · 21:00"]], gap=3.0),
   dict(k="text", text="24 ساعة · التران", at="يعني أربعة وعشرين ساعة", until="التران الجهوي، يعني", y=880, size=44),
   dict(k="steps", at="التران الجهوي، يعني", until="التران السريع، الفريتشا", box=WIDE, steps=[
     ["الصباح", "06:00 - 09:00"], ["العشية", "18:00 - 21:00"], ["غير اللي فالليستة", "!"]], gap=3.0, check_after=99),
   dict(k="vs", at="التران السريع، الفريتشا", until="الطيارات: الإضراب", box=WIDE,
        right=dict(title="الريجونالي", value="أوقات مضمونة", sub="regionali", icon="train", color="green"),
        left=dict(title="فريتشا · إيطالو", value="غير الليستة", sub="Frecce · Italo", icon="ticket", color="gold"), gap=3.0),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], labels=False, at="الطيارات: الإضراب", until="الطوبيس والميترو", box=L_BOX),
   dict(k="steps", at="الطيارات: الإضراب", until="الطوبيس والميترو", box=R_BOX, steps=[
     ["النهار كامل", "0-24"], ["عادة محمية", "7-10"], ["عادة محمية", "18-21"]], gap=3.5, check_after=99),
   dict(k="icons", at="الطوبيس والميترو", until="وحتى المدارس", box=ICO, cols=3, items=[
     ["bus", "الطوبيس", "blue"], ["car", "الطوروت", "gold"], ["ticket", "البيياج", "red"]], gap=3.0),
   dict(k="hub", at="وحتى المدارس", until="شنو دير عمليا؟", box=HUBB, center=["alert-triangle", "مشاكل ممكنة"],
        items=[["school", "المدارس", "blue"], ["building-bank", "الإدارات", "gold"], ["building-hospital", "الصحة", "red"], ["users", "الخاص", "green"]], gap=1.0),
   dict(k="map", **MED, route=["Milano", "Casablanca"], pins=["Bologna"], at="شنو دير عمليا؟", until="أول حاجة، يشوف", box=BIGMAP),
   dict(k="steps", at="أول حاجة، يشوف", until="والبيي ديال التران؟", box=WIDE, steps=[
     ["الليستة المضمونة", ""], ["حل آخر · الطوبيس", ""], ["شركة الطيارة", ""]], gap=4.0, check_after=99),
   dict(k="people", at="والبيي ديال التران؟", until="واش كاينين إضرابات أخرى", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="التران تلغى؟", at=0.6), dict(who=1, text="الفلوس ولا تران آخر", at=3.5, bg="green")]),
   dict(k="calendar", at="واش كاينين إضرابات أخرى", until="المهم دابا", box=WIDE, day=4, month=12, sub="الجمعة · الإضراب العام"),
   dict(k="icons", at="المهم دابا", box=ICO, cols=3, items=[
     ["phone", "الأبليكاسيون", "blue"], ["train", "المحطة", "gold"], ["users", "النقابة", "green"]], gap=4.0),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · الأسينيو أونيكو", src=S_AUU, items=[
   dict(k="chapter", num="03", title="الأسينيو أونيكو: دجنبر و2027", at=0.2, until="أولا، دجنبر."),
   dict(k="calendar", at="أولا، دجنبر.", until="واللي دار طلب جديد", box=WIDE, day=16, month=12, sub="16 ولا 17 دجنبر · بلا تبديل"),
   dict(k="people", at="واللي دار طلب جديد", until="ثانيا، العام الجاي.", box=FULL, people=["hijab", "man"],
        say=[dict(who=0, text="درت طلب جديد", at=0.5), dict(who=1, text="آخر الشهر عادة", at=3.0, bg="green")]),
   dict(k="vs", at="ثانيا، العام الجاي.", until="حسبنا معاك بتلاتة", box=WIDE,
        right=dict(title="المرسوم", value="3,2%", sub="بعض المصادر", icon="file-text", color="green"),
        left=dict(title="التقدير", value="2,9%", sub="مصادر أخرى", icon="calculator", color="gold"), gap=4.0),
   dict(k="bars", at="حسبنا معاك بتلاتة", until="وحتى العتبة ديال الإيزي", box=BAR, bars=[
     ["الحد الأقصى · دابا", 203.8, "203,80 €", "gold"], ["الحد الأقصى · 2027", 210.3, "≈ 210 €", "green"],
     ["الحد الأدنى · دابا", 58.3, "58,30 €", "gold"], ["الحد الأدنى · 2027", 60.2, "≈ 60 €", "green"]]),
   dict(k="vs", at="وحتى العتبة ديال الإيزي", until="مثال: عائلة عندها", box=WIDE,
        right=dict(title="عتبة الإيزي · دابا", value="17.468 €", sub="2026", icon="file-text", color="gold"),
        left=dict(title="2027", value="≈ 18.027 €", sub="حساب المصادر", icon="trending-up", color="green"), gap=2.0),
   dict(k="vs", at="مثال: عائلة عندها", until="ولكن رد البال: فيناير", box=WIDE,
        right=dict(title="جوج ولاد · دابا", value="407,60 €", sub="2026", icon="users", color="gold"),
        left=dict(title="2027", value="≈ 420,64 €", sub="حساب ديالنا", icon="trending-up", color="green"), gap=3.5),
   dict(k="steps", at="ولكن رد البال: فيناير", until="واش خاصك تعاود الطلب؟", box=WIDE, steps=[
     ["يناير", "القديم"], ["فبراير", "الجديد"], ["من بعد", "الفرق"]], gap=3.0, check_after=99),
   dict(k="cards", at="واش خاصك تعاود الطلب؟", until="والتصريح الجديد كيعتمد", box=WIDE, cols=2, cards=[
     ["clipboard-check", "الطلب", "rinnovo automatico"], ["file-text", "الإيزي", "DSU 2027"]], focus=1, focus_at=6.0, gap=2.0),
   dict(k="icons", at="والتصريح الجديد كيعتمد", until="علاش مهم؟", box=ICO, cols=3, items=[
     ["report-money", "المداخيل 2025", "blue"], ["building-bank", "الكونطو 31/12/2025", "gold"], ["x", "ماشي الصولد ديال اليوم", "red"]], gap=2.0),
   dict(k="steps", at="علاش مهم؟", until="وما تنساش: الدار", box=WIDE, steps=[
     ["قبل آخر فبراير", "كامل"], ["بلا إيزي", "≈ 60 €"], ["حتى آخر يونيو", "الفروق"], ["من بعد يونيو", "لا"]], gap=3.5, check_after=99),
   dict(k="map", **MED, pins=["Nador"], route=["Bologna", "Nador"], at="وما تنساش: الدار", until="نصيحة: دابا، فدجنبر", box=BIGMAP),
   dict(k="hub", at="نصيحة: دابا، فدجنبر", until="ورد البال: إلى تبدل", box=HUBB, center=["file-text", "الوراق"],
        items=[["key", "الكرا", "blue"], ["receipt", "الخلاص", "gold"], ["building-bank", "الكونطو", "green"], ["id", "السبيد", "red"]], gap=1.0),
   dict(k="people", at="ورد البال: إلى تبدل", box=FULL, people=["woman", "child"],
        say=[dict(who=0, text="تزاد ليا ولد جديد", at=0.5)]),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الميزانية فالبرلمان", src=S_MAN, items=[
   dict(k="chapter", num="04", title="الميزانية 2027 فالبرلمان", at=0.2, until="الأرقام: البرلمانيين"),
   dict(k="warn", text="مشروع · ماشي قانون حتى يخرج فالجريدة الرسمية", at="هاد القانون باقي", until="الأرقام: البرلمانيين", y=600),
   dict(k="bars", at="الأرقام: البرلمانيين", until="البرنامج: التصويت", box=BAR, bars=[
     ["التعديلات", 6600, "≈ 6.600", "blue"], ["ترفضو", 1700, "+1.700", "red"], ["رجعو", 100, "≈ 100", "green"]]),
   dict(k="steps", at="البرنامج: التصويت", until="والأجل الأخير هو آخر العام", box=WIDE, steps=[
     ["التصويت فاللجنة", "3/12"], ["كيكمل", "4/12 · 9/12"], ["تعديلات الحكومة", "10/12"], ["القاعة", "18/12"]], gap=3.0, check_after=99),
   dict(k="calendar", at="والأجل الأخير هو آخر العام", until="شنو فيه وكيهمك؟", box=WIDE, day=31, month=12, sub="آخر أجل · الميزانية"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="إلى ما تصوتش القانون", until="شنو فيه وكيهمك؟", box=L_BOX),
   dict(k="cards", at="شنو فيه وكيهمك؟", until="أولا، البانسيون. فالنص", box=WIDE, cols=2, cards=[
     ["coin-euro", "البانسيون", "perequazione"], ["clock", "الكوطا 64", "Quota 64"], ["percentage", "الضريبة", "IRPEF 33%"], ["school", "المدارس", "scuola"]], gap=1.5),
   dict(k="vs", at="أولا، البانسيون. فالنص", until="وفالنص كاين حتى سن", box=WIDE,
        right=dict(title="فالنص", value="4 مرات", sub="≈ 2.447 €", icon="file-text", color="green"),
        left=dict(title="اقتراح", value="5 مرات", sub="≈ 3.059 €", icon="alert-triangle", color="gold"), gap=4.0),
   dict(k="people", at="وفالنص كاين حتى سن", until="ثانيا، الكوطا", box=R_BOX, people=["elder"],
        say=[dict(who=0, text="شهر واحد زايد", at=1.0)]),
   dict(k="icons", at="وفالنص كاين حتى سن", until="ثانيا، الكوطا", box=L_BOX, items=[
     ["calendar", "2027 · شهر", "gold"], ["calendar", "2028 · جوج", "red"]], gap=2.5),
   dict(k="steps", at="ثانيا، الكوطا", until="ثالثا، الضريبة", box=WIDE, steps=[
     ["العمر", "64"], ["الكونتريبيوتي", "36"], ["القرار", "؟"]], gap=3.0, check_after=99),
   dict(k="bars", at="ثالثا، الضريبة", until="يعني أغلبية الخدامة", box=BAR, bars=[
     ["33% · دابا حتى", 50000, "50.000 €", "gold"], ["33% · فالنص حتى", 55000, "55.000 €", "green"]]),
   dict(k="people", at="يعني أغلبية الخدامة", until="رابعا، المدارس", box=FULL, people=["worker", "hijab"],
        say=[dict(who=0, text="الخلصة ديالي 1.500", at=0.5), dict(who=1, text="ما كيتبدل والو", at=3.0, bg="green")]),
   dict(k="big", text="≈ 7.000", sub="المناصب فالمدارس · الحكومة قالت غادي تحيد النقص", at="رابعا، المدارس", until="وكاينين اقتراحات أخرى"),
   dict(k="hub", at="وكاينين اقتراحات أخرى", until="النصيحة ديالنا", box=HUBB, center=["file-text", "نقاش"],
        items=[["home", "البني بلا رخصة", "gold"], ["building-bank", "البنوك", "blue"], ["clock", "الكوطا 64", "red"], ["school", "المدارس", "green"]], gap=1.0),
   dict(k="steps", at="النصيحة ديالنا", until="إلى عجبك هاد الشرح", box=WIDE, steps=[
     ["مقترح", ""], ["تصوت فاللجنة", ""], ["قانون فالجريدة", ""]], gap=4.0, check_after=99),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الديكري فلوسي والأجندة", src=S_FLU, items=[
   dict(k="chapter", num="05", title="الديكري فلوسي: باقي 4 أيام", at=0.2, until="الملء المسبق ديال الطلبات"),
   dict(k="calendar", at="الملء المسبق ديال الطلبات", until="شكون خاصو يدير", box=WIDE, day=7, month=12, sub="الاثنين · 20:00 · آخر أجل"),
   dict(k="people", at="شكون خاصو يدير", until="والكليك داي إمتى؟", box=R_BOX, people=["office"],
        say=[dict(who=0, text="أنا المعلم، أنا اللي كندير", at=0.6)]),
   dict(k="steps", at="كيدخل للبورطاي", until="والكليك داي إمتى؟", box=L_BOX, steps=[
     ["البورطاي", "ALI"], ["الكود", "PEC"], ["الكليك داي", "9:00"]], gap=3.0, check_after=99),
   dict(k="steps", at="والكليك داي إمتى؟", until="والعدد الكامل", box=WIDE, steps=[
     ["الفلاحة", "12/1"], ["السياحة", "9/2"], ["الخدمة العادية", "16/2"], ["المساعدة فالديور", "18/2"]], gap=3.0, check_after=99),
   dict(k="bars", at="والعدد الكامل", until="إذن إلى عندك شي واحد", box=BAR, bars=[
     ["الموسمية", 89000, "89.000", "gold"], ["العادية", 76200, "76.200", "blue"], ["فيها الديور", 14000, "14.000", "green"], ["الحرة", 650, "650", "red"]]),
   dict(k="map", **MED, route=["Beni Mellal", "Bergamo", "plane"], at="إذن إلى عندك شي واحد", until="ورد البال: الطلب", box=BIGMAP),
   dict(k="warn", text="الطلب ما كيتشراش · شي واحد طلب منك الفلوس؟ نصب", at="ورد البال: الطلب", until="وللمغاربة بالخصوص", y=600),
   dict(k="icons", at="وللمغاربة بالخصوص", until="ودابا، الأجندة", box=ICO, cols=3, items=[
     ["building-bank", "الكويستورا", "blue"], ["briefcase", "مفتشية الشغل", "gold"], ["file-text", "الكونطرا · 15 يوم", "green"]], gap=2.5),
   dict(k="steps", at="ودابا، الأجندة", until="ستاش وسبعطاش: الأسينيو", box=WIDE, steps=[
     ["الأدي الجديد · التريديتشيزيما", "15/12"], ["الإيمو · الكارطا", "16/12"]], gap=4.0, check_after=99),
   dict(k="steps", at="ستاش وسبعطاش: الأسينيو", until="خليني نحسب معاك", box=WIDE, steps=[
     ["الأسينيو", "16-17/12"], ["الأدي", "23/12"], ["الماماوات · الكريش · الإيزي", "31/12"]], gap=3.0, check_after=99),
   dict(k="big", text="28", sub="يوم باقيين حتى آخر العام", at="خليني نحسب معاك", until="إلى عندك طلب ديال البونوس"),
   dict(k="people", at="إلى عندك طلب ديال البونوس", until="وإلى عندك دار ثانية", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="نخليها لآخر سيمانة؟", at=0.5), dict(who=1, text="لا، دابا", at=3.0, bg="green")]),
   dict(k="map", view="north", pins=["Torino"], labels=False, at="وإلى عندك دار ثانية", until="وكارطا ديديكاطا آ تي: إلى", box=L_BOX),
   dict(k="icons", at="وإلى عندك دار ثانية", until="وكارطا ديديكاطا آ تي: إلى", box=R_BOX, items=[
     ["receipt-tax", "F24", "gold"], ["building-bank", "البانكا", "blue"], ["mail", "البوسطا", "green"]], gap=2.0),
   dict(k="cards", at="وكارطا ديديكاطا آ تي: إلى", box=WIDE, cols=2, cards=[
     ["credit-card", "الكارطا", "500 € · ISEE 15.000"], ["heart", "الماماوات", "60 € · 720 €"]], gap=6.0),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: عائلة فتورينو", src=S_CASE, items=[
   dict(k="chapter", num="06", title="مثال عملي: عائلة فتورينو", at=0.2, until="عائلة من الخيال"),
   dict(k="people", at="عائلة من الخيال", until="نبداو بالحاج محمد", box=FULL, people=["elder", "hijab", "man", "girl"],
        say=[dict(who=0, text="الحاج محمد", at=0.5), dict(who=1, text="الحاجة زهرة", at=3.0), dict(who=2, text="كريم", at=6.0), dict(who=3, text="سلمى", at=9.0)]),
   dict(k="map", view="north", pins=["Torino"], labels=False, at="نبداو بالحاج محمد", until="تسع مية أورو ضرب", box=WIDE),
   dict(k="steps", at="تسع مية أورو ضرب", until="وفالعام، بتلطاش", box=WIDE, steps=[
     ["900 € × 3,2%", "28,80 €"], ["البانسيون الجديدة", "928,80 €"]], gap=4.0, check_after=99),
   dict(k="big", text="≈ 374 €", sub="الزيادة فالعام · 13 شهرية · خام", at="وفالعام، بتلطاش", until="الحاجة زهرة: الحد الأدنى"),
   dict(k="vs", at="الحاجة زهرة: الحد الأدنى", until="إلى جمعنا الجوج", box=WIDE,
        right=dict(title="زهرة · دابا", value="611,85 €", sub="الحد الأدنى", icon="user", color="gold"),
        left=dict(title="من يناير", value="631,43 €", sub="≈ 20 € زايدين", icon="trending-up", color="green"), gap=3.0),
   dict(k="big", text="≈ 48 €", sub="زايدين فالشهر للدار · خام", at="إلى جمعنا الجوج", until="شنو خاصهم يديرو؟"),
   dict(k="doc", at="شنو خاصهم يديرو؟", until="كريم: عندو جوج", box=DOCB, title="CEDOLINO PENSIONE", rows=CED_ROWS,
        focus=1, tag="GENNAIO 2027", done=[0], warn=[], doc_at=0.3),
   dict(k="map", **MED, pins=["Nador"], route=["Torino", "Nador"], at="كريم: عندو جوج", until="فيناير، كيدير الإيزي", box=BIGMAP),
   dict(k="steps", at="فيناير، كيدير الإيزي", until="سلمى: عندها طيارة غدا", box=WIDE, steps=[
     ["الإيزي الجديد", "1/2027"], ["الدار فالناظور", "!"], ["الكونطو فالمغرب", "!"], ["الزيادة", "2/2027"]], gap=3.0, check_after=99),
   dict(k="map", **MED, route=["Milano", "Casablanca"], pins=["Torino"], at="سلمى: عندها طيارة غدا", until="شنو دير؟ أولا", box=BIGMAP),
   dict(k="steps", at="شنو دير؟ أولا", until="وإلى الرحلة ديال الطيارة", box=WIDE, steps=[
     ["الليستة ديال التران", ""], ["شركة الطيارة", ""], ["طوبيس ولا طوموبيل", ""]], gap=4.0, check_after=99),
   dict(k="people", at="وإلى الرحلة ديال الطيارة", until="رابعا، تاخد معاها", box=FULL, people=["girl", "clerk"],
        say=[dict(who=0, text="الرحلة تلغات؟", at=0.5), dict(who=1, text="رحلة أخرى ولا الفلوس", at=3.0, bg="green")]),
   dict(k="icons", at="رابعا، تاخد معاها", until="والأخطاء اللي خاص", box=ICO, cols=3, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "البيرميسو", "gold"], ["plane", "رحلة مباشرة", "green"]], gap=2.5),
   dict(k="steps", at="والأخطاء اللي خاص", until="والخلاصة ديال هاد العائلة", box=WIDE, bad=True, steps=[
     ["تيق فالفيديوهات", ""], ["تنسى الإيزي", ""], ["تنسى الدار فالمغرب", ""], ["بلا الليستة", ""], ["النهار الأخير", ""]], gap=4.0, check_after=99),
   dict(k="hub", at="والخلاصة ديال هاد العائلة", box=HUBB, center=["clipboard-check", "التنظيم"],
        items=[["file-text", "ورقة البانسيون", "gold"], ["users", "الإيزي", "blue"], ["plane", "السفر", "green"], ["building-bank", "الكونطو فالمغرب", "red"]], gap=1.0),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="مجلس النواب صوت"),
   dict(k="bars", at="مجلس النواب صوت", until="دابا هو فمجلس المستشارين", box=BAR, bars=[
     ["مع", 179, "179", "green"], ["ضد", 126, "126", "red"]]),
   dict(k="map", **MED, pins=["Rabat"], at="دابا هو فمجلس المستشارين", until="شنو فيه؟ حسب", box=L_BOX),
   dict(k="steps", at="دابا هو فمجلس المستشارين", until="شنو فيه؟ حسب", box=R_BOX, steps=[
     ["مجلس النواب", "14/11"], ["المستشارين", "دابا"], ["القراءة الثانية", "من بعد"]], gap=3.0, check_after=99),
   dict(k="bars", at="شنو فيه؟ حسب", until="مثال: عندك دار فطنجة", box=BAR, bars=[
     ["الحد · دابا", 40000, "40.000 DH", "gold"], ["الحد · المشروع", 60000, "60.000 DH", "green"]]),
   dict(k="map", **MED, pins=["Tanger"], route=["Milano", "Tanger"], at="مثال: عندك دار فطنجة", until="وكاين تعديل على التيليفونات", box=L_BOX),
   dict(k="vs", at="مثال: عندك دار فطنجة", until="وكاين تعديل على التيليفونات", box=R_BOX,
        right=dict(title="فالشهر", value="4.000 DH", sub="الكرا", icon="home", color="gold"),
        left=dict(title="فالعام", value="48.000 DH", sub="تحت الحد الجديد", icon="calculator", color="green"), gap=3.0),
   dict(k="vs", at="وكاين تعديل على التيليفونات", until="واش هادشي كيهم التيليفون", box=WIDE,
        right=dict(title="دابا", value="2,5%", sub="الرسوم", icon="phone", color="gold"),
        left=dict(title="التعديل", value="10%", sub="مشروع", icon="phone", color="red"), gap=3.0),
   dict(k="people", at="واش هادشي كيهم التيليفون", until="الخبر الثاني: التحويلات", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="والتيليفون اللي فالصاك؟", at=0.5), dict(who=1, text="سول الديوانة", at=3.0, bg="green")]),
   dict(k="big", text="≈ 116,8", sub="مليار درهم · التحويلات حتى آخر أكتوبر", at="الخبر الثاني: التحويلات", until="وحتى نتا، إلى كتصيفط"),
   dict(k="icons", at="وحتى نتا، إلى كتصيفط", until="الخبر الثالث: نصائح", box=ICO, cols=3, items=[
     ["building-bank", "البنكة", "blue"], ["wallet", "الوكالة", "gold"], ["percentage", "الكومسيون", "red"]], gap=2.0),
   dict(k="cards", at="الخبر الثالث: نصائح", until="ولكن فإيطاليا، البيرمي", box=WIDE, cols=2, cards=[
     ["license", "البيرمي", "online · NARSA"], ["file-certificate", "بطاقة السوابق", "online · consolato"]], gap=3.0),
   dict(k="warn", text="البيرمي المغربي فإيطاليا: عام واحد من الريزيدينسا", at="ولكن فإيطاليا، البيرمي", until="أولا، البيرميسو", y=600),
   dict(k="map", **MED, route=["Bologna", "Casablanca"], at="أولا، البيرميسو", until="ثانيا، الفلوس", box=BIGMAP),
   dict(k="icons", at="ثانيا، الفلوس", until="رابعا، شوف الباسبور", box=ICO, cols=3, items=[
     ["cash", "الفلوس نقدا", "gold"], ["car", "180 يوم", "blue"], ["alert-triangle", "الخطية", "red"]], gap=3.0),
   dict(k="icons", at="رابعا، شوف الباسبور", until="خامسا، إلى عندك طيارة", box=ICO, cols=3, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "البطاقة الوطنية", "gold"], ["calendar", "موعد القنصلية", "green"]], gap=2.0),
   dict(k="people", at="خامسا، إلى عندك طيارة", until="وسادسا، الكولي", box=FULL, people=["woman", "elder"],
        say=[dict(who=0, text="عندي طيارة غدا", at=0.5), dict(who=1, text="شوف مع الشركة", at=3.0, bg="green")]),
   dict(k="hub", at="وسادسا، الكولي", box=HUBB, center=["truck", "الكولي"],
        items=[["shopping-cart", "أونلاين", "blue"], ["world", "برا أوروبا", "gold"], ["coin-euro", "على كل نوع", "red"], ["calculator", "حسب قبل", "green"]], gap=1.0),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول، من حسناء"),
   dict(k="people", at="السؤال الأول، من حسناء", until="السؤال الثاني، من عبد الله", box=FULL, people=["hijab", "office"],
        say=[dict(who=0, text="الواليد عندو 2.500 أورو", at=0.5), dict(who=1, text="كتسنى الميزانية", at=6.0, bg="green")]),
   dict(k="people", at="السؤال الثاني، من عبد الله", until="السؤال الثالث، من مريم", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="والأسينيو سوسيالي؟", at=0.5), dict(who=1, text="شوف ورقة يناير", at=5.0, bg="green")]),
   dict(k="people", at="السؤال الثالث، من مريم", until="السؤال الرابع، من رشيد", box=R_BOX, people=["girl"],
        say=[dict(who=0, text="التران مع 8 الصباح؟", at=0.5)]),
   dict(k="steps", at="الجواب: التران الجهوي مضمون", until="السؤال الرابع، من رشيد", box=L_BOX, steps=[
     ["06:00 - 09:00", "مضمون"], ["غير الليستة", "!"]], gap=2.0, check_after=99),
   dict(k="people", at="السؤال الرابع، من رشيد", until="السؤال الخامس، من خديجة", box=FULL, people=["man", "woman"],
        say=[dict(who=0, text="نعاود الطلب؟", at=0.5), dict(who=1, text="لا · الإيزي آه", at=3.5, bg="green")]),
   dict(k="people", at="السؤال الخامس، من خديجة", until="السؤال السادس، من يونس", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="خويا فالمغرب", at=0.5)]),
   dict(k="map", **MED, route=["Casablanca", "Brescia", "plane"], at="السؤال الخامس، من خديجة", until="السؤال السادس، من يونس", box=L_BOX),
   dict(k="people", at="السؤال السادس، من يونس", until="السؤال السابع، من سعاد", box=FULL, people=["student", "office"],
        say=[dict(who=0, text="الكوطا 64 تقررات؟", at=0.5), dict(who=1, text="لا، باقي نقاش", at=4.0, bg="green")]),
   dict(k="people", at="السؤال السابع، من سعاد", until="السؤال التامن، من حميد", box=R_BOX, people=["woman"],
        say=[dict(who=0, text="دار فطنجة مكرية", at=0.5)]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Tanger"], labels=False, at="السؤال السابع، من سعاد", until="السؤال التامن، من حميد", box=L_BOX),
   dict(k="people", at="السؤال التامن، من حميد", until="السؤال التاسع، من نادية", box=FULL, people=["worker", "doctor"],
        say=[dict(who=0, text="والسبيطار غدا؟", at=0.5), dict(who=1, text="المستعجل كيبقى", at=3.0, bg="green")]),
   dict(k="people", at="السؤال التاسع، من نادية", until="السؤال العاشر، من كمال", box=FULL, people=["elder", "girl"],
        say=[dict(who=0, text="خاصني ندير طلب؟", at=0.5), dict(who=1, text="لا، كتجي بوحدها", at=3.0, bg="green")]),
   dict(k="people", at="السؤال العاشر، من كمال", until="السؤال الحداش، من إلياس", box=R_BOX, people=["man"],
        say=[dict(who=0, text="الإيزي حتى فبراير؟", at=0.5)]),
   dict(k="vs", at="الجواب: المصادر ما متفقينش", until="السؤال الحداش، من إلياس", box=L_BOX,
        right=dict(title="31/12", value="كيسالي", sub="مصادر", icon="calendar", color="red"),
        left=dict(title="فبراير", value="مقبول", sub="مصادر أخرى", icon="calendar", color="gold"), gap=2.0),
   dict(k="people", at="السؤال الحداش، من إلياس", until="السؤال التناش، من زينب", box=R_BOX, people=["student"],
        say=[dict(who=0, text="الواليدة جاية غدا", at=0.5)]),
   dict(k="map", **MED, route=["Casablanca", "Perugia", "plane"], at="السؤال الحداش، من إلياس", until="السؤال التناش، من زينب", box=L_BOX),
   dict(k="people", at="السؤال التناش، من زينب", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="شنو نشري بالكارطا؟", at=0.5), dict(who=1, text="الماكلة · قبل 16", at=3.0, bg="green")]),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص والتواريخ", at=0.2, until="البانسيونات كتزاد"),
   dict(k="rows", at="البانسيونات كتزاد", until="الأجندة: الليلة وغدا", y=250, gap=100, size=42, rows=[
     ("البانسيون من يناير", "3,2%", "البانسيونات كتزاد"),
     ("الإضراب: التران", "21:00 - 21:00", "الإضراب العام: التران"),
     ("الأسينيو أونيكو", "16-17/12", "الأسينيو أونيكو: ستاش"),
     ("الميزانية: القاعة", "18/12", "الميزانية: التصويت"),
     ("الديكري فلوسي", "7/12 · 20:00", "الديكري فلوسي: الملء"),
     ("التحويلات", "116,8 MMDH", "ومن المغرب: قانون"),
   ]),
   dict(k="steps", at="الأجندة: الليلة وغدا", until="ستاش، الإيمو", box=WIDE, steps=[
     ["الإضراب", "3-4/12"], ["الديكري فلوسي", "7/12"], ["تعديلات الحكومة", "10/12"], ["الأدي الجديد", "15/12"]], gap=2.0, check_after=99),
   dict(k="steps", at="ستاش، الإيمو", until="إلى كان عندك سؤال", box=WIDE, steps=[
     ["الإيمو · الكارطا", "16/12"], ["الأسينيو", "16-17/12"], ["الميزانية", "18/12"], ["الأدي", "23/12"], ["الماماوات · الإيزي", "31/12"]], gap=2.0, check_after=99),
   dict(k="cta", at="إلى كان عندك سؤال", until="وسيفي هاد الفيديو", text="كتب سؤالك", sub="فالكومونتير"),
   dict(k="people", at="وسيفي هاد الفيديو", until="ابوني فالقناة، وفعل", box=FULL, people=["man", "elder", "girl"],
        say=[dict(who=1, text="عندي البانسيون", at=1.0), dict(who=2, text="مسافرة غدا", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، وفعل", until="وفالنشرات الجاية", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="cards", at="وفالنشرات الجاية", until="هادا محتوى إخباري", box=WIDE, cols=3, cards=[
     ["file-text", "الميزانية", "voti"], ["users", "الأسينيو", "INPS 2027"], ["building-bank", "المغرب", "PLF 2027"]], gap=2.0),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="هادا محتوى إخباري", box=BIGMAP),
 ]),
]

THUMB = dict(
  title=[("البانسيون غادي تزيد من يناير", (236, 196, 96)), "زيادة كاملة حتى تقريبا 2.447 أورو", "والإضراب: التران من الليلة"],
  num="+32 €", numsub="على بانسيون ديال 1.000 أورو خام فالشهر",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
