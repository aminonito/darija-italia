import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-30-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-30-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-30-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = []
for _c in CUTS:
    _cut(*_c)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · malattia lavoratori privati · persone di fantasia · calcoli nostri"
S_REQ = "INPS scheda «Indennità di malattia e visite mediche di controllo» (agg. 21/9/2026) · INPS Guida tutela previdenziale malattia · PMI.it 7/9/2026 · FiscoeTasse 17/3/2026"
S_DOC = "INPS scheda malattia (certificato telematico, 2 giorni per il cartaceo, cambio indirizzo) · INPS PDF certificazione e visite di controllo · LentePubblica 14/5/2026"
S_MAR = "INPS Guida malattia estero 2024 + Opuscolo 9/2024 (apostille, 2 giorni, originale) · Marocco: Aja dal 14/8/2016 (HCCH)"
S_PASSI = "Fasce 10-12 / 17-19 anche sabato, domenica e festivi: INPS scheda + LentePubblica · pagamento: INPS scheda + Guida INPS (anticipo del datore, pagamento diretto)"
S_CASI = "INPS scheda (esclusi, ricovero 2/5, disoccupati 2/3) · PMI.it · art. 2110 c.c.: LeggiOggi 10/4/2026 + deQuo (RDL 1825/1924: 3/6 mesi impiegati)"
S_ERR = "Sanzioni assenza alla visita: INPS scheda + LentePubblica · comporto: deQuo + LeggiOggi + LeggeInChiaro 21/10/2026 · NASpI: LeggeInChiaro + Randstad 17/3/2026"
S_QA = "Fonti dei capitoli 02-07 · INPS Guida malattia estero (UE: niente traduzione) · persone di fantasia"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860); DOCB = (560, 190, 1360, 880)

MED_FES = dict(view="med", hl=["ITA", "MAR"], route=["Fes", "Milano", "plane"], pins=["Milano", "Fes"], labels=False)
MED_CA = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Bergamo", "plane"], pins=["Bergamo", "Casablanca"], labels=False)
MAROC_F = dict(view="maroc", hl=["MAR"], pins=["Fes"], labels=False)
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
WHO = [["building-bank", "الإينبس", "INPS"], ["briefcase", "المعلم", "DATORE"], ["home", "العائلة", "COLF · BADANTE"]]
def WHOC(at, until, focus, gap=0.1):
    return dict(k="cards", at=at, until=until, box=WIDE, cols=3, focus=focus, focus_at=0.3, cards=WHO, gap=gap)
CERT_ROWS = ["DATI ANAGRAFICI", "INDIRIZZO DI REPERIBILITÀ", "INIZIO MALATTIA", "FINE PROGNOSI", "DATA DI RILASCIO", "N. PROTOCOLLO"]
def CERT(at, until, focus, tag, done=(), warn=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="CERTIFICATO DI MALATTIA", rows=CERT_ROWS,
                focus=focus, tag=tag, done=list(done), warn=list(warn), doc_at=0.4)

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · الماليتيا فإيطاليا: الدليل", src=S_HOME, items=[
   PPL(0.2, "شكون كيخلصك فهاد الأيام؟", ["worker", "doctor"], [(0, "مرضت · شنو ندير؟", 1.0, "gold"), (1, "CERTIFICATO", 4.0, "blue")]),
   dict(k="hub", at="شكون كيخلصك فهاد الأيام؟", until="إلى ما زال ما مشترك", box=HUBB, center=["stethoscope", "MALATTIA"],
        items=[["building-bank", "الإينبس", "gold"], ["file-text", "الشهادة", "blue"], ["home", "الكونترول", "red"], ["plane", "المغرب", "green"]], gap=1.4),
   dict(k="cta", at="إلى ما زال ما مشترك", until="عطيني نعرفك بالناس", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   MAPF(IT_6, "عطيني نعرفك بالناس", "يوسف فبيرغامو، خدام"),
   *PAIR(N_BG, "يوسف فبيرغامو، خدام", "خديجة فبولونيا، كتخدم", "worker", "خدام فالمخزن", "gold"),
   *PAIR(N_BO, "خديجة فبولونيا، كتخدم", "رشيد فتورينو، خدام", "hijab", "بادانتي", "blue"),
   *PAIR(N_TO, "رشيد فتورينو، خدام", "سلمى فبريشيا، عندها", "office", "موظف فالمكتب", "green"),
   *PAIR(N_BS, "سلمى فبريشيا، عندها", "حميد ففيرونا، دخل", "woman", "الكونطرا حتى مارس", "red"),
   *PAIR(N_VR, "حميد ففيرونا، دخل", "وكريم فميلانو، مشا", "elder", "فالسبيطار", "blue"),
   MAPF(MED_FES, "وكريم فميلانو، مشا", "كل واحد فيهم عندو"),
   dict(k="cards", at="الطريق ديال الفيديو", until="قبل ما نبداو، جوج", box=WIDE, cols=4,
        cards=[["scale", "الحق", "02"], ["file-text", "الشهادة", "03"], ["map-pin", "المغرب", "04"], ["clock", "الخطوات", "05"],
               ["users", "حالات", "06"], ["alert-triangle", "الأخطاء", "07"], ["phone", "سؤال وجواب", "08"], ["check", "اللائحة", "09"]], gap=0.9),
   VS("قبل ما نبداو، جوج", "وحاجة أخرى: ملي كنقولو", SIDE("الدولة", "PUBBLICO", "قواعد أخرى", "building-bank", "red"), SIDE("القطاع الخاص", "PRIVATO", "هاد الفيديو", "briefcase", "green"), gap=2.5),
   VS("وحاجة أخرى: ملي كنقولو", "وغادي نشوفو حتى الورقة", SIDE("الحادثة فالخدمة", "INAIL", "دليل آخر", "helmet", "gold"), SIDE("المرض العادي", "INPS", "هاد الفيديو", "stethoscope", "blue"), gap=2.5),
   dict(k="icons", at="وغادي نشوفو حتى الورقة", until="والسؤال اللي كيطرحو", box=ICB, cols=3, items=[
     ["mail", "الورقة فالبريا", "gold"], ["world", "أوروبا", "blue"], ["map-pin", "المغرب", "green"]], gap=1.5),
   PPL("والسؤال اللي كيطرحو", "الأرقام اللي غادي نعطيو", ["man", "clerk"], [(0, "يقدر يطردني؟", 1.0, "red"), (1, "COMPORTO", 3.5, "blue")]),
   dict(k="warn", text="كل رقم فجوج مصادر · الأشخاص من الخيال · ماشي نصيحة طبية", at="الأرقام اللي غادي نعطيو", until="وإلى كنتي كتعرف شي واحد", y=600),
   PPL("وإلى كنتي كتعرف شي واحد", None, ["woman", "worker"], [(0, "صيفطو لشي واحد", 1.0, "green"), (1, "يلاه نبداو", 3.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · شكون عندو الحق وشحال كتشد", src=S_REQ, items=[
   dict(k="chapter", num="02", title="شكون عندو الحق وشحال كتشد", at=0.1, until="عندهم الحق بزاف"),
   dict(k="icons", at="عندهم الحق بزاف", until="ولكن كاينين ناس", box=ICB, cols=4, items=[
     ["building-factory", "المعامل", "green"], ["building-store", "التجارة", "green"], ["tractor", "الفلاحة", "green"], ["school", "APPRENDISTI", "green"]], gap=1.0),
   dict(k="icons", at="ولكن كاينين ناس", until="يعني خديجة البادانتي", box=ICB, cols=4, items=[
     ["home", "COLF · BADANTI", "red"], ["briefcase", "IMPIEGATI INDUSTRIA", "red"], ["user", "DIRIGENTI", "red"], ["wallet", "على راسهم", "red"]], gap=1.0),
   WHOC("يعني خديجة البادانتي", "دابا نشوفو يوسف", 1, gap=0.6),
   *PAIR(N_BG, "دابا نشوفو يوسف", "من النهار الرابع حتى النهار", "worker", "شحال غادي نشد؟", "gold"),
   BARS("من النهار الرابع حتى النهار", "وهادشي حتى لمية وتمانين", [["1 - 3", 0, "CARENZA", "red"], ["4 - 20", 50, "50%", "gold"], ["21 - 180", 67, "66,66%", "green"]]),
   dict(k="big", text="180", sub="نهار فالعام · من 1 يناير", at="وهادشي حتى لمية وتمانين", until="وشنو هي الخلصة المتوسطة"),
   dict(k="text", text="الخلصة المتوسطة ديال النهار · كيحسبها المعلم ولا الإينبس", at="وشنو هي الخلصة المتوسطة", until="مثال بالحساب، والأرقام", y=520, size=56),
   dict(k="rows", at="مثال بالحساب، والأرقام", until="ولو كان خدام", y=250, gap=110, size=44, rows=[
     ("الخلصة فالنهار", "60 €", "مثال بالحساب، والأرقام"), ("النهار 1 - 3", "CCNL", "التلت أيام اللولين على المعلم"),
     ("17 يوم · 30 €", "510 €", "هادو سبعطاش ديال الأيام"), ("5 أيام · 40 €", "200 €", "هادو خمسة ديال الأيام"), ("الإينبس", "≈ 710 €", "المجموع من الإينبس")]),
   BARS("ولو كان خدام", "ومثال صغير آخر", [["الخلصة كاملة", 100, "1.500 €", "gold"], ["الإينبس", 47, "710 €", "red"]]),
   VS("ومثال صغير آخر", "ولكن كاين خبر مزيان", SIDE("الإينبس", "60 €", "جوج أيام", "building-bank", "gold"), SIDE("المعلم", "CCNL", "التلت اللولين", "briefcase", "blue"), gap=2.0),
   PPL("ولكن كاين خبر مزيان", "وكاين شرط آخر", ["worker", "clerk"], [(0, "المعلم كيزيد؟", 0.8, "gold"), (1, "شوف الكونطرا الجماعي", 3.0, "green")]),
   *PAIR(N_BS, "وكاين شرط آخر", "واللي خسر الخدمة؟", "woman", "الكونطرا كتسالى", "red"),
   dict(k="vs", at="واللي خسر الخدمة؟", until="والخلاصة ديال هاد الجزء", box=VSB,
        right=dict(title="فالشهرين من بعد", value="2/3", sub="من التعويض العادي", icon="calendar", color="gold"),
        left=dict(title="الكونطرا", value="DIMA", sub="TEMPO INDETERMINATO", icon="briefcase", color="green"), gap=2.0),
   WHOC("والخلاصة ديال هاد الجزء", None, 0, gap=0.6),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الشهادة ديال الطبيب فإيطاليا", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الشهادة ديال الطبيب", at=0.1, until="ملي كتمرض، أول حاجة"),
   PPL("ملي كتمرض، أول حاجة", "والطبيب كيعطيك الرقم", ["man", "doctor"], [(0, "مريض من اليوم", 0.8, "gold"), (1, "نصيفطها أونلاين", 3.0, "green")]),
   dict(k="steps", at="والطبيب كيعطيك الرقم", until="تانيا، علم المعلم", box=MID, steps=[
     ["الطبيب", "MEDICO"], ["أونلاين", "INPS"], ["الرقم", "PROTOCOLLO"]], gap=2.0, check_after=999),
   VS("تانيا، علم المعلم", "تالتا، الشهادة الورقية", SIDE("الإينبس", "DIAGNOSI", "كيعرف المرض", "building-bank", "blue"), SIDE("المعلم", "ATTESTATO", "بلا المرض", "briefcase", "gold"), gap=3.0),
   dict(k="calendar", at="تالتا، الشهادة الورقية", until="ودابا تعلم تقرا", box=WIDE, day=2, month="أيام", sub="الورقة · للإينبس وللمعلم"),
   CERT("ودابا تعلم تقرا", "الخانة اللولة: السمية", 0, "06 · الشهادة"),
   CERT("الخانة اللولة: السمية", "التانية: العنوان", 0, "01 · DATI", done=[]),
   CERT("التانية: العنوان", "التالتة: النهار", 1, "02 · أهم خانة", done=[0]),
   CERT("التالتة: النهار", "الرابعة: النهار", 2, "03 · INIZIO", done=[0, 1]),
   CERT("الرابعة: النهار", "الخامسة: التاريخ", 3, "04 · FINE", done=[0, 1, 2]),
   CERT("الخامسة: التاريخ", "السادسة: الرقم", 4, "05 · DATA", done=[0, 1, 2, 3]),
   CERT("السادسة: الرقم", "ونصيحة عملية", 5, "06 · PROTOCOLLO", done=[0, 1, 2, 3, 4]),
   PPL("ونصيحة عملية", "وحاجة أخرى: إلى بدلتي", ["doctor", "worker"], [(0, "رجع قبل ما تسالى", 0.8, "blue"), (1, "واخا", 3.0, "green")]),
   *PAIR(MED_CA, "وحاجة أخرى: إلى بدلتي", "ونفس الشي فالسبيطار", "man", "بدلت العنوان", "gold"),
   dict(k="icons", at="ونفس الشي فالسبيطار", until="إذن، الوراق فإيطاليا", box=ICB, cols=2, items=[
     ["building-hospital", "السبيطار", "blue"], ["phone", "أونلاين", "green"]], gap=1.2),
   dict(k="hub", at="إذن، الوراق فإيطاليا", until="وقبل ما نمشيو للمغرب", box=HUBB, center=["file-certificate", "CERTIFICATO"],
        items=[["stethoscope", "الطبيب", "blue"], ["receipt", "الرقم", "gold"], ["briefcase", "المعلم", "green"], ["map-pin", "العنوان", "red"]], gap=1.0),
   dict(k="text", text="الشهادة كتحمي الحق ديالك غير إلى كانت صحيحة وفالوقت", at="وقبل ما نمشيو للمغرب", until=None, y=520, size=58),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · مرضتي فالمغرب؟ الأبوستيي وجوج أيام", src=S_MAR, items=[
   dict(k="chapter", num="04", title="والمغرب؟", at=0.1, until="هادي حالة كريم"),
   *PAIR(MED_FES, "هادي حالة كريم", "أول حاجة خاصك تفهمها", "man", "مرضت ففاس", "red"),
   VS("أول حاجة خاصك تفهمها", "تانيا: المغرب ماشي", SIDE("طبيب فالمغرب", "CARTA", "عليك نتا", "file-text", "gold"), SIDE("طبيب فإيطاليا", "ONLINE", "كيصيفط بوحدو", "phone", "green"), gap=2.5),
   MAPF(MAROC_F, "تانيا: المغرب ماشي", "شنو خاص يكون فالشهادة؟"),
   dict(k="icons", at="شنو خاص يكون فالشهادة؟", until="قول للطبيب بلي", box=ICB, cols=4, items=[
     ["stethoscope", "الطبيب", "blue"], ["user", "السمية", "gold"], ["calendar", "المدة", "green"], ["map-pin", "العنوان", "red"]], gap=1.2),
   PPL("قول للطبيب بلي", "تالتا: الشهادة خاصها", ["man", "doctor"], [(0, "غادية لإيطاليا", 0.8, "gold"), (1, "التاريخ · الطابع · التوقيع", 3.0, "blue")]),
   dict(k="vs", at="تالتا: الشهادة خاصها", until="والترجمة؟", box=VSB,
        right=dict(title="المغرب: لاهاي", value="APOSTILLE", sub="من 2016", icon="certificate", color="green"),
        left=dict(title="بلاد بلا لاهاي", value="CONSOLATO", sub="التصديق", icon="building-bank", color="gold"), gap=3.5),
   dict(k="text", text="APOSTILLE + TRADUZIONE", at="والترجمة؟", until="رابعا: الوقت", y=520, size=62),
   dict(k="steps", at="رابعا: الوقت", until="كريم الشهادة ديالو", box=MID, steps=[
     ["الشهادة", "1"], ["الأبوستيي", "2"], ["الإينبس", "≤ 2"], ["المعلم", "≤ 2"]], gap=2.0, check_after=999),
   dict(k="calendar", at="كريم الشهادة ديالو", until="تقدر تصيفط نسخة", box=WIDE, day=4, month=1, sub="الشهادة 2 يناير + جوج أيام"),
   VS("تقدر تصيفط نسخة", "ونصيحة: صور الشهادة", SIDE("الأصل", "ORIGINALE", "ديما", "file-certificate", "green"), SIDE("نسخة", "PEC · MAIL", "باش تربح الوقت", "mail", "gold"), gap=2.5),
   dict(k="icons", at="ونصيحة: صور الشهادة", until="خامسا: العنوان", box=ICB, cols=3, items=[
     ["camera", "تصويرة", "gold"], ["receipt", "الوصل", "blue"], ["clock", "فالوقت", "green"]], gap=1.2),
   *PAIR(MED_FES, "خامسا: العنوان", "وحاجة مهمة: التعويض", "man", "العنوان ففاس", "blue"),
   dict(k="warn", text="بلا الأصل المصادق = ما كاين تعويض", at="وحاجة مهمة: التعويض", until="وإلى كنتي غادي تمشي", y=600),
   PPL("وإلى كنتي غادي تمشي", "والخلاصة ديال المغرب", ["elder", "clerk"], [(0, "مريض وباغي نسافر", 0.8, "gold"), (1, "سول الإينبس قبل", 3.0, "red")]),
   dict(k="hub", at="والخلاصة ديال المغرب", until="إلى عجبك هاد الشرح", box=HUBB, center=["map-pin", "MAROCCO"],
        items=[["file-text", "كاملة", "gold"], ["certificate", "الأبوستيي", "green"], ["clock", "جوج أيام", "blue"], ["mail", "الأصل", "red"]], gap=0.6),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات، السوايع والفلوس", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات، السوايع والفلوس", at=0.1, until="الخطوة اللولة: من النهار"),
   dict(k="steps", at="الخطوة اللولة: من النهار", until="السوايع هي هادي", box=MID, steps=[
     ["الطبيب", "1"], ["الشهادة", "2"], ["المعلم", "3"], ["الدار", "4"]], gap=4.0, check_after=999),
   VS("السوايع هي هادي", "مثلا، إلى كانت الشهادة", SIDE("العشية", "17 - 19", "كل نهار", "clock", "blue"), SIDE("الصباح", "10 - 12", "كل نهار", "clock", "gold"), gap=2.5),
   dict(k="big", text="28", sub="ساعة · شهادة ديال 7 أيام", at="مثلا، إلى كانت الشهادة", until="ومثال آخر: يوسف"),
   dict(k="big", text="17 - 19", sub="حتى نهار الحد العشية", at="ومثال آخر: يوسف", until="وإلى كنتي ساكن مع العائلة"),
   PPL("وإلى كنتي ساكن مع العائلة", "وشكون كيجي؟", ["woman", "child"], [(0, "حلو الباب", 0.8, "gold"), (1, "الكونترول", 3.0, "blue")]),
   PPL("وشكون كيجي؟", "الخطوة الخامسة", ["doctor", "worker"], [(0, "VISITA FISCALE", 0.8, "blue"), (1, "أنا هنا", 3.0, "green")]),
   dict(k="icons", at="الخطوة الخامسة", until="الخطوة السادسة", box=ICB, cols=3, items=[
     ["stethoscope", "طبيب آخر", "blue"], ["pill", "تحليل", "gold"], ["file-text", "الورقة", "green"]], gap=1.2),
   dict(k="hub", at="دابا الفلوس. شكون كيخلصك؟", until="ولكن كاينين ناس كيخلصهم", box=HUBB, center=["wallet", "BUSTA PAGA"],
        items=[["building-bank", "الإينبس", "gold"], ["briefcase", "المعلم كيعطيك", "green"], ["receipt", "مع الخلصة", "red"], ["calculator", "كيحسب من بعد", "blue"]], gap=1.0),
   dict(k="cards", at="ولكن كاينين ناس كيخلصهم", until="كيفاش تشوف الفلوس", box=WIDE, cols=3,
        cards=[["tractor", "الفلاحة", "TEMPO DETERMINATO"], ["user", "خسرو الخدمة", "DISOCCUPATI"], ["calendar", "الموسميين", "STAGIONALI"]], gap=1.5),
   dict(k="doc", at="كيفاش تشوف الفلوس", until="وشنو كيكلفك هادشي؟", box=DOCB, title="BUSTA PAGA", rows=["GIORNI MALATTIA", "INDENNITÀ INPS", "INTEGRAZIONE DATORE", "NETTO"], focus=1, tag="شوف الأيام والمبلغ", done=[0], warn=[], doc_at=0.4),
   VS("وشنو كيكلفك هادشي؟", "ونرجعو ليوسف", SIDE("فالمغرب", "?", "الطبيب · الأبوستيي · الترجمة", "map-pin", "gold"), SIDE("فإيطاليا", "MEDICO", "طبيب العائلة", "stethoscope", "green"), gap=2.5),
   *PAIR(N_BG, "ونرجعو ليوسف", "وتذكر الحد", "worker", "الخلصة كاملة مع الكونطرا", "green"),
   dict(k="big", text="180", sub="الحد ديال الإينبس فالعام", at="وتذكر الحد", until="إذن، الحساب ديالك"),
   PPL("إذن، الحساب ديالك", None, ["worker", "clerk"], [(0, "عطيني الكونطرا الجماعي", 0.8, "gold"), (1, "CCNL", 3.0, "blue")]),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة اللولة: خديجة"),
   *PAIR(N_BO, "الحالة اللولة: خديجة", "إذن خديجة خاصها", "hijab", "العائلة كتخلصني", "blue"),
   WHOC("إذن خديجة خاصها", "الحالة التانية: رشيد", 2),
   *PAIR(N_TO, "الحالة التانية: رشيد", "الحالة التالتة: سلمى", "office", "المعلم كيخلصني", "green"),
   *PAIR(N_BS, "الحالة التالتة: سلمى", "ومن بعد، تقدر تطلب", "woman", "الكونطرا حتى مارس", "red"),
   dict(k="steps", at="ومن بعد، تقدر تطلب", until="الحالة الرابعة: حميد", box=MID, steps=[
     ["الماليتيا", "INPS"], ["الكونطرا سالات", "STOP"], ["النازبي", "NASPI"]], gap=1.2, check_after=999),
   *PAIR(N_VR, "الحالة الرابعة: حميد", "مثال بالحساب، من الخيال", "elder", "فالسبيطار", "blue"),
   BARS("مثال بالحساب، من الخيال", "الحالة الخامسة: اللي خسر", [["الخلصة", 100, "70 €", "gold"], ["الإينبس", 50, "35 €", "blue"], ["السبيطار", 20, "14 €", "red"]]),
   dict(k="big", text="2/3", sub="اللي خسر الخدمة · فالشهرين من بعد", at="الحالة الخامسة: اللي خسر", until="الحالة السادسة: المدة"),
   PPL("الحالة السادسة: المدة", "القانون المدني، الفصل", ["man", "office"], [(0, "يقدر يطردني؟", 0.8, "red"), (1, "COMPORTO", 3.0, "blue")]),
   dict(k="text", text="ART. 2110 CODICE CIVILE", at="القانون المدني، الفصل", until="وإلى ما كانش، كاينة", y=520, size=64),
   VS("وإلى ما كانش، كاينة", "وكاين الكونطرات اللي", SIDE("أكثر من 10 سنين", "6", "شهور", "calendar", "green"), SIDE("10 سنين ولا قل", "3", "شهور", "calendar", "gold"), gap=2.5),
   VS("وكاين الكونطرات اللي", "ورد البال: المدة", SIDE("كاع الأيام", "SOMMA", "فواحد المدة", "calculator", "blue"), SIDE("كل ماليتيا", "SECCO", "بوحدها", "clock", "gold"), gap=2.5),
   VS("ورد البال: المدة", "الحالة السابعة", SIDE("الكومبورطو", "CCNL", "البلاصة", "briefcase", "green"), SIDE("الإينبس", "180", "نهار فالعام", "building-bank", "gold"), gap=2.5),
   dict(k="icons", at="الحالة السابعة", until="الحالة التاسعة", box=ICB, cols=2, items=[
     ["building-bank", "الدولة", "red"], ["helmet", "INAIL", "gold"]], gap=3.0),
   *PAIR(MED_FES, "الحالة التاسعة", "والخلاصة: كل حالة", "man", "عيطت للمعلم", "green"),
   WHOC("والخلاصة: كل حالة", None, 0, gap=0.7),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير إلى ما مشاتش", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء", at=0.1, until="الخطأ اللول: ما تكونش"),
   PPL("الخطأ اللول: ما تكونش", "المرة اللولة كتخسر", ["doctor", "worker"], [(0, "ما لقيت حتى واحد", 0.8, "red"), (1, "كنت خارج", 3.0, "red")]),
   dict(k="steps", at="المرة اللولة كتخسر", until="مثال: يوسف، إلى", box=MID, bad=True, steps=[
     ["المرة اللولة", "10"], ["المرة التانية", "50%"], ["المرة التالتة", "100%"]], gap=3.0, check_after=999),
   dict(k="rows", at="مثال: يوسف، إلى", until="الخطأ التاني: العنوان", y=280, gap=125, size=46, rows=[
     ("النهار 4 - 10", "7", "يعني سبعة ديال الأيام"), ("فكل نهار", "30 €", "فكل نهار تلاتين أورو"), ("الخسارة", "210 €", "ميتين وعشرة أورو")]),
   CERT("الخطأ التاني: العنوان", "الخطأ التالت", 1, "عنوان غالط = غياب", warn=[1]),
   *PAIR(N_MI, "الخطأ التالت", "الخطأ الرابع", "man", "نسيت نعلم المعلم", "red"),
   dict(k="icons", at="الخطأ الرابع", until="الخطأ الخامس", box=ICB, cols=2, items=[["mail", "الموعد", "red"], ["building-bank", "الإينبس", "gold"]], gap=1.2),
   dict(k="steps", at="الخطأ الخامس", until="الخطأ السابع", box=MID, bad=True, steps=[
     ["بلا أبوستيي", "5"], ["من بعد جوج أيام", "5"], ["بلا الأصل", "5"], ["بدلتي البلاصة", "6"]], gap=1.5, check_after=999),
   BARS("الخطأ السابع", "الخطأ التامن", [["الخلصة", 100, "100%", "gold"], ["4 - 20", 50, "50%", "red"], ["21 - 180", 67, "66,66%", "blue"]]),
   dict(k="steps", at="الخطأ التامن", until="ودابا شنو دير", box=MID, bad=True, steps=[
     ["الشهادة سالات", "8"], ["خرجت بلا ورقة", "9"], ["رجعت بكري", "10"]], gap=3.0, check_after=999),
   PPL("ودابا شنو دير", "إلى سالات المدة", ["worker", "clerk"], [(0, "عندي ورقة التحليل", 0.8, "gold"), (1, "قدمها للإينبس", 3.0, "green")]),
   VS("إلى سالات المدة", "إلى طردوك وانت باقي", SIDE("من بعد المدة", "POSSIBILE", "ماشي أوتوماتيكي", "alert-triangle", "gold"), SIDE("قبل المدة", "NULLO", "الطرد باطل", "scale", "green"), gap=3.0),
   *PAIR(N_TO, "إلى طردوك وانت باقي", "وإلى طردوك من بعد", "office", "السانديكا دغيا", "red"),
   dict(k="calendar", at="وإلى طردوك من بعد", until="وإلى بغيتي تعرف", box=WIDE, day=68, month="يوم", sub="الطلب ديال النازبي"),
   PPL("وإلى بغيتي تعرف", "وتذكر: الماليتيا", ["man", "clerk"], [(0, "شحال باقي ليا؟", 0.8, "gold"), (1, "بالكتابة", 3.0, "blue")]),
   dict(k="text", text="الماليتيا حق ديالك · ماشي عيب", at="وتذكر: الماليتيا", until=None, y=520, size=64),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   QA("السؤال اللول", "السؤال التاني", "worker", "المعلم كيعرف المرض؟", "لا · غير الأيام"),
   QA("السؤال التاني", "السؤال التالت", "woman", "السبت والحد؟", "إيه · كل نهار"),
   dict(k="big", text="180", sub="نهار فالعام · من 1 يناير", at="السؤال التالت", until="السؤال الرابع"),
   QA("السؤال الرابع", "السؤال الخامس", "hijab", "أنا بادانتي", "العائلة كتخلص"),
   *PAIR(MED_FES, "السؤال الخامس", "السؤال السادس", "man", "الأصل · الأبوستيي · جوج أيام", "gold"),
   QA("السؤال السادس", "السؤال السابع", "man", "الشهادة بالفرنسية", "سول الإينبس على الترجمة"),
   QA("السؤال السابع", "السؤال التامن", "elder", "خرجت للفارماسي", "خرج برا السوايع", "red"),
   QA("السؤال التامن", "السؤال التاسع", "office", "طردني وانا مريض", "السانديكا دغيا", "red"),
   QA("السؤال التاسع", "السؤال العاشر", "woman", "الكونطرا كتسالى", "شوف النازبي"),
   QA("السؤال العاشر", "السؤال الحادي عشر", "elder", "عندي الولاد على حسابي", "ما كاينش النقص"),
   QA("السؤال الحادي عشر", "السؤال التناش", "worker", "بدلت العنوان", "المعلم + الإينبس"),
   QA("السؤال التناش", "السؤال التلطاش", "man", "التلت أيام اللولين؟", "المعلم · حسب الكونطرا"),
   QA("السؤال التلطاش", "السؤال الربعطاش", "office", "خدام فالدولة", "قواعد أخرى"),
   QA("السؤال الربعطاش", "السؤال الخمسطاش", "farmer", "الفلاحة بالكونطرا المحدودة", "الإينبس مباشرة"),
   MAPF(dict(view="med", hl=["ITA", "MAR"], pins=["Milano"], labels=False), "السؤال الخمسطاش", "السؤال السطاش"),
   QA("السؤال السطاش", "السؤال السبعطاش", "woman", "العنوان القديم", "رجع للطبيب دغيا", "red"),
   QA("السؤال السبعطاش", "السؤال التمنطاش", "worker", "كيجي أكثر من مرة؟", "إيه"),
   QA("السؤال التمنطاش", "وإلى عندك سؤال آخر", "man", "نصيفط شي ورقة؟", "لا · الطبيب أونلاين"),
   PPL("وإلى عندك سؤال آخر", None, ["woman", "man"], [(0, "كتب سؤالك", 0.8, "gold"), (1, "فالكومونتير", 2.5, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: عرف شكون"),
   WHOC("واحد: عرف شكون", "جوج: تذكر النسبة", 0, gap=0.5),
   BARS("جوج: تذكر النسبة", "تلاتة: شوف الكونطرا", [["4 - 20", 50, "50%", "gold"], ["21 - 180", 67, "66,66%", "green"]]),
   dict(k="icons", at="تلاتة: شوف الكونطرا", until="ربعة: من النهار اللول", box=ICB, cols=3, items=[
     ["percentage", "الزيادة", "gold"], ["calendar", "1 - 3", "blue"], ["briefcase", "COMPORTO", "green"]], gap=1.0),
   dict(k="steps", at="ربعة: من النهار اللول", until="سبعة: بقا فالدار", box=MID, steps=[
     ["الطبيب", "4"], ["الشهادة", "5"], ["المعلم", "6"]], gap=1.8, check_after=999),
   VS("سبعة: بقا فالدار", "تمنية: إلى خرجتي", SIDE("العشية", "17 - 19", "", "clock", "blue"), SIDE("الصباح", "10 - 12", "", "clock", "gold"), gap=1.0),
   dict(k="icons", at="تمنية: إلى خرجتي", until="عشرة: إلى مرضتي", box=ICB, cols=2, items=[
     ["file-text", "الورقة", "green"], ["map-pin", "العنوان", "gold"]], gap=2.5),
   MAPF(MED_FES, "عشرة: إلى مرضتي", "حداش: إلى طردوك"),
   dict(k="calendar", at="حداش: إلى طردوك", until="طناش: احتافظ", box=WIDE, day=68, month="يوم", sub="النازبي"),
   dict(k="icons", at="طناش: احتافظ", until="ونعاودو الناس ديالنا", box=ICB, cols=4, items=[
     ["file-certificate", "النسخ", "gold"], ["building-hospital", "السبيطار", "blue"], ["calendar", "الكونطرا", "red"], ["home", "فالديور", "green"]], gap=0.9),
   MAPF(IT_6, "ونعاودو الناس ديالنا", "يوسف: تقريبا سبع مية"),
   dict(k="rows", at="يوسف: تقريبا سبع مية", until="وشوف شحال من حاجة", y=230, gap=100, size=40, rows=[
     ("يوسف", "≈ 710 € INPS", "يوسف: تقريبا سبع مية"), ("خديجة", "FAMIGLIA", "خديجة: العائلة"), ("رشيد", "DATORE", "رشيد: المعلم"),
     ("سلمى", "STOP", "سلمى: التعويض"), ("حميد", "2/5", "حميد: جوج خماس"), ("كريم", "APOSTILLE", "وكريم: الأبوستيي")]),
   dict(k="hub", at="وشوف شحال من حاجة", until="والفكرة الكبيرة", box=HUBB, center=["shield-check", "الأساس"],
        items=[["file-certificate", "الشهادة", "gold"], ["map-pin", "العنوان", "red"], ["briefcase", "المعلم", "green"], ["clock", "فالوقت", "blue"]], gap=0.8),
   dict(k="text", text="الماليتيا · وراق ووقت", at="والفكرة الكبيرة", until="وإلى مرضتي فهاد الأيام", y=520, size=64),
   PPL("وإلى مرضتي فهاد الأيام", "تذكير: هادا محتوى", ["elder", "woman"], [(0, "رجع للائحة", 0.8, "gold"), (1, "المصادر فالوصف", 3.0, "blue")]),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية ولا طبية", at="تذكير: هادا محتوى", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="سيفي هاد الفيديو", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("سيفي هاد الفيديو", "ونتا، واش عمرك", ["woman", "worker"], [(0, "سيفي الفيديو", 0.8, "gold"), (1, "صيفطو لشي واحد", 3.0, "green")]),
   VS("ونتا، واش عمرك", "وشكرا على المتابعة", SIDE("لا", "؟", "عمرو ما جا", "x", "gold"), SIDE("إيه", "VISITA", "جاني الكونترول", "home", "blue"), gap=1.5),
   dict(k="map", at="وشكرا على المتابعة", until=None, box=BIGMAP, **MED_CA),
 ]),
]

THUMB = dict(
  title=[("مرضتي وانت خدام؟", GOLD), "الماليتيا ديال الإينبس", "الكونترول · المغرب · الشهادة"],
  num="710 €", numsub="مثال · 25 يوم مريض · من الإينبس",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
