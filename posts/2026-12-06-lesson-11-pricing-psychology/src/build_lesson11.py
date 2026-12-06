"""Marketing Class lesson builder (Lesson 11: Pricing Psychology).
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
LESSON = "LESSON 11"; TOPIC = "PRICING PSYCHOLOGY"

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

# 2 what it is — same price, two ways to show it + the 3 tools
def tool(n, name, en, a):
    return f'''<div style="display:flex;gap:24px;align-items:center;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:20px 28px">{num(n)}<div style="flex:1;display:flex;flex-direction:column;gap:2px"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:16px"><span style="font-size:34px;font-weight:800">{name}</span><span lang="ar" dir="rtl" style="{AR}font-size:27px;font-weight:600;color:{MAROON}">{a}</span></div><span style="font-size:27px;color:{MUTED};line-height:1.35">{en}</span></div></div>'''
s2 = f'''
{h("Pricing psychology = how you <i style='color:" + MAROON + "'>show</i> a price changes how it feels.", 62)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">Customers don't check a price with a calculator. They compare it with what's next to it. You can't change the product today, but you can change the way the price is shown.</div>
<div style="font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}">3 TOOLS YOU'LL LEARN TODAY</div>
<div style="display:flex;flex-direction:column;gap:14px">
{tool(1, "Charm prices", "AED 99 instead of AED 100", "الـ 99")}
{tool(2, "Anchors", "the first price people see sets the scale", "السعر الأول")}
{tool(3, "Good / Better / Best", "3 choices, many pick the middle", "تلاتة خيارات")}
</div>
{ar("الناس ما بتحسب، الناس بتقارن.", 36, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE — café menu board mock-up + perfume shop
def mrow(size, price, hi=False):
    st = f"background:{MAROON};color:{CREAM};border-radius:10px" if hi else f"border-bottom:2px dashed {RULE}"
    tag = f'<span style="font-size:14px;font-weight:800;letter-spacing:0.12em;background:#D9B26A;color:{INK};border-radius:6px;padding:3px 8px;margin-left:10px">YOU</span>' if hi else ""
    return f'<div style="display:flex;justify-content:space-between;align-items:center;padding:14px 16px;{st}"><span style="font-size:24px;font-weight:700;display:flex;align-items:center">{size}{tag}</span><span style="font-size:24px;font-weight:800;font-variant-numeric:tabular-nums">{price}</span></div>'
menu = f"""<div style="width:370px;flex:none;background:#fff;border:3px solid {INK};border-radius:16px;padding:22px 20px 22px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};font-family:Inter,sans-serif">
<div style="text-align:center;font-size:20px;font-weight:800;letter-spacing:0.14em">ICED LATTE</div>
<div style="text-align:center;font-size:16px;color:{MUTED};margin:4px 0 12px">café menu board</div>
{mrow("Small", "AED 14")}
{mrow("Medium", "AED 18", True)}
{mrow("Large", "AED 24")}
<div style="margin-top:14px;font-size:17px;color:{MUTED};line-height:1.35;text-align:center">"Small is too little, large is too much."</div>
</div>"""
def step(lbl, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{lbl}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("Why you usually order <i style='color:" + MAROON + "'>the medium.</i>", 60)}
<div style="display:flex;gap:40px;align-items:center">
{menu}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("YOUR SIDE", "You didn't really choose a size. The small and large next to it made the medium feel just right.", "إنت ما اخترت، القائمة اختارت ليك")}
{step("THE CAFÉ'S SIDE", "The menu was built so the middle one feels safe. That's the one they want you to buy.", "الكافيه داير يبيع ليك الوسط")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;font-size:27px;font-weight:600;line-height:1.4"><b>The business side (example numbers):</b> a perfume shop sells one oud oil at AED 180, 20 a week = AED 3,600. It adds a small AED 120 size and an AED 320 gift set. Same 20 buyers: 3 small, 12 regular, 5 gift sets = <b>AED 4,120</b>. Same buyers, +AED 520.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 tool 1 — charm prices
def pricecard(p, note, bg, fg):
    return f'<div style="flex:1;background:{bg};color:{fg};border:2px solid {RULE};border-radius:22px;padding:26px 28px;display:flex;flex-direction:column;gap:8px"><span style="{SERIF}font-weight:800;font-size:68px;line-height:1">{p}</span><span style="font-size:25px;line-height:1.35;opacity:0.9">{note}</span></div>'
s4 = f'''
{h("Charm prices: <i style='color:" + MAROON + "'>99 feels smaller</i>", 66)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">We read left to right, and the first digit sticks. AED 99 starts with a 9, AED 100 starts with a 1 and has an extra digit. Only AED 1 apart, but one "feels" cheaper.</div>
<div style="font-size:30px;line-height:1.4"><b>Everyday example:</b> the supermarket shelf that says 9.95, never 10.</div>
<div style="font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}">SALON (EXAMPLE) · WHEN TO USE WHICH</div>
<div style="display:flex;gap:18px">
{pricecard("AED 79", "Blow-dry. Everyday deal: a charm price says “good value”.", PAPER, INK)}
{pricecard("AED 1,500", "Bridal package. Premium: a round number says “quality”.", MAROON, CREAM)}
</div>
{ar("الحاجة الرخيصة 99، والحاجة الفخمة رقم مدوّر.", 35, 700, MAROON)}
'''
page(4, "TOOL 1 · CHARM PRICES", s4)

# 5 tool 2 — anchors
def shelf(p, name, sub, big=False):
    return f'<div style="flex:1;background:{MAROON if big else PAPER};color:{CREAM if big else INK};border:2px solid {RULE};border-radius:22px;padding:24px 26px;display:flex;flex-direction:column;gap:6px"><span style="font-size:20px;font-weight:800;letter-spacing:0.14em;opacity:0.8">{sub}</span><span style="{SERIF}font-weight:800;font-size:58px;line-height:1">{p}</span><span style="font-size:25px;line-height:1.3">{name}</span></div>'
s5 = f'''
{h("Anchors: the first price <i style='color:" + MAROON + "'>sets the scale</i>", 62)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">The first number people see becomes their "normal". Everything after it is judged against it.</div>
<div style="font-size:30px;line-height:1.4"><b>Everyday example:</b> a car seller shows you the top model first. After that, the middle one suddenly looks reasonable.</div>
<div style="font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}">ABAYA STORE (EXAMPLE) · POST ORDER</div>
<div style="display:flex;gap:16px;align-items:stretch">
{shelf("AED 650", "Hand-embroidered", "SLIDE 1 · SHOW FIRST")}
<div style="display:flex;align-items:center">{ARROW}</div>
{shelf("AED 280", "Everyday abaya", "SLIDE 2 · NOW FEELS FAIR", True)}
</div>
<div style="display:flex;gap:22px;align-items:flex-start;background:{INK};color:{CREAM};border-radius:22px;padding:22px 30px"><span style="{SERIF}font-weight:800;font-size:46px;line-height:1;color:#D9B26A">!</span><span style="font-size:27px;font-weight:600;line-height:1.4">The anchor must be a real product at a real price. Never invent a "was AED 500" price. Fake discounts break trust fast.</span></div>
{ar("ورّي الغالي الأول، بس خليهو حقيقي.", 35, 700, MAROON)}
'''
page(5, "TOOL 2 · ANCHORS", s5)

# 6 tool 3 — good / better / best
def tier(name, price, what, a, mid=False):
    badge = f'<span style="align-self:flex-start;background:#D9B26A;color:{INK};font-size:18px;font-weight:800;letter-spacing:0.12em;padding:6px 12px;border-radius:8px">MOST PICKED</span>' if mid else '<span style="height:34px"></span>'
    return f'''<div style="flex:1;background:{MAROON if mid else PAPER};color:{CREAM if mid else INK};border:{"4px solid " + INK if mid else "2px solid " + RULE};border-radius:24px;padding:26px 24px;display:flex;flex-direction:column;gap:10px;{"transform:translateY(-14px);" if mid else ""}">
{badge}
<span style="font-size:28px;font-weight:800">{name}</span>
<span style="{SERIF}font-weight:800;font-size:54px;line-height:1">{price}</span>
<span style="font-size:24px;line-height:1.35;opacity:0.9">{what}</span>
<span lang="ar" dir="rtl" style="{AR}font-size:24px;font-weight:600;text-align:right;opacity:0.9">{a}</span>
</div>'''
s6 = f'''
{h("Good / Better / Best: <i style='color:" + MAROON + "'>sell the middle</i>", 58)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">With one option, people ask "buy or not?". With three, they ask "which one?". Many people skip the cheapest and the priciest, so make the middle the one you want to sell.</div>
<div style="font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}">NAIL SALON (EXAMPLE MENU)</div>
<div style="display:flex;gap:16px;align-items:flex-end;padding-top:14px">
{tier("Good", "AED 60", "Classic manicure", "الأساسي")}
{tier("Better", "AED 110", "Mani + pedi", "الأحسن", True)}
{tier("Best", "AED 180", "Spa set + gel", "الفخم")}
</div>
<div style="font-size:27px;line-height:1.4"><b>Make it work:</b> clear names, a clear gap in what you get, and mark the middle one.</div>
{ar("خلّي الخيار التاني هو النجم.", 35, 700, MAROON)}
'''
page(6, "TOOL 3 · GOOD / BETTER / BEST", s6)

# 7 put it together — before / after post
def postcard(title, lines, good):
    bd = f"4px solid {MAROON}" if good else f"2px solid {RULE}"
    lab = f'<span style="font-size:22px;font-weight:800;letter-spacing:0.16em;color:{MAROON if good else MUTED}">{title}</span>'
    body = "".join(f'<div style="font-size:27px;line-height:1.35;padding:8px 0;border-bottom:1px solid {RULE}">{l}</div>' for l in lines)
    return f'<div style="flex:1;background:{"#fff" if good else PAPER};border:{bd};border-radius:22px;padding:24px 26px;display:flex;flex-direction:column;gap:6px">{lab}{body}</div>'
s7 = f'''
{h("Rewrite one post today", 70)}
<div style="font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}">PERFUME SHOP POST (EXAMPLE)</div>
<div style="display:flex;gap:18px;align-items:stretch">
{postcard("BEFORE", ["New oud oil in stock", "Price? DM us", "<span style='color:" + MUTED + "'>Customer has to ask, then wait</span>"], False)}
{postcard("AFTER", ["<b>Gift set</b> · AED 320", "<b>50 ml</b> · AED 180 · most picked", "<b>30 ml</b> · AED 120", "Tap to order on WhatsApp"], True)}
</div>
<div style="background:{INK};color:{CREAM};border-radius:22px;padding:24px 30px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:22px;font-weight:800;letter-spacing:0.16em;color:#D9B26A">WHAT CHANGED</span>
<span style="font-size:28px;font-weight:600;line-height:1.45">The price is shown, not hidden. The gift set is listed first as the anchor. The middle size is marked. The next step is one tap away.</span>
</div>
{ar("ورّي السعر، رتّب الخيارات، وسهّل الطلب.", 35, 700, MAROON)}
'''
page(7, "PUT IT TOGETHER", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:35px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 pricing mistakes", 74)}
<div style="display:flex;flex-direction:column">
{mis("“Price? DM us”", "show the price; many people scroll away instead of asking")}
{mis("Fake “was” prices", "only show a discount that is real, from a real past price")}
{mis("Ten sizes, ten prices", "keep it to three clear choices")}
{mis("A sale every single week", "people learn to wait; keep sales rare and give a reason")}
</div>
{ar("السعر المخفي بطفّش الزبون، والتخفيض الدايم بعلّمو يستنى.", 33, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:35px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your pricing checklist", 78)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:44px 44px;display:flex;flex-direction:column;gap:30px">
{ck("Price shown in the post, not hidden")}
{ck("Everyday items: try a charm price (99)")}
{ck("Premium items: a round number")}
{ck("Show the top option first, for real")}
{ck("3 choices, middle one marked")}
{ck("Still above break-even? (Lesson 10)")}
</div>
{ar("اعمل سكرينشوت وراجع أسعارك الليلة.", 38, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it before you post your next price</span>
<span>2. <b>Send</b> it to a friend who runs a shop</span>
<span>3. <b>Follow</b> for Lesson 12 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 12 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="11", topic="Pricing Psychology", tag="STRATEGY", hook="Same product, same price. Show it better, sell more.",
             ar_topic="سيكولوجية التسعير", ar_hook="نفس السعر، بس طريقة عرضه بتفرق.")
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
