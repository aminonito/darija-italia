import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-01-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-01-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-01-final")
BRAND = "مغاربة إيطاليا"
GREY = (175, 175, 182); GOLD = (236, 196, 96); RED = (230, 90, 90); WHITE = (245, 245, 242); GREEN = (0, 190, 95)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة"
S_REQ = "L. 91/1992 art. 9.1 · DL 113/2018 · Prefettura di Pistoia · MAECI FAQ CIVES v.4 (9/2025) · Prefettura di Avellino · Corte cost. 25/2025"
S_ENTI = "MAECI FAQ CIVES v.4 (9/2025) · Prefettura di Avellino 2024 · InfoImmigrazione 12/3/2026 · OrizzonteScuola · Città metropolitana di Bologna"
S_MA = "IIC Rabat (certificazioni) · italiana.esteri.it · MAECI FAQ CIVES · Prefettura: istruzioni cittadinanza · HCCH (Apostille Marocco 14/8/2016)"
S_PASSI = "UniPa calendario CILS 2026-2027 · language-teacher.it · CLA Padova · IIC New York · IIC Stoccarda · The Local · Min. Interno · calcoli nostri"
S_CASI = "L. 91/1992 artt. 4, 5, 9, 9.1 · Camera dei deputati A.C. 2124-A · IlPoliticoWeb 28/11/2026 · reimmigrazione.com 1/12/2026 · MAECI FAQ · calcoli nostri"
S_ERR = "DPR 445/2000 artt. 75-76 · Prefettura UTG modulo requisito linguistico · Prefettura di Avellino (L. 241/1990 art. 10-bis) · MAECI FAQ"
S_QA = "Fonti dei capitoli 02-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Torino", "plane"], pins=["Casablanca", "Torino"], labels=False)
MED_RA = dict(view="med", hl=["ITA", "MAR"], route=["Bergamo", "Rabat", "plane"], pins=["Rabat", "Bergamo"], labels=False)
MED_ONLY = dict(view="med", hl=["ITA", "MAR"], pins=["Rabat"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
IT_5 = dict(view="italy", pins=["Roma", "Reggio Calabria"], labels=False)
IT_RM = dict(view="italy", pins=["Roma"], labels=False)
IT_3 = dict(view="north", pins=["Torino", "Bologna", "Milano"], labels=False)

CERT_ROWS = ["ENTE CERTIFICATORE", "LIVELLO B1", "NOME E COGNOME", "DATA DI NASCITA", "DATA DELL'ESAME", "N. CERTIFICATO"]
CERT_TAGS = ["06 · ENTE", "05 · LIVELLO", "04 · NOME", "03 · NASCITA", "02 · DATA ESAME", "01 · NUMERO"]
def CERT(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="CERTIFICATO DI LINGUA ITALIANA", rows=CERT_ROWS,
                focus=focus, tag=CERT_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · شكون خاصو هاد الشهادة", src=S_HOME, items=[
   dict(k="head", text="شهادة بي وان للجنسية", at=0.2, until="بزاف ديال الناس كيقولو", sub="Certificato di lingua italiana · livello B1"),
   dict(k="people", at="بزاف ديال الناس كيقولو", until="الجواب القصير", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="عشر سنين فإيطاليا", at=0.8, bg="gold"), dict(who=1, text="واش خاصني الامتحان؟", at=4.5, bg="blue")]),
   dict(k="cards", at="الجواب القصير", until="باش يكون الكلام واضح", box=WIDE, cols=2,
        cards=[["home", "الإقامة", "art. 9"], ["heart", "الزواج", "art. 5"]], gap=2.0),
   dict(k="text", text="تلاتة ديال الحالات", at="باش يكون الكلام واضح", until="الحالة الأولى، رشيد", y=520, size=96, color=GOLD),
   dict(k="map", at="الحالة الأولى، رشيد", until="الحالة التانية، نادية", box=L_BOX, **N_TO),
   dict(k="people", at="الحالة الأولى، رشيد", until="الحالة التانية، نادية", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="رشيد · طورينو · خاصو الشهادة", at=0.8, bg="red")]),
   dict(k="map", at="الحالة التانية، نادية", until="والحالة التالتة، حمزة", box=L_BOX, **N_BO),
   dict(k="people", at="الحالة التانية، نادية", until="والحالة التالتة، حمزة", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="نادية · بولونيا · بيرميسو العائلة", at=0.8, bg="red")]),
   dict(k="map", at="والحالة التالتة، حمزة", until="وشكون ما خاصوش", box=L_BOX, **N_MI),
   dict(k="people", at="والحالة التالتة، حمزة", until="وشكون ما خاصوش", box=R_BOX, people=["man"],
        say=[dict(who=0, text="حمزة · ميلانو · الكارطا", at=0.8, bg="green")]),
   dict(k="vs", at="وشكون ما خاصوش", until="فهاد الدليل غادي نشوفو", box=VSB,
        right=dict(title="تزاد فإيطاليا", value="18", sub="ما كاينش امتحان", icon="map-pin", color="green"),
        left=dict(title="الكارطا", value="A2", sub="امتحان آخر", icon="id", color="blue"), gap=6.0),
   dict(k="steps", at="فهاد الدليل غادي نشوفو", until="السادس: حالات خاصة", box=MID, steps=[
     ["شكون خاصو", "01"], ["الشروط والإعفاءات", "02"], ["الجهات فإيطاليا", "03"], ["الامتحان فالرباط", "04"], ["الخطوات والثمن", "05"]], gap=2.6, check_after=999),
   dict(k="steps", at="السادس: حالات خاصة", until="وفالفصل الخامس", box=MID, steps=[
     ["حالات خاصة", "06"], ["الأخطاء", "07"], ["سؤال وجواب", "08"], ["اللائحة النهائية", "09"]], gap=2.2, check_after=999),
   dict(k="map", at="وفالفصل الخامس", until="علاش هاد الموضوع مهم", box=BIGMAP, **MED_TO),
   dict(k="hub", at="علاش هاد الموضوع مهم", until="وقبل ما نبداو", box=HUBB, center=["file-certificate", "B1"],
        items=[["world", "أونلاين", "blue"], ["x", "بلا شهادة: رفض", "red"], ["calendar", "نهار الطلب", "gold"]], gap=1.6),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية", at="وقبل ما نبداو", until="الثانية: سيفي", y=600),
   dict(k="people", at="الثانية: سيفي", until=None, box=FULL, people=["woman"],
        say=[dict(who=0, text="سيفي الفيديو", at=0.8, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط والإعفاءات", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط والإعفاءات", at=0.1, until="القاعدة كاينة"),
   dict(k="big", text="9.1", sub="L. 91/1992 · art. 9.1", at="القاعدة كاينة", until="هاد الشرط بدا"),
   dict(k="calendar", at="هاد الشرط بدا", until="شنو معنى بي وان", box=WIDE, day=4, month=12, sub="من 2018 · الطلبات كاملة"),
   dict(k="people", at="شنو معنى بي وان", until="والفرق مع أ تو", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="كنفهم الهضرة ديال الخدمة", at=1.0, bg="gold"), dict(who=1, text="وكتكتب رسالة بسيطة", at=6.0, bg="green")]),
   dict(k="bars", at="والفرق مع أ تو", until="ودابا المهم", box=BARB, bars=[
     ["A1", 1, "A1", "blue"], ["A2 · الكارطا", 2, "A2", "gold"], ["B1 · الجنسية", 3, "B1", "green"]], gap=1.5),
   dict(k="hub", at="ودابا المهم", until="الطريق الأول: الكارطا", box=HUBB, center=["check", "شكون معفي؟"],
        items=[["id", "الكارطا", "green"], ["file-text", "عقد الإدماج", "blue"], ["school", "شهادة إيطالية", "gold"], ["stethoscope", "شهادة صحية", "red"]], gap=0.8),
   dict(k="vs", at="الطريق الأول: الكارطا", until="الطريق التاني", box=VSB,
        right=dict(title="الكارطا", value="معفي", sub="soggiornanti lungo periodo", icon="id", color="green"),
        left=dict(title="بيرميسو العائلة", value="ماشي معفي", sub="motivi familiari", icon="users", color="red"), gap=6.0),
   dict(k="people", at="الطريق التاني", until="الطريق التالت", box=FULL, people=["office"],
        say=[dict(who=0, text="عقد الإدماج: معفي", at=1.0, bg="green")]),
   dict(k="cards", at="الطريق التالت", until="الطريق الرابع", box=WIDE, cols=3,
        cards=[["school", "الإعدادي", "licenza media"], ["certificate", "الباكالوريا", "diploma"], ["file-certificate", "الإجازة", "laurea"]],
        gap=1.2, focus=0, focus_at=14.0),
   dict(k="people", at="الطريق الرابع", until="وشي حاجة مهمة بزاف", box=FULL, people=["elder", "doctor"],
        say=[dict(who=1, text="شهادة من مؤسسة عمومية", at=3.0, bg="gold")]),
   dict(k="steps", at="وشي حاجة مهمة بزاف", until="والخبر المزيان", box=MID, bad=True, steps=[
     ["الطلب اليوم", "1"], ["الامتحان من بعد", "2"], ["الطلب ناقص", "x"]], gap=2.5, check_after=999),
   dict(k="big", text="ما كتموتش", sub="الشهادة صالحة بلا تاريخ نهاية", at="والخبر المزيان", until="نرجعو لـحمزة"),
   dict(k="map", at="نرجعو لـحمزة", until="ونرجعو لـرشيد", box=L_BOX, **N_MI),
   dict(k="people", at="نرجعو لـحمزة", until="ونرجعو لـرشيد", box=R_BOX, people=["man"],
        say=[dict(who=0, text="اليوم معفي", at=0.8, bg="green")]),
   dict(k="map", at="ونرجعو لـرشيد", until=None, box=L_BOX, **N_TO),
   dict(k="people", at="ونرجعو لـرشيد", until=None, box=R_BOX, people=["worker"],
        say=[dict(who=0, text="طريق وحدة: الامتحان", at=1.0, bg="gold")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الجهات اللي كتعطي الشهادة", src=S_ENTI, items=[
   dict(k="chapter", num="03", title="شكون كيعطي الشهادة؟", at=0.1, until="ماشي أي مدرسة"),
   dict(k="big", text="5", sub="جهات معترف بيها", at="ماشي أي مدرسة", until="الأولى: الجامعة"),
   dict(k="cards", at="الأولى: الجامعة", until="هادو هوما الجهات", box=WIDE, cols=3,
        cards=[["school", "سيينا", "CILS"], ["school", "بيروجا", "CELI"], ["school", "روما تري", "CERT.IT"],
               ["school", "دانتي أليغييري", "PLIDA"], ["school", "ريدجو كالابريا", "Ce.Co.L."]], gap=6.5),
   dict(k="map", at="هادو هوما الجهات", until="إلى شي مدرسة خاصة", box=BIGMAP, **IT_5),
   dict(k="vs", at="إلى شي مدرسة خاصة", until="وكيفاش تلقى مركز", box=VSB,
        right=dict(title="مركز عندو اتفاقية", value="صالحة", sub="الشهادة من الجهة", icon="certificate", color="green"),
        left=dict(title="ورقة ديال المدرسة", value="بلا قيمة", sub="للجنسية", icon="x", color="red"), gap=1.5),
   dict(k="steps", at="وكيفاش تلقى مركز", until="ودابا التشيبيا", box=MID, steps=[
     ["التاريخ ديال الدورة؟", "1"], ["آخر أجل للتسجيل؟", "2"], ["الثمن؟", "3"], ["الوراق؟", "4"]], gap=3.0, check_after=999),
   dict(k="people", at="ودابا التشيبيا", until="وكاين بعض البريفيتورات", box=FULL, people=["student", "office"],
        say=[dict(who=0, text="أ تو للكارطا", at=4.0, bg="blue"), dict(who=1, text="الإعدادي: معفي", at=12.0, bg="green")]),
   dict(k="vs", at="وكاين بعض البريفيتورات", until="كيفاش تقرا الشهادة", box=VSB,
        right=dict(title="جهة من الخمسة", value="مضمونة", sub="ولا شهادة الإعدادي", icon="certificate", color="green"),
        left=dict(title="ورقة الكورس", value="؟", sub="المصادر ماشي متافقة", icon="alert-triangle", color="gold"), gap=4.0),
   dict(k="text", text="كيفاش تقرا الشهادة", at="كيفاش تقرا الشهادة", until="واحد: سمية الجهة", y=520, size=96, color=GOLD),
   CERT(0, "واحد: سمية الجهة", "جوج: المستوى"),
   CERT(1, "جوج: المستوى", "تلاتة: السمية"),
   CERT(2, "تلاتة: السمية", "ربعة: تاريخ"),
   CERT(3, "ربعة: تاريخ", "خمسة: تاريخ"),
   CERT(4, "خمسة: تاريخ", "وستة: الرقم"),
   CERT(5, "وستة: الرقم", "إلى لقيتي غلط"),
   dict(k="people", at="إلى لقيتي غلط", until=None, box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="السمية غالطة", at=1.0, bg="red"), dict(who=1, text="نصلحوها قبل الطلب", at=4.5, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الامتحان فالمغرب والوراق المغربية", src=S_MA, items=[
   dict(k="chapter", num="04", title="الامتحان فالرباط", at=0.1, until="بزاف ديال الناس كيسولونا"),
   dict(k="people", at="بزاف ديال الناس كيسولونا", until="المعهد الإيطالي", box=FULL, people=["man", "woman"],
        say=[dict(who=0, text="ندوزو فالعطلة؟", at=0.8, bg="gold"), dict(who=1, text="إيه، ممكن", at=4.0, bg="green")]),
   dict(k="map", at="المعهد الإيطالي", until="والشهادة اللي كتاخد", box=L_BOX, **MED_ONLY),
   dict(k="calendar", at="وعندو جوج ديال الدورات", until="والشهادة اللي كتاخد", box=R_BOX, day=3, month=12, sub="الرباط · يونيو ودجنبر"),
   dict(k="hub", at="والشهادة اللي كتاخد", until="ولكن رد البال", box=HUBB, center=["world", "برا إيطاليا"],
        items=[["school", "جهة من الخمسة", "green"], ["building-bank", "مركز عندو اتفاقية", "blue"], ["certificate", "صالحة", "gold"]], gap=1.5),
   dict(k="icons", at="ولكن رد البال", until="ناخدو مثال", box=ICB, cols=3, items=[
     ["calendar", "سجل بكري", "gold"], ["cash", "الخلاص بالدرهم", "blue"], ["clock", "النتيجة كتطول", "red"]], gap=8.0),
   dict(k="map", at="ناخدو مثال", until="وجيب معاك للتسجيل", box=L_BOX, **MED_RA),
   dict(k="people", at="ناخدو مثال", until="ستة ديال السيمانات قبل", box=R_BOX, people=["man"],
        say=[dict(who=0, text="سعيد · بيرغامو والقنيطرة", at=0.8, bg="gold")]),
   dict(k="calendar", at="ستة ديال السيمانات قبل", until="وجيب معاك للتسجيل", box=R_BOX, day=29, month=4, sub="2027 · تقريبا"),
   dict(k="icons", at="وجيب معاك للتسجيل", until="ودابا، الوراق المغربية", box=ICB, cols=2, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "البطاقة الوطنية", "green"]], gap=1.5),
   dict(k="cards", at="ودابا، الوراق المغربية", until="هاد الوراق خاصهم", box=WIDE, cols=2,
        cards=[["file-text", "عقد الازدياد الكامل", "atto di nascita"], ["scale", "السجل العدلي", "casellario"]], gap=8.0),
   dict(k="steps", at="هاد الوراق خاصهم", until="وانتبه مزيان", box=MID, steps=[
     ["الوراق من المغرب", "1"], ["الأبوستي", "2"], ["الترجمة للإيطالية", "3"]], gap=3.0, check_after=999),
   dict(k="big", text="6", sub="شهور · صلاحية شهادة السوابق", at="وانتبه مزيان", until="النصيحة ديالنا للترتيب"),
   dict(k="steps", at="النصيحة ديالنا للترتيب", until="وحاجة أخرى لخوتنا", box=MID, steps=[
     ["امتحان اللغة", "1"], ["الشهادة فيدك", "2"], ["الوراق المغربية", "3"], ["الطلب", "4"]], gap=2.0, check_after=999),
   dict(k="people", at="وحاجة أخرى لخوتنا", until="وإلى عندك شي حد", box=FULL, people=["elder", "student"],
        say=[dict(who=0, text="بديت من الحروف", at=1.0, bg="gold"), dict(who=1, text="ووصلت لبي وان", at=5.0, bg="green")]),
   dict(k="map", at="وإلى عندك شي حد", until=None, box=BIGMAP, **MED_TO),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات، التواريخ والثمن", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والثمن", at=0.1, until="نمشيو خطوة بخطوة"),
   dict(k="map", at="نمشيو خطوة بخطوة", until="الخطوة الأولى", box=L_BOX, **N_TO),
   dict(k="people", at="نمشيو خطوة بخطوة", until="الخطوة الأولى", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="رشيد · طورينو", at=0.8, bg="gold")]),
   dict(k="people", at="الخطوة الأولى", until="الخطوة التانية", box=FULL, people=["worker", "student"],
        say=[dict(who=0, text="كنهضر مزيان", at=1.5, bg="green"), dict(who=1, text="والكتابة؟", at=4.5, bg="red")]),
   dict(k="cards", at="الخطوة التانية", until="الخطوة التالتة", box=WIDE, cols=2,
        cards=[["certificate", "بي وان العادي", "B1 standard"], ["file-certificate", "بي وان ديال الجنسية", "B1 cittadinanza"]],
        gap=2.5, focus=1, focus_at=9.0),
   dict(k="text", text="CILS B1 cittadinanza · 2027", at="الخطوة التالتة", until="فعام ألفين وسبعة وعشرين", y=520, size=80, color=GOLD),
   dict(k="rows", at="فعام ألفين وسبعة وعشرين", until="الخطوة الرابعة", y=210, gap=105, size=42, rows=[
     ("فبراير", "18/02", "تمنطاش فبراير"), ("أبريل", "08/04", "تمنية أبريل"), ("يونيو", "10/06", "عشرة يونيو"),
     ("يوليوز", "22/07", "تنين وعشرين يوليوز"), ("أكتوبر", "21/10", "واحد وعشرين أكتوبر"), ("دجنبر", "02/12", "وجوج دجنبر"),
   ]),
   dict(k="calendar", at="الخطوة الرابعة", until="الخطوة الخامسة", box=WIDE, day=7, month=1, sub="2027 · تقريبا · آخر أجل رشيد"),
   dict(k="bars", at="الخطوة الخامسة", until="الخطوة السادسة", box=BARB, bars=[
     ["مركز 1", 100, "100 €", "green"], ["مركز 2", 120, "120 €", "gold"], ["مركز 3", 125, "125 €", "red"]], gap=1.5),
   dict(k="icons", at="الخطوة السادسة", until="فالاستماع، كتسمع", box=ICB, cols=4, items=[
     ["phone", "الاستماع", "blue"], ["file-text", "القراية", "gold"], ["license", "الكتابة", "green"], ["users", "الهضرة", "red"]], gap=1.6),
   dict(k="hub", at="فالاستماع، كتسمع", until="وهنا حاجة مهمة", box=HUBB, center=["school", "B1"],
        items=[["phone", "حوارات", "blue"], ["file-text", "نصوص قصيرة", "gold"], ["mail", "رسالة", "green"], ["users", "على راسك", "red"]], gap=4.5),
   dict(k="steps", at="وهنا حاجة مهمة", until="الخطوة السابعة", box=MID, bad=True, steps=[
     ["جزء واحد طاح", "x"], ["الامتحان كامل من جديد", "2"], ["خلاص جديد", "3"]], gap=2.5, check_after=999),
   dict(k="big", text="أبريل", sub="2027 · تقريبا · النتيجة ديال رشيد", at="الخطوة السابعة", until="الخطوة التامنة"),
   dict(k="people", at="الخطوة التامنة", until="ودابا الحساب ديال رشيد", box=FULL, people=["office"],
        say=[dict(who=0, text="سكانير واضح", at=4.0, bg="green")]),
   dict(k="rows", at="ودابا الحساب ديال رشيد", until="والمدة؟", y=230, gap=120, size=46, rows=[
     ("الامتحان · تقريبا", "100 €", "الامتحان تقريبا مية"), ("المساهمة", "250 €", "المساهمة ديال الجنسية"),
     ("التنبر", "16 €", "والتنبر ستاش"), ("المجموع · تقريبا", "366 €", "المجموع تقريبا"),
   ]),
   dict(k="steps", at="والمدة؟", until="ومن بعد الجواب", box=MID, steps=[
     ["الطلب", "05/2027"], ["الجواب", "05/2029"], ["على الأكثر", "05/2030"]], gap=4.0, check_after=999),
   dict(k="people", at="ومن بعد الجواب", until=None, box=FULL, people=["man", "clerk"],
        say=[dict(who=1, text="القسم فالكوموني", at=1.0, bg="gold")]),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="الحالة الأولى: نادية"),
   dict(k="map", at="الحالة الأولى: نادية", until="نحسبوها", box=L_BOX, **N_BO),
   dict(k="people", at="الحالة الأولى: نادية", until="نحسبوها", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="عامين من بعد الزواج", at=1.5, bg="gold"), dict(who=0, text="خاصني الشهادة", at=12.0, bg="red")]),
   dict(k="steps", at="نحسبوها", until="الحالة التانية", box=MID, steps=[
     ["الزواج فالكوموني", "15/03/2026"], ["الامتحان", "21/10/2027"], ["النتيجة · تقريبا", "12/2027"], ["الطلب", "15/03/2028"]], gap=4.5, check_after=999),
   dict(k="map", at="الحالة التانية", until="هاد المشروع باغي", box=BIGMAP, **IT_RM),
   dict(k="vs", at="هاد المشروع باغي", until="ولكن انتبه: لحد اليوم", box=VSB,
        right=dict(title="اليوم", value="معفي", sub="القاعدة الحالية", icon="id", color="green"),
        left=dict(title="المشروع", value="ماشي قانون", sub="A.C. 2124-A", icon="scale", color="gold"), gap=2.0),
   dict(k="steps", at="ولكن انتبه: لحد اليوم", until="شنو يدير حمزة", box=MID, steps=[
     ["مجلس النواب", "؟"], ["مجلس الشيوخ", "؟"], ["الجريدة الرسمية", "؟"]], gap=2.5, check_after=999),
   dict(k="people", at="شنو يدير حمزة", until="الحالة التالتة", box=FULL, people=["man"],
        say=[dict(who=0, text="نصيفط بالقاعدة الحالية", at=1.0, bg="green")]),
   dict(k="map", at="الحالة التالتة", until="الحالة الرابعة", box=L_BOX, **N_BS),
   dict(k="people", at="الحالة التالتة", until="الحالة الرابعة", box=R_BOX, people=["girl"],
        say=[dict(who=0, text="الإعدادي فبريشا", at=1.5, bg="green")]),
   dict(k="cards", at="الحالة الرابعة", until="الحالة الخامسة", box=WIDE, cols=2,
        cards=[["map-pin", "تزاد فإيطاليا", "art. 4"], ["check", "بلا امتحان اللغة", "18-19"]], gap=3.0),
   dict(k="people", at="الحالة الخامسة", until="الحالة السادسة", box=FULL, people=["elder", "doctor"],
        say=[dict(who=0, text="سبعين عام", at=1.5, bg="gold"), dict(who=1, text="مؤسسة صحية عمومية", at=9.0, bg="blue")]),
   dict(k="steps", at="الحالة السادسة", until="الحالة السابعة", box=MID, steps=[
     ["الحروف", "1"], ["A1 · A2", "2"], ["الإعدادي ولا B1", "3"]], gap=3.0, check_after=999),
   dict(k="people", at="الحالة السابعة", until="الحالة التامنة", box=FULL, people=["worker"],
        say=[dict(who=0, text="خدام بالليل", at=1.5, bg="gold")]),
   dict(k="icons", at="الحالة التامنة", until="والحالة التاسعة", box=ICB, cols=2, items=[
     ["certificate", "شهادة قديمة", "green"], ["check", "كتصلح", "green"]], gap=2.0),
   dict(k="map", at="والحالة التاسعة", until=None, box=BIGMAP, **MED_ONLY),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء اللي كتضيع الطلب", at=0.1, until="الغلط الأول"),
   dict(k="people", at="الغلط الأول", until="الشهادة المزورة", box=FULL, people=["office", "man"],
        say=[dict(who=0, text="عطيني الفلوس", at=1.5, bg="red"), dict(who=1, text="لا، هادي نصبة", at=5.0, bg="green")]),
   dict(k="warn", text="شهادة مزورة · رفض · مشاكل مع العدالة", at="الشهادة المزورة", until="الغلط التاني", y=600),
   dict(k="vs", at="الغلط التاني", until="الغلط التالت", box=VSB,
        right=dict(title="جهة من الخمسة", value="خلص", sub="", icon="check", color="green"),
        left=dict(title="ماشي معترف بيها", value="ما تخلصش", sub="", icon="x", color="red"), gap=2.5),
   dict(k="steps", at="الغلط التالت", until="الغلط الرابع", box=MID, bad=True, steps=[
     ["الطلب بلا شهادة", "x"], ["إشعار قبل الرفض", "!"], ["الرفض", "x"]], gap=3.0, check_after=999),
   dict(k="vs", at="الغلط الرابع", until="الغلط الخامس", box=VSB,
        right=dict(title="الكارطا", value="معفي", sub="", icon="id", color="green"),
        left=dict(title="العائلة", value="ماشي معفي", sub="", icon="users", color="red"), gap=1.5),
   dict(k="big", text="آخر أجل", sub="التسجيل كيسد قبل الامتحان بأسابيع", at="الغلط الخامس", until="الغلط السادس"),
   dict(k="icons", at="الغلط السادس", until="الغلط السابع", box=ICB, cols=2, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "وثيقة صالحة", "green"]], gap=1.5),
   dict(k="people", at="الغلط السابع", until="الغلط التامن", box=FULL, people=["clerk"],
        say=[dict(who=0, text="حرف بحرف بحال الباسبور", at=1.5, bg="gold")]),
   dict(k="vs", at="الغلط التامن", until="الغلط التاسع", box=VSB,
        right=dict(title="سكانير", value="واضح", sub="الشهادة كاملة", icon="file-certificate", color="green"),
        left=dict(title="صورة مضببة", value="لا", sub="", icon="camera", color="red"), gap=2.0),
   dict(k="people", at="الغلط التاسع", until="الغلط العاشر", box=FULL, people=["man"],
        say=[dict(who=0, text="نسنى القانون؟", at=1.5, bg="red")]),
   dict(k="big", text="6", sub="شهور · شهادة السوابق المغربية", at="الغلط العاشر", until="والغلط الحداش"),
   dict(k="people", at="والغلط الحداش", until="والغلط الطناش", box=FULL, people=["woman", "student"],
        say=[dict(who=0, text="خايفة من الامتحان", at=1.5, bg="gold"), dict(who=1, text="دوزي امتحان تجريبي", at=8.0, bg="green")]),
   dict(k="cards", at="والغلط الطناش", until="وإلى مشا الأمر خايب", box=WIDE, cols=2,
        cards=[["certificate", "العادي", "lavoro · studio"], ["file-certificate", "ديال الجنسية", "solo cittadinanza"]], gap=2.5),
   dict(k="hub", at="وإلى مشا الأمر خايب", until="وإلى البريفيتورا صيفطات", box=HUBB, center=["tool", "ما نجحتيش؟"],
        items=[["chart-bar", "شوف الضعف", "gold"], ["school", "وجد", "blue"], ["calendar", "الدورة الجاية", "green"]], gap=1.5),
   dict(k="people", at="وإلى البريفيتورا صيفطات", until="وإلى ترفض الطلب", box=FULL, people=["office"],
        say=[dict(who=0, text="جاوب فالأجل", at=2.0, bg="red")]),
   dict(k="icons", at="وإلى ترفض الطلب", until=None, box=ICB, cols=3, items=[
     ["users", "الباترونا", "blue"], ["heart", "جمعية", "green"], ["scale", "محامي", "gold"]], gap=1.2),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من يوسف"),
   dict(k="people", at="السؤال الأول، من يوسف", until="السؤال التاني، من خديجة", box=FULL, people=["man"],
        say=[dict(who=0, text="بي وان عادي كيصلح؟", at=1.5, bg="gold"), dict(who=0, text="إيه", at=7.0, bg="green")]),
   dict(k="people", at="السؤال التاني، من خديجة", until="السؤال التالت، من سعيد", box=FULL, people=["hijab"],
        say=[dict(who=0, text="ربعة سنين، ماتت؟", at=1.5, bg="gold")]),
   dict(k="map", at="السؤال التالت، من سعيد", until="السؤال الرابع، من هند", box=BIGMAP, **MED_ONLY),
   dict(k="people", at="السؤال الرابع، من هند", until="السؤال الخامس، من مراد", box=FULL, people=["woman"],
        say=[dict(who=0, text="عندي الكارطا", at=1.5, bg="gold"), dict(who=0, text="اليوم معفية", at=6.0, bg="green")]),
   dict(k="people", at="السؤال الخامس، من مراد", until="السؤال السادس، من فاطمة", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="ضاعت ليا الورقة", at=1.5, bg="red"), dict(who=1, text="سير للمدرسة", at=7.0, bg="green")]),
   dict(k="people", at="السؤال السادس، من فاطمة", until="السؤال السابع، من إلياس", box=FULL, people=["hijab"],
        say=[dict(who=0, text="الامتحان صعيب؟", at=1.5, bg="gold")]),
   dict(k="bars", at="السؤال السابع، من إلياس", until="السؤال التامن، من سناء", box=BARB, bars=[
     ["أقل", 100, "100 €", "green"], ["أكثر", 125, "125 €", "gold"]], gap=1.5),
   dict(k="steps", at="السؤال التامن، من سناء", until="السؤال التاسع، من عبد الله", box=MID, bad=True, steps=[
     ["الاستماع", "ok"], ["القراية", "ok"], ["الكتابة", "x"]], gap=1.5, check_after=999),
   dict(k="vs", at="السؤال التاسع، من عبد الله", until="السؤال العاشر، من ليلى", box=VSB,
        right=dict(title="A2", value="الكارطا", sub="", icon="id", color="blue"),
        left=dict(title="B1", value="الجنسية", sub="", icon="certificate", color="green"), gap=2.0),
   dict(k="people", at="السؤال العاشر، من ليلى", until="السؤال الحداش، من كريم", box=FULL, people=["girl", "office"],
        say=[dict(who=1, text="شهادة بلا امتحان", at=1.5, bg="red"), dict(who=0, text="نصبة!", at=6.0, bg="red")]),
   dict(k="hub", at="السؤال الحداش، من كريم", until="السؤال الطناش، من زينب", box=HUBB, center=["clipboard-check", "باقي خاصك"],
        items=[["home", "الإقامة", "blue"], ["coin-euro", "الدخل", "gold"], ["file-text", "وراق المغرب", "green"]], gap=1.5),
   dict(k="people", at="السؤال الطناش، من زينب", until="السؤال التلطاش، من عادل", box=FULL, people=["student"],
        say=[dict(who=0, text="النتيجة ما جاتش", at=1.5, bg="gold"), dict(who=0, text="نسنى", at=6.0, bg="green")]),
   dict(k="people", at="السؤال التلطاش، من عادل", until="السؤال الربعطاش، من رقية", box=FULL, people=["man", "student"],
        say=[dict(who=0, text="نوجد بوحدي؟", at=1.5, bg="gold")]),
   dict(k="people", at="السؤال الربعطاش، من رقية", until="وإلى عندك سؤال آخر", box=FULL, people=["hijab"],
        say=[dict(who=0, text="أسئلة على التاريخ؟", at=1.5, bg="gold"), dict(who=0, text="لا، غير اللغة", at=6.0, bg="green")]),
   dict(k="people", at="وإلى عندك سؤال آخر", until=None, box=FULL, people=["woman", "man"],
        say=[dict(who=0, text="كتب فالكومونتير", at=0.8, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="قبل ما تصيفط الطلب"),
   dict(k="people", at="قبل ما تصيفط الطلب", until="واحد: عرف الطريق", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="اللائحة ديالي", at=1.0, bg="gold")]),
   dict(k="rows", at="واحد: عرف الطريق", until="ستة: وجد", y=210, gap=110, size=42, rows=[
     ("الإقامة ولا الزواج", "1", "واحد: عرف الطريق"),
     ("واش نتا معفي؟", "2", "جوج: شوف واش"),
     ("جهة من الخمسة", "3", "تلاتة: إلى ما كنتيش"),
     ("سجل بكري", "4", "ربعة: شوف التاريخ"),
     ("خلص وخود الوصل", "5", "خمسة: خلص"),
   ]),
   dict(k="rows", at="ستة: وجد", until="ونعاودو الحالات ديالنا", y=210, gap=110, size=42, rows=[
     ("الأجزاء الأربعة", "6", "ستة: وجد"),
     ("الباسبور نهار الامتحان", "7", "سبعة: نهار"),
     ("شوف الشهادة", "8", "تمنية: ملي تشد"),
     ("وراق المغرب من بعد", "9", "تسعة: عاد"),
     ("الطلب أونلاين · 266 €", "10", "وعشرة: صيفط"),
   ]),
   dict(k="map", at="ونعاودو الحالات ديالنا", until="نادية فـبولونيا", box=L_BOX, **N_TO),
   dict(k="people", at="ونعاودو الحالات ديالنا", until="نادية فـبولونيا", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="18 فبراير", at=2.0, bg="gold")]),
   dict(k="map", at="نادية فـبولونيا", until="وحمزة فـميلانو", box=L_BOX, **N_BO),
   dict(k="people", at="نادية فـبولونيا", until="وحمزة فـميلانو", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="الامتحان دابا", at=1.0, bg="green")]),
   dict(k="map", at="وحمزة فـميلانو", until="ونعاودو الأرقام المهمة", box=L_BOX, **N_MI),
   dict(k="people", at="وحمزة فـميلانو", until="ونعاودو الأرقام المهمة", box=R_BOX, people=["man"],
        say=[dict(who=0, text="معفي بالكارطا", at=1.0, bg="green")]),
   dict(k="cards", at="ونعاودو الأرقام المهمة", until="وتلاتة ديال النصائح", box=WIDE, cols=3,
        cards=[["coin-euro", "الامتحان", "≈ 100 €"], ["receipt", "الطلب", "266 €"], ["calendar", "التسجيل", "5-6 sett."],
               ["clock", "النتيجة", "≈ 2 mesi"], ["file-text", "السوابق", "6 mesi"], ["scale", "الجواب", "24-36 mesi"]], gap=3.5),
   dict(k="icons", at="وتلاتة ديال النصائح", until="وإلى بغيتي تبدا", box=ICB, cols=3, items=[
     ["school", "عرف الجهة", "gold"], ["calendar", "بدا بكري", "blue"], ["phone", "سول البريفيتورا", "green"]], gap=3.0),
   dict(k="steps", at="وإلى بغيتي تبدا", until="وتذكر بلي القوانين", box=MID, steps=[
     ["اليوم: معفي؟", "1"], ["السيمانة: عيط للمراكز", "2"], ["الشهر: امتحان تجريبي", "3"], ["يناير: التسجيل", "4"]], gap=4.0, check_after=999),
   dict(k="warn", text="القوانين كتبدل · شوف الجديد قبل الطلب", at="وتذكر بلي القوانين", until="ونتا، واش دوزتي", y=600),
   dict(k="people", at="ونتا، واش دوزتي", until="سيفي هاد الفيديو", box=FULL, people=["man", "woman"],
        say=[dict(who=0, text="إيه", at=1.0, bg="green"), dict(who=1, text="باقي", at=2.5, bg="gold")]),
   dict(k="people", at="سيفي هاد الفيديو", until="وابوني فالقناة", box=FULL, people=["girl", "hijab"],
        say=[dict(who=0, text="صيفطو لصاحبك", at=1.0, bg="gold")]),
   dict(k="cta", at="وابوني فالقناة", text="ابوني فالقناة", sub="كل نهار دليل مفيد للمغاربة فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("امتحان بي وان", (236, 196, 96)), "للجنسية الإيطالية", "التسجيل والامتحان فالرباط"],
  num="100 €", numsub="تقريبا · الثمن ديال الامتحان",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
