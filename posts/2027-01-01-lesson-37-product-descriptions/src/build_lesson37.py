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
LESSON = "LESSON 37"; TOPIC = "PRODUCT COPY"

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
def fb(feat, ben, a):
    return f'''<div style="display:grid;grid-template-columns:1fr 60px 1fr;align-items:center;border-top:2px solid {RULE};padding:18px 0;gap:10px">
<span style="font-size:29px;font-weight:600;line-height:1.3;color:{MUTED}">{feat}</span>
<span style="display:flex;justify-content:center">{ARROW}</span>
<div style="display:flex;flex-direction:column;gap:4px"><span style="font-size:29px;font-weight:800;line-height:1.3;color:{MAROON}">{ben}</span><span lang="ar" dir="rtl" style="{AR}font-size:24px;font-weight:600;line-height:1.45;text-align:right;color:{MUTED}">{a}</span></div></div>'''
s2 = f'''
{h("People don't buy <i style='color:" + MAROON + "'>features.</i> They buy what they get.", 64)}
<div style="display:flex;gap:20px">
{card("FEATURE", "What the product <b>is</b>. Size, material, ingredients.", "المنتج مصنوع من شنو")}
{card("BENEFIT", "What it <b>does for the buyer</b>. The better day they get.", "الزبون بستفيد شنو", True)}
</div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
<div style="display:grid;grid-template-columns:1fr 60px 1fr;gap:10px;padding-bottom:10px;font-size:22px;font-weight:800;letter-spacing:0.14em;color:{GOLD}"><span>FEATURE</span><span></span><span>BENEFIT</span></div>
{fb("Phone with a 5,000 mAh battery", "Lasts from breakfast to bedtime", "الشحن بقعد معاك لآخر اليوم")}
{fb("Shoes with memory-foam soles", "Stand 8 hours at work, feet still OK", "تقيف اليوم كلو وكرعينك مرتاحة")}
</div>
<div style="font-size:30px;line-height:1.4">A good product description turns each feature into a benefit, in a few short lines.</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
def listing(title, lines, price, win=False):
    ls = "".join(f'<span style="font-size:19px;line-height:1.35;color:{INK if win else MUTED}">{l}</span>' for l in lines)
    badge = f'<span style="align-self:flex-start;background:{MAROON};color:{CREAM};font-size:15px;font-weight:800;letter-spacing:0.1em;padding:4px 10px;border-radius:6px">YOU PICKED THIS</span>' if win else ""
    return f'''<div style="display:flex;gap:14px;border:2px solid {MAROON if win else RULE};border-radius:18px;padding:14px;background:{"#FBF3F3" if win else "#fff"}">
<span style="width:84px;height:110px;flex:none;border-radius:12px;background:{RULE};display:flex;align-items:center;justify-content:center"><svg width="40" height="64" viewBox="0 0 20 32" fill="none" stroke="{MUTED}" stroke-width="1.6"><rect x="4" y="1" width="12" height="4" rx="1"/><rect x="2" y="5" width="16" height="26" rx="4"/></svg></span>
<div style="flex:1;display:flex;flex-direction:column;gap:4px">{badge}<span style="font-size:21px;font-weight:800;line-height:1.2">{title}</span>{ls}<span style="font-size:20px;font-weight:800;color:{MAROON}">{price}</span></div></div>'''
phone = f"""<div style="width:430px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:26px 20px 28px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:14px">
<span style="font-size:24px;font-weight:800;padding:0 4px">Water bottles</span>
{listing("Steel bottle 750 ml", ["Double wall. Stainless steel. Leak-proof lid."], "AED 60")}
{listing("Steel bottle 750 ml", ["Ice still in it at 4 PM.", "Throw it in your bag, no wet laptop."], "AED 60", True)}
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MAROON)}</div>'
s3 = f"""
{h("Same bottle. Same price. You picked <i style='color:" + MAROON + "'>one.</i>", 66)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("THE FIRST ONE", "Told you what it is. You had to imagine the rest.", "قال ليك مصنوع من شنو وبس")}
{step("THE SECOND ONE", "Showed you your own day with it. Easy choice.", "وراك يومك معاهو، وطوالي اخترتو")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;font-size:28px;font-weight:600;line-height:1.4"><b>The business side (example):</b> a perfume shop rewrote the text of 10 products in its WhatsApp catalogue. Same photos, same prices. Catalogue orders went from <b>8 to 14 a week</b> (illustrative).</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 STEP 1 list the facts
facts = [("Fabric", "Linen blend"), ("Sizes", "52, 54, 56, 58"), ("Detail", "2 hidden side pockets"), ("Care", "Machine wash, no ironing"), ("Price", "AED 280")]
ft = ""
for k, v in facts:
    ft += f'<div style="display:grid;grid-template-columns:200px 1fr;align-items:center;border-top:2px solid {RULE};padding:14px 0;font-size:30px"><span style="font-weight:800;color:{GOLD};font-size:23px;letter-spacing:0.14em">{k.upper()}</span><span style="font-weight:600">{v}</span></div>'
s4 = f'''
{h("First, write down <i style='color:" + MAROON + "'>the facts</i>", 74)}
<div style="font-size:30px;line-height:1.4">Pick one product. List everything true about it, no nice words yet. Example: a summer abaya.</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:22px 34px 10px">{ft}</div>
<div style="font-size:29px;line-height:1.4"><b>Stuck?</b> Read your last 20 DMs. The questions customers ask are the facts they care about.</div>
{ar("أكتب الحقائق أول: القماش، المقاسات، السعر.", 33, 700, MAROON)}
'''
page(4, "STEP 1 · THE FACTS", s4)

# 5 STEP 2 so what?
def sw(feat, ben):
    pill = f'<span style="font-size:22px;font-weight:800;color:{GOLD};border:2px solid {GOLD};border-radius:20px;padding:4px 12px;white-space:nowrap">So what?</span>'
    return f'<div style="display:grid;grid-template-columns:300px 150px 1fr;align-items:center;gap:14px;border-top:2px solid {RULE};padding:18px 0"><span style="font-size:29px;font-weight:600;color:{MUTED};line-height:1.3">{feat}</span>{pill}<span style="font-size:30px;font-weight:800;color:{MAROON};line-height:1.3">{ben}</span></div>'
s5 = f'''
{h("Ask <i style='color:" + MAROON + "'>“So what?”</i> after every fact", 72)}
<div style="font-size:30px;line-height:1.4">Read each fact like a busy customer would. Keep asking until you reach something they feel.</div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
{sw("Linen blend", "Stays cool in the August heat")}
{sw("2 hidden pockets", "Phone and keys with you, no bag needed")}
{sw("Machine wash, no ironing", "Wash it Friday, wear it Saturday")}
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:22px 30px;font-size:29px;font-weight:600;line-height:1.4">Handy bridge words: “<b>so you can…</b>” and “<b>which means…</b>”</div>
{ar("بعد كل ميزة اسأل: وبعدين؟ الزبون بستفيد شنو؟", 33, 700, MAROON)}
'''
page(5, "STEP 2 · SO WHAT?", s5)

# 6 STEP 3 the 3-line formula
def line(n, label, txt):
    return f'<div style="display:flex;gap:22px;align-items:flex-start">{num(n)}<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{label}</span><span style="font-size:31px;font-weight:600;line-height:1.35">{txt}</span></div></div>'
s6 = f'''
{h("Write it in <i style='color:" + MAROON + "'>3 short lines</i>", 76)}
<div style="display:flex;flex-direction:column;gap:22px">
{line(1, "WHO + WHEN", "The person and the moment it's for.")}
{line(2, "THE BIG BENEFIT", "The one thing they'll feel first.")}
{line(3, "THE PROOF", "The fact that makes line 2 believable.")}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:26px 32px;display:flex;flex-direction:column;gap:8px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">THE SUMMER ABAYA</span>
<span style="font-size:30px;font-weight:600;line-height:1.4">For school runs and long summer days.<br>Stays cool, and your phone and keys go in the hidden pockets.<br>Linen blend, machine wash, no ironing.</span>
<span style="font-size:30px;font-weight:800;color:{MAROON}">AED 280 · Sizes 52–58 · Reply SUMMER to order</span>
</div>
'''
page(6, "STEP 3 · THE FORMULA", s6)

# 7 STEP 4 three places
s7 = f'''
{h("One product, <i style='color:" + MAROON + "'>three places</i>", 76)}
<div style="font-size:30px;line-height:1.4">Same 3 lines, cut to fit where people read them.</div>
<div style="display:flex;flex-direction:column;gap:18px">
<div style="display:flex;gap:18px">
{card("WEBSITE", "3 lines on top, then all the facts below: sizes, care, delivery.", "فوق ٣ سطور، وتحت كل التفاصيل")}
{card("WHATSAPP CATALOGUE", "Lines 1 and 2 + price. Short, it's read in a chat.", "سطرين والسعر، قصير")}
</div>
{card("INSTAGRAM CAPTION", "Line 2 becomes the first line (the hook), then lines 1 and 3, then one action: “DM SUMMER”.", "السطر التاني يبقى أول سطر في الكابشن", True)}
</div>
{ar("نفس الكلام، بس فصّلو على المكان.", 34, 700, MAROON)}
'''
page(7, "STEP 4 · WHERE IT GOES", s7)

# 8 mistakes
s8 = f'''
{h("4 mistakes that make products invisible", 70)}
<div style="display:flex;flex-direction:column">
{mis("“Premium quality, best price”", "every shop says it. Show the difference instead")}
{mis("Copying the supplier's text", "it's written for shops, not for your customer")}
{mis("Only a list of specs", "keep the specs, but put 3 benefit lines on top")}
{mis("A long paragraph in WhatsApp", "2 lines and the price. Details if they ask")}
</div>
{ar("ما تكتب «جودة عالية»، وريهو الفرق.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
s9 = f'''
{h("Your product-copy checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("List the facts first")}
{ck("Ask “So what?” after each one")}
{ck("Line 1: who + when")}
{ck("Line 2: the big benefit")}
{ck("Line 3: the proof")}
{ck("Price + one clear action")}
{ck("Cut it to fit each place")}
</div>
{ar("اعمل سكرينشوت، وأكتب وصف منتج واحد الليلة.", 36, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA (+ workshop line until 16 Jan 2027)
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:16px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your next product</span>
<span>2. <b>Send</b> it to a friend with a shop</span>
<span>3. <b>Follow</b> for Lesson 38 tomorrow</span>
</div>
<div style="border:3px solid {GOLD};border-radius:24px;padding:20px 34px;display:flex;flex-direction:column;gap:4px">
<span style="font-size:29px;font-weight:700;line-height:1.35">New to marketing? Join my live workshop, <b style="color:{MAROON};white-space:nowrap">Sat 16 Jan</b>.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:29px;font-weight:600;text-align:right;color:{MAROON}">ورشتي «مدخل إلى عالم التسويق»، السبت ١٦ يناير</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 38 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="37", topic="Product Descriptions", tag="COPYWRITING", hook="Stop listing specs. Sell the better day.",
             ar_topic="وصف المنتج البيبيع", ar_hook="ما تعدد المواصفات، قول الفايدة.")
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
