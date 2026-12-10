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
LESSON = "LESSON 15"; TOPIC = "BUNDLES &amp; UPSELLS"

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

# 2 what is it — average order + 3 ways
def way(n, title, sub, ex, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:22px 28px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:34px;font-weight:800">{title}</span><span style="font-size:27px;color:{MUTED};line-height:1.35">{sub}</span><span style="font-size:27px;font-weight:600;line-height:1.35"><b style="color:{GOLD}">Like:</b> {ex}</span>{ar(a, 26, 600, MAROON)}</div></div>'''
s2 = f'''
{h("Sell a bit <i style='color:" + MAROON + "'>more</i> to people who are already buying.", 64)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">Getting a new customer costs ads and time. Adding AED 10 to an order that's already happening costs almost nothing. 3 ways to do it:</div>
<div style="display:flex;flex-direction:column;gap:14px">
{way(1, "Bundle", "Put things together for one price", "a burger, fries and a drink = a meal", "لم حاجات مع بعض بي سعر واحد")}
{way(2, "Upsell", "Offer a bigger or better version", "“Medium or large?”", "حجم أكبر أو نسخة أحسن")}
{way(3, "Cross-sell", "Suggest something that goes with it", "a phone case with a new phone", "حاجة ماشة مع الحاجة الاشتراها")}
</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE — receipt mock-up
def rline(t, p, bold=False, col=INK):
    return f'<div style="display:flex;justify-content:space-between;font-size:24px;font-weight:{800 if bold else 600};color:{col}"><span>{t}</span><span>{p}</span></div>'
receipt = f'''<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:18px;padding:26px 26px 28px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:12px">
<div style="text-align:center;font-weight:800;font-size:22px;letter-spacing:0.16em">BURGER COUNTER</div>
<div style="text-align:center;font-size:18px;color:{MUTED}">Order #214 · 1:42 PM</div>
<div style="border-top:2px dashed {RULE}"></div>
{rline("Chicken burger", "22.00")}
<div style="background:#F3E6CF;border-radius:10px;padding:12px 14px;display:flex;flex-direction:column;gap:6px">
<span style="font-size:19px;font-weight:800;letter-spacing:0.1em;color:{MAROON}">“MAKE IT A MEAL?” YES</span>
{rline("+ Fries &amp; drink", "9.00", col=MAROON)}
</div>
<div style="border-top:2px dashed {RULE}"></div>
{rline("TOTAL (AED)", "31.00", True)}
<div style="text-align:center;font-size:18px;color:{MUTED}">Thank you!</div>
</div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f'''
{h("You came for a burger. <i style='color:" + MAROON + "'>You left with a meal.</i>", 62)}
<div style="display:flex;gap:40px;align-items:center">
{receipt}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("WHAT YOU WANTED", "One burger, AED 22.", "جيت داير برقر بس")}
{step("WHAT YOU HEARD", "“Make it a meal? Fries and a drink, only AED 9 more.”", "قالوا ليك: تخليها وجبة؟")}
{step("WHAT YOU PAID", "AED 31. And you were happy about it.", "دفعت 31 وطلعت مبسوط")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example):</b> a café has 100 orders a day. It starts asking “add a cookie for AED 5?” and 30 people say yes. That's AED 150 more a day, about AED 4,500 a month, from the same customers.</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# shared helpers for concept slides
def everyday(en, a):
    return f'''<div style="background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:20px 28px;display:flex;flex-direction:column;gap:4px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">YOU'VE SEEN THIS</span>
<span style="font-size:30px;font-weight:600;line-height:1.35">{en}</span>{ar(a, 26, 600, MUTED)}</div>'''
def rule3(items):
    out = ""
    for k, (t, s) in enumerate(items):
        out += f'<div style="display:flex;gap:22px;align-items:flex-start;padding:16px 0;border-top:2px solid {RULE}">{num(k+1)}<div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:31px;font-weight:800">{t}</span><span style="font-size:26px;color:{MUTED};line-height:1.35">{s}</span></div></div>'
    return f'<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{out}</div>'

# 4 bundle
def item(t, p):
    return f'<div style="display:flex;justify-content:space-between;font-size:28px;font-weight:600"><span>{t}</span><span>AED {p}</span></div>'
bundle_card = f'''<div style="display:flex;gap:22px;align-items:stretch">
<div style="flex:1;background:#fff;border:2px solid {RULE};border-radius:20px;padding:22px 26px;display:flex;flex-direction:column;gap:10px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.14em;color:{MUTED}">BOUGHT ONE BY ONE</span>
{item("Perfume", "180")}{item("Body mist", "60")}{item("Gift box", "20")}
<div style="border-top:2px solid {RULE};padding-top:8px;display:flex;justify-content:space-between;font-size:30px;font-weight:800"><span>Total</span><span>AED 260</span></div></div>
<div style="flex:1;background:{MAROON};color:{CREAM};border-radius:20px;padding:22px 26px;display:flex;flex-direction:column;gap:10px;justify-content:center">
<span style="font-weight:800;font-size:21px;letter-spacing:0.14em;color:#D9B26A">THE WINTER GIFT SET</span>
<span style="font-size:28px;font-weight:600;line-height:1.3">Perfume + mist, ready in a gift box</span>
<span style="{SERIF}font-weight:800;font-size:64px;line-height:1">AED 229</span>
<span style="font-size:24px;opacity:0.85">One easy “yes” instead of three decisions</span></div>
</div>'''
s4 = f'''
{h("Bundle: <i style='color:" + MAROON + "'>one price</i>, one yes", 68)}
{everyday("The meal deal. The “3 for 2” at the supermarket. The skincare set someone gave you as a gift.", "الوجبة الكاملة، أو اشتري 2 والتالتة مجاناً")}
<div style="font-size:26px;font-weight:700;color:{MUTED}">Example: a perfume shop</div>
{bundle_card}
{rule3([("Bundle what people already buy together", "Look at your last 20 orders and spot the pairs"), ("Give it a name and a clear price", "“Winter Gift Set, AED 229” beats “perfume + mist with discount”")])}
'''
page(4, "WAY 1 · BUNDLE", s4)

# 5 upsell
def tier(name, desc, price, pick=False):
    bg = MAROON if pick else "#fff"; fg = CREAM if pick else INK; bd = MAROON if pick else RULE
    tag = f'<span style="align-self:flex-start;background:{CREAM};color:{MAROON};font-weight:800;font-size:18px;letter-spacing:0.14em;padding:5px 10px;border-radius:6px">THE UPGRADE</span>' if pick else '<span style="height:30px"></span>'
    return f'''<div style="flex:1;background:{bg};color:{fg};border:2px solid {bd};border-radius:20px;padding:22px 26px;display:flex;flex-direction:column;gap:8px">{tag}
<span style="font-size:32px;font-weight:800">{name}</span><span style="font-size:25px;opacity:0.85;line-height:1.3">{desc}</span>
<span style="{SERIF}font-weight:800;font-size:56px;line-height:1">AED {price}</span></div>'''
s5 = f'''
{h("Upsell: a <i style='color:" + MAROON + "'>small step up</i> to something better", 66)}
{everyday("“Medium or large?” at the coffee counter. “Add express delivery?” when you order online.", "ميديم ولا لارج؟")}
<div style="font-size:26px;font-weight:700;color:{MUTED}">Example: a salon booking</div>
<div style="display:flex;gap:22px">
{tier("Haircut", "Cut only", "60")}
{tier("Cut + care", "Cut, wash and blow-dry", "85", True)}
</div>
{rule3([("The upgrade must be clearly better", "Customers should see what they get for the extra AED 25"), ("Offer it once they've said yes", "Not before. First the decision, then the upgrade")])}
'''
page(5, "WAY 2 · UPSELL", s5)

# 6 cross-sell
def pill(t, sub, main=False):
    bg = PAPER if main else "#fff"
    return f'<div style="flex:1;background:{bg};border:2px solid {MAROON if not main else RULE};border-radius:20px;padding:22px 26px;display:flex;flex-direction:column;gap:6px"><span style="font-weight:800;font-size:21px;letter-spacing:0.14em;color:{GOLD}">{sub}</span><span style="font-size:32px;font-weight:800;line-height:1.2">{t}</span></div>'
plus = f'<span style="{SERIF}font-weight:800;font-size:64px;color:{MAROON};align-self:center">+</span>'
s6 = f'''
{h("Cross-sell: the thing that <i style='color:" + MAROON + "'>goes with it</i>", 66)}
{everyday("You buy a new phone and they ask: “Screen protector and a case with that?”", "اشتريت تلفون؟ قالوا ليك: داير جراب معاهو؟")}
<div style="font-size:26px;font-weight:700;color:{MUTED}">Example: an abaya store</div>
<div style="display:flex;gap:18px;align-items:stretch">
{pill("Black abaya<br>AED&nbsp;280", "THEY'RE BUYING", True)}
{plus}
{pill("Matching shayla<br>AED&nbsp;45", "YOU SUGGEST")}
</div>
{rule3([("Make it related and cheaper", "Rule of thumb: the add-on is a small part of the main price"), ("Suggest ONE thing, not five", "One clear idea gets a yes. A long list gets “I'll think about it”")])}
'''
page(6, "WAY 3 · CROSS-SELL", s6)

# 7 where to ask + copy-ready lines
def moment(where, line, a):
    return f'''<div style="display:flex;flex-direction:column;gap:6px;padding:18px 0;border-top:2px solid {RULE}">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{where}</span>
<span style="font-size:30px;font-weight:600;line-height:1.35">{line}</span>{ar(a, 26, 600, MAROON)}</div>'''
chat = f'''<div style="display:flex;flex-direction:column;gap:12px;background:#ECE3D3;border-radius:22px;padding:22px 24px">
<div style="align-self:flex-start;background:#fff;border-radius:16px 16px 16px 4px;padding:12px 18px;font-size:26px;font-weight:600">I'll take the black abaya, size 54</div>
<div style="align-self:flex-end;max-width:80%;background:{MAROON};color:{CREAM};border-radius:16px 16px 4px 16px;padding:12px 18px;font-size:26px;font-weight:600;line-height:1.35">Great choice! Want the matching shayla too? It's AED&nbsp;45 with this abaya.</div>
<div style="align-self:flex-start;background:#fff;border-radius:16px 16px 16px 4px;padding:12px 18px;font-size:26px;font-weight:600">Yes, add it</div>
</div>'''
s7 = f'''
{h("When to ask: <i style='color:" + MAROON + "'>right after the yes</i>", 66)}
<div style="font-size:26px;font-weight:700;color:{MUTED}">Copy this into your WhatsApp replies</div>
{chat}
{ar("اختيار سمح! داير الطرحة الماشة معاها؟ بي 45 درهم بس.", 30, 700, MAROON)}
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
{moment("ON YOUR MENU OR PRICE LIST", "Show the set or the meal first, single items after.", "ورّي الباقة الأول")}
{moment("AFTER THEY BUY", "A thank-you message with one matching item for next time.", "رسالة شكر ومعاها اقتراح واحد")}
</div>
'''
page(7, "HOW TO ASK", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:35px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes that make it feel pushy", 66)}
<div style="display:flex;flex-direction:column">
{mis("Bundling old stock nobody wants", "bundle what customers already buy together")}
{mis("Asking again after they said no", "ask once, smile, move on")}
{mis("Offering five add-ons at once", "one suggestion that fits their order")}
{mis("Discounting the set below your profit", "check your break-even first (Lesson 10)")}
</div>
{ar("اسأل مرة واحدة بس. الزبون المرتاح برجع تاني.", 34, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:35px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your bigger-order checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:28px">
{ck("Find the pairs in your last 20 orders")}
{ck("1 named bundle with a clear price")}
{ck("1 upgrade that's clearly better")}
{ck("1 add-on per product, ready to suggest")}
{ck("Ask right after the yes, only once")}
{ck("Every price still above break-even")}
</div>
{ar("اعمل سكرينشوت وجرب مع زبونك الجاي.", 40, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it before your next sale</span>
<span>2. <b>Send</b> it to a friend with a shop</span>
<span>3. <b>Follow</b> for Lesson 16 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 16 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="15", topic="Bundles &amp; Upsells", tag="SALES STRATEGY", hook="Same customers. Bigger orders. Here's how.",
             ar_topic="الباندل والأبسيل", ar_hook="نفس الزباين، بس الطلب أكبر.")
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
