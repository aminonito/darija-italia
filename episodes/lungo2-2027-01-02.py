import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2027-01-02-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2027-01-02-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2027-01-02-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = []
for _c in CUTS:
    _cut(*_c)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · ricongiungimento familiare coniuge e figli · persone di fantasia · calcoli nostri"
S_REQ = "Art. 29 D.Lgs. 286/1998 (Brocardi agg. 31/10/2026) · Assolombarda · 2 anni: D.L. 145/2024 (Edotto · InfoImmigrazione)"
S_RED = "Assegno sociale 2027 ≈ 563,72 € provvisorio (+3,2%, DM 13/11/2026): QuiFinanza 29/11/2026 · Finanza.com · circ. INPS 134/2026 · calcoli nostri"
S_IT = "Documenti: Assolombarda · UNHCR (bollo 16 €) · idoneità alloggiativa D.M. 5/7/1975 (Comuni di Brescia, Verona, Trento) · calcoli nostri"
S_MA = "Apostille Marocco dal 14/8/2016: HCCH · Ambasciata d'Italia a Rabat · Consolato generale a Casablanca · elenco visto VN-D: esteri.it"
S_PASSI = "Nulla osta entro 150 giorni: art. 29 c. 8 (Brocardi) + Assolombarda · nulla osta 6 mesi, visto 30 giorni, 8 giorni: Assolombarda · InfoImmigrazione · kit: Poste · Money.it"
S_CASI = "Art. 29 c. 1, 1-ter, 2, 3, 9 e art. 30 D.Lgs. 286/1998 (Brocardi · MioLegale) · persone di fantasia"
S_ERR = "Fonti dei capitoli 02-06 · preavviso e ricorso: registro fonti (Cons. Stato · deQuo) · tribunale ordinario con avvocato"
S_QA = "Fonti dei capitoli 02-07 · persone di fantasia"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860)
DOCB2 = (460, 130, 1460, 900)

MED_BO = dict(view="med", hl=["ITA", "MAR"], route=["Beni Mellal", "Bologna", "plane"], pins=["Bologna", "Beni Mellal"], labels=False)
MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Torino", "plane"], pins=["Torino", "Casablanca"], labels=False)
MED_BS = dict(view="med", hl=["ITA", "MAR"], route=["Fes", "Brescia", "plane"], pins=["Brescia", "Fes"], labels=False)
MED_MI = dict(view="med", hl=["ITA", "MAR"], route=["Oujda", "Milano", "plane"], pins=["Milano", "Oujda"], labels=False)
MAROC = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
MAROC_RB = dict(view="maroc", hl=["MAR"], pins=["Rabat"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
IT_4 = dict(view="north", pins=["Torino", "Bologna", "Brescia"], labels=False)
IT_RM = dict(view="italy", pins=["Roma"], labels=False)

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
WHO = [["heart", "الزوجة · الزوج", "18+"], ["users", "الولاد القاصرين", "< 18"], ["shield-check", "ولد كبير معاق", "100%"], ["user", "الواليدين", "دليل آخر"]]
def WC(at, until, focus, gap=0.1):
    return dict(k="cards", at=at, until=until, box=WIDE, cols=4, focus=focus, focus_at=0.3, cards=WHO, gap=gap)
N_ROWS = ["RICHIEDENTE", "FAMILIARE", "RAPPORTO DI PARENTELA", "RAPPRESENTANZA CONSOLARE", "DATA DI RILASCIO"]
def NO(at, until, focus, tag, done=(), warn=()):
    return dict(k="doc", at=at, until=until, box=DOCB2, title="NULLA OSTA · RICONGIUNGIMENTO FAMILIARE", rows=N_ROWS,
                focus=focus, tag=tag, done=list(done), warn=list(warn), doc_at=0.4)
SOGLIE = [["1", 50, "10.992 €", "green"], ["2", 67, "14.657 €", "gold"], ["3", 83, "18.321 €", "blue"], ["4", 100, "21.985 €", "red"]]

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · التجمع العائلي: المرا والولاد", src=S_HOME, items=[
   PPL(0.2, "إلى ما زال ما مشترك", ["man", "hijab", "child"], [(0, "كيفاش نجيب العائلة؟", 1.0, "gold"), (1, "RICONGIUNGIMENTO", 4.0, "blue")]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش اليوم بالضبط؟", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   VS("علاش اليوم بالضبط؟", "عطيني نعرفك بالناس", SIDE("2027", "563,72 €", "الأسينيو · مؤقت", "calendar", "gold"), SIDE("2026", "546,24 €", "الأسينيو · قديم", "calendar", "grey"), gap=2.0),
   MAPF(IT_4, "عطيني نعرفك بالناس", "يوسف فبولونيا، خدام"),
   *PAIR(MED_BO, "يوسف فبولونيا، خدام", "كريم فتورينو، عندو", "worker", "المرا وجوج ولاد", "gold"),
   *PAIR(MED_TO, "كريم فتورينو، عندو", "سميرة فبريشيا، كتخدم", "man", "تزوجت فالصيف", "blue"),
   *PAIR(MED_BS, "سميرة فبريشيا، كتخدم", "وحميد فميلانو، المرا", "hijab", "باغا نجيب الراجل", "green"),
   *PAIR(MED_MI, "وحميد فميلانو، المرا", "وكاين حتى ناس بحال", "man", "الولاد عند الجدة", "red"),
   MAPF(MAROC, "وكاين حتى ناس بحال", "كل واحد فيهم عندو مشكل"),
   dict(k="hub", at="كل واحد فيهم عندو مشكل", until="وعلاش هاد الموضوع مهم", box=HUBB, center=["users", "4 حالات"],
        items=[["coin-euro", "الدخل", "gold"], ["home", "الدار", "green"], ["calendar", "2 سنين", "red"]], gap=1.2),
   PPL("وعلاش هاد الموضوع مهم", "وفهاد الدليل غادي نحسبو", ["worker", "clerk"], [(0, "ورقة ناقصة!", 1.0, "red"), (1, "شهور ضايعين", 3.5, "red")]),
   dict(k="big", text="2027", sub="الحساب بالأرقام ديال هاد العام", at="وفهاد الدليل غادي نحسبو", until="الطريق ديال الفيديو"),
   dict(k="cards", at="الطريق ديال الفيديو", until="قبل ما نبداو، جوج", box=WIDE, cols=4,
        cards=[["clipboard-check", "الشروط", "02"], ["file-text", "وراق إيطاليا", "03"], ["map-pin", "وراق المغرب", "04"], ["calendar", "الخطوات", "05"],
               ["users", "الحالات", "06"], ["alert-triangle", "الأخطاء", "07"], ["phone", "سؤال وجواب", "08"], ["check", "اللائحة", "09"]], gap=0.9),
   VS("قبل ما نبداو، جوج", "والسؤال اللي كيطرحو بزاف", SIDE("الواليدين", "GENITORI", "دليل آخر", "user", "grey"), SIDE("هاد الفيديو", "CONIUGE + FIGLI", "المرا والولاد", "users", "green"), gap=2.5),
   PPL("والسؤال اللي كيطرحو بزاف", "وإلى كنتي كتعرف شي واحد", ["man", "clerk"], [(0, "نخلص شي واحد يديرها؟", 1.0, "red"), (1, "SPID · الباترونا", 3.5, "green")]),
   PPL("وإلى كنتي كتعرف شي واحد", None, ["woman", "man"], [(0, "صيفطو للعائلة", 1.0, "green"), (1, "يلاه نبداو", 3.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط بالتفصيل", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط بالتفصيل", at=0.1, until="الشرط اللول: شكون يقدر يطلب"),
   dict(k="cards", at="الشرط اللول: شكون يقدر يطلب", until="الشرط التاني، وهو الجديد", box=WIDE, cols=3,
        cards=[["id", "الكارطا", "UE LUNGO PERIODO"], ["briefcase", "الخدمة", "عام على الأقل"], ["school", "القراية", "عام على الأقل"]], gap=0.9),
   dict(k="big", text="2", sub="سنين ديال الإقامة · للزوجة ولا الزوج", at="الشرط التاني، وهو الجديد", until="ولكن رد البال: هاد الجوج"),
   VS("ولكن رد البال: هاد الجوج", "يعني يوسف، اللي عندو", SIDE("الولاد القاصرين", "0", "بلا الجوج سنين", "users", "green"), SIDE("الزوجة · الزوج", "2", "سنين", "heart", "gold"), gap=2.0),
   dict(k="calendar", at="يعني يوسف، اللي عندو", until="أما الولاد، يقدر يطلب", box=WIDE, day=10, month=3, sub="2027 · يوسف يقدر يطلب للمرا"),
   *PAIR(N_BO, "أما الولاد، يقدر يطلب", "الشرط التالت: شكون تقدر تجيب", "worker", "الولاد من دابا", "green"),
   WC("الشرط التالت: شكون تقدر تجيب", "تانيا الولاد القاصرين", 0, gap=0.5),
   WC("تانيا الولاد القاصرين", "تالتا الولاد الكبار", 1),
   WC("تالتا الولاد الكبار", "والولاد المتبنيين", 2),
   PPL("والولاد المتبنيين", "الشرط الرابع هو الدخل", ["woman", "child"], [(0, "المتبني = ولد", 1.0, "green")]),
   dict(k="hub", at="الشرط الرابع هو الدخل", until="الأسينيو سوسيالي فهاد العام", box=HUBB, center=["coin-euro", "REDDITO"],
        items=[["wallet", "الأسينيو", "gold"], ["users", "+ 50%", "green"]], gap=1.2),
   dict(k="big", text="7.328 €", sub="الأسينيو سوسيالي فالعام · تقريبا · مؤقت", at="الأسينيو سوسيالي فهاد العام", until="نحسبو مع بعض. إلى غادي"),
   BARS("نحسبو مع بعض. إلى غادي", "وعندك حالة خاصة", SOGLIE),
   dict(k="vs", at="وعندك حالة خاصة", until="وهاد الأرقام مؤقتة", box=VSB, right=SIDE("جوج ولاد تحت 14", "× 2", "14.657 €", "users", "blue"), left=SIDE("العادي", "+ 50%", "على كل واحد", "user", "grey"), gap=2.0),
   dict(k="warn", text="أرقام 2027 مؤقتة · الرقم الرسمي كيأكدو السبورطيلو", at="وهاد الأرقام مؤقتة", until="وشي حاجة مهمة: الدخل", y=600),
   PPL("وشي حاجة مهمة: الدخل", "الشرط الخامس: الدار", ["worker", "man"], [(0, "خويا ساكن معايا", 1.0, "gold"), (1, "الدخل ديالو كيتحسب", 3.5, "green")]),
   BARS("الشرط الخامس: الدار", "إذن نلخصو", [["2", 50, "28 m²", "green"], ["3", 75, "42 m²", "gold"], ["4", 100, "56 m²", "red"]]),
   dict(k="rows", at="إذن نلخصو", until=None, y=240, gap=115, size=44, rows=[
     ("البيرميسو", "عام على الأقل", "إذن نلخصو"), ("للزوجة", "2 سنين", "جوج سنين للمرا"), ("الدخل", "فوق الحد", "دخل فوق الحد"), ("الدار", "m²", "ودار مناسبة")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق فإيطاليا والحساب", src=S_IT, items=[
   dict(k="chapter", num="03", title="الوراق فإيطاليا والحساب", at=0.1, until="أول حاجة قبل أي طلب"),
   PPL("أول حاجة قبل أي طلب", "الورقة اللولة: الباسبور", ["man", "clerk"], [(0, "عندي السبيد؟", 1.0, "gold"), (1, "SPID · CIE", 3.5, "blue")]),
   ICONS("الورقة اللولة: الباسبور", "التالتة: الوراق ديال الخدمة", [["e-passport", "الباسبور", "gold"], ["id", "البيرميسو", "blue"], ["file-certificate", "CODICE FISCALE", "green"]], cols=3, gap=1.6),
   dict(k="cards", at="التالتة: الوراق ديال الخدمة", until="الرابعة: شهادة الصلاحية", box=WIDE, cols=3,
        cards=[["file-text", "الكونطرا", "CONTRATTO"], ["receipt", "البوستات", "BUSTE PAGA"], ["receipt-tax", "CU · 730", "REDDITO"]], gap=0.9),
   *PAIR(N_BO, "الرابعة: شهادة الصلاحية", "الخامسة: إلى كان شي واحد", "clerk", "IDONEITÀ ALLOGGIATIVA", "blue"),
   PPL("الخامسة: إلى كان شي واحد", "السادسة: التنبر", ["worker", "man"], [(0, "الوراق ديال خويا", 1.0, "gold")]),
   dict(k="big", text="16 €", sub="التنبر ديال الطلب", at="السادسة: التنبر", until="وكل ورقة، خلي منها نسخة"),
   PPL("وكل ورقة، خلي منها نسخة", "دابا نشوفو كيفاش", ["hijab", "man"], [(0, "نسخة فالتيليفون", 1.0, "green")]),
   *PAIR(MED_BO, "دابا نشوفو كيفاش", "الدخل ديال يوسف فالعام", "worker", "3 ديال الناس", "gold"),
   BARS("الدخل ديال يوسف فالعام", "شنو يقدر يدير يوسف؟", [["يوسف", 98, "18.000 €", "red"], ["الحد · 3", 100, "18.321 €", "gold"]]),
   dict(k="steps", at="شنو يقدر يدير يوسف؟", until="دابا الدار ديال يوسف", box=MID, steps=[["الولاد اللولين", "1"], ["الدخل ديال خوه", "2"], ["يتسنى", "3"]], gap=3.0, check_after=999),
   VS("دابا الدار ديال يوسف", "ناخدو كريم فتورينو", SIDE("خاصو", "56 m²", "4 ديال الناس", "home", "gold"), SIDE("عندو", "50 m²", "ناقصة", "home", "red"), gap=2.0),
   *PAIR(N_TO, "ناخدو كريم فتورينو", "وسميرة فبريشيا، غادي", "man", "24.000 € · 60 m²", "green"),
   *PAIR(N_BS, "وسميرة فبريشيا، غادي", "وحميد فميلانو، جوج", "hijab", "13.000 € > 10.992 €", "green"),
   *PAIR(N_MI, "وحميد فميلانو، جوج", "وإلى كان الدخل ديالك كيتبدل", "man", "16.000 € > 14.657 €", "green"),
   dict(k="rows", at="وإلى كان الدخل ديالك كيتبدل", until="ونصيحة: الدخل اللي كيشوفو", y=240, gap=115, size=44, rows=[
     ("يوسف", "- 321 €", "وإلى كان الدخل ديالك كيتبدل"), ("كريم", "+ 9.343 €", "الفلاحة"), ("سميرة", "+ 2.007 €", "حسب على العام"), ("حميد", "+ 1.343 €", "وجيب حتى البوستات")]),
   dict(k="warn", text="غير الدخل المصرح بيه كيتحسب · بلا كونطرا = والو", at="ونصيحة: الدخل اللي كيشوفو", until="فالجزء الجاي نمشيو للمغرب", y=600),
   MAPF(MED_BO, "فالجزء الجاي نمشيو للمغرب", None),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الوراق من المغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="الوراق من المغرب", at=0.1, until="هادي هي البلاصة اللي"),
   PPL("هادي هي البلاصة اللي", "الورقة اللولة: عقد الزواج", ["man", "clerk"], [(0, "بلا أبوستاي؟", 1.0, "red"), (1, "الفيزا كتعطل", 3.5, "red")]),
   dict(k="hub", at="الورقة اللولة: عقد الزواج", until="وشي حاجة مهمة: إلى كنتي نتا", box=HUBB, center=["file-certificate", "عقد الزواج"],
        items=[["scale", "العدول", "gold"], ["check", "صحيح", "green"], ["x", "ماشي مفارق", "red"]], gap=1.2),
   VS("وشي حاجة مهمة: إلى كنتي نتا", "الورقة التانية: عقود الازدياد", SIDE("الأبوستاي + الترجمة", "OBBLIGATORIO", "خاصين", "check", "green"), SIDE("التسجيل فالكوموني", "NON OBBLIGATORIO", "ماشي ضروري", "home", "grey"), gap=2.5),
   ICONS("الورقة التانية: عقود الازدياد", "الخامسة: إلى الولد ماشي", [["file-text", "عقد الازدياد", "gold"], ["users", "الدفتر العائلي", "blue"], ["e-passport", "الباسبور", "green"]], cols=3, gap=2.5),
   PPL("الخامسة: إلى الولد ماشي", "دابا الأبوستاي. المغرب", ["woman", "man"], [(0, "الوالد الآخر؟", 1.0, "gold"), (1, "الموافقة مكتوبة", 3.5, "green")]),
   dict(k="calendar", at="دابا الأبوستاي. المغرب", until="الوراق المغربية غالبا", box=WIDE, day=14, month=8, sub="2016 · المغرب فاتفاقية الأبوستاي"),
   dict(k="steps", at="الوراق المغربية غالبا", until="وشحال كيبقاو الوراق", box=MID, steps=[["الورقة الأصلية", "1"], ["APOSTILLE", "2"], ["الترجمة · ITALIANO", "3"]], gap=3.0, check_after=999),
   PPL("وشحال كيبقاو الوراق", "دابا فين كتطلب الفيزا؟", ["hijab", "clerk"], [(0, "جبدتهم عام هادي", 1.0, "red"), (1, "خاصين جداد", 3.5, "gold")]),
   MAPF(MAROC_RB, "دابا فين كتطلب الفيزا؟", "وفكازا كاينة القنصلية"),
   MAPF(MAROC, "وفكازا كاينة القنصلية", "شنو كيطلبو فالقنصلية؟"),
   dict(k="cards", at="شنو كيطلبو فالقنصلية؟", until="وصيفط للعائلة فالمغرب", box=WIDE, cols=3,
        cards=[["file-text", "الاستمارة", "VISTO"], ["camera", "صورة", "FOTO"], ["e-passport", "الباسبور", "PASSAPORTO"],
               ["certificate", "النولا أوسطا", "COPIA"], ["id", "البيرميسو", "COPIA"], ["file-certificate", "العلاقة", "APOSTILLE"]], gap=0.7),
   VS("وصيفط للعائلة فالمغرب", "ورد البال: القنصلية", SIDE("فيزا السياحة", "C", "زيارة", "plane", "grey"), SIDE("فيزا العائلة", "D", "باش تسكن", "home", "green"), gap=3.0),
   dict(k="warn", text="القنصلية كتعاود تشوف الوراق · مشكل فالعقد = بلا فيزا", at="ورد البال: القنصلية", until="ناخدو خديجة، المرا", y=600),
   *PAIR(dict(view="maroc", hl=["MAR"], pins=["Beni Mellal"], labels=False), "ناخدو خديجة، المرا", "وسلمى، المرا ديال كريم", "hijab", "المقاطعة · المحكمة", "gold"),
   *PAIR(MAROC, "وسلمى، المرا ديال كريم", "ونصيحة: صور كل ورقة", "woman", "القنصلية فكازا", "blue"),
   PPL("ونصيحة: صور كل ورقة", "إلى عجبك هاد الشرح", ["man", "hijab"], [(0, "صورت كلشي", 1.0, "green")]),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="شارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والمدة والثمن", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والمدة والثمن", at=0.1, until="الخطوة اللولة: الطلب أونلاين"),
   dict(k="steps", at="الخطوة اللولة: الطلب أونلاين", until="الخطوة التانية: الاستدعاء", box=MID, steps=[["SPID", "1"], ["ONLINE", "2"], ["SPORTELLO UNICO", "3"], ["16 €", "4"]], gap=1.8, check_after=999),
   *PAIR(IT_RM, "الخطوة التانية: الاستدعاء", "الخطوة التالتة: النولا أوسطا", "clerk", "جيب الأصول", "blue"),
   dict(k="big", text="150", sub="يوم · الأجل ديال النولا أوسطا", at="الخطوة التالتة: النولا أوسطا", until="ناخدو كريم: طلب"),
   dict(k="calendar", at="ناخدو كريم: طلب", until="دابا غادي نقراو مع بعض", box=WIDE, day=29, month=7, sub="2027 · الأجل ديال كريم"),
   NO("دابا غادي نقراو مع بعض", "الخانة اللولة", None, "05 خانات"),
   NO("الخانة اللولة", "الخانة التانية", 0, "05 · RICHIEDENTE"),
   NO("الخانة التانية", "الخانة التالتة", 1, "04 · FAMILIARE", done=[0]),
   NO("الخانة التالتة", "الخانة الرابعة", 2, "03 · PARENTELA", done=[0, 1]),
   NO("الخانة الرابعة", "والخانة الأخيرة", 3, "02 · CONSOLATO", done=[0, 1, 2]),
   NO("والخانة الأخيرة", "والنولا أوسطا كتشوفو", 4, "01 · 6 MESI", done=[0, 1, 2, 3]),
   MAPF(MED_TO, "والنولا أوسطا كتشوفو", "الخطوة الرابعة: الفيزا"),
   dict(k="big", text="30", sub="يوم · الفيزا فالغالب", at="الخطوة الرابعة: الفيزا", until="الخطوة الخامسة: الدخول"),
   dict(k="big", text="8", sub="أيام · للسبورطيلو من بعد الدخول", at="الخطوة الخامسة: الدخول", until="ناخدو سلمى: دخلات"),
   dict(k="calendar", at="ناخدو سلمى: دخلات", until="الخطوة السادسة: البيرميسو", box=WIDE, day=28, month=9, sub="2027 · آخر أجل ديال سلمى"),
   BARS("الخطوة السادسة: البيرميسو", "وملي كيوجد البيرميسو", [["حتى لعام", 92, "116,46 €", "gold"], ["حتى لجوج سنين", 100, "126,46 €", "blue"]]),
   PPL("وملي كيوجد البيرميسو", "الخطوة السابعة: الريزيدينسا", ["woman", "clerk"], [(0, "الوصل ديال البوسطا", 1.0, "gold"), (1, "مع الباسبور", 3.5, "green")]),
   ICONS("الخطوة السابعة: الريزيدينسا", "دابا نجمعو الثمن", [["home", "الريزيدينسا", "gold"], ["stethoscope", "الصحة · بلاش", "green"], ["heart", "البيدياطر", "red"]], cols=3, gap=1.6),
   dict(k="hub", at="دابا نجمعو الثمن", until="والمدة الكاملة؟", box=HUBB, center=["wallet", "الثمن"],
        items=[["receipt", "16 €", "gold"], ["mail", "الكيت", "blue"], ["home", "الشهادة", "green"], ["file-certificate", "الترجمة", "red"]], gap=0.9),
   dict(k="big", text="6+", sub="شهور · من الطلب حتى للدخول", at="والمدة الكاملة؟", until="والبيرميسو ديال العائلة كيكون"),
   *PAIR(N_BO, "والبيرميسو ديال العائلة كيكون", "إذن: طلب، استدعاء", "hijab", "نقدر نخدم!", "green"),
   dict(k="steps", at="إذن: طلب، استدعاء", until=None, box=MID, steps=[["الطلب", "1"], ["الاستدعاء", "2"], ["NULLA OSTA", "3"], ["الفيزا", "4"], ["الدخول", "5"], ["8 أيام", "6"], ["البيرميسو", "7"]], gap=1.0, check_after=999),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة اللولة: الولد غادي"),
   PPL("الحالة اللولة: الولد غادي", "الحالة التانية: الولد الكبير", ["man", "student"], [(0, "عندو 17 عام", 1.0, "gold"), (1, "العمر ديال نهار الطلب", 3.5, "green")]),
   VS("الحالة التانية: الولد الكبير", "الحالة التالتة: ولد من زواج", SIDE("فوق 18", "NO", "إلا الإعاقة الكاملة", "x", "red"), SIDE("تحت 18", "OK", "قاصر", "check", "green"), gap=2.0),
   PPL("الحالة التالتة: ولد من زواج", "الحالة الرابعة: المرا ديجا", ["woman", "man"], [(0, "الموافقة ديال الأب", 1.0, "gold"), (1, "الحكم + APOSTILLE", 3.5, "blue")]),
   *PAIR(MED_MI, "الحالة الرابعة: المرا ديجا", "الحالة الخامسة: تزوجتي", "man", "جوج ولاد تحت 14", "gold"),
   dict(k="cards", at="الحالة الخامسة: تزوجتي", until="الحالة السادسة: المرا هي", box=WIDE, cols=2,
        cards=[["plane", "من المغرب", "RICONGIUNGIMENTO"], ["home", "فإيطاليا", "COESIONE FAMILIARE"]], focus=1, focus_at=2.5, gap=0.8),
   *PAIR(MED_BS, "الحالة السادسة: المرا هي", "الحالة السابعة: عندك البيرميسو", "hijab", "نفس القواعد", "green"),
   VS("الحالة السابعة: عندك البيرميسو", "الحالة التامنة: الولد الصغير", SIDE("البيرميسو 2 سنين", "OK", "جدد 90 يوم قبل", "calendar", "gold"), SIDE("الكارطا", "OK", "مستقرة", "id", "green"), gap=2.0),
   PPL("الحالة التامنة: الولد الصغير", "الحالة التاسعة: الزوجة التانية", ["child", "elder"], [(0, "تحت 14", 1.0, "blue"), (1, "موافقة مول الدار", 3.5, "green")]),
   dict(k="warn", text="ما كاينش التجمع ديال زوجة تانية إلى كانت وحدة أخرى فإيطاليا", at="الحالة التاسعة: الزوجة التانية", until="الحالة العاشرة: إلى كنتي", y=600),
   dict(k="map", at="الحالة العاشرة: إلى كنتي", until="الحالة الحداش: الدخل ديالك", box=BIGMAP, view="med", hl=["ITA"], pins=["Roma"], labels=False),
   BARS("الحالة الحداش: الدخل ديالك", "الحالة التناش: الكفالة", [["PART TIME", 60, "+", "gold"], ["خوه ساكن معاه", 45, "+", "green"], ["المجموع", 100, "REDDITO", "blue"]]),
   PPL("الحالة التناش: الكفالة", "ونصيحة لجميع الحالات", ["man", "office"], [(0, "الكفالة؟", 1.0, "gold"), (1, "محامي · جمعية", 3.5, "blue")]),
   dict(k="rows", at="ونصيحة لجميع الحالات", until="الحالة التلطاش: الزواج", y=240, gap=115, size=44, rows=[
     ("شحال جاي؟", "?", "ونصيحة لجميع الحالات"), ("الأعمار", "< 18", "الأعمار ديالهم"), ("الدخل", "€", "الدخل ديالك"), ("المترات", "m²", "والمترات")]),
   dict(k="warn", text="زواج غير على البيرميسو = رفض · والبيرميسو يتسحب", at="الحالة التلطاش: الزواج", until=None, y=600),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير إلى رفضو", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء وشنو دير إلى رفضو", at=0.1, until="الغلطة اللولة: تحسب"),
   VS("الغلطة اللولة: تحسب", "الغلطة التانية: تصيفط", SIDE("الصحيح", "2027", "الأرقام الجداد", "check", "green"), SIDE("الغالط", "2026", "الأرقام القدام", "x", "red"), gap=1.5),
   dict(k="calendar", at="الغلطة التانية: تصيفط", until="الغلطة التالتة: تخلص", box=WIDE, day=10, month=3, sub="ما تصيفطش للمرا قبل الجوج سنين"),
   dict(k="steps", at="الغلطة التالتة: تخلص", until="الغلطة الخامسة: الأسماء", box=MID, steps=[["تخلص قبل الحساب", "3"], ["بلا APOSTILLE", "4"]], gap=3.0, check_after=999, bad=True),
   PPL("الغلطة الخامسة: الأسماء", "الغلطة السادسة: تجبد", ["man", "clerk"], [(0, "Youssef / Yousef", 1.0, "red"), (1, "بحال الباسبور", 3.5, "green")]),
   dict(k="steps", at="الغلطة السادسة: تجبد", until="الغلطة التاسعة: تخلص", box=MID, steps=[["وراق قدام", "6"], ["6 شهور فاتو", "7"], ["8 أيام فاتو", "8"]], gap=3.0, check_after=999, bad=True),
   dict(k="warn", text="الطلب ديالك · الموعد من السيت الرسمي · اللي كيبيع = نصاب", at="الغلطة التاسعة: تخلص", until="الغلطة العاشرة: تكتب", y=600),
   PPL("الغلطة العاشرة: تكتب", "الغلطة الحداش: تخلي", ["man", "office"], [(0, "ورقة مزورة", 1.0, "red"), (1, "رفض · مشاكل", 3.5, "red")]),
   dict(k="big", text="90", sub="يوم قبل · جدد البيرميسو ديالك", at="الغلطة الحداش: تخلي", until="الغلطة التناش: ما تقراش"),
   ICONS("الغلطة التناش: ما تقراش", "الغلطة التلطاش: تجيب", [["mail", "الإيميل", "gold"], ["world", "السيت", "blue"], ["phone", "التيليفون", "green"]], cols=3, gap=1.2),
   VS("الغلطة التلطاش: تجيب", "الغلطة الربعطاش: تنسى", SIDE("الصحيح", "RICONGIUNGIMENTO", "من الأول", "check", "green"), SIDE("الغالط", "TURISMO", "ما كتتبدلش", "x", "red"), gap=2.0),
   PPL("الغلطة الربعطاش: تنسى", "دابا شنو دير إلى جاك رفض؟", ["hijab", "child"], [(0, "والولد الجديد؟", 1.0, "gold")]),
   dict(k="steps", at="دابا شنو دير إلى جاك رفض؟", until="وإلى كان المشكل فالفيزا", box=MID, steps=[["اقرا السبب", "1"], ["الإشعار · جاوب", "2"], ["المحكمة · محامي", "3"], ["صلح وعاود", "4"]], gap=3.0, check_after=999),
   *PAIR(MAROC_RB, "وإلى كان المشكل فالفيزا", "وخامسا، ما تيأسش", "office", "سول محامي على الأجل", "blue"),
   PPL("وخامسا، ما تيأسش", "والقاعدة الذهبية", ["man", "hijab"], [(0, "المرة التانية دازت", 1.0, "green")]),
   dict(k="big", text="COPIA", sub="خلي نسخة من كل ورقة وكل إيميل", at="والقاعدة الذهبية", until=None),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   QA("السؤال اللول", "السؤال التاني", "worker", "عندي عام ونص", "المرا: 2 سنين"),
   QA("السؤال التاني", "السؤال التالث", "man", "المرا خدامة فالمغرب", "ما كيتحسبش", "red"),
   QA("السؤال التالث", "السؤال الرابع", "hijab", "نقدر نخدم؟", "إيه"),
   QA("السؤال الرابع", "السؤال الخامس", "man", "شحال من وقت؟", "6 شهور ولا أكثر"),
   QA("السؤال الخامس", "السؤال السادس", "child", "المدرسة فوسط العام؟", "فأي وقت"),
   QA("السؤال السادس", "السؤال السابع", "worker", "ساكن عند خويا", "الموافقة + m²"),
   QA("السؤال السابع", "السؤال التامن", "woman", "الأسينيو أونيكو؟", "من بعد الريزيدينسا"),
   QA("السؤال التامن", "السؤال التاسع", "man", "غير بالفاتحة", "خاص العقد", "red"),
   QA("السؤال التاسع", "السؤال العاشر", "student", "عندي 19 عام", "فيزا الدراسة", "red"),
   QA("السؤال العاشر", "السؤال الحداش", "worker", "خسرت الخدمة", "الباترونا بسرعة"),
   QA("السؤال الحداش", "السؤال التناش", "hijab", "الباترونا كيخلص؟", "سول قبل"),
   QA("السؤال التناش", "السؤال التلطاش", "man", "الأبوستاي فين؟", "السلطات المغربية"),
   QA("السؤال التلطاش", "السؤال الربعطاش", "woman", "من بعد 5 سنين؟", "الكارطا"),
   QA("السؤال الربعطاش", "السؤال الخمسطاش", "elder", "كوموني صغير", "البريفيتورا ديال البروفانس"),
   QA("السؤال الخمسطاش", "السؤال السطاش", "hijab", "الولد غادي يتزاد", "طلب جديد ليه"),
   QA("السؤال السطاش", "السؤال السبعطاش", "woman", "الساعات ما مصرحينش", "غير المصرح بيه"),
   QA("السؤال السبعطاش", "السؤال التمنطاش", "hijab", "طلقنا", "الباترونا · محامي"),
   QA("السؤال التمنطاش", "وإلى عندك سؤال آخر", "child", "والجنسية؟", "دليل الجنسية"),
   PPL("وإلى عندك سؤال آخر", None, ["woman", "man"], [(0, "كتب سؤالك", 0.8, "gold"), (1, "فالكومونتير", 2.5, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: شوف البيرميسو"),
   dict(k="steps", at="واحد: شوف البيرميسو", until="ربعة: جمع الوراق", box=MID, steps=[["البيرميسو: عام", "1"], ["2 سنين · المرا", "2"], ["الحد · 2027", "3"]], gap=2.5, check_after=999),
   dict(k="steps", at="ربعة: جمع الوراق", until="ستة: فالمغرب، جبد", box=MID, steps=[["وراق الدخل", "4"], ["m² · الشهادة", "5"]], gap=3.0, check_after=999),
   MAPF(MAROC, "ستة: فالمغرب، جبد", "تمنية: الطلب أونلاين"),
   dict(k="steps", at="تمنية: الطلب أونلاين", until="حداش: من بعد الدخول", box=MID, steps=[["SPID · 16 €", "8"], ["الإيميل", "9"], ["6 شهور · الفيزا", "10"]], gap=2.5, check_after=999),
   dict(k="steps", at="حداش: من بعد الدخول", until="وتلاتة ديال الأرقام", box=MID, steps=[["8 أيام", "11"], ["الكيت · الصحة", "12"], ["المدرسة · الإيزي", "13"], ["جدد فالوقت", "14"]], gap=2.0, check_after=999),
   dict(k="rows", at="وتلاتة ديال الأرقام", until="ونعاودو الناس ديالنا", y=260, gap=120, size=48, rows=[
     ("للزوجة", "2 سنين", "وتلاتة ديال الأرقام"), ("النولا أوسطا", "150", "مية وخمسين يوم للنولا"), ("من بعد الدخول", "8", "وتمنية أيام من بعد")]),
   MAPF(IT_4, "ونعاودو الناس ديالنا", "يوسف فبولونيا: ناقصو"),
   dict(k="rows", at="يوسف فبولونيا: ناقصو", until="وإلى عندك شي مشكلة", y=240, gap=115, size=44, rows=[
     ("يوسف", "- 321 €", "يوسف فبولونيا: ناقصو"), ("كريم", "OK", "كريم فتورينو: كلشي"), ("سميرة", "OK", "سميرة فبريشيا: تقدر"), ("حميد", "× 2", "وحميد فميلانو: جوج")]),
   PPL("وإلى عندك شي مشكلة", "والفكرة الكبيرة", ["man", "clerk"], [(0, "شكون يعاوني؟", 1.0, "gold"), (1, "الباترونا · جمعية", 3.5, "green")]),
   dict(k="hub", at="والفكرة الكبيرة", until="وإلى بغيتي تعاود شي جزء", box=HUBB, center=["shield-check", "FAMIGLIA"],
        items=[["calendar", "التاريخ", "gold"], ["coin-euro", "الدخل", "green"], ["home", "الدار", "blue"], ["file-certificate", "الوراق", "red"]], gap=0.8),
   dict(k="cards", at="وإلى بغيتي تعاود شي جزء", until="تذكير: هادا محتوى", box=WIDE, cols=4,
        cards=[["clipboard-check", "الشروط", "02"], ["file-text", "إيطاليا", "03"], ["map-pin", "المغرب", "04"], ["calendar", "الخطوات", "05"]], gap=0.6),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة · أرقام 2027 مؤقتة", at="تذكير: هادا محتوى", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="سيفي هاد الفيديو", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("سيفي هاد الفيديو", "ونتا، شكون باغي", ["woman", "man"], [(0, "سيفي الفيديو", 0.8, "gold"), (1, "صيفطو لشي واحد", 3.0, "green")]),
   PPL("ونتا، شكون باغي", "وشكرا على المتابعة", ["man", "hijab"], [(0, "شكون غادي تجيب؟", 0.8, "gold"), (1, "كتب فالكومونتير", 3.0, "green")]),
   dict(k="map", at="وشكرا على المتابعة", until=None, box=BIGMAP, **MED_BO),
 ]),
]

THUMB = dict(
  title=[("جيب المرا والولاد من المغرب", GOLD), "التجمع العائلي 2027 خطوة بخطوة", "الدخل · الدار · الوراق"],
  num="10.992 €", numsub="الحد للمرا فـ2027 · تقريبا",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
