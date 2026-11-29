import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-11-29-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-11-29-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-11-29-final")
BRAND = "مغاربة إيطاليا"
GREY = (175, 175, 182); GOLD = (236, 196, 96); RED = (230, 90, 90); WHITE = (245, 245, 242); GREEN = (0, 190, 95)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة"
S_TIPI = "L. 431/1998 artt. 1-5 (Brocardi) · Studio Cataldi · QuiFinanza · D.Lgs. 286/1998 art. 43"
S_REG = "Agenzia Entrate, Guida Gli affitti + Brochure RLI · InformazioneFiscale · deQuo · FiscoeTasse 2026 · calcoli nostri"
S_MA = "D.Lgs. 286/1998 art. 7 (Brocardi, LeggeInChiaro) · AdE Guida affitti · Edotto · Comune di Verona · D.M. 5/7/1975 · Assolombarda"
S_PASSI = "L. 392/1978 art. 11 (Brocardi) · deQuo · MEF tasso legale 1,6% 2026 · AdE · QuiFinanza · calcoli nostri"
S_CASI = "Money.it 18/6/2026 · QuiFinanza 5/5/2026 · InformazioneFiscale 16/4/2026 · AdE · Confedilizia · Brocardi"
S_ERR = "L. 392/1978 artt. 5 e 55 (Brocardi) · Studio Cataldi · deQuo · D.Lgs. 286/1998 artt. 43-44"
S_QA = "Fonti dei capitoli 02-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 170, 1360, 880)

MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Torino", "plane"], pins=["Casablanca", "Torino"], labels=False)
MED_BO = dict(view="med", hl=["ITA", "MAR"], route=["Fes", "Bologna", "plane"], pins=["Fes", "Bologna"], labels=False)
MED_MI = dict(view="med", hl=["ITA", "MAR"], route=["Tanger", "Milano", "plane"], pins=["Tanger", "Milano"], labels=False)
MAROC = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_VR = dict(view="north", pins=["Verona"], labels=False)
IT_RM = dict(view="italy", pins=["Roma"], labels=False)
IT_NA = dict(view="italy", pins=["Napoli"], labels=False)
IT_3 = dict(view="north", pins=["Torino", "Bologna", "Milano"], labels=False)

DOC_ROWS = ["DURATA", "CANONE", "DEPOSITO CAUZIONALE", "SPESE ACCESSORIE", "AGGIORNAMENTO ISTAT", "REGISTRAZIONE"]
def DOC(focus, tag, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="CONTRATTO DI LOCAZIONE", rows=DOC_ROWS,
                focus=focus, tag=tag, done=list(range(focus)), warn=[], doc_at=0.4)

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · شكون خاصو هاد الدليل", src=S_HOME, items=[
   dict(k="head", text="كيفاش تكري دار فإيطاليا", at=0.2, until="واش عمرك سولتي", sub="الكونطرا · التسجيل · الكوسيون"),
   dict(k="people", at="واش عمرك سولتي", until="هاد الأسئلة كاملين", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="واش الكونطرا مسجل؟", at=0.8, bg="gold"), dict(who=1, text="شحال الكوسيون؟", at=4.5, bg="green")]),
   DOC(0, "01", "وغادي نقراو مع بعض", "ونصيحة من دابا"),
   dict(k="people", at="ونصيحة من دابا", until="علاش هاد الموضوع مهم", box=FULL, people=["woman"],
        say=[dict(who=0, text="سيفي الفيديو", at=0.8, bg="green")]),
   dict(k="icons", at="هاد الورقة كتحتاجها", until="كونطرا ماشي مسجل", box=ICB, items=[
     ["home", "الريزيدينسا", "blue"], ["id", "البيرميسو", "gold"], ["users", "التجمع العائلي", "green"], ["receipt-tax", "الضرائب", "blue"]], gap=1.2, cols=4),
   dict(k="warn", text="كرا فالنوار = بيبان مسدودين", at="كونطرا ماشي مسجل", until="عندنا تلاتة ديال الحالات", y=600),
   dict(k="text", text="تلاتة ديال الحالات", at="عندنا تلاتة ديال الحالات", until="الحالة الأولى، يوسف", y=520, size=96, color=GOLD),
   dict(k="map", at="الحالة الأولى، يوسف", until="الحالة التانية، نادية", box=L_BOX, **N_TO),
   dict(k="people", at="الحالة الأولى، يوسف", until="الحالة التانية، نادية", box=R_BOX, people=["man"],
        say=[dict(who=0, text="يوسف · تورينو · 700 أورو", at=0.8, bg="gold")]),
   dict(k="map", at="الحالة التانية، نادية", until="والحالة التالتة، أمين", box=L_BOX, **N_BO),
   dict(k="people", at="الحالة التانية، نادية", until="والحالة التالتة، أمين", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="نادية · بولونيا · بيت", at=0.8, bg="gold")]),
   dict(k="map", at="والحالة التالتة، أمين", until="فهاد الدليل غادي نشوفو", box=L_BOX, **N_MI),
   dict(k="people", at="والحالة التالتة، أمين", until="فهاد الدليل غادي نشوفو", box=R_BOX, people=["student"],
        say=[dict(who=0, text="أمين · ميلانو · 25 عام", at=0.8, bg="gold")]),
   dict(k="steps", at="الأول: شكون خاصو", until="السادس: حالات خاصة", box=MID, steps=[
     ["شكون خاصو", "01"], ["أنواع الكونطرا", "02"], ["الوراق والتسجيل", "03"], ["المغرب والعائلة", "04"], ["الخطوات والثمن", "05"]], gap=2.6, check_after=999),
   dict(k="steps", at="السادس: حالات خاصة", until="وقبل ما نبداو", box=MID, steps=[
     ["حالات خاصة", "06"], ["الأخطاء والمشاكل", "07"], ["سؤال وجواب", "08"], ["اللائحة النهائية", "09"]], gap=2.4, check_after=999),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية", at="وقبل ما نبداو", until="وفالفصل الرابع", y=600),
   dict(k="map", at="وفالفصل الرابع", until="يلاه نبداو", box=BIGMAP, **MED_TO),
   dict(k="text", text="يلاه نبداو", at="يلاه نبداو", until=None, y=540, size=110, color=GOLD),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · أنواع الكونطرا والشروط", src=S_TIPI, items=[
   dict(k="chapter", num="02", title="أنواع الكونطرا", at=0.1, until="فإيطاليا، الكرا ديال الدار"),
   dict(k="big", text="431/1998", sub="القانون ديال الكرا للسكنى", at="فإيطاليا، الكرا ديال الدار", until="النوع الأول هو الكونطرا الحر"),
   dict(k="vs", at="النوع الأول هو الكونطرا الحر", until="مثال أمين فـميلانو", box=VSB,
        right=dict(title="الكونطرا الحر", value="4 + 4", sub="سنين", icon="key", color="gold"),
        left=dict(title="الثمن", value="حر", sub="كيتفاهمو عليه", icon="coin-euro", color="blue"), gap=4.0),
   dict(k="map", at="مثال أمين فـميلانو", until="النوع التاني هو الكونطرا", box=L_BOX, **N_MI),
   dict(k="steps", at="مثال أمين فـميلانو", until="النوع التاني هو الكونطرا", box=R_BOX, steps=[
     ["البداية", "01/2027"], ["المدة الأولى", "12/2030"], ["التجديد", "12/2034"]], gap=3.0, check_after=999),
   dict(k="vs", at="النوع التاني هو الكونطرا", until="النوع التالت هو الكونطرا", box=VSB,
        right=dict(title="الثمن المتفق عليه", value="3 + 2", sub="سنين", icon="scale", color="green"),
        left=dict(title="الثمن", value="محدد", sub="اتفاقات الكوموني", icon="file-text", color="blue"), gap=4.0),
   dict(k="calendar", at="النوع التالت هو الكونطرا", until="والنوع الرابع", box=MID, day="18", month="شهر", sub="الكونطرا المؤقت · ماكسيموم"),
   dict(k="people", at="والنوع الرابع", until="دابا، شنو خاصو يكون مكتوب", box=FULL, people=["student", "girl"],
        say=[dict(who=0, text="من 6 حتى 36 شهر", at=1.5, bg="gold")]),
   dict(k="icons", at="دابا، شنو خاصو يكون مكتوب", until="وخود هاد القاعدة", box=ICB, items=[
     ["users", "السميات", "blue"], ["map-pin", "العنوان", "gold"], ["calendar", "المدة", "green"], ["coin-euro", "الكرا", "gold"],
     ["wallet", "الكوسيون", "blue"], ["trending-up", "الزيادة", "red"]], gap=1.4, cols=3),
   dict(k="big", text="كتابة", sub="الكلام فالفم ما كيكفيش", at="وخود هاد القاعدة", until="وفاش كتقرا الكونطرا"),
   dict(k="people", at="وفاش كتقرا الكونطرا", until="الحاجة الأولى: الزيادة", box=FULL, people=["man", "office"],
        say=[dict(who=1, text="سيني هنا", at=1.0, bg="gold"), dict(who=0, text="نقرا قبل", at=3.0, bg="green")]),
   DOC(4, "01", "الحاجة الأولى: الزيادة", "الحاجة التانية: الخروج"),
   dict(k="calendar", at="الحاجة التانية: الخروج", until="ومول الدار؟", box=MID, day="6", month="شهور", sub="قبل ما تخرج · راكوماندي"),
   dict(k="vs", at="ومول الدار؟", until="وحاجة مهمة بزاف للمغاربة", box=VSB,
        right=dict(title="الكاري", value="سبب خطير", sub="6 شهور قبل", person="man", color="green"),
        left=dict(title="مول الدار", value="أسباب محددة", sub="6 شهور قبل", person="elder", color="gold"), gap=5.0),
   dict(k="people", at="وحاجة مهمة بزاف للمغاربة", until="وكاين طريق للمحكمة", box=FULL, people=["hijab", "elder"],
        say=[dict(who=1, text="ما نكريش للأجانب", at=1.0, bg="red"), dict(who=0, text="هادا تمييز ممنوع", at=5.0, bg="green")]),
   dict(k="icons", at="وكاين طريق للمحكمة", until="إذن، قبل ما تسيني", box=ICB, items=[
     ["scale", "المحكمة المدنية", "blue"], ["file-text", "حتافظ بالميساجات", "gold"]], gap=1.5),
   dict(k="steps", at="إذن، قبل ما تسيني", until="وإلى ما فهمتيش شي سطر", box=MID, steps=[
     ["النوع", "1"], ["المدة", "2"], ["الثمن", "3"], ["الكوسيون", "4"], ["الزيادة", "5"]], gap=1.0, check_after=0.5),
   dict(k="people", at="وإلى ما فهمتيش شي سطر", until=None, box=FULL, people=["woman"],
        say=[dict(who=0, text="سول قبل ما تسيني", at=0.5, bg="gold")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق والتسجيل ديال الكونطرا", src=S_REG, items=[
   dict(k="chapter", num="03", title="الوراق والتسجيل", at=0.1, until="نبداو بالوراق"),
   dict(k="icons", at="نبداو بالوراق", until="ودابا الحاجة الأهم", box=ICB, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "البيرميسو", "gold"], ["license", "الكود فيسكال", "green"], ["briefcase", "وراق الخدمة", "blue"]], gap=3.5, cols=4),
   dict(k="big", text="30 يوم", sub="باش يتسجل الكونطرا", at="ودابا الحاجة الأهم", until="شكون المسؤول؟"),
   dict(k="vs", at="شكون المسؤول؟", until="علاش التسجيل مهم", box=VSB,
        right=dict(title="مول الدار", value="مسؤول", sub="فالعادة هو اللي كيسجل", person="elder", color="gold"),
        left=dict(title="الكاري", value="مسؤول", sub="يقدر يسجل حتى هو", person="man", color="green"), gap=2.0),
   dict(k="warn", text="كونطرا ما مسجلش = باطل", at="علاش التسجيل مهم", until="دابا شحال كيكلف", y=600),
   dict(k="text", text="جوج طرق", at="دابا شحال كيكلف", until="الطريقة الأولى، العادية", y=520, size=100, color=GOLD),
   dict(k="stats", stats=[("2%", "من الكرا ديال العام", None), ("67 €", "الحد الأدنى · العام الأول", "سبعة وستين أورو")], at="الطريقة الأولى، العادية", until="والقانون كيقول بلي"),
   dict(k="vs", at="والقانون كيقول بلي", until="وزايد عليها التنبر", box=VSB,
        right=dict(title="مول الدار", value="50%", sub="النص", icon="home", color="gold"),
        left=dict(title="الكاري", value="50%", sub="النص", icon="key", color="blue"), gap=2.5),
   dict(k="big", text="16 €", sub="التنبر · كل ربعة ديال الصفحات", at="وزايد عليها التنبر", until="والسنين الجايين؟"),
   dict(k="calendar", at="والسنين الجايين؟", until="الطريقة التانية", box=MID, day="2%", month="كل عام", sub="ولا مرة وحدة للمدة كاملة"),
   dict(k="vs", at="الطريقة التانية", until="ولكن رد البال", box=VSB,
        right=dict(title="الضريبة الثابتة", value="0 €", sub="بلا ضريبة التسجيل وبلا تنبر", icon="receipt-tax", color="green"),
        left=dict(title="العادية", value="2%", sub="زايد التنبر", icon="receipt", color="grey"), gap=3.0),
   dict(k="warn", text="مع الضريبة الثابتة: ما كاينش الزيادة", at="ولكن رد البال", until="نحسبو المثال ديال يوسف", y=600),
   dict(k="map", at="نحسبو المثال ديال يوسف", until="الكرا سبعمية أورو", box=BIGMAP, **N_TO),
   dict(k="rows", at="الكرا سبعمية أورو", until="ونادية فـبولونيا", y=250, gap=120, size=46, rows=[
     ("الكرا فالشهر", "700 €", "الكرا سبعمية أورو"),
     ("الكرا فالعام", "8.400 €", "تمنية آلاف وربعمية"),
     ("الضريبة · العام الأول", "168 €", "مية وتمنية وستين"),
     ("النص ديال يوسف", "84 €", "النص ديال يوسف", GOLD),
   ]),
   dict(k="map", at="ونادية فـبولونيا", until="جوج فالمية كتعطي ستين", box=L_BOX, **N_BO),
   dict(k="people", at="ونادية فـبولونيا", until="جوج فالمية كتعطي ستين", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="البيت · 250 أورو", at=1.0, bg="gold")]),
   dict(k="bars", at="جوج فالمية كتعطي ستين", until="وإلى اختار مول الدار الضريبة", box=BARB, bars=[
     ["الحساب · 2%", 60, "60 €", "grey"], ["الحد الأدنى", 67, "67 €", "gold"], ["النص ديال نادية", 33.5, "33,50 €", "green"]], gap=1.8),
   dict(k="big", text="0 €", sub="مع الضريبة الثابتة", at="وإلى اختار مول الدار الضريبة", until="طلب دايما نسخة"),
   dict(k="icons", at="طلب دايما نسخة", until=None, box=ICB, items=[
     ["receipt", "الإيصال · الرقم والتاريخ", "gold"], ["home", "الكوموني", "blue"], ["fingerprint", "الكويستورا", "green"], ["file-text", "الكاف", "blue"]], gap=1.3, cols=4),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · المغرب والعائلة: التصريح والإيدونييتا", src=S_MA, items=[
   dict(k="chapter", num="04", title="المغرب والعائلة", at=0.1, until="بزاف ديال المغاربة كيكريو"),
   dict(k="map", at="بزاف ديال المغاربة كيكريو", until="نبداو بحاجة كتخص", box=BIGMAP, **MED_TO),
   dict(k="people", at="نبداو بحاجة كتخص", until="القانون ديال الهجرة", box=FULL, people=["elder", "man"],
        say=[dict(who=0, text="عندي واجب أنا؟", at=1.0, bg="gold")]),
   dict(k="big", text="48 ساعة", sub="التصريح للكويستورا · المادة 7", at="القانون ديال الهجرة", until="وكاين اللي كيقول"),
   dict(k="vs", at="وكاين اللي كيقول", until="مثال: يوسف سينا", box=VSB,
        right=dict(title="التسجيل", value="الضرائب", sub="فـ30 يوم", icon="receipt-tax", color="blue"),
        left=dict(title="المادة 7", value="البوليس", sub="فـ48 ساعة", icon="fingerprint", color="gold"), gap=4.0),
   dict(k="steps", at="مثال: يوسف سينا", until="ونفس القاعدة كتطبق", box=MID, steps=[
     ["التوقيع", "3/12"], ["السوارت", "5/12"], ["التصريح قبل", "7/12"]], gap=2.5, check_after=999),
   dict(k="people", at="ونفس القاعدة كتطبق", until="دابا، التجمع العائلي", box=FULL, people=["man", "elder"],
        say=[dict(who=1, text="جيت من المغرب", at=0.8, bg="green"), dict(who=0, text="نصرح فـ48 ساعة", at=3.5, bg="gold")]),
   dict(k="map", at="دابا، التجمع العائلي", until="هادي شهادة كيعطيها", box=BIGMAP, **MED_TO),
   dict(k="icons", at="هادي شهادة كيعطيها", until="القاعدة اللي كتخدم بيها", box=ICB, items=[
     ["home", "المساحة", "gold"], ["users", "عدد الناس", "blue"], ["droplet", "الشروط الصحية", "green"]], gap=1.8),
   dict(k="bars", at="القاعدة اللي كتخدم بيها", until="مثال يوسف: الدار", box=BARB, bars=[
     ["لكل واحد · الربعة الأولين", 14, "14 م²", "gold"], ["لكل واحد زايد", 10, "10 م²", "blue"],
     ["بيت لواحد", 9, "9 م²", "green"], ["بيت لجوج", 14, "14 م²", "green"]], gap=1.8),
   dict(k="map", at="مثال يوسف: الدار", until="شنو كيطلبو باش يعطيوك", box=L_BOX, **N_TO),
   dict(k="vs", at="مثال يوسف: الدار", until="شنو كيطلبو باش يعطيوك", box=R_BOX,
        right=dict(title="الدار", value="60 م²", sub="ديال يوسف", icon="home", color="green"),
        left=dict(title="جوج ناس", value="28 م²", sub="الحد الأدنى", icon="users", color="gold"), gap=3.0),
   dict(k="icons", at="شنو كيطلبو باش يعطيوك", until="والثمن كيتبدل", box=ICB, items=[
     ["file-text", "الطلب", "blue"], ["id", "البيرميسو والباسبور", "gold"], ["receipt", "الكونطرا مسجل", "green"],
     ["map-pin", "البلان", "blue"], ["tool", "شهادة التقني", "gold"]], gap=1.4, cols=3),
   dict(k="map", at="والثمن كيتبدل", until="والريزيدينسا: ملي", box=BIGMAP, **N_VR),
   dict(k="calendar", at="والريزيدينسا: ملي", until="الكوموني كيسجل التصريح", box=MID, day="20", month="يوم", sub="الريزيدينسا فالكوموني ولا أونلاين"),
   dict(k="steps", at="الكوموني كيسجل التصريح", until="والمواطن من خارج", box=MID, steps=[
     ["التصريح", "1"], ["التسجيل", "2"], ["التأكد", "45"]], gap=2.5, check_after=999),
   dict(k="icons", at="وهاد الريزيدينسا هي اللي", until="والوراق من المغرب؟", box=ICB, items=[
     ["license", "العام ديال البيرمي", "gold"], ["certificate", "السنين ديال الجنسية", "blue"]], gap=2.5),
   dict(k="map", at="والوراق من المغرب؟", until="ولكن للتجمع العائلي", box=BIGMAP, **MAROC),
   dict(k="icons", at="ولكن للتجمع العائلي", until="وحاجة أخيرة", box=ICB, items=[
     ["file-certificate", "عقد الزواج", "gold"], ["file-text", "رسوم الولادة", "blue"], ["certificate", "الترجمة والأبوستي", "green"]], gap=1.8),
   dict(k="people", at="وحاجة أخيرة", until=None, box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="عندي دار فالمغرب", at=1.0, bg="gold"), dict(who=1, text="صرحها فالإيزي", at=4.5, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات بالترتيب، الوقت والثمن", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والثمن", at=0.1, until="الخطوة الأولى: التقلاب"),
   dict(k="steps", at="الخطوة الأولى: التقلاب", until="وهنا أول تحذير", box=MID, steps=[
     ["التقلاب", "1"]], gap=1.0, check_after=999),
   dict(k="people", at="وهنا أول تحذير", until="الخطوة التانية: الزيارة", box=FULL, people=["office", "woman"],
        say=[dict(who=0, text="صيفط العربون دابا", at=2.5, bg="red"), dict(who=1, text="لا، نشوف الدار", at=7.0, bg="green")]),
   dict(k="icons", at="الخطوة التانية: الزيارة", until="الخطوة التالتة: قراية", box=ICB, items=[
     ["droplet", "الما", "blue"], ["bolt", "الضو", "gold"], ["flame", "الشوفاج", "red"], ["home", "الرطوبة", "green"]], gap=1.0, cols=4),
   DOC(0, "06", "وباش تعرف فين تشوف", "السطر الأول، المدة"),
   DOC(0, "06", "السطر الأول، المدة", "السطر التاني، الكرا"),
   DOC(1, "05", "السطر التاني، الكرا", "السطر التالت، الكوسيون"),
   DOC(2, "04", "السطر التالت، الكوسيون", "السطر الرابع، المصاريف"),
   DOC(3, "03", "السطر الرابع، المصاريف", "السطر الخامس، الزيادة"),
   DOC(4, "02", "السطر الخامس، الزيادة", "والسطر السادس، التسجيل"),
   DOC(5, "01", "والسطر السادس، التسجيل", "الخطوة الرابعة: التوقيع"),
   dict(k="big", text="3 شهور", sub="ماكسيموم ديال الكوسيون", at="الخطوة الرابعة: التوقيع", until="ومول الدار خاصو يعطيك"),
   dict(k="big", text="1,6%", sub="الفوائد القانونية 2026", at="ومول الدار خاصو يعطيك", until="مثال يوسف: الكرا سبعمية"),
   dict(k="rows", at="مثال يوسف: الكرا سبعمية", until="ونصيحة: خلص الكوسيون", y=260, gap=130, size=48, rows=[
     ("الكرا فالشهر", "700 €", "مثال يوسف: الكرا سبعمية"),
     ("الكوسيون · ماكسيموم", "2.100 €", "ألفين ومية أورو", GOLD),
     ("الفوائد فالعام · تقريبا", "33,60 €", "والفوائد ديال العام"),
   ]),
   dict(k="icons", at="ونصيحة: خلص الكوسيون", until="الخطوة الخامسة: التسجيل", box=ICB, items=[
     ["building-bank", "البونيفيكو", "green"], ["receipt", "إيصال مكتوب", "gold"], ["cash", "كاش بلا أثر", "red"]], gap=1.5),
   dict(k="calendar", at="الخطوة الخامسة: التسجيل", until="الخطوة السادسة: السوارت", box=MID, day=2, month=1, sub="آخر أجل · تسجيل يوسف"),
   dict(k="icons", at="الخطوة السادسة: السوارت", until="الخطوة السابعة: الريزيدينسا", box=ICB, items=[
     ["key", "السوارت", "gold"], ["camera", "صور كلشي", "blue"], ["file-text", "ورقة الحالة", "green"]], gap=2.0),
   dict(k="map", at="الخطوة السابعة: الريزيدينسا", until="الخطوة التامنة: الفاتورات", box=BIGMAP, **N_TO),
   dict(k="icons", at="الخطوة التامنة: الفاتورات", until="دابا نجمعو الثمن", box=ICB, items=[
     ["bolt", "الضو", "gold"], ["flame", "الغاز", "red"], ["droplet", "الما", "blue"]], gap=1.2),
   dict(k="rows", at="دابا نجمعو الثمن", until="والوقت؟ من الزيارة", y=230, gap=120, size=44, rows=[
     ("الكوسيون · كترجع", "2.100 €", "الكوسيون، ماكسيموم"),
     ("النص ديال التسجيل", "84 €", "النص ديال ضريبة التسجيل"),
     ("التنبر", "16 € / 4", "والتنبر، على حساب"),
     ("الوكالة · مكتوبة قبل", "?", "وإلى دخل بوكالة", RED),
   ]),
   dict(k="steps", at="والوقت؟ من الزيارة", until=None, box=MID, steps=[
     ["الزيارة → السوارت", "1-2"], ["التسجيل · يوم", "30"], ["الريزيدينسا · يوم", "20"]], gap=2.5, check_after=999),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة ورجوع الضرائب", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="الحالة الأولى: البيت فدار"),
   dict(k="map", at="الحالة الأولى: البيت فدار", until="هنا كاين جوج ديال الطرق", box=L_BOX, **N_BO),
   dict(k="people", at="الحالة الأولى: البيت فدار", until="هنا كاين جوج ديال الطرق", box=R_BOX, people=["hijab", "girl"],
        say=[dict(who=0, text="بيت فدار مشتركة", at=1.0, bg="gold")]),
   dict(k="vs", at="هنا كاين جوج ديال الطرق", until="الحالة التانية: الرجوع", box=VSB,
        right=dict(title="كونطرا باسمها", value="مزيان", sub="مسجل", icon="file-certificate", color="green"),
        left=dict(title="بلا كونطرا باسمها", value="مشكل", sub="بلا ضرائب ولا وراق", icon="x", color="red"), gap=5.0),
   dict(k="big", text="730", sub="الرجوع ديال الفلوس على الكرا", at="الحالة التانية: الرجوع", until="إلى كان الدخل ديالك حتى"),
   dict(k="rows", at="إلى كان الدخل ديالك حتى", until="مثال نادية: الدخل", y=230, gap=120, size=44, rows=[
     ("الدخل حتى 15.493,71 €", "300 €", "إلى كان الدخل ديالك حتى", GOLD),
     ("حتى 30.987,41 €", "150 €", "وإلى كان بين هادا"),
     ("الثمن المتفق عليه", "495,80 €", "وإلى كان الكونطرا بالثمن المتفق"),
     ("الثمن المتفق عليه · الدخل التاني", "247,90 €", "ولا ميتين وسبعة وربعين"),
   ]),
   dict(k="vs", at="مثال نادية: الدخل", until="والشباب؟", box=VSB,
        right=dict(title="كونطرا حر", value="300 €", sub="نادية · 14.000 أورو", person="hijab", color="gold"),
        left=dict(title="ثمن متفق عليه", value="495,80 €", sub="الفرق تقريبا 200 أورو", person="hijab", color="green"), gap=4.5),
   dict(k="people", at="والشباب؟", until="مثال أمين فـميلانو", box=FULL, people=["student", "girl"],
        say=[dict(who=0, text="عندي 25 عام", at=1.0, bg="gold"), dict(who=1, text="20 فالمية من الكرا", at=5.0, bg="green")]),
   dict(k="map", at="مثال أمين فـميلانو", until="وإلى كنتي خدام وبدلتي", box=L_BOX, **N_MI),
   dict(k="rows", at="مثال أمين فـميلانو", until="وإلى كنتي خدام وبدلتي", y=260, gap=120, size=44, rows=[
     ("الكرا فالعام", "6.000 €", "يعني ستة آلاف"),
     ("الحد الأدنى · الماكسيموم", "991,60 - 2.000 €", "عشرين فالمية كتعطي"),
     ("أمين كيرجع", "1.200 €", "ألف ومية أورو", GOLD),
   ]),
   dict(k="people", at="وإلى كنتي خدام وبدلتي", until="الحالة التالتة: المصاريف", box=FULL, people=["worker", "clerk"],
        say=[dict(who=1, text="سول الكاف", at=1.5, bg="green")]),
   dict(k="icons", at="الحالة التالتة: المصاريف", until="وعندك شهرين", box=ICB, items=[
     ["trash", "التنظيف", "blue"], ["bolt", "ضو الدروج", "gold"], ["building-store", "الأسانسور", "green"]], gap=1.2),
   dict(k="calendar", at="وعندك شهرين", until="الحالة الرابعة: الزيادة", box=MID, day="2", month="شهور", sub="باش تخلص المصاريف"),
   dict(k="vs", at="الحالة الرابعة: الزيادة", until="الحالة الخامسة: الكرا فالنوار", box=VSB,
        right=dict(title="مكتوبة فالكونطرا", value="ممكنة", sub="على حساب الغلا", icon="trending-up", color="gold"),
        left=dict(title="الضريبة الثابتة", value="لا", sub="بلا زيادة", icon="x", color="green"), gap=4.0),
   dict(k="people", at="الحالة الخامسة: الكرا فالنوار", until="هاد الكونطرا القانون", box=FULL, people=["elder", "man"],
        say=[dict(who=0, text="بلا كونطرا ونقصو", at=1.5, bg="red")]),
   dict(k="steps", at="هاد الكونطرا القانون", until="والحالة السادسة", box=MID, steps=[
     ["باطل", "1"], ["الكاري يقدر يسجل", "2"], ["ذعيرة على التأخير", "3"]], gap=2.5, check_after=999),
   dict(k="map", at="والحالة السادسة", until="حط تحويل أوتوماتيكي", box=BIGMAP, **MED_BO),
   dict(k="icons", at="حط تحويل أوتوماتيكي", until=None, box=ICB, items=[
     ["building-bank", "تحويل أوتوماتيكي", "green"], ["calendar", "فالوقت", "gold"]], gap=1.0),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير إلى وقع مشكل", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء والمشاكل", at=0.1, until="الخطأ الأول: تخلص العربون"),
   dict(k="people", at="الخطأ الأول: تخلص العربون", until="الخطأ التاني: تسيني", box=FULL, people=["office", "woman"],
        say=[dict(who=0, text="صيفط الفلوس قبل", at=0.8, bg="red")]),
   dict(k="steps", at="الخطأ التاني: تسيني", until="الخطأ الخامس: ما تصورش", box=MID, bad=True, steps=[
     ["كونطرا ما فهمتيهش", "2"], ["كونطرا ما مسجلش", "3"], ["كوسيون أكثر من 3", "4"]], gap=4.0, check_after=999),
   dict(k="steps", at="الخطأ الخامس: ما تصورش", until="الخطأ السابع: تتعطل", box=MID, bad=True, steps=[
     ["بلا تصاور", "5"], ["كاش بلا إيصال", "6"]], gap=2.0, check_after=999),
   dict(k="big", text="20 يوم", sub="من بعد الأجل · خطر الفسخ", at="الخطأ السابع: تتعطل", until="يعني الكرا ديال واحد"),
   dict(k="calendar", at="يعني الكرا ديال واحد", until="الخطأ التامن: تخرج", box=MID, day=21, month=2, sub="الكرا ديال 1 فبراير"),
   dict(k="steps", at="الخطأ التامن: تخرج", until="والخطأ العاشر", box=MID, bad=True, steps=[
     ["خروج بلا إعلام", "8"], ["نسيتي الريزيدينسا", "9"]], gap=3.0, check_after=999),
   dict(k="people", at="والخطأ العاشر", until="دابا، شنو دير إلى وقع", box=FULL, people=["worker", "man"],
        say=[dict(who=0, text="عطيني ونجيب ليك الورقة", at=1.0, bg="red"), dict(who=1, text="لا، ماشي قانوني", at=5.0, bg="green")]),
   dict(k="text", text="شنو دير إلى وقع مشكل؟", at="دابا، شنو دير إلى وقع", until="المشكل الأول: ما قدرتيش", y=520, size=90, color=GOLD),
   dict(k="people", at="المشكل الأول: ما قدرتيش", until="وإلى وصل الملف للمحكمة", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="نخلص شوية بشوية؟", at=2.0, bg="gold")]),
   dict(k="stats", stats=[("90 يوم", "مهلة من القاضي", None), ("3 مرات", "فـ4 سنين ماكسيموم", "تلاتة ديال المرات")], at="وإلى وصل الملف للمحكمة", until="وفبعض الحالات الصعيبة"),
   dict(k="icons", at="وفبعض الحالات الصعيبة", until="ومثال: يوسف خصر", box=ICB, items=[
     ["briefcase", "فقدان الخدمة", "gold"], ["stethoscope", "المرض", "blue"]], gap=1.5),
   dict(k="steps", at="ومثال: يوسف خصر", until="المشكل التاني: مول الدار", box=MID, steps=[
     ["يكتب لمول الدار", "1"], ["يقترح خطة", "2"], ["اتفاق مسيني", "3"]], gap=3.0, check_after=999),
   dict(k="vs", at="المشكل التاني: مول الدار", until="المشكل التالت", box=VSB,
        right=dict(title="مول الدار", value="ما يحبسش", sub="بوحدو", person="elder", color="red"),
        left=dict(title="الحل", value="اتفاق", sub="ولا القاضي", icon="scale", color="green"), gap=4.0),
   dict(k="people", at="المشكل التالت", until="المشكل الرابع: مشكل فالدار", box=FULL, people=["man", "elder"],
        say=[dict(who=1, text="غادي نزيد الكرا", at=1.0, bg="red"), dict(who=0, text="فين مكتوب؟", at=4.0, bg="green")]),
   dict(k="icons", at="المشكل الرابع: مشكل فالدار", until="المشكل الخامس: شي حد", box=ICB, items=[
     ["mail", "راكوماندي ولا إيميل", "blue"], ["camera", "صور المشكل", "gold"], ["alert-triangle", "ما توقفش الكرا", "red"]], gap=2.5),
   dict(k="warn", text="التمييز ممنوع · المحكمة المدنية", at="المشكل الخامس: شي حد", until="وفين تسول؟", y=600),
   dict(k="map", at="وفين تسول؟", until=None, box=L_BOX, **IT_3),
   dict(k="icons", at="وفين تسول؟", until=None, box=R_BOX, items=[
     ["users", "نقابة الكراية", "gold"], ["file-text", "الكاف", "blue"], ["scale", "محامي", "green"]], gap=1.2),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من خديجة"),
   dict(k="map", at="السؤال الأول، من خديجة", until="الجواب: لا. الكونطرا", box=L_BOX, **N_BS),
   dict(k="people", at="السؤال الأول، من خديجة", until="الجواب: لا. الكونطرا", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="ما نسجلوش؟", at=1.5, bg="gold")]),
   dict(k="vs", at="الجواب: لا. الكونطرا", until="السؤال التاني، من رشيد", box=VSB,
        right=dict(title="بلا تسجيل", value="باطل", sub="الوراق كيتعقدو", icon="x", color="red"),
        left=dict(title="مع التسجيل", value="نص الضريبة", sub="ولا 0 €", icon="receipt", color="green"), gap=4.0),
   dict(k="people", at="السؤال التاني، من رشيد", until="الجواب: تلاتة ديال الشهور", box=FULL, people=["man"],
        say=[dict(who=0, text="شحال ماكسيموم الكوسيون؟", at=1.0, bg="gold")]),
   dict(k="big", text="3 شهور", sub="+ الفوائد كل عام", at="الجواب: تلاتة ديال الشهور", until="السؤال التالت، من سلمى"),
   dict(k="map", at="السؤال التالت، من سلمى", until="الجواب: هادي نصبة", box=L_BOX, **IT_RM),
   dict(k="people", at="السؤال التالت، من سلمى", until="الجواب: هادي نصبة", box=R_BOX, people=["girl"],
        say=[dict(who=0, text="مولها فالخارج", at=2.0, bg="gold")]),
   dict(k="warn", text="نصبة · ما تصيفط والو", at="الجواب: هادي نصبة", until="السؤال الرابع، من كريم", y=600),
   dict(k="map", at="السؤال الرابع، من كريم", until="الجواب: إيه، إلى كان", box=L_BOX, **IT_NA),
   dict(k="people", at="السؤال الرابع، من كريم", until="الجواب: إيه، إلى كان", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="خدمة فميلانو", at=2.0, bg="gold")]),
   dict(k="steps", at="الجواب: إيه، إلى كان", until="السؤال الخامس، من فاطمة", box=MID, steps=[
     ["الرسالة", "15/01"], ["الخروج", "15/07"]], gap=4.0, check_after=999),
   dict(k="people", at="السؤال الخامس، من فاطمة", until="الجواب: شوفي الكونطرا", box=FULL, people=["woman"],
        say=[dict(who=0, text="زاد الكرا بزاف", at=1.5, bg="gold")]),
   DOC(4, "01", "الجواب: شوفي الكونطرا", "السؤال السادس، من سعيد"),
   dict(k="map", at="السؤال السادس، من سعيد", until="الجواب: على حساب القاعدة", box=BIGMAP, **MED_TO),
   dict(k="vs", at="الجواب: على حساب القاعدة", until="السؤال السابع، من هشام", box=VSB,
        right=dict(title="الدار ديال سعيد", value="45 م²", sub="غالبا كافية", icon="home", color="green"),
        left=dict(title="جوج ناس", value="28 م²", sub="الكوموني كيقرر", icon="users", color="gold"), gap=3.0),
   dict(k="people", at="السؤال السابع، من هشام", until="الجواب: لا، خاص", box=FULL, people=["man"],
        say=[dict(who=0, text="بلا كونطرا مسجل؟", at=1.5, bg="gold")]),
   dict(k="big", text="لا", sub="خاص الكونطرا مسجل", at="الجواب: لا، خاص", until="السؤال التامن، من نعيمة"),
   dict(k="people", at="السؤال التامن، من نعيمة", until="الجواب: ما يقدرش يحبسها", box=FULL, people=["hijab"],
        say=[dict(who=0, text="حبس الكوسيون كاملة", at=1.5, bg="red")]),
   dict(k="icons", at="الجواب: ما يقدرش يحبسها", until="السؤال التاسع، من عبد الله", box=ICB, items=[
     ["mail", "طلب مكتوب", "blue"], ["camera", "التصاور", "gold"], ["users", "النقابة ولا محامي", "green"]], gap=2.0),
   dict(k="people", at="السؤال التاسع، من عبد الله", until="الجواب: إيه، فـتمنية", box=FULL, people=["man", "elder"],
        say=[dict(who=1, text="جاي شهر فالعطلة", at=2.0, bg="gold")]),
   dict(k="big", text="48 ساعة", sub="حتى إلى كان من العائلة", at="الجواب: إيه، فـتمنية", until="السؤال العاشر، من ياسين"),
   dict(k="people", at="السؤال العاشر، من ياسين", until="الجواب: إيه. القانون", box=FULL, people=["student"],
        say=[dict(who=0, text="نسجلو أنا؟", at=1.5, bg="gold")]),
   dict(k="vs", at="الجواب: إيه. القانون", until="السؤال الحداش، من مريم", box=VSB,
        right=dict(title="مول الدار", value="مسؤول", sub="", person="elder", color="gold"),
        left=dict(title="الكاري", value="مسؤول", sub="يقدر يسجل", person="student", color="green"), gap=2.0),
   dict(k="people", at="السؤال الحداش، من مريم", until="الجواب: لا، إلى ما كانتش", box=FULL, people=["girl"],
        say=[dict(who=0, text="خلصنا العام اللي فات", at=1.5, bg="gold")]),
   dict(k="calendar", at="الجواب: لا، إلى ما كانتش", until="وإلى عندك سؤال آخر", box=MID, day="2%", month="كل عام", sub="ولا مرة وحدة للمدة كاملة"),
   dict(k="people", at="وإلى عندك سؤال آخر", until=None, box=FULL, people=["woman", "man"],
        say=[dict(who=0, text="كتب فالكومونتير", at=0.8, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="قبل ما تسيني أي كونطرا"),
   dict(k="people", at="قبل ما تسيني أي كونطرا", until="واحد: شفتي الدار", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="اللائحة ديالي", at=1.0, bg="gold")]),
   dict(k="rows", at="واحد: شفتي الدار", until="ستة: مول الدار صرح", y=210, gap=110, size=42, rows=[
     ("شفتي الدار ومولها", "1", "واحد: شفتي الدار"),
     ("الكونطرا مكتوب والنوع واضح", "2", "جوج: الكونطرا مكتوب"),
     ("الثمن والمدة والزيادة", "3", "تلاتة: الثمن"),
     ("الكوسيون ماكسيموم 3 شهور", "4", "ربعة: الكوسيون"),
     ("التسجيل فـ30 يوم", "5", "خمسة: الكونطرا تسجل"),
   ]),
   dict(k="rows", at="ستة: مول الدار صرح", until="ونعاودو التواريخ ديال يوسف", y=210, gap=110, size=42, rows=[
     ("التصريح فـ48 ساعة", "6", "ستة: مول الدار صرح"),
     ("التصاور نهار الدخول", "7", "سبعة: صورتي الدار"),
     ("الريزيدينسا فـ20 يوم", "8", "تمنية: درتي الريزيدينسا"),
     ("الخلاص بأثر وفالوقت", "9", "تسعة: كتخلص الكرا"),
     ("الرجوع فالسبعمية وتلاتين", "10", "وعشرة: إلى كان عندك"),
   ]),
   dict(k="steps", at="ونعاودو التواريخ ديال يوسف", until="ونعاودو الأرقام المهمة", box=MID, steps=[
     ["التوقيع", "3/12"], ["السوارت", "5/12"], ["البوليس قبل", "7/12"], ["التسجيل قبل", "2/1"]], gap=1.6, check_after=999),
   dict(k="rows", at="ونعاودو الأرقام المهمة", until="يوسف فـتورينو، سجل", y=200, gap=110, size=42, rows=[
     ("ضريبة التسجيل · الحد الأدنى", "2% · 67 €", "التسجيل فـتلاتين يوم، والضريبة"),
     ("الكوسيون · ماكسيموم", "3", "الكوسيون ماكسيموم"),
     ("الإعلام قبل الخروج · شهور", "6", "الخروج بسبب خطير"),
     ("التأخير فالكرا · يوم", "20", "التأخير فالكرا"),
     ("الرجوع فالضرائب", "300 / 150 €", "الرجوع فالضرائب", GOLD),
   ]),
   dict(k="map", at="يوسف فـتورينو، سجل", until="نادية فـبولونيا، طلبت", box=BIGMAP, **MED_TO),
   dict(k="map", at="نادية فـبولونيا، طلبت", until="وأمين فـميلانو، فهم", box=L_BOX, **N_BO),
   dict(k="people", at="نادية فـبولونيا، طلبت", until="وأمين فـميلانو، فهم", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="300 أورو", at=1.5, bg="green")]),
   dict(k="map", at="وأمين فـميلانو، فهم", until="والقاعدة وحدة", box=L_BOX, **N_MI),
   dict(k="people", at="وأمين فـميلانو، فهم", until="والقاعدة وحدة", box=R_BOX, people=["student"],
        say=[dict(who=0, text="1.200 أورو", at=1.5, bg="green")]),
   dict(k="big", text="كونطرا مسجل", sub="كيحميك وكيحمي العائلة", at="والقاعدة وحدة", until="وتلاتة ديال النصائح"),
   dict(k="icons", at="وتلاتة ديال النصائح", until="ونتا، واش الكونطرا", box=ICB, items=[
     ["clipboard-check", "ملف فالدار", "gold"], ["file-text", "نسخة من كل ورقة", "blue"], ["phone", "سول قبل", "green"]], gap=4.0),
   dict(k="people", at="ونتا، واش الكونطرا", until="سيفي هاد الفيديو", box=FULL, people=["man", "woman"],
        say=[dict(who=0, text="مسجل", at=1.0, bg="green"), dict(who=1, text="ما عرفتش", at=2.5, bg="gold")]),
   dict(k="people", at="سيفي هاد الفيديو", until="وابوني فالقناة", box=FULL, people=["girl", "hijab"],
        say=[dict(who=0, text="صيفطو لصاحبك", at=1.0, bg="gold")]),
   dict(k="cta", at="وابوني فالقناة", text="ابوني فالقناة", sub="كل نهار دليل مفيد للمغاربة فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("كاري دار فإيطاليا؟", (236, 196, 96)), "الكونطرا والتسجيل والكوسيون", "300 أورو كترجع ليك فالضرائب"],
  num="300 €", numsub="على الكرا · الدخل حتى 15.493 أورو",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
