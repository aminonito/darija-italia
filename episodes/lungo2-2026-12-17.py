import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-17-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-17-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-17-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = []
for _k, _o in CUTS:
    _cut(_k, _o)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · lavoro.gov.it + LeggeInChiaro + PMI.it + CGIL Lazio · persone di fantasia"
S_TIPI = "LeggeInChiaro + PMI.it + Centro Fiscale (giusta causa, preavviso CCNL) · INPS circ. 154/2025 + PMI.it + EC News (fatti concludenti) · L. 604/1966 (60 giorni)"
S_ONL = "LeggeInChiaro 6/12/2026 + PMI.it 16/6/2026 + CGIL Lazio + Centro Fiscale (procedura online, 7 giorni, decorrenza, esclusioni)"
S_MA = "Assolombarda + Edotto (attesa occupazione) · D.Lgs. 83/2026 (90 giorni) · InformazioneFiscale + Fiscozen (NASpI e estero) · registro 13/11 (viaggio con ricevuta)"
S_PASSI = "Art. 2120 c.c. (Brocardi) + Money.it 4/12/2026 + ItaliaOggi + LeggiOggi (TFR: ÷ 13,5, 0,5%, 1,5% + 75% ISTAT) · INPS (NASpI 68 giorni)"
S_CASI = "Ispettorato ITL Padova-Rovigo 2026 + LeggeInChiaro + PMI.it (convalida, 3 anni, 1 anno) · Assolombarda (13 settimane) · art. 2120 c.c. + Money.it (anticipo 70%)"
S_ERR = "INPS circ. 154/2025 + PMI.it (15 giorni) · Money.it + ItaliaOggi (5 anni, Fondo di garanzia INPS) · L. 604/1966 art. 6 (60/180 giorni)"
S_QA = "Fonti dei capitoli 02-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_BS = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Brescia", "plane"], pins=["Brescia", "Casablanca"], labels=False)
MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Tanger", "Torino", "plane"], pins=["Torino", "Tanger"], labels=False)
MED_BO = dict(view="med", hl=["ITA", "MAR"], route=["Oujda", "Bologna", "plane"], pins=["Bologna", "Oujda"], labels=False)
MAROC_T = dict(view="maroc", hl=["MAR"], pins=["Tanger"], labels=False)
MAROC_C = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BG = dict(view="north", pins=["Bergamo"], labels=False)
IT_3 = dict(view="italy", pins=["Brescia", "Bologna", "Torino"], labels=False)

DOC_ROWS = ["DATA CESSAZIONE", "INDENNITA PREAVVISO", "TFR LORDO", "RITENUTE IRPEF", "NETTO"]
DOC_TAGS = {0: "05 · CESSAZIONE", 1: "04 · PREAVVISO", 2: "03 · TFR", 3: "02 · IRPEF", 4: "01 · NETTO"}
def DOC(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="BUSTA PAGA · FINE RAPPORTO", rows=DOC_ROWS,
                focus=focus, tag=DOC_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])
def QA(at, until, role, q, a, bg="blue"):
    return dict(k="people", at=at, until=until, box=FULL, people=[role, "office"],
                say=[dict(who=0, text=q, at=0.6, bg=bg), dict(who=1, text=a, at=4.0, bg="green")])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · تخرج من الخدمة بلا ما تضيع", src=S_HOME, items=[
   PPL(0.2, "إلى ما زال ما مشترك", ["worker", "hijab"], [(0, "باغي نخرج من الخدمة", 1.0, "gold"), (1, "وحقوقي؟", 4.0, "blue")]),
   dict(k="head", text="الديميسيوني والتي إف إر", at="كيفاش تخرج من الخدمة", until="إلى ما زال ما مشترك", sub="dimissioni · preavviso · TFR"),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الدليل مهم", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="hub", at="علاش هاد الدليل مهم", until="هاد الأخطاء كلها", box=HUBB, center=["briefcase", "الخروج"],
        items=[["file-text", "ورقة باليد", "red"], ["home", "الغياب", "red"], ["clock", "البريافيزو", "gold"], ["coin-euro", "آخر خلصة", "blue"]], gap=3.0),
   dict(k="warn", text="الأخطاء كتخسر الفلوس", at="هاد الأخطاء كلها", until="وباش تفهم شحال", y=600),
   dict(k="big", text="خلصة ديال شهر", sub="TFR · تقريبا على كل عام ديال الخدمة", at="وباش تفهم شحال", until="وعندنا حتى فصل كامل"),
   *PAIR(MED_BS, "وعندنا حتى فصل كامل", "غادي نمشيو بالترتيب", "man", "نرجع للمغرب؟", "gold"),
   dict(k="cards", at="غادي نمشيو بالترتيب", until="وغادي نحسبو مع ثلاثة", box=WIDE, cols=3,
        cards=[["scale", "الطرق", "02"], ["phone", "أونلاين", "03"], ["world", "المغرب", "04"],
               ["clipboard-check", "الخطوات", "05"], ["users", "حالات خاصة", "06"], ["alert-triangle", "الأخطاء", "07"]], gap=2.0),
   dict(k="map", at="وغادي نحسبو مع ثلاثة", until="يوسف فبريشيا", box=BIGMAP, **IT_3),
   *PAIR(N_BS, "يوسف فبريشيا", "خديجة فبولونيا", "worker", "لقيت خدمة أحسن", "green"),
   *PAIR(N_BO, "خديجة فبولونيا", "وكريم فتورينو", "hijab", "بنتي صغيرة", "blue"),
   *PAIR(N_TO, "وكريم فتورينو", "وشي حاجة مهمة", "man", "ما خلصنيش!", "red"),
   dict(k="warn", text="البريافيزو كيختلف حسب الكونطرا · الأمثلة من الخيال", at="وشي حاجة مهمة", until="سيفي هاد الفيديو", y=600),
   PPL("سيفي هاد الفيديو", None, ["woman", "elder"], [(0, "سيفي الفيديو", 1.0, "green"), (1, "صيفطو للعائلة", 4.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الطرق باش تخرج", src=S_TIPI, items=[
   dict(k="chapter", num="02", title="الطرق باش تخرج", at=0.1, until="الطريقة اللولة"),
   dict(k="cards", at="الطريقة اللولة", until="ولكن خاصك تحترم البريافيزو", box=WIDE, cols=3,
        cards=[["user", "ديميسيوني", "dimissioni"], ["alert-triangle", "جوستا كاوزا", "giusta causa"], ["x", "الطرد", "licenziamento"],
               ["users", "الاتفاق", "risoluzione"], ["home", "الغياب", "fatti concludenti"]], focus=0, focus_at=3.5, gap=1.2),
   dict(k="vs", at="ولكن خاصك تحترم البريافيزو", until="الطريقة التانية", box=VSB,
        right=dict(title="البريافيزو", value="إيه", sub="preavviso", icon="clock", color="gold"),
        left=dict(title="النازبي", value="لا", sub="NASpI", icon="wallet", color="red"), gap=2.5),
   dict(k="hub", at="الطريقة التانية", until="هنا كتخرج بلا بريافيزو", box=HUBB, center=["alert-triangle", "جوستا كاوزا"],
        items=[["coin-euro", "ما خلصكش", "red"], ["building-bank", "الكونطريبوطي", "red"], ["user", "التحرش", "red"], ["trending-down", "الدرجة", "red"]], gap=2.5),
   dict(k="vs", at="هنا كتخرج بلا بريافيزو", until="ولكن خاصك تكون عندك الحجة", box=VSB,
        right=dict(title="البريافيزو", value="لا", sub="preavviso", icon="clock", color="green"),
        left=dict(title="النازبي", value="إيه", sub="NASpI", icon="wallet", color="green"), gap=2.5),
   dict(k="icons", at="ولكن خاصك تكون عندك الحجة", until="الطريقة التالتة", box=WIDE, cols=3,
        items=[["receipt", "الفيشات", "blue"], ["mail", "الرسائل", "gold"], ["users", "الشهود", "green"]], gap=1.5),
   dict(k="people", at="الطريقة التالتة", until="الطريقة الرابعة", box=R_BOX, people=["office"], say=[dict(who=0, text="ما بقيتيش معانا", at=0.8, bg="red")]),
   dict(k="calendar", at="وإلى بغيتي تطعن", until="الطريقة الرابعة", box=L_BOX, day=60, month="يوم", sub="باش تطعن فالطرد"),
   PPL("الطريقة الرابعة", "الطريقة الخامسة", ["worker", "office"], [(0, "متافقين", 1.0, "green"), (1, "فمكتب محمي", 3.5, "blue")]),
   dict(k="big", text="15", sub="يوم ديال الغياب بلا مبرر", at="الطريقة الخامسة", until="والنتيجة: النازبي"),
   dict(k="warn", text="الغياب = ديميسيوني · النازبي كتضيع", at="والنتيجة: النازبي", until="ودابا البريافيزو", y=600),
   dict(k="steps", at="ودابا البريافيزو", until="وشكون كيحددو", box=MID, steps=[
     ["كتقول: غادي نخرج", "dimissioni"], ["كتبقى خدام", "preavviso"], ["آخر نهار", "fine"]], gap=3.0, check_after=999),
   dict(k="icons", at="وشكون كيحددو", until="ولهذا، أول حاجة", box=WIDE, cols=3,
        items=[["file-text", "الكونطرا الجماعي", "blue"], ["chart-bar", "الدرجة", "gold"], ["calendar", "السنين", "green"]], gap=1.5),
   *PAIR(N_BS, "ولهذا، أول حاجة", "وإلى ما حترمتيش البريافيزو", "worker", "شحال البريافيزو ديالي؟", "blue"),
   dict(k="bars", at="وإلى ما حترمتيش البريافيزو", until="وفين ما كاينش البريافيزو", box=BARB, bars=[
     ["خدمتي البريافيزو", 100, "خلصة كاملة", "green"], ["خرجتي من غدا", 0, "تقطع شهر", "red"]]),
   dict(k="cards", at="وفين ما كاينش البريافيزو", until="إذن، قبل ما دير حتى خطوة", box=WIDE, cols=3,
        cards=[["alert-triangle", "جوستا كاوزا", "giusta causa"], ["clock", "التجربة", "periodo di prova"], ["heart", "الماما والبابا", "periodo protetto"]], gap=1.5),
   dict(k="steps", at="إذن، قبل ما دير حتى خطوة", until="ويوسف، اللي لقى", box=MID, steps=[
     ["شكون باغي يخرج؟", "1"], ["كاين سبب خطير؟", "2"], ["عندك خدمة أخرى؟", "3"]], gap=4.0, check_after=999),
   dict(k="vs", at="ويوسف، اللي لقى", until=None, box=VSB,
        right=dict(title="يوسف", value="ديميسيوني", sub="مع البريافيزو", person="worker", color="blue"),
        left=dict(title="كريم", value="جوستا كاوزا", sub="بلا بريافيزو", person="man", color="gold"), gap=3.0),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الديميسيوني أونلاين", src=S_ONL, items=[
   dict(k="chapter", num="03", title="الديميسيوني أونلاين", at=0.1, until="هاد الجزء مهم"),
   dict(k="vs", at="هاد الجزء مهم", until="فين كتديرها", box=VSB,
        right=dict(title="أونلاين", value="صحيحة", sub="procedura telematica", icon="phone", color="green"),
        left=dict(title="ورقة باليد بوحدها", value="ما كتحسبش", sub="inefficace", icon="file-text", color="red"), gap=3.0),
   dict(k="hub", at="فين كتديرها", until="وإلى ما عندكش السبيد", box=HUBB, center=["phone", "lavoro.gov.it"],
        items=[["id", "السبيد", "blue"], ["id", "الكارطا الإلكترونية", "gold"], ["file-text", "ديميسيوني إرادية", "green"], ["receipt", "الإيصال", "red"]], gap=2.0),
   dict(k="icons", at="وإلى ما عندكش السبيد", until="شنو خاصك تحضر", box=WIDE, cols=4,
        items=[["users", "الباترونا", "blue"], ["users", "السنديكا", "gold"], ["briefcase", "المستشار", "green"], ["building-bank", "الإسبيتوراتو", "red"]], gap=1.5),
   dict(k="icons", at="شنو خاصك تحضر", until="وإلى الخدمة بدات قبل", box=WIDE, cols=4,
        items=[["id", "الهوية", "blue"], ["mail", "الإيميل", "gold"], ["building-factory", "الشركة", "green"], ["receipt", "بوستا باغا", "red"]], gap=1.5),
   *PAIR(N_BS, "وإلى الخدمة بدات قبل", "ومن بعد، كتختار النوع", "worker", "خدمت من 2006", "gold"),
   dict(k="cards", at="ومن بعد، كتختار النوع", until="وهنا انتبه مزيان", box=WIDE, cols=2,
        cards=[["user", "عادية", "volontarie"], ["alert-triangle", "جوستا كاوزا", "giusta causa"]], gap=1.5),
   dict(k="calendar", at="وهنا انتبه مزيان", until="وإلى عندك بريافيزو، حسب", box=WIDE, day=31, month=1, sub="آخر نهار 30 · كتكتب 31"),
   dict(k="steps", at="وإلى عندك بريافيزو، حسب", until="وملي كتصيفط", box=MID, steps=[
     ["حسب البريافيزو", "1"], ["آخر نهار ديال الخدمة", "2"], ["النهار اللي من بعدو", "3"]], gap=2.5, check_after=999),
   dict(k="icons", at="وملي كتصيفط", until="والمعلم والإسبيتوراتو", box=WIDE, cols=3,
        items=[["receipt", "الإيصال", "green"], ["camera", "سكرين", "blue"], ["file-text", "طبعو", "gold"]], gap=1.5),
   PPL("والمعلم والإسبيتوراتو", "ودابا حاجة مزيانة", ["worker", "office"], [(0, "غادي نخرج", 1.0, "blue"), (1, "وصلني الطلب", 4.0, "green")]),
   dict(k="big", text="7", sub="أيام باش تراجع · revoca", at="ودابا حاجة مزيانة", until="مثال يوسف"),
   dict(k="steps", at="مثال يوسف", until="والثمن؟", box=MID, steps=[
     ["صيفط الديميسيوني", "18/12"], ["آخر نهار للتراجع", "25/12"]], gap=3.0, check_after=999),
   dict(k="vs", at="والثمن؟", until="وشكون اللي ما كيديرش", box=VSB,
        right=dict(title="بوحدك بالسبيد", value="0 €", sub="gratis", icon="phone", color="green"),
        left=dict(title="الباترونا", value="سول قبل", sub="spesso gratis", icon="users", color="gold"), gap=2.5),
   dict(k="cards", at="وشكون اللي ما كيديرش", until=None, box=WIDE, cols=2,
        cards=[["home", "الخدامة فالديور", "colf · badanti"], ["building-bank", "الدولة", "pubblico impiego"],
               ["clock", "التجربة", "prova"], ["heart", "الماما والبابا", "ITL"]], gap=1.5),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · المغرب والسفر", src=S_MA, items=[
   dict(k="chapter", num="04", title="المغرب والسفر", at=0.1, until="بزاف ديال الناس كيسولونا"),
   *PAIR(MED_TO, "بزاف ديال الناس كيسولونا", "نبداو بالبيرميسو", "man", "البيرميسو كيطيح؟", "red"),
   dict(k="vs", at="نبداو بالبيرميسو", until="وفالتجديد، إلى ما لقيتيش", box=VSB,
        right=dict(title="البيرميسو", value="صالح", sub="حتى التاريخ ديالو", icon="id", color="green"),
        left=dict(title="ضاعت الخدمة", value="ماشي فدقة", sub="non revocato", icon="briefcase", color="gold"), gap=3.0),
   dict(k="cards", at="وفالتجديد، إلى ما لقيتيش", until="وإلى خرجتي بالديميسيوني العادية", box=WIDE, cols=2,
        cards=[["id", "انتظار الخدمة", "attesa occupazione"], ["calendar", "عام على الأقل", "o durata NASpI"]], gap=2.0),
   dict(k="calendar", at="وإلى خرجتي بالديميسيوني العادية", until="ودابا السفر", box=WIDE, day=90, month="يوم", sub="قبل ما يسالي البيرميسو"),
   dict(k="map", at="ودابا السفر", until="وإلى كنتي فالتجديد بالوصل", box=BIGMAP, **MED_BS),
   dict(k="warn", text="بالوصل: طيارة ولا باطو مباشر · بلا شنغن", at="وإلى كنتي فالتجديد بالوصل", until="والنازبي والسفر", y=600),
   *PAIR(MAROC_T, "والنازبي والسفر", "ولكن كيبقاو عليك الواجبات", "worker", "النازبي كتوقف؟", "blue"),
   dict(k="icons", at="ولكن كيبقاو عليك الواجبات", until="إذن إلى بغيتي تمشي للمغرب", box=WIDE, cols=3,
        items=[["phone", "جاوب", "green"], ["mail", "الإيميل", "blue"], ["alert-triangle", "عقوبة", "red"]], gap=2.0),
   dict(k="people", at="إذن إلى بغيتي تمشي للمغرب", until="ودابا الفلوس", box=FULL, people=["office"], say=[dict(who=0, text="بقى قريب من التيليفون", at=0.8, bg="gold")]),
   dict(k="hub", at="ودابا الفلوس", until="وحاجة أخرى", box=HUBB, center=["building-bank", "الكونطو الإيطالي"],
        items=[["coin-euro", "آخر خلصة", "blue"], ["pig-money", "التي إف إر", "gold"], ["wallet", "النازبي", "green"], ["chart-bar", "الكونطريبوطي", "red"]], gap=2.5),
   dict(k="icons", at="وحاجة أخرى", until="ومثال يوسف: خرج", box=WIDE, cols=3,
        items=[["id", "البيرميسو", "blue"], ["calculator", "الإيزي", "gold"], ["receipt-tax", "الضرائب", "green"]], gap=1.5),
   *PAIR(N_BG, "ومثال يوسف: خرج", "ونصيحة مهمة", "worker", "خدمة جديدة", "green"),
   dict(k="hub", at="ونصيحة مهمة", until="مثال كريم", box=HUBB, center=["file-text", "الملف ديالك"],
        items=[["file-text", "الكونطرا", "blue"], ["receipt", "البوستا باغا", "gold"], ["receipt", "الإيصال", "green"], ["coin-euro", "آخر خلصة", "red"]], gap=2.0),
   *PAIR(MED_TO, "مثال كريم", "إلى عجبك هاد الشرح", "man", "الصيف فطنجة", "gold"),
   dict(k="steps", at="الحل: يخرج", until="إلى عجبك هاد الشرح", box=L_BOX, steps=[
     ["جوستا كاوزا أونلاين", "1"], ["النازبي", "68"], ["الكونطو مفتوح", "3"], ["جدد البيرميسو", "4"]], gap=2.0, check_after=999),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والتي إف إر", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والتي إف إر", at=0.1, until="الخطوة اللولة"),
   dict(k="people", at="الخطوة اللولة", until="الخطوة التانية", box=R_BOX, people=["worker"], say=[dict(who=0, text="شحال البريافيزو؟", at=0.8, bg="blue")]),
   dict(k="icons", at="الخطوة اللولة", until="الخطوة التانية", box=L_BOX, cols=2,
        items=[["file-text", "الكونطرا", "blue"], ["users", "السنديكا", "gold"]], gap=1.5),
   dict(k="steps", at="الخطوة التانية", until="الخطوة الرابعة", box=MID, steps=[
     ["صيفط أونلاين", "SPID"], ["سيفي الإيصال", "2"], ["سبعة أيام", "7"]], gap=3.0, check_after=999),
   PPL("الخطوة الرابعة", "الخطوة الخامسة", ["worker", "office"], [(0, "نخرج قبل؟", 1.0, "blue"), (1, "كتبها ليك", 4.0, "green")]),
   dict(k="icons", at="الخطوة الخامسة", until="الخطوة السادسة", box=WIDE, cols=3,
        items=[["key", "رجع الحوايج", "blue"], ["file-text", "نسخة الوراق", "gold"], ["check", "آخر نهار", "green"]], gap=1.5),
   DOC(0, "الخطوة السادسة", "فيها الخلصة ديال الأيام الأخيرة"),
   DOC(1, "فيها الخلصة ديال الأيام الأخيرة", "ودابا التي إف إر"),
   DOC(2, "ودابا التي إف إر", "كيفاش كيتحسب"),
   dict(k="steps", at="كيفاش كيتحسب", until="مثال يوسف: كيشد", box=MID, steps=[
     ["الأجرة ديال العام", "÷ 13,5"], ["ناقص للإينبس", "0,5%"], ["الزيادة كل عام", "1,5% + 75% ISTAT"]], gap=4.0, check_after=999),
   *PAIR(N_BS, "مثال يوسف: كيشد", "يعني عشرين ألف", "worker", "1.600 أورو", "gold"),
   dict(k="bars", at="يعني عشرين ألف", until="وإلى خدم خمسة", box=BARB, bars=[
     ["العام", 20800, "20.800 €", "blue"], ["÷ 13,5", 1541, "1.540,74 €", "gold"], ["ناقص الإينبس", 1437, "1.436,74 €", "green"]]),
   dict(k="big", text="7.184 €", sub="5 سنين · برّوتّو · بلا الزيادة", at="وإلى خدم خمسة", until="والضريبة على التي إف إر"),
   DOC(3, "والضريبة على التي إف إر", "ومثال آخر بالتواريخ"),
   dict(k="calendar", at="ومثال آخر بالتواريخ", until="إلى آخر نهار ديال الخدمة هو", box=WIDE, day=18, month=12, sub="الديميسيوني · التراجع حتى 25/12"),
   dict(k="steps", at="إلى آخر نهار ديال الخدمة هو", until="وإمتى كيتخلص", box=MID, steps=[
     ["آخر نهار", "2/1"], ["التاريخ فالطلب", "3/1"], ["الخدمة الجديدة", "3/1"]], gap=3.0, check_after=999),
   DOC(4, "وإمتى كيتخلص", "الخطوة السابعة"),
   dict(k="big", text="68", sub="يوم · الطلب ديال النازبي", at="الخطوة السابعة", until="الخطوة التامنة"),
   dict(k="people", at="الخطوة التامنة", until=None, box=FULL, people=["man"], say=[dict(who=0, text="ما وصلونيش الفلوس؟", at=0.6, bg="red")]),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="الحالة اللولة"),
   dict(k="people", at="الحالة اللولة", until="يعني كتعطي الديميسيوني للمعلم", box=FULL, people=["hijab", "man"],
        say=[dict(who=0, text="حاملة", at=1.0, bg="blue"), dict(who=1, text="ولد تحت 3 سنين", at=3.5, bg="gold")]),
   dict(k="steps", at="يعني كتعطي الديميسيوني للمعلم", until="وبلا هاد التأكيد", box=MID, steps=[
     ["الديميسيوني للمعلم", "1"], ["الطلب للإسبيتوراتو", "2"], ["اللقاء", "3"], ["التأكيد", "ITL"]], gap=2.5, check_after=999),
   dict(k="warn", text="بلا التأكيد: الديميسيوني ما كتحسبش", at="وبلا هاد التأكيد", until="وزيد، إلى خرجتي فالحمل", y=600),
   dict(k="vs", at="وزيد، إلى خرجتي فالحمل", until="مثال خديجة", box=VSB,
        right=dict(title="البريافيزو", value="لا", sub="قبل عام ديال الولد", icon="clock", color="green"),
        left=dict(title="النازبي", value="إيه", sub="إلى كانو الشروط", icon="wallet", color="green"), gap=3.0),
   *PAIR(N_BO, "مثال خديجة", "إذن حتى لمارس", "hijab", "بنتي تزادت فمارس", "blue"),
   dict(k="steps", at="إذن حتى لمارس", until="الحالة التانية", box=MID, steps=[
     ["بلا بريافيزو + النازبي", "3/2027"], ["التأكيد ديال الإسبيتوراتو", "3/2029"]], gap=3.0, check_after=999),
   dict(k="people", at="الحالة التانية", until="الحالة التالتة", box=R_BOX, people=["woman"], say=[dict(who=0, text="ورقة مكتوبة", at=0.8, bg="gold")]),
   dict(k="icons", at="الحالة التانية", until="الحالة التالتة", box=L_BOX, cols=2,
        items=[["file-text", "ورقة", "blue"], ["clock", "البريافيزو", "gold"], ["check", "نسخة موقعة", "green"]], gap=1.8),
   dict(k="cards", at="الحالة التالتة", until="الحالة الرابعة", box=WIDE, cols=2,
        cards=[["clock", "بلا بريافيزو", "prova"], ["file-text", "ورقة مكتوبة", "non online"]], gap=1.5),
   dict(k="vs", at="الحالة الرابعة", until="الحالة الخامسة", box=VSB,
        right=dict(title="سالات فالتاريخ", value="النازبي", sub="إلى كانو الشروط", icon="calendar", color="green"),
        left=dict(title="خرجتي قبل بلا سبب", value="تقدر تخسر", sub="", icon="x", color="red"), gap=3.0),
   dict(k="big", text="13", sub="سيمانة فالخدمة الجديدة · من 2025", at="الحالة الخامسة", until="الحالة السادسة"),
   dict(k="vs", at="الحالة السادسة", until="الحالة السابعة", box=VSB,
        right=dict(title="بلا صندوق", value="الشركة", sub="TFR", icon="building-factory", color="blue"),
        left=dict(title="مع صندوق", value="الصندوق", sub="fondo pensione", icon="pig-money", color="gold"), gap=2.5),
   dict(k="hub", at="الحالة السابعة", until="الحالة التامنة", box=HUBB, center=["pig-money", "قبل الوقت"],
        items=[["percentage", "سبعين فالمية", "gold"], ["calendar", "8 سنين", "blue"], ["home", "الدار اللولة", "green"], ["stethoscope", "العلاج", "red"]], gap=2.0),
   *PAIR(N_TO, "الحالة التامنة", "الحالة التاسعة", "worker", "نبدل غير المدينة", "blue"),
   PPL("الحالة التاسعة", None, ["office", "worker"], [(0, "دير الديميسيوني", 1.0, "red"), (1, "نسول السنديكا", 4.0, "green")]),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وإلى ما خلصوكش", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء وإلى ما خلصوكش", at=0.1, until="الغلطة اللولة"),
   dict(k="vs", at="الغلطة اللولة", until="الغلطة التانية", box=VSB,
        right=dict(title="أونلاين", value="صحيحة", sub="", icon="phone", color="green"),
        left=dict(title="ورقة باليد", value="ما كاينة", sub="", icon="file-text", color="red"), gap=2.5),
   dict(k="big", text="15+", sub="يوم ديال الغياب · النازبي كتضيع", at="الغلطة التانية", until="الغلطة التالتة"),
   dict(k="warn", text="خرجتي من غدا = كيقطع الأيام", at="الغلطة التالتة", until="الغلطة الرابعة", y=600),
   *PAIR(N_TO, "الغلطة الرابعة", "الغلطة الخامسة", "man", "جوستا كاوزا", "gold"),
   dict(k="icons", at="الغلطة الخامسة", until="الغلطة السادسة", box=WIDE, cols=3,
        items=[["receipt", "الفيشات", "blue"], ["mail", "الرسائل", "gold"], ["building-bank", "الكونطو", "green"]], gap=1.5),
   dict(k="big", text="7", sub="أيام برك باش تلغي", at="الغلطة السادسة", until="الغلطة السابعة"),
   dict(k="calendar", at="الغلطة السابعة", until="الغلطة التامنة", box=WIDE, day=1, month="نهار", sub="من بعد آخر نهار ديال الخدمة"),
   dict(k="people", at="الغلطة التامنة", until="الغلطة التاسعة", box=FULL, people=["worker"], say=[dict(who=0, text="فين الإيصال؟", at=0.6, bg="red")]),
   DOC(2, "الغلطة التاسعة", "الغلطة العاشرة"),
   *PAIR(MED_BO, "الغلطة العاشرة", "الغلطة الحادية عشر", "woman", "سديت الكونطو؟", "red"),
   dict(k="people", at="الغلطة الحادية عشر", until="الغلطة التانية عشر", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="خرجت وصافي", at=0.8, bg="red"), dict(who=1, text="خاص التأكيد", at=3.5, bg="gold")]),
   dict(k="warn", text="ما تخلص حتى واحد على الديميسيوني", at="الغلطة التانية عشر", until="ودابا، إلى المعلم", y=600),
   dict(k="steps", at="ودابا، إلى المعلم", until="ثالثا، عندك خمس", box=MID, steps=[
     ["طلب مكتوب", "PEC"], ["الإسبيتوراتو ولا المحامي", "2"]], gap=4.0, check_after=999),
   dict(k="big", text="5", sub="سنين باش تطالب بالتي إف إر", at="ثالثا، عندك خمس", until="وفالطلب المكتوب"),
   dict(k="icons", at="وفالطلب المكتوب", until="وإلى الشركة فلسات", box=WIDE, cols=4,
        items=[["user", "السمية", "blue"], ["calendar", "الفترة", "gold"], ["coin-euro", "شحال", "green"], ["receipt", "الإيصال", "red"]], gap=1.5),
   dict(k="hub", at="وإلى الشركة فلسات", until="وإلى المعلم طردك", box=HUBB, center=["building-bank", "صندوق الضمانة"],
        items=[["pig-money", "التي إف إر", "gold"], ["coin-euro", "تلت شهور", "blue"], ["users", "الباترونا", "green"], ["file-text", "الملف", "red"]], gap=2.0),
   dict(k="steps", at="وإلى المعلم طردك", until=None, box=MID, steps=[
     ["الطعن كتابة", "60"], ["القاضي ولا الصلح", "180"]], gap=4.0, check_after=999),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   QA("السؤال اللول", "السؤال التاني", "worker", "نقول السبب؟", "ماشي ضروري", "blue"),
   QA("السؤال التاني", "السؤال التالت", "elder", "ما عنديش السبيد", "الباترونا", "gold"),
   QA("السؤال التالت", "السؤال الرابع", "woman", "ورقة باليد؟", "وأونلاين ضروري", "blue"),
   *PAIR(N_BG, "السؤال الرابع", "السؤال الخامس", "man", "نبدا من غدا؟", "gold"),
   QA("السؤال الخامس", "السؤال السادس", "student", "النازبي؟", "غير الجوستا كاوزا", "red"),
   QA("السؤال السادس", "السؤال السابع", "man", "كنت مريض", "جيب الحجة", "blue"),
   *PAIR(MAROC_C, "السؤال السابع", "السؤال التامن", "worker", "التي إف إر للمغرب؟", "gold"),
   QA("السؤال التامن", "السؤال التاسع", "hijab", "ندمت من بعد 10 أيام", "7 أيام برك", "red"),
   QA("السؤال التاسع", "السؤال العاشر", "woman", "أنا بادانتي", "ورقة مكتوبة", "blue"),
   QA("السؤال العاشر", "السؤال الحادي عشر", "worker", "البيرميسو كيسالي", "90 يوم قبل", "gold"),
   QA("السؤال الحادي عشر", "السؤال الثاني عشر", "man", "التي إف إر ديالي؟", "حقك ديما", "green"),
   QA("السؤال الثاني عشر", "السؤال التالت عشر", "hijab", "شحال كتسني؟", "صيفط بكري", "blue"),
   QA("السؤال التالت عشر", "السؤال الرابع عشر", "farmer", "الكونطرا سالات", "كتسالي بوحدها", "gold"),
   QA("السؤال الرابع عشر", "السؤال الخامس عشر", "worker", "الشركة فلسات", "صندوق الإينبس", "red"),
   dict(k="vs", at="السؤال الخامس عشر", until="وإلى عندك سؤال آخر", box=VSB,
        right=dict(title="المعلم القديم", value="يعفيك", sub="كتابة", person="office", color="blue"),
        left=dict(title="المعلم الجديد", value="يبدل التاريخ", sub="", person="clerk", color="gold"), gap=3.0),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك فالكومونتير", sub="ونجاوبوك فالفيديو الجاي"),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: الطريقة"),
   dict(k="rows", at="واحد: الطريقة", until="ستة: الحالات الخاصة", y=210, gap=110, size=42, rows=[
     ("الطريقة", "1", "واحد: الطريقة"),
     ("البريافيزو", "2", "جوج: البريافيزو"),
     ("أونلاين + الإيصال", "3", "تلاتة: السبيد"),
     ("التاريخ", "4", "ربعة: التاريخ"),
     ("7 أيام", "5", "خمسة: السبعة أيام"),
   ]),
   dict(k="rows", at="ستة: الحالات الخاصة", until="ونرجعو للتلاتة ديالنا", y=210, gap=110, size=42, rows=[
     ("الحالات الخاصة", "6", "ستة: الحالات الخاصة"),
     ("آخر خلصة والتي إف إر", "7", "سبعة: آخر بوستا باغا"),
     ("النازبي", "8", "تمنية: النازبي"),
     ("البيرميسو", "9", "تسعة: البيرميسو"),
   ]),
   dict(k="map", at="ونرجعو للتلاتة ديالنا", until="ونعاودو الأرقام المهمة", box=BIGMAP, **IT_3),
   dict(k="cards", at="ونعاودو الأرقام المهمة", until="إلى عاونك هاد الدليل", box=WIDE, cols=2,
        cards=[["calendar", "7 أيام", "revoca"], ["home", "15 يوم", "assenza"], ["calculator", "÷ 13,5", "TFR"], ["clock", "5 سنين", "TFR"]], gap=1.8),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="وقول لينا", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("وقول لينا", "سيفي هاد الفيديو", ["worker", "hijab"], [(0, "خرجت من الخدمة", 1.5, "gold"), (1, "وكيفاش دازت؟", 3.5, "blue")]),
   dict(k="map", at="سيفي هاد الفيديو", until="محتوى إخباري", box=BIGMAP, **MED_BS),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية", at="محتوى إخباري", until=None, y=600),
 ]),
]

THUMB = dict(
  title=[("باغي تخرج من الخدمة؟", (236, 196, 96)), "الديميسيوني أونلاين والبريافيزو", "والتي إف إر ديالك"],
  num="1.437 €", numsub="على كل عام · مثال 1.600 أورو",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
