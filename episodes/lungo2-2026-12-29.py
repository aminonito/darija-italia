import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-29-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-29-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-29-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = []
for _c in CUTS:
    _cut(*_c)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · idoneità alloggiativa · persone di fantasia · calcoli nostri"
S_REQ = "D.M. Sanità 5/7/1975 artt. 1-3, 5, 7 · Comune di Brescia guida RIA · Comune di Verona istruzioni 23/2/2023 · Comune di Trento criteri 2024"
S_DOC = "Documenti: Comune di Brescia · Comune di Verona · Comune di Firenze istruzioni 2026 · Comune di Trento · Prefettura elenco documenti ricongiungimento"
S_MAR = "Art. 29 c. 3 lett. a TUI (Comune di Trento) · Prefettura elenco documenti · apostille Marocco dal 14/8/2016 (HCCH, registro 12/11)"
S_PASSI = "Costi e tempi: Comune di Brescia (10 + 16 €, 30 giorni) · Comune di Verona (30 + 16 + 16 €, 1 anno) · Comune di Firenze (16 + 16 €, 90 giorni) · Comune di Milano (30 giorni)"
S_CASI = "Minore di 14 anni: Prefettura + Arletti Partners · Comune di Verona · usi: Comune di Milano + Comune di Trento · Comune di Firenze"
S_ERR = "Motivi di rifiuto: Comune di Brescia · Comune di Firenze · Comune di Verona (domande irricevibili, controlli a campione)"
S_QA = "Fonti dei capitoli 02-07 · Comune di Trento (tolleranza 5%) · Comune di Firenze (abitabilità) · persone di fantasia"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860); DOCB = (560, 190, 1360, 880)

MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Fes", "Torino", "plane"], pins=["Torino", "Fes"], labels=False)
MED_BO = dict(view="med", hl=["ITA", "MAR"], route=["Marrakech", "Bologna", "plane"], pins=["Bologna", "Marrakech"], labels=False)
MED_BS = dict(view="med", hl=["ITA", "MAR"], route=["Beni Mellal", "Brescia", "plane"], pins=["Brescia", "Beni Mellal"], labels=False)
MED_MI = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Milano", "plane"], pins=["Milano", "Casablanca"], labels=False)
MAROC_N = dict(view="maroc", hl=["MAR"], pins=["Nador"], labels=False)
MAROC_A = dict(view="maroc", hl=["MAR"], pins=["Agadir"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
N_VR = dict(view="north", pins=["Verona"], labels=False)
N_FI = dict(view="north", pins=["Firenze"], labels=False)
IT_5 = dict(view="italy", hl=["Lombardia", "Veneto"], pins=["Torino", "Bologna"], labels=False)
IT_3 = dict(view="italy", hl=["Lombardia", "Veneto"], pins=["Firenze"], labels=False)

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
USES = [["users", "التجمع العائلي", "RICONGIUNGIMENTO"], ["id", "الكارطا + العائلة", "PERMESSO UE"],
        ["briefcase", "الخدام بالفلوسي", "CONTRATTO SOGGIORNO"], ["heart", "التماسك العائلي", "COESIONE"]]
def USEC(at, until, focus, gap=0.1):
    return dict(k="cards", at=at, until=until, box=WIDE, cols=4, focus=focus, focus_at=0.3, cards=USES, gap=gap)
CERT_ROWS = ["INDIRIZZO", "DATI CATASTALI", "SUPERFICIE UTILE", "N. MASSIMO OCCUPANTI", "FINALITÀ", "DATA DI RILASCIO"]
def CERT(at, until, focus, tag, done=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="IDONEITÀ ALLOGGIATIVA", rows=CERT_ROWS,
                focus=focus, tag=tag, done=list(done), warn=[], doc_at=0.4)
MQ = lambda n: 14 * min(n, 4) + 10 * max(0, n - 4)

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · الإيدونيتا ديال الدار: الدليل", src=S_HOME, items=[
   PPL(0.2, "علاش هاد الورقة مهمة؟", ["man", "clerk"], [(0, "الدار ديالي كتكفي؟", 1.0, "gold"), (1, "IDONEITÀ ALLOGGIATIVA", 4.0, "blue")]),
   dict(k="icons", at="علاش هاد الورقة مهمة؟", until="والقانون ديال الهجرة", box=ICB, cols=3, items=[
     ["briefcase", "الخدمة", "green"], ["wallet", "الصالير", "green"], ["home", "الدار؟", "red"]], gap=1.3),
   dict(k="steps", at="والقانون ديال الهجرة", until="إلى ما زال ما مشترك", box=MID, steps=[
     ["الكوموني كيقيس", "COMUNE"], ["كيعطيك الورقة", "IDONEITÀ"], ["البريفيتورا كتطلبها", "PREFETTURA"]], gap=2.5, check_after=999),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شكون خاصو هاد الورقة؟", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   USEC("شكون خاصو هاد الورقة؟", "تانيا اللي باغي الكارطا", 0, gap=0.9),
   USEC("تانيا اللي باغي الكارطا", "تالتا المعلم", 1),
   USEC("تالتا المعلم", "ورابعا اللي عندو العائلة", 2),
   USEC("ورابعا اللي عندو العائلة", "فهاد الفيديو غادي نتبعو", 3),
   MAPF(IT_5, "فهاد الفيديو غادي نتبعو", "يوسف فتورينو، ساكن"),
   *PAIR(N_TO, "يوسف فتورينو، ساكن", "حميد فبولونيا، الدار", "man", "ستين متر لربعة", "gold"),
   *PAIR(N_BO, "حميد فبولونيا، الدار", "نادية فميلانو، باغية", "worker", "خمسين متر · العائلة كبيرة", "red"),
   *PAIR(N_MI, "نادية فميلانو، باغية", "كريم فبريشيا، عندو", "hijab", "غير ولدي · 10 سنين", "blue"),
   *PAIR(N_BS, "كريم فبريشيا، عندو", "وسلمى ففيرونا", "office", "خدام من بني ملال", "gold"),
   *PAIR(N_VR, "وسلمى ففيرونا", "والطريق ديال الفيديو", "woman", "الكارطا · ليا وللعائلة", "green"),
   dict(k="cards", at="والطريق ديال الفيديو", until="وفالجزء ديال المغرب", box=WIDE, cols=4,
        cards=[["scale", "الشروط", "02"], ["file-text", "الوراق", "03"], ["map-pin", "المغرب", "04"], ["clipboard-check", "الخطوات", "05"],
               ["users", "حالات", "06"], ["alert-triangle", "الأخطاء", "07"], ["phone", "سؤال وجواب", "08"], ["check", "اللائحة", "09"]], gap=0.9),
   MAPF(MED_TO, "وفالجزء ديال المغرب", "مهم تعرف من دابا"),
   dict(k="vs", at="مهم تعرف من دابا", until="الأرقام اللي غادي نعطيو", box=VSB,
        right=dict(title="فكل إيطاليا", value="D.M. 1975", sub="القواعد ديال المتر", icon="scale", color="green"),
        left=dict(title="كل كوموني", value="COMUNE", sub="الوراق · الثمن · المدة", icon="home", color="gold"), gap=3.5),
   dict(k="warn", text="كل رقم فجوج مصادر · الأشخاص من الخيال", at="الأرقام اللي غادي نعطيو", until="وإلى كنتي كتعرف شي واحد", y=600),
   PPL("وإلى كنتي كتعرف شي واحد", None, ["woman", "worker"], [(0, "صيفطو لشي واحد", 1.0, "green"), (1, "يلاه نبداو", 3.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط: المتر والبيوت", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط: المتر والبيوت", at=0.1, until="الكوموني ما كيشوفش"),
   dict(k="hub", at="الكوموني ما كيشوفش", until="نبداو بالمساحة", box=HUBB, center=["home", "D.M. 5/7/1975"],
        items=[["scale", "المساحة", "gold"], ["key", "البيوت", "blue"], ["trending-up", "العلو", "green"], ["droplet", "الطواليت", "red"]], gap=1.0),
   dict(k="big", text="14 m²", sub="لكل واحد · حتى 4 ديال الناس", at="نبداو بالمساحة", until="يعني شخص واحد"),
   BARS("يعني شخص واحد", "وهاد العدد كيحسب", [
     ["1", 18, "14 m²", "gold"], ["2", 37, "28 m²", "gold"], ["4", 74, "56 m²", "blue"], ["6", 100, "76 m²", "red"]]),
   dict(k="hub", at="وهاد العدد كيحسب", until="وسلمى ففيرونا؟", box=HUBB, center=["users", "كاع اللي ساكنين"],
        items=[["user", "نتا", "gold"], ["heart", "اللي معاك", "red"], ["plane", "اللي جايين", "blue"], ["users", "أي واحد آخر", "green"]], gap=1.0),
   *PAIR(N_VR, "وسلمى ففيرونا؟", "دابا يوسف فتورينو", "woman", "سبعين متر لخمسة", "green"),
   *PAIR(N_TO, "دابا يوسف فتورينو", "من ناحية المساحة، الدار كتكفي", "man", "4 × 14 = 56 m²", "gold"),
   BARS("من ناحية المساحة، الدار كتكفي", "ولكن يوسف خاصو يشوف", [["الدار ديال يوسف", 100, "60 m²", "green"], ["4 ديال الناس", 93, "56 m²", "gold"]]),
   VS("ولكن يوسف خاصو يشوف", "هنا خاصو يسول التيكنيكو", SIDE("بيت الولاد", "12 m²", "جوج ولاد", "key", "red"), SIDE("بيت الواليدين", "15 m²", "مزيان", "key", "green")),
   PPL("هنا خاصو يسول التيكنيكو", "حميد فبولونيا. الدار", ["man", "worker"], [(0, "كيفاش كيحسبو البيوت؟", 0.8, "gold"), (1, "سول قبل ما تخلص", 3.0, "green")]),
   *PAIR(N_BO, "حميد فبولونيا. الدار", "خمسين قل بستة وعشرين", "worker", "6 ديال الناس", "red"),
   BARS("خمسين قل بستة وعشرين", "الشرط التاني: البيوت", [["خاص", 100, "76 m²", "gold"], ["الدار ديال حميد", 66, "50 m²", "red"]]),
   dict(k="rows", at="الشرط التاني: البيوت", until="يعني إلى عندك بيت فيه طناش", y=280, gap=125, size=46, rows=[
     ("بيت لواحد", "9 m²", "الشرط التاني: البيوت"), ("بيت لجوج", "14 m²", "وبيت النعاس لجوج"), ("الصالة", "14 m²", "والدار خاصها صالة")]),
   dict(k="warn", text="12 متر لجوج ولاد · ما كيكفيش", at="يعني إلى عندك بيت فيه طناش", until="الشرط التالت: العلو", y=600),
   VS("الشرط التالت: العلو", "الشرط الرابع: الشراجم", SIDE("الكولوار · الطواليت", "2,40 m", "", "trending-down", "gold"), SIDE("البيوت", "2,70 m", "على الأقل", "trending-up", "green")),
   dict(k="big", text="1/8", sub="الشراجم اللي كيتحلو · من المساحة ديال الأرض", at="الشرط الرابع: الشراجم", until="الشرط الخامس: الطواليت"),
   dict(k="icons", at="الشرط الخامس: الطواليت", until="وكاينة حالة خاصة", box=ICB, cols=4, items=[
     ["droplet", "المرحاض", "blue"], ["droplet", "البيدي", "blue"], ["droplet", "الدوش", "blue"], ["droplet", "المغسل", "blue"]], gap=0.8),
   VS("وكاينة حالة خاصة", "وكاين شرط آخر", SIDE("جوج", "38 m²", "MONOLOCALE", "users", "gold"), SIDE("واحد", "28 m²", "MONOLOCALE", "user", "green")),
   dict(k="icons", at="وكاين شرط آخر", until="وملاحظة: بعض الكومونيات", box=ICB, cols=4, items=[
     ["bolt", "الضو", "gold"], ["flame", "الغاز", "red"], ["flame", "الشوفاج", "red"], ["x", "الرطوبة", "red"]], gap=1.2),
   PPL("وملاحظة: بعض الكومونيات", None, ["clerk", "man"], [(0, "شوف الصفحة ديال الكوموني", 0.8, "blue"), (1, "ترينتو عندها جدول", 3.5, "gold")]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق فإيطاليا", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق فإيطاليا", at=0.1, until="اللائحة كتبدل"),
   MAPF(IT_3, "اللائحة كتبدل", "الورقة اللولة"),
   dict(k="icons", at="الورقة اللولة", until="الورقة اللي كتبين", box=ICB, cols=3, items=[
     ["e-passport", "PASSAPORTO", "gold"], ["id", "PERMESSO", "blue"], ["receipt", "RICEVUTA POSTE", "green"]], gap=2.5),
   dict(k="cards", at="الورقة اللي كتبين", until="الرابعة: الموافقة", box=WIDE, cols=3,
        cards=[["key", "مكري", "CONTRATTO REGISTRATO"], ["home", "الدار ديالك", "ATTO DI ACQUISTO"], ["users", "ساكن عند شي واحد", "COMODATO · OSPITALITÀ"]], gap=1.8),
   PPL("الرابعة: الموافقة", "الخامسة: البلانيمتريا", ["elder", "man"], [(0, "موافق · نوقع", 1.0, "green"), (1, "شكرا", 3.5, "gold")]),
   dict(k="doc", at="الخامسة: البلانيمتريا", until="السادسة: الشهادات", box=DOCB, title="PLANIMETRIA CATASTALE", rows=["COMUNE", "FOGLIO · PARTICELLA", "SUBALTERNO", "CATEGORIA"], focus=3, tag="نفس الدار الحقيقية", done=[], warn=[], doc_at=0.4),
   dict(k="icons", at="السادسة: الشهادات", until="السابعة: فبزاف", box=ICB, cols=3, items=[
     ["bolt", "IMPIANTO ELETTRICO", "gold"], ["flame", "GAS", "red"], ["tool", "CALDAIA", "blue"]], gap=1.2),
   PPL("السابعة: فبزاف", "التامنة: الخلاص", ["worker", "man"], [(0, "التيكنيكو كيقيس", 0.8, "blue"), (1, "SCHEDA TECNICA", 3.5, "gold")]),
   dict(k="vs", at="التامنة: الخلاص", until="ودابا تعلم تقرا", box=VSB,
        right=dict(title="الكوموني", value="DIRITTI", sub="المصاريف", icon="building-bank", color="gold"),
        left=dict(title="التنبر", value="16 €", sub="MARCA DA BOLLO", icon="receipt", color="green"), gap=2.0),
   CERT("ودابا تعلم تقرا", "الخانة اللولة: العنوان", 0, "06 · الشهادة"),
   CERT("الخانة اللولة: العنوان", "التانية: المعلومات", 0, "01 · INDIRIZZO"),
   CERT("التانية: المعلومات", "التالتة: المساحة", 1, "02 · CATASTO", done=[0]),
   CERT("التالتة: المساحة", "الرابعة: العدد", 2, "03 · m²", done=[0, 1]),
   CERT("الرابعة: العدد", "الخامسة: علاش", 3, "04 · أهم خانة", done=[0, 1, 2]),
   CERT("الخامسة: علاش", "السادسة: التاريخ", 4, "05 · FINALITÀ", done=[0, 1, 2, 3]),
   CERT("السادسة: التاريخ", "نصيحة عملية", 5, "06 · DATA", done=[0, 1, 2, 3, 4]),
   *PAIR(N_VR, "نصيحة عملية", "ونصيحة أخرى", "clerk", "PDF · ماشي تصاور", "blue"),
   dict(k="steps", at="ونصيحة أخرى", until="وتذكر: الكوموني ديال فيرونا", box=MID, steps=[
     ["سكاني", "SCAN"], ["دوسي واحد", "PDF"], ["أسماء واضحة", "OK"]], gap=2.0, check_after=999),
   dict(k="warn", text="ورقة وحدة ناقصة = الطلب ما كيتقبلش", at="وتذكر: الكوموني ديال فيرونا", until="وشكون اللي يقدر يدير", y=600),
   dict(k="hub", at="وشكون اللي يقدر يدير", until=None, box=HUBB, center=["file-text", "DOMANDA"],
        items=[["home", "مول الدار", "gold"], ["key", "المكري", "blue"], ["briefcase", "المعلم", "green"], ["users", "التوكيل", "red"]], gap=1.0),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · والمغرب؟ العائلة والوراق", src=S_MAR, items=[
   dict(k="chapter", num="04", title="والمغرب؟", at=0.1, until="أول حاجة خاصك تفهمها"),
   VS("أول حاجة خاصك تفهمها", "يعني إلى عندك دار كبيرة", SIDE("من المغرب", "0", "ورقة", "x", "red"), SIDE("ورقة إيطالية", "100%", "COMUNE", "home", "green"), gap=2.5),
   MAPF(MAROC_N, "يعني إلى عندك دار كبيرة", "ولكن العائلة اللي فالمغرب"),
   dict(k="hub", at="ولكن العائلة اللي فالمغرب", until="نرجعو لحميد", box=HUBB, center=["calculator", "العدد ديال الناس"],
        items=[["user", "نتا", "gold"], ["heart", "المرا", "red"], ["school", "الولاد", "blue"], ["users", "الواليدين", "green"]], gap=1.0),
   *PAIR(MED_BO, "نرجعو لحميد", "عندو جوج ديال الحلول", "worker", "76 m²", "red"),
   VS("عندو جوج ديال الحلول", "مثلا إلى خرج ختو", SIDE("على مراحل", "2", "الحساب من جديد", "calendar", "gold"), SIDE("دار كبيرة", "76 m²", "مرة وحدة", "home", "green"), gap=2.5),
   BARS("مثلا إلى خرج ختو", "ودابا الوراق ديال المغرب", [["4 ديال الناس", 100, "56 m²", "gold"], ["الدار ديال حميد", 89, "50 m²", "red"]]),
   dict(k="icons", at="ودابا الوراق ديال المغرب", until="وهادشي شرحناه", box=ICB, cols=3, items=[
     ["file-certificate", "عقد الزواج", "gold"], ["file-text", "عقد الازدياد", "blue"], ["certificate", "APOSTILLE + TRADUZIONE", "green"]], gap=1.5),
   MAPF(MED_MI, "وهادشي شرحناه", "والكوموني ما كيسولكش"),
   PPL("والكوموني ما كيسولكش", "ولكن كاينة ورقة وحدة", ["clerk", "man"], [(0, "شحال من واحد غادي يسكن؟", 0.8, "blue"), (1, "خمسة", 3.5, "gold")]),
   dict(k="icons", at="ولكن كاينة ورقة وحدة", until="حاجة أخرى مهمة: الترتيب", box=ICB, cols=3, items=[
     ["e-passport", "PASSAPORTI", "gold"], ["phone", "سكان واضح", "blue"], ["calendar", "صالح؟", "green"]], gap=1.5),
   dict(k="steps", at="حاجة أخرى مهمة: الترتيب", until="وعلاش؟ حيت بعض", box=MID, steps=[
     ["الحساب ديال المتر", "1"], ["الإيدونيتا", "2"], ["الوراق ديال المغرب", "3"]], gap=3.5, check_after=999),
   dict(k="warn", text="بعض الوراق عندهم مدة · ما تبداش بيهم", at="وعلاش؟ حيت بعض", until="ونصيحة للعائلة", y=600),
   *PAIR(MED_TO, "ونصيحة للعائلة", "وبالنسبة للواليدين", "woman", "قولهم شحال غادي يجيو", "green"),
   PPL("وبالنسبة للواليدين", "إلى عجبك هاد الشرح", ["elder", "man"], [(0, "حتى حنا كنتحسبو", 0.8, "gold"), (1, "+ 28 m²", 3.5, "blue")]),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات، الثمن والمدة", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات، الثمن والمدة", at=0.1, until="الخطوة اللولة: دير"),
   dict(k="steps", at="الخطوة اللولة: دير", until="الخطوة التانية: سول", box=MID, steps=[
     ["الحساب", "1"], ["مول الدار", "2"], ["التيكنيكو", "3"], ["الطلب", "4"], ["الباغوبا", "5"], ["الجواب", "6"]], gap=0.6, check_after=999),
   PPL("الخطوة التانية: سول", "الخطوة التالتة", ["elder", "man"], [(0, "خود البلانيمتريا", 0.8, "gold"), (1, "والموافقة", 3.0, "green")]),
   PPL("الخطوة التالتة", "الخطوة الرابعة: دير", ["worker", "man"], [(0, "كنقيس الدار", 0.8, "blue"), (1, "شحال الثمن؟", 3.5, "gold")]),
   dict(k="vs", at="الخطوة الرابعة: دير", until="الخطوة الخامسة: خلص", box=VSB,
        right=dict(title="الشباك", value="SPORTELLO", sub="فلورنسا · ميلانو", icon="building-bank", color="gold"),
        left=dict(title="أونلاين", value="SPID · CIE", sub="بزاف ديال الكومونيات", icon="phone", color="green"), gap=2.0),
   dict(k="icons", at="الخطوة الخامسة: خلص", until="الخطوة السادسة: تسنى", box=ICB, cols=2, items=[
     ["credit-card", "PAGOPA", "gold"], ["receipt", "الوصل", "green"]], gap=1.2),
   dict(k="icons", at="الخطوة السادسة: تسنى", until="دابا الثمن", box=ICB, cols=2, items=[
     ["mail", "الإيميل", "blue"], ["calendar", "الموعد", "gold"]], gap=1.5),
   MAPF(IT_3, "دابا الثمن", "فبريشيا: عشرة أورو"),
   *PAIR(N_BS, "فبريشيا: عشرة أورو", "ففيرونا: تلاتين أورو", "clerk", "10 € + 16 € = 26 €", "gold"),
   *PAIR(N_VR, "ففيرونا: تلاتين أورو", "ففلورنسا: سطاش أورو", "clerk", "30 € + 16 € + 16 € = 62 €", "blue"),
   *PAIR(N_FI, "ففلورنسا: سطاش أورو", "وفوق هادشي", "clerk", "16 € + 16 € = 32 €", "green"),
   BARS("وفوق هادشي", "والحاجة اللي كتعاود", [["BRESCIA", 42, "26 €", "green"], ["FIRENZE", 52, "32 €", "gold"], ["VERONA", 100, "62 €", "red"]]),
   dict(k="big", text="16 €", sub="التنبر · فكاع الكومونيات اللي شفنا", at="والحاجة اللي كتعاود", until="دابا المدة"),
   BARS("دابا المدة", "وفميلانو، الكوموني", [["BRESCIA · MILANO", 33, "30 GIORNI", "green"], ["FIRENZE", 100, "90 GIORNI", "red"]]),
   *PAIR(N_MI, "وفميلانو، الكوموني", "وخطة بسيطة", "clerk", "بالترتيب · بلا استعجال", "blue"),
   dict(k="steps", at="وخطة بسيطة", until="وحميد فبولونيا؟", box=MID, steps=[
     ["نهار الطلب", "1"], ["زيد المدة", "2"], ["عيط بالرقم", "3"]], gap=2.0, check_after=999),
   *PAIR(N_BO, "وحميد فبولونيا؟", "مثال بالحساب: يوسف", "worker", "كنقلب على دار كبيرة", "gold"),
   dict(k="calendar", at="مثال بالحساب: يوسف", until="وإلى كان تسعين يوم", box=WIDE, day=14, month=2, sub="الطلب 15 يناير + 30 يوم"),
   dict(k="calendar", at="وإلى كان تسعين يوم", until="وشحال كتبقى صالحة؟", box=WIDE, day=15, month=4, sub="الطلب 15 يناير + 90 يوم"),
   dict(k="cards", at="وشحال كتبقى صالحة؟", until=None, box=WIDE, cols=3,
        cards=[["calendar", "فيرونا", "1 ANNO"], ["home", "ترينتو", "SE NON CAMBIA"], ["clock", "المكاتب", "≤ 6 MESI"]], gap=1.8),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة اللولة: ولد واحد"),
   *PAIR(MED_MI, "الحالة اللولة: ولد واحد", "ولكن رد البال: هادشي", "hijab", "ولد واحد · تحت 14", "green"),
   dict(k="icons", at="ولكن رد البال: هادشي", until="الحالة التانية: الكارطا", box=ICB, cols=3, items=[
     ["user", "ولد واحد", "green"], ["users", "جوج ولاد", "red"], ["school", "فوق 14", "red"]], gap=1.5),
   USEC("الحالة التانية: الكارطا", "إلى طلبات الكارطا غير ليها", 1, gap=0.1),
   *PAIR(N_VR, "إلى طلبات الكارطا غير ليها", "الحالة التالتة: الخدام", "woman", "العائلة فالطلب = الإيدونيتا", "gold"),
   USEC("الحالة التالتة: الخدام", "مثال بالحساب: إلى كان كريم", 2, gap=0.1),
   *PAIR(MED_BS, "مثال بالحساب: إلى كان كريم", "ولكن إلى زاد خدام تالت", "office", "جوج خدامين", "blue"),
   BARS("ولكن إلى زاد خدام تالت", "الحالة الرابعة: ساكن", [["3 خدامين", 100, "42 m²", "red"], ["الدار", 83, "35 m²", "gold"]]),
   PPL("الحالة الرابعة: ساكن", "الحالة الخامسة: الدار ديالك", ["man", "worker"], [(0, "ساكن عند خويا", 0.8, "gold"), (1, "حتى العائلة ديالو كتتحسب", 3.5, "red")]),
   dict(k="icons", at="الحالة الخامسة: الدار ديالك", until="الحالة السادسة: المونولوكالي", box=ICB, cols=3, items=[
     ["file-certificate", "ATTO", "gold"], ["file-text", "PLANIMETRIA", "blue"], ["bolt", "IMPIANTI", "green"]], gap=1.2),
   BARS("الحالة السادسة: المونولوكالي", "الحالة السابعة: تزاد", [["واحد", 74, "28 m²", "green"], ["الدار", 79, "30 m²", "gold"], ["جوج", 100, "38 m²", "red"]]),
   PPL("الحالة السابعة: تزاد", "الحالة التامنة: الكومونيات", ["woman", "child"], [(0, "تزاد ولد جديد", 0.8, "gold"), (1, "العدد تبدل", 3.5, "blue")]),
   dict(k="big", text="2,55 m", sub="فوق 1.000 متر · الكومونيات ديال الجبل", at="الحالة التامنة: الكومونيات", until="الحالة التاسعة"),
   VS("الحالة التاسعة", "الحالة العاشرة", SIDE("مكتب · مخزن", "A10 · C", "ما كيدوزش", "x", "red"), SIDE("دار ديال السكنى", "A1 - A11", "CATASTO", "home", "green")),
   PPL("الحالة العاشرة", "وحالة أخيرة", ["man", "office"], [(0, "بدلت الدار", 0.8, "gold"), (1, "قول للباترونا", 3.0, "green")]),
   dict(k="cards", at="وحالة أخيرة", until=None, box=WIDE, cols=3,
        cards=[["key", "الكرا", "LOCAZIONE"], ["key", "الكرا من الباطن", "SUBLOCAZIONE"], ["home", "الإعارة", "COMODATO"]], gap=1.5),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء وشنو دير إلى ما مشاتش", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء", at=0.1, until="الخطأ اللول: تبدا"),
   *PAIR(MED_BO, "الخطأ اللول: تبدا", "الخطأ التاني: تنسى", "worker", "ضيعت شهور", "red"),
   PPL("الخطأ التاني: تنسى", "الخطأ التالت: البلانيمتريا", ["man", "woman"], [(0, "نسيت صاحبي", 0.8, "red"), (1, "حسب كاع الناس", 3.0, "green")]),
   dict(k="doc", at="الخطأ التالت: البلانيمتريا", until="الخطأ الرابع", box=DOCB, title="PLANIMETRIA CATASTALE", rows=["COMUNE", "FOGLIO · PARTICELLA", "SUBALTERNO", "CATEGORIA"], focus=2, tag="ماشي مطابقة = رفض", done=[], warn=[2], doc_at=0.4),
   dict(k="icons", at="الخطأ الرابع", until="الخطأ الخامس", box=ICB, cols=2, items=[["bolt", "الضو", "red"], ["flame", "الغاز", "red"]], gap=1.0),
   dict(k="steps", at="الخطأ الخامس", until="الخطأ التامن", box=MID, bad=True, steps=[
     ["كونطرا ماشي مسجلة", "5"], ["طلب ناقص", "6"], ["تصاور التيليفون", "7"]], gap=5.0, check_after=999),
   PPL("الخطأ التامن", "الخطأ التاسع", ["man", "office"], [(0, "نجيب ليك الإيدونيتا", 0.8, "red"), (1, "نصب", 3.0, "red")]),
   dict(k="steps", at="الخطأ التاسع", until="ودابا شنو دير", box=MID, bad=True, steps=[
     ["بكري بزاف", "9"], ["بدلتي الدار", "10"], ["بلا بلانيمتريا", "11"]], gap=2.5, check_after=999),
   dict(k="steps", at="ودابا شنو دير", until="ثانيا، إلى كانت ناقصة", box=MID, steps=[
     ["قرا السبب", "1"], ["ورقة ناقصة؟", "2"], ["المتر؟", "3"], ["البلانيمتريا؟", "4"]], gap=2.0, check_after=999),
   PPL("ثانيا، إلى كانت ناقصة", "ثالثا، إلى كانت المشكلة", ["man", "clerk"], [(0, "زدت الورقة", 0.8, "gold"), (1, "عاود الطلب", 3.0, "green")]),
   PPL("ثالثا، إلى كانت المشكلة", "رابعا، إلى كانت المساحة", ["elder", "worker"], [(0, "نصلحو الكاطاسطو", 0.8, "gold"), (1, "والتيران", 3.0, "blue")]),
   VS("رابعا، إلى كانت المساحة", "خامسا، إلى تعطل", SIDE("على مراحل", "2", "", "calendar", "gold"), SIDE("دار أكبر", "m²", "", "home", "green")),
   *PAIR(N_MI, "خامسا، إلى تعطل", "وتذكر حاجة", "clerk", "عطيني الرقم ديال الملف", "blue"),
   dict(k="text", text="الإيدونيتا قياس ديال الدار · ماشي حكم عليك", at="وتذكر حاجة", until="ونصيحة صغيرة", y=520, size=58),
   *PAIR(N_TO, "ونصيحة صغيرة", None, "man", "حسبت قبل ما نوقع", "green"),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   VS("السؤال اللول", "السؤال التاني", SIDE("الإيدونيتا", "IDONEITÀ", "شحال من واحد", "users", "gold"), SIDE("الأبيتابيليتا", "AGIBILITÀ", "البني صالح", "home", "blue"), gap=3.0),
   QA("السؤال التاني", "ترينتو كاتبين", "man", "خمسة وخمسين متر لربعة", "56 m²"),
   *PAIR(IT_3, "ترينتو كاتبين", "السؤال التالت", "clerk", "سول الكوموني ديالك", "blue"),
   QA("السؤال التالت", "السؤال الرابع", "woman", "الطفل الصغير؟", "كيتحسب"),
   QA("السؤال الرابع", "السؤال الخامس", "worker", "مول الدار ما بغاش", "بلا موافقة ما كاين طلب", "red"),
   QA("السؤال الخامس", "السؤال السادس", "hijab", "الكونطرا باسم مراتي", "سول على التوكيل"),
   QA("السؤال السادس", "السؤال السابع", "man", "التيكنيكو ضروري؟", "كيتبدل من كوموني لكوموني"),
   BARS("السؤال السابع", "السؤال التامن", [["BRESCIA", 42, "26 €", "green"], ["FIRENZE", 52, "32 €", "gold"], ["VERONA", 100, "62 €", "red"]]),
   QA("السؤال التامن", "السؤال التاسع", "worker", "التجديد ديال البيرميسو؟", "ماشي فاللائحة"),
   *PAIR(MAROC_A, "السؤال التاسع", "السؤال العاشر", "elder", "الدار فالمغرب ما كتحسبش", "red"),
   QA("السؤال العاشر", "السؤال الحادي عشر", "man", "الولاد دابا والمرا من بعد؟", "إيه · حساب جديد"),
   QA("السؤال الحادي عشر", "السؤال التناش", "woman", "الكوموني كيجي للدار؟", "ماشي ديما"),
   QA("السؤال التناش", "السؤال التلطاش", "hijab", "الرطوبة فالدار", "صلحها قبل", "red"),
   QA("السؤال التلطاش", "السؤال الربعطاش", "worker", "قبل الكونطرا؟", "لا · الكونطرا اللولة"),
   QA("السؤال الربعطاش", "وإلى عندك سؤال آخر", "man", "البيرميسو فالتجديد", "إيه · مع الوصل"),
   PPL("وإلى عندك سؤال آخر", None, ["woman", "man"], [(0, "كتب سؤالك", 0.8, "gold"), (1, "فالكومونتير", 2.5, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: حسب العدد"),
   dict(k="hub", at="واحد: حسب العدد", until="جوج: حسب المتر", box=HUBB, center=["users", "العدد"],
        items=[["user", "نتا", "gold"], ["heart", "اللي معاك", "red"], ["plane", "اللي جايين", "blue"], ["users", "أي واحد آخر", "green"]], gap=0.8),
   dict(k="rows", at="جوج: حسب المتر", until="تلاتة: شوف البيوت", y=280, gap=125, size=46, rows=[
     ("لكل واحد · حتى 4", "14 m²", "جوج: حسب المتر"), ("من الخامس", "10 m²", "وعشرة لكل واحد"), ("MONOLOCALE", "28 · 38 m²", "والمونولوكالي")]),
   dict(k="rows", at="تلاتة: شوف البيوت", until="ربعة: إلى كان ولد", y=280, gap=125, size=46, rows=[
     ("بيت لواحد", "9 m²", "تلاتة: شوف البيوت"), ("بيت لجوج", "14 m²", "ربعطاش لبيت جوج"), ("الصالة", "14 m²", "والصالة ربعطاش")]),
   *PAIR(MED_MI, "ربعة: إلى كان ولد", "خمسة: جمع الوراق", "hijab", "ولد واحد · تحت 14", "green"),
   dict(k="icons", at="خمسة: جمع الوراق", until="ستة: شوف الصفحة", box=ICB, cols=4, items=[
     ["id", "PERMESSO", "gold"], ["key", "CONTRATTO", "blue"], ["file-text", "PLANIMETRIA", "green"], ["bolt", "IMPIANTI", "red"]], gap=0.9),
   MAPF(IT_3, "ستة: شوف الصفحة", "سبعة: دير الطلب"),
   dict(k="icons", at="سبعة: دير الطلب", until="تمنية: ملي تجيك", box=ICB, cols=3, items=[
     ["phone", "SPID", "gold"], ["credit-card", "PAGOPA", "blue"], ["receipt", "الوصل", "green"]], gap=1.0),
   CERT("تمنية: ملي تجيك", "تسعود: من بعد", 3, "N. MASSIMO OCCUPANTI", done=[0, 1, 2]),
   MAPF(MED_TO, "تسعود: من بعد", "حداش: ما تخلص"),
   dict(k="text", text="ما تخلص حتى واحد بلا ما يشوف الدار", at="حداش: ما تخلص", until="عشرة: إلى تبدلات", y=520, size=60),
   dict(k="warn", text="تبدلات الدار ولا العائلة؟ عاود الحساب", at="عشرة: إلى تبدلات", until="وتذكر الأرقام", y=600),
   BARS("وتذكر الأرقام", "ونعاودو الناس ديالنا", [["BRESCIA", 42, "26 €", "green"], ["VERONA", 100, "62 €", "red"]]),
   MAPF(IT_5, "ونعاودو الناس ديالنا", "يوسف فتورينو، ستين"),
   dict(k="rows", at="يوسف فتورينو، ستين", until="والفكرة الكبيرة", y=250, gap=105, size=40, rows=[
     ("يوسف", "60 / 56 m² OK", "يوسف فتورينو، ستين"), ("حميد", "50 / 76 m² NO", "حميد فبولونيا، خمسين"),
     ("نادية", "CONTRATTO + OK", "نادية فميلانو، ولد"), ("كريم", "ALLOGGIO OK", "كريم فبريشيا، الدار"), ("سلمى", "PERMESSO UE", "وسلمى ففيرونا، الإيدونيتا")]),
   dict(k="text", text="البلاصة · الضو · الهوا للعائلة ديالك", at="والفكرة الكبيرة", until="تذكير: هادا محتوى", y=520, size=60),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية · شوف الكوموني ديالك", at="تذكير: هادا محتوى", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="سيفي هاد الفيديو", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("سيفي هاد الفيديو", "ونتا، واش ديجا", ["woman", "worker"], [(0, "سيفي الفيديو", 0.8, "gold"), (1, "صيفطو لشي واحد", 3.0, "green")]),
   VS("ونتا، واش ديجا", "وإلى كنتي باقي ما بديتي", SIDE("باقي", "؟", "ما حسبتش", "x", "red"), SIDE("درت الحساب", "m²", "الدار كتكفي", "check", "green"), gap=1.5),
   dict(k="big", text="14 m²", sub="بدا اليوم بالحساب", at="وإلى كنتي باقي ما بديتي", until="وشكرا على المتابعة"),
   dict(k="map", at="وشكرا على المتابعة", until=None, box=BIGMAP, **MED_TO),
 ]),
]

THUMB = dict(
  title=[("تجيب العائلة من المغرب؟", GOLD), "الإيدونيتا ديال الدار", "المتر · الوراق · الثمن"],
  num="14 m²", numsub="لكل واحد · حتى ربعة ديال الناس",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
