import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-27-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-12-27-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-12-27-final")
BRAND = "مغاربة إيطاليا"
GOLD = (236, 196, 96)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
def _cut(k, old, new=""):
    assert old in T[k], (k, old); T[k] = T[k].replace(old, new, 1)
CUTS = []
for _c in CUTS:
    _cut(*_c)

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة · conto di base 2026 · persone di fantasia · nessuna banca citata"
S_REQ = "DM MEF 70/2018 · TUB art. 126-noviesdecies e ss. · Leggioggi 10/6/2026 · Brocardi 11/12/2026 · QuiFinanza 10/8/2026"
S_DOC = "Banca d'Italia, orientamenti 5/8/2026 · Arletti Partners 3/11/2026 · ASGI · ABI «Benvenuto in banca»"
S_MAR = "IVAFE 34,20 € (Money.it · Fiscal Focus) · contanti < 5.000 € (L. 197/2022) · verifica del beneficiario (Banca d'Italia)"
S_PASSI = "Leggioggi · PMI.it · QuiFinanza (10 giorni lavorativi) · bollo 34,20 € > 5.000 € (Facile.it · BusinessOnline) · portabilità 12 giorni (Facile.it · Altroconsumo)"
S_CASI = "Banca d'Italia 5/8/2026 · InfoImmigrazione (Trib. Roma 21/12/2020) · Reg. UE 260/2012 art. 9 (Altroconsumo · Banca d'Italia)"
S_ERR = "ABF: MIMIT · Poste «ABF in parole semplici» · PMI.it · Altroconsumo · calcoli nostri"
S_QA = "Fonti dei capitoli 02-07 · persone di fantasia · nessuna banca citata"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
HUBB = (260, 200, 1660, 860); WIDE = (260, 220, 1660, 830); ICB = (160, 330, 1760, 860); DOCB = (560, 190, 1360, 880)

MED_TO = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Torino", "plane"], pins=["Torino", "Casablanca"], labels=False)
MED_MI = dict(view="med", hl=["ITA", "MAR"], route=["Milano", "Casablanca", "plane"], pins=["Milano", "Casablanca"], labels=False)
MAROC_C = dict(view="maroc", hl=["MAR"], pins=["Casablanca"], labels=False)
N_TO = dict(view="north", pins=["Torino"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
S_NA = dict(view="south", pins=["Napoli"], labels=False)
IT_4 = dict(view="italy", pins=["Torino", "Milano", "Bologna", "Napoli"], labels=False)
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
DOC_ROWS = ["PASSAPORTO", "PERMESSO / RICEVUTA", "CODICE FISCALE", "ISEE < 11.600 €", "NESSUN ALTRO CONTO"]
DOC_TAGS = ["01 · PASSAPORTO", "02 · PERMESSO", "03 · CODICE FISCALE", "04 · ISEE", "05 · DICHIARAZIONE"]
def DOC(at, until, focus, done=()):
    return dict(k="doc", at=at, until=until, box=DOCB, title="CONTO DI BASE · RICHIESTA", rows=DOC_ROWS,
                focus=focus, tag=DOC_TAGS[focus], done=list(done), warn=[], doc_at=0.4)

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · الكونطو فالبنكا: الدليل", src=S_HOME, items=[
   PPL(0.2, "بلا كونطو ما كتقدرش", ["man", "clerk"], [(0, "باغي نحل كونطو", 1.0, "gold"), (1, "شمن كونطو؟", 4.0, "blue")]),
   dict(k="icons", at="بلا كونطو ما كتقدرش", until="والإينبس كتطلب الإيبان", box=ICB, cols=3, items=[
     ["briefcase", "الصالير", "gold"], ["building-bank", "الإينبس", "green"], ["bolt", "الضو والكرا", "blue"]], gap=1.4),
   dict(k="warn", text="الإيبان خاصو يكون باسمك ولا مشترك معاك", at="والإينبس كتطلب الإيبان", until="إلى ما زال ما مشترك", y=600),
   dict(k="cta", at="إلى ما زال ما مشترك", until="علاش هاد الدليل مهم؟", text="ابوني + فعل الجرس", sub="كل فيديو جديد كيوصلك"),
   dict(k="vs", at="علاش هاد الدليل مهم؟", until="وإلى كان الإيزي ديالك", box=VSB,
        right=dict(title="كونطو عادي", value="كرا", sub="مصاريف كل شهر", icon="credit-card", color="red"),
        left=dict(title="CONTO DI BASE", value="0 €", sub="حسب الإيزي", icon="wallet", color="green"), gap=3.0),
   dict(k="big", text="11.600 €", sub="ISEE · CANONE 0 € · BOLLO 0 €", at="وإلى كان الإيزي ديالك", until="وحتى المتقاعدين"),
   dict(k="big", text="18.000 €", sub="PENSIONE LORDA ANNUA · CANONE 0 €", at="وحتى المتقاعدين", until="والجديد ديال هاد العام"),
   dict(k="hub", at="والجديد ديال هاد العام", until="والأرقام كتبين المشكل", box=HUBB, center=["building-bank", "BANCA D'ITALIA"],
        items=[["file-text", "RICEVUTA", "gold"], ["id", "CODICE FISCALE", "blue"], ["users", "بلا تمييز", "green"], ["wallet", "CONTO DI BASE", "red"]], gap=1.4),
   dict(k="bars", at="والأرقام كتبين المشكل", until="فهاد الفيديو غادي نتبعو", box=BARB, bars=[
     ["مفتوحين · 2025", 3, "180.000", "gold"], ["عندهم الحق", 100, "7.000.000", "green"]]),
   MAPF(IT_4, "فهاد الفيديو غادي نتبعو", "يوسف، خدام فتورينو"),
   *PAIR(N_TO, "يوسف، خدام فتورينو", "خديجة فبولونيا", "worker", "ISEE قليل", "gold"),
   *PAIR(N_BO, "خديجة فبولونيا", "سعيد فنابولي", "hijab", "عندي غير الوصل", "red"),
   *PAIR(S_NA, "سعيد فنابولي", "ونادية فميلانو", "elder", "PENSIONE INPS", "green"),
   *PAIR(N_MI, "ونادية فميلانو", "والطريق ديال الفيديو", "woman", "IBAN أوروبي", "blue"),
   dict(k="cards", at="والطريق ديال الفيديو", until="الأرقام اللي غادي نعطيو", box=WIDE, cols=4,
        cards=[["scale", "الشروط", "02"], ["file-text", "الوراق", "03"], ["map-pin", "المغرب", "04"], ["coin-euro", "الثمن", "05"],
               ["users", "حالات", "06"], ["alert-triangle", "الأخطاء", "07"], ["phone", "سؤال وجواب", "08"], ["clipboard-check", "اللائحة", "09"]], gap=0.9),
   dict(k="warn", text="كل رقم فجوج مصادر · ما كنقولوش شمن بنكا", at="الأرقام اللي غادي نعطيو", until="وعلاش دابا بالضبط؟", y=600),
   dict(k="calendar", at="وعلاش دابا بالضبط؟", until="وغادي نشوفو حتى فصل خاص", box=WIDE, day=31, month=12, sub="الإيزي كيسالي · فيناير الإيزي الجديد"),
   MAPF(MED_TO, "وغادي نشوفو حتى فصل خاص", "وشكون خاصو هاد الفيديو؟"),
   dict(k="icons", at="وشكون خاصو هاد الفيديو؟", until="وإلى كنتي كتعرف شي واحد", box=ICB, cols=4, items=[
     ["plane", "جديد", "gold"], ["credit-card", "كيخلص بزاف", "red"], ["user", "متقاعد", "green"], ["file-text", "مرفوض", "blue"]], gap=1.2),
   PPL("وإلى كنتي كتعرف شي واحد", None, ["woman", "worker"], [(0, "صيفطو لشي واحد", 1.0, "green"), (1, "يلاه نبداو", 3.0, "gold")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · شنو هو الكونطو دي بازي، وشكون عندو الحق", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط والحق", at=0.1, until="الكونطو دي بازي هو كونطو"),
   dict(k="hub", at="الكونطو دي بازي هو كونطو", until="القانون الأوروبي والقانون الإيطالي", box=HUBB, center=["wallet", "CONTO DI BASE"],
        items=[["briefcase", "الصالير", "gold"], ["receipt", "الفاتورات", "blue"], ["cash", "جبيد الفلوس", "green"], ["credit-card", "الكارطا", "red"]], gap=1.3),
   dict(k="icons", at="القانون الأوروبي والقانون الإيطالي", until="شكون عندو الحق؟", box=ICB, cols=3, items=[
     ["building-bank", "البنوك", "gold"], ["mailbox", "البوسطا", "blue"], ["phone", "كونطوات الأداء", "green"]], gap=1.2),
   PPL("شكون عندو الحق؟", "الشرط المهم", ["man", "hijab", "worker"], [(0, "عندي البيرميسو", 0.8, "green"), (1, "طالبة اللجوء", 3.0, "blue"), (2, "بلا سكنى ثابتة", 5.5, "gold")]),
   dict(k="vs", at="الشرط المهم", until="دابا الفلوس", box=VSB,
        right=dict(title="كونطو آخر فإيطاليا", value="لا", sub="ولا باغي تسدو", icon="x", color="red"),
        left=dict(title="الاستعمال", value="شخصي", sub="ماشي للتجارة", icon="user", color="green"), gap=3.5),
   dict(k="cards", at="دابا الفلوس", until="الحالة التانية", box=WIDE, cols=3, focus=0, focus_at=3.0,
        cards=[["wallet", "العادي", "canone ridotto"], ["file-text", "الإيزي", "< 11.600 €"], ["user", "المتقاعد", "< 18.000 €"]], gap=0.8),
   dict(k="cards", at="الحالة التانية", until="خاصك تعطي للبنكا تصريح", box=WIDE, cols=3, focus=1, focus_at=0.3,
        cards=[["wallet", "العادي", "canone ridotto"], ["file-text", "الإيزي", "< 11.600 €"], ["user", "المتقاعد", "< 18.000 €"]], gap=0.1),
   dict(k="doc", at="خاصك تعطي للبنكا تصريح", until="الحالة التالتة", box=DOCB, title="AUTOCERTIFICAZIONE", rows=["ISEE < 11.600 €", "NESSUN ALTRO CONTO DI BASE", "OGNI ANNO: NUOVO ISEE"], focus=0, tag="ISEE", done=[], warn=[], doc_at=0.4),
   dict(k="cards", at="الحالة التالتة", until="وخاصهم يعطيو تصريح", box=WIDE, cols=3, focus=2, focus_at=0.3,
        cards=[["wallet", "العادي", "canone ridotto"], ["file-text", "الإيزي", "< 11.600 €"], ["user", "المتقاعد", "< 18.000 €"]], gap=0.1),
   dict(k="calendar", at="وخاصهم يعطيو تصريح", until="شنو كاين فالكونطو؟", box=WIDE, day=31, month=5, sub="تصريح البانسيون · كل عام"),
   dict(k="icons", at="شنو كاين فالكونطو؟", until="إلى بغيتي عمليات زايدة", box=ICB, cols=4, items=[
     ["cash", "PRELIEVI", "gold"], ["report-money", "BONIFICI", "blue"], ["credit-card", "CARTA", "green"], ["receipt", "ADDEBITI", "red"]], gap=1.0),
   dict(k="warn", text="عمليات زايدة = كتخلص · بلا ثمن مبالغ فيه", at="إلى بغيتي عمليات زايدة", until="وشنو ما كاينش؟", y=600),
   dict(k="icons", at="وشنو ما كاينش؟", until="وهادي فالحقيقة حماية ليك", box=ICB, cols=3, items=[
     ["x", "FIDO", "red"], ["x", "ASSEGNI", "red"], ["x", "TITOLI", "red"]], gap=1.2),
   dict(k="text", text="ما تقدرش تغرق فالديون من هاد الكونطو", at="وهادي فالحقيقة حماية ليك", until="نرجعو للناس ديالنا", y=520),
   *PAIR(N_TO, "نرجعو للناس ديالنا", "سعيد فنابولي، البانسيون", "worker", "ISEE 9.000 € · 0 €", "green"),
   dict(k="bars", at="سعيد فنابولي، البانسيون", until="الخلاصة: البيرميسو كيعطيك", box=BARB, bars=[
     ["سعيد فالعام", 65, "11.700 €", "gold"], ["العتبة", 100, "18.000 €", "green"]]),
   dict(k="rows", at="الخلاصة: البيرميسو كيعطيك", until="وشحال كتربح؟", y=300, gap=130, size=46, rows=[
     ("البيرميسو", "= الحق", "الخلاصة: البيرميسو كيعطيك"), ("الإيزي تحت العتبة", "11.600 €", "الإيزي تحت حداش ألف"),
     ("البانسيون الخام", "18.000 €", "والبانسيون الخام تحت")]),
   dict(k="bars", at="وشحال كتربح؟", until=None, box=BARB, bars=[
     ["شهر", 6, "6 €", "blue"], ["عام", 20, "72 €", "gold"], ["5 سنين", 100, "360 €", "red"]]),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق اللي خاصك فإيطاليا", src=S_DOC, items=[
   dict(k="chapter", num="03", title="الوراق فإيطاليا", at=0.1, until="اللولة: الباسبور ساري"),
   DOC("اللولة: الباسبور ساري", "التانية: البيرميسو ساري", 0),
   DOC("التانية: البيرميسو ساري", "التالتة: الكوديتشي فيسكالي", 1, done=[0]),
   DOC("التالتة: الكوديتشي فيسكالي", "الرابعة، غير إلى بغيتي", 2, done=[0, 1]),
   DOC("الرابعة، غير إلى بغيتي", "الخامسة: التصريح", 3, done=[0, 1, 2]),
   DOC("الخامسة: التصريح", "وإلى ما عندكش سكنى ثابتة", 4, done=[0, 1, 2, 3]),
   PPL("وإلى ما عندكش سكنى ثابتة", "وزيد معاك نمرة التيليفون", ["man", "clerk"], [(0, "ما عنديش دار ثابتة", 0.8, "blue"), (1, "عنوان البوسطا ولا الجمعية", 3.5, "green")]),
   dict(k="icons", at="وزيد معاك نمرة التيليفون", until="البنكا عندها واجب", box=ICB, cols=2, items=[
     ["phone", "التيليفون", "gold"], ["mail", "الإيميل", "blue"]], gap=1.0),
   dict(k="hub", at="البنكا عندها واجب", until="ولكن القاعدة واضحة", box=HUBB, center=["shield-check", "ANTIRICICLAGGIO"],
        items=[["id", "الهوية", "gold"], ["briefcase", "الخدمة", "blue"], ["cash", "منين الفلوس؟", "green"], ["file-text", "BUSTA PAGA", "red"]], gap=1.4),
   dict(k="warn", text="حالة بحالة · ماشي رفض أوتوماتيكي على حساب البلاد", at="ولكن القاعدة واضحة", until="هنا كيدخل الجديد", y=600),
   dict(k="calendar", at="هنا كيدخل الجديد", until="الحق فالكونطو دي بازي كيشمل", box=WIDE, day=5, month=8, sub="BANCA D'ITALIA · 2026"),
   PPL("الحق فالكونطو دي بازي كيشمل", "البنوك خاصها تصاوب", ["hijab", "man", "worker"], [(0, "لاجئة", 0.8, "green"), (1, "طالب اللجوء", 2.5, "blue"), (2, "بلا سكنى", 4.2, "gold")]),
   dict(k="steps", at="البنوك خاصها تصاوب", until="وإلى لقاو بلي", box=MID, steps=[
     ["RICEVUTA PERMESSO", "1"], ["CODICE FISCALE NUMERICO", "2"], ["بلا أسباب عامة", "3"]], gap=1.8, check_after=0.4),
   dict(k="text", text="كيعرضوه عليك حتى إلا ما طلبتيهش", at="وإلى لقاو بلي", until="وإلى رفضو، خاصهم يقولو", y=520),
   dict(k="vs", at="وإلى رفضو، خاصهم يقولو", until="نشوفو خديجة فبولونيا", box=VSB,
        right=dict(title="الرفض", value="علاش؟", sub="بالكتابة", icon="file-text", color="red"),
        left=dict(title="الطريق", value="ABF", sub="ولا BANCA D'ITALIA", icon="scale", color="green"), gap=3.0),
   *PAIR(N_BO, "نشوفو خديجة فبولونيا", "دابا، مع التوجيهات الجديدة", "hijab", "السيستيم ما كيقبلش الوصل؟", "red"),
   PPL("دابا، مع التوجيهات الجديدة", "وزيد حاجة: كاينين بطاقات", ["hijab", "clerk"], [(0, "بغيت الجواب بالكتابة", 0.8, "gold"), (1, "مزيان، نعمرو الطلب", 4.0, "green")]),
   dict(k="vs", at="وزيد حاجة: كاينين بطاقات", until="وقبل ما توقع على أي كونطو", box=VSB,
        right=dict(title="CARTA PREPAGATA", value="IBAN", sub="حل مؤقت", icon="credit-card", color="blue"),
        left=dict(title="CONTO DI BASE", value="حق", sub="بالقانون", icon="wallet", color="green"), gap=3.0),
   dict(k="doc", at="وقبل ما توقع على أي كونطو", until="الخلاصة ديال هاد الفصل", box=DOCB, title="FOGLIO INFORMATIVO", rows=["CANONE MENSILE", "COSTO OPERAZIONI", "CARTA DI DEBITO", "IMPOSTA DI BOLLO"], focus=0, tag="اقرا قبل ما توقع", done=[], warn=[], doc_at=0.4),
   dict(k="rows", at="الخلاصة ديال هاد الفصل", until=None, y=260, gap=115, size=44, rows=[
     ("الباسبور", "PASSAPORTO", "الخلاصة ديال هاد الفصل"), ("البيرميسو ولا الوصل", "RICEVUTA", "البيرميسو ولا الوصل"),
     ("الكوديتشي فيسكالي", "CODICE FISCALE", "الكوديتشي فيسكالي، الإيزي"), ("للمجانية", "ISEE · PENSIONE", "الإيزي ولا وثيقة البانسيون")]),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · والمغرب؟ الكونطو تما والفلوس اللي كتصيفط", src=S_MAR, items=[
   dict(k="chapter", num="04", title="الكونطو والمغرب", at=0.1, until="بزاف منا عندهم جوج كونطوات"),
   MAPF(MED_TO, "بزاف منا عندهم جوج كونطوات", "الحاجة اللولة"),
   dict(k="doc", at="الحاجة اللولة", until="شرحنا هادشي بالتفصيل", box=DOCB, title="DICHIARAZIONE DEI REDDITI", rows=["CONTI ALL'ESTERO", "MAROCCO", "IVAFE 34,20 €"], focus=2, tag="الكونطو اللي فالمغرب", done=[], warn=[], doc_at=0.4),
   dict(k="text", text="شوف الفيديو على الدار والكونطو اللي فالمغرب", at="شرحنا هادشي بالتفصيل", until="الحاجة التانية", y=520),
   dict(k="map", at="الحاجة التانية", until="يعني البونيفيكو للمغرب", box=BIGMAP, **MED_MI),
   dict(k="vs", at="يعني البونيفيكو للمغرب", until="كيفاش تقارن؟", box=VSB,
        right=dict(title="داخل أوروبا", value="SEPA", sub="بنفس القواعد", icon="world", color="green"),
        left=dict(title="للمغرب", value="دولي", sub="مصاريف + الصرف", icon="plane", color="gold"), gap=3.0),
   dict(k="icons", at="كيفاش تقارن؟", until="مثال من الخيال: صيفطتي", box=ICB, cols=2, items=[
     ["percentage", "العمولة", "gold"], ["chart-bar", "السعر ديال الصرف", "blue"]], gap=1.4),
   dict(k="bars", at="مثال من الخيال: صيفطتي", until="وزيد: فإيطاليا ما تقدرش", box=BARB, bars=[
     ["الخسارة فالصرف", 100, "100 DH", "red"]]),
   dict(k="big", text="5.000 €", sub="CONTANTI · VIETATO DA 5.000 € IN SU", at="وزيد: فإيطاليا ما تقدرش", until="والبنوك ولات كتقول ليك"),
   PPL("والبنوك ولات كتقول ليك", "الحاجة التالتة", ["woman", "clerk"], [(0, "السمية ما كتطابقش؟", 0.8, "red"), (1, "حبس وتأكد", 3.5, "green")]),
   MAPF(MAROC_C, "الحاجة التالتة", "والسمية فالباسبور"),
   dict(k="icons", at="والسمية فالباسبور", until="نشوفو يوسف", box=ICB, cols=3, items=[
     ["e-passport", "PASSAPORTO", "gold"], ["id", "PERMESSO", "blue"], ["file-text", "CODICE FISCALE", "green"]], gap=1.0),
   *PAIR(MED_TO, "نشوفو يوسف", "هكا كلشي مكتوب وواضح", "worker", "الصالير للواليدين", "gold"),
   dict(k="hub", at="هكا كلشي مكتوب وواضح", until="وهادي نقطة مهمة", box=HUBB, center=["wallet", "الأثر فالكونطو"],
        items=[["file-certificate", "تجديد البيرميسو", "gold"], ["users", "التجمع العائلي", "green"]], gap=1.5),
   dict(k="icons", at="وهادي نقطة مهمة", until="وكل مرة كنعاودوها", box=ICB, cols=4, items=[
     ["coin-euro", "الدخل", "gold"], ["home", "الكرا", "blue"], ["receipt", "الأداءات", "green"], ["building-bank", "الإينبس", "red"]], gap=1.0),
   PPL("وكل مرة كنعاودوها", "وحتى فالمغرب", ["man", "worker"], [(0, "سلفني الكونطو ديالك", 0.8, "red"), (1, "لا، المسؤولية عليا", 3.5, "green")]),
   MAPF(MAROC_C, "وحتى فالمغرب", "إلى عجبك هاد الشرح"),
   dict(k="cta", at="إلى عجبك هاد الشرح", until=None, text="ابوني فالقناة", sub="وشارك الفيديو مع شي واحد محتاجو"),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات، الوقت والثمن", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والثمن", at=0.1, until="الخطوة اللولة: اختار البنكا"),
   dict(k="icons", at="الخطوة اللولة: اختار البنكا", until="الخطوة التانية: قول بالضبط", box=ICB, cols=3, items=[
     ["building-bank", "البنكا", "gold"], ["mailbox", "البوسطا", "blue"], ["file-text", "FOGLIO INFORMATIVO", "green"]], gap=1.0),
   PPL("الخطوة التانية: قول بالضبط", "الخطوة التالتة", ["worker", "clerk"], [(0, "باغي الكونطو دي بازي", 0.8, "gold"), (1, "وهادا الإيزي ديالي", 4.0, "blue")]),
   dict(k="steps", at="الخطوة التالتة", until="الخطوة الرابعة: الجواب", box=MID, steps=[
     ["البنكا ولا البوسطا", "1"], ["«CONTO DI BASE»", "2"], ["الطلب + نسخة", "3"]], gap=1.0, check_after=0.4),
   dict(k="big", text="10", sub="GIORNI LAVORATIVI · الرفض بالكتابة ومع السبب", at="الخطوة الرابعة: الجواب", until="والأسباب المقبولة قليلة"),
   dict(k="cards", at="والأسباب المقبولة قليلة", until="والبنكا ما تقدرش ترفضك", box=WIDE, cols=4,
        cards=[["world", "ماشي ساكن", "UE"], ["wallet", "كونطو آخر", "stessi servizi"], ["briefcase", "ماشي شخصي", "attività"], ["shield-check", "تبييض", "caso per caso"]], gap=0.9),
   dict(k="warn", text="الديون القديمة ولا الحالة المادية ماشي سبب للرفض", at="والبنكا ما تقدرش ترفضك", until="الخطوة الخامسة", y=600),
   dict(k="icons", at="الخطوة الخامسة", until="دابا الثمن", box=ICB, cols=3, items=[
     ["credit-card", "الكارطا", "gold"], ["file-text", "IBAN", "blue"], ["building-bank", "المعلم · الإينبس", "green"]], gap=1.2),
   dict(k="vs", at="دابا الثمن", until="والتنبر ديال الدولة", box=VSB,
        right=dict(title="ISEE < 11.600", value="0 €", sub="كرا + تنبر", icon="wallet", color="green"),
        left=dict(title="العادي", value="€", sub="كتحددو البنكا", icon="building-bank", color="gold"), gap=3.0),
   dict(k="big", text="34,20 €", sub="BOLLO · GIACENZA MEDIA OLTRE 5.000 €", at="والتنبر ديال الدولة", until="مثال: نادية"),
   dict(k="bars", at="مثال: نادية", until="وإلى عندك كونطو غالي", box=BARB, bars=[
     ["نادية", 100, "34,20 €", "red"], ["يوسف", 4, "0 €", "green"]]),
   dict(k="steps", at="وإلى عندك كونطو غالي", until="هادشي فتناش يوم", box=MID, steps=[
     ["البنكا الجديدة", "1"], ["الطلب", "2"], ["الصالير · الفاتورات", "3"], ["الرصيد", "4"]], gap=2.0, check_after=0.4),
   dict(k="big", text="12", sub="GIORNI LAVORATIVI · GRATIS · 40 € SE IN RITARDO", at="هادشي فتناش يوم", until="وتسدان الكونطو؟"),
   dict(k="icons", at="وتسدان الكونطو؟", until="ونقطة مزيانة فالبورطابيليتا", box=ICB, cols=3, items=[
     ["credit-card", "الكارطات", "gold"], ["file-text", "ورقة التسدان", "blue"], ["check", "0 €", "green"]], gap=1.2),
   PPL("ونقطة مزيانة فالبورطابيليتا", "مثال بالتواريخ", ["woman", "clerk"], [(0, "خاصني نعيط للقديمة؟", 0.8, "blue"), (1, "لا، حنا كنهضرو معاهم", 3.5, "green")]),
   dict(k="calendar", at="مثال بالتواريخ", until="والوقت كامل؟", box=WIDE, day=21, month=1, sub="تقريبا · من 4 يناير + 12 يوم خدمة"),
   dict(k="vs", at="والوقت كامل؟", until="الخلاصة: قول الكونطو دي بازي", box=VSB,
        right=dict(title="الفتح", value="أيام", sub="غالبا", icon="clock", color="blue"),
        left=dict(title="الرفض", value="10", sub="أيام خدمة · القانون", icon="scale", color="gold"), gap=2.5),
   dict(k="rows", at="الخلاصة: قول الكونطو دي بازي", until=None, y=260, gap=115, size=44, rows=[
     ("قول بالسمية", "CONTO DI BASE", "الخلاصة: قول الكونطو دي بازي"), ("جواب الرفض", "10 GG", "جواب الرفض فعشرة"),
     ("التنبر", "> 5.000 €", "التنبر غير فوق"), ("التحويل", "12 GG · 0 €", "والتحويل فتناش")]),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="الحالة اللولة: البيرميسو سالا"),
   *PAIR(N_BO, "الحالة اللولة: البيرميسو سالا", "الحالة التانية: طالبي اللجوء", "hijab", "جبت البيرميسو الجديد", "green"),
   dict(k="icons", at="الحالة التانية: طالبي اللجوء", until="والمحاكم فإيطاليا", box=ICB, cols=3, items=[
     ["file-text", "الوصل + التصويرة", "gold"], ["shield-check", "طابع الكويستورا", "blue"], ["id", "CODICE FISCALE", "green"]], gap=1.2),
   MAPF(IT_RM, "والمحاكم فإيطاليا", "الحالة التالتة: المتقاعد"),
   *PAIR(S_NA, "الحالة التالتة: المتقاعد", "الحالة الرابعة", "elder", "قبل 31 ماي كل عام", "gold"),
   PPL("الحالة الرابعة", "الحالة الخامسة", ["man", "hijab"], [(0, "كونطو مشترك؟", 0.8, "blue"), (1, "إيه، نفس الأسرة", 3.0, "green")]),
   dict(k="steps", at="الحالة الخامسة", until="الحالة السادسة", box=MID, steps=[
     ["كونطو عادي", "1"], ["تسد القديم", "2"], ["IBAN جديد", "3"], ["المعلم · الإينبس", "4"]], gap=3.0, check_after=0.4),
   *PAIR(N_MI, "الحالة السادسة", "هادا اسمو التمييز", "woman", "IBAN أوروبي ماشي إيطالي", "blue"),
   dict(k="big", text="ART. 9", sub="REG. UE 260/2012 · NO ALLA DISCRIMINAZIONE IBAN", at="هادا اسمو التمييز", until="يعني المعلم، الشركة ديال الضو"),
   dict(k="icons", at="يعني المعلم، الشركة ديال الضو", until="نادية تقدر تكتب ليهم", box=ICB, cols=4, items=[
     ["briefcase", "المعلم", "gold"], ["bolt", "الضو", "blue"], ["shield-check", "التأمين", "green"], ["building-store", "الشركات", "red"]], gap=1.0),
   dict(k="steps", at="نادية تقدر تكتب ليهم", until="ولكن انتبه", box=MID, steps=[
     ["كتب ليهم", "1"], ["ANTITRUST", "2"], ["BANCA D'ITALIA", "3"]], gap=2.5, check_after=0.4),
   dict(k="map", at="ولكن انتبه", until="الحالة السابعة", box=BIGMAP, **MED_MI),
   dict(k="vs", at="الحالة السابعة", until="الحالة التامنة", box=VSB,
        right=dict(title="CONTO DI BASE", value="شخصي", sub="الحياة ديالك", icon="user", color="green"),
        left=dict(title="PARTITA IVA", value="كونطو آخر", sub="النشاط", icon="briefcase", color="gold"), gap=3.0),
   PPL("الحالة التامنة", "الحالة التاسعة", ["student", "girl"], [(0, "كملت 18 عام", 0.8, "gold"), (1, "حتى أنا", 3.0, "blue")]),
   PPL("الحالة التاسعة", "والخلاصة: الوصل كيتقبل", ["worker", "clerk"], [(0, "خسرت الخدمة", 0.8, "red"), (1, "الكونطو كيبقى معاك", 3.5, "green")]),
   dict(k="rows", at="والخلاصة: الوصل كيتقبل", until=None, y=260, gap=115, size=44, rows=[
     ("الوصل", "RICEVUTA OK", "والخلاصة: الوصل كيتقبل"), ("طالب اللجوء", "= الحق", "طالب اللجوء عندو"),
     ("المتقاعد", "31/5", "المتقاعد كيجدد"), ("الإيبان الأوروبي", "SEPA OK", "والإيبان الأوروبي")]),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء، وشنو دير إلى رفضاتك البنكا", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء والشكاية", at=0.1, until="الخطأ اللول"),
   PPL("الخطأ اللول", "الخطأ التاني", ["man", "clerk"], [(0, "باغي كونطو وصافي", 0.8, "red"), (1, "هادا فيه الكرا", 3.0, "gold")]),
   dict(k="calendar", at="الخطأ التاني", until="الخطأ التالت", box=WIDE, day=31, month=12, sub="الإيزي كيسالي · جددو كل عام"),
   PPL("الخطأ التالت", "الخطأ الرابع", ["worker", "man"], [(0, "سلفني الكارطا", 0.8, "red"), (1, "لا! المسؤولية عليا", 3.0, "gold")]),
   dict(k="warn", text="البنكا ما كتطلبش الكود فالتيليفون", at="الخطأ الرابع", until="الخطأ الخامس", y=600),
   dict(k="icons", at="الخطأ الخامس", until="الخطأ السادس", box=ICB, cols=2, items=[
     ["id", "البيرميسو الجديد", "gold"], ["x", "الكونطو محبوس", "red"]], gap=1.4),
   dict(k="big", text="5.000 €", sub="CONTANTI · NO", at="الخطأ السادس", until="الخطأ السابع"),
   dict(k="vs", at="الخطأ السابع", until="الخطأ التامن", box=VSB,
        right=dict(title="بالكلام", value="لا", sub="فالشباك", icon="x", color="red"),
        left=dict(title="بالكتابة", value="إيه", sub="ديما", icon="file-text", color="green"), gap=2.0),
   dict(k="warn", text="ما تدخلش الكود فالروابط ديال الرسائل", at="الخطأ التامن", until="الخطأ التاسع", y=600),
   dict(k="icons", at="الخطأ التاسع", until="دابا، شنو دير إلى البنكا رفضات", box=ICB, cols=2, items=[
     ["credit-card", "كونطو قديم", "red"], ["check", "التسدان بلا فلوس", "green"]], gap=1.4),
   dict(k="steps", at="دابا، شنو دير إلى البنكا رفضات", until="البنكا عندها ستين يوم", box=MID, steps=[
     ["RECLAMO · PEC", "1"], ["RACCOMANDATA", "2"], ["EMAIL RECLAMI", "3"]], gap=2.5, check_after=0.4),
   dict(k="bars", at="البنكا عندها ستين يوم", until="الخطوة التانية: إلى ما جاوبوش", box=BARB, bars=[
     ["الشكاية العادية", 100, "60 يوم", "gold"], ["الأداء · البونيفيكو والكارطا", 35, "15 GG", "blue"]]),
   dict(k="hub", at="الخطوة التانية: إلى ما جاوبوش", until="والقرار ديالو ماشي بحال المحكمة", box=HUBB, center=["scale", "ABF"],
        items=[["coin-euro", "20 €", "gold"], ["user", "بلا محامي", "green"], ["calendar", "عام", "blue"], ["report-money", "200.000 €", "red"], ["clock", "4 شهور", "gold"]], gap=1.5),
   dict(k="text", text="البنكا اللي ما طبقاتش · الاسم ديالها كيتنشر", at="والقرار ديالو ماشي بحال المحكمة", until="وكاينة حتى الشكاية مباشرة", y=520),
   dict(k="icons", at="وكاينة حتى الشكاية مباشرة", until="نرجعو لخديجة", box=ICB, cols=2, items=[
     ["building-bank", "BANCA D'ITALIA", "gold"], ["scale", "ANTITRUST · IBAN", "blue"]], gap=1.4),
   *PAIR(N_BO, "نرجعو لخديجة", "بالتواريخ: إلى صيفطات", "hijab", "صيفطت الشكاية", "gold"),
   dict(k="steps", at="بالتواريخ: إلى صيفطات", until="ونصيحة: الجمعيات", box=MID, steps=[
     ["11/1 · RECLAMO", "1"], ["12/3 · RISPOSTA", "2"], ["ABF · 12 MESI", "3"]], gap=2.5, check_after=999),
   PPL("ونصيحة: الجمعيات", None, ["woman", "office"], [(0, "شكون يعاوني؟", 0.8, "blue"), (1, "الجمعيات والباترونا", 3.0, "green")]),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول"),
   QA("السؤال اللول", "السؤال التاني", "man", "غير الباسبور؟", "خاص وثيقة الإقامة"),
   QA("السؤال التاني", "السؤال التالت", "woman", "والبوسطا؟", "إيه، حتى هي"),
   QA("السؤال التالت", "السؤال الرابع", "worker", "الإيزي ديالي 12.000", "العادي بكرا منقوص"),
   QA("السؤال الرابع", "السؤال الخامس", "hijab", "الكوديتشي غير أرقام", "خاصهم يقبلوه"),
   QA("السؤال الخامس", "السؤال السادس", "woman", "الأسينيو أونيكو؟", "إيه، الإيبان باسمك"),
   QA("السؤال السادس", "السؤال السابع", "worker", "الكونطرا واجبة؟", "يسولو، ماشي رفض أوتوماتيكي"),
   QA("السؤال السابع", "السؤال التامن", "student", "IBAN أجنبي؟", "التمييز ممنوع فالسيبا"),
   QA("السؤال التامن", "السؤال التاسع", "elder", "التسدان بشحال؟", "بلا فلوس"),
   *PAIR(MED_TO, "السؤال التاسع", "السؤال العاشر", "man", "أنا مازال فالمغرب", "blue"),
   QA("السؤال العاشر", "السؤال الحاداش", "worker", "الدكوفير؟", "لا، ما كاينش"),
   QA("السؤال الحاداش", "السؤال التناش", "hijab", "نبدل للكونطو دي بازي؟", "إيه، الإيبان كيتبدل"),
   dict(k="calendar", at="السؤال التناش", until="السؤال التلطاش", box=WIDE, day=31, month=12, sub="الإيزي كيسالي · فيناير الجديد للبنكا"),
   QA("السؤال التلطاش", "السؤال الربعطاش", "girl", "وبطاقة مسبقة الدفع؟", "إيه، حتى هي"),
   dict(k="icons", at="السؤال الربعطاش", until="وإلى عندك سؤال آخر", box=ICB, cols=3, items=[
     ["credit-card", "CARTA DI DEBITO", "green"], ["building-store", "الحوانت", "gold"], ["x", "CREDITO", "red"]], gap=1.2),
   PPL("وإلى عندك سؤال آخر", None, ["woman", "man"], [(0, "كتب سؤالك", 0.8, "gold"), (1, "فالكومونتير", 2.5, "green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="واحد: الباسبور ساري"),
   DOC("واحد: الباسبور ساري", "جوج: الكوديتشي فيسكالي", 1, done=[0]),
   DOC("جوج: الكوديتشي فيسكالي", "تلاتة: الإيزي ساري", 2, done=[0, 1]),
   DOC("تلاتة: الإيزي ساري", "ربعة: قول بالسمية", 3, done=[0, 1, 2]),
   dict(k="big", text="CONTO DI BASE", sub="قولها بالسمية", size=150, at="ربعة: قول بالسمية", until="خمسة: الطلب بالكتابة"),
   dict(k="steps", at="خمسة: الطلب بالكتابة", until="تمنية: كل عام جدد", box=MID, steps=[
     ["الطلب + نسخة", "5"], ["جواب الرفض", "6"], ["RECLAMO · ABF", "7"]], gap=3.0, check_after=999),
   dict(k="calendar", at="تمنية: كل عام جدد", until="تسعود: البيرميسو الجديد", box=WIDE, day=31, month=5, sub="المتقاعد · والإيزي كل عام"),
   dict(k="icons", at="تسعود: البيرميسو الجديد", until="حداش: ما تسلفش", box=ICB, cols=2, items=[
     ["id", "PERMESSO NUOVO", "gold"], ["map-pin", "الكونطو فالمغرب", "green"]], gap=2.0),
   dict(k="warn", text="ما تسلفش الكونطو · ما تعطيش الكود", at="حداش: ما تسلفش", until="تناش: إلى عندك كونطو غالي", y=600),
   dict(k="big", text="12", sub="PORTABILITÀ · GIORNI LAVORATIVI · 0 €", at="تناش: إلى عندك كونطو غالي", until="وتذكر التواريخ"),
   dict(k="rows", at="وتذكر التواريخ", until="والفكرة الكبيرة ديال هاد الفيديو", y=280, gap=125, size=46, rows=[
     ("الإيزي كيسالي", "31/12", "وتذكر التواريخ"), ("تصريح البانسيون", "31/5", "المتقاعد عندو حتى"),
     ("جواب الشكاية", "60 يوم", "وإلى رفضاتك البنكا"), ("الحكم البنكي", "12 MESI", "والحكم البنكي خاصك")]),
   dict(k="text", text="الكونطو فالبنكا ماشي امتياز · هو حق", at="والفكرة الكبيرة ديال هاد الفيديو", until="ونعاودو الناس ديالنا", y=520, size=64),
   MAPF(IT_4, "ونعاودو الناس ديالنا", "ربعة ديال الناس، ربعة ديال الحالات"),
   PPL("ربعة ديال الناس، ربعة ديال الحالات", "تذكير: هادا محتوى إخباري", ["worker", "hijab", "elder"], [(0, "بلا كرا", 0.6, "green"), (1, "الشكاية", 2.0, "gold"), (2, "PENSIONE", 3.4, "blue")]),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة · الأرقام ممكن تتبدل", at="تذكير: هادا محتوى إخباري", until="إلى عاونك هاد الدليل", y=600),
   dict(k="cta", at="إلى عاونك هاد الدليل", until="سيفي هاد الفيديو", text="ابوني فالقناة", sub="كل نهار فيديو جديد بالدارجة على حياتنا فإيطاليا"),
   PPL("سيفي هاد الفيديو", "ونتا، عندك الكونطو دي بازي", ["woman", "worker"], [(0, "سيفي الفيديو", 0.8, "gold"), (1, "صيفطو لشي واحد", 3.0, "green")]),
   dict(k="vs", at="ونتا، عندك الكونطو دي بازي", until="وشكرا على المتابعة", box=VSB,
        right=dict(title="CONTO DI BASE", value="إيه", sub="0 €", icon="wallet", color="green"),
        left=dict(title="كونطو عادي", value="لا", sub="كرا كل شهر", icon="credit-card", color="red"), gap=1.5),
   dict(k="map", at="وشكرا على المتابعة", until=None, box=BIGMAP, **MED_TO),
 ]),
]

THUMB = dict(
  title=[("كونطو فالبنكا بلا كرا؟", GOLD), "الكونطو دي بازي", "بالبيرميسو ولا الوصل"],
  num="0 €", numsub="الإيزي تحت 11.600 أورو",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
