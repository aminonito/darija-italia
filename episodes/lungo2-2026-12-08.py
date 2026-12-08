import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-08-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-08-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-08-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
# H e I: finali troncati dal TTS (2.5-flash) -> audio tagliato dopo "فالكومونتير" (H) e dopo "فإيطاليا" (I)
_H = "، ونجاوبوك فالفيديو الجاي."; assert T["H"].endswith(_H); T["H"] = T["H"][:-len(_H)] + "."
_I = " كتب سؤالك فالكومونتير ونجاوبوك فالفيديو الجاي. شكرا على المتابعة، وتهلاو فراسكم."; assert T["I"].endswith(_I); T["I"] = T["I"][:-len(_I)]

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · Ambasciata d'Italia a Rabat (visto studio 2026) · MUR circolare 2026-2028"
S_REQ = "MUR circolare studenti internazionali 2026/27-2027/28 · Ambasciata d'Italia a Rabat checklist visto studio"
S_IT = "Ambasciata d'Italia a Rabat (garante in Italia) · MUR circolare 2026-2028 · art. 7 TUI (48 ore)"
S_MA = "Ambasciata d'Italia a Rabat checklist visto studio (IT/FR) · HCCH (Marocco Apostille 2016)"
S_PASSI = "MUR circolare 2026-2028 · Ambasciata Rabat · Poste/Money.it (kit) · Money.it, UniBG, UniMiB (ISEE parificato) · calcoli nostri"
S_CASI = "Assolombarda (permesso studio) · InformazioneFiscale (nota INL 1074/2022) · Arletti Partners · Univ. Padova · ISEE parificato: UniBG, UniMiB"
S_ERR = "MUR circolare 2026-2028 · Ambasciata Rabat · Farnesina diniego visto · Assolombarda"
S_QA = "Fonti dei capitoli 02-07 · Ambasciata d'Italia a Rabat · MUR · Assolombarda"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_OT = dict(view="med", hl=["ITA", "MAR"], route=["Oujda", "Torino", "plane"], pins=["Oujda", "Torino"], labels=False)
MED_FB = dict(view="med", hl=["ITA", "MAR"], route=["Fes", "Bologna", "plane"], pins=["Fes", "Bologna"], labels=False)
MED_CP = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Padova", "plane"], pins=["Casablanca", "Padova"], labels=False)
MED_CM = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Milano", "plane"], pins=["Casablanca", "Milano"], labels=False)
MED_RM = dict(view="med", hl=["ITA", "MAR"], route=["Rabat", "Milano", "plane"], pins=["Rabat", "Milano"], labels=False)
MED_NB = dict(view="med", hl=["ITA", "MAR"], route=["Nador", "Bologna", "plane"], pins=["Nador", "Bologna"], labels=False)
MAROC = dict(view="maroc", hl=["MAR"], pins=["Rabat"], labels=False)
MAROC_3 = dict(view="maroc", hl=["MAR"], pins=["Oujda", "Fes"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_PD = dict(view="north", pins=["Padova"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
N_3 = dict(view="north", pins=["Torino", "Bologna", "Padova"], labels=False)
IT_UNI = dict(view="italy", pins=["Milano", "Roma", "Napoli"], labels=False)

VIS_ROWS = ["TIPO DI VISTO", "VALIDO DAL / AL", "NUMERO DI INGRESSI", "DURATA DI SOGGIORNO", "ANNOTAZIONI"]
VIS_TAGS = ["05 · TIPO", "04 · DATE", "03 · INGRESSI", "02 · GIORNI", "01 · STUDIO"]
def VIS(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="VISTO NAZIONALE · STUDIO", rows=VIS_ROWS,
                focus=focus, tag=VIS_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · شكون كيقدر يجي يقرا", src=S_HOME, items=[
   dict(k="head", text="فيزا الدراسة فإيطاليا", at=0.2, until="إلى ما زال ما مشترك", sub="Visto per studio · università"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الموضوع", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   PPL("علاش هاد الموضوع", "فهاد الفيديو غادي", ["man", "student"], [(0, "نقدر نجيبو يقرا؟", 1.0, "blue"), (1, "باغي نقرا فإيطاليا", 5.0, "green")]),
   dict(k="hub", at="فهاد الفيديو غادي", until="وشي توضيح من الأول", box=HUBB, center=["school", "القراية"],
        items=[["users", "الضامن", "green"], ["wallet", "الفلوس", "gold"], ["file-text", "وراق المغرب", "red"], ["briefcase", "الخدمة", "blue"]], gap=1.5),
   dict(k="cards", at="وشي توضيح من الأول", until="باش يكون الشرح", box=WIDE, cols=3,
        cards=[["school", "الجامعة", "laurea · magistrale"], ["building-bank", "السفارة", "Rabat"], ["file-certificate", "الدورية", "MUR 2026-2028"]], gap=3.0),
   dict(k="map", at="باش يكون الشرح", until="الحالة الأولى: ياسين", box=BIGMAP, **MAROC_3),
   *PAIR(MED_OT, "الحالة الأولى: ياسين", "الحالة التانية: سلمى", "student", "ياسين · من وجدة", "green"),
   *PAIR(MED_FB, "الحالة التانية: سلمى", "الحالة التالتة: حمزة", "girl", "سلمى · ماستر فبولونيا", "blue"),
   *PAIR(MED_CP, "الحالة التالتة: حمزة", "الطريق بالمختصر", "student", "حمزة · بادوفا", "gold"),
   dict(k="steps", at="الطريق بالمختصر", until="وشي حاجة مهمة من الأول", box=MID, steps=[
     ["الجامعة والتكوين", "1"], ["اليونيفرسيتالي", "2"], ["الجامعة كتقبل", "3"], ["السفارة", "4"], ["البيرميسو", "5"]], gap=3.0, check_after=999),
   dict(k="warn", text="البلايص محدودة · الفيزا ماشي أوتوماتيكية", at="وشي حاجة مهمة من الأول", until="فهاد الدليل غادي نشوفو", y=600),
   dict(k="steps", at="فهاد الدليل غادي نشوفو", until="وقبل ما نبداو", box=MID, steps=[
     ["الشروط", "02"], ["وراق إيطاليا", "03"], ["وراق المغرب", "04"], ["الخطوات والفلوس", "05"], ["الحالات والأخطاء", "06-07"], ["الأسئلة واللائحة", "08-09"]], gap=1.5, check_after=999),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية", at="وقبل ما نبداو", until="التانية: سيفي", y=600),
   PPL("التانية: سيفي", None, ["girl", "hijab"], [(0, "سيفي الفيديو", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط بالتفصيل", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط بالتفصيل", at=0.1, until="الشرط الأول: الشهادة"),
   dict(k="cards", at="الشرط الأول: الشهادة", until="الشرط التاني: الجامعة", box=WIDE, cols=3,
        cards=[["school", "الباك", "12 عام ديال القراية"], ["certificate", "الإجازة", "للماستر"], ["clipboard-check", "المعدل", "المسار"]], gap=3.0),
   dict(k="map", at="الشرط التاني: الجامعة", until="الشرط التالت: اللغة", box=BIGMAP, **IT_UNI),
   dict(k="vs", at="الشرط التالت: اللغة", until="الشرط الرابع: الفلوس", box=VSB,
        right=dict(title="بالطاليانية", value="B2", sub="امتحان الجامعة", icon="school", color="green"),
        left=dict(title="بالنكليزية", value="B2", sub="شهادة رسمية", icon="world", color="blue"), gap=4.0),
   dict(k="big", text="10.179,85 €", sub="فالعام · على الأقل", at="الشرط الرابع: الفلوس", until="يعني تقريبا تمن مية"),
   dict(k="bars", at="يعني تقريبا تمن مية", until="الشرط الخامس: السكنى", box=BARB,
        bars=[["فالعام", 10179.85, "10.179,85 €", "gold"], ["فالشهر", 848.32, "≈ 848 €", "green"]]),
   dict(k="icons", at="الشرط الخامس: السكنى", until="الشرط السادس: التأمين", box=ICB, cols=4,
        items=[["home", "أوطيل", "blue"], ["key", "كونطرا", "gold"], ["users", "الاستضافة", "green"], ["school", "دار الطلبة", "red"]], gap=1.5),
   PPL("الشرط السادس: التأمين", "الشرط السابع، وهو", ["student", "doctor"], [(0, "التأمين ضروري؟", 0.8, "blue"), (1, "إيه، للسبيطار", 3.5, "green")]),
   dict(k="warn", text="السفارة كتقرا الوضعية ديال الطالب والعائلة", at="الشرط السابع، وهو", until="دابا نطبقو على الحالات", y=600),
   *PAIR(N_TO, "دابا نطبقو على الحالات", "سلمى من فاس: الماستر", "student", "الطاليانية B2", "green"),
   *PAIR(N_BO, "سلمى من فاس: الماستر", "وتذكر: الشروط بجوج", "girl", "English B2", "blue"),
   dict(k="vs", at="وتذكر: الشروط بجوج", until="والقرار الأخير", box=VSB,
        right=dict(title="الجامعة", value="القبول", sub="Universitaly", icon="school", color="green"),
        left=dict(title="السفارة", value="الفيزا", sub="visto D", icon="building-bank", color="gold"), gap=3.0),
   dict(k="hub", at="والقرار الأخير", until=None, box=HUBB, center=["clipboard-check", "الشروط"],
        items=[["school", "الشهادة", "green"], ["world", "اللغة", "blue"], ["wallet", "الفلوس", "gold"], ["home", "السكنى", "red"], ["heart", "التأمين", "green"]], gap=0.6),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق فإيطاليا والضامن", src=S_IT, items=[
   dict(k="chapter", num="03", title="الوراق فإيطاليا والضامن", at=0.1, until="أول ورقة كتجي"),
   dict(k="steps", at="أول ورقة كتجي", until="دابا الضامن", box=MID, steps=[
     ["الطالب كيسجل", "1"], ["الجامعة والتكوين", "2"], ["الوراق والتصويرة", "3"], ["الجامعة كتصادق", "4"]], gap=4.0, check_after=999),
   *PAIR(N_TO, "دابا الضامن", "شنو كيطلبو من الضامن", "man", "رشيد · الضامن", "green"),
   dict(k="icons", at="شنو كيطلبو من الضامن", until="علاش كل هاد الوراق", box=ICB, cols=4,
        items=[["file-text", "الحالة المدنية", "blue"], ["receipt", "البوسطا", "gold"], ["report-money", "المداخيل", "green"], ["building-bank", "6 شهور بنكا", "red"]], gap=1.5),
   PPL("علاش كل هاد الوراق", "وزيد عليهم ورقة", ["clerk", "man"], [(0, "دخل مستقر؟", 0.8, "blue"), (1, "ها الكشوفات", 4.0, "green")]),
   dict(k="text", text="الالتزام ديال الضامن · مصادق عليه", at="وزيد عليهم ورقة", until="وباش تكون الضمانة"),
   dict(k="hub", at="وباش تكون الضمانة", until="ورقة أخرى من إيطاليا", box=HUBB, center=["users", "القرابة"],
        items=[["user", "الواليد", "green"], ["users", "العم والخال", "blue"], ["file-certificate", "شهادة القرابة", "gold"], ["wallet", "حتى الدرجة 4", "red"]], gap=1.2),
   dict(k="vs", at="ورقة أخرى من إيطاليا", until="وتذكر بلي فإيطاليا", box=VSB,
        right=dict(title="عند العائلة", value="استضافة", sub="ospitalità", icon="home", color="green"),
        left=dict(title="الكرا", value="كونطرا", sub="موقعة", icon="key", color="gold"), gap=3.0),
   dict(k="big", text="48", sub="ساعة · التصريح بالضيف", at="وتذكر بلي فإيطاليا", until="وكاين حتى التأمين"),
   dict(k="cards", at="وكاين حتى التأمين", until="دابا الجامعة نفسها", box=WIDE, cols=2,
        cards=[["heart", "تأمين مغربي", "صالح فإيطاليا"], ["heart", "تأمين إيطالي", "بلا حد"]], gap=3.0),
   PPL("دابا الجامعة نفسها", "ونصيحة عملية: دير", ["student", "office"], [(0, "شحال الرسوم؟", 1.0, "blue"), (1, "حسب الإيزي", 4.0, "gold")]),
   dict(k="icons", at="ونصيحة عملية: دير", until="إلى عجبك هاد الشرح", box=ICB, cols=3,
        items=[["clipboard-check", "ملف بالترتيب", "blue"], ["camera", "صور كلشي", "gold"], ["file-text", "جوج نسخ", "green"]], gap=2.0),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الوراق ديال المغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="الوراق ديال المغرب", at=0.1, until="القاعدة الأولى"),
   *PAIR(MAROC, "القاعدة الأولى", "والأبوستيل فالمغرب", "office", "أبوستيل + ترجمة", "gold"),
   dict(k="big", text="2016", sub="المغرب فاتفاقية الأبوستيل", at="والأبوستيل فالمغرب", until="دابا اللائحة، واحدة"),
   dict(k="cards", at="دابا اللائحة، واحدة", until="خمسة: الشهادات", box=WIDE, cols=4,
        cards=[["file-text", "1 · الاستمارة", "موقعة"], ["camera", "2 · التصويرة", "3,5 × 4,5"], ["e-passport", "3 · الباسبور", "جوج صفحات"], ["plane", "4 · الطيارة", "مشية ورجعة"]], gap=3.5),
   dict(k="icons", at="خمسة: الشهادات", until="ستة: عقد الازدياد", box=ICB, cols=3,
        items=[["school", "الباك", "green"], ["certificate", "الإجازة", "blue"], ["file-certificate", "Dichiarazione di valore", "gold"]], gap=3.0),
   dict(k="cards", at="ستة: عقد الازدياد", until="عشرة: الوراق ديال الضامن", box=WIDE, cols=4,
        cards=[["file-text", "6 · الازدياد", "الأب والأم"], ["home", "7 · الحياة الجماعية", "المقاطعة"], ["users", "8 · الدفتر العائلي", "أصل + نسخة"], ["file-certificate", "9 · القرابة", "مع الضامن"]], gap=3.5),
   dict(k="hub", at="عشرة: الوراق ديال الضامن", until="حداش: الورقة ديال البنكا", box=HUBB, center=["user", "الضامن فالمغرب"],
        items=[["briefcase", "موظف", "blue"], ["building-store", "تاجر", "gold"], ["wallet", "متقاعد", "green"], ["building-bank", "6 شهور", "red"]], gap=2.0),
   dict(k="vs", at="حداش: الورقة ديال البنكا", until="دابا سلمى من فاس", box=VSB,
        right=dict(title="فالبنكا", value="مبلوكين", sub="vincolo irrevocabile", icon="building-bank", color="green"),
        left=dict(title="الكاش", value="لا", sub="ما كيتقبلش", icon="x", color="red"), gap=3.0),
   *PAIR(MED_FB, "دابا سلمى من فاس", "ورد البال لحاجة", "elder", "الواليد متقاعد", "blue"),
   PPL("ورد البال لحاجة", "الثمن ديال الفيزا", ["student", "clerk"], [(0, "فين الباسبور؟", 0.8, "red"), (1, "حتى القرار", 3.5, "gold")]),
   dict(k="warn", text="الثمن والمدة والموعد: غير فالموقع الرسمي", at="الثمن ديال الفيزا", until="والملف خاصو يكون مصور", y=600),
   dict(k="icons", at="والملف خاصو يكون مصور", until=None, box=ICB, cols=2,
        items=[["file-text", "نسخة واضحة", "blue"], ["clipboard-check", "بالترتيب", "green"]], gap=1.5),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والفلوس", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والفلوس", at=0.1, until="الخطوة الأولى"),
   dict(k="steps", at="الخطوة الأولى", until="الخطوة الرابعة", box=MID, steps=[
     ["اختار الجامعة", "1"], ["اللغة B2", "2"], ["اليونيفرسيتالي", "3"]], gap=6.0, check_after=999),
   dict(k="steps", at="الخطوة الرابعة", until="وعندك تمنية أيام", box=MID, steps=[
     ["الضامن والبنكا", "4"], ["ملف السفارة", "5"], ["البيرميسو", "6"]], gap=5.0, check_after=999),
   dict(k="big", text="8", sub="أيام ديال الخدمة · البيرميسو", at="وعندك تمنية أيام", until="كتاخد الكيت"),
   dict(k="map", at="كتاخد الكيت", until="دابا الفلوس، بالحساب", box=BIGMAP, **N_PD),
   dict(k="bars", at="دابا الفلوس، بالحساب", until="البيرميسو ديال الدراسة كيكلف", box=BARB,
        bars=[["فالعام", 10179.85, "10.179,85 €", "gold"], ["فالشهر · 12", 848.32, "≈ 848 €", "green"]]),
   dict(k="rows", at="البيرميسو ديال الدراسة كيكلف", until="والرسوم ديال الجامعة", y=230, gap=110, size=42, rows=[
     ("التنبر", "16 €", "ستاش أورو"),
     ("البوسطا", "30 €", "وتلاتين أورو ديال البوسطا"),
     ("الكارطا", "30,46 €", "وتلاتين أورو وستة"),
     ("المساهمة", "40 / 50 €", "وزيد عليهم المساهمة"),
     ("المجموع", "116,46 / 126,46 €", "يعني المجموع"),
   ]),
   PPL("والرسوم ديال الجامعة", "شنو كيطلبو باش يحسبو", ["student", "clerk"], [(0, "ISEE فالمغرب؟", 1.0, "blue"), (1, "ISEE parificato", 4.0, "green")]),
   dict(k="icons", at="شنو كيطلبو باش يحسبو", until="ومهم بزاف: المنحة", box=ICB, cols=4,
        items=[["users", "العائلة", "blue"], ["report-money", "المداخيل", "gold"], ["home", "الديور فالمغرب", "red"], ["building-bank", "البنكا 31/12", "green"]], gap=1.5),
   dict(k="warn", text="المنحة ما كتعوضش الفلوس ديال الفيزا", at="ومهم بزاف: المنحة", until="مثال ياسين", y=600),
   *PAIR(MED_OT, "مثال ياسين", None, "man", "حساب مبلوكي", "green"),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الخدمة والبيرميسو والحالات", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الخدمة والحالات الخاصة", at=0.1, until="الحالة الأولى: حمزة"),
   *PAIR(N_PD, "الحالة الأولى: حمزة", "وعشرين ساعة ضرب", "student", "نخدم فالويكاند؟", "blue"),
   dict(k="bars", at="وعشرين ساعة ضرب", until="إذن حمزة يقدر", box=BARB,
        bars=[["فالسيمانة", 20, "20 h", "gold"], ["فالعام · 52 × 20", 1040, "1.040 h", "green"]]),
   dict(k="warn", text="ما كتجمعش الساعات فالصيف · ماكسيموم 20 فالسيمانة", at="إذن حمزة يقدر", until="الحالة التانية: التجديد", y=600),
   dict(k="vs", at="الحالة التانية: التجديد", until="والبيرميسو ما يمكنش يتجدد", box=VSB,
        right=dict(title="العام الأول", value="1", sub="امتحان على الأقل", icon="school", color="green"),
        left=dict(title="من بعد", value="2", sub="امتحانات فالعام", icon="clipboard-check", color="gold"), gap=3.0),
   dict(k="big", text="+3", sub="سنين ماكسيموم من بعد مدة التكوين", at="والبيرميسو ما يمكنش يتجدد", until="الحالة التالتة: من بعد"),
   dict(k="steps", at="الحالة التالتة: من بعد", until="وقبل ما تكمل القراية", box=MID, steps=[
     ["الإجازة فإيطاليا", "1"], ["عقد الخدمة", "2"], ["الطلب أونلاين", "3"], ["بيرميسو الخدمة", "4"]], gap=3.0, check_after=999),
   PPL("وقبل ما تكمل القراية", "ومثال حمزة: إلى كمل", ["student", "office"], [(0, "قبل الشهادة؟", 0.8, "blue"), (1, "المصادر مختلفين", 3.5, "red")]),
   *PAIR(N_PD, "ومثال حمزة: إلى كمل", "الحالة الرابعة: الدار", "worker", "عقد فشركة", "green"),
   *PAIR(MED_NB, "الحالة الرابعة: الدار", "الحالة الخامسة: الضامن", "man", "الدار فالناظور", "gold"),
   dict(k="vs", at="الحالة الخامسة: الضامن", until="الحالة السادسة: الطالب", box=VSB,
        right=dict(title="الكارطا", value="مقبول", sub="", icon="certificate", color="green"),
        left=dict(title="بيرميسو 2 سنين", value="مقبول", sub="المهم الدخل", icon="file-text", color="gold"), gap=3.0),
   PPL("الحالة السادسة: الطالب", "الحالة السابعة: التكوين", ["girl", "office"], [(0, "عندي الكارطا", 0.8, "green"), (1, "بلا فيزا", 3.5, "blue")]),
   dict(k="cards", at="الحالة السابعة: التكوين", until="الحالة التامنة: الصحة", box=WIDE, cols=2,
        cards=[["world", "القراية", "English"], ["briefcase", "الحياة والخدمة", "Italiano"]], gap=3.0),
   PPL("الحالة التامنة: الصحة", None, ["student", "doctor"], [(0, "التسجيل فالصحة؟", 0.8, "blue"), (1, "سول الأسل", 3.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · كيفاش تقرا الفيزا والأخطاء", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الفيزا والأخطاء", at=0.1, until="وقبل الأخطاء، نقراو"),
   dict(k="head", text="كيفاش تقرا الفيزا", at="وقبل الأخطاء، نقراو", until="الخانة الأولى", sub="Visto nazionale · tipo D"),
   VIS(0, "الخانة الأولى", "الخانة التانية"),
   VIS(1, "الخانة التانية", "الخانة التالتة"),
   VIS(2, "الخانة التالتة", "الخانة الرابعة"),
   VIS(3, "الخانة الرابعة", "الخانة الخامسة"),
   VIS(4, "الخانة الخامسة", "الخطأ الأول"),
   PPL("الخطأ الأول", "الخطأ التاني", ["man", "clerk"], [(0, "الفلوس دخلو البارح", 0.8, "blue"), (1, "منين جاو؟", 3.5, "red")]),
   dict(k="icons", at="الخطأ التاني", until="الخطأ الرابع", box=ICB, cols=2,
        items=[["file-text", "بلا أبوستيل", "red"], ["camera", "تصويرة قديمة", "red"]], gap=4.0),
   PPL("الخطأ الرابع", "الخطأ الخامس", ["student", "clerk"], [(0, "علاش هاد التكوين؟", 1.0, "gold")]),
   dict(k="warn", text="حتى واحد ما كيضمن الفيزا · غير القنوات الرسمية", at="الخطأ الخامس", until="الخطأ السادس", y=600),
   dict(k="map", at="الخطأ السادس", until="الخطأ السابع", box=BIGMAP, **MED_RM),
   dict(k="steps", at="الخطأ السابع", until="دابا، إلى ما مشاتش", box=MID, steps=[
     ["البيرميسو فـ8 أيام", "7"], ["كتر من 20 ساعة", "8"], ["بلا امتحانات", "9"], ["ما تسجلتيش", "10"]], gap=5.0, check_after=999, bad=True),
   dict(k="steps", at="دابا، إلى ما مشاتش", until="وإلى عطلات الجامعة", box=MID, steps=[
     ["اقرا السبب", "1"], ["صلح الملف", "2"], ["الطعن مع محامي", "3"]], gap=4.0, check_after=999),
   PPL("وإلى عطلات الجامعة", "وإلى كنتي فإيطاليا ورفضو", ["girl", "office"], [(0, "الرقم ديال الطلب", 1.0, "blue")]),
   *PAIR(N_PD, "وإلى كنتي فإيطاليا ورفضو", "ونصيحة من القلب", "student", "جاوب فالأجل", "red"),
   dict(k="calendar", at="ونصيحة من القلب", until=None, box=WIDE, day=1, month=9, sub="ابدا قبل بعام"),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من خديجة"),
   *PAIR(MED_CM, "السؤال الأول، من خديجة", "السؤال التاني، من", "hijab", "نكون الضامن؟ إيه", "green"),
   dict(k="vs", at="السؤال التاني، من", until="السؤال التالت، من نورة", box=VSB,
        right=dict(title="حساب مبلوكي", value="إيه", sub="", icon="building-bank", color="green"),
        left=dict(title="كاش", value="لا", sub="", icon="cash", color="red"), gap=4.0),
   PPL("السؤال التالت، من نورة", "السؤال الرابع، من ليلى", ["hijab", "office"], [(0, "بالنكليزية؟", 1.0, "blue"), (1, "إيه · B2", 5.0, "green")]),
   dict(k="cards", at="السؤال الرابع، من ليلى", until="السؤال الخامس، من يونس", box=WIDE, cols=2,
        cards=[["heart", "مغربي", "مقبول"], ["heart", "إيطالي", "مقبول"]], gap=4.0),
   PPL("السؤال الخامس، من يونس", "السؤال السادس، من مريم", ["student", "office"], [(0, "التسجيل بالفلوس؟", 1.0, "blue"), (1, "بلاش", 4.0, "green")]),
   dict(k="big", text="10.179,85 €", sub="فالعام · ≈ 848 € فالشهر", at="السؤال السادس، من مريم", until="السؤال السابع، من سفيان"),
   PPL("السؤال السابع، من سفيان", "السؤال التامن، من عادل", ["man", "clerk"], [(0, "عندي منحة", 1.0, "blue"), (1, "ما كتكفيش", 5.0, "red")]),
   dict(k="hub", at="السؤال التامن، من عادل", until="السؤال التاسع، من إلياس", box=HUBB, center=["wallet", "الفلوس"],
        items=[["user", "الطالب", "green"], ["users", "العائلة", "blue"], ["file-certificate", "القرابة", "gold"], ["building-bank", "مبلوكين", "red"]], gap=1.5),
   dict(k="big", text="20 h", sub="فالسيمانة · 1.040 فالعام", at="السؤال التاسع، من إلياس", until="السؤال العاشر، من هشام"),
   PPL("السؤال العاشر، من هشام", "السؤال الحداش، من سعاد", ["man", "office"], [(0, "الباك ضعيف؟", 1.0, "blue"), (1, "الجامعة كتقرر", 5.0, "gold")]),
   *PAIR(N_BO, "السؤال الحداش، من سعاد", "السؤال الطناش، من كريم", "hijab", "يبدل للخدمة", "green"),
   PPL("السؤال الطناش، من كريم", "السؤال التلطاش، من بشرى", ["man", "clerk"], [(0, "العائلة معاه؟", 1.0, "blue"), (1, "سول الكيستورا", 4.0, "gold")]),
   *PAIR(MED_NB, "السؤال التلطاش، من بشرى", "السؤال الربعطاش، من رضوان", "girl", "الدار كتحسب", "gold"),
   PPL("السؤال الربعطاش، من رضوان", "السؤال الخمسطاش، من طارق", ["worker", "clerk"], [(0, "بيرميسو 2 سنين", 1.0, "blue"), (1, "المهم الدخل", 4.0, "green")]),
   PPL("السؤال الخمسطاش، من طارق", "وإلى عندك سؤال آخر", ["man", "office"], [(0, "شحال كتطول؟", 1.0, "blue"), (1, "الموقع الرسمي", 4.0, "gold")]),
   PPL("وإلى عندك سؤال آخر", None, ["man", "hijab"], [(0, "كتب فالكومونتير", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: اختار"),
   dict(k="rows", at="واحد: اختار", until="ستة: الشهادات", y=210, gap=110, size=42, rows=[
     ("الجامعة والآجال", "1", "واحد: اختار"),
     ("اللغة B2", "2", "جوج: قرا"),
     ("اليونيفرسيتالي", "3", "تلاتة: سجل"),
     ("الحساب المبلوكي", "4", "ربعة: الضامن"),
     ("وراق المغرب", "5", "خمسة: جمع"),
   ]),
   dict(k="rows", at="ستة: الشهادات", until="ونعاودو الحالات", y=210, gap=96, size=40, rows=[
     ("الشهادات", "6", "ستة: الشهادات"),
     ("التأمين والسكنى", "7", "سبعة: التأمين"),
     ("ملف السفارة", "8", "تمنية: الملف"),
     ("البيرميسو فـ8 أيام", "9", "تسعة: فإيطاليا"),
     ("الامتحانات و20 ساعة", "10", "عشرة: امتحانات"),
     ("قرا الفيزا", "11", "وزيد واحد"),
   ]),
   dict(k="map", at="ونعاودو الحالات", until="سلمى من فاس: شهادة", box=BIGMAP, **N_3),
   *PAIR(MED_FB, "سلمى من فاس: شهادة", "حمزة فـبادوفا: عشرين", "girl", "سلمى · English", "blue"),
   *PAIR(N_PD, "حمزة فـبادوفا: عشرين", "والأرقام المهمة", "student", "حمزة · عشرين ساعة", "gold"),
   dict(k="cards", at="والأرقام المهمة", until="وتلاتة ديال النصائح", box=WIDE, cols=4,
        cards=[["wallet", "فالعام", "10.179,85 €"], ["calendar", "البيرميسو", "8 أيام"], ["receipt", "الكيت", "116,46 €"], ["clock", "الخدمة", "20 h"]], gap=2.0),
   dict(k="steps", at="وتلاتة ديال النصائح", until="والخلاصة فجملة", box=MID, steps=[
     ["ابدا بكري", "1"], ["القنوات الرسمية", "2"], ["الوراق بالترتيب", "3"], ["الضامن يوجد", "4"]], gap=4.0, check_after=999),
   dict(k="hub", at="والخلاصة فجملة", until="وتذكر بلي القواعد", box=HUBB, center=["school", "القراية"],
        items=[["world", "اللغة", "blue"], ["wallet", "الفلوس", "gold"], ["file-text", "الوراق", "green"], ["users", "العائلة", "red"]], gap=0.8),
   dict(k="warn", text="القواعد كتبدل · شوف الموقع الرسمي", at="وتذكر بلي القواعد", until="ونتا، واش عندك", y=600),
   PPL("ونتا، واش عندك", "سيفي هاد الفيديو", ["man", "hijab"], [(0, "إيه", 2.0, "green"), (1, "لا", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وابوني فالقناة", ["girl", "hijab"], [(0, "صيفطو للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وابوني فالقناة", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("باغي تقرا فإيطاليا؟", (236, 196, 96)), "فيزا الدراسة من المغرب", "الضامن والوراق والخدمة"],
  num="10.179 €", numsub="فالعام · الفلوس اللي خاصهم يبانو",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
