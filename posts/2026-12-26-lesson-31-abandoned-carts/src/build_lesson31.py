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
LESSON = "LESSON 31"; TOPIC = "ABANDONED CARTS"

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


def flowbox(t, a, hi=False):
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK; sub = "#EFE4D2" if hi else MUTED
    return f'<div style="flex:1;background:{bg};color:{fg};border:2px solid {MAROON if hi else RULE};border-radius:20px;padding:22px 16px;display:flex;flex-direction:column;gap:6px;align-items:center;text-align:center"><span style="font-size:27px;font-weight:700;line-height:1.25">{t}</span><span lang="ar" dir="rtl" style="{AR}font-size:24px;font-weight:600;color:{sub}">{a}</span></div>'

# 2 WHAT IT IS
ARR = f'<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{GOLD}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" style="flex:none"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>'
s2 = f'''
{h("An abandoned cart = someone <i style='color:" + MAROON + "'>almost bought</i>, then left.", 62)}
<div style="display:flex;gap:10px;align-items:center">
{flowbox("Adds to cart", "ضاف للسلة")}{ARR}{flowbox("Leaves", "مرق")}{ARR}{flowbox("Gets a reminder", "جاتو رسالة", True)}{ARR}{flowbox("Finishes the order", "كمّل الطلب")}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:26px 34px;display:flex;flex-direction:column;gap:12px">
<span style="font-size:30px;font-weight:600;line-height:1.4">A <b style="color:{MAROON}">cart reminder</b> is a short email or WhatsApp message that brings them back to finish.</span>
<span style="font-size:30px;font-weight:600;line-height:1.4">Most of them didn't say no. A call came, the baby cried, the delivery fee surprised them. <b>They just need a nudge.</b></span>
</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4"><b style="color:{GOLD}">No website?</b> Same idea: someone who asked “how much?” in your DMs and went quiet is an abandoned cart too.</div>
{ar("الزول ده كان قريب يشتري. رسالة صغيرة بترجّعو.", 34, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
def mailrow(sender, subj, prev, t, bold=False, hi=False):
    bg = "#FFF7E8" if hi else "#fff"
    fw = 800 if bold else 600
    return f'<div style="display:flex;gap:12px;align-items:flex-start;padding:14px 10px;border-bottom:1px solid #E3DACB;background:{bg};border-radius:10px"><span style="width:38px;height:38px;border-radius:50%;background:{GOLD if hi else "#D9CFBF"};flex:none"></span><div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:3px"><div style="display:flex;justify-content:space-between"><span style="font-size:18px;font-weight:{fw}">{sender}</span><span style="font-size:16px;color:{MUTED}">{t}</span></div><span style="font-size:18px;font-weight:{fw};line-height:1.25">{subj}</span><span style="font-size:16px;color:{MUTED};line-height:1.25">{prev}</span></div></div>'
phone = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:24px 16px 22px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:6px">
<div style="display:flex;justify-content:space-between;padding:0 10px 8px"><span style="font-size:24px;font-weight:800">Inbox</span><span style="font-size:18px;color:{MUTED};padding-top:4px">9:02 AM</span></div>
{mailrow("Sneaker Corner", "Still thinking about these?", "Your size 42 is waiting. Tap to finish your order.", "8:55", True, True)}
{mailrow("Bank", "Your monthly statement", "Your statement is ready to view.", "Yesterday")}
{mailrow("Gym", "New class this week", "Try our new 7 AM class.", "Mon")}
<div style="margin-top:10px;background:#E7F5EC;border-radius:18px 18px 18px 4px;padding:14px 16px;font-size:18px;line-height:1.35;align-self:flex-start;max-width:330px">Hi! You left the white sneakers (size 42) in your cart. Any question about size or delivery?</div>
<div style="background:{INK};color:#fff;border-radius:18px 18px 4px 18px;padding:12px 16px;font-size:18px;line-height:1.35;align-self:flex-end">Do they run small?</div>
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("You left those sneakers. <i style='color:" + MAROON + "'>They didn't forget you.</i>", 60)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:24px">
{step("LAST NIGHT", "You added them, then got busy.", "ضفتها للسلة وبعدين اتلهيت")}
{step("NEXT MORNING", "An email with the exact shoe and your size.", "جاتك رسالة فيها نفس الجزمة ومقاسك")}
{step("THEN", "One question answered, and you ordered.", "سألت سؤال واحد، ردّو عليك، وطلبت")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example numbers):</b> an online perfume shop sees 200 carts left a month. Three short reminders bring back 20 of them. 20 orders × AED 250 = <b>AED 5,000 a month</b> from people who were already leaving.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 STEP 1 — get the contact first
def rw(name, ex, a, hi=False):
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK; sub = "#EFE4D2" if hi else MUTED
    return f'''<div style="background:{bg};color:{fg};border:2px solid {MAROON if hi else RULE};border-radius:22px;padding:20px 30px;display:flex;flex-direction:column;gap:4px">
<span style="{SERIF}font-weight:800;font-size:38px">{name}</span>
<span style="font-size:27px;color:{sub};line-height:1.35">{ex}</span>
<div lang="ar" dir="rtl" style="{AR}font-size:26px;font-weight:600;text-align:right;color:{sub}">{a}</div></div>'''
s4 = f'''
{h("You can only remind people <i style='color:" + MAROON + "'>you can reach</i>", 64)}
<div style="display:flex;flex-direction:column;gap:14px">
{rw("Ask first, at the start", "Website: email or WhatsApp number is the first box at checkout, before address and payment.", "اسأل عن الإيميل أو الرقم في أول خطوة", True)}
{rw("Ask permission", "A clear tick: “Send me order updates and reminders.” No tick, no message.", "خُد الإذن الأول، من غير إذن ما في رسائل")}
{rw("DM shops: the chat is the cart", "Abaya store: label every “how much?” chat that didn't order as “Asked, no order”.", "أي زول سأل عن السعر وما طلب، علّم عليهو")}
</div>
<div style="font-size:27px;font-weight:600;line-height:1.4"><b style="color:{GOLD}">Tip:</b> many online-shop platforms have a cart-reminder setting. Look for “abandoned checkout” in your settings before you build anything.</div>
'''
page(4, "STEP 1 · GET THE CONTACT", s4)

# 5 STEP 2 — the 3-message timing
tl = [("ABOUT 1 HOUR", "“Forgot something?”", "Photo of the item, its size, one button back to the cart."),
      ("NEXT DAY", "“Any questions?”", "Answer the big worries: size, delivery time, returns (Lesson 25)."),
      ("DAY 3", "“Last reminder”", "Say it's the last one. Optional: a small bonus, not a big discount (Lesson 30).")]
tr = ""
for d_, a_, b_ in tl:
    tr += f'<div style="display:grid;grid-template-columns:240px 1fr;gap:24px;border-top:2px solid {RULE};padding:22px 0"><span style="font-weight:800;font-size:24px;letter-spacing:0.12em;color:{GOLD};padding-top:6px">{d_}</span><div style="display:flex;flex-direction:column;gap:4px"><span style="{SERIF}font-size:40px;font-weight:800;color:{MAROON};line-height:1.2">{a_}</span><span style="font-size:28px;color:{MUTED};line-height:1.35">{b_}</span></div></div>'
s5 = f'''
{h("Send 3 messages, <i style='color:" + MAROON + "'>then stop</i>", 74)}
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{tr}</div>
<div style="font-size:29px;font-weight:600;line-height:1.4">These timings are a rule of thumb. Test your own (Lesson 14). If they buy, <b style="color:{MAROON}">the reminders stop</b> right away.</div>
{ar("تلاتة رسايل وبس. الرابعة بقت إزعاج.", 34, 700, MAROON)}
'''
page(5, "STEP 2 · THE TIMING", s5)

# 6 STEP 3 — write it
def part(n, t, ex):
    return f'<div style="display:flex;gap:22px;align-items:center">{num(n)}<div style="display:flex;flex-direction:column;gap:2px"><span style="font-size:31px;font-weight:800;line-height:1.25">{t}</span><span style="font-size:26px;color:{MUTED};line-height:1.3">{ex}</span></div></div>'
s6 = f'''
{h("Write it like a <i style='color:" + MAROON + "'>helpful shop assistant</i>", 64)}
<div style="display:flex;flex-direction:column;gap:20px">
{part(1, "Their name + what they left", "“Hi Sara, the oud gift set is still in your cart.”")}
{part(2, "A photo of the exact item", "Not your logo. The thing they wanted.")}
{part(3, "Help with one worry", "“Delivery in Dubai is next day.”")}
{part(4, "One button or link", "“Finish my order”, straight back to the cart.")}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:24px 32px;display:flex;flex-direction:column;gap:10px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">COPY-READY WHATSAPP</span>
<span style="font-size:28px;font-weight:600;line-height:1.4">“Hi Sara, your oud gift set is still saved. Want me to hold it for you? Delivery is next day.”</span>
{ar("«أهلاً سارة، طقم العود لسه محجوز ليك. أخليهو ليك؟ التوصيل بكرة.»", 29, 600, MAROON)}
</div>
'''
page(6, "STEP 3 · THE MESSAGE", s6)

# 7 STEP 4 — measure and fix the leak
def row(lbl, a, bold=False):
    fw = 800 if bold else 600
    return f'<div style="display:grid;grid-template-columns:1fr 260px;border-top:2px solid {RULE};padding:16px 0;font-size:29px;font-weight:{fw}"><span>{lbl}</span><span style="justify-self:end;color:{MAROON}">{a}</span></div>'
s7 = f'''
{h("Count it, then <i style='color:" + MAROON + "'>fix the leak</i>", 74)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:22px 32px 6px">
<div style="font-size:20px;font-weight:800;letter-spacing:0.14em;color:{GOLD};padding-bottom:12px">ONE MONTH, PERFUME SHOP (EXAMPLE)</div>
{row("Carts left", "200")}
{row("Came back and paid", "20")}
{row("Recovery rate = 20 ÷ 200", "10%", True)}
{row("Money recovered = 20 × AED 250", "AED 5,000", True)}
</div>
<div style="font-size:29px;font-weight:600;line-height:1.4"><b style="color:{MAROON}">Then ask why they left.</b> If many stop at the delivery-fee step, the fix is the page, not the email: show the fee early, or try free delivery over an amount.</div>
{ar("لو الناس بتمرق عند رسوم التوصيل، صلّح الصفحة قبل الرسالة.", 32, 700, MAROON)}
'''
page(7, "STEP 4 · THE NUMBERS", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:36px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 cart-reminder mistakes", 72)}
<div style="display:flex;flex-direction:column">
{mis("A discount in the first message", "help first; people learn to leave carts to get a code")}
{mis("Reminding them every day for a week", "3 messages, then stop")}
{mis("“Complete your purchase” with no photo", "show the exact item, size and price")}
{mis("Messaging people who never said yes", "only contact people who gave permission")}
</div>
{ar("ذكّر الزول بلطف، ما تطارده.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:36px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your cart-reminder checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:44px 44px;display:flex;flex-direction:column;gap:30px">
{ck("Email or WhatsApp asked first, with permission")}
{ck("Message 1 in about an hour, with a photo")}
{ck("Message 2 answers the big worries")}
{ck("Message 3 is the last one")}
{ck("Reminders stop when they buy")}
{ck("Recovery rate checked every month")}
</div>
{ar("اعمل سكرينشوت وفعّل التذكير الليلة.", 40, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA (+ workshop line until 16 Jan 2027)
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:16px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for when you set up your shop</span>
<span>2. <b>Send</b> it to a friend who sells online</span>
<span>3. <b>Follow</b> for Lesson 32 tomorrow</span>
</div>
<div style="border:3px solid {GOLD};border-radius:24px;padding:20px 34px;display:flex;flex-direction:column;gap:4px">
<span style="font-size:29px;font-weight:700;line-height:1.35">Want the full picture? Join my live workshop, <b style="color:{MAROON};white-space:nowrap">Sat 16 Jan</b>.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:29px;font-weight:600;text-align:right;color:{MAROON}">ورشتي «مدخل إلى عالم التسويق»، السبت ١٦ يناير</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 32 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="31", topic="Abandoned Carts", tag="EMAIL & WHATSAPP", hook="Win back the people who almost bought.",
             ar_topic="السلة المنسية", ar_hook="رجّع الناس القربوا يشتروا ومرقوا.")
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
