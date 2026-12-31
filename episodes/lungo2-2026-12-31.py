import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-31-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-31-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-31-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = []
for _c in CUTS:
    _cut(*_c)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · contratto di lavoro · persone di fantasia · calcoli nostri"
S_TERM = "D.Lgs. 81/2015: InformazioneFiscale 9/2/2026 · Money.it 1/7/2026 · TiConsiglio agg. 26/12/2026 · PMI.it 24/12/2026 (CdM 22/12, non ancora in GU)"
S_DOC = "Ministero del Lavoro «Informazioni sui contratti di lavoro» (30 giorni) · Edotto (D.Lgs. 104/2022) · copia 5 giorni: TiConsiglio + FiscoeTasse"
S_PROVA = "Periodo di prova: art. 7 D.Lgs. 104/2022 + L. 203/2024 · ECNews 7/1/2025 agg. 16/1/2026 · FiscoeTasse 4/5/2025 · QuiFinanza 10/4/2025 · Money.it 29/4/2026"
S_MAR = "Permesso e durata: art. 5 TUI (Brocardi, Assolombarda) · contratto di soggiorno 15 giorni: Min. Lavoro circ. 7185/2026, Edotto · UNILAV modello Q: Randstad, Money.it"
S_PT = "Part-time: FiscoeTasse 1/9/2026 · LeggeInChiaro 20/6/2026 · Fiscoinvestimenti 17/9/2026 · UNILAV: TiConsiglio 13/6/2026 · Randstad 27/3/2025"
S_ERR = "Proroghe, prosecuzione di fatto (20% / 40%, 30 / 50 giorni), impugnazione 180 giorni: Money.it · TiConsiglio · FiscoeTasse"
S_QA = "Fonti dei capitoli 02-07 · persone di fantasia"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860); DOCB = (560, 190, 1360, 880)

MED_CA = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Milano", "plane"], pins=["Milano", "Casablanca"], labels=False)
MAROC = dict(view="med", hl=["ITA", "MAR"], pins=["Casablanca"], labels=False)
N_BG = dict(view="north", pins=["Bergamo"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_VR = dict(view="north", pins=["Verona"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
IT_6 = dict(view="north", pins=["Torino", "Bologna", "Verona"], labels=False)

def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def MAPF(mapd, at, until):
    return dict(k="map", at=at, until=until, box=BIGMAP, **mapd)
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])
def QA(at, until, role, q, a, bg="blue"):
    return dict(k="people", at=at, until=until, box=FULL, people=[role, "clerk"],
                say=[dict(who=0, text=q, at=0.6, bg=bg), dict(who=1, text=a, at=3.5, bg="green")])
def BARS(at, until, bars):
    return dict(k="bars", at=at, until=until, box=BARB, bars=bars)
def VS(at, until, r, l, gap=2.0):
    return dict(k="vs", at=at, until=until, box=VSB, right=r, left=l, gap=gap)
def SIDE(title, value, sub, icon, color):
    return dict(title=title, value=value, sub=sub, icon=icon, color=color)
def ICONS(at, until, items, cols=None, gap=1.0):
    return dict(k="icons", at=at, until=until, box=ICB, cols=cols or len(items), items=items, gap=gap)
KINDS = [["briefcase", "دايمة", "INDETERMINATO"], ["calendar", "محدودة", "DETERMINATO"], ["clock", "نص الوقت", "PART-TIME"]]
def KC(at, until, focus, gap=0.1):
    return dict(k="cards", at=at, until=until, box=WIDE, cols=3, focus=focus, focus_at=0.3, cards=KINDS, gap=gap)
C_ROWS = ["PARTI · SEDE", "DATA DI INIZIO", "TIPO E DURATA", "LIVELLO · MANSIONI", "CCNL APPLICATO",
          "RETRIBUZIONE", "ORARIO", "PERIODO DI PROVA", "FERIE", "PREAVVISO"]
DOCB2 = (460, 130, 1460, 900)
def CON(at, until, focus, tag, done=(), warn=()):
    pg = 0 if focus is None else focus // 5
    rows = C_ROWS[pg * 5:(pg + 1) * 5]
    lf = None if focus is None else focus % 5
    ld = [d - pg * 5 for d in done if pg * 5 <= d < (pg + 1) * 5]
    return dict(k="doc", at=at, until=until, box=DOCB2, title=f"CONTRATTO DI LAVORO · {pg + 1}/2", rows=rows,
                focus=lf, tag=tag, done=ld, warn=list(warn), doc_at=0.4)

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · الكونطرا ديال الخدمة: الدليل", src=S_HOME, items=[
   PPL(0.2, "إلى ما زال ما مشترك", ["worker", "office"], [(0, "شنو فيها الكونطرا؟", 1.0, "gold"), (1, "CONTRATTO", 4.0, "blue")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الموضوع اليوم", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="calendar", at="علاش هاد الموضوع اليوم", until="وحيت بزاف ديال الناس", box=WIDE, day=31, month=12, sub="آخر أجل · الأسباب فالكونطرا المحدودة"),
   PPL("وحيت بزاف ديال الناس", "عطيني نعرفك بالناس", ["man", "clerk"], [(0, "وقعت بلا ما نقرا", 0.8, "red"), (1, "الكونطرا سالات", 3.0, "gold")]),
   MAPF(IT_6, "عطيني نعرفك بالناس", "يوسف فبيرغامو، خدام"),
   *PAIR(N_BG, "يوسف فبيرغامو، خدام", "خديجة فبولونيا، كتخدم", "worker", "الكونطرا ديال عام", "gold"),
   *PAIR(N_BO, "خديجة فبولونيا، كتخدم", "رشيد فتورينو، بدا", "hijab", "نص الوقت", "blue"),
   *PAIR(N_TO, "رشيد فتورينو، بدا", "سلمى فبريشيا، الكونطرا", "office", "فترة التجربة", "green"),
   *PAIR(N_BS, "سلمى فبريشيا، الكونطرا", "حميد ففيرونا، عرضو", "woman", "التمديد الخامس؟", "red"),
   *PAIR(N_VR, "حميد ففيرونا، عرضو", "وكريم فميلانو، كيعاون", "man", "بلا كونطرا؟", "red"),
   MAPF(MED_CA, "وكريم فميلانو، كيعاون", "الطريق ديال الفيديو"),
   dict(k="cards", at="الطريق ديال الفيديو", until="قبل ما نبداو، جوج", box=WIDE, cols=4,
        cards=[["calendar", "الأنواع", "02"], ["file-text", "القراية", "03"], ["clock", "التجربة", "04"], ["map-pin", "المغرب", "05"],
               ["users", "نص الوقت", "06"], ["alert-triangle", "الأخطاء", "07"], ["phone", "سؤال وجواب", "08"], ["check", "اللائحة", "09"]], gap=0.9),
   VS("قبل ما نبداو، جوج", "والتانية: الكونطرا الجماعي", SIDE("الدولة", "PUBBLICO", "قواعد أخرى", "building-bank", "red"), SIDE("القطاع الخاص", "PRIVATO", "هاد الفيديو", "briefcase", "green"), gap=2.5),
   dict(k="text", text="CCNL · الكونطرا الجماعي ديال القطاع", at="والتانية: الكونطرا الجماعي", until="والسؤال اللي كيطرحو", y=520, size=60),
   PPL("والسؤال اللي كيطرحو", "الأرقام اللي غادي نعطيو", ["man", "clerk"], [(0, "الكونطرا كتشرا؟", 1.0, "red"), (1, "لا · نصبة", 3.5, "green")]),
   dict(k="warn", text="كل رقم فجوج مصادر · الأشخاص من الخيال · ماشي استشارة قانونية", at="الأرقام اللي غادي نعطيو", until="وبما أن اليوم آخر نهار", y=600),
   dict(k="text", text="عام سعيد · 2027", at="وبما أن اليوم آخر نهار", until="وإلى كنتي كتعرف شي واحد", y=520, size=72),
   PPL("وإلى كنتي كتعرف شي واحد", None, ["woman", "worker"], [(0, "صيفطو لشي واحد", 1.0, "green"), (1, "يلاه نبداو", 3.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الأنواع والكونطرا المحدودة", src=S_TERM, items=[
   dict(k="chapter", num="02", title="الأنواع والكونطرا المحدودة", at=0.1, until="فإيطاليا كاينين جوج"),
   KC("فإيطاليا كاينين جوج", "دابا الكونطرا المحدودة", 0, gap=0.8),
   KC("دابا الكونطرا المحدودة", "القاعدة اللولة: المعلم", 1),
   dict(k="big", text="12", sub="شهر · بلا سبب", at="القاعدة اللولة: المعلم", until="القاعدة التانية: إلى بغا"),
   BARS("القاعدة التانية: إلى بغا", "وشنو هي الأسباب المقبولة؟", [["بلا سبب", 50, "12", "green"], ["مع السبب", 100, "24", "gold"]]),
   ICONS("وشنو هي الأسباب المقبولة؟", "وهنا الأجل اللي قلنا عليه", [["file-text", "CCNL", "blue"], ["users", "التعويض", "green"], ["tool", "تقني · تنظيمي", "gold"]], gap=2.0),
   dict(k="calendar", at="وهنا الأجل اللي قلنا عليه", until="الحكومة وافقت فمجلس الوزراء", box=WIDE, day=31, month=12, sub="آخر نهار للسبب التالت · القانون اليوم"),
   VS("الحكومة وافقت فمجلس الوزراء", "القاعدة التالتة: التمديد", SIDE("المرسوم", "2027", "ما زال ما تنشرش", "file-text", "gold"), SIDE("القانون دابا", "31/12/2026", "", "scale", "blue"), gap=2.5),
   dict(k="big", text="4", sub="تمديدات · على الأكثر", at="القاعدة التالتة: التمديد", until="إلى دار التمديد الخامس"),
   dict(k="warn", text="التمديد الخامس = الكونطرا كتولي دايمة", at="إلى دار التمديد الخامس", until="القاعدة الرابعة: التجديد", y=600),
   VS("القاعدة الرابعة: التجديد", "مثال: كونطرا ديال خمسة", SIDE("أكثر من 6 شهور", "20", "يوم بيناتهم", "calendar", "gold"), SIDE("6 شهور ولا أقل", "10", "أيام بيناتهم", "calendar", "green"), gap=2.5),
   dict(k="steps", at="مثال: كونطرا ديال خمسة", until="القاعدة الخامسة: التاريخ", box=MID, steps=[
     ["سالات", "31/3"], ["10 أيام", "1-10/4"], ["الجديدة", "11/4"]], gap=2.0, check_after=999),
   dict(k="text", text="TERMINE SCRITTO · بلا تاريخ مكتوب = دايمة", at="القاعدة الخامسة: التاريخ", until="والقاعدة السادسة، اللي ناس", y=520, size=56),
   PPL("والقاعدة السادسة، اللي ناس", "يوسف فبيرغامو، الكونطرا ديالو عام", ["worker", "clerk"], [(0, "عندي الأولوية؟", 0.8, "gold"), (1, "كتابة · 6 شهور", 3.5, "green")]),
   *PAIR(N_BG, "يوسف فبيرغامو، الكونطرا ديالو عام", "والخيار التاني هو الأحسن", "worker", "خاصو سبب مكتوب", "gold"),
   dict(k="hub", at="والخيار التاني هو الأحسن", until=None, box=HUBB, center=["briefcase", "INDETERMINATO"],
        items=[["shield-check", "الاستقرار", "green"], ["id", "البيرميسو", "gold"], ["building-bank", "البنكا", "blue"], ["users", "العائلة", "red"]], gap=1.0),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · كيفاش تقرا الكونطرا سطر بسطر", src=S_DOC, items=[
   dict(k="chapter", num="03", title="كيفاش تقرا الكونطرا", at=0.1, until="القانون الإيطالي كيفرض"),
   ICONS("القانون الإيطالي كيفرض", "وحسب وزارة الشغل", [["file-text", "الكونطرا", "gold"], ["mail", "رسالة التوظيف", "blue"], ["receipt", "UNILAV", "green"]], gap=1.5),
   VS("وحسب وزارة الشغل", "شد الورقة ديالك فيدك", SIDE("المحدودة · النسخة", "5", "أيام ديال الخدمة", "calendar", "gold"), SIDE("المعلومات", "30", "يوم", "calendar", "blue"), gap=3.5),
   CON("شد الورقة ديالك فيدك", "الخانة اللولة: الأطراف", None, "10 · الخانات"),
   CON("الخانة اللولة: الأطراف", "الخانة التانية: التاريخ", 0, "01 · PARTI"),
   CON("الخانة التانية: التاريخ", "الخانة التالتة: النوع", 1, "02 · INIZIO", done=[0]),
   CON("الخانة التالتة: النوع", "الخانة الرابعة: المستوى", 2, "03 · DURATA", done=[0, 1]),
   CON("الخانة الرابعة: المستوى", "الخانة الخامسة: الكونطرا", 3, "04 · LIVELLO", done=[0, 1, 2]),
   CON("الخانة الخامسة: الكونطرا", "الخانة السادسة: الخلصة", 4, "05 · CCNL", done=[0, 1, 2, 3]),
   CON("الخانة السادسة: الخلصة", "الخانة السابعة: السوايع", 5, "06 · LORDO", done=[0, 1, 2, 3, 4]),
   CON("الخانة السابعة: السوايع", "الخانة التامنة: التجربة", 6, "07 · ORARIO", done=[0, 1, 2, 3, 4, 5]),
   CON("الخانة التامنة: التجربة", "الخانة التاسعة: العطلة", 7, "08 · PROVA", done=[0, 1, 2, 3, 4, 5, 6]),
   CON("الخانة التاسعة: العطلة", "والخانة العاشرة: البريافيزو", 8, "09 · FERIE", done=[0, 1, 2, 3, 4, 5, 6, 7]),
   CON("والخانة العاشرة: البريافيزو", "ونصيحة: الكونطرا كتقدر", 9, "10 · PREAVVISO", done=[0, 1, 2, 3, 4, 5, 6, 7, 8]),
   PPL("ونصيحة: الكونطرا كتقدر", "ونصيحة أخرى: ما توقع", ["worker", "clerk"], [(0, "فين الأرقام؟", 0.8, "gold"), (1, "فالـ CCNL", 3.0, "blue")]),
   dict(k="warn", text="ما توقع حتى ورقة خاوية · الاستقالة غير أونلاين", at="ونصيحة أخرى: ما توقع", until="والكونطرا مكتوبة بالطليانية", y=600),
   PPL("والكونطرا مكتوبة بالطليانية", "ونصيحة على المستوى", ["hijab", "woman"], [(0, "ما فهمتش هاد الكلمة", 0.8, "gold"), (1, "خدي الوقت ديالك", 3.0, "green")]),
   BARS("ونصيحة على المستوى", "وإلى ما عطاوكش هاد المعلومات", [["المستوى فالكونطرا", 70, "LIVELLO 5", "red"], ["الخدمة بصح", 100, "LIVELLO 3", "green"]]),
   dict(k="hub", at="وإلى ما عطاوكش هاد المعلومات", until=None, box=HUBB, center=["file-text", "CONTRATTO"],
        items=[["mail", "طلب كتابة", "gold"], ["users", "النقابة", "green"], ["building-bank", "الباترونا", "blue"], ["scale", "CCNL", "red"]], gap=1.0),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · فترة التجربة", src=S_PROVA, items=[
   dict(k="chapter", num="04", title="فترة التجربة", at=0.1, until="فترة التجربة هي الأيام"),
   PPL("فترة التجربة هي الأيام", "القاعدة اللولة: كتابة", ["office", "clerk"], [(0, "واش كنصلح؟", 0.8, "gold"), (1, "PERIODO DI PROVA", 3.0, "blue")]),
   dict(k="steps", at="القاعدة اللولة: كتابة", until="القاعدة التانية: المدة", box=MID, steps=[
     ["مكتوبة", "1"], ["موقعة", "2"], ["قبل البداية", "3"], ["فيها الخدمة", "4"]], gap=2.5, check_after=999),
   dict(k="big", text="6", sub="شهور · على الأكثر", at="القاعدة التانية: المدة", until="القاعدة التالتة، وهادي جديدة"),
   dict(k="text", text="نهار واحد على كل 15 يوم ديال الكونطرا", at="القاعدة التالتة، وهادي جديدة", until="وإلى كانت الكونطرا ستة شهور", y=520, size=64),
   VS("وإلى كانت الكونطرا ستة شهور", "نحسبو مع بعض", SIDE("6 حتى 12 شهر", "30", "يوم على الأكثر", "calendar", "gold"), SIDE("حتى 6 شهور", "2 - 15", "يوم", "calendar", "green"), gap=1.5),
   BARS("نحسبو مع بعض", "القاعدة الرابعة: إلى جددو", [["4 شهور", 33, "8", "green"], ["6 شهور", 50, "12", "gold"], ["10 شهور", 83, "20", "blue"], ["12 شهر", 100, "24", "red"]]),
   VS("القاعدة الرابعة: إلى جددو", "القاعدة الخامسة: إلى مرضتي", SIDE("التجديد", "0", "تجربة جديدة", "x", "red"), SIDE("المرة اللولة", "PROVA", "مرة وحدة", "check", "green"), gap=2.0),
   ICONS("القاعدة الخامسة: إلى مرضتي", "القاعدة السادسة، وهادي اللي", [["stethoscope", "المرض", "blue"], ["helmet", "الحادثة", "gold"], ["heart", "الولادة", "green"]], gap=1.5),
   *PAIR(N_TO, "القاعدة السادسة، وهادي اللي", "ولكن ماشي كلشي مسموح", "office", "يقدر يطردني؟", "red"),
   PPL("ولكن ماشي كلشي مسموح", "ونقطة مهمة على النازبي", ["office", "clerk"], [(0, "ما عطانيش الفرصة", 0.8, "red"), (1, "النقابة · المحامي", 3.0, "green")]),
   VS("ونقطة مهمة على النازبي", "وفاش كتدوز التجربة بنجاح", SIDE("المعلم حبس", "؟", "سول الباترونا", "briefcase", "gold"), SIDE("خرجتي بإرادتك", "NO NASPI", "عادة", "x", "red"), gap=2.5),
   dict(k="hub", at="وفاش كتدوز التجربة بنجاح", until="رشيد فتورينو، الكونطرا", box=HUBB, center=["clock", "PROVA"],
        items=[["wallet", "الخلصة", "gold"], ["calendar", "العطلة", "blue"], ["coin-euro", "التريديتشيزيما", "green"], ["pig-money", "TFR", "red"]], gap=0.8),
   *PAIR(N_TO, "رشيد فتورينو، الكونطرا", "وإلى كانت ما موقعاش", "office", "موقعة قبل البداية", "green"),
   dict(k="warn", text="بلا توقيع قبل البداية = التجربة ما عندها حتى قيمة", at="وإلى كانت ما موقعاش", until=None, y=600),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · المغرب والبيرميسو والكونطرا ديال الإقامة", src=S_MAR, items=[
   dict(k="chapter", num="05", title="المغرب والبيرميسو", at=0.1, until="هادا هو الجزء اللي كيهم"),
   ICONS("هادا هو الجزء اللي كيهم", "نبداو بكريم فميلانو", [["file-text", "الكونطرا", "gold"], ["id", "البيرميسو", "green"]], gap=2.0),
   *PAIR(MED_CA, "نبداو بكريم فميلانو", "فهاد الطريق، المعلم", "man", "ولد عمي جاي", "gold"),
   dict(k="steps", at="فهاد الطريق، المعلم", until="وملي كيدخل ولد عمو", box=MID, steps=[
     ["المعلم", "DOMANDA"], ["النولا أوسطا", "NULLA OSTA"], ["الفيزا", "CONSOLATO"]], gap=2.5, check_after=999),
   dict(k="big", text="15", sub="يوم من الدخول · CONTRATTO DI SOGGIORNO", at="وملي كيدخل ولد عمو", until="وهنا تحذير كبير"),
   PPL("وهنا تحذير كبير", "دابا شنو العلاقة", ["man", "worker"], [(0, "عطيني 2.000 أورو", 0.8, "red"), (1, "لا · نصبة", 3.0, "green")]),
   VS("دابا شنو العلاقة", "ومن بعد، فالتجديد", SIDE("كونطرا دايمة", "2", "سنين على الأكثر", "briefcase", "green"), SIDE("كونطرا محدودة", "1", "عام على الأكثر", "calendar", "gold"), gap=3.0),
   dict(k="big", text="3", sub="سنين · التجديد مع الكونطرا الدايمة", at="ومن بعد، فالتجديد", until="يوسف فبيرغامو، الكونطرا ديالو عام، إذن"),
   *PAIR(N_BG, "يوسف فبيرغامو، الكونطرا ديالو عام، إذن", "نحسبو: إلى البيرميسو", "worker", "التجديد 90 يوم قبل", "gold"),
   dict(k="calendar", at="نحسبو: إلى البيرميسو", until="وإلى بدل المعلم", box=WIDE, day=20, month=1, sub="آخر أجل · البيرميسو كيسالي 20/4/2027"),
   ICONS("وإلى بدل المعلم", "وإلى سالات الكونطرا وما لقيتيش", [["briefcase", "معلم جديد", "gold"], ["receipt", "مصرح", "green"]], gap=1.5),
   dict(k="text", text="ATTESA OCCUPAZIONE · على الأقل عام", at="وإلى سالات الكونطرا وما لقيتيش", until="وحاجة أخرى: ملي كيدخلك", y=520, size=60),
   dict(k="icons", at="وحاجة أخرى: ملي كيدخلك", until="وإلى كنتي باغي تجيب المرا", box=ICB, cols=3, items=[
     ["id", "الرقم", "gold"], ["file-certificate", "النوع", "blue"], ["calendar", "SCADENZA", "red"]], gap=1.2),
   PPL("وإلى كنتي باغي تجيب المرا", "وشنو مع الوراق ديال المغرب؟", ["woman", "child"], [(0, "التجمع العائلي", 0.8, "gold"), (1, "الكونطرا + الدخل", 3.0, "green")]),
   MAPF(MAROC, "وشنو مع الوراق ديال المغرب؟", "ونحسبو المدة ديال كريم"),
   dict(k="steps", at="ونحسبو المدة ديال كريم", until="إلى عجبك هاد الشرح", box=MID, steps=[
     ["الدخول", "10/3"], ["+ 15 يوم", "15"], ["التوقيع", "25/3"]], gap=2.0, check_after=999),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · نص الوقت والتصريح ديال المعلم", src=S_PT, items=[
   dict(k="chapter", num="06", title="نص الوقت والتصريح", at=0.1, until="نبداو بخديجة فبولونيا"),
   *PAIR(N_BO, "نبداو بخديجة فبولونيا", "علاش هادشي مهم؟", "hijab", "20 ساعة فالسيمانة", "blue"),
   PPL("علاش هادشي مهم؟", "وكاينين تلاتة ديال الأنواع", ["hijab", "clerk"], [(0, "بدلو ليا السوايع", 0.8, "red"), (1, "شوفي الكونطرا", 3.0, "green")]),
   dict(k="cards", at="وكاينين تلاتة ديال الأنواع", until="دابا السوايع الزايدة", box=WIDE, cols=3,
        cards=[["clock", "الأفقي", "ORIZZONTALE"], ["calendar", "العمودي", "VERTICALE"], ["users", "المخلط", "MISTO"]], gap=1.2),
   BARS("دابا السوايع الزايدة", "وكاينين البنود المرنة", [["الكونطرا", 50, "20", "blue"], ["الإضافية", 100, "40", "gold"]]),
   dict(k="text", text="CLAUSOLE ELASTICHE · مكتوبة وموقعة", at="وكاينين البنود المرنة", until="والخلصة فنص الوقت", y=520, size=60),
   VS("والخلصة فنص الوقت", "إذن خديجة، إلى كيطلبو", SIDE("20 ساعة", "½", "نص الخلصة", "clock", "gold"), SIDE("40 ساعة", "100%", "الخلصة الكاملة", "briefcase", "green"), gap=2.5),
   PPL("إذن خديجة، إلى كيطلبو", "وإلى بغات ترجع", ["hijab", "woman"], [(0, "ما عندي حتى بند", 0.8, "gold"), (1, "تقدري ترفضي", 3.0, "green")]),
   ICONS("وإلى بغات ترجع", "ودابا التصريح", [["trending-up", "الأولوية", "green"], ["briefcase", "جوج خدمات", "gold"]], gap=2.0),
   dict(k="hub", at="ودابا التصريح", until="مثال: إلى غادي تبدا", box=HUBB, center=["receipt", "UNILAV"],
        items=[["briefcase", "المعلم", "gold"], ["world", "أونلاين", "blue"], ["clock", "النهار اللي قبل", "red"], ["user", "النسخة ليك", "green"]], gap=1.0),
   dict(k="calendar", at="مثال: إلى غادي تبدا", until="والمعلم اللي ما صيفطش", box=WIDE, day=14, month="قبل 24:00", sub="الخدمة كتبدا نهار 15"),
   dict(k="big", text="100 - 500 €", sub="الخطية على المعلم · على كل خدام", at="والمعلم اللي ما صيفطش", until="وبالنسبة للخدامة فالديور"),
   ICONS("وبالنسبة للخدامة فالديور", "وهنا حميد ففيرونا", [["home", "البادانتي", "gold"], ["building-bank", "الإينبس", "blue"]], gap=1.5),
   *PAIR(N_VR, "وهنا حميد ففيرونا", "هادا خطأ كبير", "man", "من بعد الوراق؟", "red"),
   dict(k="icons", at="هادا خطأ كبير", until="الخدمة كتبدا من نهار التصريح", box=ICB, cols=4, items=[
     ["file-text", "الدليل", "red"], ["coin-euro", "الكوطيزاسيون", "red"], ["helmet", "الحادثة", "red"], ["id", "البيرميسو", "red"]], gap=0.9),
   dict(k="warn", text="بلا تصريح = بلا حماية", at="الخدمة كتبدا من نهار التصريح", until=None, y=600),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الحالات الخاصة والأخطاء", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الحالات والأخطاء", at=0.1, until="نبداو بسلمى فبريشيا"),
   *PAIR(N_BS, "نبداو بسلمى فبريشيا", "يعني إلى سلمى عندها", "woman", "المرة الخامسة؟", "red"),
   dict(k="steps", at="يعني إلى سلمى عندها", until="الحالة التانية: الكونطرا سالات", box=MID, steps=[
     ["التمديد اللول", "PROROGA"], ["التاني", "PROROGA"], ["التالت", "PROROGA"], ["الرابع", "PROROGA"], ["الخامس", "INDETERMINATO"]], gap=0.8, check_after=999),
   PPL("الحالة التانية: الكونطرا سالات", "القانون كيقول: فالعشرة", ["worker", "clerk"], [(0, "سالات وباقي خدام", 0.8, "gold"), (1, "زيادة فالخلصة", 3.0, "green")]),
   BARS("القانون كيقول: فالعشرة", "وإلى بقيتي خدام تلاتين", [["1 - 10 أيام", 50, "20%", "gold"], ["من بعد", 100, "40%", "green"]]),
   VS("وإلى بقيتي خدام تلاتين", "نحسبو مثال", SIDE("الكونطرات الأخرى", "50", "يوم", "calendar", "gold"), SIDE("أقل من 6 شهور", "30", "يوم", "calendar", "green"), gap=3.0),
   dict(k="rows", at="نحسبو مثال", until="الحالة التالتة: التاريخ", y=260, gap=120, size=46, rows=[
     ("الخلصة فالنهار", "100 €", "نحسبو مثال"), ("1 - 10 · كل نهار", "+ 20 €", "فالعشرة اللولين"), ("10 أيام", "200 €", "يعني ميتين أورو"), ("من بعد · كل نهار", "+ 40 €", "ومن بعد كل نهار")]),
   ICONS("الحالة التالتة: التاريخ", "ولكن هادشي ما كيوقعش", [["file-text", "بلا تاريخ", "red"], ["calendar", "عام بلا سبب", "red"], ["clock", "أكثر من 24", "red"]], gap=1.5),
   dict(k="big", text="180", sub="يوم · الطعن كتابة", at="ولكن هادشي ما كيوقعش", until="الحالة الرابعة: الأربعة"),
   PPL("الحالة الرابعة: الأربعة", "وحاجة أخرى: القانون كيمنع", ["office", "clerk"], [(0, "سالاو 24 شهر", 0.8, "gold"), (1, "12 شهر · المفتشية", 3.0, "blue")]),
   dict(k="text", text="ممنوع: الكونطرا المحدودة باش تعوض الإضراب", at="وحاجة أخرى: القانون كيمنع", until="الحالة الخامسة: الخدمة", y=520, size=56),
   ICONS("الحالة الخامسة: الخدمة", "ودابا الأخطاء", [["tractor", "الفلاحة", "green"], ["luggage", "السياحة", "gold"]], gap=1.5),
   dict(k="cards", at="ودابا الأخطاء", until="وإلى وقع المشكل؟", box=WIDE, cols=5,
        cards=[["file-text", "بلا قراية", "01"], ["receipt", "بلا نسخة", "02"], ["clock", "تجربة بالفم", "03"], ["alert-triangle", "بلا تصريح", "04"], ["cash", "تخلص", "05"],
               ["trending-up", "الأولوية", "06"], ["calendar", "180 يوم", "07"], ["chart-bar", "المستوى", "08"], ["scale", "CCNL", "09"], ["x", "الاستقالة", "10"]], gap=1.6),
   PPL("وإلى وقع المشكل؟", None, ["worker", "clerk"], [(0, "جمعت الوراق", 0.8, "gold"), (1, "النقابة · المفتشية", 3.0, "green")]),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   QA("السؤال اللول", "السؤال التاني", "worker", "التجديد بالفم؟", "لا · مكتوب"),
   QA("السؤال التاني", "السؤال التالت", "man", "عام + 6 شهور؟", "إيه · مع السبب"),
   QA("السؤال التالت", "السؤال الرابع", "office", "الأجل ديال اليوم؟", "2027 · إلى تنشر"),
   QA("السؤال الرابع", "السؤال الخامس", "woman", "مرضت فالتجربة", "كتطول"),
   QA("السؤال الخامس", "السؤال السادس", "worker", "تجربة جديدة؟", "لا · نفس الخدمة", "red"),
   QA("السؤال السادس", "السؤال السابع", "hijab", "السوايع بالواتساب", "بلا بند · ترفضي"),
   QA("السؤال السابع", "السؤال التامن", "man", "ورقة صغيرة؟", "طلب كلشي كتابة"),
   QA("السؤال التامن", "السؤال التاسع", "man", "البيرميسو كيسالي", "الكونطرا · 90 يوم"),
   QA("السؤال التاسع", "السؤال العاشر", "woman", "جوج معلمين؟", "إيه · نص الوقت"),
   QA("السؤال العاشر", "السؤال الحادي عشر", "elder", "2.000 أورو للكونطرا؟", "لا · نصبة", "red"),
   QA("السؤال الحادي عشر", "السؤال التناش", "worker", "النازبي؟", "عادة إيه"),
   QA("السؤال التناش", "السؤال التلطاش", "man", "استقالة بلا تاريخ؟", "لا · أونلاين", "red"),
   QA("السؤال التلطاش", "السؤال الربعطاش", "office", "صرح بيا؟", "النسخة + الإينبس"),
   QA("السؤال الربعطاش", "السؤال الخمسطاش", "hijab", "الولادة كتحسب؟", "إيه"),
   QA("السؤال الخمسطاش", "السؤال السطاش", "worker", "الأجنسيا كتحسب؟", "إيه · كتحسب"),
   QA("السؤال السطاش", "وإلى عندك سؤال آخر", "woman", "تجربة 6 شهور؟", "تقريبا 8 أيام"),
   PPL("وإلى عندك سؤال آخر", None, ["woman", "man"], [(0, "كتب سؤالك", 0.8, "gold"), (1, "فالكومونتير", 2.5, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: عرف النوع"),
   KC("واحد: عرف النوع", "جوج: إلى كانت محدودة", 1, gap=0.4),
   BARS("جوج: إلى كانت محدودة", "ربعة: شوف المستوى", [["بلا سبب", 50, "12", "green"], ["المجموع", 100, "24", "gold"]]),
   ICONS("ربعة: شوف المستوى", "ستة: التجربة", [["chart-bar", "المستوى", "gold"], ["scale", "CCNL", "blue"]], gap=1.5),
   dict(k="steps", at="ستة: التجربة", until="تمنية: إلى كنتي بنص الوقت", box=MID, steps=[
     ["مكتوبة", "6"], ["على كل 15 يوم", "7"]], gap=2.0, check_after=999),
   ICONS("تمنية: إلى كنتي بنص الوقت", "عشرة: البيرميسو", [["clock", "السوايع", "gold"], ["receipt", "UNILAV", "green"]], gap=1.5),
   dict(k="calendar", at="عشرة: البيرميسو", until="حداش: إلى خدمتي", box=WIDE, day=90, month="يوم", sub="التجديد قبل ما يسالي"),
   ICONS("حداش: إلى خدمتي", "ونصيحة زايدة", [["trending-up", "الأولوية", "green"], ["calendar", "180", "red"], ["x", "ما كتشراش", "red"]], gap=1.5),
   VS("ونصيحة زايدة", "ربعطاش: ملي تسالي", SIDE("الكونطرا", "LIVELLO · ORE", "", "file-text", "blue"), SIDE("البوسطا باغا", "LIVELLO · ORE", "", "wallet", "gold"), gap=1.5),
   dict(k="icons", at="ربعطاش: ملي تسالي", until="ونعاودو الناس ديالنا", box=ICB, cols=3, items=[
     ["wallet", "البوسطا باغا", "gold"], ["pig-money", "TFR", "blue"], ["building-bank", "NASPI", "green"]], gap=1.0),
   MAPF(IT_6, "ونعاودو الناس ديالنا", "يوسف فبيرغامو: كونطرا"),
   dict(k="rows", at="يوسف فبيرغامو: كونطرا", until="والفكرة الكبيرة", y=230, gap=100, size=40, rows=[
     ("يوسف", "12 · CAUSALE", "يوسف فبيرغامو: كونطرا"), ("خديجة", "PART-TIME", "خديجة فبولونيا: نص"), ("رشيد", "PROVA OK", "رشيد فتورينو: التجربة"),
     ("سلمى", "5 = INDETERMINATO", "سلمى فبريشيا: التمديد"), ("حميد", "UNILAV", "حميد ففيرونا: بلا"), ("كريم", "15", "وكريم فميلانو: ولد")]),
   dict(k="hub", at="والفكرة الكبيرة", until="تذكير: هادا محتوى", box=HUBB, center=["shield-check", "CONTRATTO"],
        items=[["file-text", "اقراها", "gold"], ["check", "فهمها", "green"], ["receipt", "النسخة", "blue"], ["id", "البيرميسو", "red"]], gap=0.8),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية", at="تذكير: هادا محتوى", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="سيفي هاد الفيديو", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("سيفي هاد الفيديو", "ونتا، واش عمرك", ["woman", "worker"], [(0, "سيفي الفيديو", 0.8, "gold"), (1, "صيفطو لشي واحد", 3.0, "green")]),
   VS("ونتا، واش عمرك", "وشكرا على المتابعة", SIDE("لا", "؟", "ديما كنقرا", "file-text", "gold"), SIDE("إيه", "؟", "وقعت بلا قراية", "x", "blue"), gap=1.5),
   dict(k="map", at="وشكرا على المتابعة", until=None, box=BIGMAP, **MED_CA),
 ]),
]

THUMB = dict(
  title=[("عندك الكونطرا ديال الخدمة؟", GOLD), "كيفاش تقراها سطر بسطر", "التجربة · المحدودة · البيرميسو"],
  num="12 شهر", numsub="الكونطرا المحدودة بلا سبب",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
