"""Marketing Class lesson builder (Lesson 10: Break-Even Math).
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
LESSON = "LESSON 10"; TOPIC = "BREAK-EVEN MATH"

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

# 2 what it is — price bar split into costs + profit
s2 = f'''
{h("Break-even CPA = the most you can pay to get <i style='color:" + MAROON + "'>one customer.</i>", 64)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">CPA = cost per acquisition: what your ads cost for one sale (Lesson 05). The money left after costs on one sale is your limit.</div>
<div style="display:flex;flex-direction:column;gap:14px">
<span style="font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}">ONE ABAYA SOLD FOR AED 200 (EXAMPLE)</span>
<div style="display:flex;height:150px;border-radius:20px;overflow:hidden;border:2px solid {INK}">
<div style="flex:120;background:{PAPER};display:flex;flex-direction:column;justify-content:center;padding:0 30px;gap:4px;border-right:2px dashed {INK}"><span style="font-size:30px;font-weight:800">AED 120 costs</span><span style="font-size:24px;color:{MUTED}">fabric, sewing, delivery, bag</span></div>
<div style="flex:80;background:{MAROON};color:{CREAM};display:flex;flex-direction:column;justify-content:center;padding:0 26px;gap:4px"><span style="font-size:30px;font-weight:800">AED 80 profit</span><span style="font-size:24px;opacity:0.85">before ads</span></div>
</div>
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:26px 32px;display:flex;align-items:center;gap:28px">
<span style="{SERIF}font-weight:800;font-size:76px;color:{MAROON};flex:none">AED 80</span>
<span style="font-size:30px;font-weight:600;line-height:1.35">= the most you can pay in ads for one buyer. Pay more and every sale loses money.</span>
</div>
{ar("لو دفعت في الإعلان أكتر من ربحك، كل بيعة بتخسرك قروش.", 34, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE — receipt mock-up: your side vs the shop's side
def rline(a, b, bold=False, c=INK):
    w = 800 if bold else 500
    return f'<div style="display:flex;justify-content:space-between;font-size:22px;font-weight:{w};color:{c};padding:5px 0"><span>{a}</span><span>{b}</span></div>'
dash = f'<div style="border-top:2px dashed {RULE};margin:8px 0"></div>'
receipt = f"""<div style="width:390px;flex:none;background:#fff;border:3px solid {INK};border-radius:14px;padding:24px 26px 26px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};font-family:Inter,sans-serif;font-variant-numeric:tabular-nums">
<div style="text-align:center;font-family:Inter,sans-serif;font-size:22px;font-weight:800;letter-spacing:0.12em">ORDER CONFIRMED</div>
<div style="text-align:center;font-family:Inter,sans-serif;font-size:17px;color:{MUTED};margin-top:4px">phone case · from an ad</div>
{dash}
{rline("You paid", "AED 60", True)}
{dash}
<div style="font-family:Inter,sans-serif;font-size:16px;font-weight:800;letter-spacing:0.14em;color:{GOLD};padding:4px 0">WHAT THE SHOP SEES</div>
{rline("the case itself", "− 22", c=MUTED)}
{rline("delivery", "− 12", c=MUTED)}
{rline("box &amp; bag", "− 3", c=MUTED)}
{dash}
{rline("left per sale", "AED 23", True, MAROON)}
<div style="margin-top:12px;background:{MAROON};color:{CREAM};border-radius:10px;padding:10px 12px;font-family:Inter,sans-serif;font-size:18px;font-weight:700;line-height:1.3;text-align:center">Ads cost more than AED 23 to get you? They lost money on you.</div>
</div>"""
def step(lbl, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{lbl}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("That case you bought <i style='color:" + MAROON + "'>from an ad.</i>", 60)}
<div style="display:flex;gap:40px;align-items:center">
{receipt}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("YOUR SIDE", "You paid AED 60 and felt it was a good deal.", "إنت دفعت 60 وفرحان")}
{step("THE SHOP'S SIDE", "After the case, delivery and the box, only AED 23 is left. That's all they can spend on ads to win you.", "الدكان فضل ليهو 23 بس")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;font-size:28px;font-weight:600;line-height:1.4"><b>The business side (example numbers):</b> a perfume shop makes AED 80 on each AED 150 oud oil. It spends AED 1,000 on ads and gets 10 sales. Party? No: AED 100 per buyer means it lost AED 20 on every sale.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 step 1 — profit per sale (salon)
def calc(lbl, val, minus=True, last=False):
    st = f"background:{MAROON};color:{CREAM};border-radius:16px;padding:22px 28px;margin-top:10px" if last else f"padding:18px 28px;border-bottom:2px solid {RULE}"
    sign = "" if last else ("−" if minus else "")
    return f'<div style="display:flex;justify-content:space-between;align-items:center;{st}"><span style="font-size:{34 if last else 31}px;font-weight:{800 if last else 600}">{lbl}</span><span style="{SERIF}font-weight:800;font-size:{48 if last else 40}px">{sign} {val}</span></div>'
s4 = f'''
{h("Find your profit per sale", 74)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">Start with the price, then take away every cost that comes with one sale.</div>
<div style="font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}">E.G. A SALON · ONE HAIR COLOUR</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:14px 18px 18px;display:flex;flex-direction:column">
{calc("Price the client pays", "AED 300", minus=False)}
{calc("Colour &amp; products used", "60")}
{calc("Stylist's commission", "90")}
{calc("Card / booking fees", "10")}
{calc("Profit per sale = break-even CPA", "AED 140", last=True)}
</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4">Don't know a cost exactly? Guess on the high side. A safe guess beats a nice-looking one.</div>
{ar("ما تحسب السعر ربح. اطرح كل حاجة الأول.", 36, 700, MAROON)}
'''
page(4, "STEP 1 · PROFIT PER SALE", s4)

# 5 step 2 — target CPA + three zones
def zone(rng, name, en, bg, fg, a):
    return f'''<div style="display:flex;gap:26px;align-items:center;background:{bg};color:{fg};border:2px solid {RULE};border-radius:22px;padding:22px 30px">
<span style="{SERIF}font-weight:800;font-size:36px;width:250px;flex:none;line-height:1.1">{rng}</span>
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:16px"><span style="font-size:34px;font-weight:800">{name}</span><span lang="ar" dir="rtl" style="{AR}font-size:28px;font-weight:600">{a}</span></div><span style="font-size:26px;line-height:1.35;opacity:0.88">{en}</span></div></div>'''
s5 = f'''
{h("Break-even is the limit, <i style='color:" + MAROON + "'>not the goal</i>", 54)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">At break-even you work for free. Set a <b style="color:{INK}">target CPA</b> lower, so you keep some profit. A simple start: half your profit per sale.</div>
<div style="font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}">PERFUME SHOP · PROFIT AED 80 · TARGET AED 40</div>
<div style="display:flex;flex-direction:column;gap:14px">
{zone("Under AED 40", "Keep going", "Raise the budget slowly, a little at a time.", MAROON, CREAM, "كمّل")}
{zone("AED 40 – 80", "Fix it", "Still earning, but thin. Test a new hook, photo or offer.", PAPER, INK, "صلّح")}
{zone("Over AED 80", "Pause it", "Every sale loses money. Stop and rethink the ad or the price.", INK, CREAM, "وقّف")}
</div>
{ar("الهدف إنك تكسب، ما بس تبيع.", 36, 700, MAROON)}
'''
page(5, "STEP 2 · SET A TARGET", s5)

# 6 step 3 — repeat customers (customer value)
visits = "".join(f'<span style="width:58px;height:58px;border-radius:50%;background:{MAROON if k == 0 else PAPER};border:2px solid {MAROON};box-sizing:border-box;display:flex;align-items:center;justify-content:center;color:{CREAM if k == 0 else MAROON};font-size:20px;font-weight:800">{k+1}</span>' for k in range(12))
s6 = f'''
{h("Some customers <i style='color:" + MAROON + "'>come back</i>", 64)}
<div style="font-size:30px;color:{MUTED};line-height:1.4"><b style="color:{INK}">Everyday example:</b> the café that gives you a free cup on your first visit isn't crazy. It's betting you'll come back.</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:30px 34px;display:flex;flex-direction:column;gap:20px">
<span style="font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}">CAFÉ (EXAMPLE) · AED 8 PROFIT PER VISIT</span>
<div style="display:flex;gap:10px;flex-wrap:wrap">{visits}</div>
<span style="font-size:29px;line-height:1.4">A regular comes twice a month for 6 months: <b>12 visits × AED&nbsp;8 = AED&nbsp;96</b>. So winning one real regular is worth far more than one cup.</span>
</div>
<div style="display:flex;gap:22px;align-items:flex-start;background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px"><span style="{SERIF}font-weight:800;font-size:48px;line-height:1">!</span><span style="font-size:28px;font-weight:600;line-height:1.4">Only count repeat visits you have actually seen in your records. If you don't track them yet, use one sale's profit.</span></div>
{ar("الزبون الراجع بسوى أكتر، بس احسب الرجعة لو شفتها بعينك.", 33, 700, MAROON)}
'''
page(6, "STEP 3 · LOOK AHEAD", s6)

# 7 do the math — abaya store full week
def tile(big, small):
    return f'<div style="flex:1;background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:22px 22px;display:flex;flex-direction:column;gap:6px"><span style="{SERIF}font-weight:800;font-size:50px;color:{MAROON};line-height:1">{big}</span><span style="font-size:24px;color:{MUTED};line-height:1.3">{small}</span></div>'
s7 = f'''
{h("Do the math before you boost", 64)}
<div style="font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}">ABAYA STORE (EXAMPLE NUMBERS)</div>
<div style="font-size:30px;line-height:1.45">Price AED 250 − abaya 110 − delivery 15 − fees 5 = <b style="color:{MAROON}">AED 120 profit</b>. Target CPA = <b style="color:{MAROON}">AED 60</b>.</div>
<div style="display:flex;gap:16px">
{tile("1,200", "AED ad budget for the week")}
{tile("10", "sales to break even (1,200 ÷ 120)")}
{tile("20", "sales to hit target (1,200 ÷ 60)")}
</div>
<div style="background:{INK};color:{CREAM};border-radius:22px;padding:26px 32px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:22px;font-weight:800;letter-spacing:0.16em;color:#D9B26A">END OF THE WEEK</span>
<span style="font-size:30px;font-weight:600;line-height:1.4">14 sales → CPA ≈ AED 86. Profit after ads: 14 × 120 − 1,200 = <b>AED 480</b>. That's the “fix it” zone: keep it running, but test a better hook.</span>
</div>
{ar("قبل ما تبوست، اقسم الميزانية على الربح وشوف محتاج كم بيعة.", 33, 700, MAROON)}
'''
page(7, "PUT IT TOGETHER", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:35px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes that eat your profit", 64)}
<div style="display:flex;flex-direction:column">
{mis("Treating the price as profit", "take away product, delivery, packaging and fees first")}
{mis("“We got 10 sales!” and nothing else", "divide ad spend by sales and compare with your limit")}
{mis("Judging the ad after one day", "wait for a week or a handful of sales before deciding")}
{mis("Counting repeat buyers you only hope for", "use one sale's profit until your records show returns")}
</div>
{ar("المبيعات الكتيرة ما معناها ربح. الحساب هو البوريك.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:35px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your break-even checklist", 78)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:44px 44px;display:flex;flex-direction:column;gap:30px">
{ck("Price − all costs = profit per sale")}
{ck("Profit per sale = your break-even CPA")}
{ck("Target CPA = about half of it")}
{ck("Budget ÷ target CPA = sales you need")}
{ck("Check the zone: grow, fix or pause")}
{ck("Count repeat buyers only if you track them")}
</div>
{ar("اعمل سكرينشوت واحسب رقمك قبل الإعلان الجاي.", 38, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it before your next boost</span>
<span>2. <b>Send</b> it to a friend who runs ads</span>
<span>3. <b>Follow</b> for Lesson 11 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 11 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="10", topic="Break-Even Math", tag="ANALYTICS", hook="Know your number before you boost a single post.",
             ar_topic="حساب نقطة التعادل", ar_hook="اعرف رقمك قبل ما تدفع قرش.")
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
