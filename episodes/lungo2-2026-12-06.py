import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-06-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-06-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-06-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · INPS news 11/2/2026 (circ. 16/2026) · art. 74 e 75 D.Lgs. 151/2001"
S_REQ = "INPS news 11/2/2026 · LeggiOggi 17/2/2026 · Money.it 16/2/2026 · InformazioneFiscale 12/2/2026 · Comune di Verona · calcoli nostri"
S_DOC = "LeggiOggi 17/2/2026 · Comune di Verona modulo 2026 · Comune di Castelfranco Piandiscò · CGIL Roma e Lazio"
S_MA = "Min. Lavoro ISEE · CGN/InvestireOggi (immobili esteri) · Comune di Verona · Min. Giustizia (nascita) · Code nationalité art. 6 · LesMRE"
S_PASSI = "LeggiOggi · Money.it · NostroFiglio · Dipendenti.it · InformazioneFiscale (non reddito) · calcoli nostri"
S_CASI = "INPS scheda Assegno di maternità dello Stato · Brocardi art. 75 · TiConsiglio 26/5/2026 · Dipendenti.it 25/10/2026 · INPS (bonus nuovi nati, AUU, bonus mamme)"
S_ERR = "LeggiOggi · Comune di Verona · CGIL Roma e Lazio · Money.it · INPS"
S_QA = "Fonti dei capitoli 02-07 · INPS · LeggiOggi · Money.it · Comune di Verona · TiConsiglio · Dipendenti.it"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880); HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830)

MED_OU = dict(view="med", hl=["ITA", "MAR"], route=["Oujda", "Torino", "plane"], pins=["Oujda", "Torino"], labels=False)
MED_NA = dict(view="med", hl=["ITA", "MAR"], route=["Nador", "Padova", "plane"], pins=["Nador", "Padova"], labels=False)
MED_CA = dict(view="med", hl=["ITA", "MAR"], route=["Milano", "Casablanca", "plane"], pins=["Casablanca", "Milano"], labels=False)
MED_BS = dict(view="med", hl=["ITA", "MAR"], route=["Brescia", "Casablanca", "plane"], pins=["Casablanca", "Brescia"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_4 = dict(view="north", pins=["Torino", "Milano", "Bologna", "Brescia"], labels=False)
N_TM = dict(view="north", pins=["Torino", "Milano"], labels=False)
IT_4 = dict(view="italy", pins=["Torino", "Roma", "Napoli", "Palermo"], labels=False)

MOD_ROWS = ["DATI DELLA RICHIEDENTE", "DATI DEL FIGLIO", "TITOLO DI SOGGIORNO", "ATTESTAZIONE ISEE", "ALTRE INDENNITA DI MATERNITA", "IBAN E FIRMA"]
MOD_TAGS = ["06 · DATI", "05 · FIGLIO", "04 · PERMESSO", "03 · ISEE", "02 · INDENNITA", "01 · IBAN"]
def MOD(focus, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="DOMANDA ASSEGNO DI MATERNITA", rows=MOD_ROWS,
                focus=focus, tag=MOD_TAGS[focus], done=list(range(focus)), warn=[], doc_at=0.4)
def PAIR(mapd, at, until, role, text, bg="gold"):
    return [dict(k="map", at=at, until=until, box=L_BOX, **mapd),
            dict(k="people", at=at, until=until, box=R_BOX, people=[role], say=[dict(who=0, text=text, at=0.8, bg=bg)])]
def PPL(at, until, roles, says):
    return dict(k="people", at=at, until=until, box=FULL, people=roles,
                say=[dict(who=w, text=t, at=a, bg=b) for (w, t, a, b) in says])

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · شكون عندو الحق", src=S_HOME, items=[
   dict(k="head", text="أسينيو الأمومة ديال الكوموني", at=0.2, until="هادي فلوس كتعطيها الدولة", sub="Assegno di maternità dei Comuni 2026"),
   PPL("هادي فلوس كتعطيها الدولة", "إلى ما زال ما مشترك", ["hijab", "woman"], [(0, "تزاد ليا ولد", 0.8, "green"), (1, "وما خدامةش؟", 3.5, "blue")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شحال هاد الفلوس", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="cards", at="شحال هاد الفلوس", until="والشرط الكبير هو الإيزي", box=WIDE, cols=3,
        cards=[["calendar", "فالشهر", "413,10 €"], ["clock", "شحال من شهر", "5"], ["coin-euro", "المجموع", "2.065,50 €"]], gap=2.5),
   dict(k="big", text="20.668,26 €", sub="الإيزي · العتبة ديال هاد العام", at="والشرط الكبير هو الإيزي", until="كاين اللي كتقول"),
   PPL("كاين اللي كتقول", "والطلب ما كيتديرش", ["hijab", "office"], [(0, "ما خدامةش", 0.8, "red"), (1, "عندك الحق", 4.0, "green")]),
   dict(k="vs", at="والطلب ما كيتديرش", until="وكاين حتى أسينيو آخر", box=VSB,
        right=dict(title="الطلب", value="الكوموني", sub="Comune di residenza", icon="home", color="green"),
        left=dict(title="الخلاص", value="الإينبس", sub="INPS paga", icon="building-bank", color="gold"), gap=3.0),
   dict(k="cards", at="وكاين حتى أسينيو آخر", until="باش يكون الشرح واضح", box=WIDE, cols=2,
        cards=[["home", "ديال الكوموني", "art. 74 · ISEE"], ["building-bank", "ديال الدولة", "art. 75 · contributi"]], gap=3.0),
   dict(k="map", at="باش يكون الشرح واضح", until="الحالة الأولى: سلمى", box=BIGMAP, **N_4),
   *PAIR(N_TO, "الحالة الأولى: سلمى", "الحالة التانية: خديجة", "hijab", "سلمى · طورينو", "green"),
   *PAIR(N_BO, "الحالة التانية: خديجة", "الحالة التالتة: نوال", "woman", "خديجة · بولونيا", "blue"),
   *PAIR(N_BS, "الحالة التالتة: نوال", "والحالة الرابعة: حنان", "hijab", "نوال · بريشا", "gold"),
   *PAIR(N_MI, "والحالة الرابعة: حنان", "فهاد الدليل غادي نشوفو", "woman", "حنان · ميلانو", "green"),
   dict(k="steps", at="فهاد الدليل غادي نشوفو", until="الرابع: المغرب", box=MID, steps=[
     ["شكون عندو الحق", "01"], ["الشروط", "02"], ["الوراق والموديل", "03"]], gap=2.5, check_after=999),
   dict(k="map", at="الرابع: المغرب", until="الخامس: الخطوات", box=BIGMAP, **MED_OU),
   dict(k="steps", at="الخامس: الخطوات", until="وقبل ما نبداو", box=MID, steps=[
     ["الخطوات والفلوس", "05"], ["حالات خاصة", "06"], ["الأخطاء", "07"], ["سؤال وجواب", "08"], ["اللائحة", "09"]], gap=1.6, check_after=999),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية", at="وقبل ما نبداو", until="التانية: سيفي", y=600),
   PPL("التانية: سيفي", None, ["girl", "hijab"], [(0, "سيفي الفيديو", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط بالتفصيل", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط بالتفصيل", at=0.1, until="الشرط الأول: الحدث"),
   dict(k="cards", at="الشرط الأول: الحدث", until="والأرقام ديال هاد العام", box=WIDE, cols=3,
        cards=[["heart", "الولادة", "nascita"], ["users", "التبني", "adozione"], ["home", "الكفالة قبل التبني", "affidamento preadottivo"]], gap=2.5),
   dict(k="calendar", at="والأرقام ديال هاد العام", until="الشرط التاني: الريزيدينسا", box=WIDE, day=31, month=12, sub="الولادات من 1 يناير حتى 31 دجنبر"),
   dict(k="map", at="الشرط التاني: الريزيدينسا", until="الشرط التالت: الوراق", box=BIGMAP, **IT_4),
   dict(k="cards", at="الشرط التالت: الوراق", until="والبيرميسو العادي مقبول", box=WIDE, cols=4,
        cards=[["id", "إيطالية", "cittadina italiana"], ["world", "أوروبية", "cittadina UE"], ["certificate", "الكارطا ديال الإقامة", "UE lungo periodo"], ["file-text", "البيرميسو العادي", "chiedi al Comune"]], gap=2.0),
   PPL("والبيرميسو العادي مقبول", "وإلى كان البيرميسو ديالك فالتجديد", ["hijab", "clerk"], [(0, "بيرميسو ديال الخدمة؟", 0.8, "blue"), (1, "سولي الكوموني", 4.5, "gold")]),
   dict(k="icons", at="وإلى كان البيرميسو ديالك فالتجديد", until="الشرط الرابع: الإيزي", box=ICB, cols=2,
        items=[["file-text", "البيرميسو القديم", "gold"], ["receipt", "الوصل ديال البوسطة", "green"]], gap=2.5),
   dict(k="big", text="20.668,26 €", sub="الإيزي · فيها الولد الجديد", at="الشرط الرابع: الإيزي", until="وعلاش هادشي مهم"),
   *PAIR(N_TO, "وعلاش هادشي مهم", "الشرط الخامس، وهو اللي", "hijab", "9.000 أورو", "green"),
   dict(k="vs", at="الشرط الخامس، وهو اللي", until="والتعويض العادي ديال الأمومة", box=VSB,
        right=dict(title="بلا تعويض", value="2.065,50 €", sub="الأسينيو كامل", icon="check", color="green"),
        left=dict(title="تعويض صغير", value="الفرق", sub="quota differenziale", icon="calculator", color="gold"), gap=4.0),
   dict(k="big", text="80%", sub="من الخلصة · 5 شهور", at="والتعويض العادي ديال الأمومة", until="خديجة: ألف وميتين"),
   dict(k="bars", at="خديجة: ألف وميتين", until="نوال: ربع مية فالشهر", box=BARB,
        bars=[["التعويض ديال خديجة", 4800, "4.800 €", "blue"], ["أسينيو الكوموني", 2065.5, "2.065,50 €", "gold"]]),
   dict(k="bars", at="نوال: ربع مية فالشهر", until="وشكون اللي كيطلب", box=BARB,
        bars=[["التعويض ديال نوال", 1600, "1.600 €", "blue"], ["أسينيو الكوموني", 2065.5, "2.065,50 €", "gold"], ["الفرق", 465.5, "465,50 €", "green"]]),
   PPL("وشكون اللي كيطلب", "إذن هادو هوما الشروط", ["hijab", "man"], [(0, "الماما", 0.8, "green"), (1, "الباباه غير فحالات", 4.5, "gold")]),
   dict(k="hub", at="إذن هادو هوما الشروط", until=None, box=HUBB, center=["clipboard-check", "الشروط"],
        items=[["heart", "الحدث", "red"], ["home", "الريزيدينسا", "green"], ["certificate", "البيرميسو", "blue"], ["file-text", "الإيزي", "gold"], ["briefcase", "الحماية", "red"]], gap=0.5),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق والموديل", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق والموديل", at=0.1, until="الورقة الأولى"),
   dict(k="hub", at="الورقة الأولى", until="الورقة التانية", box=HUBB, center=["file-text", "الموديل"],
        items=[["home", "الكوموني", "green"], ["world", "السيت", "blue"], ["users", "الكاف", "gold"]], gap=1.2),
   dict(k="cards", at="الورقة التانية", until="الورقة الخامسة", box=WIDE, cols=3,
        cards=[["file-text", "الإيزي", "ISEE"], ["id", "الهوية", "passaporto"], ["certificate", "البيرميسو", "permesso"]], gap=3.0),
   PPL("الورقة الخامسة", "الورقة السادسة", ["hijab", "clerk"], [(0, "الكونطو ديال الراجل؟", 1.0, "blue"), (1, "لا، باسمك", 5.0, "red")]),
   dict(k="icons", at="الورقة السادسة", until="وبعض الكومونات كيطلبو", box=ICB, cols=2,
        items=[["receipt", "التعويض اللي خديتي", "gold"], ["scale", "قرار التبني", "blue"]], gap=4.0),
   dict(k="icons", at="وبعض الكومونات كيطلبو", until="دابا كيفاش تعمري", box=ICB, cols=2,
        items=[["users", "الحالة العائلية", "blue"], ["scale", "حكم الفراق", "gold"]], gap=2.5),
   dict(k="head", text="كيفاش تعمري الموديل", at="دابا كيفاش تعمري", until="الجزء الأول", sub="Domanda assegno di maternità"),
   MOD(0, "الجزء الأول", "الجزء التاني"),
   MOD(1, "الجزء التاني", "الجزء التالت"),
   MOD(2, "الجزء التالت", "الجزء الرابع"),
   MOD(3, "الجزء الرابع", "الجزء الخامس"),
   MOD(4, "الجزء الخامس", "والجزء السادس"),
   MOD(5, "والجزء السادس", "وإلى كانت الإيزي ديالك فيها غلط"),
   dict(k="warn", text="صححي الإيزي قبل الطلب", at="وإلى كانت الإيزي ديالك فيها غلط", until="وهنا نقطة مهمة", y=600),
   dict(k="warn", text="تصريح تحت المسؤولية ديالك", at="وهنا نقطة مهمة", until="وفين كتقدمي الطلب", y=600),
   dict(k="cards", at="وفين كتقدمي الطلب", until="ونصيحة عملية", box=WIDE, cols=3,
        cards=[["world", "أونلاين", "SPID / CIE"], ["mailbox", "المكتب", "protocollo"], ["users", "الكاف", "CAF"]], gap=2.5),
   dict(k="icons", at="ونصيحة عملية", until="وإلى ما كتعرفيش تقراي", box=ICB, cols=2,
        items=[["camera", "صوري الوراق", "blue"], ["receipt", "الرقم ديال الطلب", "gold"]], gap=3.0),
   PPL("وإلى ما كتعرفيش تقراي", "وتذكري: الموديل", ["hijab", "office"], [(0, "عاونيني نقرا", 1.0, "gold"), (1, "مرحبا", 3.5, "green")]),
   dict(k="big", text="2026", sub="الموديل ديال هاد العام", at="وتذكري: الموديل", until=None),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · المغرب: الدار والولادة والقنصلية", src=S_MA, items=[
   dict(k="chapter", num="04", title="المغرب", at=0.1, until="نبداو بالإيزي"),
   dict(k="hub", at="نبداو بالإيزي", until="يعني إلى عندك دار فالمغرب", box=HUBB, center=["file-text", "الإيزي"],
        items=[["report-money", "المداخيل", "blue"], ["home", "الديور", "gold"], ["credit-card", "الكونطويات", "green"], ["pig-money", "الادخار", "red"]], gap=1.5),
   dict(k="cards", at="يعني إلى عندك دار فالمغرب", until="المثال ديالنا", box=WIDE, cols=3,
        cards=[["home", "دار", "immobile all'estero"], ["users", "حصة فدار", "quota"], ["building-bank", "كونطو", "conto estero"]], gap=2.0),
   *PAIR(MED_OU, "المثال ديالنا", "وعلاش هادشي مهم", "hijab", "حصة فدار وجدة", "gold"),
   dict(k="vs", at="وعلاش هادشي مهم", until="الحاجة التانية: الولادة فالمغرب", box=VSB,
        right=dict(title="صرحتي", value="عادي", sub="الإيزي صحيحة", icon="check", color="green"),
        left=dict(title="خبيتي", value="ترجعي الفلوس", sub="+ عقوبات", icon="x", color="red"), gap=4.0),
   dict(k="map", at="الحاجة التانية: الولادة فالمغرب", until="انتبهي: الشروط ديال", box=BIGMAP, **MED_CA),
   PPL("انتبهي: الشروط ديال", "الحاجة التالتة: التصريح", ["hijab", "clerk"], [(0, "نولد فالمغرب؟", 0.8, "blue"), (1, "سولي بالكتابة", 6.0, "gold")]),
   dict(k="cards", at="الحاجة التالتة: التصريح", until="الحاجة الرابعة: التسجيل", box=WIDE, cols=2,
        cards=[["building-hospital", "السبيطار", "3 giorni"], ["home", "الكوموني", "10 giorni"]], gap=3.0),
   dict(k="map", at="الحاجة الرابعة: التسجيل", until="خاصك تسجليه فالقنصلية", box=BIGMAP, **MED_BS),
   dict(k="icons", at="خاصك تسجليه فالقنصلية", until="ومن بعد كتقدري تطلبي الباسبور", box=ICB, cols=4,
        items=[["file-text", "الدفتر العائلي", "green"], ["certificate", "عقد الزيادة", "blue"], ["id", "البطاقات الوطنية", "gold"], ["heart", "عقد الزواج", "red"]], gap=1.5),
   dict(k="big", text="الباسبور", sub="المغربي ديال الولد", at="ومن بعد كتقدري تطلبي الباسبور", until="الحاجة الخامسة: الوراق"),
   PPL("الحاجة الخامسة: الوراق", "والحاجة السادسة", ["man", "office"], [(0, "الوراق ديال الولد؟", 0.8, "blue"), (1, "قبل السفر", 4.0, "gold")]),
   PPL("والحاجة السادسة", "والتسجيل فالقنصلية ما عندو", ["elder", "hijab"], [(0, "جيت نعاون", 0.8, "green"), (1, "فيزا 90 يوم", 4.5, "gold")]),
   dict(k="vs", at="والتسجيل فالقنصلية ما عندو", until="وخلاصة هاد الفصل", box=VSB,
        right=dict(title="الأسينيو", value="الكوموني", sub="فإيطاليا", icon="home", color="green"),
        left=dict(title="التسجيل", value="القنصلية", sub="ديريه بكري", icon="e-passport", color="gold"), gap=3.0),
   dict(k="steps", at="وخلاصة هاد الفصل", until="إلى عجبك هاد الشرح", box=MID, steps=[
     ["صرحي بكلشي فالمغرب", "1"], ["سولي قبل الولادة برا", "2"], ["سجلي الولد فالجوج", "3"]], gap=2.5, check_after=999),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والوقت والفلوس", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والوقت والفلوس", at=0.1, until="الخطوة الأولى"),
   dict(k="steps", at="الخطوة الأولى", until="الخطوة الخامسة", box=MID, steps=[
     ["التصريح بالولادة", "1"], ["الإيزي الجديدة", "2"], ["الموديل", "3"], ["الطلب فالكوموني", "4"]], gap=6.0, check_after=999),
   PPL("الخطوة الخامسة", "الخطوة السادسة", ["clerk", "hijab"], [(0, "خاصنا ورقة", 0.8, "gold"), (1, "ها هي", 3.5, "green")]),
   dict(k="icons", at="الخطوة السادسة", until="الخطوة السابعة", box=ICB, cols=2,
        items=[["home", "الكوموني كيوافق", "green"], ["building-bank", "كيصيفط للإينبس", "blue"]], gap=2.5),
   dict(k="big", text="45", sub="يوم · من نهار يوصل الملف للإينبس", at="الخطوة السابعة", until="وكيفاش كتجي الفلوس"),
   dict(k="vs", at="وكيفاش كتجي الفلوس", until="دابا الوقت، وهادي", box=VSB,
        right=dict(title="غالبا", value="دفعة وحدة", sub="المبلغ كامل", icon="coin-euro", color="green"),
        left=dict(title="ماشي", value="كل شهر", sub="", icon="calendar", color="gold"), gap=3.0),
   dict(k="big", text="6", sub="شهور · من نهار الولادة", at="دابا الوقت، وهادي", until="سلمى: تزاد ليها الولد"),
   dict(k="calendar", at="سلمى: تزاد ليها الولد", until="ولد تزاد نهار خمستاش", box=WIDE, day=20, month=3, sub="سلمى · آخر أجل · 2027"),
   dict(k="calendar", at="ولد تزاد نهار خمستاش", until="وولد تزاد نهار عشرة", box=WIDE, day=15, month=1, sub="ولد يوليوز · آخر أجل"),
   dict(k="calendar", at="وولد تزاد نهار عشرة", until="ونصيحة: ما تستناي", box=WIDE, day=10, month=12, sub="ولد يونيو · بقاو 4 أيام"),
   PPL("ونصيحة: ما تستناي", "دابا الفلوس", ["hijab", "office"], [(1, "بداي من الشهر الأول", 1.0, "green")]),
   dict(k="bars", at="دابا الفلوس", until="وهاد الفلوس ماشي دخل", box=BARB,
        bars=[["فالشهر", 413.1, "413,10 €", "blue"], ["5 شهور", 2065.5, "2.065,50 €", "green"]]),
   dict(k="big", text="0 €", sub="ضريبة · ماشي دخل ديال الضرائب", at="وهاد الفلوس ماشي دخل", until="وبالنسبة لنوال"),
   *PAIR(N_BS, "وبالنسبة لنوال", "وشحال هاد الفلوس كتمثل", "hijab", "465,50 أورو", "green"),
   dict(k="big", text="172 €", sub="تقريبا فالشهر على 12 شهر", at="وشحال هاد الفلوس كتمثل", until="وما خاصكش تخلصي"),
   dict(k="warn", text="ما تخلصيش حتى وسيط", at="وما خاصكش تخلصي", until="مثال كامل مع سلمى", y=600),
   *PAIR(N_TO, "مثال كامل مع سلمى", "ونعاودو الخطوات بالزربة", "hijab", "طلبت فنونبر", "green"),
   dict(k="steps", at="ونعاودو الخطوات بالزربة", until=None, box=MID, steps=[
     ["الولادة", "1"], ["الإيزي", "2"], ["الموديل", "3"], ["الطلب", "4"], ["الجواب", "5"], ["الخلاص", "6"]], gap=1.5, check_after=999),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة وأسينيو الدولة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="الحالة الأولى: أسينيو"),
   dict(k="vs", at="الحالة الأولى: أسينيو", until="هاد العام المبلغ ديالو", box=VSB,
        right=dict(title="ديال الكوموني", value="الإيزي", sub="art. 74", icon="home", color="green"),
        left=dict(title="ديال الدولة", value="الكونتريبوتي", sub="art. 75 · INPS", icon="building-bank", color="gold"), gap=3.0),
   dict(k="big", text="2.543,15 €", sub="أسينيو الدولة · بلا إيزي", at="هاد العام المبلغ ديالو", until="شكون عندو الحق؟ الماما"),
   dict(k="cards", at="شكون عندو الحق؟ الماما", until="حنان فـميلانو", box=WIDE, cols=3,
        cards=[["briefcase", "تلت شهور كونتريبوتي", "18-9 mesi prima"], ["clock", "تقطع التعويض", "max 9 mesi"], ["heart", "وقفات وهي حاملة", "3 mesi"]], gap=4.0),
   *PAIR(N_MI, "حنان فـميلانو", "وبالنسبة للوراق ديال الإقامة", "woman", "خدمت تلت شهور", "green"),
   dict(k="cards", at="وبالنسبة للوراق ديال الإقامة", until="والطلب: أونلاين", box=WIDE, cols=3,
        cards=[["certificate", "الكارطا", "UE lungo periodo"], ["briefcase", "بيرميسو الخدمة", "permesso unico"], ["users", "عائلة أوروبي", "carta familiare UE"]], gap=2.5),
   dict(k="icons", at="والطلب: أونلاين", until="وإلى ديجا خديتي", box=ICB, cols=3,
        items=[["world", "السيت ديال الإينبس", "blue"], ["phone", "الكونتاكت سونتر", "gold"], ["users", "الباترونا", "green"]], gap=2.0),
   dict(k="bars", at="وإلى ديجا خديتي", until="الحالة التانية: التبني", box=BARB,
        bars=[["أسينيو الدولة", 2543.15, "2.543,15 €", "gold"], ["ديال الكوموني", 2065.5, "2.065,50 €", "blue"], ["الفرق", 477.65, "477,65 €", "green"]]),
   PPL("الحالة التانية: التبني", "الحالة التالتة: الماما", ["man", "woman", "child"], [(1, "من نهار دخل للعائلة", 1.0, "green")]),
   PPL("الحالة التالتة: الماما", "الحالة الرابعة: الماما", ["man", "child"], [(0, "معترف بالولد", 1.0, "gold")]),
   PPL("الحالة الرابعة: الماما", "الحالة الخامسة: الأسينيو", ["hijab", "elder"], [(0, "خدامة فالديور", 1.0, "blue")]),
   dict(k="cards", at="الحالة الخامسة: الأسينيو", until="الحالة السادسة: البونوس", box=WIDE, cols=2,
        cards=[["users", "الأسينيو أونيكو", "assegno unico"], ["heart", "أسينيو الأمومة", "assegno maternità"]], gap=2.5),
   dict(k="big", text="1.000 €", sub="المزيود الجديد · 120 يوم", at="الحالة السادسة: البونوس", until="والحالة السابعة: البونوس"),
   dict(k="big", text="60 €", sub="فالشهر · الطلب حتى 31 دجنبر", at="والحالة السابعة: البونوس", until="إذن ولد جديد يقدر"),
   dict(k="hub", at="إذن ولد جديد يقدر", until=None, box=HUBB, center=["heart", "ولد جديد"],
        items=[["home", "الكوموني", "green"], ["building-bank", "الدولة", "gold"], ["coin-euro", "1.000 €", "blue"], ["users", "أونيكو", "red"]], gap=0.8),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء", at=0.1, until="الخطأ الأول"),
   dict(k="big", text="6", sub="شهور · ما تستنايش", at="الخطأ الأول", until="الخطأ التاني"),
   dict(k="vs", at="الخطأ التاني", until="الخطأ التالت", box=VSB,
        right=dict(title="الإيزي الجديدة", value="مع الولد", sub="صحيح", icon="check", color="green"),
        left=dict(title="الإيزي القديمة", value="بلا الولد", sub="غالط", icon="x", color="red"), gap=2.5),
   dict(k="map", at="الخطأ التالت", until="الخطأ الرابع", box=BIGMAP, **MED_NA),
   dict(k="map", at="الخطأ الرابع", until="الخطأ الخامس", box=BIGMAP, **N_TM),
   PPL("الخطأ الخامس", "الخطأ السادس", ["man", "hijab"], [(0, "الكونطو ديالي", 0.8, "red"), (1, "خاصو باسمي", 3.0, "green")]),
   dict(k="icons", at="الخطأ السادس", until="الخطأ السابع", box=ICB, cols=2,
        items=[["x", "بيرميسو سالا", "red"], ["receipt", "الوصل ديال التجديد", "green"]], gap=2.5),
   dict(k="warn", text="ما تخبيش التعويض ديال الخدمة", at="الخطأ السابع", until="الخطأ التامن", y=600),
   dict(k="cards", at="الخطأ التامن", until="الخطأ التاسع", box=WIDE, cols=2,
        cards=[["home", "الكوموني", "ISEE"], ["building-bank", "الإينبس", "contributi"]], gap=2.5),
   dict(k="icons", at="الخطأ التاسع", until="الخطأ العاشر", box=ICB, cols=2,
        items=[["mail", "البرية ديال الكوموني", "gold"], ["clock", "أجل قصير", "red"]], gap=2.5),
   dict(k="icons", at="الخطأ العاشر", until="الخطأ الحداش", box=ICB, cols=2,
        items=[["home", "العنوان", "blue"], ["phone", "التيليفون", "gold"]], gap=2.0),
   PPL("الخطأ الحداش", "والخطأ الطناش", ["office", "hijab"], [(0, "عطيني الفلوس نزربك", 0.8, "red"), (1, "لا", 3.5, "green")]),
   dict(k="map", at="والخطأ الطناش", until="ودابا، شنو تديري", box=BIGMAP, **MED_CA),
   PPL("ودابا، شنو تديري", "أولا:", ["hijab"], [(0, "الفلوس ما جاوش", 0.5, "red")]),
   dict(k="steps", at="أولا:", until="مثال: نوال قدمات", box=MID, steps=[
     ["سولي الكوموني والإينبس", "1"], ["طلبي السبب بالكتابة", "2"]], gap=8.0, check_after=999),
   *PAIR(N_BS, "مثال: نوال قدمات", "وكاين اللي كيقول", "hijab", "جبت الورقة", "green"),
   PPL("وكاين اللي كيقول", "ثالثا:", ["hijab", "clerk"], [(0, "فين وصل الملف؟", 0.8, "blue")]),
   dict(k="steps", at="ثالثا:", until="وكاين حتى حالة الفلوس", box=MID, steps=[
     ["إيزي مصححة", "3"], ["الباترونا ولا محامي", "4"]], gap=8.0, check_after=999),
   dict(k="warn", text="برية ديال الإينبس · سيري للباترونا", at="وكاين حتى حالة الفلوس", until="وتذكري: هاد الأسينيو", y=600),
   dict(k="big", text="حق ديالك", sub="إلى كانت الشروط كاملة", at="وتذكري: هاد الأسينيو", until=None),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال الأول، من فاطمة"),
   PPL("السؤال الأول، من فاطمة", "السؤال التاني، من يوسف", ["hijab", "clerk"], [(0, "بيرميسو العائلة؟", 1.0, "blue"), (1, "سولي الكوموني", 6.0, "gold")]),
   PPL("السؤال التاني، من يوسف", "السؤال التالت، من مريم", ["man", "office"], [(0, "نطلب أنا؟", 1.0, "blue"), (1, "غير فحالات", 5.0, "gold")]),
   dict(k="vs", at="السؤال التالت، من مريم", until="السؤال الرابع، من حسناء", box=VSB,
        right=dict(title="التعويض أقل", value="الفرق", sub="طلبي", icon="check", color="green"),
        left=dict(title="التعويض كتر", value="والو", sub="من 2.065,50", icon="x", color="red"), gap=4.0),
   PPL("السؤال الرابع، من حسناء", "السؤال الخامس، من رشيد", ["woman", "office"], [(0, "الإيزي بلا الولد", 1.0, "blue"), (1, "دي إس أو جديدة", 5.0, "green")]),
   dict(k="map", at="السؤال الخامس، من رشيد", until="السؤال السادس، من نادية", box=BIGMAP, **MED_NA),
   PPL("السؤال السادس، من نادية", "السؤال السابع، من سعاد", ["woman", "child"], [(0, "تبنيت طفل", 1.0, "blue")]),
   dict(k="cards", at="السؤال السابع، من سعاد", until="السؤال التامن، من خالد", box=WIDE, cols=3,
        cards=[["world", "أونلاين", "SPID"], ["users", "الكاف", "CAF"], ["mailbox", "المكتب", "sportello"]], gap=2.5),
   PPL("السؤال التامن، من خالد", "السؤال التاسع، من إكرام", ["man", "office"], [(0, "أشمن أسينيو؟", 1.0, "blue"), (1, "شوفو ديال الدولة", 5.0, "gold")]),
   dict(k="big", text="0 €", sub="ضريبة", at="السؤال التاسع، من إكرام", until="السؤال العاشر، من زينب"),
   PPL("السؤال العاشر، من زينب", "السؤال الحداش، من عبد الله", ["hijab", "girl", "child"], [(0, "جوج ولاد؟", 1.0, "blue")]),
   dict(k="map", at="السؤال الحداش، من عبد الله", until="السؤال الطناش، من لبنى", box=BIGMAP, **MED_BS),
   PPL("السؤال الطناش، من لبنى", "وإلى عندك سؤال آخر", ["hijab", "man"], [(0, "الخلصة ديال الراجل؟", 1.0, "blue"), (1, "كتدخل فالإيزي", 5.0, "gold")]),
   PPL("وإلى عندك سؤال آخر", None, ["man", "hijab"], [(0, "كتب فالكومونتير", 0.8, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: شوفي التاريخ"),
   dict(k="rows", at="واحد: شوفي التاريخ", until="ستة: حسبي التعويض", y=210, gap=110, size=42, rows=[
     ("التاريخ والستة شهور", "1", "واحد: شوفي التاريخ"),
     ("البيرميسو", "2", "جوج: شوفي البيرميسو"),
     ("الريزيدينسا", "3", "تلاتة: تأكدي"),
     ("الإيزي مع الولد", "4", "ربعة: ديري الإيزي"),
     ("الدار والكونطو فالمغرب", "5", "خمسة: صرحي"),
   ]),
   dict(k="rows", at="ستة: حسبي التعويض", until="ونعاودو الحالات", y=210, gap=110, size=42, rows=[
     ("التعويض ديال الأمومة", "6", "ستة: حسبي التعويض"),
     ("الموديل ديال هاد العام", "7", "سبعة: جيبي الموديل"),
     ("الإيبان باسمك", "8", "تمنية: الإيبان"),
     ("الطلب والرقم", "9", "تسعة: قدمي الطلب"),
     ("أسينيو الدولة", "10", "وعشرة: إلى خدمتي"),
   ]),
   dict(k="map", at="ونعاودو الحالات", until="سلمى فـطورينو: ما خدامةش", box=BIGMAP, **N_4),
   *PAIR(N_TO, "سلمى فـطورينو: ما خدامةش", "خديجة فـبولونيا: التعويض", "hijab", "2.065,50 أورو", "green"),
   *PAIR(N_BO, "خديجة فـبولونيا: التعويض", "نوال فـبريشا: التعويض", "woman", "ما كاين فرق", "red"),
   *PAIR(N_BS, "نوال فـبريشا: التعويض", "وحنان فـميلانو: كتشوف", "hijab", "465,50 أورو", "gold"),
   *PAIR(N_MI, "وحنان فـميلانو: كتشوف", "والأرقام المهمة", "woman", "أسينيو الدولة", "green"),
   dict(k="cards", at="والأرقام المهمة", until="وتلاتة ديال النصائح", box=WIDE, cols=4,
        cards=[["calendar", "فالشهر", "413,10 €"], ["coin-euro", "المجموع", "2.065,50 €"], ["file-text", "الإيزي", "20.668,26 €"], ["building-bank", "الدولة", "2.543,15 €"]], gap=2.0),
   dict(k="steps", at="وتلاتة ديال النصائح", until="والطلبات اللي كاينين مع الولد", box=MID, steps=[
     ["وجدي الوراق من الحمل", "1"], ["الإيزي فالشهر الأول", "2"], ["دوسي واحد للوصولات", "3"]], gap=6.0, check_after=999),
   dict(k="hub", at="والطلبات اللي كاينين مع الولد", until="وتذكري بلي الأرقام", box=HUBB, center=["heart", "ولد جديد"],
        items=[["home", "الكوموني", "green"], ["building-bank", "الدولة", "gold"], ["coin-euro", "1.000 €", "blue"], ["users", "أونيكو", "red"]], gap=0.8),
   dict(k="warn", text="الأرقام والموديلات كتبدل كل عام", at="وتذكري بلي الأرقام", until="ونتا، ولا نتي", y=600),
   PPL("ونتا، ولا نتي", "سيفي هاد الفيديو", ["man", "hijab"], [(0, "إيه", 2.0, "green"), (1, "لا", 3.0, "gold")]),
   PPL("سيفي هاد الفيديو", "وابوني فالقناة", ["girl", "hijab"], [(0, "صيفطيه للعائلة", 1.0, "gold")]),
   dict(k="cta", at="وابوني فالقناة", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("أسينيو الأمومة ديال الكوموني", (236, 196, 96)), "للماما اللي ما خدامةش", "الإيزي تحت 20.668 أورو"],
  num="2.065 €", numsub="للولد الجديد",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
