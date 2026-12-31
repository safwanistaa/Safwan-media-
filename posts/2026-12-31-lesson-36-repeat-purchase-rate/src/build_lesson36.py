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
LESSON = "LESSON 36"; TOPIC = "REPEAT RATE"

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



# helpers (same as series)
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

# 2 WHAT IT IS
formula = f'''<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:34px 40px;display:flex;flex-direction:column;gap:18px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">THE FORMULA</span>
<div style="display:flex;align-items:center;gap:26px">
<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:10px">
<span style="font-size:32px;font-weight:800;color:{MAROON};text-align:center;line-height:1.25">Customers who bought 2+ times</span>
<span style="width:100%;height:4px;background:{INK};border-radius:2px"></span>
<span style="font-size:32px;font-weight:700;text-align:center;line-height:1.25">All customers</span>
</div>
<span style="{SERIF}font-weight:800;font-size:56px">× 100</span>
</div>
</div>'''
s2 = f'''
{h("Out of all your customers, how many <i style='color:" + MAROON + "'>came back?</i>", 68)}
<div style="font-size:31px;line-height:1.4">Repeat-purchase rate = the % of customers who bought from you <b>more than once</b>. It tells you if people liked it enough to return.</div>
{formula}
<div style="display:flex;gap:20px">
{card("ONE-TIMER", "Bought once, never seen again.", "اشترى مرة وما رجع تاني")}
{card("REGULAR", "Bought 2 times or more.", "اشترى مرتين أو أكتر", True)}
</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
def order(d, item):
    return f'<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid {RULE};padding:12px 4px"><div style="display:flex;flex-direction:column;gap:2px"><span style="font-size:20px;font-weight:800">The kunafa place</span><span style="font-size:17px;color:{MUTED}">{d} · {item}</span></div><span style="font-size:16px;font-weight:800;color:{MAROON};border:2px solid {MAROON};border-radius:16px;padding:4px 10px">Reorder</span></div>'
phone = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:28px 22px 30px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:6px">
<span style="font-size:26px;font-weight:800;padding:0 4px 8px">Your orders</span>
{order("Fri 25 Dec", "Kunafa, large")}
{order("Fri 18 Dec", "Kunafa, large")}
{order("Fri 11 Dec", "Kunafa + tea")}
<div style="display:flex;flex-direction:column;gap:8px;padding:14px 4px 0;opacity:0.5">
<span style="height:14px;width:70%;background:{RULE};border-radius:7px"></span>
<span style="height:14px;width:50%;background:{RULE};border-radius:7px"></span>
</div>
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("You're already someone's <i style='color:" + MAROON + "'>regular.</i>", 70)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("EVERY FRIDAY", "Same shop, same order. You don't even look at the menu.", "نفس المحل، نفس الطلب، كل جمعة")}
{step("THE OTHER SHOP", "Tried it once in March. Never went back.", "جربتو مرة واحدة وما رجعت")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;font-size:28px;font-weight:600;line-height:1.4"><b>The business side (example):</b> an abaya store had 200 customers in 2026. 50 of them bought again. 50 ÷ 200 = <b>25% repeat-purchase rate.</b></div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 STEP 1 the list
rows = [("050 ••• 4567", "Noor", "3 Dec", "320"), ("055 ••• 6543", "Sara", "5 Dec", "180"), ("050 ••• 4567", "Noor A.", "21 Dec", "250"), ("052 ••• 1100", "Mona", "22 Dec", "210")]
tbl = f'<div style="display:grid;grid-template-columns:270px 1fr 160px 140px;padding:0 0 12px;font-size:22px;font-weight:800;letter-spacing:0.14em;color:{GOLD}"><span>PHONE</span><span>NAME</span><span>DATE</span><span>AED</span></div>'
for ph, nm, d, amt in rows:
    hi = ph == "050 ••• 4567"
    tbl += f'<div style="display:grid;grid-template-columns:270px 1fr 160px 140px;align-items:center;border-top:2px solid {RULE};padding:14px 0;font-size:29px;font-weight:{800 if hi else 600};color:{MAROON if hi else INK}"><span style="font-family:monospace;font-size:28px">{ph}</span><span>{nm}</span><span>{d}</span><span>{amt}</span></div>'
s4 = f'''
{h("Put every order in <i style='color:" + MAROON + "'>one list</i>", 74)}
<div style="font-size:30px;line-height:1.4">Shop till, online store, WhatsApp orders: one row per order with <b>who bought</b>, the date and the amount.</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:28px 34px">{tbl}</div>
<div style="font-size:29px;line-height:1.4"><b>Use the phone number as the ID.</b> “Noor” and “Noor A.” are the same customer. Names change, numbers don't.</div>
{ar("أكتب رقم التلفون مع كل طلب، عشان تعرف منو رجع.", 33, 700, MAROON)}
'''
page(4, "STEP 1 · THE LIST", s4)

# 5 STEP 2 count
people = [("Noor", 3), ("Sara", 2), ("Mona", 1), ("Khalid", 1), ("Huda", 1)]
bars = ""
for nm, n in people:
    rep = n >= 2
    dots = "".join(f'<span style="width:44px;height:44px;border-radius:50%;background:{MAROON if rep else "transparent"};border:3px solid {MAROON if rep else MUTED};box-sizing:border-box"></span>' for _ in range(n))
    tag = (f'<span style="background:{MAROON};color:{CREAM};font-size:22px;font-weight:800;padding:6px 14px;border-radius:8px;letter-spacing:0.08em">REPEAT</span>' if rep
           else f'<span style="border:2px solid {MUTED};color:{MUTED};font-size:22px;font-weight:800;padding:4px 12px;border-radius:8px;letter-spacing:0.08em">ONCE</span>')
    bars += f'<div style="display:grid;grid-template-columns:200px 1fr 140px;align-items:center;border-top:2px solid {RULE};padding:14px 0"><span style="font-size:31px;font-weight:700">{nm}</span><span style="display:flex;gap:12px">{dots}</span>{tag}</div>'
s5 = f'''
{h("Count <i style='color:" + MAROON + "'>people</i>, not orders", 76)}
<div style="font-size:30px;line-height:1.4">Sort by phone number and count each customer's orders. In Excel or Google Sheets, <span style="font-family:monospace;font-weight:700;background:{PAPER};border:2px solid {RULE};border-radius:8px;padding:2px 10px">COUNTIF</span> does it for you.</div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{bars}</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:22px 30px;font-size:30px;font-weight:600;line-height:1.4">2 repeat customers ÷ 5 customers = <b>40%</b>. That's 8 orders, but only 5 people.</div>
'''
page(5, "STEP 2 · COUNT", s5)

# 6 STEP 3 window
def win(shop, cycle, check, a):
    return f'<div style="display:grid;grid-template-columns:260px 1fr 280px;align-items:center;border-top:2px solid {RULE};padding:18px 0;gap:16px"><span style="{SERIF}font-weight:800;font-size:40px;color:{MAROON}">{shop}</span><div style="display:flex;flex-direction:column;gap:2px"><span style="font-size:28px;font-weight:600;line-height:1.3">{cycle}</span><span lang="ar" dir="rtl" style="{AR}font-size:24px;font-weight:600;color:{MUTED};text-align:right">{a}</span></div><span style="font-size:28px;font-weight:800;background:{PAPER};border:2px solid {RULE};border-radius:12px;padding:10px 16px;text-align:center">{check}</span></div>'
s6 = f'''
{h("Check it over the <i style='color:" + MAROON + "'>right time window</i>", 68)}
<div style="font-size:30px;line-height:1.4">People need time to come back. Match the window to how often your product is bought.</div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
<div style="display:grid;grid-template-columns:260px 1fr 280px;gap:16px;padding-bottom:10px;font-size:22px;font-weight:800;letter-spacing:0.14em;color:{GOLD}"><span>SHOP</span><span>THEY RETURN…</span><span>LOOK BACK</span></div>
{win("Café", "every week or two", "last 3 months", "كل أسبوع أو أسبوعين")}
{win("Salon", "every 4–8 weeks", "last 6 months", "كل شهر أو شهرين")}
{win("Perfume", "when the bottle ends", "last 12 months", "لمن القزازة تكمل")}
</div>
<div style="font-size:29px;line-height:1.4"><b>Compare you with you:</b> this year vs last year, not your perfume shop vs someone's café.</div>
{ar("قارن نفسك بنفسك، ما بزول تاني.", 34, 700, MAROON)}
'''
page(6, "STEP 3 · THE WINDOW", s6)

# 7 STEP 4 act
s7 = f'''
{h("The number is a <i style='color:" + MAROON + "'>question</i>. Here's what to do.", 66)}
<div style="display:flex;gap:20px">
{card("LOW OR FALLING", "Ask 5 one-timers why. Fix what they say. Send a “how was it?” message after every order.", "اسأل ٥ زباين ما رجعوا: ليه؟")}
{card("HEALTHY OR RISING", "Thank your regulars. Ask them for a review or a referral (Lesson 29).", "اشكر زباينك الثابتين", True)}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:26px 30px;display:flex;flex-direction:column;gap:8px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">EXAMPLE: PERFUME SHOP</span>
<span style="font-size:30px;font-weight:600;line-height:1.35">Repeat rate 18%. Starts sending a “running low?” WhatsApp 6 weeks after each order (Lesson 23). A year later: 24% (illustrative).</span>
</div>
{ar("رقم واحد بيوريك الزبون مبسوط ولا لا.", 34, 700, MAROON)}
'''
page(7, "STEP 4 · ACT ON IT", s7)

# 8 mistakes
s8 = f'''
{h("4 mistakes that fake your number", 74)}
<div style="display:flex;flex-direction:column">
{mis("Counting orders instead of people", "one person with 10 orders is still 1 customer")}
{mis("Same customer under two names", "use the phone number as the ID")}
{mis("Checking a perfume shop after one week", "match the window to how often people buy")}
{mis("Spending everything on new customers", "keep part of your effort for the ones who already bought")}
</div>
{ar("الزبون الرجع أرخص من زبون جديد.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
s9 = f'''
{h("Your repeat-rate checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("Every order in one list")}
{ck("Phone number on every order")}
{ck("Count orders per customer")}
{ck("Repeat buyers ÷ all customers × 100")}
{ck("Pick the right time window")}
{ck("Ask 5 one-timers why")}
{ck("Check again every 3 months")}
</div>
{ar("اعمل سكرينشوت، وابدأ ٢٠٢٧ بالرقم ده.", 38, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA (+ workshop line until 16 Jan 2027)
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:16px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your first 2027 check</span>
<span>2. <b>Send</b> it to a friend with a shop</span>
<span>3. <b>Follow</b> for Lesson 37 tomorrow</span>
</div>
<div style="border:3px solid {GOLD};border-radius:24px;padding:20px 34px;display:flex;flex-direction:column;gap:4px">
<span style="font-size:29px;font-weight:700;line-height:1.35">New to marketing? Join my live workshop, <b style="color:{MAROON};white-space:nowrap">Sat 16 Jan</b>.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:29px;font-weight:600;text-align:right;color:{MAROON}">ورشتي «مدخل إلى عالم التسويق»، السبت ١٦ يناير</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 37 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="36", topic="Repeat Buyers", tag="ANALYTICS", hook="Do they come back? One number tells you.",
             ar_topic="نسبة الشراء المتكرر", ar_hook="الزبون برجع؟ رقم واحد بيقول ليك.")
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
cover(COVER)
