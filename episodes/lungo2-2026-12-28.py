import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-28-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-28-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-28-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = [("G", " والكاف والباترونا كيعاونوك تحسب المدخول ديال العائلة، وكيقولو ليك شمن كود عندك الحق فيه.")]
for _c in CUTS:
    _cut(*_c)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · esenzione ticket per reddito · persone di fantasia · calcoli nostri"
S_REQ = "Codici E01-E04: ASL Roma 1 «Informativa esenzione ticket 2026» · Regione Lombardia tabella esenzioni per reddito · ATS Brescia FAQ · Money.it 14/10/2026 · PMI.it 11/3/2026"
S_RED = "Reddito anno precedente, nucleo fiscale, 2.840,51 / 4.000 €: ATS Brescia FAQ · Altroconsumo 13/4/2026 · registro 20/12 (detrazioni)"
S_MAR = "Familiari a carico all'estero: ATS Brescia · art. 12 TUIR (registro 20/12) · visto turistico e SSN: registro 23/11 e 11/11"
S_PASSI = "Liste MEF, FSE / Sistema TS, autocertificazione E02: Money.it · ATS Brescia · Altroconsumo · PMI.it · ASL Roma 1"
S_CASI = "Inoccupati: Regione Lombardia (parere Min. Salute 2018) · QuiFinanza 11/11/2026 · farmaci: tabelle regionali · ATS Brescia"
S_ERR = "Controlli e DPR 445/2000 art. 75-76: ATS Brescia · PMI.it · Altroconsumo · calcoli nostri"
S_QA = "Fonti dei capitoli 02-07 · persone di fantasia · ماشي استشارة طبية"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860); DOCB = (560, 190, 1360, 880)

MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Torino", "plane"], pins=["Torino", "Casablanca"], labels=False)
MED_BO = dict(view="med", hl=["ITA", "MAR"], route=["Bologna", "Casablanca", "plane"], pins=["Bologna", "Casablanca"], labels=False)
MAROC_C = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BG = dict(view="north", pins=["Bergamo"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
S_NA = dict(view="south", pins=["Napoli"], labels=False)
IT_4 = dict(view="italy", pins=["Torino", "Bologna", "Napoli", "Milano"], labels=False)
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
    return dict(k="people", at=at, until=until, box=FULL, people=[role, "doctor"],
                say=[dict(who=0, text=q, at=0.6, bg=bg), dict(who=1, text=a, at=3.5, bg="green")])
CODES = [["user", "E01", "< 6 · > 65"], ["briefcase", "E02", "DISOCCUPATI"], ["wallet", "E03", "ASSEGNO SOCIALE"], ["coin-euro", "E04", "> 60 · MINIMO"]]
def CODEC(at, until, focus, gap=0.1):
    return dict(k="cards", at=at, until=until, box=WIDE, cols=4, focus=focus, focus_at=0.3, cards=CODES, gap=gap)
RX_ROWS = ["COGNOME E NOME", "CODICE FISCALE", "ESENZIONE", "PRESTAZIONE"]
def RX(at, until, focus, tag, done=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="RICETTA SSN", rows=RX_ROWS,
                focus=focus, tag=tag, done=list(done), warn=[], doc_at=0.4)

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · التيكيت والإعفاء: الدليل", src=S_HOME, items=[
   PPL(0.2, "كل مرة كتمشي عند الطبيب", ["elder", "doctor"], [(0, "شحال نخلص؟", 1.0, "gold"), (1, "التيكيت فالكوب", 4.0, "blue")]),
   dict(k="icons", at="كل مرة كتمشي عند الطبيب", until="التيكيت هو الجزء", box=ICB, cols=3, items=[
     ["stethoscope", "الطبيب المختص", "gold"], ["droplet", "التحاليل", "red"], ["building-hospital", "الراديو", "blue"]], gap=1.3),
   dict(k="vs", at="التيكيت هو الجزء", until="ولكن بزاف ديال الناس", box=VSB,
        right=dict(title="نتا", value="TICKET", sub="جزء صغير", icon="ticket", color="red"),
        left=dict(title="الصحة العمومية", value="SSN", sub="الباقي", icon="building-hospital", color="green"), gap=2.5),
   CODEC("ولكن بزاف ديال الناس", "إلى ما زال ما مشترك", 0, gap=0.9),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الدليل مهم؟", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="bars", at="علاش هاد الدليل مهم؟", until="وشنو ماشي فهاد الفيديو؟", box=BARB, bars=[
     ["زيارة وحدة · مثال", 17, "30 €", "gold"], ["6 زيارات", 100, "180 €", "red"], ["مع الإعفاء", 1, "0 €", "green"]]),
   dict(k="warn", text="ماشي على الأمراض والدوا · غير المدخول والعمر", at="وشنو ماشي فهاد الفيديو؟", until="فهاد الفيديو غادي نتبعو", y=600),
   MAPF(IT_4, "فهاد الفيديو غادي نتبعو", "الحاج محمد فتورينو"),
   *PAIR(N_TO, "الحاج محمد فتورينو", "رشيد فبيرغامو", "elder", "أنا وفاطنة", "gold"),
   *PAIR(N_BG, "رشيد فبيرغامو", "يوسف فبولونيا", "man", "مراتي خدامة", "blue"),
   *PAIR(N_BO, "يوسف فبولونيا", "خديجة فنابولي", "worker", "تحيدت من الخدمة", "red"),
   *PAIR(S_NA, "خديجة فنابولي", "الحاجة زهرة", "hijab", "بانسيون صغيرة", "gold"),
   PPL("الحاجة زهرة", "والطريق ديال الفيديو", ["woman", "child"], [(0, "ASSEGNO SOCIALE", 0.6, "green"), (1, "آدم · 4 سنين", 2.6, "blue")]),
   dict(k="cards", at="والطريق ديال الفيديو", until="الأرقام اللي غادي نعطيو", box=WIDE, cols=4,
        cards=[["scale", "الشروط", "02"], ["calculator", "المدخول", "03"], ["map-pin", "المغرب", "04"], ["clipboard-check", "الخطوات", "05"],
               ["users", "حالات", "06"], ["alert-triangle", "الأخطاء", "07"], ["phone", "سؤال وجواب", "08"], ["check", "اللائحة", "09"]], gap=0.9),
   dict(k="warn", text="كل رقم فجوج مصادر · الأشخاص من الخيال", at="الأرقام اللي غادي نعطيو", until="وعلاش دابا بالضبط؟", y=600),
   dict(k="calendar", at="وعلاش دابا بالضبط؟", until="وشكون خاصو هاد الفيديو؟", box=WIDE, day=31, month=3, sub="فبزاف ديال الجهات · النهاية ديال الإعفاء"),
   dict(k="icons", at="وشكون خاصو هاد الفيديو؟", until="وإلى كنتي كتعرف شي واحد", box=ICB, cols=4, items=[
     ["user", "فوق 65", "gold"], ["school", "تحت 6", "blue"], ["briefcase", "بلا خدمة", "red"], ["wallet", "بانسيون صغيرة", "green"]], gap=1.1),
   PPL("وإلى كنتي كتعرف شي واحد", None, ["woman", "worker"], [(0, "صيفطو لشي واحد", 1.0, "green"), (1, "يلاه نبداو", 3.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط ديال كل كود", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط ديال كل كود", at=0.1, until="نبداو بالكود اللي"),
   CODEC("نبداو بالكود اللي", "الشرط اللول هو العمر", 0, gap=0.4),
   dict(k="vs", at="الشرط اللول هو العمر", until="والشرط التاني هو المدخول", box=VSB,
        right=dict(title="الصغار", value="< 6", sub="سنين", icon="school", color="blue"),
        left=dict(title="الكبار", value="> 65", sub="عام", icon="user", color="gold"), gap=1.5),
   dict(k="big", text="36.151,98 €", sub="E01 · REDDITO FAMILIARE ANNUO", at="والشرط التاني هو المدخول", until="يعني العمر بوحدو"),
   PPL("يعني العمر بوحدو", "نرجعو للحاج محمد", ["elder"], [(0, "76 عام · والعائلة فوق العتبة", 0.8, "red")]),
   *PAIR(N_TO, "نرجعو للحاج محمد", "المجموع تلاتة وعشرين", "elder", "14.000 + 9.000", "gold"),
   dict(k="bars", at="المجموع تلاتة وعشرين", until="دابا رشيد فبيرغامو", box=BARB, bars=[
     ["الحاج محمد وفاطنة", 64, "23.000 €", "green"], ["العتبة E01", 100, "36.151,98 €", "gold"]]),
   *PAIR(N_BG, "دابا رشيد فبيرغامو", "المجموع تمنية وتلاتين", "man", "22.000 + 16.000", "blue"),
   dict(k="bars", at="المجموع تمنية وتلاتين", until="الكود التاني", box=BARB, bars=[
     ["العتبة E01", 95, "36.151,98 €", "gold"], ["رشيد ومراتو", 100, "38.000 €", "red"]]),
   CODEC("الكود التاني", "العتبة هنا صغيرة", 1, gap=0.1),
   dict(k="rows", at="العتبة هنا صغيرة", until="يوسف فبولونيا، عندو مرا", y=280, gap=125, size=46, rows=[
     ("بوحدك", "8.263,31 €", "العتبة هنا صغيرة"), ("مع المرا ولا الراجل", "11.362,05 €", "مع المرا ولا الراجل"),
     ("على كل ولد", "516,46 €", "وعلى كل ولد")]),
   *PAIR(N_BO, "يوسف فبولونيا، عندو مرا", "والكود التالت", "worker", "12.394,97 €", "green"),
   CODEC("والكود التالت", "الحاجة زهرة كتشد", 2, gap=0.1),
   PPL("الحاجة زهرة كتشد", "والكود الرابع", ["woman"], [(0, "E03 · بلا عتبة أخرى", 0.8, "green")]),
   CODEC("والكود الرابع", "خديجة فنابولي، عندها", 3, gap=0.1),
   *PAIR(S_NA, "خديجة فنابولي، عندها", "وآدم فميلانو", "hijab", "فوق العتبة بشوية", "red"),
   *PAIR(N_MI, "وآدم فميلانو", "الخلاصة ديال هاد الفصل", "child", "E01", "green"),
   dict(k="text", text="المدخول ديما ديال العائلة · ماشي ديال الشخص بوحدو", at="الخلاصة ديال هاد الفصل", until=None, y=520),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · أشمن مدخول، وشكون فالعائلة", src=S_RED, items=[
   dict(k="chapter", num="03", title="المدخول والعائلة", at=0.1, until="هنا كيغلطو بزاف"),
   dict(k="vs", at="هنا كيغلطو بزاف", until="أولا: أشمن عام؟", box=VSB,
        right=dict(title="الإيزي", value="ISEE", sub="ما كيتحسبش هنا", icon="x", color="red"),
        left=dict(title="المدخول الخام", value="REDDITO", sub="ديال العائلة الضريبية", icon="calculator", color="green"), gap=2.5),
   dict(k="steps", at="أولا: أشمن عام؟", until="خود مثال كريم", box=MID, steps=[
     ["المداخيل ديال العام اللي فات", "2025"], ["الديكلاراسيون", "2026"], ["الإعفاء من أبريل", "2027"]], gap=2.0, check_after=999),
   *PAIR(N_TO, "خود مثال كريم", "تانيا: شكون كيدخل", "worker", "بلا خدمة دابا", "red"),
   dict(k="hub", at="تانيا: شكون كيدخل", until="المرا ولا الراجل كيتحسب", box=HUBB, center=["users", "NUCLEO FISCALE"],
        items=[["user", "نتا", "gold"], ["heart", "المرا ولا الراجل", "red"], ["school", "الولاد على حسابك", "blue"], ["users", "عائلة أخرى على حسابك", "green"]], gap=1.2),
   dict(k="warn", text="المرا ولا الراجل كيتحسب ديما · غير الفراق بالحكم كيخرجو", at="المرا ولا الراجل كيتحسب", until="والولاد؟ الولد", y=600),
   dict(k="bars", at="والولاد؟ الولد", until="تالتا: شنو كيتحسب", box=BARB, bars=[
     ["الولد · العتبة", 71, "2.840,51 €", "gold"], ["تحت 24 عام", 100, "4.000 €", "green"]]),
   dict(k="icons", at="تالتا: شنو كيتحسب", until="وهنا كاين خلاف", box=ICB, cols=3, items=[
     ["wallet", "البانسيون", "gold"], ["briefcase", "الصالير", "blue"], ["home", "الكرا", "green"]], gap=1.2),
   PPL("وهنا كاين خلاف", "وعلاش ماشي الإيزي؟", ["man", "office"], [(0, "قريب من العتبة؟", 0.8, "gold"), (1, "سول الكاف ولا الباترونا", 3.5, "green")]),
   dict(k="vs", at="وعلاش ماشي الإيزي؟", until="رابعا: المدخول خام", box=VSB,
        right=dict(title="الإيزي", value="دار + كونطو", sub="بزاف ديال الحوايج", icon="home", color="blue"),
        left=dict(title="التيكيت", value="المدخول", sub="غير هو", icon="coin-euro", color="green"), gap=2.5),
   dict(k="doc", at="رابعا: المدخول خام", until="نرجعو لرشيد", box=DOCB, title="CERTIFICAZIONE UNICA", rows=["REDDITO LORDO", "RITENUTE IRPEF", "NETTO"], focus=0, tag="الخام · ماشي الصافي", done=[], warn=[], doc_at=0.4),
   *PAIR(N_BG, "نرجعو لرشيد", "وشوف الحاج محمد", "man", "الصالير ديال مراتي كيتزاد", "red"),
   PPL("وشوف الحاج محمد", "والأوراق اللي خاصك", ["elder", "worker"], [(0, "ولدي ساكن معايا", 0.8, "gold"), (1, "ماشي على حسابك", 3.2, "green")]),
   dict(k="icons", at="والأوراق اللي خاصك", until=None, box=ICB, cols=3, items=[
     ["file-text", "CU", "gold"], ["receipt-tax", "DICHIARAZIONE", "blue"], ["building-bank", "PENSIONE INPS", "green"]], gap=1.2),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · والمغرب؟ العائلة والمدخول والواليدين", src=S_MAR, items=[
   dict(k="chapter", num="04", title="والمغرب؟", at=0.1, until="هاد الفصل خاص بينا"),
   MAPF(MED_TO, "هاد الفصل خاص بينا", "ما كاينش أبوستيل"),
   dict(k="icons", at="ما كاينش أبوستيل", until="تانيا: المرا والولاد", box=ICB, cols=3, items=[
     ["file-text", "CODICE FISCALE", "gold"], ["id", "TESSERA SANITARIA", "blue"], ["x", "APOSTILLE", "red"]], gap=1.0),
   *PAIR(MED_BO, "تانيا: المرا والولاد", "ولكن رد البال: الإعفاء", "woman", "على حسابك حتى فالمغرب", "green"),
   dict(k="warn", text="الإعفاء كيخدم غير فالصحة الإيطالية", at="ولكن رد البال: الإعفاء", until="تالتا: المدخول اللي جاي", y=600),
   MAPF(MAROC_C, "تالتا: المدخول اللي جاي", "ما لقيناش جوج"),
   PPL("ما لقيناش جوج", "رابعا: الواليدين", ["man", "office"], [(0, "عندي كرا فالمغرب", 0.8, "gold"), (1, "سول الكاف قبل", 3.0, "green")]),
   dict(k="vs", at="رابعا: الواليدين", until="خامسا: السفر للمغرب", box=VSB,
        right=dict(title="فيزا الزيارة", value="لا", sub="التأمين ديال الفيزا", icon="plane", color="red"),
        left=dict(title="التجمع العائلي", value="ممكن", sub="مسجلين فالصحة", icon="users", color="green"), gap=6.0),
   *PAIR(MED_TO, "خامسا: السفر للمغرب", "والحاجة زهرة، اللي", "elder", "الإعفاء كيبقى فإيطاليا", "blue"),
   PPL("والحاجة زهرة، اللي", "وسادسا: الأسماء", ["woman"], [(0, "سول الإينبس قبل ما تطول", 0.8, "red")]),
   dict(k="doc", at="وسادسا: الأسماء", until="وسابعا: التيسيرا", box=DOCB, title="TESSERA SANITARIA", rows=["COGNOME", "NOME", "CODICE FISCALE"], focus=0, tag="نفس السمية ديال البيرميسو", done=[], warn=[], doc_at=0.4),
   dict(k="steps", at="وسابعا: التيسيرا", until="إلى عجبك هاد الشرح", box=MID, steps=[
     ["البيرميسو كيسالي", "1"], ["الوصل · الأسل", "2"], ["البيرميسو الجديد", "3"]], gap=2.5, check_after=999),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات: شوف، طلب، قرا الروشيطة", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات", at=0.1, until="الخطوة اللولى: عرف"),
   dict(k="hub", at="الخطوة اللولى: عرف", until="كيفاش تشوف؟", box=HUBB, center=["clipboard-check", "LISTE MEF"],
        items=[["user", "E01", "gold"], ["wallet", "E03", "green"], ["coin-euro", "E04", "blue"], ["stethoscope", "الطبيب", "red"]], gap=1.2),
   dict(k="vs", at="كيفاش تشوف؟", until="الخطوة التانية", box=VSB,
        right=dict(title="طبيب العائلة", value="SISTEMA TS", sub="كيشوف", icon="stethoscope", color="gold"),
        left=dict(title="الفاشيكولو", value="FSE", sub="SPID · CIE", icon="phone", color="blue"), gap=3.0),
   CODEC("الخطوة التانية", "فين؟ فالأسل", 1, gap=0.1),
   *PAIR(IT_RM, "فين؟ فالأسل", "شنو تدي معاك؟", "clerk", "بلاش", "green"),
   dict(k="icons", at="شنو تدي معاك؟", until="نشوفو يوسف فبولونيا", box=ICB, cols=3, items=[
     ["e-passport", "PASSAPORTO", "gold"], ["id", "TESSERA SANITARIA", "blue"], ["file-certificate", "CENTRO PER L'IMPIEGO", "green"]], gap=1.1),
   *PAIR(N_BO, "نشوفو يوسف فبولونيا", "الخطوة التالتة", "worker", "E02 · العائلة كاملة", "green"),
   RX("الخطوة التالتة", "وفيها حتى الكوديتشي", 2, "ESENZIONE"),
   RX("وفيها حتى الكوديتشي", "إلى لقيتي الخانة خاوية", 1, "CODICE FISCALE", done=[2]),
   dict(k="warn", text="الخانة خاوية؟ قول للطبيب قبل ما تحجز", at="إلى لقيتي الخانة خاوية", until="الخطوة الرابعة: المدة", y=600),
   dict(k="calendar", at="الخطوة الرابعة: المدة", until="الخطوة الخامسة", box=WIDE, day=31, month=3, sub="من 1 أبريل · فبزاف ديال الجهات"),
   dict(k="steps", at="الخطوة الخامسة", until="ونشوفو خديجة فنابولي", box=MID, steps=[
     ["لقيتي خدمة", "E02"], ["المدخول طلع", "REDDITO"], ["قول للأسل", "ASL"]], gap=2.0, check_after=999),
   *PAIR(S_NA, "ونشوفو خديجة فنابولي", "والثمن ديال هاد الخطوات", "hijab", "FSE · ما لقات والو", "blue"),
   dict(k="big", text="0 €", sub="AUTOCERTIFICAZIONE · GRATUITA", at="والثمن ديال هاد الخطوات", until="ورد البال: الإعفاء"),
   dict(k="text", text="الإعفاء ما كيزربش الموعد · غير ما كتخلصش", at="ورد البال: الإعفاء", until="الخلاصة: إي زيرو واحد", y=520),
   dict(k="rows", at="الخلاصة: إي زيرو واحد", until=None, y=280, gap=125, size=46, rows=[
     ("E01 · E03 · E04", "LISTE", "الخلاصة: إي زيرو واحد"), ("E02", "AUTOCERT.", "إي زيرو جوج، طلبو"), ("كل عام", "CHECK", "وكل عام، شوف")]),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · الحالات الخاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="الحالات الخاصة", at=0.1, until="الحالة اللولى"),
   dict(k="vs", at="الحالة اللولى", until="الحالة التانية", box=VSB,
        right=dict(title="PARTITA IVA", value="لا", sub="E02", icon="x", color="red"),
        left=dict(title="خدام بالكونطرا", value="E02", sub="إلى تحيد", icon="briefcase", color="green"), gap=3.0),
   *PAIR(N_MI, "الحالة التانية", "الحالة التالتة", "student", "عمري ما خدمت", "red"),
   dict(k="bars", at="الحالة التالتة", until="الحالة الرابعة", box=BARB, bars=[
     ["البانسيون", 60, "PENSIONE", "gold"], ["الصالير", 40, "STIPENDIO", "blue"], ["المجموع", 100, "TOTALE", "green"]]),
   MAPF(IT_4, "الحالة الرابعة", "الحالة الخامسة"),
   dict(k="icons", at="الحالة الخامسة", until="الحالة السادسة", box=ICB, cols=3, items=[
     ["stethoscope", "الزيارات", "green"], ["droplet", "التحاليل", "green"], ["pill", "الدوا · حسب الجهة", "gold"]], gap=1.4),
   dict(k="cards", at="الحالة السادسة", until="الحالة السابعة", box=WIDE, cols=3, focus=0, focus_at=2.0,
        cards=[["map-pin", "كودات جهوية", "REGIONE"], ["building-hospital", "الأسل", "ASL"], ["phone", "سول", "?"]], gap=0.8),
   dict(k="hub", at="الحالة السابعة", until="الحالة التامنة", box=HUBB, center=["building-hospital", "ESENZIONI"],
        items=[["coin-euro", "المدخول", "gold"], ["pill", "المرض المزمن", "red"], ["user", "العجز", "blue"], ["heart", "الحمل", "green"]], gap=1.2),
   *PAIR(N_MI, "الحالة التامنة", "الحالة التاسعة", "child", "6 سنين · الكود كيسالي", "gold"),
   PPL("الحالة التاسعة", "الحالة العاشرة", ["woman", "doctor"], [(0, "E01 و E03", 0.8, "gold"), (1, "كود واحد فالروشيطة", 3.0, "green")]),
   dict(k="vs", at="الحالة العاشرة", until="الحالة الحاداش", box=VSB,
        right=dict(title="الطبيب الخاص", value="كاملة", sub="الفاتورة للسبعة تلاتين", icon="receipt", color="red"),
        left=dict(title="الروشيطة SSN", value="0 €", sub="مع الإعفاء", icon="ticket", color="green"), gap=3.0),
   *PAIR(S_NA, "الحالة الحاداش", "الحالة التناش", "hijab", "واش كاين شي حل؟", "blue"),
   dict(k="steps", at="الحالة التناش", until="الخلاصة: كل حالة", box=MID, steps=[
     ["الوصل ديال التجديد", "1"], ["التيسيرا بالوصل", "2"], ["الإعفاء كيبقى", "3"]], gap=2.0, check_after=999),
   dict(k="text", text="كل حالة · سؤال للأسل ولا للطبيب", at="الخلاصة: كل حالة", until=None, y=520),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء، وشنو دير إلى خرجات خايبة", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء اللي كتكلف", at=0.1, until="الخطأ اللول"),
   PPL("الخطأ اللول", "الخطأ التاني", ["elder"], [(0, "عندي 65 · كافي؟ لا", 0.8, "red")]),
   *PAIR(N_BG, "الخطأ التاني", "الخطأ التالت", "man", "نسيت الصالير ديال مراتي", "red"),
   dict(k="steps", bad=True, at="الخطأ التالت", until="الخطأ الخامس", box=MID, steps=[
     ["هاد العام بلاصة اللي فات", "3"], ["الصافي بلاصة الخام", "4"]], gap=2.5, check_after=999),
   dict(k="steps", bad=True, at="الخطأ الخامس", until="الخطأ السابع", box=MID, steps=[
     ["E02 وانت خدام", "5"], ["ما شفتيش الروشيطة", "6"]], gap=2.5, check_after=999),
   dict(k="calendar", at="الخطأ السابع", until="الخطأ التامن", box=WIDE, day=31, month=3, sub="جدد التصريح · فبزاف ديال الجهات"),
   dict(k="steps", bad=True, at="الخطأ التامن", until="الخطأ الحاداش", box=MID, steps=[
     ["توقع بلا أرقام", "8"], ["توقع بلا ما تقرا", "9"], ["الطبيب الخاص", "10"]], gap=2.2, check_after=999),
   *PAIR(N_MI, "الخطأ الحاداش", "وهنا خاصنا نهضرو", "child", "E01 · ما عارفينش", "gold"),
   dict(k="hub", at="وهنا خاصنا نهضرو", until="شنو كيوقع إلى بان", box=HUBB, center=["shield-check", "CONTROLLI"],
        items=[["receipt-tax", "الضرائب", "gold"], ["building-bank", "الإينبس", "blue"], ["building-hospital", "الأسل", "green"], ["file-text", "التصريح", "red"]], gap=1.2),
   dict(k="steps", at="شنو كيوقع إلى بان", until="وكاين أكثر من هادشي", box=MID, steps=[
     ["الأسل كتطلب التيكيت", "1"], ["مدة باش تخلص ولا تشرح", "2"]], gap=2.5, check_after=999),
   dict(k="warn", text="التصريح الكذاب جريمة · DPR 445/2000 art. 76", at="وكاين أكثر من هادشي", until="خود مثال. سعيد", y=600),
   *PAIR(N_BS, "خود مثال. سعيد", "شنو دير إلى جاتك", "man", "6 × 30 € = 180 €", "red"),
   dict(k="cards", at="شنو دير إلى جاتك", until="وإلى كان الغلط من السيستيم", box=WIDE, cols=4,
        cards=[["mail", "اقرا الرسالة", "1"], ["file-text", "جمع الوراق", "2"], ["scale", "شرح بالكتابة", "3"], ["coin-euro", "خلص فالمدة", "4"]], gap=1.4),
   PPL("وإلى كان الغلط من السيستيم", "والنصيحة الكبيرة", ["woman", "clerk"], [(0, "خلصت وأنا عندي الحق", 0.8, "gold"), (1, "سول على الرجوع · الوصل", 3.5, "green")]),
   dict(k="text", text="سؤال اليوم أحسن من فاتورة غدا", at="والنصيحة الكبيرة", until=None, y=520, size=64),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   QA("السؤال اللول", "السؤال التاني", "elder", "مراتي فستين عام؟", "E01 ليك نتا برك"),
   QA("السؤال التاني", "السؤال التالت", "worker", "كنشد النازبي", "إيه · إلى العام اللي فات تحت", "gold"),
   QA("السؤال التالت", "السؤال الرابع", "man", "غير للطاليان؟", "لا · المهم SSN"),
   QA("السؤال الرابع", "السؤال الخامس", "woman", "ولدي خدام", "فوق العتبة · ما كيدخلش"),
   QA("السؤال الخامس", "السؤال السادس", "hijab", "مفارقين بلا حكم", "كيتحسب"),
   dict(k="icons", at="السؤال السادس", until="السؤال السابع", box=ICB, cols=3, items=[
     ["stethoscope", "الزيارات", "green"], ["droplet", "التحاليل", "green"], ["pill", "الدوا · حسب الجهة", "gold"]], gap=1.0),
   dict(k="big", text="0 €", sub="الطلب بلاش", at="السؤال السابع", until="السؤال التامن"),
   QA("السؤال التامن", "السؤال التاسع", "girl", "خلصت بلا حق؟", "سول الأسل · الوصل"),
   QA("السؤال التاسع", "السؤال العاشر", "elder", "الحد الأدنى؟", "الورقة ديال الإينبس"),
   *PAIR(MED_TO, "السؤال العاشر", "السؤال الحاداش", "woman", "جات بفيزا الزيارة", "red"),
   QA("السؤال الحاداش", "السؤال التناش", "man", "3 شهور فالمغرب", "ما مربوطش بالسفر"),
   QA("السؤال التناش", "السؤال التلطاش", "worker", "خدمة لشهرين", "قول للأسل"),
   QA("السؤال التلطاش", "السؤال الربعطاش", "woman", "جوج كودات؟", "واحد فالروشيطة"),
   *PAIR(MED_BO, "السؤال الربعطاش", "السؤال الخمسطاش", "hijab", "مراتي فالمغرب", "green"),
   QA("السؤال الخمسطاش", "السؤال السطاش", "worker", "الصالير صغير", "E02 لا · شوف E01 للولاد"),
   dict(k="calendar", at="السؤال السطاش", until="وإلى عندك سؤال آخر", box=WIDE, day=1, month=4, sub="شوف واش الكود باقي كاين"),
   PPL("وإلى عندك سؤال آخر", None, ["woman", "man"], [(0, "كتب سؤالك", 0.8, "gold"), (1, "فالكومونتير", 2.5, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: عرف العمر"),
   CODEC("واحد: عرف العمر", "جوج: جمع المدخول", 0, gap=0.5),
   dict(k="hub", at="جوج: جمع المدخول", until="تلاتة: قارن مع العتبة", box=HUBB, center=["calculator", "REDDITO LORDO"],
        items=[["user", "نتا", "gold"], ["heart", "المرا ولا الراجل", "red"], ["users", "اللي على حسابك", "blue"], ["calendar", "العام اللي فات", "green"]], gap=1.0),
   dict(k="rows", at="تلاتة: قارن مع العتبة", until="ربعة: شوف الفاشيكولو", y=280, gap=125, size=46, rows=[
     ("E01", "36.151,98 €", "تلاتة: قارن مع العتبة"), ("E02 · E04", "8.263,31 €", "تمنية آلاف ومتين"), ("+ المرا · + الولد", "11.362,05 · 516,46", "مع الزيادات")]),
   RX("ربعة: شوف الفاشيكولو", "سبعة: إلى تبدل", 2, "ESENZIONE"),
   dict(k="warn", text="تبدل شي حاجة؟ قول للأسل فالحين", at="سبعة: إلى تبدل", until="تمنية: شوف التاريخ", y=600),
   dict(k="calendar", at="تمنية: شوف التاريخ", until="تسعود: إلى عندك مدخول", box=WIDE, day=31, month=3, sub="فبزاف ديال الجهات"),
   MAPF(MED_TO, "تسعود: إلى عندك مدخول", "عشرة: احتافظ"),
   dict(k="icons", at="عشرة: احتافظ", until="وتذكر التواريخ", box=ICB, cols=3, items=[
     ["receipt", "الوصولات", "gold"], ["file-certificate", "CENTRO IMPIEGO", "blue"], ["id", "PERMESSO + TESSERA", "green"]], gap=1.5),
   dict(k="big", text="3", sub="شهور تقريبا حتى 31 مارس", at="وتذكر التواريخ", until="ونعاودو الناس ديالنا"),
   MAPF(IT_4, "ونعاودو الناس ديالنا", "رشيد: لا"),
   dict(k="rows", at="رشيد: لا", until="والفكرة الكبيرة", y=260, gap=110, size=42, rows=[
     ("رشيد", "NO", "رشيد: لا"), ("يوسف", "E02", "يوسف: إي زيرو"), ("كريم", "NO 2026", "كريم: ماشي"),
     ("خديجة", "NO", "خديجة: لا"), ("زهرة · آدم", "E03 · E01", "الحاجة زهرة: إي")]),
   dict(k="text", text="الإعفاء ماشي صدقة · هو حق", at="والفكرة الكبيرة", until="تذكير: هادا محتوى", y=520, size=64),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة طبية ولا قانونية · سول الأسل", at="تذكير: هادا محتوى", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="سيفي هاد الفيديو", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("سيفي هاد الفيديو", "ونتا، واش عندك", ["woman", "worker"], [(0, "سيفي الفيديو", 0.8, "gold"), (1, "صيفطو لشي واحد", 3.0, "green")]),
   dict(k="vs", at="ونتا، واش عندك", until="وشكرا على المتابعة", box=VSB,
        right=dict(title="الإعفاء", value="0 €", sub="عندي", icon="ticket", color="green"),
        left=dict(title="كنخلص", value="TICKET", sub="كل مرة", icon="receipt", color="red"), gap=1.5),
   dict(k="map", at="وشكرا على المتابعة", until=None, box=BIGMAP, **MED_TO),
 ]),
]

THUMB = dict(
  title=[("كتخلص التيكيت عند الطبيب؟", GOLD), "الإعفاء بالمدخول", "E01 · E02 · E03 · E04"],
  num="0 €", numsub="التيكيت · تحت 36.151 أورو",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
