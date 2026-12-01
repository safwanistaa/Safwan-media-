"""Marketing Class lesson builder (Lesson 01 = reference example).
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
LESSON = "LESSON 07"; TOPIC = "THE FUNNEL"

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

# 2 what is it — funnel diagram
stages = [("TOP", "Stranger → knows you", "Awareness", "يعرفك", 100),
          ("MIDDLE", "Knows you → trusts you", "Consideration", "يثق فيك", 80),
          ("BOTTOM", "Trusts you → buys", "Decision", "يشتري منك", 60)]
fun = ""
for k, (lvl, en, nm, a, w) in enumerate(stages):
    bg = [PAPER, "#EBDDC6", MAROON][k]; fg = CREAM if k == 2 else INK; bd = MAROON if k == 2 else RULE
    fun += f'''<div style="align-self:center;width:{w}%;box-sizing:border-box;background:{bg};color:{fg};border:2px solid {bd};border-radius:22px;padding:24px 30px;display:flex;flex-direction:column;gap:6px">
<div style="display:flex;justify-content:space-between;align-items:baseline;gap:16px"><span style="font-weight:800;font-size:22px;letter-spacing:0.18em;color:{CREAM if k == 2 else GOLD}">{lvl} · {nm.upper()}</span><span lang="ar" dir="rtl" style="{AR}font-size:30px;font-weight:700">{a}</span></div>
<span style="font-size:36px;font-weight:800">{en}</span></div>'''
s2 = f'''
{h("The funnel = the journey from <i style='color:" + MAROON + "'>stranger</i> to customer.", 64)}
<div style="display:flex;flex-direction:column;gap:14px">{fun}</div>
<div style="font-size:30px;color:{MUTED};line-height:1.4">Lots of people enter at the top, fewer reach the bottom. That's normal. Your job is to move people down, one stage at a time.</div>
{ar("مافي زول بشتري منك من أول مرة يشوفك فيها.", 34, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
def mini(label, inner):
    return f'<div style="border:2px solid {RULE};border-radius:16px;padding:14px 16px;display:flex;flex-direction:column;gap:8px"><span style="font-size:16px;font-weight:800;letter-spacing:0.16em;color:{GOLD}">{label}</span>{inner}</div>'
cup = f'<svg width="70" height="70" viewBox="0 0 70 70" fill="none"><path d="M14 24h34v18c0 10-8 18-17 18s-17-8-17-18z" fill="{MAROON}"/><path d="M48 30h5a7 7 0 010 14h-5" stroke="{MAROON}" stroke-width="5"/><path d="M24 8c-3 4 3 6 0 10M34 8c-3 4 3 6 0 10" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/></svg>'
stars = f'<span style="color:{GOLD};font-size:24px;letter-spacing:2px">&#9733;&#9733;&#9733;&#9733;&#9733;</span>'
phone = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:24px 18px 24px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:12px">
{mini("REEL", f'<div style="display:flex;gap:14px;align-items:center"><div style="width:84px;height:84px;border-radius:12px;background:#EFE6D6;display:flex;align-items:center;justify-content:center;flex:none">{cup}</div><span style="font-size:22px;font-weight:700;line-height:1.3">New café just opened near you</span></div>')}
{mini("PROFILE", f'<div style="display:flex;flex-direction:column;gap:4px">{stars}<span style="font-size:20px;font-weight:600;line-height:1.3">“Best karak in the area, staff so kind”</span><span style="font-size:17px;color:{MUTED}">Menu · Reviews · Location</span></div>')}
{mini("STORY", f'<div style="display:flex;flex-direction:column;gap:10px"><span style="font-size:22px;font-weight:700;line-height:1.3">Free cookie with your first coffee. This week only.</span><span style="background:{MAROON};color:{CREAM};text-align:center;border-radius:10px;padding:10px;font-size:19px;font-weight:800">Get directions</span></div>')}
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 26, 600, MUTED)}</div>'
s3 = f"""
{h("You've walked down a funnel <i style='color:" + MAROON + "'>this week.</i>", 64)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:22px">
{step("DAY 1 · TOP", "A Reel shows you a new café near home. Never heard of it.", "شفت ريل لكافيه جديد قريب منك")}
{step("DAY 3 · MIDDLE", "You check their page, read the reviews, look at the menu.", "دخلت الصفحة وقريت الريفيوز")}
{step("DAY 6 · BOTTOM", "A story says “free cookie this week”. You go.", "لقيت العرض… ومشيت طوالي")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example numbers):</b> the café's Reel reaches 10,000 people → 600 visit the profile → 90 save the menu → 40 come in with the offer.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 what to post at each stage
def scard(n, title, goal, posts, ex, a, hi=False):
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK; mu = "#EFE4D2" if hi else MUTED
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;background:{bg};color:{fg};border:2px solid {MAROON if hi else RULE};border-radius:22px;padding:24px 28px">{num(n) if not hi else f'<span style="width:64px;height:64px;border-radius:50%;background:{CREAM};color:{MAROON};{SERIF}font-weight:800;font-size:34px;display:flex;align-items:center;justify-content:center;flex:none">{n}</span>'}
<div style="flex:1;display:flex;flex-direction:column;gap:6px"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:12px"><span style="font-size:34px;font-weight:800">{title}</span><span lang="ar" dir="rtl" style="{AR}font-size:27px;font-weight:700;color:{CREAM if hi else MAROON}">{a}</span></div>
<span style="font-size:26px;font-weight:700;color:{"#D9B26A" if hi else GOLD}">Goal: {goal}</span>
<span style="font-size:26px;line-height:1.35">{posts}</span>
<span style="font-size:24px;color:{mu};line-height:1.35;font-style:italic">e.g. {ex}</span></div></div>'''
s4 = f'''
{h("What to post at each stage", 70)}
<div style="display:flex;flex-direction:column;gap:16px">
{scard(1, "Top: get noticed", "reach new people", "Tips, trends, relatable Reels, before/after", "a salon posts “3 mistakes that dry out your hair”", "خلي ناس جديدة تعرفك")}
{scard(2, "Middle: earn trust", "make them believe you", "Reviews, behind the scenes, FAQs, how it works", "the salon shares a client's honest review", "ورّيهم إنك قدر الكلام")}
{scard(3, "Bottom: ask for the sale", "make buying easy, now", "Offer, deadline, price, one clear button", "“Book this week, free hair mask. Link in bio.”", "سهّل ليهم الشراء هسي", True)}
</div>
'''
page(4, "STEP 1 · CONTENT", s4)

# 5 what to measure
rows = [("Top", "Reach, views, new followers", "Are new people seeing me?"),
        ("Middle", "Saves, profile visits, DMs, link clicks", "Are they interested?"),
        ("Bottom", "Orders, bookings, cost per sale", "Are they buying?")]
tbl = ""
for st, m, q in rows:
    tbl += f'<div style="display:grid;grid-template-columns:200px 1fr;border-top:2px solid {RULE}"><div style="padding:28px 20px 28px 0;{SERIF}font-size:44px;font-weight:800;color:{MAROON}">{st}</div><div style="padding:28px 0;display:flex;flex-direction:column;gap:6px"><span style="font-size:33px;font-weight:700;line-height:1.3">{m}</span><span style="font-size:27px;color:{MUTED}">{q}</span></div></div>'
s5 = f'''
{h("Judge each post by <i style='color:" + MAROON + "'>its own</i> number", 68)}
<div style="display:grid;grid-template-columns:200px 1fr;font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}"><span>STAGE</span><span>WATCH THIS NUMBER</span></div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{tbl}</div>
<div style="font-size:30px;color:{MUTED};line-height:1.4">A Top Reel with 50,000 views and zero sales did its job. A Bottom offer post with 300 views and 12 orders did too.</div>
{ar("كل مرحلة ليها رقم بتاعها. ما تحاسب الريل بالمبيعات.", 34, 700, MAROON)}
'''
page(5, "STEP 2 · MEASURE", s5)

# 6 a week of posts (example plan)
week = [("SUN", "Top", "Reel: “how to make your oud last all day”"),
        ("MON", "Middle", "Customer review + photo of their order"),
        ("TUE", "Top", "Trend Reel: guessing scents with friends"),
        ("WED", "Middle", "Behind the scenes: how we pack your order"),
        ("THU", "Bottom", "Weekend offer: gift box, ends Saturday"),
        ("FRI", "Top", "Carousel: which scent fits your style?"),
        ("SAT", "Bottom", "Story: “last day, order on WhatsApp”")]
col = {"Top": ("#EBDDC6", INK), "Middle": (GOLD, CREAM), "Bottom": (MAROON, CREAM)}
wk = ""
for d, s, t in week:
    bg, fg = col[s]
    wk += f'<div style="display:grid;grid-template-columns:90px 150px 1fr;align-items:center;gap:18px;padding:16px 0;border-top:2px solid {RULE}"><span style="font-weight:800;font-size:24px;letter-spacing:0.14em;color:{MUTED}">{d}</span><span style="background:{bg};color:{fg};border-radius:10px;padding:8px 0;text-align:center;font-size:23px;font-weight:800">{s}</span><span style="font-size:28px;font-weight:600;line-height:1.3">{t}</span></div>'
s6 = f'''
{h("A week for a perfume shop", 70)}
<div style="font-size:28px;color:{MUTED};line-height:1.4">Example plan: 3 Top, 2 Middle, 2 Bottom. A starting mix, not a rule.</div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{wk}</div>
{ar("ما تبيع كل يوم… وما تنسى تبيع.", 36, 700, MAROON)}
'''
page(6, "STEP 3 · PLAN", s6)

# 7 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:20px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s7 = f'''
{h("4 funnel mistakes", 80)}
<div style="display:flex;flex-direction:column">
{mis("“Buy now” to people who just met you", "warm them up first with useful, trust-building posts")}
{mis("Going viral, but never asking for the sale", "every week, give people a clear way to buy")}
{mis("Judging a Top Reel by sales", "judge each post by its stage's number")}
{mis("A leaky middle: DMs left on “seen”", "reply fast and follow up (Lesson 04)")}
</div>
{ar("الفيديو الانتشر ما بجيب قروش لو الزول ما عارف يشتري كيف.", 33, 700, MAROON)}
'''
page(7, "AVOID THIS", s7)

# 8 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s8 = f'''
{h("Your funnel checklist", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:28px">
{ck("Label every post: Top, Middle or Bottom")}
{ck("At least one post per stage every week")}
{ck("Reviews &amp; FAQs ready for the middle")}
{ck("One clear offer + one button at the bottom")}
{ck("Reply to every DM the same day")}
{ck("Check each stage's number weekly")}
</div>
{ar("اعمل سكرينشوت ورتّب بوستات الأسبوع الجاي.", 38, 700, MAROON)}
'''
page(8, "SCREENSHOT THIS", s8)

# 9 CTA
s9 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your next content plan</span>
<span>2. <b>Send</b> it to someone with a small business</span>
<span>3. <b>Follow</b> for Lesson 08 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 08 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(9, "NEW LESSON EVERY DAY", s9, last=True)

print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="07", topic="The Funnel", tag="STRATEGY", hook="Strangers don't buy. Here's how to change that.",
             ar_topic="قمع التسويق", ar_hook="ما بعرفك؟ ما بشتري منك.")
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
