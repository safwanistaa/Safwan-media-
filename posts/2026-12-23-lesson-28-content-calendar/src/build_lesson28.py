"""Marketing Class lesson builder (Lesson 01 = reference example).
Usage: python3 -I build_lessonNN.py <slides_dir>   then copy assets/photos/02-arms-crossed.jpg to <slides_dir>/photo.jpg and render with tools/render_dc.py.
To make a new lesson: copy this file, change LESSON/TOPIC/N and the COVER dict, rewrite the inner slides (2..N-1).
Do NOT change page(), cover(), the palette, fonts or the last-slide CTA structure: the series look must stay identical.
"""
import sys
from pathlib import Path
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
N = 10
CREAM = "#F6F1E7"; PAPER = "#FBF8F2"; MAROON = "#6B1E2E"; GOLD = "#8C6420"; INK = "#1E1A17"; MUTED = "#6A6158"; RULE = "#DDD2C0"
AR = "font-family:'IBM Plex Sans Arabic',sans-serif;"
SERIF = "font-family:'Playfair Display',serif;font-variant-numeric:lining-nums;"
LESSON = "LESSON 28"; TOPIC = "CONTENT CALENDAR"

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

# 2 WHAT IT IS — one page plan
plan = [("SUN", "Tip: how to style one abaya 3 ways", "Teach"), ("TUE", "Behind the scenes: new fabric arrives", "Show"), ("THU", "Customer review + photo", "Prove"), ("SAT", "Weekend offer: free sheila with any abaya", "Offer")]
prow = ""
for d, w, g in plan:
    prow += f'<div style="display:grid;grid-template-columns:110px 1fr 150px;align-items:center;border-top:2px solid {RULE};padding:22px 0"><span style="{SERIF}font-weight:800;font-size:36px;color:{MAROON}">{d}</span><span style="font-size:31px;font-weight:600;line-height:1.3;padding-right:16px">{w}</span><span style="justify-self:end;background:{MAROON};color:{CREAM};font-size:22px;font-weight:800;letter-spacing:0.1em;padding:8px 14px;border-radius:8px">{g.upper()}</span></div>'
s2 = f'''
{h("A content calendar = <i style='color:" + MAROON + "'>what</i> you post, <i style='color:" + MAROON + "'>when</i>, and <i style='color:" + MAROON + "'>why</i>. On one page.", 62)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:24px 34px 8px">
<div style="display:grid;grid-template-columns:110px 1fr 150px;font-size:22px;font-weight:800;letter-spacing:0.16em;color:{GOLD};padding-bottom:14px"><span>DAY</span><span>WHAT</span><span style="justify-self:end">WHY</span></div>
{prow}
</div>
<div style="font-size:30px;color:{MUTED};line-height:1.4">Example week for an abaya store. No fancy app needed: a notebook, a phone note or a simple sheet works.</div>
{ar("بدل ما تصحى كل يوم تقول: أنزّل شنو؟ الخطة جاهزة قدامك.", 34, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE — notifications every Thursday
def notif(when):
    return f'''<div style="background:#F3EEE5;border-radius:18px;padding:14px 16px;display:flex;gap:12px;align-items:flex-start">
<span style="width:40px;height:40px;border-radius:50%;background:{GOLD};flex:none"></span>
<div style="flex:1;display:flex;flex-direction:column;gap:2px"><div style="display:flex;justify-content:space-between"><span style="font-size:19px;font-weight:800">corner.café</span><span style="font-size:16px;color:{MUTED}">{when}</span></div>
<span style="font-size:19px;font-weight:600;line-height:1.3">New post: Friday breakfast menu is back</span></div></div>'''
phone = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:26px 18px 28px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:12px">
<div style="text-align:center;{SERIF}font-weight:800;font-size:56px;line-height:1">8:00</div>
<div style="text-align:center;font-size:19px;font-weight:600;color:{MUTED};margin-bottom:6px">Thursday</div>
{notif("3 wks ago")}
{notif("2 wks ago")}
{notif("last week")}
{notif("now")}
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("You already know a shop that plans. <i style='color:" + MAROON + "'>You wait for its posts.</i>", 60)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:24px">
{step("CAFÉ A", "Every Thursday at 8 PM: the Friday breakfast post. You started planning your Friday around it.", "كل خميس نفس الزمن… بقيت مستنيهو")}
{step("CAFÉ B", "Posts 5 times in one week, then nothing for a month. You forgot it exists.", "نزّل كتير وبعدين اختفى، نسيتو")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example numbers):</b> a salon posted 6 random times last month. With a calendar: 3 fixed days a week = 13 posts. Bookings from Instagram went from <b>9 to 21</b>, with the same phone and no ads.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 STEP 1 — rhythm you can keep
def tier(name, freq, who, a, hi=False):
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK; sub = "#EFE4D2" if hi else MUTED
    return f'''<div style="background:{bg};color:{fg};border:2px solid {MAROON if hi else RULE};border-radius:22px;padding:26px 32px;display:flex;flex-direction:column;gap:6px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><span style="{SERIF}font-weight:800;font-size:44px">{name}</span><span style="font-size:30px;font-weight:800">{freq}</span></div>
<span style="font-size:28px;color:{sub};line-height:1.35">{who}</span>
<div lang="ar" dir="rtl" style="{AR}font-size:27px;font-weight:600;text-align:right;color:{sub}">{a}</div></div>'''
s4 = f'''
{h("Pick a rhythm you can keep <i style='color:" + MAROON + "'>for 3 months</i>", 68)}
<div style="display:flex;flex-direction:column;gap:18px">
{tier("Starter", "3 posts a week", "Same 3 days every week (e.g. Sun, Tue, Thu). Perfect if you do it all alone.", "تلاتة بوستات في الأسبوع، نفس الأيام", True)}
{tier("Steady", "4–5 posts a week", "When you have photos ready and someone to help you film.", "أربعة لخمسة لو عندك زول بيساعدك")}
{tier("Busy shop", "3 posts + daily stories", "Stories for the small daily stuff, posts for the big moments.", "ستوري كل يوم وبوستات للحاجات الكبيرة")}
</div>
{ar("قليل ومستمر أحسن من كتير وبعدين تقيف.", 36, 700, MAROON)}
'''
page(4, "STEP 1 · RHYTHM", s4)

# 5 STEP 2 — give each day a job
jobs = [("Teach", "a quick tip", "“3 signs your perfume is fake”", "علّم"), ("Show", "behind the scenes", "“Packing 40 orders before Friday”", "ورّي"), ("Prove", "reviews &amp; results", "“She wore it to a wedding…”", "أثبت"), ("Offer", "a clear deal", "“Gift box + free delivery this weekend”", "اعرض")]
jr = ""
for k, (j, d, ex, a) in enumerate(jobs):
    jr += f'''<div style="display:flex;gap:24px;align-items:center;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:22px 28px">{num(k+1)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><div style="display:flex;align-items:baseline;gap:14px"><span style="font-size:36px;font-weight:800">{j}</span><span style="font-size:27px;color:{MUTED}">{d}</span><span lang="ar" dir="rtl" style="{AR}margin-left:auto;font-size:30px;font-weight:700;color:{MAROON}">{a}</span></div>
<span style="font-size:29px;font-weight:500;line-height:1.3">{ex}</span></div></div>'''
s5 = f'''
{h("Give every posting day a <i style='color:" + MAROON + "'>job</i>", 72)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">Same jobs every week, so you never start from a blank page. Examples from a perfume shop:</div>
<div style="display:flex;flex-direction:column;gap:16px">{jr}</div>
<div style="font-size:28px;font-weight:600;line-height:1.4"><b style="color:{GOLD}">Rule of thumb:</b> about 1 selling post for every 3 helpful ones. (The 4 jobs come from Lesson 09, Content Pillars.)</div>
'''
page(5, "STEP 2 · DAY JOBS", s5)

# 6 STEP 3 — key dates first
dates = [("Start of the month", "New month, new goals", "“January reset: 3 easy wins for your skin”"), ("Weekends", "When people go out &amp; shop", "Friday menu, weekend offer"), ("Salary week", "When people have money to spend", "Your best seller, bundles"), ("Your own events", "New stock, launches, restocks", "Teaser 3 days before + post on the day")]
dr = ""
for a_, b_, c_ in dates:
    dr += f'<div style="display:grid;grid-template-columns:300px 1fr;border-top:2px solid {RULE};padding:22px 0;gap:20px"><div style="display:flex;flex-direction:column;gap:4px"><span style="font-size:32px;font-weight:800;color:{MAROON}">{a_}</span><span style="font-size:24px;color:{MUTED}">{b_}</span></div><span style="font-size:30px;font-weight:500;line-height:1.35;align-self:center">{c_}</span></div>'
s6 = f'''
{h("Mark the dates that matter <i style='color:" + MAROON + "'>before</i> anything else", 66)}
<div style="display:grid;grid-template-columns:300px 1fr;gap:20px;font-size:22px;font-weight:800;letter-spacing:0.16em;color:{GOLD}"><span>DATE</span><span>WHAT TO POST</span></div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{dr}</div>
<div style="font-size:29px;color:{MUTED};line-height:1.4">Also add holidays and seasons in your country. Big date = one post <b style="color:{INK}">before</b> it and one <b style="color:{INK}">on</b> the day.</div>
{ar("أول حاجة علّم الأيام المهمة: الماهية، الويكند، والمناسبات.", 34, 700, MAROON)}
'''
page(6, "STEP 3 · KEY DATES", s6)

# 7 STEP 4 — 30-minute method
blocks = [("0–5 min", "Write the key dates of the month", "اكتب الأيام المهمة"), ("5–15 min", "Fill every posting day with a one-line idea", "فكرة سطر واحد لكل يوم"), ("15–25 min", "Write the first line (the hook) for each post", "اكتب أول سطر لكل بوست"), ("25–30 min", "Circle this week's posts and plan one filming afternoon", "حدد يوم واحد تصور فيهو كلو")]
br = ""
for k, (t, e, a) in enumerate(blocks):
    br += f'''<div style="display:flex;gap:26px;align-items:stretch"><div style="width:190px;flex:none;background:{MAROON};color:{CREAM};border-radius:18px;display:flex;align-items:center;justify-content:center;{SERIF}font-weight:800;font-size:34px">{t}</div>
<div style="flex:1;background:{PAPER};border:2px solid {RULE};border-radius:18px;padding:20px 26px;display:flex;flex-direction:column;gap:4px"><span style="font-size:31px;font-weight:700;line-height:1.3">{e}</span>{ar(a, 27, 600, MUTED)}</div></div>'''
s7 = f'''
{h("Plan the whole month in <i style='color:" + MAROON + "'>30 minutes</i>", 70)}
<div style="display:flex;flex-direction:column;gap:16px">{br}</div>
<div style="font-size:29px;font-weight:600;line-height:1.4"><b style="color:{GOLD}">Bonus:</b> film 3–4 posts in one afternoon. Then the busy days don't break your rhythm.</div>
'''
page(7, "STEP 4 · 30 MINUTES", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:36px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes that kill a calendar", 74)}
<div style="display:flex;flex-direction:column">
{mis("Planning 2 posts a day, quitting in week 2", "plan what you can do on your busiest week")}
{mis("Every post is “buy now”", "mix Teach, Show and Prove between offers")}
{mis("No space for surprises", "leave 1 open slot a week for news and trends")}
{mis("Plan, post, never look back", "at month end, repeat what got saves and DMs")}
</div>
{ar("الخطة ما بتنفع لو ما بتقدر تمشي عليها.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:36px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your calendar checklist", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:44px 44px;display:flex;flex-direction:column;gap:30px">
{ck("Pick posting days you can keep")}
{ck("Give each day a job")}
{ck("Mark key dates first")}
{ck("One-line idea in every slot")}
{ck("Leave 1 open slot a week")}
{ck("Review at month end, repeat winners")}
</div>
{ar("اعمل سكرينشوت وخطط يناير الليلة.", 40, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA (+ workshop line until 16 Jan 2027)
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:16px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for when you plan January</span>
<span>2. <b>Send</b> it to a friend who posts “whenever”</span>
<span>3. <b>Follow</b> for Lesson 29 tomorrow</span>
</div>
<div style="border:3px solid {GOLD};border-radius:24px;padding:20px 34px;display:flex;flex-direction:column;gap:4px">
<span style="font-size:29px;font-weight:700;line-height:1.35">Want the full picture? Join my live workshop, <b style="color:{MAROON};white-space:nowrap">Sat 16 Jan</b>.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:29px;font-weight:600;text-align:right;color:{MAROON}">ورشتي «مدخل إلى عالم التسويق»، السبت ١٦ يناير</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 29 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="28", topic="Content Calendar", tag="ORGANIC CONTENT", hook="Stop asking “what do I post today?” Plan the month in 30 minutes.",
             ar_topic="خطة المحتوى", ar_hook="بطّل تسأل: أنزّل شنو الليلة؟ خطط الشهر في نص ساعة.")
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
