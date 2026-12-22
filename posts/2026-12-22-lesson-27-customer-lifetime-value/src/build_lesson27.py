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
LESSON = "LESSON 27"; TOPIC = "LIFETIME VALUE"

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


# ---- LESSON 27 inner slides: Customer Lifetime Value (CLV)
def card(n, title, sub, a):
    return f'''<div style="display:flex;gap:26px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:24px 30px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:34px;font-weight:800;line-height:1.2">{title}</span><span style="font-size:27px;color:{MUTED};line-height:1.35">{sub}</span>{ar(a, 28, 600, MAROON)}</div></div>'''

def box(label, val, hi=False):
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK; bd = MAROON if hi else RULE
    return f'<div style="flex:1;background:{bg};color:{fg};border:2px solid {bd};border-radius:20px;padding:22px 14px;display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center"><span style="font-weight:800;font-size:20px;letter-spacing:0.12em;color:{"#D9B26A" if hi else GOLD}">{label}</span><span style="{SERIF}font-weight:800;font-size:40px;line-height:1.1">{val}</span></div>'
def op(t):
    return f'<span style="{SERIF}font-weight:800;font-size:44px;color:{GOLD};flex:none">{t}</span>'

# 2 what it is
s2 = f'''
{h("Lifetime value = what one customer is worth over <i style='color:" + MAROON + "'>all</i> their visits.", 62)}
<div style="font-size:31px;line-height:1.4">Most shops judge a customer by the first order. But a happy customer comes back again and again. CLV (customer lifetime value) adds up everything they spend with you while they stay.</div>
<div style="display:flex;align-items:center;gap:12px">
{box("AVERAGE<br>ORDER", "AED")}{op("×")}{box("ORDERS<br>PER YEAR", "#")}{op("×")}{box("YEARS<br>THEY STAY", "#")}{op("=")}{box("LIFETIME<br>VALUE", "CLV", True)}
</div>
<div style="font-size:29px;color:{MUTED};line-height:1.4">Simple version for small businesses. No software needed, just your sales records.</div>
{ar("الزول ما بيشتري منك مرة واحدة وبس. احسب كل القروش البيصرفها معاك.", 34, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
stamp = ""
for k in range(10):
    on = k < 7
    stamp += f'<span style="width:58px;height:58px;border-radius:50%;border:3px solid {MAROON};box-sizing:border-box;display:flex;align-items:center;justify-content:center;background:{MAROON if on else "#fff"}">' + (f'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{CREAM}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>' if on else '') + '</span>'
cardui = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:28px;padding:26px 24px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:16px">
<div style="display:flex;align-items:center;gap:12px"><span style="width:44px;height:44px;border-radius:50%;background:{GOLD}"></span><div style="display:flex;flex-direction:column"><span style="font-size:22px;font-weight:800">corner.café</span><span style="font-size:18px;color:{MUTED}">Loyalty card</span></div></div>
<div style="display:grid;grid-template-columns:repeat(5,58px);gap:14px;justify-content:center">{stamp}</div>
<div style="font-size:21px;font-weight:700;line-height:1.3;text-align:center">7 of 10 · 3 more for a free one</div>
<div style="border-top:2px dashed {RULE};padding-top:12px;display:flex;justify-content:space-between;font-size:20px;font-weight:600;color:{MUTED}"><span>Today: 1 latte</span><span>AED 15</span></div>
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("You think you bought one coffee. <i style='color:" + MAROON + "'>The café sees more.</i>", 60)}
<div style="display:flex;gap:40px;align-items:center">
{cardui}
<div style="flex:1;display:flex;flex-direction:column;gap:24px">
{step("YOU SEE", "One AED 15 latte and a stamp on your card.", "إنت شايف قهوة واحدة بس")}
{step("THE CAFÉ SEES", "A regular who comes twice a week, maybe for years.", "الكافيه شايف زول راجع كل أسبوع")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example numbers):</b> AED 15 × 2 visits a week × 50 weeks = AED 1,500 a year. Stays 2 years = <b>AED 3,000</b>. That's why the free 10th coffee is cheap.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 step 1: find your 3 numbers
s4 = f'''
{h("Find your 3 numbers", 74)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">Use the last 3 to 12 months of sales: your POS, Excel sheet, online store or even your order notebook.</div>
<div style="display:flex;flex-direction:column;gap:16px">
{card(1, "Average order value", "Total sales ÷ number of orders. AED 30,000 ÷ 200 orders = AED 150", "متوسط الطلب: كل المبيعات على عدد الطلبات")}
{card(2, "Orders per year", "Orders ÷ number of different customers. 200 ÷ 80 people = 2.5 orders each in that period", "الزول بيشتري كم مرة في السنة؟")}
{card(3, "Years they stay", "Be honest and careful. New shop? Use 1 year. Most shops: 2 to 3", "بيقعد معاك كم سنة؟ ما تبالغ")}
</div>
'''
page(4, "STEP 1 · YOUR NUMBERS", s4)

# 5 step 2: do the math (table)
rows = [("Perfume shop", "AED 250", "3", "2", "AED 1,500"), ("Ladies' salon", "AED 120", "10", "3", "AED 3,600"), ("Abaya store", "AED 400", "2", "2", "AED 1,600"), ("Shawarma spot", "AED 30", "20", "2", "AED 1,200")]
cols = "250px 150px 150px 130px 1fr"
tbl = ""
for a_, b_, c_, d_, e_ in rows:
    tbl += f'<div style="display:grid;grid-template-columns:{cols};align-items:center;border-top:2px solid {RULE};padding:22px 0;font-size:30px;font-weight:600"><span style="font-weight:800;color:{MAROON}">{a_}</span><span>{b_}</span><span>× {c_}</span><span>× {d_}</span><span style="{SERIF}font-weight:800;font-size:36px;text-align:right">{e_}</span></div>'
s5 = f'''
{h("Do the math (example numbers)", 70)}
<div style="display:grid;grid-template-columns:{cols};font-size:20px;font-weight:800;letter-spacing:0.12em;color:{GOLD}"><span>BUSINESS</span><span>ORDER</span><span>PER YEAR</span><span>YEARS</span><span style="text-align:right">CLV (SALES)</span></div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{tbl}</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:24px 30px;font-size:30px;line-height:1.4"><b style="color:{MAROON}">Now keep only the profit.</b> Sales aren't yours to spend. If the salon keeps 40% after costs: AED 3,600 × 40% = <b>AED 1,440 profit</b> per customer.</div>
{ar("المهم الربح، ما المبيعات. اضرب في نسبة ربحك.", 34, 700, MAROON)}
'''
page(5, "STEP 2 · THE MATH", s5)

# 6 step 3: use it
def side(title, lines, verdict, hi):
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK; bd = MAROON if hi else RULE
    rr = "".join(f'<div style="font-size:28px;font-weight:600;line-height:1.3;padding:10px 0;border-top:2px dashed {GOLD if hi else RULE}">{l}</div>' for l in lines)
    return f'<div style="flex:1;background:{bg};color:{fg};border:2px solid {bd};border-radius:22px;padding:26px 28px;display:flex;flex-direction:column;gap:6px"><span style="font-weight:800;font-size:21px;letter-spacing:0.14em;color:{"#D9B26A" if hi else GOLD}">{title}</span>{rr}<span style="{SERIF}font-weight:800;font-size:38px;margin-top:8px">{verdict}</span></div>'
s6 = f'''
{h("Use it to decide what a new customer is worth paying for", 58)}
<div style="font-size:29px;line-height:1.4">Salon example: ads cost <b>AED 60</b> to win one new client. Her first visit leaves <b>AED 48</b> profit.</div>
<div style="display:flex;gap:22px">
{side("FIRST-ORDER THINKING", ["Profit AED 48", "Ad cost AED 60", "Loses AED 12"], "“Ads don't work.”", False)}
{side("LIFETIME THINKING", ["Profit AED 1,440", "Ad cost AED 60", "Earns 24× back"], "“Run more ads.”", True)}
</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4">A common rule of thumb: keep the cost of winning a customer under <b style="color:{INK}">⅓ of their lifetime profit</b>. Only count it once people really come back (Lesson 10 covered break-even).</div>
{ar("ما تحكم على الزبون من أول طلب. احسب كل الجاي.", 34, 700, MAROON)}
'''
page(6, "STEP 3 · USE IT", s6)

# 7 step 4: grow it
def lever(n, title, sub, ex, a):
    return f'''<div style="display:flex;gap:26px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:22px 30px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:34px;font-weight:800;line-height:1.2">{title}</span><span style="font-size:27px;color:{MUTED};line-height:1.35">{sub}</span><span style="font-size:26px;line-height:1.35"><b style="color:{GOLD}">Everyday example:</b> {ex}</span>{ar(a, 27, 600, MAROON)}</div></div>'''
s7 = f'''
{h("3 levers to grow it", 74)}
<div style="display:flex;flex-direction:column;gap:16px">
{lever(1, "Bigger orders", "Bundles and add-ons (Lesson 15)", "“Add a travel-size bottle for AED 35?” at the perfume counter.", "خلي الطلب أكبر")}
{lever(2, "More often", "Reminders when it's time to buy again (Lesson 23)", "The salon's WhatsApp: “It's been 6 weeks, want your usual slot?”", "خليهو يجي أكتر")}
{lever(3, "Stay longer", "Remember them, reward them, fix problems fast", "The café barista who knows your order and stamps your card.", "خليهو يقعد معاك سنين")}
</div>
'''
page(7, "STEP 4 · GROW IT", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:20px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes with lifetime value", 72)}
<div style="display:flex;flex-direction:column">
{mis("Using sales instead of profit", "multiply by your margin before any decision")}
{mis("Dreaming: “they'll stay 10 years”", "use 1–3 years until your records prove more")}
{mis("One average for everyone", "split regulars from one-time buyers; they're very different")}
{mis("Chasing only new customers", "the people who already bought are your cheapest sales")}
</div>
{ar("ما تحسب أحلام، احسب الحصل صاح.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your CLV checklist", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:42px 44px;display:flex;flex-direction:column;gap:28px">
{ck("Pull 3–12 months of sales")}
{ck("Average order = sales ÷ orders")}
{ck("Orders per customer per year")}
{ck("Years they stay (be careful)")}
{ck("Multiply, then × your profit margin")}
{ck("Cost to win a customer under ⅓ of it")}
{ck("Pick one lever to grow this month")}
</div>
{ar("اعمل سكرينشوت واحسب رقمك الليلة.", 38, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for when you plan your ad budget</span>
<span>2. <b>Send</b> it to a friend who runs a shop</span>
<span>3. <b>Follow</b> for Lesson 28 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 28 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="27", topic="Lifetime Value", tag="ANALYTICS", hook="One sale is small. One regular can be worth thousands.",
             ar_topic="قيمة العميل الحقيقية", ar_hook="الزول الراجع ليك بيسوى قروش كتيرة.")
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
