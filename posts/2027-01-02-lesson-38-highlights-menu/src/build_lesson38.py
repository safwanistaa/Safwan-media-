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
LESSON = "LESSON 38"; TOPIC = "HIGHLIGHTS"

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
s2 = f'''
{h("Your Highlights are your <i style='color:" + MAROON + "'>shop window.</i>", 70)}
<div style="display:flex;gap:20px">
{card("STORY", "Gone after 24 hours. Seen by people who already follow you.", "الستوري بيمشي بعد ٢٤ ساعة")}
{card("HIGHLIGHT", "The circles under your bio. The stories you pick stay there.", "الهايلايت بيفضل في بروفايلك", True)}
</div>
<div style="font-size:30px;line-height:1.4">A <b>sales menu</b> = 4 or 5 Highlights that answer a new visitor's questions before they even DM you:</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px 30px;font-size:30px;font-weight:700;color:{MAROON}">
<span>What do you sell?</span><span>How much is it?</span><span>Can I trust you?</span><span>How do I order?</span>
</div>
{ar("الزول بيشوف بروفايلك ثواني بس. خلي الهايلايتس ترد عليهو.", 32, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
def circ(label, icon, hot=False):
    return f'''<div style="display:flex;flex-direction:column;align-items:center;gap:6px;width:72px">
<span style="width:66px;height:66px;border-radius:50%;border:3px solid {MAROON if hot else RULE};background:{PAPER};display:flex;align-items:center;justify-content:center;box-sizing:border-box">{icon}</span>
<span style="font-size:15px;font-weight:{800 if hot else 600};color:{INK}">{label}</span></div>'''
def ic(path):
    return f'<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
I_START = ic('<circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/>')
I_PRICE = ic('<path d="M3 12l9-9h8v8l-9 9z"/><circle cx="16" cy="8" r="1.5"/>')
I_REV = ic('<path d="M12 3l2.7 5.6 6.1.8-4.5 4.2 1.1 6-5.4-3-5.4 3 1.1-6L3.2 9.4l6.1-.8z"/>')
I_ORDER = ic('<path d="M4 6h2l2 10h10l2-7H7"/><circle cx="10" cy="19" r="1.3"/><circle cx="17" cy="19" r="1.3"/>')
I_FAQ = ic('<path d="M9 9a3 3 0 1 1 4 2.8c-.7.3-1 .9-1 1.7v.5"/><path d="M12 17h.01"/>')
phone = f"""<div style="width:440px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:28px 22px 26px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:14px">
<div style="display:flex;align-items:center;gap:16px">
<span style="width:78px;height:78px;border-radius:50%;background:{RULE};flex:none"></span>
<div style="display:flex;flex-direction:column;gap:2px"><span style="font-size:22px;font-weight:800">Sweet Corner Bakery</span><span style="font-size:17px;color:{MUTED};line-height:1.3">Birthday cakes · Al Barsha<br>Order on WhatsApp</span></div>
</div>
<div style="display:flex;justify-content:space-between">{circ("Start", I_START)}{circ("Prices", I_PRICE, True)}{circ("Reviews", I_REV, True)}{circ("Order", I_ORDER, True)}{circ("FAQ", I_FAQ)}</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:16px;padding:14px 16px;display:flex;flex-direction:column;gap:4px">
<span style="font-size:15px;font-weight:800;letter-spacing:0.12em;color:{GOLD}">PRICES</span>
<span style="font-size:19px;font-weight:600;line-height:1.35">Chocolate cake, 1 kg · AED 120<br>Name on top · free</span>
</div>
<div style="display:flex;gap:4px">{''.join(f'<span style="flex:1;aspect-ratio:1;background:{RULE};border-radius:4px"></span>' for _ in range(3))}</div>
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 26, 600, MAROON)}</div>'
s3 = f"""
{h("You've done this. <i style='color:" + MAROON + "'>Tap, tap, order.</i>", 66)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:22px">
{step("YOU SAW A REEL", "A cake shop you didn't know. You tapped the name.", "شفت ريل لمحل كيك وفتحت البروفايل")}
{step("YOU TAPPED 3 CIRCLES", "Prices: AED 120. Reviews: happy mums. Order: send a WhatsApp.", "السعر، الريفيوز، وكيف تطلب")}
{step("YOU ORDERED", "No “how much?” DM. No waiting.", "طلبت طوالي بدون ما تسأل")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:22px 32px;font-size:27px;font-weight:600;line-height:1.4"><b>The business side (example):</b> a salon got about 20 “how much?” DMs a day. After adding Prices and How-to-book Highlights, those DMs fell to 6 a day, and more chats started with “I want to book” (illustrative).</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 STEP 1 pick 5 circles
def row(n, name, q, a):
    return f'<div style="display:flex;gap:22px;align-items:center;border-top:2px solid {RULE};padding:14px 0">{num(n)}<div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:32px;font-weight:800;color:{MAROON}">{name}</span><span style="font-size:26px;color:{MUTED};line-height:1.3">{q}</span></div><span lang="ar" dir="rtl" style="{AR}font-size:25px;font-weight:600;color:{INK};width:250px;text-align:right;line-height:1.4">{a}</span></div>'
s4 = f'''
{h("Pick 5 circles, in <i style='color:" + MAROON + "'>buyer order</i>", 70)}
<div style="font-size:29px;line-height:1.4">Like a restaurant menu: what's on it, the price, then how to pay. Left to right, the way a new visitor thinks.</div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
{row(1, "Start here", "Who you are and what you sell, in 3 stories", "إنت منو وبتبيع شنو")}
{row(2, "Prices", "Your best sellers with the price on them", "الأسعار واضحة")}
{row(3, "Reviews", "Real messages from happy customers", "كلام الزبائن")}
{row(4, "How to order", "The 3 steps, from DM to delivery", "تطلب كيف")}
{row(5, "FAQ", "Delivery areas, timings, sizes, returns", "الأسئلة المتكررة")}
</div>
'''
page(4, "STEP 1 · THE MENU", s4)

# 5 STEP 2 fill each one
def fill(t, en, a):
    return f'<div style="flex:1;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:24px 26px;display:flex;flex-direction:column;gap:8px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{t}</span><span style="font-size:28px;font-weight:600;line-height:1.35">{en}</span><span lang="ar" dir="rtl" style="{AR}font-size:24px;font-weight:600;line-height:1.5;text-align:right;color:{MAROON}">{a}</span></div>'
s5 = f'''
{h("Fill each circle with <i style='color:" + MAROON + "'>answers</i>", 72)}
<div style="font-size:29px;line-height:1.4">Post a story that answers one question, then add it to the right Highlight. Example: an abaya store.</div>
<div style="display:flex;gap:18px">
{fill("PRICES", "One story per best seller: photo, name, price, sizes.", "صورة، اسم، سعر، مقاسات")}
{fill("REVIEWS", "Screenshots of kind messages. Ask first, hide the names.", "استأذن الزبون وغطي اسمو")}
</div>
<div style="display:flex;gap:18px">
{fill("HOW TO ORDER", "1. Send the photo. 2. Tell us your size. 3. Pay on delivery.", "رسل الصورة، المقاس، وادفع عند الاستلام")}
{fill("FAQ", "“Do you deliver to Sharjah?” Answer it once, save it forever.", "جاوب مرة واحدة وخلاص")}
</div>
'''
page(5, "STEP 2 · WHAT GOES IN", s5)

# 6 STEP 3 names + covers
def nm(bad, good):
    x = f'<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{MUTED}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:grid;grid-template-columns:40px 1fr 60px 1fr;align-items:center;gap:10px;border-top:2px solid {RULE};padding:16px 0">{x}<span style="font-size:30px;font-weight:600;color:{MUTED};text-decoration:line-through">{bad}</span><span style="display:flex;justify-content:center">{ARROW}</span><span style="font-size:32px;font-weight:800;color:{MAROON}">{good}</span></div>'
s6 = f'''
{h("Clear names, <i style='color:" + MAROON + "'>matching covers</i>", 72)}
<div style="font-size:29px;line-height:1.4">A visitor should know what's inside without tapping. One or two plain words each.</div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
{nm("Vibes", "Prices")}
{nm("Eid 2024", "Reviews")}
{nm("Misc 3", "How to order")}
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;font-size:28px;font-weight:600;line-height:1.4"><b>Covers:</b> same background colour and one simple icon each, so the row looks like one shop sign. Most important circle first: many people never swipe the row.</div>
{ar("أسماء واضحة، وأغلفة بنفس اللون.", 33, 700, MAROON)}
'''
page(6, "STEP 3 · NAMES & COVERS", s6)

# 7 STEP 4 keep it fresh
def tl(when, en, a):
    return f'<div style="display:flex;gap:24px;align-items:flex-start;border-top:2px solid {RULE};padding:18px 0"><span style="width:190px;flex:none;font-weight:800;font-size:22px;letter-spacing:0.14em;color:{GOLD};padding-top:6px">{when}</span><div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:30px;font-weight:600;line-height:1.35">{en}</span>{ar(a, 25, 600, MAROON)}</div></div>'
s7 = f'''
{h("Keep the menu <i style='color:" + MAROON + "'>up to date</i>", 74)}
<div style="font-size:29px;line-height:1.4">A menu with last year's prices loses trust. Three small habits keep it fresh.</div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
{tl("EVERY DAY", "A customer asks something new? Answer in a story, save it to FAQ.", "أي سؤال جديد، جاوبو في ستوري واحفظو")}
{tl("EVERY WEEK", "Add your best new review to Reviews.", "زيد ريفيو جديد كل أسبوع")}
{tl("EVERY MONTH", "Delete old prices, ended offers and blurry stories.", "امسح الأسعار القديمة والعروض الخلصت")}
</div>
{ar("المنيو القديم بيخلي الزبون يشك.", 34, 700, MAROON)}
'''
page(7, "STEP 4 · KEEP IT FRESH", s7)

# 8 mistakes
s8 = f'''
{h("4 mistakes that hide your menu", 74)}
<div style="display:flex;flex-direction:column">
{mis("Highlights named by dates and trips", "name them by the question they answer")}
{mis("Old prices and offers that ended", "clean them out once a month")}
{mis("40 stories in one circle", "keep the best 5 to 10. Nobody taps 40 times")}
{mis("No “How to order” circle", "it's the one that turns visitors into orders")}
</div>
{ar("الهايلايت مش ألبوم ذكريات، ده منيو.", 35, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
s9 = f'''
{h("Your Highlights checklist", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("Start here · Prices · Reviews · Order · FAQ")}
{ck("In buyer order, left to right")}
{ck("Plain names, one or two words")}
{ck("Same cover colour, one icon each")}
{ck("5 to 10 stories per circle")}
{ck("Every new question → a story → FAQ")}
{ck("Monthly clean-up of old prices")}
</div>
{ar("اعمل سكرينشوت، ورتب الهايلايتس الليلة.", 36, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA (+ workshop line until 16 Jan 2027)
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:16px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your profile clean-up</span>
<span>2. <b>Send</b> it to a friend with a shop</span>
<span>3. <b>Follow</b> for Lesson 39 tomorrow</span>
</div>
<div style="border:3px solid {GOLD};border-radius:24px;padding:20px 34px;display:flex;flex-direction:column;gap:4px">
<span style="font-size:29px;font-weight:700;line-height:1.35">Want the full basics? Join my live workshop, <b style="color:{MAROON};white-space:nowrap">Sat 16 Jan</b>.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:29px;font-weight:600;text-align:right;color:{MAROON}">ورشتي «مدخل إلى عالم التسويق»، السبت ١٦ يناير</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 39 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="38", topic="Highlights Menu", tag="INSTAGRAM", hook="Turn your profile into a menu that sells.",
             ar_topic="الهايلايتس كمنيو", ar_hook="خلّي بروفايلك زي المنيو.")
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
