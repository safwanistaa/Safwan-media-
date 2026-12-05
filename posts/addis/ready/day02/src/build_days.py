"""Builds Addis Diaries Days 02-05 using the fixed look from templates/addis-diaries/build_day01.py."""
import sys, re
from pathlib import Path

SRC = Path('/home/claude/safwan-media-/templates/addis-diaries/build_day01.py').read_text()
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
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:40px;font-weight:700">{en}</span>
<span class="ar" lang="ar" dir="rtl" style="font-size:30px;color:#5A4434">{ar}</span></div></div>""" for m, en, ar in items)
    return f'<div style="display:flex;flex-direction:column">{rows}</div>'


# ------------------------------------------------------------------ Day 02
def day02(g):
    N = 6; f, pp, q = g['frame'], g['print_photo'], g['quote']
    return [
        g['cover'](N),
        f(2, N, f"""
<span class="kick" style="margin-top:6px">MEMORY LANE</span>
{pp("p2.jpg", "back on the streets I remember", 600, 560, -2, "50% 50%")}
<h1 class="h">Walked my old Addis spots to test my memory.<br><span style="color:#1F6F5C">Passed.</span></h1>
{q("ذكريات حلوة", "sweet memories")}
"""),
        f(3, N, f"""
<span class="kick" style="margin-top:6px">SIDE QUEST · FAILED</span>
<h1 class="h" style="font-size:66px">Mission: find last year's PlayStation &amp; billiards spot.</h1>
<div style="background:#2A1A12;color:#EFE6D4;padding:36px 40px;display:flex;flex-direction:column;gap:14px">
<span class="mono" style="font-size:24px;color:#E2A13B">SEARCH AREA · BOLE · ALL DAY</span>
<span style="font-size:54px;font-weight:800;font-style:italic">Result: 0 found.</span>
<span class="mono" style="font-size:24px;color:#BFAE95">the spot: hiding. my memory: also hiding.</span>
</div>
<div class="ar" lang="ar" dir="rtl" style="font-size:38px;line-height:1.5">لفّيت بولي كلها أفتش لمحل البلايستيشن والبلياردو… ما لقيتو</div>
"""),
        f(4, N, f"""
<span class="kick" style="margin-top:6px">THE AMBUSH · A HOW-TO</span>
{checklist([("1", "Get a brand-new Ethiopian number.", "رقم إثيوبي جديد"),
            ("2", "Call a friend. Disguise your voice.", "اتصل وغيّر صوتك"),
            ("3", "\"A friend of mine wants to hand you something.\"", "صاحبي عايز يسلمك أمانة"),
            ("4", "Plot twist: she's sitting in my block.", "طلعت قاعدة في نفس العمارة")])}
<p class="p" style="font-size:34px">Walked over. Surprised her. The whole crew lost it.</p>
"""),
        f(5, N, f"""
<span class="kick" style="margin-top:6px">REUNION DINNER</span>
{pp("p1.jpg", "tibs on injera · the whole crew", 620, 700, 2, "50% 55%")}
<h1 class="h">Old hostel, old friends, one big table.</h1>
<div class="ar" lang="ar" dir="rtl" style="font-size:36px;line-height:1.5">لقيت الشلة كلها في الهوستل القديم… وطلعنا اتعشينا تبس وإنجيرا</div>
"""),
        f(6, N, g['last_slide'](
            "Told the crew I've quit. They smoked right in front of me. I didn't budge.",
            "قلت ليهم أنا موقف تدخين… بيدخنوا قدامي وما اشتغلت بيهم",
            "Ever pulled a surprise like this on a friend?",
            "عملت مقلب زي دا في صاحبك قبل كده؟"), last=True),
    ]


# ------------------------------------------------------------------ Day 03
def day03(g):
    N = 6; f, pp, q = g['frame'], g['print_photo'], g['quote']
    return [
        g['cover'](N),
        f(2, N, f"""
<span class="kick" style="margin-top:6px">TODAY'S PLAN</span>
<h1 class="h" style="font-size:96px">No plan.</h1>
{pp("p2.jpg", "light-rail road · just walking", 600, 560, -2, "50% 60%")}
<p class="p">Long walks, zero itinerary, did "nothing" all day. Highly recommend.</p>
<div class="ar" lang="ar" dir="rtl" style="font-size:36px;line-height:1.5">يوم طشاش كامل… مشيت ساي وما عملت أي حاجة، وكان حلو</div>
"""),
        f(3, N, f"""
<span class="kick" style="margin-top:6px">NOT A TOURIST</span>
<h1 class="h">I don't do a tourist program. I just live here (for now).</h1>
{q("أنا ما سائح… بعيش حياة عادية كأني ساكن هناك. بطلع، بتفسح، بشوف، لكن ما بعمل برنامج سياحي", "I go out, I look around. No tour bus.")}
"""),
        f(4, N, f"""
<span class="kick" style="margin-top:6px">TRIP RULES · SIGNED BY ME</span>
{checklist([("1", "20–30k steps. Every day.", "من عشرين لتلاتين ألف خطوة في اليوم"),
            ("2", "Eat healthy-ish.", "أكل صحي… تقريباً"),
            ("3", "No smoking. Not one.", "ممنوع التدخين، ولا واحدة")])}
<p class="p" style="font-size:34px">Gym? Martial arts? Nah. I'm learning Eskista.</p>
"""),
        f(5, N, g['word_card']("እስክስታ", "eskista", "= the Ethiopian shoulder dance.<br>My shoulders have no idea what's coming.",
                               "يعني: رقصة الكتوف الإثيوبية. كتوفي ما عارفة الجاياها")),
        f(6, N, g['last_slide'](
            "Day 3, a whole day of walking. Still not one cigarette.",
            "تالت يوم، مشي طول اليوم… ولسه ولا سيجارة",
            "Gym, martial arts or a dance class: which one would you pick?",
            "جيم ولا فنون قتالية ولا رقص؟ تختار شنو؟"), last=True),
    ]


# ------------------------------------------------------------------ Day 04
def day04(g):
    N = 8; f, pp, q = g['frame'], g['print_photo'], g['quote']
    return [
        g['cover'](N),
        f(2, N, f"""
<span class="kick" style="margin-top:6px">STEP 1 · THE ORDER</span>
<h1 class="h" style="font-size:66px">Menu in a language I can't read. So I pointed at a line.</h1>
<div style="background:#FBF7EE;border:3px solid #2A1A12;padding:30px 36px;display:flex;justify-content:space-between;align-items:center">
<span class="mono" style="font-size:30px">line 4 · ??????</span><span class="mono" style="font-size:30px;font-weight:700">300 birr</span>
</div>
{q("طلبتها لكن ما أعرف شكلها كيف، ممكن تجيب لي صورة؟", "then I asked my assistant what I had just ordered.")}
"""),
        f(3, N, f"""
<span class="kick" style="margin-top:6px">STEP 2 · THE REVEAL</span>
{pp("p1.jpg", "enkulal firfir · eggs + injera", 620, 720, -2, "50% 45%")}
<h1 class="h">Eggs and injera. A win, honestly.</h1>
<div class="ar" lang="ar" dir="rtl" style="font-size:36px;line-height:1.5">طلعت بيض بالإنجيرا… واختيار موفق صراحة</div>
"""),
        f(4, N, f"""
<span class="kick" style="margin-top:6px">COFFEE, BUT MAKE IT A TRAY</span>
{pp("p2.jpg", "yirgacheffe origin · served like a ceremony", 620, 660, 2, "50% 50%")}
<h1 class="h">Ordered a coffee. Got a whole setup.</h1>
"""),
        f(5, N, f"""
<span class="kick" style="margin-top:6px">AND THEN · THE POUR</span>
{pp("p3.jpg", "the jebena · straight to the cup", 600, 760, -2, "50% 50%")}
<div class="ar" lang="ar" dir="rtl" style="font-size:36px;line-height:1.5">القهوة هنا ما بتشربها بس… بتحضر عرض كامل</div>
"""),
        f(6, N, f"""
<span class="kick" style="margin-top:6px">THE BARBER HUNT</span>
<div class="am" lang="am" style="font-size:96px;font-weight:700;line-height:1.1">ጸጉር ቤት የት ነው?</div>
<div class="mono" style="font-size:32px;color:#1F6F5C">tsigur bet yet new? · where is the barbershop?</div>
<p class="p">Memorised it. Asked a stranger. He walked me there. <b>Closed.</b></p>
<p class="p">On the way out, a random barber on the road: hair + beard for <b>$1.25</b>.</p>
<div class="ar" lang="ar" dir="rtl" style="font-size:34px;line-height:1.5">وراني المكان لكن لقيتو قافل… وبعدين لقيت حلاق في الطريق: شعر ودقن بدولار وربع</div>
"""),
        f(7, N, f"""
<span class="kick" style="margin-top:6px">NIGHT OUT · 9 PM PARTY</span>
<h1 class="h" style="font-size:68px">The flyer said "party."<br>It was a <span style="color:#C8442B">school disco.</span></h1>
<div style="display:flex;gap:20px">
<div style="flex:1;background:#2A1A12;color:#EFE6D4;padding:28px 30px"><span class="mono" style="font-size:22px;color:#E2A13B">TIME INSIDE</span><div style="font-size:64px;font-weight:800">10 min</div></div>
<div style="flex:1;background:#2A1A12;color:#EFE6D4;padding:28px 30px"><span class="mono" style="font-size:22px;color:#E2A13B">AVERAGE AGE</span><div style="font-size:64px;font-weight:800">not mine</div></div>
</div>
{q("كله جينزي وشفع طلاب مدارس وجامعات… 10 دقائق وطلعت منه", "all Gen Z and students. 10 minutes and I was out.")}
<p class="p" style="font-size:32px">Ended up on a lively street that felt like Bangla Road in Phuket. Much better.</p>
"""),
        f(8, N, g['last_slide'](
            "Mystery food, a $1.25 haircut, an early exit. Still smoke-free.",
            "أكل ما معروف، حلاقة بدولار وربع، وطلعة بدري… ولسه ما دخنت",
            "Ever ordered food by just pointing at the menu?",
            "طلبت أكل بالإشارة قبل كده؟ وطلع شنو؟"), last=True),
    ]


# ------------------------------------------------------------------ Day 05
def day05(g):
    N = 6; f, q = g['frame'], g['quote']
    return [
        g['cover'](N),
        f(2, N, g['word_card']("ቡና", "bunna", "= coffee.<br>The first word you need, and the last one you forget.",
                               "يعني: قهوة. أول كلمة تحتاجها، وآخر كلمة تنساها")),
        f(3, N, f"""
<span class="kick" style="margin-top:6px">MIDDAY · GYM SCOUTING</span>
<h1 class="h">Found a gym on the map, walked over, checked the machines.</h1>
<p class="p">Thinking of staying 2–3 more weeks and living here properly. The legs are already training: 20k+ steps a day.</p>
<div class="ar" lang="ar" dir="rtl" style="font-size:36px;line-height:1.5">مشيت أشوف جيم قريب… يمكن أقعد أسبوعين تلاتة كمان</div>
"""),
        f(4, N, f"""
<span class="kick" style="margin-top:6px">NIGHT · OPEN MIC</span>
<h1 class="h" style="font-size:66px">Arrived late. Everyone performing in Amharic.</h1>
<div style="display:flex;gap:20px">
<div style="flex:1;background:#2A1A12;color:#EFE6D4;padding:28px 30px"><span class="mono" style="font-size:22px;color:#E2A13B">WORDS UNDERSTOOD</span><div style="font-size:72px;font-weight:800">0</div></div>
<div style="flex:1;background:#1F6F5C;color:#EFE6D4;padding:28px 30px"><span class="mono" style="font-size:22px;color:#F3E7CF">CLAPS GIVEN</span><div style="font-size:72px;font-weight:800">all of them</div></div>
</div>
{q("ما كنت فاهم، لكن الجو كان حلو… كنت بصفق وبشارك", "understood nothing. loved the vibe. clapped along anyway.")}
"""),
        f(5, N, f"""
<span class="kick" style="margin-top:6px">AFTER · THE WALK HOME</span>
<h1 class="h">Two juices downstairs, a nice crowd, and I bumped into a friend by chance.</h1>
<p class="p">Then walked all the way home. Well…</p>
{q("البيت… اللي هو الفندق يعني", "\"home\"… I mean the hotel. it's starting to feel like home.")}
"""),
        f(6, N, g['last_slide'](
            "Started with bunna, ended with a long walk. Not one cigarette.",
            "بديت يومي ببنّة، وختمتو بمشوار طويل… ولا سيجارة",
            "Ever enjoyed a show you didn't understand a word of?",
            "استمتعت بحاجة وإنت ما فاهم ولا كلمة؟"), last=True),
    ]


S = Path(sys.argv[1])
build({"num": "02", "date": "01·12·26", "smoke_free_day": 111, "cover_photo": "p1.jpg", "cover_pos": "50% 50%",
       "cover_en": "I ambushed a friend.", "cover_ar": "اتصلت عليها بصوت مغيّر… وهي قاعدة في نفس العمارة"},
      S / "day02", day02)
build({"num": "03", "date": "02·12·26", "smoke_free_day": 112, "cover_photo": "p1.jpg", "cover_pos": "50% 40%",
       "cover_en": "No plan. Just Addis.", "cover_ar": "أنا ما سائح… أنا ساكن هنا (مؤقتاً)"},
      S / "day03", day03)
build({"num": "04", "date": "03·12·26", "smoke_free_day": 113, "cover_photo": "p1.jpg", "cover_pos": "50% 45%",
       "cover_en": "I ordered by pointing.", "cover_ar": "طلبت بالإشارة… وربنا ستر"},
      S / "day04", day04)
build({"num": "05", "date": "04·12·26", "smoke_free_day": 114, "cover_photo": "p1.jpg", "cover_pos": "50% 50%",
       "cover_en": "Bunna first. Always.", "cover_ar": "البنّة أول… وبعدين أي حاجة تانية"},
      S / "day05", day05)
