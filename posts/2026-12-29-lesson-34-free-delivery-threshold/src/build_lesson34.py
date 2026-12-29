"""Marketing Class lesson builder (Lesson 34: Free-Delivery Threshold).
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
LESSON = "LESSON 34"; TOPIC = "FREE DELIVERY"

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


# 2 what is it — loop

# 2 what is it — the line
def lane(label, price, note, a, on):
    bg = MAROON if on else PAPER; fg = CREAM if on else INK; bd = MAROON if on else RULE
    return f'''<div style="flex:1;background:{bg};color:{fg};border:2px solid {bd};border-radius:24px;padding:30px 30px;display:flex;flex-direction:column;gap:10px">
<span style="font-weight:800;font-size:24px;letter-spacing:0.16em;opacity:0.8">{label}</span>
<span style="{SERIF}font-weight:800;font-size:58px;line-height:1">{price}</span>
<span style="font-size:28px;font-weight:600;line-height:1.35">{note}</span>
<span lang="ar" dir="rtl" style="{AR}font-size:27px;font-weight:600;text-align:right;opacity:0.9">{a}</span></div>'''
s2 = f'''
{h("Free-delivery threshold = the order amount that unlocks free delivery.", 62)}
<div style="display:flex;gap:24px">
{lane("ORDER UNDER AED 150", "+ AED 15", "Customer pays for delivery", "تحت ١٥٠: بتدفع التوصيل", False)}
{lane("ORDER AED 150 OR MORE", "FREE", "You pay for delivery", "١٥٠ وفوق: التوصيل علينا", True)}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:26px 32px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:31px;font-weight:600;line-height:1.4">The goal isn't to be nice. It's to raise your <b style="color:{MAROON}">average order value</b>: how much one order is worth, on average.</span>
{ar("الهدف: الزول يشتري بأكتر شوية في الطلب الواحد.", 30, 700, MAROON)}
</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
phone = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:26px 22px 28px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:14px">
<span style="font-size:24px;font-weight:800">Your cart (2)</span>
<div style="display:flex;justify-content:space-between;font-size:22px;border-bottom:2px solid {RULE};padding-bottom:10px"><span>Perfume oil</span><span style="font-weight:700">AED 95</span></div>
<div style="display:flex;justify-content:space-between;font-size:22px;border-bottom:2px solid {RULE};padding-bottom:10px"><span>Body mist</span><span style="font-weight:700">AED 33</span></div>
<div style="display:flex;justify-content:space-between;font-size:24px;font-weight:800"><span>Subtotal</span><span>AED 128</span></div>
<div style="background:#F3EBDD;border-radius:14px;padding:14px 16px;display:flex;flex-direction:column;gap:10px">
<span style="font-size:21px;font-weight:700;line-height:1.3">Add <b style="color:{MAROON}">AED 22</b> more for FREE delivery</span>
<div style="height:14px;background:{RULE};border-radius:7px;overflow:hidden"><div style="width:85%;height:100%;background:{MAROON}"></div></div>
</div>
<div style="background:{MAROON};color:{CREAM};text-align:center;border-radius:12px;padding:14px;font-size:22px;font-weight:800">Checkout</div>
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("You've done this. <i style='color:" + MAROON + "'>Admit it.</i>", 68)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("AT CHECKOUT", "Your cart says “AED 22 more for free delivery”.", "السلة قالت ليك: باقي ٢٢ درهم بس")}
{step("TWO MINUTES LATER", "You add a small something you didn't plan to buy. You feel smart for “saving” AED 15.", "ضفت حاجة صغيرة وفرحت إنك وفّرت")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example):</b> a perfume shop's average order is AED 110. It sets free delivery over AED 150. Many buyers add a mist or a sample set, and the average climbs to around AED 140, from the same number of customers.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 step 1 average order value
s4 = f'''
{h("Find your average order first", 74)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:22px;align-items:center">
<span style="font-weight:800;font-size:24px;letter-spacing:0.16em;color:{GOLD}">AVERAGE ORDER VALUE</span>
<div style="display:flex;align-items:center;gap:26px;{SERIF}font-weight:800;font-size:50px">
<span style="display:flex;flex-direction:column;align-items:center;gap:6px"><span>AED 33,000</span><span style="font-family:Inter,sans-serif;font-size:24px;font-weight:600;color:{MUTED}">total sales, last 30 days</span></span>
<span style="color:{MAROON}">÷</span>
<span style="display:flex;flex-direction:column;align-items:center;gap:6px"><span>300</span><span style="font-family:Inter,sans-serif;font-size:24px;font-weight:600;color:{MUTED}">orders</span></span>
<span style="color:{MAROON}">=</span>
<span style="color:{MAROON}">AED 110</span>
</div>
{ar("متوسط الطلب = كل القروش ÷ عدد الطلبات", 32, 700, INK, "align-self:stretch")}
</div>
<div style="font-size:31px;line-height:1.45;color:{INK}">Take it from your sales sheet, your shop app or your WhatsApp orders. Use a normal month, not Eid or a big sale. <span style="color:{MUTED}">(Example numbers.)</span></div>
{ar("افتح شيت المبيعات وأحسبها هسي، ما بتشيل خمسة دقايق.", 33, 700, MAROON)}
'''
page(4, "STEP 1 · YOUR AVERAGE", s4)

# 5 step 2 set the line
def row(a_, b_, hl=False):
    c = MAROON if hl else INK
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;border-top:2px solid {RULE}"><div style="padding:22px 0;font-size:34px;font-weight:700;color:{c}">{a_}</div><div style="padding:22px 0;font-size:34px;font-weight:800;color:{c}">{b_}</div></div>'
s5 = f'''
{h("Set the line a little <i style='color:" + MAROON + "'>above</i> your average", 68)}
<div style="font-size:32px;line-height:1.45">Rule of thumb: about <b>20–30% above</b> your average order, then round it to a clean number. One extra item should get them there.</div>
<div>
<div style="display:grid;grid-template-columns:1fr 1fr;font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD};padding-bottom:8px"><span>YOUR AVERAGE</span><span>YOUR LINE</span></div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
{row("AED 60 · café", "AED 75")}
{row("AED 110 · perfume shop", "AED 140–150", True)}
{row("AED 250 · abaya store", "AED 300–325")}
</div>
</div>
{ar("خلي الخط فوق المتوسط شوية، ما بعيد لدرجة إنو الزول يزهج.", 33, 700, MAROON)}
'''
page(5, "STEP 2 · SET THE LINE", s5)

# 6 step 3 check the math
def money(label, rows_, total, a, hl):
    bg = MAROON if hl else PAPER; fg = CREAM if hl else INK; mu = "#EFE4D2" if hl else MUTED
    r = "".join(f'<div style="display:flex;justify-content:space-between;font-size:28px;font-weight:600;color:{mu}"><span>{x}</span><span>{y}</span></div>' for x, y in rows_)
    return f'''<div style="flex:1;background:{bg};color:{fg};border:2px solid {MAROON if hl else RULE};border-radius:24px;padding:28px 30px;display:flex;flex-direction:column;gap:12px">
<span style="font-weight:800;font-size:23px;letter-spacing:0.14em">{label}</span>{r}
<div style="border-top:2px solid {mu};padding-top:12px;display:flex;justify-content:space-between;font-size:32px;font-weight:800"><span>You keep</span><span>{total}</span></div>
<span lang="ar" dir="rtl" style="{AR}font-size:26px;font-weight:600;text-align:right">{a}</span></div>'''
s6 = f'''
{h("Check the math before you announce it", 66)}
<div style="font-size:30px;line-height:1.4;color:{MUTED}">Example: you keep 40% of each sale as profit, and one delivery costs you AED 15.</div>
<div style="display:flex;gap:22px">
{money("AED 110 ORDER, THEY PAY DELIVERY", [("Profit (40%)", "AED 44"), ("Delivery", "paid by them")], "AED 44", "طلب عادي", False)}
{money("AED 150 ORDER, FREE DELIVERY", [("Profit (40%)", "AED 60"), ("Delivery", "− AED 15")], "AED 45", "طلب فوق الخط", True)}
</div>
<div style="font-size:31px;font-weight:600;line-height:1.4">The test: an order <b>at</b> your line, after you pay delivery, should leave you at least as much as a normal order. If not, raise the line.</div>
{ar("أهم حاجة: ربحك ما ينقص بعد ما تدفع التوصيل.", 33, 700, MAROON)}
'''
page(6, "STEP 3 · CHECK THE MATH", s6)

# 7 step 4 make it easy to reach
def tip(n, title, ex, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:24px 28px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:34px;font-weight:800;line-height:1.2">{title}</span><span style="font-size:27px;color:{MUTED};line-height:1.35">{ex}</span>{ar(a, 27, 600, MAROON)}</div></div>'''
s7 = f'''
{h("Make the line easy to reach", 70)}
<div style="display:flex;flex-direction:column;gap:16px">
{tip(1, "Show it everywhere, early", "Bio, website banner, WhatsApp catalogue, story highlight: “Free delivery over AED 150”", "قولها من أول، ما في آخر الدفع")}
{tip(2, "Tell them the gap", "“You're AED 22 away from free delivery” beats a silent checkout", "قول ليهو كم باقي ليهو بالظبط")}
{tip(3, "Have small top-up items ready", "AED 15–40 extras: a sample set, a mini mist, a box of cookies", "جهّز حاجات صغيرة يكمّل بيها")}
</div>
'''
page(7, "STEP 4 · MAKE IT EASY", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:20px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes that cost you money", 72)}
<div style="display:flex;flex-direction:column">
{mis("A line so high nobody reaches it", "if almost no orders pass it after a month, bring it down")}
{mis("Hiding it until the last checkout step", "show it on the first page and in your bio")}
{mis("No small items to close the gap", "add 3 cheap, useful extras near the cart")}
{mis("Never checking if it worked", "compare your average order for 30 days before and after")}
</div>
{ar("خط ما في زول بيوصلو = ساي ما عندو فايدة.", 34, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your free-delivery checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:28px">
{ck("Work out your average order (last 30 days)")}
{ck("Set the line 20–30% above it, rounded")}
{ck("Check profit after paying delivery")}
{ck("Show the line in bio, site and catalogue")}
{ck("Tell customers how much is left")}
{ck("Add 3 small top-up items")}
{ck("Compare your average after 30 days")}
</div>
{ar("اعمل سكرينشوت وجرّبها الشهر الجاي.", 38, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA (+ workshop line until 16 Jan 2027)
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:16px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for when you set your prices</span>
<span>2. <b>Send</b> it to a friend who sells online</span>
<span>3. <b>Follow</b> for Lesson 35 tomorrow</span>
</div>
<div style="border:3px solid {GOLD};border-radius:24px;padding:20px 34px;display:flex;flex-direction:column;gap:4px">
<span style="font-size:29px;font-weight:700;line-height:1.35">Want the full picture? Join my live workshop, <b style="color:{MAROON};white-space:nowrap">Sat 16 Jan</b>.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:29px;font-weight:600;text-align:right;color:{MAROON}">ورشتي «مدخل إلى عالم التسويق»، السبت ١٦ يناير</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 35 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="34", topic="Free Delivery", tag="SALES STRATEGY", hook="Free delivery isn't kindness. It's math.",
             ar_topic="حد التوصيل المجاني", ar_hook="التوصيل المجاني حساب، ما كرم.")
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
