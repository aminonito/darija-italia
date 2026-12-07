import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-07.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-07-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-07-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_AUU = "D.M. MEF-Lavoro (GU 24/11/2026) · InformazioneFiscale 26/11 · QuiFinanza 24/11 · INPS circ. 7/2026"
S_GAS = "ARERA comunicato 2/12/2026 · Teleborsa 2/12 · SoldiOnline/ANSA 2/12 · ARERA bonus sociali · ARERA del. 58/2026"
S_SCA = "Min. Lavoro circ. 7185 · InformazioneFiscale 19/10 · Edotto 2/10 · InformazioneFiscale 26/10 · Edotto 16/11"
S_MAN = "QuiFinanza 4/12 · L'Espresso 4/12 · Finanza.com 28/11 · Quotidiano.net 17/11 · D.M. MEF 13/11/2026 (GU 24/11)"
S_AGE = "INPS · InformazioneFiscale · QuiFinanza · Lentepubblica · Money.it · Comuni (IMU) · registro 21/11-6/12"
S_CASE = "Esempio di fantasia · art. 193 CdS · SicurAUTO · alVolante · ComparaSemplice · IVASS via Teleborsa 24/9 e SmartWorld"
S_MAR = "finances.gov.ma 14/11 · FNH 15/11 · La Vie Éco 4/12 · Le Brief 17/11 · Hespress · Médias24 · Yabiladi · NARSA via MAP"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
POL = ["TARGA", "SCADENZA", "FRAZIONAMENTO", "PREMIO"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · الأسينيو أونيكو 2027", src=S_HOME, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="إلى ما زال ما مشترك", sub="الاثنين 7 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["woman", "man", "girl"],
        say=[dict(who=0, text="الأسينيو غادي يزيد؟", at=0.8), dict(who=1, text="والغاز؟", at=5.0)]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["users", "الأسينيو", "assegno unico"], ["flame", "الغاز", "ARERA"], ["clock", "اليوم آخر أجل", "7/12"],
     ["building-bank", "الميزانية", "manovra"], ["calendar", "الأجندة", "dicembre"]], gap=3.0),
   dict(k="map", view="north", pins=["Torino"], labels=True, at="ومن بعد، مثال عملي", until="ومن المغرب، قانون", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="ومن المغرب، قانون", until="قبل ما نبداو، جوج", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: الأسينيو", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "الإينبس", "green"], ["scale", "الكاف", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="الأسينيو أونيكو 2027", at="الخبر الأول: الأسينيو", until="الأسينيو أونيكو كيتزاد"),
   dict(k="people", at="الأسينيو أونيكو كيتزاد", until="البانسيونات عندها زيادة", box=FULL, people=["hijab", "child"],
        say=[dict(who=0, text="شحال غادي يزيد؟", at=0.5)]),
   dict(k="big", text="3,2%", sub="GU 24/11/2026 · البانسيونات", at="البانسيونات عندها زيادة", until="بعض المواقع كانو"),
   dict(k="vs", at="بعض المواقع كانو", until="شحال كتعني بالأورو؟", box=WIDE,
        right=dict(title="تقدير", value="2,9%", sub="قبل القرار", icon="x", color="red"),
        left=dict(title="القرار", value="3,2%", sub="GU 24/11", icon="check", color="green"), gap=2.0),
   dict(k="bars", at="شحال كتعني بالأورو؟", until="مثال: عائلة عندها جوج", box=BAR, bars=[
     ["الماكسيموم 2026", 203.80, "203,80 €", "gold"], ["2027", 210.32, "210 €", "green"],
     ["المينيموم 2026", 58.30, "58,30 €", "gold"], ["2027 ", 60.17, "60 €", "green"]]),
   dict(k="text", text="الولد القاصر · فالشهر · تقريبا", at="شحال كتعني بالأورو؟", until="مثال: عائلة عندها جوج", y=880, size=42),
   dict(k="vs", at="مثال: عائلة عندها جوج", until="ومثال آخر: عائلة", box=WIDE,
        right=dict(title="جوج ولاد · 2026", value="407,60 €", sub="الإيزي صغير", icon="users", color="gold"),
        left=dict(title="2027", value="420,64 €", sub="13 € زايدين", icon="trending-up", color="green"), gap=2.5),
   dict(k="map", view="italy", pins=["Bologna"], labels=False, at="ومثال آخر: عائلة", until="ولكن ردو البال: الزيادة", box=L_BOX),
   dict(k="people", at="ومثال آخر: عائلة", until="ولكن ردو البال: الزيادة", box=R_BOX, people=["man"],
        say=[dict(who=0, text="غير جوج أورو", at=3.0, bg="gold")]),
   dict(k="steps", at="ولكن ردو البال: الزيادة", until="وكاين حاجة أخرى مهمة", box=WIDE, steps=[
     ["يناير", "2026"], ["فبراير", "2027"], ["الفرق", "من بعد"]], gap=2.5, check_after=99),
   dict(k="calendar", at="وكاين حاجة أخرى مهمة", until="إلى درتي الإيزي الجديد", box=WIDE, day=31, month=12, sub="الإيزي كيموت"),
   dict(k="steps", at="إلى درتي الإيزي الجديد", until="والإينبس باقي ما خرجش", box=WIDE, steps=[
     ["قبل آخر فبراير", "100%"], ["بلا إيزي من مارس", "min"], ["قبل آخر يونيو", "الفرق كيرجع"]], gap=3.0, check_after=99),
   dict(k="map", **MED, pins=["Nador"], at="والإينبس باقي ما خرجش", box=BIGMAP),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الغاز ديال نونبر", src=S_GAS, items=[
   dict(k="chapter", num="02", title="الغاز ديال الدار", at=0.2, until="أريرا، اللي هي الهيئة"),
   dict(k="map", view="italy", pins=["Milano"], labels=False, at="أريرا، اللي هي الهيئة", until="الثمن ديال المادة", box=L_BOX),
   dict(k="people", at="أريرا، اللي هي الهيئة", until="الثمن ديال المادة", box=R_BOX, people=["elder", "hijab"],
        say=[dict(who=0, text="الفاتورة طلعات؟", at=1.0)]),
   dict(k="big", text="90,12 €/MWh", sub="CMEM · NOVEMBRE 2026", at="الثمن ديال المادة", until="والفاتورة ديال العائلة"),
   dict(k="bars", at="والفاتورة ديال العائلة", until="وعلاش الزيادة ديال نونبر", box=BAR, bars=[
     ["أكتوبر", 9.1, "9,1%", "red"], ["نونبر", 1.2, "1,2%", "gold"]]),
   dict(k="hub", at="وعلاش الزيادة ديال نونبر", until="شكون هي العائلة النموذجية؟", box=HUBB, center=["flame", "الثمن"],
        items=[["chart-bar", "السوق", "blue"], ["calendar", "كل شهر", "gold"], ["file-text", "أريرا", "green"], ["receipt", "الفاتورة", "red"]], gap=1.5),
   dict(k="icons", at="شكون هي العائلة النموذجية؟", until="وحسب جوج ديال جمعيات", box=ICO, cols=3, items=[
     ["flame", "الشوفاج", "red"], ["droplet", "الما السخون", "blue"], ["home", "الكوزينة", "gold"]], gap=1.2),
   dict(k="text", text="1.100 smc · فالعام", at="شكون هي العائلة النموذجية؟", until="وحسب جوج ديال جمعيات", y=880, size=44),
   dict(k="big", text="1.969 €", sub="الغاز فالعام · UNC · Codacons", at="وحسب جوج ديال جمعيات", until="خلينا نحسبوها بالشهر"),
   dict(k="vs", at="خلينا نحسبوها بالشهر", until="شنو تقدر دير؟", box=WIDE,
        right=dict(title="فالعام", value="1.969 €", sub="الغاز", icon="flame", color="red"),
        left=dict(title="فالشهر", value="164 €", sub="تقريبا", icon="calendar", color="gold"), gap=2.0),
   dict(k="cards", at="شنو تقدر دير؟", until="أولا، البونس السوسيال.", box=WIDE, cols=2, cards=[
     ["file-text", "البونس", "ISEE"], ["receipt", "الفاتورة", "tutela?"], ["scale", "قارن", "Portale Offerte"], ["home", "الاستهلاك", "-1°C"]], gap=0.6),
   dict(k="big", text="9.796 €", sub="ISEE · BONUS SOCIALE", at="أولا، البونس السوسيال.", until="والإيزي كتديرو فالكاف"),
   dict(k="steps", at="والإيزي كتديرو فالكاف", until="ثانيا، إلى ما عرفتيش", box=WIDE, steps=[
     ["الإيزي", "CAF / INPS"], ["أوتوماتيكي", "BONUS"], ["فالفاتورة", "SCONTO"]], gap=2.0, check_after=99),
   dict(k="people", at="ثانيا، إلى ما عرفتيش", until="رابعا، الاستهلاك", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="أنا فالثمن المنظم؟", at=0.6), dict(who=1, text="شوف الفاتورة", at=3.5, bg="green")]),
   dict(k="vs", at="ثالثا، قارن العروض", until="وخبر صغير على الضو", box=WIDE,
        right=dict(title="البورطال", value="ARERA", sub="قارن", icon="check", color="green"),
        left=dict(title="فالتيليفون", value="لا", sub="بلا قراية", icon="x", color="red"), gap=2.5),
   dict(k="icons", at="رابعا، الاستهلاك", until="ثالثا، قارن العروض", box=ICO, cols=3, items=[
     ["flame", "درجة ناقصة", "gold"], ["home", "البيبان", "blue"], ["wallet", "الفرق", "green"]], gap=1.0),
   dict(k="calendar", at="وخبر صغير على الضو", until="هادشي غير للضو", box=WIDE, day=1, month=12, sub="الضو · نهار واحد"),
   dict(k="vs", at="هادشي غير للضو", until="ونصيحة أخيرة", box=WIDE,
        right=dict(title="الضو", value="1", sub="نهار خدمة", icon="bolt", color="green"),
        left=dict(title="الغاز", value="لا", sub="ماشي معني", icon="flame", color="red"), gap=2.0),
   dict(k="people", at="ونصيحة أخيرة", box=FULL, people=["elder", "man"],
        say=[dict(who=1, text="عطيني الكود", at=0.6, bg="red"), dict(who=0, text="لا!", at=3.0, bg="green")]),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · اليوم آخر أجل", src=S_SCA, items=[
   dict(k="chapter", num="03", title="اليوم آخر أجل", at=0.2, until="الأجل الأول: الديكري"),
   dict(k="calendar", at="الأجل الأول: الديكري", until="عاودو معايا", box=WIDE, day=7, month=12, sub="حتى 20:00 · DECRETO FLUSSI"),
   dict(k="people", at="عاودو معايا", until="ومن تسعة حتى تلطاش", box=FULL, people=["office", "worker"],
        say=[dict(who=0, text="أنا اللي كندير الطلب", at=0.5, bg="green"), dict(who=1, text="وأنا فالمغرب", at=3.5)]),
   dict(k="vs", at="ومن تسعة حتى تلطاش", until="والكليك داي ديال العام", box=WIDE,
        right=dict(title="من 9 حتى 13/12", value="تكمل", sub="طلب بديتيه", icon="check", color="green"),
        left=dict(title="طلب جديد", value="لا", sub="من بعد اليوم", icon="x", color="red"), gap=2.5),
   dict(k="steps", at="والكليك داي ديال العام", until="والكوطا ديال العام", box=WIDE, steps=[
     ["الفلاحة", "12/1"], ["السياحة", "9/2"], ["الخدمة العادية", "16/2"], ["المساعدة العائلية", "18/2"]], gap=2.0, check_after=99),
   dict(k="big", text="165.850", sub="QUOTE 2027", at="والكوطا ديال العام", until="ومن بعد الموافقة"),
   dict(k="map", **MED, route=["Casablanca", "Milano", "plane"], at="ومن بعد الموافقة", until="ونعاودوها مرة أخرى", box=BIGMAP),
   dict(k="people", at="ونعاودوها مرة أخرى", until="الأجل الثاني: الروتاماسيوني", box=FULL, people=["man", "worker"],
        say=[dict(who=0, text="خلصني ونجيب ليك كونطرا", at=0.5, bg="red"), dict(who=1, text="نصب!", at=3.5, bg="gold")]),
   dict(k="big", text="7/12", sub="ROTTAMAZIONE-QUATER · التسامح", at="الأجل الثاني: الروتاماسيوني", until="علاش مهم؟"),
   dict(k="steps", bad=True, at="علاش مهم؟", until="وانتبه: الروتاماسيوني كوينكويس", box=WIDE, steps=[
     ["ما خلصتيش", "x"], ["ناقص", "x"], ["من بعد التسامح", "x"]], gap=1.5, check_after=99),
   dict(k="cards", at="وانتبه: الروتاماسيوني كوينكويس", until="وغدا الثلاثاء تمنية", box=WIDE, cols=2, cards=[
     ["receipt-tax", "QUATER", "5 giorni"], ["alert-triangle", "QUINQUIES", "regole diverse"]], gap=1.5),
   dict(k="calendar", at="وغدا الثلاثاء تمنية", until="مثال: يوسف خدام", box=WIDE, day=8, month=12, sub="عيد · مسدود"),
   dict(k="map", view="north", pins=["Bergamo"], labels=False, at="مثال: يوسف خدام", until="ومن بعد يحتفظ بالوصل", box=L_BOX),
   dict(k="people", at="مثال: يوسف خدام", until="ومن بعد يحتفظ بالوصل", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="نسيت القسط!", at=1.0, bg="gold")]),
   dict(k="hub", at="ومن بعد يحتفظ بالوصل", box=HUBB, center=["receipt", "الخلاص"],
        items=[["building-bank", "البنكة", "blue"], ["phone", "الأبليكاسيون", "green"], ["file-text", "الوصل", "gold"], ["users", "الكاف", "red"]], gap=1.0),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الميزانية 2027", src=S_MAN, items=[
   dict(k="chapter", num="04", title="الميزانية 2027", at=0.2, until="تذكير قبل كلشي"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="تذكير قبل كلشي", until="شنو وقع هاد السيمانة؟", box=L_BOX),
   dict(k="people", at="تذكير قبل كلشي", until="شنو وقع هاد السيمانة؟", box=R_BOX, people=["office"],
        say=[dict(who=0, text="باقي مشروع", at=1.0, bg="gold")]),
   dict(k="cards", at="شنو وقع هاد السيمانة؟", until="شنو كاين فالتعديلات", box=WIDE, cols=2, cards=[
     ["file-text", "6.600 تعديل", "parlamento"], ["building-bank", "20 تعديل", "governo"]], gap=2.5),
   dict(k="hub", at="شنو كاين فالتعديلات", until="أولا، الآبي سوسيال.", box=HUBB, center=["building-bank", "الحكومة"],
        items=[["user", "الآبي سوسيال", "green"], ["credit-card", "البنوك", "blue"], ["home", "السوبر بونس", "gold"], ["building-store", "الشركات", "red"]], gap=0.8),
   dict(k="icons", at="أولا، الآبي سوسيال.", until="المشكل كان", box=ICO, cols=4, items=[
     ["briefcase", "بلا خدمة", "blue"], ["heart", "مريض فالدار", "red"], ["user", "إعاقة", "gold"], ["tool", "خدمة صعيبة", "green"]], gap=1.5),
   dict(k="people", at="المشكل كان", until="والآبي سوسيال كتعطي", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="بديت من بعد 1996", at=0.6), dict(who=1, text="دابا: مرفوض", at=4.0, bg="red")]),
   dict(k="big", text="1.500 €", sub="APE SOCIALE · خامة فالشهر", at="والآبي سوسيال كتعطي", until="هادا مهم لبزاف"),
   dict(k="map", **MED, route=["Casablanca", "Torino", "plane"], at="هادا مهم لبزاف", until="ثانيا، البنوك.", box=BIGMAP),
   dict(k="cards", at="ثانيا، البنوك.", until="وشنو اللي رسمي من دابا؟", box=WIDE, cols=2, cards=[
     ["building-bank", "البنوك", "3 anni"], ["home", "السوبر بونس", "crediti"]], gap=3.0),
   dict(k="big", text="3,2%", sub="البانسيونات · يناير 2027 · رسمي", at="وشنو اللي رسمي من دابا؟", until="مثال: بانسيون ديال ألف"),
   dict(k="bars", at="مثال: بانسيون ديال ألف", until="وشنو باقي غير كلام؟", box=BAR, bars=[
     ["1.000 €", 32, "32 €", "green"], ["1.500 €", 48, "48 €", "blue"], ["2.447 €", 78.32, "78 €", "gold"]]),
   dict(k="cards", at="وشنو باقي غير كلام؟", until="والتواريخ؟", box=WIDE, cols=3, cards=[
     ["user", "الكوطا 64", "?"], ["trending-up", "5 مرات", "?"], ["receipt-tax", "الروتاماسيوني", "?"]], gap=1.5),
   dict(k="steps", at="والتواريخ؟", until="وعلاش كنعاودو", box=WIDE, steps=[
     ["اللجنة", "dicembre"], ["مجلس النواب", "Camera"], ["مجلس الشيوخ", "Senato"], ["قبل", "31/12"]], gap=2.0, check_after=99),
   dict(k="people", at="وعلاش كنعاودو", until="إلى عجبك هاد الشرح", box=FULL, people=["girl", "man"],
        say=[dict(who=0, text="بونس جديد!", at=0.6, bg="red"), dict(who=1, text="فين المصدر؟", at=5.0, bg="gold")]),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · الأجندة ديال دجنبر", src=S_AGE, items=[
   dict(k="chapter", num="05", title="الأجندة ديال دجنبر", at=0.2, until="نهار خمسطاش دجنبر: الأدي"),
   dict(k="calendar", at="نهار خمسطاش دجنبر: الأدي", until="وتذكير: الأدي", box=WIDE, day=15, month=12, sub="ADI · الطلبات الجديدة"),
   dict(k="big", text="10.140 €", sub="ISEE · ADI", at="وتذكير: الأدي", until="نهار ستاش دجنبر، تلاتة"),
   dict(k="cards", at="نهار ستاش دجنبر، تلاتة", until="الأولى، الكارطا", box=WIDE, cols=3, cards=[
     ["shopping-cart", "الكارطا", "500 €"], ["home", "الإيمو", "saldo"], ["receipt-tax", "F24", "partita IVA"]], gap=0.8),
   dict(k="vs", at="الأولى، الكارطا", until="والكارطا كتشدها", box=WIDE,
        right=dict(title="الإيزي", value="15.000 €", sub="تحت", icon="file-text", color="gold"),
        left=dict(title="الكارطا", value="500 €", sub="قبل 16/12", icon="shopping-cart", color="green"), gap=2.5),
   dict(k="people", at="والكارطا كتشدها", until="الثانية، الإيمو", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="فين نشدها؟", at=0.5), dict(who=1, text="فالبوسطا", at=3.0, bg="green")]),
   dict(k="bars", at="الثانية، الإيمو", until="الثالثة، اللي عندو", box=BAR, bars=[
     ["فالعام", 722.40, "722 €", "gold"], ["يونيو", 361.20, "361 €", "blue"], ["دجنبر", 361.20, "361 €", "green"]]),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="الثالثة، اللي عندو", until="نهار ستاش وسبعطاش", box=L_BOX),
   dict(k="people", at="الثالثة، اللي عندو", until="نهار ستاش وسبعطاش", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="فالوقت", at=1.0)]),
   dict(k="calendar", at="نهار ستاش وسبعطاش", until="والخلصة ديال دجنبر", box=WIDE, day=16, month=12, sub="الأسينيو أونيكو · جوج أيام"),
   dict(k="cards", at="والخلصة ديال دجنبر", until="نهار تمنية وعشرين", box=WIDE, cols=2, cards=[
     ["building-factory", "القطاع الخاص", "CCNL"], ["school", "الدولة", "NoiPA 15/12"]], gap=2.0),
   dict(k="calendar", at="نهار تمنية وعشرين", until="ونهار واحد وتلاتين دجنبر، جوج", box=WIDE, day=28, month=12, sub="ACCONTO IVA"),
   dict(k="big", text="720 €", sub="BONUS MAMME · قبل 31/12", at="ونهار واحد وتلاتين دجنبر، جوج", until="والإيزي ديال هاد العام"),
   dict(k="map", **MED, pins=["Oujda"], at="والإيزي ديال هاد العام", until="وما تنساش البونس", box=BIGMAP),
   dict(k="big", text="1.000 €", sub="BONUS NUOVI NATI · 120 يوم", at="وما تنساش البونس", until="نصيحة: كتب هاد"),
   dict(k="people", at="نصيحة: كتب هاد", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="سيفيتو", at=0.6, bg="green"), dict(who=1, text="ماشي النهار الأخير", at=4.0, bg="gold")]),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: الأسورانس", src=S_CASE, items=[
   dict(k="chapter", num="06", title="مثال عملي: الأسورانس", at=0.2, until="هاد العائلة من الخيال"),
   dict(k="map", view="north", pins=["Torino"], labels=True, at="هاد العائلة من الخيال", until="أول حاجة: نقراو", box=L_BOX),
   dict(k="people", at="هاد العائلة من الخيال", until="أول حاجة: نقراو", box=R_BOX, people=["man", "hijab"],
        say=[dict(who=0, text="كريم", at=1.0), dict(who=1, text="نمشيو للمغرب؟", at=5.0)]),
   dict(k="doc", at="أول حاجة: نقراو", until="السطر الأول: الماتريكولا", box=DOCB, title="POLIZZA RC AUTO",
        rows=POL, focus=None, tag="CERTIFICATO", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="السطر الأول: الماتريكولا", until="السطر الثاني: التاريخ", box=DOCB, title="POLIZZA RC AUTO",
        rows=POL, focus=0, tag="04 · TARGA", done=[], warn=[], doc_at=0.2),
   dict(k="doc", at="السطر الثاني: التاريخ", until="وعلاش هاد السطر مهم", box=DOCB, title="POLIZZA RC AUTO",
        rows=POL, focus=1, tag="03 · 05/01/2027", done=[0], warn=[], doc_at=0.2),
   dict(k="steps", at="وعلاش هاد السطر مهم", until="السطر الثالث: طريقة", box=WIDE, steps=[
     ["التاريخ", "05/01"], ["التسامح", "15"], ["آخر نهار", "20/01"]], gap=1.5, check_after=99),
   dict(k="doc", at="السطر الثالث: طريقة", until="السطر الرابع: الثمن", box=DOCB, title="POLIZZA RC AUTO",
        rows=POL, focus=2, tag="02 · ANNUALE", done=[0, 1], warn=[], doc_at=0.2),
   dict(k="doc", at="السطر الرابع: الثمن", until="خلينا نحسبوها: ربعمية", box=DOCB, title="POLIZZA RC AUTO",
        rows=POL, focus=3, tag="01 · PREMIO", done=[0, 1, 2], warn=[], doc_at=0.2),
   dict(k="vs", at="خلينا نحسبوها: ربعمية", until="دابا، شنو كيوقع", box=WIDE,
        right=dict(title="الأسورانس", value="422 €", sub="المعدل فالعام", icon="car", color="green"),
        left=dict(title="الخطية", value="866 €", sub="الحد الأدنى", icon="alert-triangle", color="red"), gap=3.0),
   dict(k="bars", at="دابا، شنو كيوقع", until="والطوموبيل كتحجز", box=BAR, bars=[
     ["الحد الأدنى", 866, "866 €", "gold"], ["الماكسيموم", 3464, "3.464 €", "red"], ["العودة", 6928, "6.928 €", "red"]]),
   dict(k="icons", at="والطوموبيل كتحجز", until="وحتى الطوموبيل الواقفة", box=ICO, cols=3, items=[
     ["x", "5 نقط", "red"], ["car", "الحجز", "gold"], ["calendar", "6 شهور", "blue"]], gap=1.2),
   dict(k="people", at="وحتى الطوموبيل الواقفة", until="وكيفاش كريم يتأكد؟", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="واقفة فالزنقة؟", at=0.5), dict(who=1, text="حتى هي", at=2.5, bg="gold")]),
   dict(k="steps", at="وكيفاش كريم يتأكد؟", until="والسفر للمغرب؟", box=WIDE, steps=[
     ["Portale dell'Automobilista", "1"], ["الماتريكولا", "2"], ["مأمنة؟", "3"]], gap=1.5, check_after=99),
   dict(k="map", **MED, route=["Genova", "Tanger", "ship"], at="والسفر للمغرب؟", until="والغلطات اللي كيديروها", box=BIGMAP),
   dict(k="steps", bad=True, at="والغلطات اللي كيديروها", until="وإلى بغيتي تقارن", box=WIDE, steps=[
     ["كتجدد بوحدها", "x"], ["فالزنقة بلا أسورانس", "x"], ["الواتساب", "x"], ["المغرب بلا سؤال", "x"]], gap=2.0, check_after=99),
   dict(k="hub", at="وإلى بغيتي تقارن", box=HUBB, center=["scale", "قارن"],
        items=[["file-text", "الماكسيمال", "blue"], ["check", "الضمانات", "green"], ["coin-euro", "الفرانشيز", "gold"], ["car", "التغطية", "red"]], gap=1.2),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="الخبر الأول من المغرب"),
   dict(k="map", **MED, pins=["Rabat"], at="الخبر الأول من المغرب", until="بمية وتسعة وسبعين", box=BIGMAP),
   dict(k="bars", at="بمية وتسعة وسبعين", until="من بعد، مجلس المستشارين", box=BAR, bars=[
     ["مع", 179, "179", "green"], ["ضد", 126, "126", "red"]]),
   dict(k="bars", at="من بعد، مجلس المستشارين", until="يعني: باقي ما تصادقش", box=BAR, bars=[
     ["مع", 47, "47", "green"], ["ضد", 15, "15", "red"], ["ما صوتوش", 2, "2", "gold"]]),
   dict(k="steps", at="يعني: باقي ما تصادقش", until="شنو فيه اللي يقدر", box=WIDE, steps=[
     ["مجلس النواب", "14/11"], ["المستشارين", "3/12"], ["القراءة الثانية", "?"]], gap=1.5, check_after=1),
   dict(k="bars", at="شنو فيه اللي يقدر", until="مثال: دار فطنجة", box=BAR, bars=[
     ["دابا", 40000, "40.000 DH", "gold"], ["المشروع", 60000, "60.000 DH", "green"]]),
   dict(k="map", **MED, pins=["Tanger"], at="مثال: دار فطنجة", until="اليوم هادا فوق", box=BIGMAP),
   dict(k="big", text="48.000 DH", sub="4.000 DH × 12", at="اليوم هادا فوق", until="وفالمشروع كاين حتى"),
   dict(k="cards", at="وفالمشروع كاين حتى", until="الخبر الثاني: الفلوس", box=WIDE, cols=2, cards=[
     ["users", "العائلة", "da 600 a 700 DH"], ["briefcase", "المقاول الذاتي", "da 80.000 a 100.000 DH"]], gap=2.5),
   dict(k="big", text="116,8 مليار", sub="درهم · آخر أكتوبر", at="الخبر الثاني: الفلوس", until="ونصيحة: ملي كتصيفط"),
   dict(k="people", at="ونصيحة: ملي كتصيفط", until="والدرهم فهاد الأسابيع", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="شحال الصرف؟", at=0.5), dict(who=1, text="قارن", at=2.5, bg="green")]),
   dict(k="vs", at="والدرهم فهاد الأسابيع", until="الخبر الثالث: العطلة", box=WIDE,
        right=dict(title="الأورو", value="=", sub="مستقر", icon="currency-euro", color="green"),
        left=dict(title="الدرهم", value="=", sub="بلا فرق كبير", icon="coin-euro", color="blue"), gap=2.0),
   dict(k="hub", at="الخبر الثالث: العطلة", until="إلى كان البيرميسو فالتجديد", box=HUBB, center=["luggage", "العطلة"],
        items=[["plane", "ديريكت", "blue"], ["cash", "10.000 €", "red"], ["car", "180 يوم", "gold"], ["e-passport", "الباسبور", "green"]], gap=1.0),
   dict(k="map", **MED, route=["Bologna", "Casablanca"], at="إلى كان البيرميسو فالتجديد", until="إلى هازين معاكم", box=BIGMAP),
   dict(k="big", text="10.000 €", sub="كاش · خاص تصرح", at="إلى هازين معاكم", until="إلى نازل بالطوموبيل"),
   dict(k="map", **MED, route=["Genova", "Tanger", "ship"], at="إلى نازل بالطوموبيل", until="وشوف الباسبور", box=BIGMAP),
   dict(k="icons", at="وشوف الباسبور", until="والبيرمي المغربي؟", box=ICO, cols=2, items=[
     ["e-passport", "الباسبور", "green"], ["id", "الكارطا الوطنية", "blue"]], gap=1.0),
   dict(k="people", at="والبيرمي المغربي؟", until="روخصتي هي خدمة", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="البيرمي المغربي؟", at=0.5), dict(who=1, text="عام واحد فإيطاليا", at=4.0, bg="gold")]),
   dict(k="hub", at="روخصتي هي خدمة", box=HUBB, center=["license", "E-ROKHSATI"],
        items=[["license", "التجديد", "green"], ["file-text", "النسخة", "blue"], ["credit-card", "الخلاص", "gold"], ["phone", "الوصل", "red"]], gap=1.2),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول:"),
   dict(k="people", at="السؤال الأول:", until="السؤال الثاني:", box=FULL, people=["hijab", "office"],
        say=[dict(who=0, text="الإيزي إمتى؟", at=0.5), dict(who=1, text="قبل آخر فبراير", at=6.0, bg="green")]),
   dict(k="people", at="السؤال الثاني:", until="السؤال الثالث:", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="كتزيد بوحدها؟", at=0.5), dict(who=1, text="إيه", at=4.0, bg="green")]),
   dict(k="people", at="السؤال الثالث:", until="السؤال الرابع:", box=FULL, people=["elder", "office"],
        say=[dict(who=0, text="البونس ديال الغاز؟", at=0.5), dict(who=1, text="دير الإيزي", at=4.0, bg="gold")]),
   dict(k="map", **MED, route=["Beni Mellal", "Milano"], at="السؤال الرابع:", until="السؤال الخامس:", box=BIGMAP),
   dict(k="people", at="السؤال الخامس:", until="السؤال السادس:", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="الآبي سوسيال؟", at=0.5), dict(who=1, text="سير للباترونا", at=5.0, bg="gold")]),
   dict(k="people", at="السؤال السادس:", until="السؤال السابع:", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="نقدر نسوق؟", at=0.5), dict(who=1, text="جددها دابا", at=4.0, bg="red")]),
   dict(k="map", view="maroc", pins=["Agadir"], at="السؤال السابع:", until="السؤال الثامن:", box=BIGMAP),
   dict(k="people", at="السؤال الثامن:", until="السؤال التاسع:", box=FULL, people=["woman", "clerk"],
        say=[dict(who=0, text="والكارطا؟", at=0.5), dict(who=1, text="قبل 16 دجنبر", at=3.0, bg="gold")]),
   dict(k="vs", at="السؤال التاسع:", until="السؤال العاشر:", box=WIDE,
        right=dict(title="الواتساب", value="100 €", sub="غلط", icon="x", color="red"),
        left=dict(title="الرسمي", value="3,2%", sub="32 € على 1.000", icon="check", color="green"), gap=3.0),
   dict(k="people", at="السؤال العاشر:", until="السؤال الحادي عشر:", box=FULL, people=["girl", "office"],
        say=[dict(who=0, text="غدا عيد!", at=0.5), dict(who=1, text="خلص اليوم", at=3.0, bg="gold")]),
   dict(k="people", at="السؤال الحادي عشر:", until="وإلى عندك سؤال آخر", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="نبدل الضو؟", at=0.5), dict(who=1, text="نهار واحد", at=4.0, bg="green")]),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص", at=0.2, until="الخبر الأول: الأسينيو"),
   dict(k="rows", at="الخبر الأول: الأسينيو", until="والمثال العملي", y=290, gap=105, size=46, rows=[
     ("الأسينيو أونيكو", "≈ 210 €", "الخبر الأول: الأسينيو"),
     ("الغاز نونبر", "1,2%", "الخبر الثاني: الغاز"),
     ("آخر أجل", "7/12", "الخبر الثالث: اليوم"),
     ("البانسيونات", "3,2%", "الخبر الرابع: الميزانية"),
     ("الأجندة", "16/12 · 31/12", "الخبر الخامس: الأجندة"),
   ]),
   dict(k="vs", at="والمثال العملي", until="ومن المغرب: قانون", box=WIDE,
        right=dict(title="التسامح", value="15", sub="يوم", icon="car", color="green"),
        left=dict(title="الخطية", value="866 €", sub="من", icon="alert-triangle", color="red"), gap=2.0),
   dict(k="map", **MED, pins=["Rabat"], at="ومن المغرب: قانون", until="وكل هاد الأرقام", box=BIGMAP),
   dict(k="hub", at="وكل هاد الأرقام", until="ودابا التواريخ", box=HUBB, center=["check", "النصائح"],
        items=[["file-text", "الإيزي", "green"], ["car", "الأسورانس", "gold"], ["alert-triangle", "البونس الكذاب", "red"], ["e-passport", "الوراق", "blue"]], gap=2.0),
   dict(k="steps", at="ودابا التواريخ", until="خمسطاش دجنبر: الأدي", box=WIDE, steps=[
     ["الديكري فلوسي", "7/12 · 20:00"], ["الروتاماسيوني", "7/12"], ["عيد", "8/12"]], gap=1.5, check_after=99),
   dict(k="steps", at="خمسطاش دجنبر: الأدي", until="إلى كان عندك سؤال", box=WIDE, steps=[
     ["الأدي", "15/12"], ["الكارطا · الإيمو", "16/12"], ["الأسينيو", "16-17/12"], ["الأدي", "23/12"], ["الماماوات · الإيزي", "31/12"]], gap=1.8, check_after=99),
   dict(k="cta", at="إلى كان عندك سؤال", until="وسيفي هاد الفيديو", text="كتب سؤالك", sub="فالكومونتير"),
   dict(k="people", at="وسيفي هاد الفيديو", until="ابوني فالقناة، وفعل", box=FULL, people=["worker", "hijab", "girl"],
        say=[dict(who=0, text="سيفيتو", at=1.0), dict(who=2, text="صيفطو لخالتي", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، وفعل", until="وفالنشرات الجاية", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="cards", at="وفالنشرات الجاية", until="هادا محتوى إخباري", box=WIDE, cols=3, cards=[
     ["file-text", "الميزانية", "voti"], ["users", "الأسينيو", "INPS 2027"], ["building-bank", "المغرب", "loi de finances"]], gap=2.0),
   dict(k="map", **MED, route=["Milano", "Casablanca"], at="هادا محتوى إخباري", box=BIGMAP),
 ]),
]

THUMB = dict(
  title=[("الأسينيو أونيكو 2027", (236, 196, 96)), "شحال غادي يزيد للولد؟", "والغاز وآخر أجل اليوم"],
  num="210 €", numsub="الماكسيموم للولد فالشهر · تقريبا",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
