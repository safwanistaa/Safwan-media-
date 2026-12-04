"""Marketing Class lesson builder (Lesson 09: Content Pillars).
Usage: python3 -I build_lessonNN.py <slides_dir>   then copy assets/photos/02-arms-crossed.jpg to <slides_dir>/photo.jpg and render with tools/render_dc.py.
To make a new lesson: copy this file, change LESSON/TOPIC/N and the COVER dict, rewrite the inner slides (2..N-1).
Do NOT change page(), cover(), the palette, fonts or the last-slide CTA structure: the series look must stay identical.
"""
import sys
from pathlib import Path
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
N = 9
CREAM = "#F6F1E7"; PAPER = "#FBF8F2"; MAROON = "#6B1E2E"; GOLD = "#8C6420"; INK = "#1E1A17"; MUTED = "#6A6158"; RULE = "#DDD2C0"
AR = "font-family:'IBM Plex Sans Arabic',sans-serif;"
SERIF = "font-family:'Playfair Display',serif;font-variant-numeric:lining-nums;"
LESSON = "LESSON 09"; TOPIC = "CONTENT PILLARS"

def ar(t, size=36, w=600, c=INK, extra=""):
    return f'<div lang="ar" dir="rtl" style="{AR}font-weight:{w};font-size:{size}px;line-height:1.55;text-align:right;color:{c};{extra}">{t}</div>'

ARROW = f'<svg aria-hidden="true" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>'
BOOKMARK = f'<svg aria-hidden="true" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="{GOLD}" stroke-width="2.2" stroke-linejoin="round"><path d="M6 3h12v18l-6-4-6 4z"/></svg>'

def page(i, kicker, body, last=False):
    right = (f'<span style="display:flex;align-items:center;gap:12px;font-size:24px;font-weight:700;color:{MAROON};letter-spacing:0.04em">Swipe {ARROW}</span>'
             if not last else f'<span style="display:flex;align-items:center;gap:10px;font-size:24px;font-weight:700;color:{GOLD}">{BOOKMARK} Save for later</span>')
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Marketing class {LESSON} slide {i}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width:1080px;height:1350px;box-sizing:border-box;padding:0;background:{CREAM};display:flex;flex-direction:column;font-family:Inter,sans-serif;color:{INK}">
<div style="height:14px;background:{MAROON}"></div>
<div style="flex:1;display:flex;flex-direction:column;padding:56px 80px 56px">
<div style="display:flex;justify-content:space-between;align-items:center">
<span style="display:flex;align-items:center;gap:16px"><span style="background:{MAROON};color:{CREAM};font-weight:800;font-size:22px;letter-spacing:0.14em;padding:10px 18px;border-radius:8px">MARKETING CLASS</span><span style="font-weight:700;font-size:22px;letter-spacing:0.14em;color:{GOLD}">{LESSON} · {TOPIC}</span></span>
<span style="font-weight:700;font-size:24px;color:{MUTED};letter-spacing:0.08em">{i:02d} / {N:02d}</span>
</div>
<div style="margin-top:44px;font-weight:800;font-size:24px;letter-spacing:0.2em;color:{GOLD}">{kicker}</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:30px;min-height:0">
{body}
</div>
<div style="display:flex;justify-content:space-between;align-items:center;padding-top:24px;border-top:2px solid {RULE}">
<span style="font-size:24px;font-weight:600;color:{MUTED}">@safwanistaa · Save &amp; share with a marketer</span>
{right}
</div>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
    (OUT / f"Slide{i:02d}.dc.html").write_text(html, encoding="utf-8")

def h(t, size=84):
    return f'<div style="{SERIF}font-weight:800;font-size:{size}px;line-height:1.05;letter-spacing:-0.01em">{t}</div>'

def num(n):
    return f'<span style="width:64px;height:64px;border-radius:50%;background:{MAROON};color:{CREAM};{SERIF}font-weight:800;font-size:34px;display:flex;align-items:center;justify-content:center;flex:none">{n}</span>'

# 2 what is it — roof + pillars diagram
def pillar(name, sub, a):
    return f'''<div style="flex:1;display:flex;flex-direction:column;align-items:stretch">
<div style="height:22px;background:{GOLD};border-radius:6px 6px 0 0;margin:0 -6px"></div>
<div style="background:{PAPER};border:2px solid {RULE};border-top:none;padding:26px 14px 24px;display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center;height:270px;box-sizing:border-box">
<span style="font-size:32px;font-weight:800;color:{MAROON}">{name}</span>
<span style="font-size:24px;color:{MUTED};line-height:1.3">{sub}</span>
<span lang="ar" dir="rtl" style="{AR}font-size:25px;font-weight:600;color:{INK};margin-top:auto">{a}</span>
</div></div>'''
s2 = f'''
{h("Content pillars = the 3–5 topics your account is <i style='color:" + MAROON + "'>known for.</i>", 64)}
<div style="display:flex;flex-direction:column">
<div style="background:{MAROON};color:{CREAM};border-radius:20px 20px 6px 6px;padding:22px 30px;text-align:center;display:flex;justify-content:center;align-items:center;gap:26px"><span style="{SERIF}font-weight:800;font-size:42px">Your brand</span><span lang="ar" dir="rtl" style="{AR}font-size:32px;font-weight:600;opacity:0.9">البراند حقك</span></div>
<div style="display:flex;gap:22px;padding:0 24px">
{pillar("Teach", "tips that help", "علّم")}
{pillar("Show", "behind the scenes", "ورّي الكواليس")}
{pillar("Prove", "reviews &amp; results", "أثبت")}
{pillar("Offer", "what to buy &amp; how", "اعرض")}
</div>
<div style="height:16px;background:{INK};border-radius:4px"></div>
</div>
<div style="font-size:30px;color:{MUTED};line-height:1.4">Every post you make sits under one pillar. If an idea fits none of them, you don't post it. That's how people learn what you're about.</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE — profile grid on a phone
tiles = [("TIP", "3 ways to keep bread soft", MAROON, CREAM), ("BEHIND", "5 AM: the oven", "#EFE6D6", INK), ("REVIEW", "“best kunafa”", GOLD, CREAM),
         ("FRIDAY BOX", "orders open", INK, CREAM), ("TIP", "freeze it right", MAROON, CREAM), ("BEHIND", "meet the baker", "#EFE6D6", INK)]
grid = "".join(f'<div style="aspect-ratio:1/1;background:{bg};color:{fg};border-radius:8px;padding:10px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between"><span style="font-size:14px;font-weight:800;letter-spacing:0.1em;opacity:0.85">{t}</span><span style="font-size:17px;font-weight:700;line-height:1.2">{d}</span></div>' for t, d, bg, fg in tiles)
phone = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:24px 18px 26px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:14px">
<div style="display:flex;align-items:center;gap:14px;padding:0 6px"><span style="width:62px;height:62px;border-radius:50%;background:{GOLD};border:3px solid {MAROON};box-sizing:border-box"></span><div style="display:flex;flex-direction:column"><span style="font-size:22px;font-weight:800">home.bakery</span><span style="font-size:17px;color:{MUTED}">Fresh bread &amp; sweets · DM to order</span></div></div>
<div style="margin:0 6px;border:2px solid {RULE};border-radius:10px;text-align:center;padding:8px;font-size:18px;font-weight:700;color:{MAROON}">Following</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px">{grid}</div>
</div>"""
def step(lbl, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{lbl}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("Why you keep watching <i style='color:" + MAROON + "'>some accounts.</i>", 64)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("THE ONE YOU KEEP", "A home bakery: a tip, a behind-the-oven clip, a happy customer, then Friday's box. You know what's coming, so you watch.", "عارف بنزّلوا شنو، فبتتابعهم")}
{step("THE ONE YOU FORGET", "Another shop: a meme, a random sale, then silence for 2 weeks. You forget it exists.", "بوست من هنا وبوست من هناك… ونسيتهم")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example numbers):</b> a café posts 6 times a month, whenever it has an idea. With 4 pillars it plans 16 posts in one sitting, and regulars start asking “is the Friday box open?”</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 the 4 pillars with everyday examples
def pcard(n, title, en, ex, a):
    return f'''<div style="display:flex;gap:26px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:22px 30px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:20px"><span style="font-size:36px;font-weight:800">{title}</span><span lang="ar" dir="rtl" style="{AR}font-size:28px;font-weight:600;color:{MAROON}">{a}</span></div>
<span style="font-size:27px;color:{INK};line-height:1.35">{en}</span>
<span style="font-size:26px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">e.g.</b> {ex}</span></div></div>'''
s4 = f'''
{h("Start with these 4 pillars", 70)}
<div style="display:flex;flex-direction:column;gap:16px">
{pcard(1, "Teach", "Answer what customers always ask.", "a salon: “3 ways to make your blow-dry last”", "علّم الناس")}
{pcard(2, "Show", "The people, the process, the place.", "a café: the first bread out of the oven at 6 AM", "ورّيهم الشغل من جوة")}
{pcard(3, "Prove", "Reviews, before/after, real customers.", "an abaya store: a customer wearing it at a wedding", "خلي الزبائن يتكلموا")}
{pcard(4, "Offer", "The product, the price, how to order.", "a perfume shop: new oud, price, “DM to order”", "قول ليهم يشتروا كيف")}
</div>
'''
page(4, "STEP 1 · CHOOSE", s4)

# 5 make them yours — table shop vs personal brand
rows = [("Teach", "How to make a scent last all day", "Simple home workouts in 10 min"),
        ("Show", "Mixing a new blend in the shop", "My own training day, honest"),
        ("Prove", "Customer review screenshot", "A client's 3-month progress (with permission)"),
        ("Offer", "Gift box price + how to order", "Coaching spots open this month")]
tbl = ""
for p_, a_, b_ in rows:
    tbl += f'<div style="display:grid;grid-template-columns:170px 1fr 1fr;gap:22px;border-top:2px solid {RULE};padding:24px 0"><div style="font-size:30px;font-weight:800;color:{MAROON}">{p_}</div><div style="font-size:28px;font-weight:500;line-height:1.35">{a_}</div><div style="font-size:28px;font-weight:500;line-height:1.35">{b_}</div></div>'
s5 = f'''
{h("Same pillars, <i style='color:" + MAROON + "'>your</i> words", 72)}
<div style="display:grid;grid-template-columns:170px 1fr 1fr;gap:22px;font-size:22px;font-weight:800;letter-spacing:0.14em;color:{GOLD}"><span>PILLAR</span><span>PERFUME SHOP</span><span>FITNESS COACH</span></div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{tbl}</div>
<div style="font-size:29px;color:{MUTED};line-height:1.4">Not sure what to teach? Check your DMs. The questions people ask you every week are your Teach pillar.</div>
{ar("الأسئلة البتجيك في الخاص كل أسبوع، ديك هي البوستات الجاية.", 34, 700, MAROON)}
'''
page(5, "STEP 2 · MAKE THEM YOURS", s5)

# 6 plan the week + idea bank
days = [("MON", "Teach", MAROON, CREAM), ("TUE", "", PAPER, MUTED), ("WED", "Show", GOLD, CREAM), ("THU", "", PAPER, MUTED),
        ("FRI", "Prove", INK, CREAM), ("SAT", "Offer", MAROON, CREAM), ("SUN", "", PAPER, MUTED)]
week = "".join(f'<div style="flex:1;display:flex;flex-direction:column;gap:10px;align-items:center"><span style="font-size:22px;font-weight:800;letter-spacing:0.12em;color:{MUTED}">{d}</span><div style="width:100%;height:120px;border-radius:16px;background:{bg};border:2px solid {RULE};box-sizing:border-box;display:flex;align-items:center;justify-content:center;color:{fg};font-size:24px;font-weight:800">{p or "rest"}</div></div>' for d, p, bg, fg in days)
s6 = f'''
{h("Turn pillars into a week", 74)}
<div style="display:flex;gap:12px">{week}</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4"><b style="color:{GOLD}">e.g. a salon:</b> Mon “how to keep your colour fresh” · Wed a day at the salon · Fri a client's before/after · Sat “weekend slots open, book on WhatsApp”</div>
<div style="display:flex;gap:24px">
<div style="flex:1;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:26px 28px;display:flex;flex-direction:column;gap:8px"><span style="{SERIF}font-weight:800;font-size:56px;color:{MAROON}">3 : 1</span><span style="font-size:28px;line-height:1.35">Rule of thumb: about 3 helpful posts for every 1 selling post.</span></div>
<div style="flex:1;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:26px 28px;display:flex;flex-direction:column;gap:8px"><span style="{SERIF}font-weight:800;font-size:56px;color:{MAROON}">4 × 10</span><span style="font-size:28px;line-height:1.35">Write 10 ideas under each pillar. That's 40 posts ready.</span></div>
</div>
{ar("ما تقعد كل يوم تفكر. اكتب الأفكار مرة واحدة ونزّل براحتك.", 34, 700, MAROON)}
'''
page(6, "STEP 3 · PLAN", s6)

# 7 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:35px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s7 = f'''
{h("4 mistakes that make you forgettable", 70)}
<div style="display:flex;flex-direction:column">
{mis("10 pillars, so really none", "stick to 3–5 you can keep up for months")}
{mis("Only the Offer pillar", "people follow for value; sell about 1 post in 4")}
{mis("Pillars about you, not them", "ask “what does my follower get from this?”")}
{mis("Same template every single time", "rotate Reels, carousels and Stories inside each pillar")}
</div>
{ar("لو كل بوست بيع، الزول بعمل ليك أنفولو.", 36, 700, MAROON)}
'''
page(7, "AVOID THIS", s7)

# 8 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:35px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s8 = f'''
{h("Your pillar checklist", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:44px 44px;display:flex;flex-direction:column;gap:30px">
{ck("Pick 3–5 pillars, name each in 1–2 words")}
{ck("Each one helps or interests your follower")}
{ck("Teach pillar = questions from your DMs")}
{ck("Write 10 ideas under each pillar")}
{ck("Give each pillar a day in your week")}
{ck("Idea fits no pillar? Skip it")}
</div>
{ar("اعمل سكرينشوت واكتب أعمدتك الليلة.", 40, 700, MAROON)}
'''
page(8, "SCREENSHOT THIS", s8)

# 9 CTA
s9 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your next content plan</span>
<span>2. <b>Send</b> it to a friend with no post ideas</span>
<span>3. <b>Follow</b> for Lesson 10 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 10 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(9, "NEW LESSON EVERY DAY", s9, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="09", topic="Content Pillars", tag="ORGANIC CONTENT", hook="Never ask “what do I post today?” again.",
             ar_topic="أعمدة المحتوى", ar_hook="تاني ما تسأل: أنزّل شنو الليلة؟")
def cover(c):
    lw = max(len(w) for w in c["topic"].split())
    fs = max(64, min(100, int(980 / lw)))
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Marketing class lesson {c["num"]} cover</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width:1080px;height:1350px;box-sizing:border-box;background:{MAROON};position:relative;overflow:hidden;font-family:Inter,sans-serif;color:{CREAM}">
<div style="position:absolute;right:-60px;bottom:0;width:560px;height:760px;border-radius:280px 280px 0 0;overflow:hidden;background:#2A0E14;border:6px solid {GOLD};border-bottom:none"><img src="photo.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 15%"></div>
<div style="position:absolute;left:0;right:0;top:0;padding:60px 80px 0;display:flex;justify-content:space-between;align-items:center">
<span style="background:{CREAM};color:{MAROON};font-weight:800;font-size:30px;letter-spacing:0.16em;padding:14px 24px;border-radius:10px">MARKETING CLASS</span>
<span style="font-weight:700;font-size:24px;color:#E7D9C2;letter-spacing:0.08em">01 / {N:02d}</span>
</div>
<div style="position:absolute;left:80px;top:180px;width:560px;display:flex;flex-direction:column;gap:6px">
<span style="font-weight:800;font-size:28px;letter-spacing:0.24em;color:#D9B26A">LESSON</span>
<span style="{SERIF}font-weight:800;font-size:300px;line-height:0.85;color:#D9B26A;letter-spacing:-0.02em">{c["num"]}</span>
</div>
<div style="position:absolute;left:80px;top:560px;width:500px;display:flex;flex-direction:column;gap:22px">
<span style="align-self:flex-start;border:2px solid #D9B26A;color:#D9B26A;font-weight:800;font-size:24px;letter-spacing:0.18em;padding:8px 16px;border-radius:8px">{c["tag"]}</span>
<span style="{SERIF}font-weight:800;font-style:italic;font-size:{fs}px;line-height:1.02;width:500px">{c["topic"]}</span>
<span lang="ar" dir="rtl" style="{AR}font-weight:700;font-size:56px;line-height:1.3;text-align:right;width:500px">{c["ar_topic"]}</span>
<span style="font-size:36px;font-weight:600;line-height:1.35;color:#EFE4D2;width:500px">{c["hook"]}</span>
<span lang="ar" dir="rtl" style="{AR}font-weight:600;font-size:34px;line-height:1.5;color:#EFE4D2;text-align:right;width:500px">{c["ar_hook"]}</span>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:110px;background:{CREAM};color:{MAROON};display:flex;justify-content:space-between;align-items:center;padding:0 80px;box-sizing:border-box">
<span style="font-size:26px;font-weight:700">@safwanistaa · a new lesson every day</span>
<span style="display:flex;align-items:center;gap:12px;font-size:26px;font-weight:800">Swipe {ARROW}</span>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
    (OUT / "Slide01.dc.html").write_text(html, encoding="utf-8")
cover(COVER)
