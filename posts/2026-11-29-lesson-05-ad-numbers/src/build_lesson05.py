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
LESSON = "LESSON 05"; TOPIC = "AD NUMBERS"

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

# 2 what it is: the 4 numbers along the customer's path
def metric(code, name, q, a, hi=False):
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK; sub = "#EFE4D2" if hi else MUTED
    return f'''<div style="display:flex;align-items:center;gap:26px;background:{bg};color:{fg};border:2px solid {MAROON if hi else RULE};border-radius:20px;padding:22px 30px">
<span style="{SERIF}font-weight:800;font-size:44px;width:150px;flex:none;color:{CREAM if hi else MAROON}">{code}</span>
<div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:33px;font-weight:700;line-height:1.25">{q}</span><span style="font-size:24px;font-weight:600;color:{sub}">{name}</span></div>
<span lang="ar" dir="rtl" style="{AR}font-size:28px;font-weight:600;opacity:0.9;flex:none">{a}</span></div>'''
def link():
    return f'<div style="height:14px;margin-left:100px;border-left:3px dashed {GOLD}"></div>'
s2 = f'''
{h("Likes feel nice. These <i style='color:" + MAROON + "'>4 numbers</i> tell you if an ad works.", 64)}
<div style="display:flex;flex-direction:column">
{metric("CTR", "Click-through rate", "Did they click?", "كم زول ضغط؟")}{link()}
{metric("CPC", "Cost per click", "What did each click cost?", "الضغطة بي كم؟")}{link()}
{metric("CPA", "Cost per acquisition", "What did each sale cost?", "البيعة بي كم؟")}{link()}
{metric("ROAS", "Return on ad spend", "What came back for every 1 dirham?", "الدرهم جاب كم؟", True)}
</div>
<div style="font-size:30px;color:{MUTED};line-height:1.4">They follow the customer's path: see the ad, click, buy. Each number shows where people drop off.</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
def adrow(hi=False):
    if hi:
        return f'''<div style="position:relative;border:3px solid {MAROON};border-radius:16px;padding:14px;display:flex;gap:14px;align-items:center;background:#fff">
<span style="width:84px;height:84px;border-radius:12px;background:{MAROON};flex:none"></span>
<div style="flex:1;display:flex;flex-direction:column;gap:8px"><span style="height:14px;width:80%;background:{INK};border-radius:7px"></span><span style="height:12px;width:55%;background:{RULE};border-radius:6px"></span><span style="align-self:flex-start;background:{MAROON};color:{CREAM};font-size:18px;font-weight:800;padding:6px 12px;border-radius:8px">Shop now</span></div>
<span style="position:absolute;right:-14px;bottom:-14px;width:56px;height:56px;border-radius:50%;background:rgba(140,100,32,0.25);border:3px solid {GOLD}"></span></div>'''
    return f'''<div style="border:2px solid {RULE};border-radius:16px;padding:14px;display:flex;gap:14px;align-items:center;opacity:0.6">
<span style="width:84px;height:84px;border-radius:12px;background:#E3D8C5;flex:none"></span>
<div style="flex:1;display:flex;flex-direction:column;gap:8px"><span style="height:14px;width:75%;background:#CFC3AE;border-radius:7px"></span><span style="height:12px;width:50%;background:{RULE};border-radius:6px"></span></div></div>'''
phone = f'''<div style="width:380px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:30px 20px 30px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:14px">
<div style="display:flex;justify-content:space-between;align-items:center;padding:0 6px"><span style="font-size:22px;font-weight:800">Feed</span><span style="font-size:18px;font-weight:700;color:{MUTED}">10 ads seen</span></div>
{adrow()}{adrow()}{adrow(True)}{adrow()}
</div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:31px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f'''
{h("You are somebody's <i style='color:" + MAROON + "'>CTR.</i>", 66)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("TONIGHT, IN BED", "You scroll past 10 ads. You tap on one abaya ad.", "قلبت عشرة إعلانات، ضغطت على واحد بس")}
{step("THAT TAP", "Your tap is 1 click for that brand. All clicks ÷ everyone who saw the ad = their CTR. You didn't buy, so no sale yet.", "ضغطتك اتحسبت عندهم، لكن لسه ما اشتريت")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:26px 32px;font-size:28px;font-weight:600;line-height:1.4"><b>The business side (example):</b> an abaya store spends AED 500. 10,000 people see the ad, 200 click, 10 buy at AED 250 each = AED 2,500 in sales. We'll use these numbers for the whole lesson.</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 + 5 formula cards
def fcard(code, name, formula, calc, life, a):
    return f'''<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:30px 34px;display:flex;flex-direction:column;gap:12px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><span style="{SERIF}font-weight:800;font-size:56px;color:{MAROON}">{code}</span><span style="font-size:24px;font-weight:700;letter-spacing:0.12em;color:{GOLD}">{name}</span></div>
<span style="font-size:32px;font-weight:700">{formula}</span>
<span style="font-size:30px;font-weight:600;color:{MAROON}">{calc}</span>
<span style="font-size:27px;color:{MUTED};line-height:1.35"><b style="color:{INK}">In real life:</b> {life}</span>
{ar(a, 28, 600, MAROON)}
</div>'''
s4 = f'''
{h("Is the ad <i style='color:" + MAROON + "'>catching</i> people?", 68)}
{fcard("CTR", "CLICK-THROUGH RATE", "Clicks ÷ people who saw it × 100", "200 ÷ 10,000 × 100 = 2%", "100 people walk past your shop window and 2 walk in.", "100 زول فاتوا جنب الفترينة، 2 بس دخلوا")}
{fcard("CPC", "COST PER CLICK", "Ad spend ÷ clicks", "AED 500 ÷ 200 = AED 2.50", "what you paid for each person who walked in to look.", "كل زول دخل يعاين، كلفك درهمين ونص")}
'''
page(4, "NUMBERS 1 &amp; 2", s4)

s5 = f'''
{h("Is the ad <i style='color:" + MAROON + "'>making money?</i>", 68)}
{fcard("CPA", "COST PER ACQUISITION", "Ad spend ÷ number of sales", "AED 500 ÷ 10 = AED 50 per sale", "what it cost you to get one buyer to the till.", "كل زبون اشترى، كلفك 50 درهم إعلان")}
{fcard("ROAS", "RETURN ON AD SPEND", "Sales revenue ÷ ad spend", "AED 2,500 ÷ 500 = 5x", "you put 1 dirham in, 5 dirhams came back in sales.", "دخلت درهم، رجع ليك 5 دراهم مبيعات")}
'''
page(5, "NUMBERS 3 &amp; 4", s5)

# 6 diagnose table
rows = [("Low CTR", "The ad doesn't stop the scroll", "New hook, image or offer"),
        ("High CPC", "Few clicks for the money spent", "Improve CTR first, then test a wider audience"),
        ("Clicks, no sales", "The problem is after the click", "Faster page, clear price, quick reply"),
        ("Low ROAS", "Each sale is too small or costly", "Bundles, upsells, better offer")]
tbl = ""
for a_, b_, c_ in rows:
    tbl += f'<div style="display:grid;grid-template-columns:250px 1fr;border-top:2px solid {RULE}"><div style="padding:24px 20px 24px 0;font-size:31px;font-weight:800;color:{MAROON}">{a_}</div><div style="padding:24px 0;display:flex;flex-direction:column;gap:4px"><span style="font-size:29px;font-weight:600;line-height:1.3">{b_}</span><span style="font-size:27px;color:{MUTED};line-height:1.3"><b style="color:{GOLD}">Fix:</b> {c_}</span></div></div>'
s6 = f'''
{h("Find the weak step, fix only that", 70)}
<div style="display:grid;grid-template-columns:250px 1fr;font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}"><span>IF YOU SEE…</span><span>IT MEANS… / DO THIS</span></div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{tbl}</div>
{ar("شوف الناس بتقيف وين، وصلح المكان داك بس.", 36, 700, MAROON)}
'''
page(6, "READ THE SIGNS", s6)

# 7 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:35px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s7 = f'''
{h("4 mistakes that fool beginners", 74)}
<div style="display:flex;flex-direction:column">
{mis("Judging an ad by likes and views", "judge it by sales, CPA and ROAS")}
{mis("Chasing the cheapest clicks", "cheap clicks that never buy are expensive")}
{mis("Thinking 3x ROAS means profit", "it's sales, not profit. If 40% of the price is profit, you need 2.5x just to break even (1 ÷ 0.40)")}
{mis("Deciding after one day", "give it a few days and enough clicks first")}
</div>
{ar("الـ ROAS العالي ما معناهو ربح. احسب تمن البضاعة كمان.", 34, 700, MAROON)}
'''
page(7, "AVOID THIS", s7)

# 8 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s8 = f'''
{h("Your weekly numbers check", 78)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:42px 44px;display:flex;flex-direction:column;gap:28px">
{ck("Write down: spend, views, clicks, sales, revenue")}
{ck("Work out CTR, CPC, CPA and ROAS")}
{ck("Know your break-even ROAS (1 ÷ profit margin)")}
{ck("Find the weakest step")}
{ck("Change ONE thing, then compare next week")}
{ck("Compare ads by CPA and ROAS, not likes")}
</div>
{ar("اعمل سكرينشوت وراجع أرقامك كل أسبوع.", 40, 700, MAROON)}
'''
page(8, "SCREENSHOT THIS", s8)

# 9 CTA
s9 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your next campaign</span>
<span>2. <b>Send</b> it to someone running ads</span>
<span>3. <b>Follow</b> for Lesson 06 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 06 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(9, "NEW LESSON EVERY DAY", s9, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="05", topic="Ad Numbers", tag="ANALYTICS", hook="Likes don't pay rent. Learn the 4 numbers that do.",
             ar_topic="أرقام الإعلان", ar_hook="اللايكات ما بتدفع إيجار. الأرقام دي بتوريك الحقيقة.")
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
