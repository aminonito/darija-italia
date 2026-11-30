import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_J1 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-11-30-f.json"), encoding="utf-8"))
_J2 = json.load(open(os.path.join(ROOT, "tts/jobs/lungo2-2026-11-30-r.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo2-2026-11-30-final")
BRAND = "مغاربة إيطاليا"
GREY = (175, 175, 182); GOLD = (236, 196, 96); RED = (230, 90, 90); WHITE = (245, 245, 242); GREEN = (0, 190, 95)
T = {k: v.replace("گ", "ك") for k, v in {**_J1["blocks"], **_J2["blocks"]}.items()}
# F: nell'audio finale i due ultimi paragrafi sono scambiati (prima "والحالة العاشرة", poi "الحالة الحداش")
_f = T["F"].split("\n\n")
if _f[-2].startswith("الحالة الحداش"):
    _f[-2], _f[-1] = _f[-1], _f[-2]
T["F"] = "\n\n".join(_f)
# A: il TTS non ha pronunciato l'ultima frase "يلاه نبداو." (tolta da testo e schermo)
T["A"] = T["A"].rsplit("\n\nيلاه نبداو.", 1)[0]

S_HOME = "مغاربة إيطاليا · دليل عملي بالدارجة"
S_REQ = "D.Lgs. 286/1998 art. 29 (MioLegale, Normattiva) · InfoImmigrazione 27/7/2026 · Assolombarda · Edotto (D.L. 145/2024) · assegno sociale 2026 · calcoli nostri"
S_IT = "D.Lgs. 286/1998 art. 29 · InfoImmigrazione · Assolombarda · D.M. 5/7/1975 · Comune di Verona · calcoli nostri"
S_MA = "Ambasciata d'Italia a Rabat, checklist «Visto ricongiungimento con i genitori» Vers. 22/04/2026 · InfoImmigrazione · Assolombarda · HCCH"
S_PASSI = "D.Lgs. 286/1998 art. 29 c. 3 b-bis e c. 8 · Assolombarda · InfoImmigrazione · Arletti Partners · BusinessOnline · Poste · calcoli nostri"
S_CASI = "D.Lgs. 286/1998 art. 30 · Min. Lavoro 8/5/2018 · Assolombarda · INPS assegno sociale · Farnesina (visti)"
S_ERR = "D.Lgs. 286/1998 artt. 29-30 · InfoImmigrazione · Assolombarda · Ambasciata d'Italia a Rabat"
S_QA = "Fonti dei capitoli 02-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860); MID = (260, 220, 1660, 840)
ICB = (160, 330, 1760, 860); VSB = (260, 220, 1660, 820); BARB = (160, 330, 1760, 840); BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 170, 1360, 880)

MED_BO = dict(view="med", hl=["ITA", "MAR"], route=["Fes", "Bologna", "plane"], pins=["Fes", "Bologna"], labels=False)
MED_MI = dict(view="med", hl=["ITA", "MAR"], route=["Khouribga", "Milano", "plane"], pins=["Khouribga", "Milano"], labels=False)
MED_BS = dict(view="med", hl=["ITA", "MAR"], route=["Beni Mellal", "Brescia", "plane"], pins=["Beni Mellal", "Brescia"], labels=False)
MED_CA = dict(view="med", hl=["ITA", "MAR"], route=["Casablanca", "Milano", "plane"], pins=["Casablanca", "Milano"], labels=False)
MAROC_RA = dict(view="med", hl=["ITA", "MAR"], pins=["Rabat"], labels=False)
MAROC = dict(view="med", hl=["ITA", "MAR"], pins=["Fes"], labels=False)
N_BO = dict(view="north", pins=["Bologna"], labels=False)
N_MI = dict(view="north", pins=["Milano"], labels=False)
N_BS = dict(view="north", pins=["Brescia"], labels=False)
IT_RM = dict(view="italy", pins=["Roma"], labels=False)
IT_3 = dict(view="north", pins=["Bologna", "Milano", "Brescia"], labels=False)

DOC_ROWS = ["MODULO VISTO", "FOTO 3,5 x 4,5", "PASSAPORTO", "NULLA OSTA SUI", "CERTIFICATI DI NASCITA", "CERTIFICATO DI PARENTELA", "RICEVUTE DEI PAGAMENTI", "LIBRETTO DI FAMIGLIA"]
def DOC(focus, tag, at, until):
    return dict(k="doc", at=at, until=until, box=DOCB, title="VISTO RICONGIUNGIMENTO · GENITORI", rows=DOC_ROWS,
                focus=focus, tag=tag, done=list(range(focus)), warn=[], doc_at=0.4)

BLOCKS = [
 # ---------------------------------------------------------------- 01
 dict(audio="A.wav", text=T["A"], chapter="01 · شكون خاصو هاد الدليل", src=S_HOME, items=[
   dict(k="head", text="جيب الواليدين يعيشو معاك", at=0.2, until="بزاف ديال الناس كيقولو", sub="التجمع العائلي · الشروط · الوراق"),
   dict(k="people", at="بزاف ديال الناس كيقولو", until="الجواب: ممكن", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="نقدر نجيب الوالدة؟", at=0.8, bg="gold"), dict(who=1, text="بغيت نكون حداك", at=4.0, bg="green")]),
   dict(k="big", text="ممكن", sub="ولكن بشروط دقيقة", at="الجواب: ممكن", until="فهاد الدليل غادي نتبعو"),
   dict(k="text", text="تلاتة ديال الحالات", at="فهاد الدليل غادي نتبعو", until="الحالة الأولى، حميد", y=520, size=96, color=GOLD),
   dict(k="map", at="الحالة الأولى، حميد", until="الحالة التانية، سميرة", box=L_BOX, **MED_BO),
   dict(k="people", at="الحالة الأولى، حميد", until="الحالة التانية، سميرة", box=R_BOX, people=["man"],
        say=[dict(who=0, text="حميد · بولونيا · ولد وحيد", at=0.8, bg="gold")]),
   dict(k="map", at="الحالة التانية، سميرة", until="والحالة التالتة، كريم", box=L_BOX, **MED_MI),
   dict(k="people", at="الحالة التانية، سميرة", until="والحالة التالتة، كريم", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="سميرة · ميلانو · الكارطا", at=0.8, bg="gold")]),
   dict(k="map", at="والحالة التالتة، كريم", until="فهاد الدليل غادي نشوفو", box=L_BOX, **MED_BS),
   dict(k="people", at="والحالة التالتة، كريم", until="فهاد الدليل غادي نشوفو", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="كريم · بريشا · خوه فكازا", at=0.8, bg="red")]),
   dict(k="steps", at="الأول: شكون خاصو", until="السادس: حالات خاصة", box=MID, steps=[
     ["شكون خاصو", "01"], ["الشروط والدخل", "02"], ["وراق إيطاليا", "03"], ["وراق المغرب", "04"], ["الخطوات والثمن", "05"]], gap=2.6, check_after=999),
   dict(k="steps", at="السادس: حالات خاصة", until="وفالفصل التاني غادي نحسبو", box=MID, steps=[
     ["حالات خاصة", "06"], ["الأخطاء والرفض", "07"], ["سؤال وجواب", "08"], ["اللائحة النهائية", "09"]], gap=2.4, check_after=999),
   dict(k="vs", at="وفالفصل التاني غادي نحسبو", until="وعلاش هاد الموضوع مهم", box=VSB,
        right=dict(title="الدخل", value="بالأورو", sub="حميد وسميرة", icon="calculator", color="gold"),
        left=dict(title="الصحة", value="فوق 65", sub="شحال كتخلص", icon="stethoscope", color="blue"), gap=3.0),
   dict(k="icons", at="وعلاش هاد الموضوع مهم", until="هاد الدليل غير على التجمع", box=ICB, items=[
     ["luggage", "فيزا الزيارة", "blue"], ["briefcase", "فيزا الخدمة", "gold"], ["users", "التجمع العائلي", "green"]], gap=3.0),
   dict(k="big", text="الواليدين", sub="غير التجمع العائلي ديال الواليدين", at="هاد الدليل غير على التجمع", until="وقبل ما نبداو"),
   dict(k="warn", text="محتوى إخباري · ماشي استشارة قانونية", at="وقبل ما نبداو", until="الثانية: سيفي", y=600),
   dict(k="people", at="الثانية: سيفي", until=None, box=FULL, people=["woman"],
        say=[dict(who=0, text="سيفي الفيديو", at=0.8, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 02
 dict(audio="B.wav", text=T["B"], chapter="02 · الشروط والدخل", src=S_REQ, items=[
   dict(k="chapter", num="02", title="الشروط بالتفصيل", at=0.1, until="القانون اللي كينظم"),
   dict(k="big", text="المادة 29", sub="القانون الموحد ديال الهجرة", at="القانون اللي كينظم", until="الطريق الأول"),
   dict(k="vs", at="الطريق الأول", until="دابا نطبقو على الحالات", box=VSB,
        right=dict(title="الطريق 1", value="على حسابك", sub="بلا ولاد آخرين فالمغرب", icon="heart", color="gold"),
        left=dict(title="الطريق 2", value="فوق 65", sub="الخوت مراض بوراق", icon="stethoscope", color="blue"), gap=6.0),
   dict(k="people", at="دابا نطبقو على الحالات", until="وكريم؟", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="الطريق الأول", at=1.0, bg="green"), dict(who=1, text="الطريق التاني", at=5.0, bg="green")]),
   dict(k="people", at="وكريم؟", until="والتجمع العائلي ما كيمشيش", box=FULL, people=["worker"],
        say=[dict(who=0, text="خويا صحيح فكازا", at=1.0, bg="red")]),
   dict(k="text", text="التجمع العائلي ما كيمشيش", at="والتجمع العائلي ما كيمشيش", until="وشنو معنى عايشين", y=540, size=80, color=RED),
   dict(k="icons", at="وشنو معنى عايشين", until="الشرط التاني كيخص", box=ICB, items=[
     ["wallet", "بلا دخل كافي", "gold"], ["x", "بلا بانسيون", "red"], ["cash", "كتصيفط بانتظام", "green"]], gap=3.0),
   dict(k="icons", at="الشرط التاني كيخص", until="ومن قانون ألفين وربعة", box=ICB, items=[
     ["id", "الكارطا", "gold"], ["briefcase", "الخدمة · عام ولا كثر", "blue"], ["users", "العائلة", "green"]], gap=2.0),
   dict(k="big", text="2 سنين", sub="سكنى قانونية بلا انقطاع", at="ومن قانون ألفين وربعة", until="مثلا إلى عندك البيرميسو"),
   dict(k="calendar", at="مثلا إلى عندك البيرميسو", until="الشرط التالت هو الدخل", box=MID, day=1, month=3, sub="2027 · تقدر تطلب"),
   dict(k="stats", stats=[("7.101 €", "الأسينيو سوسيالي 2026 · فالعام", "سبعة آلاف ومية وواحد"), ("+ 50%", "على كل واحد غادي تجيبو", None)], at="الشرط التالت هو الدخل", until="حميد غادي يجيب"),
   dict(k="map", at="حميد غادي يجيب", until="سميرة غادي تجيب", box=L_BOX, **N_BO),
   dict(k="bars", at="حميد غادي يجيب", until="سميرة غادي تجيب", box=R_BOX, bars=[
     ["الحد · واحد", 10651.68, "10.651 €", "gold"], ["الدخل ديال حميد", 18850, "18.850 €", "green"]], gap=4.0),
   dict(k="map", at="سميرة غادي تجيب", until="وانتبه: هاد الأرقام", box=L_BOX, **N_MI),
   dict(k="vs", at="سميرة غادي تجيب", until="وانتبه: هاد الأرقام", box=R_BOX,
        right=dict(title="جوج", value="14.202 €", sub="فالعام", icon="users", color="gold"),
        left=dict(title="الراجل", value="كيتحسب", sub="ساكن معاها", person="man", color="green"), gap=4.0),
   dict(k="warn", text="أرقام 2026 · من يناير كيتبدلو", at="وانتبه: هاد الأرقام", until="الشرط الرابع", y=600),
   dict(k="icons", at="الشرط الرابع", until=None, box=ICB, items=[
     ["home", "الدار صالحة", "gold"], ["stethoscope", "الصحة · فوق 65", "blue"]], gap=4.0),
 ]),
 # ---------------------------------------------------------------- 03
 dict(audio="C.wav", text=T["C"], chapter="03 · الوراق ديال إيطاليا", src=S_IT, items=[
   dict(k="chapter", num="03", title="الوراق ديال إيطاليا", at=0.1, until="الطلب ديال التجمع العائلي"),
   dict(k="map", at="الطلب ديال التجمع العائلي", until="إذن الخطوة اللولة", box=BIGMAP, **IT_RM),
   dict(k="steps", at="إذن الخطوة اللولة", until="الورقة الأولى", box=MID, steps=[
     ["السبيد", "1"], ["البوابة ديال الداخلية", "2"], ["الشباك الموحد", "3"]], gap=1.5, check_after=999),
   dict(k="icons", at="الورقة الأولى", until="الورقة الرابعة", box=ICB, items=[
     ["e-passport", "الباسبور", "gold"], ["id", "البيرميسو", "blue"], ["file-certificate", "الكود فيسكال", "green"]], gap=3.0),
   dict(k="icons", at="الورقة الرابعة", until="الورقة الخامسة", box=ICB, items=[
     ["file-text", "الكونطرا", "gold"], ["receipt", "الفيشات", "blue"], ["receipt-tax", "السي أو · 730", "green"], ["users", "دخل العائلة", "gold"]], gap=3.0, cols=4),
   dict(k="people", at="الورقة الخامسة", until="والقاعدة كتقول", box=FULL, people=["clerk"],
        say=[dict(who=0, text="شهادة الدار من الكوموني", at=1.0, bg="gold")]),
   dict(k="bars", at="والقاعدة كتقول", until="نطبقو. حميد", box=BARB, bars=[
     ["لكل واحد · الربعة الأولين", 14, "14 م²", "gold"], ["لكل واحد زايد", 10, "10 م²", "blue"]], gap=2.5),
   dict(k="map", at="نطبقو. حميد", until="أما سميرة", box=L_BOX, **N_BO),
   dict(k="people", at="نطبقو. حميد", until="أما سميرة", box=R_BOX, people=["man", "elder"],
        say=[dict(who=0, text="28 م² على الأقل", at=1.5, bg="gold")]),
   dict(k="people", at="أما سميرة", until="إذن ربعة ضرب", box=FULL, people=["hijab", "man", "elder", "woman"],
        say=[dict(who=2, text="ستة فالدار", at=1.5, bg="gold")]),
   dict(k="stats", stats=[("4 × 14", "الربعة الأولين", None), ("76 م²", "على الأقل لستة", "ستة وسبعين متر")], at="إذن ربعة ضرب", until="والوراق والثمن ديال هاد"),
   dict(k="warn", text="الثمن والوراق كيتبدلو من كوموني لكوموني", at="والوراق والثمن ديال هاد", until="الورقة السادسة", y=600),
   dict(k="icons", at="الورقة السادسة", until="الورقة السابعة", box=ICB, items=[
     ["key", "كونطرا مسجل", "gold"], ["home", "ولا الدار ديالك", "green"]], gap=2.0),
   dict(k="big", text="16 €", sub="التنبر على الطلب", at="الورقة السابعة", until="وفالبوابة غادي تعمر"),
   dict(k="icons", at="وفالبوابة غادي تعمر", until="ومن بعد ما تصيفط الطلب", box=ICB, items=[
     ["user", "السمية كيف فالباسبور", "gold"], ["calendar", "تاريخ الازدياد", "blue"], ["building-bank", "القنصلية", "green"]], gap=2.5),
   dict(k="people", at="ومن بعد ما تصيفط الطلب", until="ونصيحة: الملف كامل", box=FULL, people=["man", "office"],
        say=[dict(who=0, text="فين وصل الملف؟", at=1.0, bg="gold"), dict(who=1, text="عطيني الرقم", at=4.0, bg="green")]),
   dict(k="icons", at="ونصيحة: الملف كامل", until="ونقطة مهمة", box=ICB, items=[
     ["clipboard-check", "دوسي واحد", "gold"], ["file-text", "نسخة من كل ورقة", "blue"], ["mail", "الإيميل والبيك", "green"]], gap=2.5),
   dict(k="map", at="ونقطة مهمة", until=None, box=BIGMAP, **MED_BO),
 ]),
 # ---------------------------------------------------------------- 04
 dict(audio="D.wav", text=T["D"], chapter="04 · الوراق ديال المغرب", src=S_MA, items=[
   dict(k="chapter", num="04", title="الوراق ديال المغرب", at=0.1, until="هنا كنتبعو اللائحة"),
   dict(k="map", at="هنا كنتبعو اللائحة", until="الورقة اللولة", box=BIGMAP, **MAROC_RA),
   DOC(0, "01 · MODULO", "الورقة اللولة", "التانية: تصويرة"),
   DOC(1, "02 · FOTO", "التانية: تصويرة", "التالتة: الباسبور"),
   DOC(2, "03 · PASSAPORTO", "التالتة: الباسبور", "الرابعة: نسخة"),
   dict(k="icons", at="الرابعة: نسخة", until="السابعة: عقود", box=ICB, items=[
     ["id", "البطاقة الوطنية", "gold"], ["certificate", "النولا أوستا", "green"], ["file-text", "البيرميسو ديالك", "blue"]], gap=2.5),
   DOC(4, "04 · NASCITA", "السابعة: عقود", "التامنة: شهادة"),
   DOC(5, "05 · PARENTELA", "التامنة: شهادة", "التاسعة: الوصولات"),
   DOC(6, "06 · RICEVUTE", "التاسعة: الوصولات", "إذن من اليوم"),
   dict(k="vs", at="إذن من اليوم", until="العاشرة: الدفتر", box=VSB,
        right=dict(title="البنكة ولا الوكالة", value="وصل", sub="باسمك وباسم الوالد", icon="building-bank", color="green"),
        left=dict(title="يد بيد", value="والو", sub="ما كتبان فحتى ورقة", icon="cash", color="red"), gap=3.0),
   DOC(7, "07 · LIBRETTO", "العاشرة: الدفتر", "وكل وثيقة خاصها"),
   dict(k="stats", stats=[("Apostille", "على كل وثيقة", None), ("2016", "المغرب فالاتفاقية", "من غشت ألفين وستطاش")], at="وكل وثيقة خاصها", until="ودابا نزيدو على الحالات"),
   dict(k="map", at="ودابا نزيدو على الحالات", until="سميرة: خاصها", box=L_BOX, **MAROC),
   dict(k="people", at="ودابا نزيدو على الحالات", until="سميرة: خاصها", box=R_BOX, people=["elder"],
        say=[dict(who=0, text="فاطنة · بلا دخل", at=1.0, bg="gold")]),
   dict(k="people", at="سميرة: خاصها", until="وحاجة أخرى فاللائحة", box=FULL, people=["hijab", "doctor"],
        say=[dict(who=0, text="الوراق ديال خويا", at=1.0, bg="gold"), dict(who=1, text="شهادة رسمية ومفصلة", at=4.0, bg="green")]),
   dict(k="icons", at="وحاجة أخرى فاللائحة", until="ومن بعد هاد الوراق كاملين", box=ICB, items=[
     ["file-text", "نسخة من كل ورقة", "gold"], ["clipboard-check", "نفس الترتيب", "green"]], gap=2.5),
   dict(k="people", at="ومن بعد هاد الوراق كاملين", until="وعلاش شهادة القرابة", box=FULL, people=["elder", "clerk"],
        say=[dict(who=1, text="الباسبور حتى القرار", at=2.5, bg="gold")]),
   dict(k="vs", at="وعلاش شهادة القرابة", until="ونصيحة أخيرة", box=VSB,
        right=dict(title="ولد وحيد", value="يبان", sub="فالوراق", icon="user", color="green"),
        left=dict(title="عندك خوت", value="كيبانو", sub="شرح الوضعية", icon="users", color="gold"), gap=4.0),
   dict(k="map", at="ونصيحة أخيرة", until=None, box=BIGMAP, **MED_MI),
 ]),
 # ---------------------------------------------------------------- 05
 dict(audio="E.wav", text=T["E"], chapter="05 · الخطوات والمدة والثمن", src=S_PASSI, items=[
   dict(k="chapter", num="05", title="الخطوات والمدة والثمن", at=0.1, until="الخطوة اللولة"),
   dict(k="icons", at="الخطوة اللولة", until="الخطوة التانية", box=ICB, items=[
     ["heart", "على حسابك", "gold"], ["users", "الخوت", "blue"], ["calendar", "عامين", "green"], ["report-money", "الدخل", "gold"]], gap=2.0, cols=4),
   dict(k="people", at="الخطوة التانية", until="الخطوة التالتة", box=FULL, people=["clerk"],
        say=[dict(who=0, text="شهادة الدار", at=0.8, bg="gold")]),
   dict(k="big", text="16 €", sub="التنبر على الطلب · بالسبيد", at="الخطوة التالتة", until="الخطوة الرابعة"),
   dict(k="big", text="150 يوم", sub="الجواب ديال النولا أوستا", at="الخطوة الرابعة", until="مثال سميرة: صيفطات"),
   dict(k="map", at="مثال سميرة: صيفطات", until="الخطوة الخامسة", box=L_BOX, **N_MI),
   dict(k="steps", at="مثال سميرة: صيفطات", until="الخطوة الخامسة", box=R_BOX, steps=[
     ["الطلب", "15/1/2027"], ["آخر أجل", "14/6/2027"]], gap=3.0, check_after=999),
   dict(k="map", at="الخطوة الخامسة", until="والنولا أوستا صالح", box=BIGMAP, **MED_CA),
   dict(k="stats", stats=[("6 شهور", "صلاحية النولا أوستا", "ستة ديال الشهور"), ("30 يوم", "الفيزا عادة", "تلاتين يوم")], at="والنولا أوستا صالح", until="الخطوة السادسة"),
   dict(k="calendar", at="الخطوة السادسة", until="وفالشباك الموحد، جيبو", box=MID, day=8, month="أيام", sub="من نهار الدخول · الشباك الموحد"),
   dict(k="icons", at="وفالشباك الموحد، جيبو", until="الخطوة السابعة", box=ICB, items=[
     ["e-passport", "الباسبور والفيزا", "gold"], ["mailbox", "الكيت ديال البوسطا", "blue"], ["fingerprint", "البصمات", "green"]], gap=3.0),
   dict(k="icons", at="الخطوة السابعة", until="ونكملو الحساب ديال سميرة", box=ICB, items=[
     ["home", "الريزيدينسا", "gold"], ["stethoscope", "التسجيل فالصحة", "green"]], gap=1.5),
   dict(k="steps", at="ونكملو الحساب ديال سميرة", until="ودابا الفلوس", box=MID, steps=[
     ["النولا أوستا", "14/6"], ["الفيزا", "14/7"], ["الدخول", "20/7"], ["الشباك الموحد", "28/7"]], gap=3.5, check_after=999),
   dict(k="rows", at="ودابا الفلوس", until="ودابا النقطة اللي بزاف", y=230, gap=120, size=44, rows=[
     ("التنبر على الطلب", "16 €", "التنبر ديال الطلب"),
     ("الكيت ديال البوسطا", "116-126 €", "الكيت ديال البيرميسو"),
     ("الأبوستي والترجمة", "كيتبدل", "ومن بعد كاين الثمن"),
   ]),
   dict(k="people", at="ودابا النقطة اللي بزاف", until="والتسجيل الاختياري", box=FULL, people=["elder", "woman"],
        say=[dict(who=0, text="عندي 68 عام", at=1.0, bg="gold"), dict(who=1, text="تأمين ولا تسجيل", at=5.0, bg="green")]),
   dict(k="big", text="2.000 €", sub="فالعام · الحد الأدنى · لكل واحد", at="والتسجيل الاختياري", until="نحسبو لسميرة"),
   dict(k="bars", at="نحسبو لسميرة", until="أما الوالدة ديال حميد", box=BARB, bars=[
     ["الوالد", 2000, "2.000 €", "gold"], ["الوالدة", 2000, "2.000 €", "gold"], ["المجموع", 4000, "4.000 €", "red"]], gap=1.5),
   dict(k="vs", at="أما الوالدة ديال حميد", until="إذن قبل ما تبدا", box=VSB,
        right=dict(title="فاطنة · 60 عام", value="0 €", sub="التسجيل عادي", person="elder", color="green"),
        left=dict(title="فوق 65", value="2.000 €", sub="لكل واحد", icon="stethoscope", color="gold"), gap=3.0),
   dict(k="warn", text="حسب الفلوس ديال العام الأول كاملة", at="إذن قبل ما تبدا", until=None, y=600),
 ]),
 # ---------------------------------------------------------------- 06
 dict(audio="F.wav", text=T["F"], chapter="06 · حالات خاصة", src=S_CASI, items=[
   dict(k="chapter", num="06", title="حالات خاصة", at=0.1, until="الحالة اللولة: كريم"),
   dict(k="map", at="الحالة اللولة: كريم", until="شنو بقى ليه", box=BIGMAP, **MED_BS),
   dict(k="stats", stats=[("90 يوم", "على الأكثر", "تسعين يوم"), ("180 يوم", "فكل مدة", "مية وتمانين يوم")], at="شنو بقى ليه", until="الحالة التانية"),
   dict(k="people", at="الحالة التانية", until="الحالة التالتة", box=FULL, people=["elder"],
        say=[dict(who=0, text="فاطنة · الحساب على واحد", at=1.0, bg="gold")]),
   dict(k="people", at="الحالة التالتة", until="وزيد، الدخل ديال الوالد", box=FULL, people=["elder", "man"],
        say=[dict(who=0, text="عندي بانسيون صغيرة", at=1.0, bg="gold"), dict(who=1, text="نسول الباترونا", at=6.0, bg="green")]),
   dict(k="icons", at="وزيد، الدخل ديال الوالد", until="الحالة الرابعة", box=ICB, items=[
     ["report-money", "الدخل", "gold"], ["home", "الكرا", "blue"], ["tractor", "الأرض", "green"]], gap=2.0),
   dict(k="map", at="الحالة الرابعة", until="الحالة الخامسة", box=BIGMAP, view="med", hl=["ITA", "MAR"], pins=["Casablanca", "Milano"], labels=False),
   dict(k="icons", at="الحالة الخامسة", until="والمدة ديالو بحال", box=ICB, items=[
     ["briefcase", "الخدمة مع معلم", "gold"], ["tool", "الخدمة الحرة", "blue"], ["school", "القراية والتكوين", "green"]], gap=2.5),
   dict(k="vs", at="والمدة ديالو بحال", until="الحالة السادسة", box=VSB,
        right=dict(title="البيرميسو ديالك", value="=", sub="نفس المدة", icon="id", color="gold"),
        left=dict(title="البيرميسو ديال الوالد", value="=", sub="كيتجدد معاه", person="elder", color="green"), gap=2.0),
   dict(k="people", at="الحالة السادسة", until="لا. الأسينيو سوسيالي", box=FULL, people=["hijab"],
        say=[dict(who=0, text="الإينبس غادي يعطيها؟", at=1.0, bg="gold")]),
   dict(k="stats", stats=[("67", "عام", "سبعة وستين عام"), ("10", "سنين ديال السكنى", "عشر سنين")], at="لا. الأسينيو سوسيالي", until="الحالة السابعة"),
   dict(k="map", at="الحالة السابعة", until="الحالة التامنة", box=BIGMAP, **MED_BO),
   dict(k="vs", at="الحالة التامنة", until="الحالة التاسعة", box=VSB,
        right=dict(title="الكارطا", value="ممكن", sub="", icon="id", color="green"),
        left=dict(title="الخدمة · عام ولا كثر", value="ممكن", sub="مع العامين", icon="briefcase", color="green"), gap=2.5),
   dict(k="people", at="الحالة التاسعة", until="والحالة العاشرة", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="عندي الجنسية الإيطالية", at=1.0, bg="gold"), dict(who=1, text="قواعد أخرى", at=4.0, bg="blue")]),
   dict(k="vs", at="والحالة العاشرة", until="الحالة الحداش", box=VSB,
        right=dict(title="التسجيل فالصحة", value="2.000 €", sub="فالعام", icon="stethoscope", color="gold"),
        left=dict(title="تأمين خاص", value="كل المخاطر", sub="قارن العروض", icon="file-certificate", color="blue"), gap=3.0),
   dict(k="people", at="الحالة الحداش", until=None, box=FULL, people=["elder", "woman"],
        say=[dict(who=0, text="67 عام · التأمين", at=1.0, bg="gold"), dict(who=1, text="62 عام · لا", at=3.5, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 07
 dict(audio="G.wav", text=T["G"], chapter="07 · الأخطاء والرفض", src=S_ERR, items=[
   dict(k="chapter", num="07", title="الأخطاء والرفض", at=0.1, until="الخطأ اللول"),
   dict(k="people", at="الخطأ اللول", until="الخطأ التاني", box=FULL, people=["worker"],
        say=[dict(who=0, text="خويا صحيح وطلبت", at=1.0, bg="red")]),
   dict(k="vs", at="الخطأ التاني", until="الخطأ التالت", box=VSB,
        right=dict(title="بالبنكة", value="وصل", sub="", icon="building-bank", color="green"),
        left=dict(title="مع شي مسافر", value="والو", sub="", icon="luggage", color="red"), gap=2.5),
   dict(k="steps", at="الخطأ التالت", until="الخطأ الخامس", box=MID, bad=True, steps=[
     ["غير هاد الشهر", "الخطأ 3"], ["نسيتي العامين", "الخطأ 4"]], gap=4.0, check_after=999),
   dict(k="steps", at="الخطأ الخامس", until="الخطأ السابع", box=MID, bad=True, steps=[
     ["كونطرا ماشي مسجل", "الخطأ 5"], ["بلا تأمين فوق 65", "الخطأ 6"]], gap=5.0, check_after=999),
   dict(k="icons", at="الخطأ السابع", until="الخطأ التامن", box=ICB, items=[
     ["e-passport", "السمية فالباسبور", "gold"], ["certificate", "عقد الازدياد", "blue"], ["file-text", "الدفتر العائلي", "green"]], gap=3.0),
   dict(k="calendar", at="الخطأ التامن", until="الخطأ التاسع", box=MID, day=6, month="شهور", sub="صلاحية النولا أوستا"),
   dict(k="big", text="8 أيام", sub="من نهار الدخول", at="الخطأ التاسع", until="والخطأ العاشر"),
   dict(k="people", at="والخطأ العاشر", until="وخطأ آخر كيتعاود", box=FULL, people=["office", "man"],
        say=[dict(who=0, text="نسرع ليك الملف", at=1.0, bg="red"), dict(who=1, text="لا، شكرا", at=4.5, bg="green")]),
   dict(k="warn", text="معلومات ماشي صحيحة = رفض", at="وخطأ آخر كيتعاود", until="ودابا، إلى ما مشاش", y=600),
   dict(k="text", text="إلى جاك الرفض؟", at="ودابا، إلى ما مشاش", until="أولا: إلى طلبو منك", y=540, size=100, color=GOLD),
   dict(k="people", at="أولا: إلى طلبو منك", until="ثانيا: إلى ما جاكش", box=FULL, people=["clerk", "man"],
        say=[dict(who=0, text="خاصنا ورقة زايدة", at=1.0, bg="gold"), dict(who=1, text="غادي نصيفطها دابا", at=4.0, bg="green")]),
   dict(k="big", text="150 يوم", sub="ما جاكش الجواب؟ سول", at="ثانيا: إلى ما جاكش", until="ثالثا: إلى جاك الرفض"),
   dict(k="icons", at="ثالثا: إلى جاك الرفض", until="رابعا: إلى كنتي", box=ICB, items=[
     ["report-money", "الدخل", "gold"], ["home", "الدار", "blue"], ["users", "الخوت", "green"]], gap=2.0),
   dict(k="map", at="رابعا: إلى كنتي", until="وخامسا: إلى السفارة", box=L_BOX, **IT_RM),
   dict(k="people", at="رابعا: إلى كنتي", until="وخامسا: إلى السفارة", box=R_BOX, people=["office"],
        say=[dict(who=0, text="المحكمة · محامي", at=1.0, bg="gold")]),
   dict(k="map", at="وخامسا: إلى السفارة", until="وتذكر: الجمعيات", box=BIGMAP, **MAROC_RA),
   dict(k="people", at="وتذكر: الجمعيات", until=None, box=FULL, people=["woman", "clerk"],
        say=[dict(who=1, text="الباترونا كيعاونو", at=1.0, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 08
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.1, until="السؤال اللول، من يوسف"),
   dict(k="people", at="السؤال اللول، من يوسف", until="الجواب: القانون كيطلب", box=FULL, people=["man"],
        say=[dict(who=0, text="خويا خلصتو صغيرة", at=2.0, bg="gold")]),
   dict(k="big", text="لا", sub="الخلصة الصغيرة بوحدها ما كتكفيش", at="الجواب: القانون كيطلب", until="السؤال التاني، من نعيمة"),
   dict(k="people", at="السؤال التاني، من نعيمة", until="الجواب: لا. البيرميسو", box=FULL, people=["hijab"],
        say=[dict(who=0, text="خاصني الكارطا؟", at=2.0, bg="gold")]),
   dict(k="big", text="لا", sub="الخدمة · عام ولا كثر كيكفي", at="الجواب: لا. البيرميسو", until="السؤال التالت، من عبد الرحيم"),
   dict(k="people", at="السؤال التالت، من عبد الرحيم", until="الجواب: الدخل ديال العائلة", box=FULL, people=["worker", "woman"],
        say=[dict(who=0, text="بوحدي ما كيوصلش", at=1.5, bg="gold")]),
   dict(k="vs", at="الجواب: الدخل ديال العائلة", until="السؤال الرابع، من خديجة", box=VSB,
        right=dict(title="انت", value="+", sub="", person="worker", color="gold"),
        left=dict(title="المرا", value="+", sub="ساكنة معاك", person="woman", color="green"), gap=1.5),
   dict(k="people", at="السؤال الرابع، من خديجة", until="الجواب: هاد الشرط", box=FULL, people=["girl", "elder"],
        say=[dict(who=0, text="الوالدة · 59 عام", at=1.5, bg="gold")]),
   dict(k="big", text="فوق 65", sub="غير هوما اللي خاصهم التأمين", at="الجواب: هاد الشرط", until="السؤال الخامس، من مصطفى"),
   dict(k="people", at="السؤال الخامس، من مصطفى", until="الجواب: إيه. البيرميسو ديال", box=FULL, people=["man"],
        say=[dict(who=0, text="الوالد يقدر يخدم؟", at=1.5, bg="gold")]),
   dict(k="big", text="إيه", sub="معلم ولا خدمة حرة", at="الجواب: إيه. البيرميسو ديال", until="السؤال السادس، من سعاد"),
   dict(k="people", at="السؤال السادس، من سعاد", until="الجواب: الأحسن الوصل", box=FULL, people=["woman"],
        say=[dict(who=0, text="كنصيفط لختي", at=1.5, bg="gold")]),
   dict(k="map", at="الجواب: الأحسن الوصل", until="السؤال السابع، من إدريس", box=BIGMAP, **MED_BO),
   dict(k="people", at="السؤال السابع، من إدريس", until="الجواب: الجواب ديال", box=FULL, people=["elder"],
        say=[dict(who=0, text="شحال كياخد؟", at=1.5, bg="gold")]),
   dict(k="steps", at="الجواب: الجواب ديال", until="السؤال التامن، من لطيفة", box=MID, steps=[
     ["النولا أوستا", "150"], ["الفيزا", "30"], ["الشباك", "8"]], gap=2.5, check_after=999),
   dict(k="people", at="السؤال التامن، من لطيفة", until="الجواب: لا. الفيزا", box=FULL, people=["hijab", "elder"],
        say=[dict(who=0, text="جات بالزيارة", at=1.5, bg="gold")]),
   dict(k="vs", at="الجواب: لا. الفيزا", until="السؤال التاسع، من حسن", box=VSB,
        right=dict(title="فيزا الزيارة", value="لا", sub="ما كتتبدلش", icon="luggage", color="red"),
        left=dict(title="فيزا العائلة", value="إيه", sub="من المغرب", icon="users", color="green"), gap=2.0),
   dict(k="people", at="السؤال التاسع، من حسن", until="الجواب: غير إلى كمل", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="الأسينيو سوسيالي؟", at=1.5, bg="gold")]),
   dict(k="stats", stats=[("67", "عام", "سبعة وستين عام"), ("10", "سنين بلا انقطاع", "عشر سنين")], at="الجواب: غير إلى كمل", until="السؤال العاشر، من ليلى"),
   dict(k="people", at="السؤال العاشر، من ليلى", until="الجواب: ربعة ديال الناس", box=FULL, people=["girl"],
        say=[dict(who=0, text="50 م² · تلاتة", at=1.5, bg="gold")]),
   dict(k="bars", at="الجواب: ربعة ديال الناس", until="السؤال الحداش، من رضوان", box=BARB, bars=[
     ["الدار ديال ليلى", 50, "50 م²", "red"], ["الحد لربعة", 56, "56 م²", "gold"]], gap=2.0),
   dict(k="people", at="السؤال الحداش، من رضوان", until="الجواب: إيه، بالبيرميسو", box=FULL, people=["worker"],
        say=[dict(who=0, text="الصيف فالمغرب؟", at=1.5, bg="gold")]),
   dict(k="map", at="الجواب: إيه، بالبيرميسو", until="السؤال الطناش، من زكرياء", box=BIGMAP, **MED_CA),
   dict(k="people", at="السؤال الطناش، من زكرياء", until="الجواب: القانون كيقول", box=FULL, people=["student"],
        say=[dict(who=0, text="نخلص قبل الطلب؟", at=1.5, bg="gold")]),
   dict(k="people", at="الجواب: القانون كيقول", until="وإلى عندك سؤال آخر", box=FULL, people=["clerk"],
        say=[dict(who=0, text="سول الشباك قبل", at=2.0, bg="green")]),
   dict(k="people", at="وإلى عندك سؤال آخر", until=None, box=FULL, people=["woman", "man"],
        say=[dict(who=0, text="كتب فالكومونتير", at=0.8, bg="green")]),
 ]),
 # ---------------------------------------------------------------- 09
 dict(audio="I.wav", text=T["I"], chapter="09 · اللائحة النهائية", src=S_HOME, items=[
   dict(k="chapter", num="09", title="اللائحة النهائية", at=0.1, until="قبل ما تبدا الطلب"),
   dict(k="people", at="قبل ما تبدا الطلب", until="واحد: الواليدين", box=FULL, people=["man", "hijab"],
        say=[dict(who=0, text="اللائحة ديالي", at=1.0, bg="gold")]),
   dict(k="rows", at="واحد: الواليدين", until="ستة: الوراق المغربية", y=210, gap=110, size=42, rows=[
     ("على حسابك · ولا الخوت مراض", "1", "واحد: الواليدين"),
     ("بيرميسو عام ولا كثر · عامين", "2", "جوج: عندك بيرميسو"),
     ("الدخل فوق الحد", "3", "تلاتة: الدخل"),
     ("شهادة الدار + كونطرا مسجل", "4", "ربعة: الشهادة"),
     ("السبيد + التنبر", "5", "خمسة: السبيد"),
   ]),
   dict(k="rows", at="ستة: الوراق المغربية", until="ونعاودو الحالات ديالنا", y=210, gap=110, size=42, rows=[
     ("وراق المغرب + الأبوستي", "6", "ستة: الوراق المغربية"),
     ("الوصولات · أكثر من عام", "7", "سبعة: الوصولات"),
     ("الصحة فوق 65", "8", "تمنية: الصحة"),
     ("الفيزا والشباك الموحد", "9", "تسعة: من بعد"),
     ("الكيت · الريزيدينسا · الصحة", "10", "وعشرة: الكيت"),
   ]),
   dict(k="map", at="ونعاودو الحالات ديالنا", until="سميرة فـميلانو", box=L_BOX, **MED_BO),
   dict(k="people", at="ونعاودو الحالات ديالنا", until="سميرة فـميلانو", box=R_BOX, people=["man"],
        say=[dict(who=0, text="حميد · يقدر يطلب", at=1.5, bg="green")]),
   dict(k="map", at="سميرة فـميلانو", until="وكريم فـبريشا", box=L_BOX, **MED_MI),
   dict(k="people", at="سميرة فـميلانو", until="وكريم فـبريشا", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="76 م² · 4.000 أورو", at=1.5, bg="gold")]),
   dict(k="map", at="وكريم فـبريشا", until="ونعاودو المدة", box=L_BOX, **MED_BS),
   dict(k="people", at="وكريم فـبريشا", until="ونعاودو المدة", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="فيزا الزيارة", at=1.5, bg="blue")]),
   dict(k="steps", at="ونعاودو المدة", until="والقاعدة وحدة", box=MID, steps=[
     ["الجواب", "150"], ["الصلاحية · شهور", "6"], ["الفيزا", "30"], ["الشباك", "8"]], gap=2.5, check_after=999),
   dict(k="big", text="من قبل بعامين", sub="الوصولات · الدخل · الدار", at="والقاعدة وحدة", until="وتلاتة ديال النصائح"),
   dict(k="icons", at="وتلاتة ديال النصائح", until="وتذكر بلي الأرقام", box=ICB, items=[
     ["building-bank", "صيفط بالبنكة", "gold"], ["file-text", "جمع الوراق بكري", "blue"], ["phone", "سول قبل", "green"]], gap=3.0),
   dict(k="warn", text="الأرقام كتبدل كل عام · شوف رقم 2027", at="وتذكر بلي الأرقام", until="ونتا، واش عندك", y=600),
   dict(k="people", at="ونتا، واش عندك", until="سيفي هاد الفيديو", box=FULL, people=["man", "woman"],
        say=[dict(who=0, text="إيه", at=1.0, bg="green"), dict(who=1, text="باقي", at=2.5, bg="gold")]),
   dict(k="people", at="سيفي هاد الفيديو", until="وابوني فالقناة", box=FULL, people=["girl", "hijab"],
        say=[dict(who=0, text="صيفطو لصاحبك", at=1.0, bg="gold")]),
   dict(k="cta", at="وابوني فالقناة", text="ابوني فالقناة", sub="كل نهار دليل مفيد للمغاربة فإيطاليا"),
 ]),
]

THUMB = dict(
  title=[("جيب الواليدين من المغرب", (236, 196, 96)), "التجمع العائلي: الشروط والدخل", "والصحة فوق 65 عام"],
  num="2.000 €", numsub="فالعام لكل واحد فوق 65",
  bottom="مغاربة إيطاليا · دليل عملي بالدارجة",
)
