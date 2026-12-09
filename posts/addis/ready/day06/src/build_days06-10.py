"""Builds Addis Diaries Days 06-10 using the fixed look from templates/addis-diaries/build_day01.py.

Usage: python3 -I build_days06-10.py <out_root>   (writes <out_root>/dayNN/SlideXX.dc.html)
Photos are NOT in this repo: copy them into each <out_root>/dayNN/ as p1.jpg, p2.jpg ... before rendering.
  day06: p1 = night street, red bike lane (brief Dec 5, photo 1)
  day07: p1 = Thai dinner on red tablecloth (brief Dec 6, photo 1); p2 = billiards hall (sent Dec 9; Safwan: the two men agreed to be shown, keep unnamed)
  day08: p1 = jebena pour, still at 0.8s of the 7s jebena video; p2 = full cup, still at 2.0s
         (only the first ~2s: later frames show people in the background); p3 = margherita pizza (brief Dec 7, photo 1)
  day09: p1 = light-rail tracks at night (IMG_4469, sent Dec 9, Safwan: Day 9)
  day10: p1 = rainy city view through the window (sent Dec 9, Safwan: Day 10)

New since Dec 9 (Safwan): every post carries one verified fun fact about Ethiopia -> fact_card().
"""
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[5].joinpath('templates/addis-diaries/build_day01.py').read_text()
BASE = SRC[:SRC.index('# ---------------------------------------------------------------- Day 01 slides')]
BASE = BASE.replace('OUT = Path(sys.argv[1])\nOUT.mkdir(parents=True, exist_ok=True)\n', '')


def build(day, out, slides_fn):
    g = {}
    exec(BASE, g)
    g['DAY'].clear(); g['DAY'].update(day)
    slides = slides_fn(g)
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    for i, html in enumerate(slides, 1):
        (out / f"Slide{i:02d}.dc.html").write_text(g['wrap'](f"Addis Diaries Day {day['num']} slide {i}", html), encoding="utf-8")
    print(day['num'], len(slides))


def checklist(items):
    rows = "".join(f"""<div style="display:flex;gap:22px;align-items:center;padding:22px 0;border-bottom:2px dashed #BFAE95">
<span style="flex:0 0 52px;height:52px;border:4px solid #1F6F5C;display:flex;align-items:center;justify-content:center;font-family:'Spline Sans Mono';font-weight:700;font-size:30px;color:#1F6F5C">{m}</span>
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:38px;font-weight:700;line-height:1.15">{en}</span>
<span class="ar" lang="ar" dir="rtl" style="font-size:30px;color:#5A4434">{ar}</span></div></div>""" for m, en, ar in items)
    return f'<div style="display:flex;flex-direction:column">{rows}</div>'


def fact_card(big, big_note, head, text, ar, small=""):
    """ETHIOPIA FUN FACT slide (one per post, Safwan Dec 9)."""
    sm = f'<div class="mono" style="font-size:24px;color:#7A6656">{small}</div>' if small else ''
    return f"""<span class="kick" style="margin-top:6px;background:#E2A13B;color:#2A1A12">ETHIOPIA FUN FACT</span>
<div style="display:flex;align-items:baseline;gap:26px">
<span style="font-size:190px;font-weight:800;line-height:.95;color:#1F6F5C;letter-spacing:-.03em">{big}</span>
<span class="mono" style="font-size:28px;color:#7A6656">{big_note}</span>
</div>
<h1 class="h">{head}</h1>
<p class="p" style="font-size:33px">{text}</p>
<div class="ar" lang="ar" dir="rtl" style="font-size:34px;line-height:1.55">{ar}</div>
{sm}"""


def phrase_card(rows):
    """Amharic word-of-the-day variant for full phrases (too long for word_card's 140px)."""
    out = '<span class="kick" style="margin-top:6px">AMHARIC OF THE DAY</span>'
    for am, tr, en, ar in rows:
        out += f"""<div style="display:flex;flex-direction:column;gap:8px;padding:14px 0;border-bottom:2px dashed #BFAE95">
<div class="am" lang="am" style="font-size:76px;font-weight:700;line-height:1.15">{am}</div>
<div class="mono" style="font-size:30px;color:#1F6F5C">{tr}</div>
<div style="font-size:42px;font-weight:700;font-style:italic;line-height:1.1">{en}</div>
<div class="ar" lang="ar" dir="rtl" style="font-size:32px;line-height:1.5">{ar}</div>
</div>"""
    return out


def stats(a_lbl, a_val, b_lbl, b_val):
    box = lambda l, v: f"""<div style="flex:1;background:#2A1A12;color:#EFE6D4;padding:30px 30px 34px;display:flex;flex-direction:column;gap:8px">
<span class="mono" style="font-size:22px;color:#E2A13B">{l}</span><span style="font-size:64px;font-weight:800;line-height:1">{v}</span></div>"""
    return f'<div style="display:flex;gap:20px">{box(a_lbl, a_val)}{box(b_lbl, b_val)}</div>'


# ------------------------------------------------------------------ Day 06 (5 Dec 2026)
def day06(g):
    N = 8; f, pp, q = g['frame'], g['print_photo'], g['quote']
    return [
        g['cover'](N),
        f(2, N, f"""
<span class="kick" style="margin-top:6px">MISSION · LAUNDRY SOAP</span>
<h1 class="h" style="font-size:66px">Walked into a shop and asked for laundry soap in a <span style="color:#1F6F5C">full Amharic sentence.</span></h1>
<p class="p">It worked. Washed my own clothes, hung them to dry. Main character energy, laundry edition.</p>
{q("غسلت هدومي وشرّرتهم", "washed my clothes and hung them out.")}
"""),
        f(3, N, f"""
<span class="kick" style="margin-top:6px">EVENING · A LOCAL SPOT</span>
<h1 class="h" style="font-size:66px">Sat at a local spot, got talking to the owner.</h1>
<p class="p">Six days ago I couldn't say hello here. Tonight: a proper chat.</p>
<div class="ar" lang="ar" dir="rtl" style="font-size:36px;line-height:1.5">قعدت في محل صغير، واتونست مع صاحبه</div>
"""),
        f(4, N, f"""
<span class="kick" style="margin-top:6px">NIGHT · SKIPPED THE RIDE</span>
{pp("p1.jpg", "addis at night · red bike lane", 470, 640, -2, "50% 62%")}
<h1 class="h">Walked across town instead.</h1>
{q("قاعد أمشي عشان أضرب عصفورين بحجر… أو تلاتة عصافير بحجر", "two birds, one stone. maybe three.")}
"""),
        f(5, N, f"""
<span class="kick" style="margin-top:6px">THE THREE-BIRD LOGIC</span>
{checklist([("1", "My daily steps. Done.", "خطواتي اليومية"),
            ("2", "Say bye to a friend flying to Dubai tomorrow.", "أودّع صاحبتي قبل طيارتها"),
            ("3", "She was running late anyway. Let her arrive first.", "هي كده كده متأخرة… خليها تصل قبلي")])}
<p class="p" style="font-size:34px">Sat, caught up, said the goodbyes. Safe flight.</p>
"""),
        f(6, N, fact_card("2019", "← the year in Ethiopia",
                          "Ethiopia isn't living in 2026 like the rest of us.",
                          "Its calendar runs about 7 years behind. Today, 5 Dec 2026, is 26 Hidar 2019.",
                          "إثيوبيا ما عايشة في 2026 زينا… التقويم عندهم لسه 2019",
                          '<span class="am" lang="am">ኅዳር 26</span> · 2019 · Ethiopian calendar')),
        f(7, N, phrase_card([
            ("የልብስ ሳሙና እፈልጋለሁ", "ye-libs samuna efelegalehu", "\"I want laundry soap.\"", "داير صابون غسيل"),
            ("ዋጋው ስንት ነው?", "wagaw sint new?", "\"How much is it?\"", "بكم؟")])),
        f(8, N, g['last_slide'](
            "My pre-trip fear: the Addis cold dragging me back to smoking. Night five here. Still clean.",
            "كنت خايف الجو البارد يرجّعني… لكن الليلة خامس يوم وما رجعت",
            "What's your three-birds-one-stone move?",
            "شنو الحركة البتضرب بيها تلاتة عصافير بحجر؟"), last=True),
    ]


# ------------------------------------------------------------------ Day 07 (6 Dec 2026)
def day07(g):
    N = 8; f, pp, q = g['frame'], g['print_photo'], g['quote']
    return [
        g['cover'](N),
        f(2, N, f"""
<span class="kick" style="margin-top:6px">OFFICE · THE GUEST HOUSE</span>
<h1 class="h" style="font-size:68px">Worked from the guest house till 3:30pm.</h1>
<p class="p">Then the plan: eat, wander, no plan.</p>
{q("اشتغلت شوية من الـ guest house", "worked a bit from the guest house.")}
"""),
        f(3, N, f"""
<span class="kick" style="margin-top:6px">4PM · THE USUAL</span>
<h1 class="h" style="font-size:66px">My regular salad spot. Veg + fruit.</h1>
<div style="background:#FBF7EE;border:3px solid #2A1A12;padding:28px 34px;display:flex;justify-content:space-between;align-items:center">
<span class="mono" style="font-size:30px">dish name · ??????</span>
<span class="mono" style="font-size:30px;font-weight:700">I just say "salad"</span>
</div>
{q("مشيت أكلت سلطة مشهورة عندهم", "went and had their famous salad.")}
"""),
        f(4, N, f"""
<span class="kick" style="margin-top:6px">SIDE QUEST · COMPLETE</span>
{pp("p2.jpg", "finally · billiards in addis", 520, 600, -2, "50% 62%")}
<h1 class="h" style="font-size:58px">Day 02: couldn't find a billiards spot.<br><span style="color:#1F6F5C">Day 07: found one. Played.</span></h1>
{q("مشيت محل لعبت بليارد", "went to a place and played billiards.")}
"""),
        f(5, N, f"""
<span class="kick" style="margin-top:6px">EARLY EVENING · STREET COFFEE</span>
<h1 class="h" style="font-size:66px">Walked the streets. Stopped for a coffee. No itinerary.</h1>
<p class="p">Addis is best when you let it decide.</p>
{q("هسي بتمشّى في الشوارع، وقفت أشرب قهوة", "walking the streets, stopped for a coffee.")}
"""),
        f(6, N, f"""
<span class="kick" style="margin-top:6px">9PM · DINNER FOR TONIGHT</span>
{pp("p1.jpg", "dinner for tonight · thai", 560, 640, 2, "50% 45%")}
<h1 class="h">Thai restaurant. Name? <span style="color:#C8442B">No idea.</span></h1>
{q("مطعم تايلندي ما عارف اسمو", "one week in. unnamed-restaurant streak: alive.")}
"""),
        f(7, N, fact_card("13", "months in a year",
                          "Ethiopia has 13 months.",
                          "Twelve months of 30 days, plus Pagume, a mini-month of 5 or 6 days. Hence the slogan: \"13 months of sunshine.\"",
                          "إثيوبيا عندها 13 شهر: 12 شهر كل واحد 30 يوم، وشهر صغير اسمه باغومي",
                          '<span class="am" lang="am">ጳጉሜ</span> · Pagume · the 13th month')),
        f(8, N, g['last_slide'](
            "Work, salad, billiards, coffee, mystery Thai. A full Addis Sunday. Still smoke-free.",
            "شغل، سلطة، بليارد، قهوة، وعشا ما عارف اسمه… ولسه ما دخنت",
            "Got a regular dish you can't even name?",
            "عندك أكلة بتطلبها دايماً وما عارف اسمها؟"), last=True),
    ]


# ------------------------------------------------------------------ Day 08 (7 Dec 2026)
def day08(g):
    N = 9; f, pp, q = g['frame'], g['print_photo'], g['quote']
    return [
        g['cover'](N),
        f(2, N, f"""
<span class="kick" style="margin-top:6px">STEP 1 · STARVING</span>
<h1 class="h" style="font-size:64px">Hadn't eaten since yesterday. First stop: firfir with egg.</h1>
<div style="align-self:center;width:520px;height:300px;transform:rotate(-2deg);background:#FBF7EE;box-shadow:0 18px 40px rgba(42,26,18,.25);padding:18px 18px 64px;position:relative;box-sizing:border-box">
<span class="tape"></span>
<div style="width:100%;height:100%;border:3px dashed #BFAE95;display:flex;align-items:center;justify-content:center"><span class="mono" style="font-size:26px;color:#7A6656">[ photo not found ]</span></div>
<span class="cap" style="position:absolute;left:18px;bottom:16px;font-family:'Spline Sans Mono';font-size:20px;color:#7A6656">enkulal firfir · eaten first</span>
</div>
{q("أكلت فرفر اللي هو بيض… بس ما صوّرته", "ate it. didn't photograph it.")}
"""),
        f(3, N, f"""
<span class="kick" style="margin-top:6px">STEP 2 · THE JEBENA</span>
{pp("p2.jpg", "jebena coffee · black · no sugar", 500, 620, 2, "50% 62%")}
<h1 class="h">The food got nothing. The coffee got a film premiere.</h1>
{q("قعدت عند الجبنة وصوّرتها… فيديو، ما صورة", "filmed it. video, not photo.")}
"""),
        f(4, N, f"""
<span class="kick" style="margin-top:6px">THE FANCY-AREA REQUEST</span>
<h1 class="h" style="font-size:62px">"Where's the fanciest part of Addis?"</h1>
<div style="background:#2A1A12;color:#EFE6D4;padding:34px 40px;display:flex;flex-direction:column;gap:12px">
<span class="mono" style="font-size:22px;color:#E2A13B">MY REQUIREMENTS</span>
<span style="font-size:40px;font-weight:700;line-height:1.2">Clean restaurants. Clean people. Clean things.</span>
<span class="mono" style="font-size:22px;color:#BFAE95">signed: a man who's eaten 8 days at places he can't name</span>
</div>
<p class="p" style="font-size:33px">Got pointed towards Bole. Walked there.</p>
{q("داير حتة أتمشّى فيها وتكون حلوة", "I want a nice spot to walk around in.")}
"""),
        f(5, N, f"""
<span class="kick" style="margin-top:6px">MID-WALK · STATUS REPORT</span>
<h1 class="h">Checked in like a fitness tracker.</h1>
{stats("WATER SO FAR", "1 L", "TIME", "still early")}
{q("So far خلصت 1 لتر أوف ووتر", "so far I've finished 1 liter of water.")}
"""),
        f(6, N, f"""
<span class="kick" style="margin-top:6px">9PM · DINNER</span>
{pp("p3.jpg", "margherita · basil on top", 560, 620, -2, "50% 62%")}
<h1 class="h">Margherita at Garden Court.<br><span style="color:#1F6F5C">I actually know the name.</span></h1>
<p class="p" style="font-size:32px">Unnamed-restaurant streak: broken. Growth.</p>
"""),
        f(7, N, fact_card("1:00", "= 7am",
                          "In Ethiopia, 7am is \"one o'clock\".",
                          "Ethiopian time starts counting at sunrise, around 6am. So my 2pm breakfast? An 8 o'clock breakfast. Respectable.",
                          "الساعة عندهم بتبدأ مع الشروق… سبعة الصباح عندهم الساعة واحدة")),
        f(8, N, g['word_card']("ጀበና", "jebena", "= the clay coffee pot.<br>Today's film star.",
                               "يعني: الجبنة. نجمة فيلم الليلة")),
        f(9, N, g['last_slide'](
            "Starving start, a coffee premiere, a long walk, a pizza with a name. Still smoke-free.",
            "بديت جعان، صوّرت الجبنة، مشيت كتير، وختمت ببيتزا… ولسه ما دخنت",
            "Do you photograph your food, or eat it first?",
            "بتصوّر الأكل ولا بتاكله طوالي؟"), last=True),
    ]


# ------------------------------------------------------------------ Day 09 (8 Dec 2026)
def day09(g):
    N = 8; f, pp, q = g['frame'], g['print_photo'], g['quote']
    return [
        g['cover'](N),
        f(2, N, f"""
<span class="kick" style="margin-top:6px">AFTER MIDNIGHT · THE WALK HOME</span>
{pp("p1.jpg", "light rail · after midnight", 470, 600, 2, "50% 60%")}
<h1 class="h" style="font-size:56px">Long day. Walked home. Texted the host first: <span style="color:#1F6F5C">please don't lock the door.</span></h1>
{q("خلص… يومي كان طويل اليوم", "that's it. long day.")}
"""),
        f(3, N, f"""
<span class="kick" style="margin-top:6px">THE GREAT DIALECT EXPERIMENT</span>
<h1 class="h" style="font-size:62px">Midnight me: "Next 24 hours, I only speak Lebanese."</h1>
{stats("PLANNED", "24 hrs", "SURVIVED", "~13 hrs")}
{q("خلينا نتكلم سوداني الليلة، انسي طلبي بتاع اللبناني", "back to Sudanese. jokes just hit sweeter.")}
"""),
        f(4, N, f"""
<span class="kick" style="margin-top:6px">OFFICE HOURS · GUEST HOUSE</span>
<h1 class="h" style="font-size:64px">Slept in. Showered. Then hours of work.</h1>
<p class="p">A marketing strategy for one client, a report for another. Breakfast? 2pm. My day, my pace.</p>
{q("قاعد ألبس وحقوم أمشي أفطر لأني جعان وهبدا يومي", "getting dressed, going for breakfast, starting my day.")}
"""),
        f(5, N, f"""
<span class="kick" style="margin-top:6px">TRAVEL AWARD OF THE TRIP</span>
<h1 class="h" style="font-size:64px">Nine days of coffee ceremonies. The award goes to… <span style="color:#C8442B">a power bank.</span></h1>
<p class="p" style="font-size:33px">Workdays drain my phone fast. This thing keeps saving me.</p>
{q("أقسم بالله العظيم، ده أفضل قرار اتخذته في السفرة دي، أنقذني في مواقف كتيرة", "best decision of this trip. saved me so many times.")}
"""),
        f(6, N, f"""
<span class="kick" style="margin-top:6px">SAVED FOR LATER</span>
{checklist([("1", "A spot with horses. Location saved.", "مكان فيه خيول… حفظت اللوكيشن"),
            ("2", "Addis has a Sudanese quarter.", "في أديس حي بيسموه الحي السوداني")])}
<p class="p" style="font-size:33px">Sudanese families who've lived here for years, running restaurants and businesses. Going to find it.</p>
"""),
        f(7, N, fact_card("2,355", "metres up",
                          "Addis is one of the highest capitals in the world.",
                          "About 2,355 m above sea level. Hence the cold nights. And the name? Addis Ababa means \"new flower\" in Amharic.",
                          "أديس أبابا من أعلى العواصم في العالم… واسمها يعني الزهرة الجديدة",
                          '<span class="am" lang="am">አዲስ አበባ</span> · Addis Ababa · new flower')),
        f(8, N, g['last_slide'](
            "A 13-hour dialect experiment, a 2pm breakfast, a battery that saved me. Still smoke-free.",
            "تجربة لهجة ما كملت، فطور الساعة اتنين، وباور بانك أنقذني… ولسه ما دخنت",
            "What's the one thing you never travel without?",
            "شنو الحاجة الما بتسافر من غيرها؟"), last=True),
    ]


# ------------------------------------------------------------------ Day 10 (9 Dec 2026)
def day10(g):
    N = 8; f, pp, q = g['frame'], g['print_photo'], g['quote']
    return [
        g['cover'](N),
        f(2, N, f"""
<span class="kick" style="margin-top:6px">MORNING · STATUS REPORT</span>
<h1 class="h" style="font-size:62px">Top activity in Ethiopia so far? Not coffee. Walking.</h1>
{stats("DISTANCE", "100s of km", "MY LEG", "complaining")}
{q("أكتر حاجة عملتها في إثيوبيا هي المشي. قطعت مئات الكيلومترات", "the thing I've done most here: walk.")}
"""),
        f(3, N, f"""
<span class="kick" style="margin-top:6px">ONLINE MEETINGS · ALL MORNING</span>
{pp("p1.jpg", "office view · grey addis sky", 500, 640, 2, "60% 60%")}
<h1 class="h">Back-to-back calls. The view helped.</h1>
{q("يومي كان مليان اجتماعات أونلاين", "my day was full of online meetings.")}
"""),
        f(4, N, f"""
<span class="kick" style="margin-top:6px">AFTERNOON · BITTER COLD</span>
<h1 class="h" style="font-size:66px">Outside: bitter cold.<br><span style="color:#1F6F5C">Inside: PlayStation with the crew.</span></h1>
{q("طلعت العصر لقيت الجو برد شديد… مشيت لاقيت أصحابي لعبنا بلاي ستيشن", "went out to bitter cold, met my friends, we played PlayStation.")}
"""),
        f(5, N, f"""
<span class="kick" style="margin-top:6px">THE BIG DECISION</span>
<h1 class="h" style="font-size:64px">Went home to decide: go out again tonight, or stay in?</h1>
<div style="background:#2A1A12;color:#EFE6D4;padding:34px 40px;display:flex;flex-direction:column;gap:12px">
<span class="mono" style="font-size:22px;color:#E2A13B">DECIDED BY</span>
<span style="font-size:54px;font-weight:800;font-style:italic">Hunger. Obviously.</span>
</div>
{q("جعت شديد ف قررت ألبس تقيل وأطلع", "got really hungry, dressed warm, went back out.")}
"""),
        f(6, N, f"""
<span class="kick" style="margin-top:6px">EVENING · ON FOOT, AGAIN</span>
<h1 class="h" style="font-size:62px">Walking to the best burger I've had in all of Africa.</h1>
<div style="background:#FBF7EE;border:3px solid #2A1A12;padding:28px 34px;display:flex;justify-content:space-between;align-items:center">
<span class="mono" style="font-size:30px">restaurant name · ??????</span>
<span class="mono" style="font-size:30px;font-weight:700">streak: back on</span>
</div>
{q("أحلى مطعم أكلت فيهو برجر في أفريقيا كلها", "the best burger spot in all of Africa.")}
"""),
        f(7, N, fact_card("7 Jan", "Ethiopian Christmas",
                          "Ethiopian Christmas isn't on 25 December.",
                          "Genna falls on Tahsas 29 in the Ethiopian calendar, which this season lands on 7 January.",
                          "الكريسماس في إثيوبيا ما في 25 ديسمبر… عيد الميلاد عندهم اسمه جِنّا وبيجي 7 يناير",
                          '<span class="am" lang="am">ገና</span> · Genna')),
        f(8, N, g['last_slide'](
            "Ten days, hundreds of kilometres, one tired leg. Still smoke-free.",
            "عشرة أيام، مئات الكيلومترات، ورجل تعبانة… ولسه ما دخنت",
            "Longest walk you've ever done just for food?",
            "أطول مشوار مشيته عشان الأكل كان كم؟"), last=True),
    ]


DAYS = {
    "06": ({"num": "06", "date": "05·12·26", "smoke_free_day": 115, "cover_photo": "p1.jpg", "cover_pos": "50% 70%",
            "cover_en": "Three birds, one stone.", "cover_ar": "تلاتة عصافير بحجر واحد… وبالكرعين"}, day06),
    "07": ({"num": "07", "date": "06·12·26", "smoke_free_day": 116, "cover_photo": "p1.jpg", "cover_pos": "50% 45%",
            "cover_en": "Restaurant name: unknown.", "cover_ar": "مطعم تايلندي… ما عارف اسمو"}, day07),
    "08": ({"num": "08", "date": "07·12·26", "smoke_free_day": 117, "cover_photo": "p1.jpg", "cover_pos": "50% 50%",
            "cover_en": "The coffee got a film premiere.", "cover_ar": "الجبنة صوّرتها فيديو… والفطور ما صوّرته"}, day08),
    "09": ({"num": "09", "date": "08·12·26", "smoke_free_day": 118, "cover_photo": "p1.jpg", "cover_pos": "50% 55%",
            "cover_en": "Trip MVP: a power bank.", "cover_ar": "أفضل قرار في السفرة دي… باور بانك"}, day09),
    "10": ({"num": "10", "date": "09·12·26", "smoke_free_day": 119, "cover_photo": "p1.jpg", "cover_pos": "50% 62%",
            "cover_en": "Hundreds of kilometres. On foot.", "cover_ar": "قطعت مئات الكيلومترات… كلها مشي"}, day10),
}

if __name__ == "__main__":
    root = Path(sys.argv[1])
    for num, (day, fn) in DAYS.items():
        build(day, root / f"day{num}", fn)
