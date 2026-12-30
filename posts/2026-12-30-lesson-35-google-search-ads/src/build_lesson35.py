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
LESSON = "LESSON 35"; TOPIC = "GOOGLE SEARCH ADS"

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


# 2 what is it
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:20px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
def card(title, sub, a, dark=False):
    bg = MAROON if dark else PAPER; fg = CREAM if dark else INK; sc = "#EFE4D2" if dark else MUTED
    return f'''<div style="flex:1;background:{bg};color:{fg};border:2px solid {MAROON if dark else RULE};border-radius:22px;padding:28px 30px;display:flex;flex-direction:column;gap:10px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{"#D9B26A" if dark else GOLD}">{title}</span>
<span style="font-size:31px;font-weight:600;line-height:1.35">{sub}</span>
<span lang="ar" dir="rtl" style="{AR}font-size:27px;font-weight:600;line-height:1.5;text-align:right;color:{sc}">{a}</span></div>'''

steps = [("Types what they need into Google", "كتب الداير ليهو في قوقل"), ("Sees your ad on top, marked “Sponsored”", "شاف إعلانك فوق"), ("Taps it: you pay for that click", "ضغط عليهو، وإنت بتدفع"), ("Lands on your page &amp; orders", "دخل صفحتك وطلب")]
flow = ""
for k, (e, a) in enumerate(steps):
    hi = k >= 2
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK
    flow += f'<div style="display:flex;align-items:center;gap:24px;background:{bg};color:{fg};border:2px solid {MAROON if hi else RULE};border-radius:20px;padding:18px 28px"><span style="{SERIF}font-weight:800;font-size:36px;width:40px">{k+1}</span><span style="flex:1;font-size:31px;font-weight:700">{e}</span><span lang="ar" dir="rtl" style="{AR}font-size:27px;font-weight:600;opacity:0.85">{a}</span></div>'
    if k < 3:
        flow += f'<div style="height:12px;margin-left:46px;border-left:3px dashed {GOLD}"></div>'
s2 = f'''
{h("A search ad shows up when someone types what you sell.", 62)}
<div style="display:flex;gap:20px">
{card("INSTAGRAM AD", "Interrupts people who weren't looking.", "بيقاطع زول ما كان بفتش")}
{card("SEARCH AD", "Answers people who are already looking.", "بيرد على زول بفتش هسي", True)}
</div>
<div style="display:flex;flex-direction:column">{flow}</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
phone = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:26px 20px 28px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:16px">
<div style="display:flex;align-items:center;gap:12px;border:2px solid {RULE};border-radius:30px;padding:12px 18px"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{MUTED}" stroke-width="2.6" stroke-linecap="round"><circle cx="10" cy="10" r="6"/><path d="M15 15l5 5"/></svg><span style="font-size:21px;font-weight:600">birthday cake delivery</span></div>
<div style="display:flex;flex-direction:column;gap:6px;background:#F6F1E7;border-radius:16px;padding:16px 16px">
<span style="font-size:17px;font-weight:800;color:{INK}">Sponsored</span>
<span style="font-size:18px;color:{MUTED}">homebakery.ae</span>
<span style="font-size:24px;font-weight:800;color:{MAROON};line-height:1.25">Birthday Cakes in Dubai | Same-Day Delivery</span>
<span style="font-size:18px;color:{MUTED};line-height:1.35">Order by 2 PM, get it today. Pick a design, pay on delivery.</span>
</div>
<div style="display:flex;flex-direction:column;gap:8px;padding:4px 6px;opacity:0.55">
<span style="height:14px;width:60%;background:{RULE};border-radius:7px"></span>
<span style="height:14px;width:90%;background:{RULE};border-radius:7px"></span>
<span style="height:14px;width:75%;background:{RULE};border-radius:7px"></span>
</div>
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("You've clicked one of these. <i style='color:" + MAROON + "'>Today, maybe.</i>", 64)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("FRIDAY, 6 PM", "You remember: your friend's birthday is tomorrow. No cake.", "تذكرت عيد ميلاد صاحبك بكرة، وما في تورتة")}
{step("6:02 PM", "You search, tap the first result that says “same-day”, and order.", "فتشت، ضغطت أول نتيجة، وطلبت طوالي")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;font-size:28px;font-weight:600;line-height:1.4"><b>The business side (example):</b> a home bakery spends AED 210 in a week and pays about AED 3 per click. 70 people click, 9 order a AED 180 cake = AED 1,620 in sales.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 keywords
rows = [("cake recipe", "wants to bake it", False), ("order birthday cake Dubai", "wants to buy it", True), ("what is oud", "just curious", False), ("oud perfume gift set", "ready to buy a gift", True), ("keratin at home video", "doing it herself", False), ("keratin salon near me", "booking this week", True)]
tbl = ""
for k_, why, good in rows:
    mark = (f'<span style="background:{MAROON};color:{CREAM};font-size:22px;font-weight:800;padding:6px 14px;border-radius:8px;letter-spacing:0.08em">BUY</span>' if good
            else f'<span style="border:2px solid {MUTED};color:{MUTED};font-size:22px;font-weight:800;padding:4px 12px;border-radius:8px;letter-spacing:0.08em">SKIP</span>')
    tbl += f'<div style="display:grid;grid-template-columns:450px 1fr 110px;align-items:center;border-top:2px solid {RULE};padding:16px 0"><span style="font-size:30px;font-weight:800;color:{MAROON if good else INK}">“{k_}”</span><span style="font-size:27px;color:{MUTED}">{why}</span>{mark}</div>'
s4 = f'''
{h("Pick <i style='color:" + MAROON + "'>buyer</i> words, not curious words", 66)}
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{tbl}</div>
<div style="font-size:29px;line-height:1.4"><b>Buyer signs:</b> order, price, delivery, “near me”, your area’s name, or the exact product.</div>
{ar("الكلمة البتدل إنو الزول داير يشتري، ما داير يتعلم.", 34, 700, MAROON)}
'''
page(4, "STEP 1 · KEYWORDS", s4)

# 5 match types
def mt(name, code, what, a, w):
    return f'''<div style="display:flex;flex-direction:column;gap:10px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><span style="{SERIF}font-weight:800;font-size:44px;color:{MAROON}">{name}</span><span style="font-family:monospace;font-size:30px;font-weight:700;background:{PAPER};border:2px solid {RULE};border-radius:10px;padding:6px 14px">{code}</span></div>
<div style="height:20px;background:{RULE};border-radius:10px;overflow:hidden"><div style="width:{w}%;height:100%;background:{GOLD};border-radius:10px"></div></div>
<div style="display:flex;justify-content:space-between;gap:20px;align-items:baseline"><span style="font-size:29px;font-weight:600;line-height:1.3">{what}</span><span lang="ar" dir="rtl" style="{AR}font-size:26px;font-weight:600;color:{MUTED};white-space:nowrap">{a}</span></div></div>'''
s5 = f'''
{h("3 match types = how loose Google can be", 66)}
<div style="display:flex;flex-direction:column;gap:30px">
{mt("Broad", "cake delivery", "Related searches. Widest reach, least control.", "أوسع حاجة", 100)}
{mt("Phrase", "&quot;cake delivery&quot;", "Searches that include your keyword's meaning.", "في النص", 60)}
{mt("Exact", "[cake delivery]", "Same meaning or intent. Fewest searches, most control.", "الأدق", 28)}
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:22px 30px;font-size:28px;font-weight:600;line-height:1.4"><b>Small budget?</b> Start with phrase and exact, so every dirham goes to close searches.</div>
'''
page(5, "STEP 2 · MATCH TYPES", s5)

# 6 negative keywords
chips = "".join(f'<span style="border:2px solid {MAROON};color:{MAROON};border-radius:30px;padding:10px 22px;font-size:29px;font-weight:700;text-decoration:line-through">{w}</span>' for w in ["recipe", "free", "how to make", "jobs", "course", "wholesale"])
s6 = f'''
{h("Negative keywords: words you <i style='color:" + MAROON + "'>refuse</i> to pay for", 64)}
<div style="font-size:31px;line-height:1.4">Add a word as a negative keyword and your ad won't show on searches with that term. A bakery doesn't want to pay when someone searches <b>“cake recipe”</b>.</div>
<div style="display:flex;flex-wrap:wrap;gap:14px">{chips}</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:26px 30px;display:flex;flex-direction:column;gap:8px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">EVERY WEEK, 10 MINUTES</span>
<span style="font-size:30px;font-weight:600;line-height:1.35">Open the list of real searches that showed your ad (search terms). Any search that could never buy? Add it as a negative.</span>
</div>
{ar("ما تدفع قروش في زول بفتش على وصفة.", 36, 700, MAROON)}
'''
page(6, "STEP 3 · NEGATIVES", s6)

# 7 write the ad
def hl(t):
    return f'<div style="display:flex;justify-content:space-between;align-items:center;background:#fff;border:2px solid {RULE};border-radius:14px;padding:14px 22px"><span style="font-size:30px;font-weight:700">{t}</span><span style="font-size:22px;font-weight:700;color:{MUTED}">{len(t)}/30</span></div>'
s7 = f'''
{h("Write the ad in <i style='color:" + MAROON + "'>their</i> words", 72)}
<div style="font-size:29px;line-height:1.4;color:{MUTED}">You can give up to <b style="color:{INK}">15 headlines</b> (30 characters each) and <b style="color:{INK}">4 descriptions</b> (90 characters each). Google mixes them and tests what works.</div>
<div style="display:flex;flex-direction:column;gap:12px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">BAKERY HEADLINES</span>
{hl("Birthday Cakes in Dubai")}
{hl("Same-Day Delivery")}
{hl("Order by 2 PM, Get It Today")}
</div>
<div style="display:flex;flex-direction:column;gap:10px;font-size:29px;font-weight:600;line-height:1.35">
<span>1. Repeat the words they searched</span>
<span>2. Give one true reason to pick you</span>
<span>3. Send them to <b>that product's page</b>, not your homepage</span>
</div>
{ar("أكتب زي ما الزول بفتش، وما توعد بحاجة ما بتقدر عليها.", 32, 700, MAROON)}
'''
page(7, "STEP 4 · THE AD", s7)

# 8 mistakes
s8 = f'''
{h("4 mistakes that burn your budget", 74)}
<div style="display:flex;flex-direction:column">
{mis("Broad match with no negatives", "start phrase + exact, add negatives weekly")}
{mis("Sending every click to the homepage", "link the exact product or booking page")}
{mis("50 keywords on AED 30 a day", "start with 5–10 strong buyer keywords")}
{mis("Counting clicks, not orders", "track orders and compare to your break-even (Lesson 10)")}
</div>
{ar("الضغطة ما قروش. الطلب هو القروش.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
s9 = f'''
{h("Your first search ad checklist", 74)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("Write 10 searches a buyer would type")}
{ck("Keep 5–10 buyer keywords")}
{ck("Use phrase “ ” and exact [ ] first")}
{ck("Add 5 negative keywords")}
{ck("Headlines that repeat their words")}
{ck("Link the exact product page")}
{ck("Check search terms every week")}
</div>
{ar("اعمل سكرينشوت وجرّبها بميزانية صغيرة.", 38, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA (+ workshop line until 16 Jan 2027)
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:16px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your first Google ad</span>
<span>2. <b>Send</b> it to a friend with a shop</span>
<span>3. <b>Follow</b> for Lesson 36 tomorrow</span>
</div>
<div style="border:3px solid {GOLD};border-radius:24px;padding:20px 34px;display:flex;flex-direction:column;gap:4px">
<span style="font-size:29px;font-weight:700;line-height:1.35">Know your audience before you pay for clicks. Live workshop, <b style="color:{MAROON};white-space:nowrap">Sat 16 Jan</b>.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:29px;font-weight:600;text-align:right;color:{MAROON}">ورشتي «مدخل إلى عالم التسويق»، السبت ١٦ يناير</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 36 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="35", topic="Search Ads", tag="GOOGLE ADS", hook="They're already searching. Show up.",
             ar_topic="إعلانات بحث قوقل", ar_hook="الزول بفتش عليك هسي. اظهر ليهو.")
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
