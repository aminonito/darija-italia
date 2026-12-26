import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-26-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-26-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-26-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = []
for _c in CUTS:
    _cut(*_c)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · patente C e CQC 2026 · persone di fantasia · costi indicativi"
S_PAT = "Patente C1/C/CE: SicurAuto 15/6/2026 · ACI L'Automobile 4/12/2024 · Randstad 29/9/2026 · Geotab 19/12/2025"
S_CQC = "CQC merci: Guida ANCE febbraio 2026 · SicurAuto 7/10/2025 · Randstad 21/7/2026 · Portale dell'Automobilista"
S_MAR = "Circolare MIT 6/11/2023 · Portale dell'Automobilista «Abilitazioni professionali» 22/4/2024 · accordo Italia-Marocco in vigore 3/6/2025 (MIT)"
S_BON = "Bonus patente autotrasporto: InformazioneFiscale 17/12/2026 · Edotto 17/12/2026 · BusinessOnline 16/12/2026 · MIT"
S_CASI = "SicurAuto · ACI · ANCE (30%, rinnovo 35 h) · trans.info 7/8/2026 + Quotidiano.net 24/10/2026 (proposte, NON legge)"
S_ERR = "Fonti dei capitoli 02-06 · calcoli nostri (Python) · persone di fantasia"
S_QA = "Fonti dei capitoli 02-07 · costi indicativi · verifica sempre sul portale MIT"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860)

MED_VR = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Verona", "plane"], pins=["Verona", "Casablanca"], labels=False)
MED_BM = dict(view="med", hl=["ITA", "MAR"], route=["Tanger", "Genova", "ship"], pins=["Genova", "Tanger"], labels=False)
MED_BG = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Bergamo", "plane"], pins=["Bergamo", "Casablanca"], labels=False)
MAROC_BM = dict(view="maroc", hl=["MAR"], pins=["Beni Mellal"], labels=False)
MED_BMV = dict(view="med", hl=["ITA", "MAR"], route=["Beni Mellal", "Verona", "plane"], pins=["Beni Mellal"], labels=False)
MAROC_C = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_VR = dict(view="north", pins=["Verona"], labels=False)
N_BG = dict(view="north", pins=["Bergamo"], labels=False)
N_GE = dict(view="north", pins=["Genova"], labels=False)
IT_2 = dict(view="north", pins=["Verona", "Bergamo"], labels=False)
IT_5 = dict(view="italy", pins=["Milano", "Verona", "Bologna", "Roma", "Napoli"], labels=False)

def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def MAPF(mapd, at, until):
    return dict(k="map", at=at, until=until, box=BIGMAP, **mapd)
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])
def QA(at, until, role, q, a, bg="blue"):
    return dict(k="people", at=at, until=until, box=FULL, people=[role, "office"],
                say=[dict(who=0, text=q, at=0.6, bg=bg), dict(who=1, text=a, at=3.5, bg="green")])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · سائق ديال الكاميو: الدليل", src=S_HOME, items=[
   PPL(0.2, "إلى ما زال ما مشترك", ["worker", "man"], [(0, "باغي نسوق الكاميو", 1.0, "gold"), (1, "شنو خاصني؟", 4.0, "blue")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="وعلاش هاد الفيديو اليوم بالضبط؟", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="big", text="2.500 €", sub="BONUS PATENTE · 80% · 18-35", at="وعلاش هاد الفيديو اليوم بالضبط؟", until="والطلب مفتوح حتى"),
   dict(k="calendar", at="والطلب مفتوح حتى", until="غادي نشرحوه مزيان", box=WIDE, day=31, month=12, sub="آخر أجل · ولا حتى تسالي الفلوس"),
   dict(k="text", text="مزروب؟ سير للفصل 05 · البونوس", at="غادي نشرحوه مزيان", until="شنو هوما هاد الوراق؟"),
   dict(k="hub", at="شنو هوما هاد الوراق؟", until="يعني البيرمي بوحدو", box=HUBB, center=["truck", "سائق الكاميو"],
        items=[["car", "PATENTE B", "blue"], ["license", "PATENTE C", "gold"], ["certificate", "CQC", "green"], ["stethoscope", "MEDICO", "red"]], gap=1.6),
   dict(k="warn", text="البيرمي بوحدو ما كيكفيش باش تخدم سائق", at="يعني البيرمي بوحدو", until="وفهاد الفيديو غادي نمشيو", y=600),
   MAPF(IT_2, "وفهاد الفيديو غادي نمشيو", "حمزة، عندو ربعة وعشرين"),
   *PAIR(N_VR, "حمزة، عندو ربعة وعشرين", "يوسف، عندو تمنية وتلاتين", "worker", "24 · PATENTE B", "gold"),
   *PAIR(N_BG, "يوسف، عندو تمنية وتلاتين", "وسعيد، عندو تلاتين", "man", "38 · باغي نبدل الخدمة", "blue"),
   *PAIR(MED_BMV, "وسعيد، عندو تلاتين", "والطريق ديال الفيديو", "farmer", "البيرمي المغربي ديال الكاميو", "green"),
   dict(k="cards", at="والطريق ديال الفيديو", until="الأرقام اللي غادي نعطيو", box=WIDE, cols=4,
        cards=[["license", "الأنواع والعمر", "02"], ["school", "الامتحانات", "03"], ["map-pin", "المغرب", "04"], ["coin-euro", "البونوس", "05"],
               ["users", "حالات خاصة", "06"], ["alert-triangle", "الأخطاء", "07"], ["phone", "سؤال وجواب", "08"], ["clipboard-check", "اللائحة", "09"]], gap=0.9),
   dict(k="warn", text="كل رقم فجوج مصادر · الأثمنة تقريبية · المشاريع ماشي قانون", at="الأرقام اللي غادي نعطيو", until="وقبل ما نبداو، فكرة مهمة", y=600),
   dict(k="icons", at="وقبل ما نبداو، فكرة مهمة", until="ولكن فيها حتى خدمة مطلوبة", box=ICB, cols=3, items=[
     ["scale", "المسؤولية", "gold"], ["clock", "ساعات طويلة", "blue"], ["road", "الطريق", "green"]], gap=1.2),
   dict(k="map", at="ولكن فيها حتى خدمة مطلوبة", until="وإلى كنتي كتعرف شي واحد", box=BIGMAP, **IT_5),
   PPL("وإلى كنتي كتعرف شي واحد", None, ["woman", "worker"], [(0, "صيفطو لشي واحد", 1.0, "green"), (1, "يلاه نبداو", 3.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · شكون يقدر، وشنو الأنواع", src=S_PAT, items=[
   dict(k="chapter", num="02", title="الأنواع والشروط", at=0.1, until="فإيطاليا كاينين تلاتة"),
   dict(k="cards", at="فإيطاليا كاينين تلاتة", until="اللول: سي واحد", box=WIDE, cols=3,
        cards=[["truck", "C1", "3,5 - 7,5 t"], ["truck", "C", "+ 3,5 t"], ["truck", "CE", "+ rimorchio"]], gap=1.0),
   dict(k="bars", at="اللول: سي واحد", until="التاني: البيرمي سي، للكاميو", box=BARB, bars=[
     ["الطوموبيل · B", 35, "3,5 t", "blue"], ["الكاميو المتوسط · C1", 75, "7,5 t", "gold"]]),
   dict(k="vs", at="التاني: البيرمي سي، للكاميو", until="التالت: سي إي", box=VSB,
        right=dict(title="PATENTE C", value="+ 3,5 t", sub="بلا حد", icon="truck", color="gold"),
        left=dict(title="RIMORCHIO", value="750 kg", sub="ماكسيموم", icon="truck", color="blue"), gap=3.0),
   dict(k="big", text="CE", sub="C + RIMORCHIO / SEMIRIMORCHIO · oltre 750 kg", at="التالت: سي إي", until="يعني إلى كنتي باغي تخدم فالتوصيل"),
   dict(k="vs", at="يعني إلى كنتي باغي تخدم فالتوصيل", until="الشرط اللول للكل", box=VSB,
        right=dict(title="المدينة", value="C1", sub="التوصيل", icon="building-store", color="green"),
        left=dict(title="الطريق الطويلة", value="CE", sub="بين المدن والدول", icon="road", color="gold"), gap=2.5),
   dict(k="steps", at="الشرط اللول للكل", until="الشرط التاني: العمر", box=MID, steps=[
     ["PATENTE B", "1"], ["PATENTE C", "2"], ["CQC", "3"]], gap=1.2, check_after=999),
   dict(k="vs", at="الشرط التاني: العمر", until="يعني الدري اللي عندو تمنطاش", box=VSB,
        right=dict(title="بلا CQC", value="21", sub="عام", icon="license", color="blue"),
        left=dict(title="مع CQC", value="18", sub="عام", icon="certificate", color="green"), gap=3.0),
   PPL("يعني الدري اللي عندو تمنطاش", "الشرط التالت: الصحة", ["student", "office"], [(0, "عندي 18 عام", 1.0, "gold"), (1, "إيه، مع CQC", 3.5, "green")]),
   dict(k="icons", at="الشرط التالت: الصحة", until="الشرط الرابع، وهو مهم لينا", box=ICB, cols=3, items=[
     ["stethoscope", "الشوفة", "blue"], ["heart", "السمع", "green"], ["clock", "ردة الفعل", "gold"]], gap=1.2),
   *PAIR(MED_VR, "الشرط الرابع، وهو مهم لينا", "دابا السي كيو سي. علاش كتطلب؟", "office", "PERMESSO ولا RICEVUTA", "blue"),
   dict(k="hub", at="دابا السي كيو سي. علاش كتطلب؟", until="والسي كيو سي ماشي بيرمي جديد", box=HUBB, center=["certificate", "CQC MERCI"],
        items=[["truck", "3,5 t", "gold"], ["briefcase", "سائق = ديما", "green"], ["percentage", "30% من الوقت", "blue"], ["clock", "5 anni", "red"]], gap=1.4),
   dict(k="big", text="95", sub="CODICE UNIONALE · فالبيرمي مع تاريخ النهاية", at="والسي كيو سي ماشي بيرمي جديد", until="نرجعو للناس ديالنا"),
   *PAIR(N_VR, "نرجعو للناس ديالنا", "يوسف عندو تمنية وتلاتين:", "worker", "نقدر نبدا دابا", "green"),
   *PAIR(N_BG, "يوسف عندو تمنية وتلاتين:", "وسعيد، القضية ديالو مختلفة", "man", "العمر ماشي مشكل", "gold"),
   MAPF(MAROC_BM, "وسعيد، القضية ديالو مختلفة", "وشحال كيدوم البيرمي سي؟"),
   dict(k="bars", at="وشحال كيدوم البيرمي سي؟", until="الخلاصة ديال هاد الفصل", box=BARB, bars=[
     ["حتى 65 عام", 100, "5 anni", "green"], ["من بعد 65", 40, "2 anni", "gold"]]),
   dict(k="rows", at="الخلاصة ديال هاد الفصل", until=None, y=260, gap=120, size=44, rows=[
     ("البيرمي بي من قبل", "PATENTE B", "الخلاصة ديال هاد الفصل"), ("العمر", "21 · 18 + CQC", "واحد وعشرين عام ولا تمنطاش"),
     ("فحص طبي قوي", "MEDICO", "فحص طبي قوي"), ("واجبة للسائق", "CQC", "والسي كيو سي واجبة")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق والطبيب والامتحانات", src=S_CQC, items=[
   dict(k="chapter", num="03", title="الامتحانات فإيطاليا", at=0.1, until="البيرمي سي كيتدار بجوج"),
   dict(k="vs", at="البيرمي سي كيتدار بجوج", until="الوراق اللي غالبا كيطلبو", box=VSB,
        right=dict(title="الأوطوسكويلا", value="100%", sub="أسهل", icon="school", color="green"),
        left=dict(title="PRIVATISTA", value="TEORIA", sub="أرخص شوية", icon="file-text", color="gold"), gap=3.0),
   dict(k="icons", at="الوراق اللي غالبا كيطلبو", until="ومن بعد كتخلص الرسوم", box=ICB, cols=3, items=[
     ["car", "PATENTE B", "blue"], ["id", "CARTA · PASSAPORTO", "gold"], ["file-text", "CODICE FISCALE", "green"],
     ["license", "PERMESSO", "blue"], ["stethoscope", "CERTIFICATO MEDICO", "red"], ["camera", "FOTO", "gold"]], gap=0.8),
   dict(k="text", text="طلب الحساب مكتوب · PREVENTIVO", at="ومن بعد كتخلص الرسوم", until="وقبل ما تختار الأوطوسكويلا"),
   dict(k="cards", at="وقبل ما تختار الأوطوسكويلا", until="من بعد كتاخد الفوليو روزا", box=WIDE, cols=3,
        cards=[["clock", "ساعات السياقة", "?"], ["school", "الامتحانات داخلين", "?"], ["coin-euro", "إلى عاودتي", "?"],
               ["certificate", "كورس CQC", "?"], ["check", "مشاركة فالبونوس", "?"]], gap=1.0),
   dict(k="big", text="FOGLIO ROSA", sub="باش تتعلم السياقة مع المدرب", at="من بعد كتاخد الفوليو روزا", until="الامتحانات جوج"),
   dict(k="steps", at="الامتحانات جوج", until="والامتحانات بالطليانية", box=MID, steps=[
     ["TEORIA", "1"], ["CONTROLLI", "2"], ["MANOVRE", "3"], ["GUIDA SU STRADA", "4"]], gap=1.4, check_after=999),
   PPL("والامتحانات بالطليانية", "دابا السي كيو سي. عندها", ["worker", "office"], [(0, "الامتحان بالعربية؟", 1.0, "gold"), (1, "لا · بالطليانية", 3.5, "blue")]),
   dict(k="bars", at="دابا السي كيو سي. عندها", until="شمن كورس كيناسبك", box=BARB, bars=[
     ["كورس عادي", 280, "280 h", "gold"], ["كورس مسرّع", 140, "140 h", "blue"]]),
   dict(k="text", text="280 h = 260 TEORIA + 20 GUIDA · 140 h = 130 + 10", at="شمن كورس كيناسبك", until="والامتحان ديال السي كيو سي"),
   dict(k="cards", at="والامتحان ديال السي كيو سي", until="ومعلومة مهمة: السي كيو سي", box=WIDE, cols=3,
        cards=[["clipboard-check", "70", "domande"], ["x", "7", "errori max"], ["calendar", "1 anno", "dal corso"]], gap=1.0),
   dict(k="vs", at="ومعلومة مهمة: السي كيو سي", until="نشوفو حمزة", box=VSB,
        right=dict(title="CQC", value="5 anni", sub="الصلاحية", icon="certificate", color="green"),
        left=dict(title="RINNOVO", value="35 h", sub="كورس بلا امتحان", icon="clock", color="gold"), gap=3.0),
   *PAIR(N_VR, "نشوفو حمزة", "وكل نهار كيكتب الكلمات", "worker", "C + CQC ففيرونا", "gold"),
   dict(k="icons", at="وكل نهار كيكتب الكلمات", until="وما تنساش: الأوطوسكويلا كتعطيك", box=ICB, cols=3, items=[
     ["truck", "CARICO", "gold"], ["tool", "FRENO", "blue"], ["clock", "TACHIGRAFO", "green"]], gap=1.2),
   PPL("وما تنساش: الأوطوسكويلا كتعطيك", "والمدة؟ ماشي أسبوع", ["woman", "worker"], [(0, "كل نهار شوية", 1.0, "green"), (1, "القراية فالدار", 3.0, "gold")]),
   dict(k="big", text="شهور", sub="ماشي أسابيع · نظم الوقت ديالك", at="والمدة؟ ماشي أسبوع", until="الخلاصة: البيرمي سي فيه"),
   dict(k="rows", at="الخلاصة: البيرمي سي فيه", until=None, y=260, gap=120, size=44, rows=[
     ("النظري والتطبيقي", "PATENTE C", "الخلاصة: البيرمي سي فيه"), ("كورس + امتحان", "CQC · 70", "والسي كيو سي فيها كورس"),
     ("التجديد كل 5 سنين", "35 h", "وكتجدد كل خمس سنين")]),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · البيرمي المغربي واللي جاي من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="04", title="البيرمي المغربي", at=0.1, until="هاد الفصل لسعيد"),
   *PAIR(MED_BMV, "هاد الفصل لسعيد", "الاتفاقية الجديدة بين إيطاليا", "farmer", "واش نبدل البيرمي ديال الكاميو؟", "gold"),
   dict(k="vs", at="الاتفاقية الجديدة بين إيطاليا", until="إذن شنو يدير سعيد؟", box=VSB,
        right=dict(title="كيتبدل", value="A · B", sub="الموطور والطوموبيل", icon="car", color="green"),
        left=dict(title="ما كيتبدلش", value="C · CE", sub="الكاميو", icon="truck", color="red"), gap=3.0),
   MAPF(MED_BM, "إذن شنو يدير سعيد؟", "وسعيد دار الريزيدينسا"),
   dict(k="calendar", at="وسعيد دار الريزيدينسا", until="ثانيا: يبدل البيرمي بي", box=WIDE, day=1, month=3, sub="2027 · آخر نهار بالبيرمي المغربي"),
   dict(k="big", text="65", sub="يوم باقيين لسعيد · 26/12/2026 → 1/3/2027", at="واليوم ستة وعشرين دجنبر", until="ثانيا: يبدل البيرمي بي"),
   dict(k="steps", at="ثانيا: يبدل البيرمي بي", until="والرسوم ديال الموتوريزاتسيوني", box=MID, steps=[
     ["أقل من 6 سنين", "1"], ["قبل الريزيدينسا", "2"], ["CONVERSIONE B", "3"]], gap=1.2, check_after=999),
   dict(k="big", text="42,20 €", sub="MOTORIZZAZIONE · بلا الطبيب", at="والرسوم ديال الموتوريزاتسيوني", until="والبيرمي المغربي الأصلي"),
   dict(k="icons", at="والبيرمي المغربي الأصلي", until="ثالثا: يدوز الامتحانات", box=ICB, cols=2, items=[
     ["world", "القنصلية", "green"], ["file-text", "الترجمة إلى طلبوها", "gold"]], gap=1.4),
   PPL("ثالثا: يدوز الامتحانات", "ولكن كاين باب مهم", ["farmer", "office"], [(0, "عندي التجربة", 1.0, "gold"), (1, "الامتحان خاصك تدوزو", 3.5, "blue")]),
   dict(k="hub", at="ولكن كاين باب مهم", until="يعني سعيد، إلى خدا", box=HUBB, center=["certificate", "CQC"],
        items=[["license", "PATENTE EXTRA UE", "gold"], ["id", "PERMESSO / RICEVUTA", "blue"], ["check", "CODICE 95", "green"], ["building-store", "AZIENDA IT", "red"]], gap=1.4),
   dict(k="steps", at="يعني سعيد، إلى خدا", until="واللي باقي فالمغرب", box=MID, steps=[
     ["CQC", "1"], ["PATENTE B IT", "2"], ["PATENTE C IT", "3"], ["قبل 1/3/2027", "4"]], gap=1.2, check_after=999),
   *PAIR(MED_BG, "واللي باقي فالمغرب", "وما تعطي حتى درهم", "office", "الشركة كتطلب · DECRETO FLUSSI", "blue"),
   dict(k="warn", text="كونطرا ولا نولا أوسطا بالفلوس = نصبة", at="وما تعطي حتى درهم", until="وحاجة أخرى: واش البيرمي", y=600),
   MAPF(MAROC_C, "وحاجة أخرى: واش البيرمي", "والخلاصة: البيرمي المغربي"),
   dict(k="rows", at="والخلاصة: البيرمي المغربي", until="إلى عجبك هاد الشرح", y=260, gap=120, size=44, rows=[
     ("الكاميو ما كيتبدلش", "C · CE", "والخلاصة: البيرمي المغربي"), ("عام واحد", "1 anno", "صالح عام واحد"),
     ("CQC هنا بالبيرميسو", "CQC", "والسي كيو سي تقدر")]),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · البونوس والثمن والتواريخ", src=S_BON, items=[
   dict(k="chapter", num="05", title="البونوس والثمن", at=0.1, until="نبداو بالثمن"),
   dict(k="bars", at="نبداو بالثمن", until="والسي كيو سي كتكلف غالبا", box=BARB, bars=[
     ["C · أوطوسكويلا", 1200, "≈ 1.200 €", "gold"], ["C · PRIVATISTA", 850, "≈ 850 €", "blue"]]),
   dict(k="big", text="≈ 3.700 €", sub="C 1.200 + CQC 2.500 · تقريبا", at="والسي كيو سي كتكلف غالبا", until="دابا البونوس"),
   dict(k="hub", at="دابا البونوس", until="لشكون؟ للي عندهم", box=HUBB, center=["coin-euro", "BONUS PATENTE"],
        items=[["percentage", "80%", "gold"], ["wallet", "MAX 2.500", "green"], ["building-bank", "MIT", "blue"], ["users", "18-35", "red"]], gap=1.4),
   PPL("لشكون؟ للي عندهم", "وعلى أشمن بيرمي؟", ["student", "worker"], [(0, "18 عام", 1.0, "green"), (1, "35 عام", 3.0, "gold")]),
   dict(k="cards", at="وعلى أشمن بيرمي؟", until="واش الأجانب داخلين؟", box=WIDE, cols=4,
        cards=[["truck", "C1 · C1E", "merci"], ["truck", "C · CE", "merci"], ["bus", "D", "persone"], ["certificate", "CQC", "si"]], gap=0.9),
   dict(k="vs", at="واش الأجانب داخلين؟", until="كيفاش؟ كتدخل للمنصة", box=VSB,
        right=dict(title="PERMESSO", value="OK", sub="الإقامة القانونية", icon="license", color="green"),
        left=dict(title="ISEE", value="NO", sub="بلا شرط ديال المدخول", icon="receipt-tax", color="blue"), gap=3.0),
   dict(k="steps", at="كيفاش؟ كتدخل للمنصة", until="ومن نهار التفعيل", box=MID, steps=[
     ["SPID / CIE", "1"], ["الطلب", "2"], ["BUONO", "3"], ["أوطوسكويلا · 60", "4"]], gap=1.3, check_after=999),
   dict(k="big", text="18", sub="شهر من التفعيل باش تكمل", at="ومن نهار التفعيل", until="الأجل: الطلبات تحلات"),
   dict(k="calendar", at="الأجل: الطلبات تحلات", until="والطلبات كتقبل بالترتيب", box=WIDE, day=17, month=12, sub="الطلبات من 17 حتى 31 دجنبر"),
   dict(k="warn", text="بالترتيب ديال الوصول · اللي سبق ياخد · ما تستناش", at="والطلبات كتقبل بالترتيب", until="وشنو خاصك توجد", y=600),
   dict(k="icons", at="وشنو خاصك توجد", until="والبونوس كيتعطى مرة وحدة", box=ICB, cols=4, items=[
     ["fingerprint", "SPID / CIE", "blue"], ["license", "PERMESSO", "green"], ["mail", "EMAIL", "gold"], ["school", "AUTOSCUOLA", "red"]], gap=0.9),
   dict(k="text", text="مرة وحدة · اللي خداه من قبل ما يعاودش", at="والبونوس كيتعطى مرة وحدة", until="الحساب ديال حمزة"),
   *PAIR(N_VR, "الحساب ديال حمزة", "ولكن الحد هو ألفين وخمس مية", "worker", "3.700 € × 80% = 2.960 €", "gold"),
   dict(k="vs", at="ولكن الحد هو ألفين وخمس مية", until="يعني البونوس نقص ليه", box=VSB,
        right=dict(title="BONUS", value="2.500 €", sub="الحد", icon="coin-euro", color="green"),
        left=dict(title="حمزة كيخلص", value="1.200 €", sub="بلاصة 3.700", icon="wallet", color="gold"), gap=3.0),
   dict(k="bars", at="يعني البونوس نقص ليه", until="ويوسف عندو تمنية وتلاتين عام: ما داخلش", box=BARB, bars=[
     ["3.000 € · BONUS", 2400, "2.400 €", "green"], ["3.000 € · نتا", 600, "600 €", "gold"]]),
   *PAIR(N_BG, "ويوسف عندو تمنية وتلاتين عام: ما داخلش", "والتواريخ ديال حمزة", "man", "38 · بلا بونوس", "red"),
   dict(k="steps", at="والتواريخ ديال حمزة", until="ورد البال: قبل ما تخلص", box=MID, steps=[
     ["28/12 · الطلب", "1"], ["26/2 · آخر تفعيل", "2"], ["15/1 · التفعيل", "3"], ["15/7/2028 · النهاية", "4"]], gap=1.3, check_after=999),
   dict(k="warn", text="سول الأوطوسكويلا قبل ما تخلص · خبي كل فاتورة", at="ورد البال: قبل ما تخلص", until=None, y=600),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة اللولى: عندك تمنطاش"),
   PPL("الحالة اللولى: عندك تمنطاش", "الحالة التانية: عندك البيرمي سي", ["student", "office"], [(0, "18 عام وسالات القراية", 1.0, "gold"), (1, "B · C · CQC", 3.5, "green")]),
   dict(k="vs", at="الحالة التانية: عندك البيرمي سي", until="الحالة التالتة: عندك البيرمي سي", box=VSB,
        right=dict(title="للحاجة ديالك", value="C", sub="بلا CQC", icon="truck", color="blue"),
        left=dict(title="كخدمة", value="C + CQC", sub="واجبة", icon="briefcase", color="gold"), gap=3.0),
   dict(k="steps", at="الحالة التالتة: عندك البيرمي سي", until="الحالة الرابعة: خدام فمخزن", box=MID, steps=[
     ["C", "1"], ["ESAME", "2"], ["CE", "3"]], gap=1.2, check_after=999),
   *PAIR(N_BG, "الحالة الرابعة: خدام فمخزن", "الحالة الخامسة: السي كيو سي سالات", "worker", "30% من الوقت؟", "gold"),
   dict(k="vs", at="الحالة الخامسة: السي كيو سي سالات", until="الحالة السادسة: كبرتي", box=VSB,
        right=dict(title="CQC سالات", value="STOP", sub="ما تسوقش كخدمة", icon="x", color="red"),
        left=dict(title="RINNOVO", value="35 h", sub="بدا قبل", icon="clock", color="green"), gap=3.0),
   dict(k="bars", at="الحالة السادسة: كبرتي", until="الحالة السابعة: البيرميسو ديالك", box=BARB, bars=[
     ["C", 50, "ogni 2 anni", "gold"], ["CE", 25, "ogni anno · 65-68", "red"]]),
   *PAIR(MED_VR, "الحالة السابعة: البيرميسو ديالك", "الحالة التامنة: المرا", "office", "RICEVUTA · 90 giorni prima", "blue"),
   PPL("الحالة التامنة: المرا", "الحالة التاسعة: المشاريع", ["hijab", "woman"], [(0, "باغية نخدم سائقة", 1.0, "gold"), (1, "نفس الشروط والبونوس", 3.5, "green")]),
   dict(k="warn", text="مشروع فالاستشارة · ماشي قانون · بلا CQC ما تسوقش كخدمة", at="الحالة التاسعة: المشاريع", until="الحالة العاشرة: يوسف", y=600),
   dict(k="steps", at="الحالة العاشرة: يوسف", until="والحالة الحداش: الشركة", box=MID, steps=[
     ["PATENTE C", "1"], ["CQC", "2"], ["مرحلة بمرحلة", "3"]], gap=1.2, check_after=999),
   *PAIR(N_GE, "والحالة الحداش: الشركة", "والحالة الطناش: سعيد", "man", "الشروط مكتوبة؟", "gold"),
   MAPF(MAROC_BM, "والحالة الطناش: سعيد", "إذن خاصو يبدا"),
   PPL("إذن خاصو يبدا", None, ["farmer", "office"], [(0, "نبدا دابا", 1.0, "green"), (1, "ماشي فالشهر الأخير", 3.0, "red")]),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير إلى وقع مشكل", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء", at=0.1, until="الخطأ اللول: تخلص الأوطوسكويلا"),
   dict(k="steps", at="الخطأ اللول: تخلص الأوطوسكويلا", until="الخطأ التاني: تختار", box=MID, steps=[
     ["BUONO", "1"], ["ATTIVAZIONE", "2"], ["PAGAMENTO", "3"]], gap=1.3, check_after=999),
   PPL("الخطأ التاني: تختار", "الخطأ التالت: تنسى", ["worker", "office"], [(0, "مشاركين فالبونوس؟", 1.0, "gold"), (1, "كتبها ليا", 3.5, "green")]),
   dict(k="big", text="60", sub="يوم باش تفعّل البون", at="الخطأ التالت: تنسى", until="الخطأ الرابع: تفوت"),
   dict(k="big", text="18", sub="شهر باش تكمل", at="الخطأ الرابع: تفوت", until="الخطأ الخامس: تسوق"),
   PPL("الخطأ الخامس: تسوق", "الخطأ السادس: تسوق بالبيرمي", ["man", "worker"], [(0, "سوق دابا ومن بعد نشوفو", 1.0, "red"), (1, "لا، خاصني السي كيو سي", 3.5, "green")]),
   *PAIR(MED_BMV, "الخطأ السادس: تسوق بالبيرمي", "الخطأ السابع: تصدق", "farmer", "سالا العام؟", "red"),
   dict(k="warn", text="السي كيو سي بلا كورس · بيرمي بلا امتحان · كونطرا بالفلوس: نصبة", at="الخطأ السابع: تصدق", until="الخطأ التامن: ما تخدمش", y=600),
   dict(k="icons", at="الخطأ التامن: ما تخدمش", until="الخطأ التاسع: الفحص", box=ICB, cols=3, items=[
     ["file-text", "ITALIANO", "blue"], ["tool", "MECCANICA", "gold"], ["truck", "CARICO", "green"]], gap=1.2),
   dict(k="icons", at="الخطأ التاسع: الفحص", until="الخطأ العاشر: البيرميسو", box=ICB, cols=2, items=[
     ["stethoscope", "الفحص فاللول", "green"], ["x", "ماشي فالخر", "red"]], gap=1.4),
   *PAIR(MED_VR, "الخطأ العاشر: البيرميسو", "الخطأ الحداش: ما تخبيش", "office", "RINNOVO 90 giorni prima", "gold"),
   dict(k="cards", at="الخطأ الحداش: ما تخبيش", until="الخطأ الطناش: تختار", box=WIDE, cols=4,
        cards=[["receipt", "FATTURA", "1"], ["coin-euro", "BUONO", "2"], ["certificate", "ATTESTATO", "3"], ["clipboard-check", "ESITO", "4"]], gap=0.9),
   dict(k="vs", at="الخطأ الطناش: تختار", until="دابا، شنو دير إلى وقع مشكل؟", box=VSB,
        right=dict(title="الرخيص", value="?", sub="ساعات قليلة", icon="trending-down", color="red"),
        left=dict(title="الثمن كامل", value="OK", sub="قارن كلشي", icon="calculator", color="green"), gap=3.0),
   dict(k="hub", at="دابا، شنو دير إلى وقع مشكل؟", until="والنصيحة الكبيرة", box=HUBB, center=["alert-triangle", "مشكل؟"],
        items=[["phone", "المنصة · السبب", "blue"], ["coin-euro", "طلب جديد", "gold"], ["school", "عاود الامتحان", "green"], ["building-bank", "الموتوريزاتسيوني", "red"]], gap=1.4),
   PPL("والنصيحة الكبيرة", "والخلاصة ديال هاد الفصل", ["woman", "office"], [(0, "طلب كلشي مكتوب", 1.0, "green"), (1, "سول قبل", 3.0, "gold")]),
   dict(k="rows", at="والخلاصة ديال هاد الفصل", until=None, y=260, gap=115, size=42, rows=[
     ("البونوس قبل الخلاص", "BUONO", "والخلاصة ديال هاد الفصل"), ("أوطوسكويلا مشاركة", "OK", "أوطوسكويلا مشاركة"),
     ("ستين يوم · تمنطاش شهر", "60 · 18", "ستين يوم وتمنطاش شهر"), ("بلا CQC ما كاين خدمة", "CQC", "بلا السي كيو سي ما كاين")]),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   QA("السؤال اللول", "السؤال التاني", "student", "عندي 19 عام؟", "إيه · مع CQC"),
   QA("السؤال التاني", "السؤال التالت", "farmer", "نبدل بيرمي الكاميو؟", "لا · غير A و B"),
   QA("السؤال التالت", "السؤال الرابع", "man", "عندي 36 عام؟", "البونوس حتى 35"),
   QA("السؤال الرابع", "السؤال الخامس", "worker", "الفلوس فالكونطو؟", "لا · البون للأوطوسكويلا"),
   QA("السؤال الخامس", "السؤال السادس", "student", "بيرميسو ديال الدراسة؟", "سول قبل"),
   QA("السؤال السادس", "السؤال السابع", "worker", "مرة فالسيمانة؟", "أقل من 30% · ممكن لا"),
   QA("السؤال السابع", "السؤال التامن", "man", "السي كيو سي سالات؟", "لا كخدمة"),
   QA("السؤال التامن", "السؤال التاسع", "hijab", "بالعربية؟", "لا · بالطليانية"),
   QA("السؤال التاسع", "السؤال العاشر", "elder", "شحال كلشي؟", "≈ 1.200 € + 2.000 €"),
   QA("السؤال العاشر", "السؤال الحداش", "student", "يبداو قبل؟", "مشروع · ماشي قانون"),
   QA("السؤال الحداش", "السؤال الطناش", "worker", "البونوس سالا؟", "تبع الموقع ديال الوزارة"),
   QA("السؤال الطناش", "السؤال التلطاش", "man", "السي كيو سي قبل؟", "الأوطوسكويلا كتنظم"),
   QA("السؤال التلطاش", "السؤال الربعطاش", "worker", "عندي البيرمي سي، والسي كيو سي؟", "إيه · داخلة"),
   QA("السؤال الربعطاش", "السؤال الخمسطاش", "hijab", "المرا ديالي؟", "نفس الشروط"),
   QA("السؤال الخمسطاش", "وإلى عندك سؤال آخر", "man", "كتصلح فأوروبا؟", "الكود 95 · سول تما"),
   dict(k="map", at="وإلى عندك سؤال آخر", until=None, box=BIGMAP, **MED_VR),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: تأكد من البيرمي بي"),
   dict(k="rows", at="واحد: تأكد من البيرمي بي", until="ستة: وجد الوراق", y=230, gap=115, size=42, rows=[
     ("البيرمي بي", "1", "واحد: تأكد من البيرمي بي"), ("العمر", "2", "جوج: حسب العمر"),
     ("طلب البونوس قبل 31/12", "3", "تلاتة: إلى كان عندك"), ("أوطوسكويلا + 60 يوم", "4", "ربعة: قلب على أوطوسكويلا"),
     ("الفحص الطبي", "5", "خمسة: دير الفحص")]),
   dict(k="rows", at="ستة: وجد الوراق", until="وزيد على هادي جوج نصائح", y=230, gap=115, size=42, rows=[
     ("الوراق", "6", "ستة: وجد الوراق"), ("الطليانية التقنية", "7", "سبعة: قرا النظري"),
     ("الامتحانات + CQC", "8", "تمنية: دوز الامتحانات"), ("CODICE 95", "9", "تسعود: تأكد"),
     ("التواريخ فالتيليفون", "10", "عشرة: حط فالتيليفون")]),
   PPL("وزيد على هادي جوج نصائح", "ونرجعو للتلاتة ديالنا", ["worker", "man"], [(0, "سول السائقين", 1.0, "gold"), (1, "ملف واحد للوراق", 3.5, "green")]),
   *PAIR(N_VR, "ونرجعو للتلاتة ديالنا", "يوسف فبيرغامو غادي يبدا", "worker", "1.200 € بلاصة 3.700", "green"),
   *PAIR(N_BG, "يوسف فبيرغامو غادي يبدا", "وسعيد من بني ملال", "man", "مرحلة بمرحلة", "gold"),
   *PAIR(MED_BMV, "وسعيد من بني ملال", "والأرقام اللي خاصك تحفظ", "farmer", "قبل 1/3/2027", "blue"),
   dict(k="cards", at="والأرقام اللي خاصك تحفظ", until="وإلى بغيتي ترجع لشي نقطة", box=WIDE, cols=4,
        cards=[["percentage", "80%", "bonus"], ["coin-euro", "2.500 €", "max"], ["users", "18-35", "anni"], ["calendar", "31/12", "domanda"],
               ["clock", "60", "giorni"], ["calendar", "18", "mesi"], ["clipboard-check", "70", "quiz CQC"], ["certificate", "35 h", "rinnovo"]], gap=0.8),
   dict(k="cards", at="وإلى بغيتي ترجع لشي نقطة", until="وتفكر: الأثمنة تقريبية", box=WIDE, cols=3,
        cards=[["license", "الأنواع", "02"], ["school", "الامتحانات", "03"], ["map-pin", "المغرب", "04"],
               ["coin-euro", "البونوس", "05"], ["users", "الحالات", "06"], ["alert-triangle", "الأخطاء", "07"]], gap=0.9),
   dict(k="warn", text="الأثمنة تقريبية · القواعد كتبدل · المشروع ماشي قانون", at="وتفكر: الأثمنة تقريبية", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="وقول لينا فالكومونتير", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("وقول لينا فالكومونتير", "وصيفط هاد الفيديو", ["worker", "hijab"], [(0, "أنا سائق", 1.5, "gold"), (1, "وأنا باغية نولي", 3.5, "blue")]),
   dict(k="map", at="وصيفط هاد الفيديو", until="محتوى إخباري", box=BIGMAP, **MED_VR),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية", at="محتوى إخباري", until=None, y=600),
 ]),
]

THUMB = dict(
  title=[("باغي تسوق الكاميو؟", GOLD), "البيرمي سي والسي كيو سي", "البونوس حتى 31 دجنبر"],
  num="2.500 €", numsub="البونوس · من 18 حتى 35 عام",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
