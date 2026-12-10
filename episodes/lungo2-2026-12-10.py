import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-10-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-10-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-10-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · Money.it IVIE/IVAFE 2026 · Fiscomania · Fiscoinvestimenti"
S_REQ = "Money.it IVIE 2026 · Fiscoinvestimenti 30/10/2026 · Fiscomania (IVIE, conti esteri) · LeggeInChiaro · calcoli nostri"
S_IT = "Money.it IVAFE 2026 (quadro W nel 730) · Fiscal Focus 2026 · Partitaiva.it (quadro RW)"
S_MA = "Fiscoinvestimenti · Fiscomania · PartitaIva.it (base: costo dall'atto) · LeggeInChiaro (successioni)"
S_PASSI = "Money.it · Fiscomania · PartitaIva.it (1,06%, 200 €, mesi, F24 4041/4044/4045) · calcoli nostri"
S_CASI = "Edotto · LeggeInChiaro · Fiscomania (IRPEF e affitto) · Convenzione Italia-Marocco (Dahir 1-83-98)"
S_ERR = "FiscoeTasse (RW, ravvedimento) · QuiFinanza 2025 (sanzioni RW) · PartitaIva.it"
S_QA = "Fonti dei capitoli 02-07 · Money.it · Fiscomania · Fiscoinvestimenti · LeggeInChiaro"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_TT = dict(view="med", hl=["ITA", "MAR"], route=["Tanger", "Torino", "plane"], pins=["Tanger", "Torino"], labels=False)
MED_NB = dict(view="med", hl=["ITA", "MAR"], route=["Nador", "Bologna", "plane"], pins=["Nador", "Bologna"], labels=False)
MED_BB = dict(view="med", hl=["ITA", "MAR"], route=["Beni Mellal", "Bergamo", "plane"], pins=["Beni Mellal", "Bergamo"], labels=False)
MED_AT = dict(view="med", hl=["ITA", "MAR"], route=["Agadir", "Torino", "plane"], pins=["Agadir", "Torino"], labels=False)
MED_CM = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Milano", "plane"], pins=["Casablanca", "Milano"], labels=False)
MAROC = dict(view="maroc", hl=["MAR"], pins=["Tanger", "Agadir"], labels=False)
MAROC_N = dict(view="maroc", hl=["MAR"], pins=["Nador"], labels=False)
MAROC_B = dict(view="maroc", hl=["MAR"], pins=["Beni Mellal"], labels=False)
MAROC_M = dict(view="maroc", hl=["MAR"], pins=["Marrakech"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_BG = dict(view="north", pins=["Bergamo"], labels=False)
N_3 = dict(view="north", pins=["Torino", "Bologna", "Bergamo"], labels=False)
IT_3 = dict(view="italy", pins=["Torino", "Bologna", "Napoli"], labels=False)

RW_ROWS = ["CODICE STATO ESTERO", "QUOTA DI POSSESSO", "VALORE", "MESI", "CREDITO D'IMPOSTA", "IVIE DOVUTA"]
RW_TAGS = ["06 · STATO", "05 · QUOTA", "04 · VALORE", "03 · MESI", "02 · CREDITO", "01 · IVIE"]
def RW(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="QUADRO RW / W · IMMOBILE ESTERO", rows=RW_ROWS,
                focus=focus, tag=RW_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · دار ولا كونطو فالمغرب؟", src=S_HOME, items=[
   PPL(0.2, "وغادي نجاوبو بالأرقام", ["man", "hijab"], [(0, "عندي دار فالبلاد", 1.0, "blue"), (1, "واش نصرح بيها هنا؟", 4.5, "gold")]),
   dict(k="head", text="الدار والكونطو فالمغرب", at="وغادي نجاوبو بالأرقام", until="إلى ما زال ما مشترك", sub="Immobili e conti all'estero · IVIE · IVAFE"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الموضوع", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="map", at="علاش هاد الموضوع", until="والقانون الإيطالي واضح", box=BIGMAP, **MED_CM),
   dict(k="text", text="ساكن فإيطاليا = كتصرح باللي عندك برا", at="والقانون الإيطالي واضح", until="فهاد الفيديو غادي"),
   dict(k="hub", at="فهاد الفيديو غادي", until="وغادي نحسبو الأرقام", box=HUBB, center=["receipt-tax", "التصريح"],
        items=[["home", "الإيفي", "green"], ["building-bank", "الإيفافي", "gold"], ["file-text", "الجدول", "blue"], ["key", "الكرا", "red"]], gap=2.5),
   dict(k="map", at="وغادي نحسبو الأرقام", until="الحالة الأولى: رشيد", box=BIGMAP, **N_3),
   *PAIR(MED_TT, "الحالة الأولى: رشيد", "الحالة التانية: فاطمة", "man", "رشيد · شقة فطنجة", "green"),
   *PAIR(MED_NB, "الحالة التانية: فاطمة", "الحالة التالتة: يوسف", "hijab", "فاطمة · الربع فالناظور", "blue"),
   *PAIR(MED_BB, "الحالة التالتة: يوسف", "والحالة الرابعة: خديجة", "worker", "يوسف · دار صغيرة", "gold"),
   dict(k="cards", at="والحالة الرابعة: خديجة", until="الطريق بالمختصر", box=WIDE, cols=2,
        cards=[["wallet", "خديجة", "conto piccolo"], ["building-bank", "حميد", "conto più grande"]], gap=3.0),
   dict(k="steps", at="الطريق بالمختصر", until="وشي حاجة مهمة من الأول", box=MID, steps=[
     ["شنو عندك برا", "1"], ["الوراق والقيمة", "2"], ["الحساب", "3"], ["التصريح", "4"], ["الخلاص", "5"]], gap=2.5, check_after=999),
   dict(k="warn", text="ماشي باش نخوفو · بزاف ما كيخلصو والو", at="وشي حاجة مهمة من الأول", until="وقبل ما نبداو", y=600),
   dict(k="cards", at="وقبل ما نبداو", until="التالتة: سيفي", box=WIDE, cols=2,
        cards=[["alert-triangle", "محتوى إخباري", "non consulenza fiscale"], ["calendar", "قواعد دابا", "possono cambiare"]], gap=3.0),
   PPL("التالتة: سيفي", None, ["girl", "man"], [(0, "سيفي الفيديو", 0.8, "green"), (1, "صيفطو للعائلة", 3.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · شكون كيصرح وشنو", src=S_REQ, items=[
   dict(k="chapter", num="02", title="شكون كيصرح وشنو", at=0.1, until="الشرط الأول هو الإقامة"),
   *PAIR(N_TO, "الشرط الأول هو الإقامة", "دابا شنو هي هاد الممتلكات", "office", "الريزيدينسا فإيطاليا", "blue"),
   dict(k="cards", at="دابا شنو هي هاد الممتلكات", until="نبداو بالدار", box=WIDE, cols=2,
        cards=[["home", "العقار", "casa · terreno · quota"], ["building-bank", "الفلوس", "conti · prodotti"]], gap=4.0),
   dict(k="big", text="1,06%", sub="الإيفي فالعام · من 2024", at="نبداو بالدار", until="ولكن كاين واحد الحد"),
   dict(k="vs", at="ولكن كاين واحد الحد", until="وشي حاجة أخرى: الدار الرئيسية", box=VSB,
        right=dict(title="الضريبة حتى", value="200 €", sub="ما كتخلصش", icon="check", color="green"),
        left=dict(title="القيمة تقريبا تحت", value="18.900 €", sub="حسابنا", icon="calculator", color="gold"), gap=5.0),
   PPL("وشي حاجة أخرى: الدار الرئيسية", "دابا الكونطو. الضريبة", ["man", "office"], [(0, "الدار ديالي!", 1.0, "blue"), (1, "ساكن فإيطاليا", 4.0, "red")]),
   dict(k="big", text="34,20 €", sub="الإيفافي فالعام · على كل كونطو", at="دابا الكونطو. الضريبة", until="وكاين حد آخر"),
   dict(k="rows", at="وكاين حد آخر", until="ونطبقو على خديجة", y=230, gap=130, size=44, rows=[
     ("المعدل فوق", "5.000 €", "وهنا الخبر الزوين"),
     ("القيمة القصوى فوق", "15.000 €", "وكاين حد آخر"),
   ]),
   *PAIR(MAROC, "ونطبقو على خديجة", "حميد عندو كونطو", "woman", "خديجة: والو", "green"),
   dict(k="bars", at="حميد عندو كونطو", until="وعلى المنتوجات المالية", box=BARB,
        bars=[["خديجة", 3000, "3.000", "green"], ["الحد", 5000, "5.000", "gold"], ["حميد", 8000, "8.000", "red"]]),
   dict(k="text", text="0,2% · على المنتوجات المالية الأخرى", at="وعلى المنتوجات المالية", until="وباش يكون واضح"),
   dict(k="vs", at="وباش يكون واضح", until=None, box=VSB,
        right=dict(title="التصريح", value="الجدول", sub="dichiarare", icon="file-text", color="blue"),
        left=dict(title="الخلاص", value="الضريبة", sub="pagare", icon="coin-euro", color="gold"), gap=3.0),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · فين كتصرح فإيطاليا", src=S_IT, items=[
   dict(k="chapter", num="03", title="فين كتصرح فإيطاليا", at=0.1, until="كاين جوج ديال الطرق"),
   dict(k="vs", at="كاين جوج ديال الطرق", until="والتوقيت:", box=VSB,
        right=dict(title="730", value="QUADRO W", sub="من 2024", icon="file-text", color="green"),
        left=dict(title="REDDITI PF", value="QUADRO RW", sub="الكومرشاليستا", icon="file-certificate", color="blue"), gap=5.0),
   dict(k="calendar", at="والتوقيت:", until="دابا الوراق ديال إيطاليا", box=WIDE, day=30, month=9, sub="السبعمية وتلاتين · عادة"),
   dict(k="icons", at="دابا الوراق ديال إيطاليا", until="ونصيحة: قول للكاف", box=ICB, cols=4,
        items=[["id", "الكارطا", "blue"], ["file-text", "التصريح", "gold"], ["receipt", "الإف 24", "green"], ["users", "الشريك", "red"]], gap=3.0),
   PPL("ونصيحة: قول للكاف", "وشكون يعاونك", ["man", "clerk"], [(0, "عندي دار فطنجة", 1.0, "blue"), (1, "مزيان قلتيها", 4.0, "green")]),
   dict(k="cards", at="وشكون يعاونك", until="دابا، باش تعرف", box=WIDE, cols=2,
        cards=[["users", "الكاف", "730 semplice"], ["briefcase", "الكومرشاليستا", "casi complessi"]], gap=3.0),
   dict(k="head", text="كيفاش تقرا الجدول", at="دابا، باش تعرف", until="الخانة الأولى", sub="Quadro RW / W · immobile estero"),
   RW(0, "الخانة الأولى", "الخانة التانية"),
   RW(1, "الخانة التانية", "الخانة التالتة"),
   RW(2, "الخانة التالتة", "الخانة الرابعة"),
   RW(3, "الخانة الرابعة", "الخانة الخامسة"),
   RW(4, "الخانة الخامسة", "والخانة السادسة"),
   RW(5, "والخانة السادسة", "وعلاش كنقولو"),
   dict(k="icons", at="وعلاش كنقولو", until="وفين كتلقى", box=ICB, cols=3,
        items=[["world", "البلاد", "blue"], ["percentage", "الحصة", "gold"], ["coin-euro", "القيمة", "green"]], gap=2.0),
   dict(k="cards", at="وفين كتلقى", until="ورشيد فطورينو", box=WIDE, cols=2,
        cards=[["file-text", "نسخة الكاف", "copia dichiarazione"], ["world", "السيت ديال الضرائب", "SPID"]], gap=2.5),
   *PAIR(MED_TT, "ورشيد فطورينو", None, "man", "جبت العقد", "green"),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الوراق ديال المغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="الوراق ديال المغرب", at=0.1, until="القاعدة الأولى بسيطة"),
   dict(k="vs", at="القاعدة الأولى بسيطة", until="الورقة الأولى من المغرب", box=VSB,
        right=dict(title="الأول", value="العقد", sub="costo d'acquisto", icon="file-text", color="green"),
        left=dict(title="إلى ما كانش", value="السوق", sub="valore di mercato", icon="scale", color="gold"), gap=5.0),
   *PAIR(MAROC, "الورقة الأولى من المغرب", "وإلى عندك شهادة الملكية", "office", "الموثق ولا العدول", "gold"),
   dict(k="icons", at="وإلى عندك شهادة الملكية", until="الورقة التانية: إلى بنيتي", box=ICB, cols=3,
        items=[["file-certificate", "شهادة الملكية", "blue"], ["user", "الاسم", "gold"], ["percentage", "الحصة", "green"]], gap=2.0),
   dict(k="hub", at="الورقة التانية: إلى بنيتي", until="الورقة التالتة: الورث", box=HUBB, center=["home", "البني"],
        items=[["receipt", "الفاتورات", "gold"], ["tool", "السلعة", "blue"], ["file-text", "العقد", "green"], ["coin-euro", "التكلفة", "red"]], gap=1.5),
   *PAIR(MED_NB, "الورقة التالتة: الورث", "الورقة الرابعة: الكونطو", "hijab", "الإراثة + القيمة", "blue"),
   dict(k="cards", at="الورقة الرابعة: الكونطو", until="الورقة الخامسة", box=WIDE, cols=3,
        cards=[["chart-bar", "المعدل", "giacenza media"], ["calendar", "آخر العام", "31/12"], ["trending-up", "القصوى", "valore massimo"]], gap=2.5),
   dict(k="icons", at="الورقة الخامسة", until="ونصيحة: قبل ما تخلص", box=ICB, cols=2,
        items=[["key", "عقد الكرا", "gold"], ["receipt-tax", "وصلات الضريبة", "blue"]], gap=2.0),
   PPL("ونصيحة: قبل ما تخلص", "ويوسف فبني ملال", ["man", "office"], [(0, "نترجم كلشي؟", 1.0, "blue"), (1, "سول قبل", 4.0, "gold")]),
   *PAIR(MED_BB, "ويوسف فبني ملال", "وحاجة مهمة على الوراق", "worker", "15.000 أورو فالعقد", "gold"),
   dict(k="cards", at="وحاجة مهمة على الوراق", until="ونصيحة أخرى: ملي تمشي", box=WIDE, cols=2,
        cards=[["home", "نسخة فالدار", "copia cartacea"], ["phone", "نسخة فالتيليفون", "foto · PDF"]], gap=2.5),
   dict(k="map", at="ونصيحة أخرى: ملي تمشي", until="وعلى الكونطو: إلى كان", box=BIGMAP, **MED_CM),
   dict(k="vs", at="وعلى الكونطو: إلى كان", until="إلى عجبك هاد الشرح", box=VSB,
        right=dict(title="كونطو بجوج", value="50%", sub="الحصة ديالك", icon="users", color="blue"),
        left=dict(title="كونطو بوحدك", value="100%", sub="", icon="user", color="gold"), gap=3.0),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الحساب والخلاص", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الحساب والخلاص", at=0.1, until="الخطوة الأولى: القيمة"),
   *PAIR(MED_TT, "الخطوة الأولى: القيمة", "الخطوة التانية: النسبة", "man", "60.000 أورو فالعقد", "blue"),
   dict(k="big", text="636 €", sub="60.000 × 1,06%", at="الخطوة التانية: النسبة", until="الخطوة التالتة: الحصة"),
   dict(k="calendar", at="الخطوة التالتة: الحصة", until="يعني نص الضريبة", box=WIDE, day=10, month=7, sub="15 يوم ولا كثر = شهر كامل"),
   dict(k="bars", at="يعني نص الضريبة", until="دابا فاطمة", box=BARB,
        bars=[["6 شهور", 318, "318 €", "gold"], ["العام كامل", 636, "636 €", "green"], ["فالشهر", 53, "53 €", "blue"]]),
   *PAIR(MED_NB, "دابا فاطمة", "ويوسف. الدار فبني ملال", "hijab", "212 أورو فالعام", "blue"),
   dict(k="vs", at="ويوسف. الدار فبني ملال", until="الخطوة الرابعة: الكريدي", box=VSB,
        right=dict(title="الضريبة المحسوبة", value="159 €", sub="15.000 × 1,06%", icon="calculator", color="gold"),
        left=dict(title="كيخلص", value="0 €", sub="تحت 200", icon="check", color="green"), gap=4.0),
   PPL("الخطوة الرابعة: الكريدي", "الخطوة الخامسة: الخلاص", ["man", "office"], [(0, "خلصت فالمغرب", 1.0, "blue"), (1, "جيب الوصل", 4.0, "gold")]),
   dict(k="calendar", at="الخطوة الخامسة: الخلاص", until="وكتخلص بالإف", box=WIDE, day=30, month=6, sub="الباقي + الدفعة الأولى · والتانية 30 نونبر"),
   dict(k="rows", at="وكتخلص بالإف", until="وإلى درتي السبعمية", y=230, gap=120, size=44, rows=[
     ("الباقي", "4041", "وكتخلص بالإف"),
     ("الدفعة الأولى", "4044", "واحد للدفعة الأولى"),
     ("الدفعة التانية", "4045", "وواحد للدفعة التانية"),
   ]),
   PPL("وإلى درتي السبعمية", "دابا الإيفافي ديال حميد", ["worker", "clerk"], [(0, "مع الخلصة؟", 1.0, "blue"), (1, "نشوفو الحالة", 3.5, "green")]),
   *PAIR(MED_CM, "دابا الإيفافي ديال حميد", "وشحال كيكلف هادشي", "man", "34,20 أورو فالعام", "gold"),
   dict(k="cards", at="وشحال كيكلف هادشي", until="ونجمعو الأرقام", box=WIDE, cols=2,
        cards=[["users", "الكاف", "chiedi il prezzo"], ["briefcase", "الكومرشاليستا", "confronta"]], gap=2.0),
   dict(k="bars", at="ونجمعو الأرقام", until="وهادشي علاش خاص", box=BARB,
        bars=[["رشيد", 636, "636 €", "red"], ["فاطمة", 212, "212 €", "gold"], ["حميد", 34.2, "34,20 €", "blue"], ["يوسف", 0, "0 €", "green"], ["خديجة", 0, "0 €", "green"]]),
   dict(k="warn", text="غلطة صغيرة كتعاود كل عام · راجع مع الكاف", at="وهادشي علاش خاص", until=None, y=600),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة الأولى: الدار مكرية"),
   *PAIR(MED_AT, "الحالة الأولى: الدار مكرية", "هنا جوج ديال الحوايج", "woman", "نادية · شقة فأكادير", "gold"),
   dict(k="cards", at="هنا جوج ديال الحوايج", until="وشي حاجة مهمة: إلى كانت", box=WIDE, cols=3,
        cards=[["home", "الإيفي", "resta"], ["key", "الكرا", "reddito in Italia"], ["scale", "الاتفاقية", "Italia-Marocco"]], gap=3.0),
   dict(k="vs", at="وشي حاجة مهمة: إلى كانت", until="الحالة التانية: الدار بجوج", box=VSB,
        right=dict(title="ما مكرياش", value="الإيفي", sub="بلا ضريبة على الدخل", icon="home", color="green"),
        left=dict(title="مكرية", value="+ الكرا", sub="فالتصريح", icon="key", color="gold"), gap=4.0),
   PPL("الحالة التانية: الدار بجوج", "الحالة التالتة: الورث", ["man", "hijab"], [(0, "النص ديالي", 1.0, "blue"), (1, "والنص ديالي", 3.0, "gold")]),
   dict(k="map", at="الحالة التالتة: الورث", until="الحالة الرابعة: بعتي", box=BIGMAP, **MED_NB),
   dict(k="text", text="بعتي فوسط العام = غير الشهور اللي كانت عندك", at="الحالة الرابعة: بعتي", until="الحالة الخامسة: الواليدين"),
   dict(k="icons", at="الحالة الخامسة: الواليدين", until="الحالة السادسة: الأرض", box=ICB, cols=2,
        items=[["heart", "الهبة", "gold"], ["file-text", "العقد المسجل", "blue"]], gap=2.0),
   *PAIR(MAROC_B, "الحالة السادسة: الأرض", "الحالة السابعة: رجعتي", "worker", "الأرض حتى هي عقار", "gold"),
   *PAIR(MED_CM, "الحالة السابعة: رجعتي", "الحالة التامنة: الإيزي", "elder", "رجعت للبلاد", "blue"),
   dict(k="hub", at="الحالة التامنة: الإيزي", until="الحالة التاسعة: الكونطو", box=HUBB, center=["file-text", "الإيزي"],
        items=[["home", "الدار فالمغرب", "gold"], ["building-bank", "الكونطو", "blue"], ["users", "العائلة", "green"], ["coin-euro", "الدخل", "red"]], gap=1.5),
   PPL("الحالة التاسعة: الكونطو", "الحالة العاشرة: الفلوس", ["elder", "man"], [(0, "عاوني فالبنكا", 1.0, "gold"), (1, "سول الكاف", 4.0, "blue")]),
   dict(k="vs", at="الحالة العاشرة: الفلوس", until="وفي جميع الحالات", box=VSB,
        right=dict(title="للواليدين", value="ديالهم", sub="ماشي ديالك", icon="heart", color="green"),
        left=dict(title="لكونطو باسمك", value="ديالك", sub="كيتصرح", icon="building-bank", color="gold"), gap=4.0),
   dict(k="text", text="اللي باسمك · بالحصة · بالشهور", at="وفي جميع الحالات", until="وشي حاجة أخيرة فهاد الفصل"),
   PPL("وشي حاجة أخيرة فهاد الفصل", None, ["woman", "clerk"], [(0, "كتبت الحالة ديالي", 1.0, "blue"), (1, "مزيان، نبداو", 4.0, "green")]),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء والتصليح", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء والتصليح", at=0.1, until="الخطأ الأول"),
   PPL("الخطأ الأول", "الخطأ التاني", ["man", "office"], [(0, "الدار فالمغرب!", 1.0, "red"), (1, "ساكن هنا = تصرح", 3.5, "green")]),
   dict(k="steps", at="الخطأ التاني", until="الخطأ الخامس", box=MID, steps=[
     ["قيمة من الراس", "2"], ["نسيان الحصة", "3"], ["نسيان الشهور", "4"]], gap=4.5, check_after=999, bad=True),
   *PAIR(N_BO, "الخطأ الخامس", "الخطأ السادس", "hijab", "قلت غير الخلصة", "red"),
   *PAIR(MED_AT, "الخطأ السادس", "الخطأ السابع", "woman", "الكرا ما تصرحش", "red"),
   dict(k="bars", at="الخطأ السابع", until="الخطأ التامن", box=BARB,
        bars=[["الحد", 15000, "15.000", "gold"], ["نهار واحد", 20000, "20.000", "red"]]),
   dict(k="steps", at="الخطأ التامن", until="دابا، إلى ما صرحتيش", box=MID, steps=[
     ["خلصت تحت 200", "8"], ["العقد عند الوالدة", "9"], ["الفيسبوك", "10"], ["كيمسح الماضي", "11"]], gap=4.0, check_after=999, bad=True),
   PPL("دابا، إلى ما صرحتيش", "وشحال هي الغرامة", ["man", "office"], [(0, "ما صرحتش!", 1.0, "red"), (1, "صلح بوحدك", 4.0, "green")]),
   dict(k="rows", at="وشحال هي الغرامة", until="إذن الطريق هي هادي", y=230, gap=130, size=44, rows=[
     ("الجدول ما تصرحش", "3% - 15%", "وشحال هي الغرامة"),
     ("التصريح فتسعين يوم من بعد الأجل", "258 €", "فتسعين يوم"),
   ]),
   dict(k="steps", at="إذن الطريق هي هادي", until="وإلى جاتك شي رسالة", box=MID, steps=[
     ["جمع الوراق", "1"], ["الكومرشاليستا", "2"], ["التصريح المصحح", "3"], ["الإف 24 + الوصلات", "4"]], gap=4.0, check_after=999),
   dict(k="hub", at="وإلى جاتك شي رسالة", until="والقاعدة الذهبية", box=HUBB, center=["mail", "الرسالة"],
        items=[["briefcase", "الكومرشاليستا", "blue"], ["clock", "الآجال قصيرة", "red"], ["file-text", "الوراق", "green"]], gap=1.5),
   dict(k="cards", at="والقاعدة الذهبية", until=None, box=WIDE, cols=3,
        cards=[["home", "البيع", "vendita"], ["coin-euro", "الفلوس لإيطاليا", "trasferimenti"], ["building-bank", "الكريدي", "mutuo"]], gap=4.0),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من سعيد"),
   *PAIR(MAROC_N, "السؤال الأول، من سعيد", "السؤال التاني، من لطيفة", "man", "10.000 أورو: والو", "green"),
   PPL("السؤال التاني، من لطيفة", "السؤال التالت، من مصطفى", ["woman", "office"], [(0, "باسم الواليد", 1.0, "blue"), (1, "ديالو، ماشي ديالك", 4.0, "gold")]),
   dict(k="bars", at="السؤال التالت، من مصطفى", until="السؤال الرابع، من نعيمة", box=BARB,
        bars=[["مصطفى", 2000, "2.000", "green"], ["الحد", 5000, "5.000", "gold"]]),
   *PAIR(MED_TT, "السؤال الرابع، من نعيمة", "السؤال الخامس، من عبد الله", "hijab", "شهر فالصيف: لا", "red"),
   PPL("السؤال الخامس، من عبد الله", "السؤال السادس، من زينب", ["elder", "clerk"], [(0, "شريت بالدرهم", 1.0, "blue"), (1, "جيب العقد", 4.0, "green")]),
   dict(k="vs", at="السؤال السادس، من زينب", until="السؤال السابع، من كريم", box=VSB,
        right=dict(title="730", value="QUADRO W", sub="من 2024", icon="file-text", color="green"),
        left=dict(title="ولا", value="REDDITI", sub="حسب الحالة", icon="file-certificate", color="blue"), gap=3.5),
   *PAIR(MAROC_M, "السؤال السابع، من كريم", "السؤال التامن، من حسناء", "man", "شقة مكرية فمراكش", "gold"),
   PPL("السؤال التامن، من حسناء", "السؤال التاسع، من إبراهيم", ["hijab", "office"], [(0, "ما عمري صرحت", 1.0, "red"), (1, "دابا، ماشي من بعد", 4.0, "green")]),
   *PAIR(MAROC_B, "السؤال التاسع، من إبراهيم", "السؤال العاشر، من سلمى", "worker", "الأرض: عقار", "gold"),
   dict(k="hub", at="السؤال العاشر، من سلمى", until="السؤال الحادي عشر", box=HUBB, center=["file-text", "الإيزي"],
        items=[["home", "الدار", "gold"], ["building-bank", "الكونطو", "blue"], ["world", "المغرب", "green"]], gap=1.5),
   PPL("السؤال الحادي عشر", "السؤال التاني عشر", ["man", "clerk"], [(0, "الدار طايحة", 1.0, "blue"), (1, "القيمة فالعقد", 4.0, "gold")]),
   dict(k="cards", at="السؤال التاني عشر", until="وتذكير صغير", box=WIDE, cols=2,
        cards=[["building-bank", "شهادة البنكا", "media · massimo"], ["coin-euro", "للأورو", "conversione"]], gap=3.0),
   dict(k="warn", text="الأجوبة عامة · الحالة ديالك كيشوفها الكاف", at="وتذكير صغير", until="وإلى عندك سؤال آخر", y=600),
   PPL("وإلى عندك سؤال آخر", None, ["girl", "man"], [(0, "كتب فالكومونتير", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: عرف شنو عندك"),
   dict(k="rows", at="واحد: عرف شنو عندك", until="ستة: شوف واش", y=210, gap=110, size=42, rows=[
     ("شنو عندك برا", "1", "واحد: عرف شنو"),
     ("الحصة ديالك", "2", "جوج: عرف الحصة"),
     ("العقد والوراق", "3", "تلاتة: جيب العقد"),
     ("الكشف ديال البنكا", "4", "ربعة: اطلب"),
     ("قول للكاف", "5", "خمسة: قول"),
   ]),
   dict(k="rows", at="ستة: شوف واش", until="وزيد على هادشي", y=210, gap=110, size=42, rows=[
     ("الضريبة ديال الدار", "6", "ستة: شوف"),
     ("المعدل والقيمة القصوى", "7", "سبعة: شوف"),
     ("الكرا", "8", "تمنية: إلى"),
     ("الخلاص فالوقت", "9", "تسعة: خلص"),
     ("نسخة من كلشي", "10", "عشرة: خلي"),
   ]),
   dict(k="calendar", at="وزيد على هادشي", until="ونعاودو الحالات", box=WIDE, day=30, month=11, sub="و30 يونيو · سجلهم فالتيليفون"),
   dict(k="map", at="ونعاودو الحالات", until="رشيد فطورينو، الشقة", box=BIGMAP, **N_3),
   *PAIR(MED_TT, "رشيد فطورينو، الشقة", "فاطمة فبولونيا، الربع", "man", "636 أورو فالعام", "red"),
   *PAIR(MED_NB, "فاطمة فبولونيا، الربع", "يوسف فبيرغامو، الدار", "hijab", "212 أورو", "gold"),
   *PAIR(MED_BB, "يوسف فبيرغامو، الدار", "وربعة ديال النصائح", "worker", "والو", "green"),
   dict(k="steps", at="وربعة ديال النصائح", until="وتذكر بلي القواعد", box=MID, steps=[
     ["ما تخافش", "1"], ["ما تسمعش للقهوة", "2"], ["حسب قبل ما تشري", "3"], ["الكومرشاليستا", "4"]], gap=4.0, check_after=999),
   dict(k="warn", text="القواعد كتبدل · تأكد مع الكاف", at="وتذكر بلي القواعد", until="ونتا، واش عندك", y=600),
   PPL("ونتا، واش عندك", "سيفي هاد الفيديو", ["man", "hijab"], [(0, "إيه", 2.0, "green"), (1, "لا", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وابوني فالقناة", ["girl", "woman"], [(0, "صيفطو للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وابوني فالقناة", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("عندك دار فالمغرب؟", (236, 196, 96)), "الإيفي والكونطو فإيطاليا", "شحال كتخلص وكيفاش تصرح"],
  num="200 €", numsub="الحد ديال الضريبة على الدار",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
