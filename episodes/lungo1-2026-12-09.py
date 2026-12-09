import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = json.load(open(os.path.join(ROOT, "tts/jobs/lungo1-2026-12-09.json"), encoding="utf-8"))
AUDIO_DIR = os.path.join(ROOT, "tts/audio/lungo1-2026-12-09-final")
BRAND = "مغاربة إيطاليا"
T = {k: v.replace("گ", "ك") for k, v in JOB["blocks"].items()}
EP_EDITS = os.path.join(ROOT, "tts/edits/lungo1-2026-12-09-edits.json")
EDITS = json.load(open(EP_EDITS, encoding="utf-8")) if os.path.exists(EP_EDITS) else {}
for k, pairs in EDITS.items():
    for a, b in pairs:
        T[k] = T[k].replace(a, b)

S_HOME = "مغاربة إيطاليا · خبار مفيدة بالدارجة"
S_SPID = "Poste Italiane (PosteID costi) · Sky TG24 3/1/2026 · QuiFinanza 12/1/2026 · Altroconsumo 8/1/2026"
S_CIE = "INPS (CIE) · Altroconsumo 19/1/2026 · SmartWorld · Comune di Como · LentePubblica · INPS msg 3649/2026 · lentepubblica 1/12"
S_MAN = "Sky TG24 9/12/2026 · Sky TG24 3/12 · QuotidianoContribuenti 5/12 · D.M. MEF-Lavoro (GU 24/11) · LentePubblica"
S_AGE = "LentePubblica 1/12/2026 · INPS · QuiFinanza 24/11 · InformazioneFiscale 26/11 · Comune di Verona · AGI 20/10"
S_SEND = "INPS msg 3801/2026 via Edotto 20/11 e Money.it 20/11 · L'Adige/ANSA 2/12 · Teleborsa · Soldionline 3-5/12"
S_CASE = "Esempio di fantasia · Poste Italiane · Altroconsumo · SmartWorld · calcoli nostri"
S_MAR = "maroc.ma (MAP) 7/12 · La Vie Éco 7/12 · Challenge 7/12 · Bladi 5/12 · Hespress 7/12 · Le Matin · Le360"
S_QA = "Fonti dei capitoli 01-07"
L_BOX = (160, 250, 950, 780); R_BOX = (1000, 170, 1760, 850); FULL = (160, 300, 1760, 860)
WIDE = (260, 220, 1660, 830); ICO = (160, 330, 1760, 860); BAR = (160, 300, 1760, 840)
MED = dict(view="med", hl=["ITA", "MAR"], labels=False)
BIGMAP = (160, 200, 1760, 880)
DOCB = (560, 190, 1360, 880)
HUBB = (260, 200, 1660, 860)
CR = ["PIN · prima metà", "PIN · seconda metà", "PUK", "PIN completo"]

BLOCKS = [
 dict(audio="A.wav", text=T["A"], chapter="01 · السبيد ديال البوسطا بالفلوس", src=S_HOME, items=[
   dict(k="head", text="نشرة السيمانة", at=0.2, until="إلى ما زال ما مشترك", sub="الأربعاء 9 دجنبر 2026"),
   dict(k="people", at=0.6, until="إلى ما زال ما مشترك", box=FULL, people=["man", "hijab", "elder"],
        say=[dict(who=0, text="السبيد ولا بالفلوس؟", at=0.8), dict(who=2, text="وأنا؟", at=5.0)]),
   dict(k="cta", at="إلى ما زال ما مشترك", until="شنو كاين فهاد النشرة؟", text="اشترك فالقناة", sub="وفعل الجرس"),
   dict(k="cards", at="شنو كاين فهاد النشرة؟", until="ومن بعد، مثال عملي", box=WIDE, cols=3, cards=[
     ["key", "السبيد", "6 €"], ["id", "الكارطا", "CIE"], ["building-bank", "الميزانية", "manovra"],
     ["calendar", "الأجندة", "dicembre"], ["mail", "الرسائل", "SEND"]], gap=2.6),
   dict(k="map", view="north", pins=["Padova"], labels=True, at="ومن بعد، مثال عملي", until="ومن المغرب، برنامج", box=BIGMAP),
   dict(k="map", **MED, route=["Milano", "Rabat"], at="ومن المغرب، برنامج", until="قبل ما نبداو، جوج", box=BIGMAP),
   dict(k="hub", at="قبل ما نبداو، جوج", until="الخبر الأول: السبيد", box=HUBB, center=["file-certificate", "جوج مصادر"],
        items=[["alert-triangle", "ماشي استشارة", "gold"], ["users", "الباترونا", "blue"], ["building-bank", "الكاف", "green"], ["scale", "القانون", "red"]], gap=0.8),
   dict(k="chapter", num="01", title="السبيد ديال البوسطا", at="الخبر الأول: السبيد", until="علاش بدينا بهاد الخبر؟"),
   dict(k="hub", at="علاش بدينا بهاد الخبر؟", until="يعني إلى وقف ليك", box=HUBB, center=["key", "السبيد"],
        items=[["building-bank", "الإينبس", "blue"], ["users", "الأسينيو", "green"], ["file-text", "الإيزي", "gold"], ["e-passport", "الجنسية", "red"]], gap=1.4),
   dict(k="people", at="يعني إلى وقف ليك", until="شنو تبدل؟", box=FULL, people=["worker", "clerk"],
        say=[dict(who=0, text="السبيد واقف!", at=0.6, bg="red"), dict(who=1, text="والآجال كتدوز", at=4.0, bg="gold")]),
   dict(k="big", text="6 €", sub="فالعام · PosteID · IVA inclusa", at="شنو تبدل؟", until="ولكن ردو البال، ماشي"),
   dict(k="text", text="dal 1/1/2026 · SPID PosteID", at="من بداية هاد العام", until="ولكن ردو البال، ماشي", y=880, size=40),
   dict(k="steps", at="ولكن ردو البال، ماشي", until="كيفاش تخلص؟", box=WIDE, steps=[
     ["العام الأول", "0 €"], ["إيميل قبل", "@"], ["كل عام", "6 €"]], gap=3.0, check_after=99),
   dict(k="vs", at="كيفاش تخلص؟", until="وشكون معفي وما", box=WIDE,
        right=dict(title="أونلاين", value="الكارطا", sub="carta di pagamento", icon="credit-card", color="blue"),
        left=dict(title="البوسطا", value="الكود فيسكال", sub="ufficio postale", icon="mailbox", color="gold"), gap=2.5),
   dict(k="cards", at="وشكون معفي وما", until="وإلى ما خلصتيش؟", box=WIDE, cols=2, cards=[
     ["user", "تحت 18 عام", "minorenni"], ["users", "فوق 75 عام", "over 75"],
     ["world", "ساكن برا إيطاليا", "residenti estero"], ["briefcase", "سبيد الخدمة", "uso professionale"]], gap=1.6),
   dict(k="vs", at="وإلى ما خلصتيش؟", until="وملاحظة: كاينين", box=WIDE,
        right=dict(title="الدخول", value="كيتوقف", sub="accesso sospeso", icon="x", color="red"),
        left=dict(title="الحساب", value="كيبقى", sub="identità attiva", icon="check", color="green"), gap=2.5),
   dict(k="people", at="وملاحظة: كاينين", box=FULL, people=["student", "clerk"],
        say=[dict(who=0, text="السبيد ديالي ماشي من البوسطا", at=0.5), dict(who=1, text="شوف الشروط ديالها", at=4.0, bg="gold")]),
 ]),
 dict(audio="B.wav", text=T["B"], chapter="02 · الكارطا الإلكترونية وآخر أجل اليوم", src=S_CIE, items=[
   dict(k="chapter", num="02", title="الكارطا الإلكترونية", at=0.2, until="هاد الكارطا ماشي غير"),
   dict(k="vs", at="هاد الكارطا ماشي غير", until="وزيد عليها", box=WIDE,
        right=dict(title="السبيد", value="6 €", sub="فالعام", icon="key", color="gold"),
        left=dict(title="الكارطا", value="0 €", sub="للدخول", icon="id", color="green"), gap=2.5),
   dict(k="people", at="وزيد عليها", until="واش الأجانب يقدرو", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="من التيليفون؟", at=0.5), dict(who=1, text="التطبيق ديال الإينبس", at=3.5, bg="green")]),
   dict(k="map", view="north", pins=["Padova"], labels=True, at="واش الأجانب يقدرو", until="وشنو خاصك؟", box=L_BOX),
   dict(k="people", at="واش الأجانب يقدرو", until="وشنو خاصك؟", box=R_BOX, people=["hijab"],
        say=[dict(who=0, text="أنا مغربية، نقدر؟", at=0.5)]),
   dict(k="icons", at="وشنو خاصك؟", until="والثمن تقريبا", box=ICO, cols=4, items=[
     ["e-passport", "الباسبور", "blue"], ["id", "البيرميسو", "green"], ["file-text", "الكود فيسكال", "gold"], ["camera", "تصويرة", "red"]], gap=1.2),
   dict(k="big", text="22 €", sub="تقريبا · كيتبدل حسب الكوموني", at="والثمن تقريبا", until="ودابا الحاجة المهمة"),
   dict(k="doc", at="ودابا الحاجة المهمة", until="وكيفاش تخدم بيها؟", box=DOCB, title="CIE · PIN / PUK",
        rows=CR, focus=0, tag="1/2 · COMUNE", done=[], warn=[], doc_at=0.3),
   dict(k="steps", at="وكيفاش تخدم بيها؟", until="وإلى بلوكيتي البين؟", box=WIDE, steps=[
     ["CieID", "1"], ["NFC", "2"], ["PIN", "3"], ["كلمة السر", "4"]], gap=3.0, check_after=99),
   dict(k="people", at="وإلى بلوكيتي البين؟", until="دابا نمشيو لآخر أجل", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="البين تبلوكا", at=0.5), dict(who=1, text="البوك", at=2.5, bg="green")]),
   dict(k="calendar", at="دابا نمشيو لآخر أجل", until="شكون معني؟", box=WIDE, day=9, month=12, sub="آخر أجل · rinuncia"),
   dict(k="cards", at="شكون معني؟", until="بنسبة كتبان فالشاشة", box=WIDE, cols=3, cards=[
     ["briefcase", "النازبي", "NASpI"], ["tractor", "الشوماج الفلاحي", "DS agricola"], ["building-factory", "الكاسا", "CIG"]], gap=1.4),
   dict(k="bars", at="بنسبة كتبان فالشاشة", until="علاش شي واحد يقول لا؟", box=BAR, bars=[
     ["تحت 8.500", 7.1, "7,1%", "green"], ["8.500 - 15.000", 5.3, "5,3%", "gold"], ["15.000 - 20.000", 4.8, "4,8%", "blue"]]),
   dict(k="vs", at="علاش شي واحد يقول لا؟", until="وإلى ما درتي والو؟", box=WIDE,
        right=dict(title="تحت 20.000", value="خليه", sub="", icon="check", color="green"),
        left=dict(title="فوق 20.000", value="ممكن ترفض", sub="INPS · rinuncia", icon="alert-triangle", color="red"), gap=2.5),
   dict(k="people", at="وإلى ما درتي والو؟", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="ما درت والو؟", at=0.5), dict(who=1, text="الإينبس كيخلص عادي", at=3.0, bg="green")]),
   dict(k="text", text="INPS msg 3649/2026 · somma non imponibile", at="وإلى ما درتي والو؟", y=880, size=40),
 ]),
 dict(audio="C.wav", text=T["C"], chapter="03 · الميزانية 2027 فالبرلمان", src=S_MAN, items=[
   dict(k="chapter", num="03", title="الميزانية فالبرلمان", at=0.2, until="اليوم بالعشية"),
   dict(k="map", view="italy", pins=["Roma"], labels=False, at="اليوم بالعشية", until="شنو وقع حتى لدابا؟", box=L_BOX),
   dict(k="warn", text="باقي مقترحات · ما تصادقش", at="وباش نكونو واضحين", until="شنو وقع حتى لدابا؟"),
   dict(k="bars", at="شنو وقع حتى لدابا؟", until="والحكومة دخلات", box=BAR, bars=[
     ["ترفضو", 26, "26", "red"], ["على الجنب", 12, "12", "gold"], ["تسحبو", 7, "7", "blue"]]),
   dict(k="hub", at="والحكومة دخلات", until="شنو اللي كيهمنا", box=HUBB, center=["building-bank", "20 تعديل"],
        items=[["file-text", "53 تعديل صغير", "gold"], ["users", "الأحزاب", "blue"], ["scale", "التصويت", "green"], ["calendar", "اليوم 9/12", "red"]], gap=1.2),
   dict(k="big", text="63 + 5", sub="عام وشهور · APE sociale", at="شنو اللي كيهمنا", until="الحكومة اقترحات"),
   dict(k="big", text="1996", sub="contributivi puri · emendamento", at="الحكومة اقترحات", until="وباش تفهم شكون"),
   dict(k="cards", at="وباش تفهم شكون", until="والمبلغ يوصل", box=WIDE, cols=2, cards=[
     ["briefcase", "بلا خدمة", "NASpI finita"], ["heart", "كيعتني بالعائلة", "caregiver"],
     ["building-hospital", "إعاقة", "invalidità"], ["tool", "خدمة صعيبة", "gravosi"]], gap=1.4),
   dict(k="big", text="1.500 €", sub="الماكسيموم فالشهر · lordi", at="والمبلغ يوصل", until="وكاين حزب من المعارضة"),
   dict(k="people", at="وكاين حزب من المعارضة", until="ثانيا، كاين تعديل", box=FULL, people=["elder", "office"],
        say=[dict(who=0, text="دائمة من 2028؟", at=0.5), dict(who=1, text="غير مقترح", at=3.5, bg="gold")]),
   dict(k="cards", at="ثانيا، كاين تعديل", until="إذن، شنو اللي أكيد؟", box=WIDE, cols=2, cards=[
     ["home", "الكوندونو", "condono edilizio"], ["building-store", "الكريدي", "garanzie PMI"]], gap=2.5),
   dict(k="big", text="3,2%", sub="البانسيونات من يناير · GU 24/11", at="إذن، شنو اللي أكيد؟", until="مثال: اللي عندو بانسيون"),
   dict(k="vs", at="مثال: اللي عندو بانسيون", until="والتواريخ؟", box=WIDE,
        right=dict(title="دابا", value="1.000 €", sub="lordi", icon="wallet", color="gold"),
        left=dict(title="يناير", value="1.032 €", sub="تقريبا", icon="trending-up", color="green"), gap=2.5),
   dict(k="steps", at="والتواريخ؟", until="فهاد الحالة المؤقتة", box=WIDE, steps=[
     ["اللجنة", "9/12"], ["القاعة", "18/12"], ["مجلس الشيوخ", "Senato"], ["آخر أجل", "31/12"]], gap=2.2, check_after=99),
   dict(k="people", at="فهاد الحالة المؤقتة", until="نصيحة ديالنا", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="البانسيون كيتوقف؟", at=0.5), dict(who=1, text="لا", at=3.0, bg="green")]),
   dict(k="vs", at="نصيحة ديالنا", until="ومن بعد ما تتصادق", box=WIDE,
        right=dict(title="مقترح", value="تسنى", sub="proposta", icon="clock", color="gold"),
        left=dict(title="قانون", value="خدم بيه", sub="legge", icon="check", color="green"), gap=2.5),
   dict(k="cta", at="ومن بعد ما تتصادق", text="تابع النشرات", sub="فيديو خاص على الميزانية"),
 ]),
 dict(audio="D.wav", text=T["D"], chapter="04 · الأجندة ديال الفلوس فدجنبر", src=S_AGE, items=[
   dict(k="chapter", num="04", title="الأجندة ديال دجنبر", at=0.2, until="خمسطاش دجنبر: الأدي"),
   dict(k="calendar", at="خمسطاش دجنبر: الأدي", until="ستاش دجنبر: جوج", box=WIDE, day=15, month=12, sub="الأدي · الإيزي تحت 10.140"),
   dict(k="calendar", at="ستاش دجنبر: جوج", until="الحاجة الأولى، الكارطا", box=WIDE, day=16, month=12, sub="الكارطا · الإيمو"),
   dict(k="big", text="500 €", sub="Carta Dedicata a te · ISEE 15.000", at="الحاجة الأولى، الكارطا", until="وهاد الكارطا ما فيهاش"),
   dict(k="steps", at="وهاد الكارطا ما فيهاش", until="والحاجة الثانية، الإيمو", box=WIDE, steps=[
     ["الكوموني", "lista"], ["البوسطا", "carta"], ["الماكلة", "16/12"]], gap=2.0, check_after=99),
   dict(k="map", view="north", pins=["Verona"], labels=True, at="والحاجة الثانية، الإيمو", until="مثال ديالنا: إلى كانت", box=L_BOX),
   dict(k="vs", at="والحاجة الثانية، الإيمو", until="مثال ديالنا: إلى كانت", box=R_BOX,
        right=dict(title="دار الريزيدينسا", value="0 €", sub="غالبا", icon="home", color="green"),
        left=dict(title="الدار الثانية", value="IMU", sub="saldo", icon="home-dollar", color="red"), gap=2.0),
   dict(k="bars", at="مثال ديالنا: إلى كانت", until="ستاش وسبعطاش دجنبر", box=BAR, bars=[
     ["العام كامل", 722.4, "722 €", "gold"], ["يونيو", 361, "361 €", "green"], ["دجنبر", 361, "361 €", "red"]]),
   dict(k="calendar", at="ستاش وسبعطاش دجنبر", until="تلاتة وعشرين دجنبر", box=WIDE, day=16, month=12, sub="الأسينيو · وغدا 17"),
   dict(k="calendar", at="تلاتة وعشرين دجنبر", until="وآخر نهار فالعام", box=WIDE, day=23, month=12, sub="الأدي · ricarica"),
   dict(k="big", text="720 €", sub="bonus mamme · 60 € × 12", at="وآخر نهار فالعام", until="بجوج ولاد، الصغير"),
   dict(k="cards", at="بجوج ولاد، الصغير", until="والثانية: الإيزي", box=WIDE, cols=3, cards=[
     ["users", "جوج ولاد", "< 10"], ["users", "تلاتة ولا أكثر", "< 18"], ["wallet", "الدخل", "40.000 €"]], gap=1.6),
   dict(k="people", at="والثانية: الإيزي", until="ودابا سؤال كيتعاود", box=FULL, people=["hijab", "office"],
        say=[dict(who=0, text="الإيزي كيموت؟", at=0.4), dict(who=1, text="31/12 · جديد فيناير", at=2.5, bg="gold")]),
   dict(k="steps", at="ودابا سؤال كيتعاود", until="والتقدير ديال الماكسيموم", box=WIDE, steps=[
     ["يناير", "2026"], ["فبراير", "جديد"], ["الفرق", "من بعد"]], gap=2.5, check_after=99),
   dict(k="bars", at="والتقدير ديال الماكسيموم", until="والأهم: دير الإيزي", box=BAR, bars=[
     ["الماكسيموم دابا", 203.8, "203,80 €", "gold"], ["تقدير 2027", 210, "210 €", "green"]]),
   dict(k="map", **MED, pins=["Nador"], at="والأهم: دير الإيزي", until="إلى عجبك هاد الشرح", box=BIGMAP),
   dict(k="cta", at="إلى عجبك هاد الشرح", text="ابوني فالقناة", sub="وشارك الفيديو"),
 ]),
 dict(audio="E.wav", text=T["E"], chapter="05 · رسائل الإينبس الرقمية والبوسطا", src=S_SEND, items=[
   dict(k="chapter", num="05", title="رسائل الإينبس الرقمية", at=0.2, until="حسب واحد الرسالة"),
   dict(k="people", at="حسب واحد الرسالة", until="شكون اللي غادي يبدا", box=FULL, people=["elder", "office"],
        say=[dict(who=0, text="خاصني نرجع الفلوس؟", at=1.0), dict(who=1, text="الرسالة رقمية", at=5.0, bg="gold")]),
   dict(k="text", text="INPS msg 3801 · 19/11/2026 · SEND", at="حسب واحد الرسالة", until="شكون اللي غادي يبدا", y=880, size=40),
   dict(k="steps", at="شكون اللي غادي يبدا", until="وفين غادي توصلك", box=WIDE, steps=[
     ["البانسيون · الأسينيو سوسيالي", "1"], ["الإعاقة المدنية", "2"]], gap=3.0, check_after=99),
   dict(k="hub", at="وفين غادي توصلك", until="واللي ما عندو لا سبيد", box=HUBB, center=["mail", "الرسالة"],
        items=[["phone", "App IO", "blue"], ["mailbox", "PEC", "gold"], ["key", "SPID · CIE", "green"], ["mail", "مضمونة", "red"]], gap=1.4),
   dict(k="vs", at="واللي ما عندو لا سبيد", until="والبيك، هي البريد", box=WIDE,
        right=dict(title="رقمي", value="SEND", sub="App IO · PEC", icon="phone", color="green"),
        left=dict(title="بلا هوية رقمية", value="مضمونة", sub="raccomandata", icon="mail", color="gold"), gap=2.5),
   dict(k="text", text="PEC · posta elettronica certificata", at="والبيك، هي البريد", until="والقواعد ديال الاسترجاع", y=880, size=40),
   dict(k="people", at="والقواعد ديال الاسترجاع", until="دابا نمشيو للبوسطا", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="نديرو ليك الكارطا", at=3.0, bg="green"), dict(who=1, text="واخا", at=6.0)]),
   dict(k="doc", at="دابا نمشيو للبوسطا", until="مثال: ألف وستمية", box=DOCB, title="BUSTA PAGA",
        rows=["TREDICESIMA", "CONGUAGLIO", "NETTO"], focus=0, tag="TREDICESIMA", done=[], warn=[], doc_at=0.3),
   dict(k="bars", at="مثال: ألف وستمية", until="وكاين حتى الكونكواليو", box=BAR, bars=[
     ["1.600 € × 9 / 12", 1200, "1.200 €", "green"], ["1.400 € × 7 / 12", 816.67, "816,67 €", "gold"]]),
   dict(k="doc", at="وكاين حتى الكونكواليو", until="وآخر حاجة فهاد الخبر", box=DOCB, title="BUSTA PAGA",
        rows=["TREDICESIMA", "CONGUAGLIO", "NETTO"], focus=1, tag="CONGUAGLIO", done=[0], warn=[], doc_at=0.2),
   dict(k="bars", at="وآخر حاجة فهاد الخبر", until="يعني خمسين ليتر", box=BAR, bars=[
     ["الليصانص", 1.906, "1,906 €/l", "green"], ["المازوط", 2.179, "2,179 €/l", "gold"]]),
   dict(k="text", text="MIMIT · self · 2/12/2026", at="وآخر حاجة فهاد الخبر", until="يعني خمسين ليتر", y=880, size=40),
   dict(k="vs", at="يعني خمسين ليتر", until="وهادو متوسطات", box=WIDE,
        right=dict(title="المازوط · 50 l", value="109 €", sub="تقريبا", icon="gas-station", color="gold"),
        left=dict(title="الليصانص · 50 l", value="95 €", sub="تقريبا", icon="gas-station", color="green"), gap=2.0),
   dict(k="map", view="italy", pins=["Milano", "Roma", "Napoli"], labels=False, at="وهادو متوسطات", box=BIGMAP),
 ]),
 dict(audio="F.wav", text=T["F"], chapter="06 · مثال عملي: شكون يخلص فالعائلة", src=S_CASE, items=[
   dict(k="chapter", num="06", title="مثال عملي: العائلة كاملة", at=0.2, until="عائلة العمراني ساكنة"),
   dict(k="map", view="north", pins=["Padova"], labels=True, at="عائلة العمراني ساكنة", until="هادي تقريبا نص أورو", box=L_BOX),
   dict(k="people", at="كريم، عندو تمنية", until="هادي تقريبا نص أورو", box=R_BOX, people=["worker"],
        say=[dict(who=0, text="6 أورو فالعام", at=3.0, bg="gold")]),
   dict(k="big", text="0,50 €", sub="فالشهر · تقريبا", at="هادي تقريبا نص أورو", until="المرا ديالو، فاطمة"),
   dict(k="people", at="المرا ديالو، فاطمة", until="الموظف كيعطيها ورقة", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="بغيت الكارطا", at=0.6), dict(who=1, text="الباسبور والبيرميسو", at=5.0, bg="green")]),
   dict(k="steps", at="الموظف كيعطيها ورقة", until="ودابا نقراو مع فاطمة", box=WIDE, steps=[
     ["الكوموني", "1/2"], ["البرية", "2/2"], ["CieID", "NFC"], ["الإينبس", "OK"]], gap=3.0, check_after=99),
   dict(k="doc", at="ودابا نقراو مع فاطمة", until="الرقم الأول: النص الأول", box=DOCB, title="CIE · PIN / PUK",
        rows=CR, focus=0, tag="04", done=[], warn=[], doc_at=0.3),
   dict(k="doc", at="الرقم الأول: النص الأول", until="الرقم الثاني: النص الثاني", box=DOCB, title="CIE · PIN / PUK",
        rows=CR, focus=0, tag="04 · COMUNE", done=[], warn=[], doc_at=0.0),
   dict(k="doc", at="الرقم الثاني: النص الثاني", until="الرقم الثالث: البوك", box=DOCB, title="CIE · PIN / PUK",
        rows=CR, focus=1, tag="03 · LETTERA", done=[0], warn=[], doc_at=0.0),
   dict(k="doc", at="الرقم الثالث: البوك", until="الرقم الرابع: البين الكامل", box=DOCB, title="CIE · PIN / PUK",
        rows=CR, focus=2, tag="02 · PUK", done=[0, 1], warn=[], doc_at=0.0),
   dict(k="doc", at="الرقم الرابع: البين الكامل", until="هاد الأرقام ما تعطيهم", box=DOCB, title="CIE · PIN / PUK",
        rows=CR, focus=3, tag="01 · CieID", done=[0, 1, 2], warn=[], doc_at=0.0),
   dict(k="warn", text="ما تعطي البين لحتى واحد", at="هاد الأرقام ما تعطيهم", until="الولد ديالهم، ياسين"),
   dict(k="cards", at="الولد ديالهم، ياسين", until="ولكن ردو البال: من يناير", box=WIDE, cols=2, cards=[
     ["user", "ياسين · 16", "0 €"], ["users", "عبد الله · 77", "0 €"]], gap=4.0),
   dict(k="people", at="ولكن ردو البال: من يناير", until="والخال ديالهم، حميد", box=FULL, people=["man", "elder"],
        say=[dict(who=0, text="نحطو ليك App IO", at=1.0, bg="green"), dict(who=1, text="عاوني", at=4.0)]),
   dict(k="map", **MED, route=["Padova", "Oujda", "plane"], at="والخال ديالهم، حميد", until="دابا الحساب. فهاد", box=BIGMAP),
   dict(k="bars", at="دابا الحساب. فهاد", until="شنو الأخطاء اللي خاص", box=BAR, bars=[
     ["كريم · عام", 6, "6 €", "gold"], ["كريم · 10 سنين", 60, "60 €", "red"], ["فاطمة · الكارطا", 22, "22 €", "green"], ["الباقين", 0.5, "0 €", "blue"]]),
   dict(k="steps", at="شنو الأخطاء اللي خاص", box=WIDE, steps=[
     ["الورقة ديال الكوموني", "1"], ["البين فالتيليفون", "2"], ["الإيميل ديال البوسطا", "3"], ["الواليدين", "4"]], gap=4.5, check_after=99, bad=True),
 ]),
 dict(audio="G.wav", text=T["G"], chapter="07 · من المغرب", src=S_MAR, items=[
   dict(k="chapter", num="07", title="من المغرب", at=0.2, until="الخبر الأول كيهم الكفاءات"),
   dict(k="map", **MED, route=["Milano", "Rabat"], at="الخبر الأول كيهم الكفاءات", until="وزارة التعليم العالي", box=BIGMAP),
   dict(k="hub", at="وزارة التعليم العالي", until="شحال فيه؟", box=HUBB, center=["school", "الشريف الإدريسي"],
        items=[["building-bank", "الوزارة", "blue"], ["building-factory", "مؤسسة OCP", "green"], ["file-certificate", "CNRST", "gold"], ["school", "UM6P", "red"]], gap=1.0),
   dict(k="bars", at="شحال فيه؟", until="وكيتحل رسميا", box=BAR, bars=[
     ["المجموع", 200, "200 MDH", "gold"], ["الطلب الأول", 100, "100 MDH", "green"]]),
   dict(k="calendar", at="وكيتحل رسميا", until="وشنو الشرط؟", box=WIDE, day=21, month=12, sub="masharie.cnrst.ma"),
   dict(k="people", at="وشنو الشرط؟", until="والمجالات:", box=FULL, people=["student", "office"],
        say=[dict(who=0, text="أنا باحث فميلانو", at=0.5), dict(who=1, text="مع جامعة عمومية", at=3.5, bg="green")]),
   dict(k="cards", at="والمجالات:", until="والتفاصيل الكاملة", box=WIDE, cols=3, cards=[
     ["droplet", "الما والفلاحة", "eau"], ["stethoscope", "الصحة", "santé"], ["ship", "البحر", "économie bleue"],
     ["users", "الهجرة", "SHS"], ["key", "الذكاء الاصطناعي", "IA · cyber"], ["bolt", "الطاقة", "énergie"]], gap=1.0),
   dict(k="people", at="والتفاصيل الكاملة", until="الخبر الثاني: قانون", box=FULL, people=["student", "clerk"],
        say=[dict(who=0, text="شحال لكل مشروع؟", at=0.5), dict(who=1, text="باقي ما بانش", at=3.0, bg="gold")]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=True, at="الخبر الثاني: قانون", until="الخبر الثالث: الدرهم", box=BIGMAP),
   dict(k="vs", at="الخبر الثالث: الدرهم", until="والأورو كان تقريبا", box=WIDE,
        right=dict(title="الأورو", value="مستقر", sub="26/11 - 2/12", icon="currency-euro", color="green"),
        left=dict(title="الدولار", value="0,8%", sub="الدرهم نقص", icon="trending-down", color="red"), gap=2.5),
   dict(k="big", text="10.960 DH", sub="= 1.000 € · تقريبا · BAM", at="والأورو كان تقريبا", until="وحيت العطلة قربات"),
   dict(k="map", **MED, route=["Bologna", "Casablanca", "plane"], at="وحيت العطلة قربات", until="إلى عندك فلوس كاش", box=BIGMAP),
   dict(k="icons", at="إلى عندك فلوس كاش", until="ومن الجهة ديال البيرمي", box=ICO, cols=3, items=[
     ["cash", "الكاش 10.000 أورو", "gold"], ["car", "180 يوم", "blue"], ["file-text", "الريسيفوتا", "green"]], gap=1.5),
   dict(k="people", at="ومن الجهة ديال البيرمي", until="وكاين حتى الفيش", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="البيرمي المغربي؟", at=0.5), dict(who=1, text="عام واحد فإيطاليا", at=3.0, bg="gold")]),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Casablanca"], labels=True, at="وكاين حتى الفيش", box=BIGMAP),
 ]),
 dict(audio="H.wav", text=T["H"], chapter="08 · سؤال وجواب", src=S_QA, items=[
   dict(k="chapter", num="08", title="سؤال وجواب", at=0.2, until="السؤال الأول:"),
   dict(k="people", at="السؤال الأول:", until="السؤال الثاني:", box=FULL, people=["student", "office"],
        say=[dict(who=0, text="عندي السبيد من شهرين", at=0.4), dict(who=1, text="العام الأول بلاش", at=3.5, bg="green")]),
   dict(k="people", at="السؤال الثاني:", until="السؤال الثالث:", box=FULL, people=["elder", "clerk"],
        say=[dict(who=0, text="عندي 80 عام", at=0.4), dict(who=1, text="معفي", at=3.0, bg="green")]),
   dict(k="vs", at="السؤال الثالث:", until="السؤال الرابع:", box=WIDE,
        right=dict(title="الدخول", value="كيتوقف", sub="", icon="x", color="red"),
        left=dict(title="الحساب", value="كيبقى", sub="", icon="check", color="green"), gap=2.0),
   dict(k="map", **MED, route=["Torino", "Agadir", "plane"], at="السؤال الرابع:", until="السؤال الخامس:", box=BIGMAP),
   dict(k="people", at="السؤال الخامس:", until="السؤال السادس:", box=FULL, people=["hijab", "clerk"],
        say=[dict(who=0, text="أنا أجنبية، نقدر؟", at=0.4), dict(who=1, text="إيه، فالكوموني", at=3.0, bg="green")]),
   dict(k="doc", at="السؤال السادس:", until="السؤال السابع:", box=DOCB, title="CIE · PIN / PUK",
        rows=CR, focus=2, tag="PUK", done=[], warn=[0], doc_at=0.2),
   dict(k="people", at="السؤال السابع:", until="السؤال الثامن:", box=FULL, people=["worker", "office"],
        say=[dict(who=0, text="النازبي والدخل؟", at=0.4), dict(who=1, text="سول الباترونا اليوم", at=4.0, bg="gold")]),
   dict(k="people", at="السؤال الثامن:", until="السؤال التاسع:", box=FULL, people=["elder", "man"],
        say=[dict(who=0, text="الآبي تحلات لكلشي؟", at=0.4), dict(who=1, text="باقي مقترح", at=3.0, bg="red")]),
   dict(k="calendar", at="السؤال التاسع:", until="السؤال العاشر:", box=WIDE, day=16, month=12, sub="أول شرية بالكارطا"),
   dict(k="people", at="السؤال العاشر:", until="السؤال الحادي عشر:", box=FULL, people=["woman", "office"],
        say=[dict(who=0, text="خدامة فالديور", at=0.4), dict(who=1, text="ما داخلاش", at=3.0, bg="red")]),
   dict(k="people", at="السؤال الحادي عشر:", until="السؤال الثاني عشر:", box=FULL, people=["girl", "elder"],
        say=[dict(who=0, text="بابا بلا سبيد", at=0.4), dict(who=1, text="رسالة مضمونة", at=4.0, bg="gold")]),
   dict(k="people", at="السؤال الثاني عشر:", until="السؤال التالت عشر:", box=FULL, people=["student", "clerk"],
        say=[dict(who=0, text="فلوس لكل مغربي؟", at=0.4), dict(who=1, text="غير للباحثين", at=3.0, bg="gold")]),
   dict(k="vs", at="السؤال التالت عشر:", until="السؤال الرابع عشر:", box=WIDE,
        right=dict(title="البنك المركزي", value="10.960", sub="DH · 1.000 €", icon="building-bank", color="blue"),
        left=dict(title="الوكالة", value="أقل", sub="الثمن والمصاريف", icon="cash", color="gold"), gap=2.0),
   dict(k="people", at="السؤال الرابع عشر:", until="السؤال الخامس عشر:", box=FULL, people=["man", "clerk"],
        say=[dict(who=0, text="البيرميسو فالتجديد", at=0.4), dict(who=1, text="سول الكوموني ديالك", at=3.5, bg="gold")]),
   dict(k="steps", at="السؤال الخامس عشر:", until="وإلى عندك سؤال آخر", box=WIDE, steps=[
     ["دجنبر", "الوراق"], ["يناير", "DSU"], ["آخر فبراير", "100%"]], gap=2.0, check_after=99),
   dict(k="cta", at="وإلى عندك سؤال آخر", text="كتب سؤالك", sub="فالكومونتير"),
 ]),
 dict(audio="I.wav", text=T["I"], chapter="09 · الملخص والتواريخ", src=S_HOME, items=[
   dict(k="chapter", num="09", title="الملخص والتواريخ", at=0.2, until="الخبر الأول: من بداية"),
   dict(k="rows", at="الخبر الأول: من بداية", until="والمثال العملي", rows=[
     ("السبيد ديال البوسطا", "6 €", "الخبر الأول: من بداية"),
     ("الكارطا الإلكترونية", "CIE", "الخبر الثاني: الكارطا"),
     ("الميزانية", "3,2%", "الخبر الثالث: الميزانية"),
     ("الأجندة", "15/12 · 31/12", "الخبر الرابع: الأجندة"),
     ("رسائل الإينبس", "SEND", "الخبر الخامس: الرسائل"),
   ]),
   dict(k="vs", at="والمثال العملي", until="ومن المغرب: برنامج", box=WIDE,
        right=dict(title="عائلة العمراني", value="5", sub="ناس", icon="users", color="blue"),
        left=dict(title="كيخلص", value="1", sub="6 أورو فالعام", icon="wallet", color="gold"), gap=2.0),
   dict(k="map", view="maroc", hl=["MAR"], pins=["Rabat"], labels=True, at="ومن المغرب: برنامج", until="تلاتة ديال النصائح", box=BIGMAP),
   dict(k="hub", at="تلاتة ديال النصائح", until="والتواريخ ديال الأيام", box=HUBB, center=["check", "النصائح"],
        items=[["key", "السبيد", "gold"], ["id", "الأرقام السرية", "red"], ["users", "الواليدين", "green"], ["alert-triangle", "مقترح ولا قانون", "blue"]], gap=2.5),
   dict(k="steps", at="والتواريخ ديال الأيام", until="ستاش وسبعطاش، الأسينيو", box=WIDE, steps=[
     ["رفض المبلغ", "9/12"], ["الأدي", "15/12"], ["الكارطا · الإيمو", "16/12"]], gap=1.8, check_after=99),
   dict(k="steps", at="ستاش وسبعطاش، الأسينيو", until="إلى كان عندك سؤال", box=WIDE, steps=[
     ["الأسينيو", "16-17/12"], ["الميزانية", "18/12"], ["الباحثين", "21/12"], ["الأدي", "23/12"], ["الماماوات · الإيزي", "31/12"]], gap=1.8, check_after=99),
   dict(k="cta", at="إلى كان عندك سؤال", until="وسيفي هاد الفيديو", text="كتب سؤالك", sub="فالكومونتير"),
   dict(k="people", at="وسيفي هاد الفيديو", until="ابوني فالقناة، وفعل", box=FULL, people=["worker", "hijab", "elder"],
        say=[dict(who=0, text="سيفيتو", at=1.0), dict(who=2, text="صيفطو ليا", at=3.0)]),
   dict(k="cta", at="ابوني فالقناة، وفعل", until="وفالنشرات الجاية", text="ابوني فالقناة", sub="كل نهار فيديو جديد"),
   dict(k="cards", at="وفالنشرات الجاية", until="هادا محتوى إخباري", box=WIDE, cols=3, cards=[
     ["building-bank", "الميزانية", "voti"], ["users", "الأسينيو", "INPS 2027"], ["file-text", "المغرب", "Bulletin officiel"]], gap=2.0),
   dict(k="map", **MED, route=["Padova", "Casablanca"], at="هادا محتوى إخباري", box=BIGMAP),
 ]),
]

THUMB = dict(
  title=[("السبيد ديال البوسطا", (236, 196, 96)), "ولا بالفلوس فالعام", "والبديل: الكارطا الإلكترونية"],
  num="6 €", numsub="فالعام · من بعد العام الأول",
  bottom="مغاربة إيطاليا · خبار مفيدة بالدارجة",
)
