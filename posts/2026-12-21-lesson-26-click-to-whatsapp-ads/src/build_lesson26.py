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
LESSON = "LESSON 26"; TOPIC = "WHATSAPP ADS"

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

# ---- LESSON 26 inner slides: Click-to-WhatsApp ads
GREEN = "#2F6B4F"

def card(n, title, sub, a):
    return f'''<div style="display:flex;gap:26px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:24px 30px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:34px;font-weight:800;line-height:1.2">{title}</span><span style="font-size:27px;color:{MUTED};line-height:1.35">{sub}</span>{ar(a, 28, 600, MAROON)}</div></div>'''

# 2 what it is — two paths compared
def path(title, steps, hi):
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK; bd = MAROON if hi else RULE
    rows = ""
    for k, s in enumerate(steps):
        rows += f'<div style="font-size:29px;font-weight:600;line-height:1.3;padding:12px 0;border-top:{"none" if k == 0 else "2px dashed " + (GOLD if hi else RULE)}">{s}</div>'
    return f'<div style="flex:1;background:{bg};color:{fg};border:2px solid {bd};border-radius:22px;padding:26px 28px;display:flex;flex-direction:column;gap:8px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{"#D9B26A" if hi else GOLD}">{title}</span>{rows}</div>'
s2 = f'''
{h("A click-to-WhatsApp ad opens a <i style='color:" + MAROON + "'>chat</i>, not a website.", 64)}
<div style="font-size:31px;line-height:1.4">It runs on Instagram and Facebook like any ad. When someone taps it, WhatsApp opens with a message already typed to your business. They hit send, and you start talking.</div>
<div style="display:flex;gap:22px">
{path("NORMAL AD → WEBSITE", ["Taps the ad", "Website loads", "Scrolls, has a question", "Nobody to ask. Leaves."], False)}
{path("CLICK-TO-WHATSAPP AD", ["Taps the ad", "WhatsApp opens", "Asks the question", "You answer. They order."], True)}
</div>
{ar("بدل ما تدفع قروش عشان زول يزور موقعك، بتدفع عشان يبدأ معاك شات.", 34, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
phone = f"""<div style="width:390px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:22px 18px 24px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE}">
<div style="display:flex;align-items:center;gap:12px;padding:4px 6px 12px"><span style="width:44px;height:44px;border-radius:50%;background:{GOLD}"></span><div style="display:flex;flex-direction:column"><span style="font-size:22px;font-weight:800">cake.studio</span><span style="font-size:18px;color:{MUTED}">Sponsored</span></div></div>
<div style="height:190px;border-radius:18px;background:#EFE6D6;display:flex;align-items:center;justify-content:center"><svg width="170" height="150" viewBox="0 0 170 150" fill="none"><rect x="25" y="70" width="120" height="60" rx="10" fill="{MAROON}"/><rect x="40" y="38" width="90" height="36" rx="8" fill="{GOLD}"/><path d="M25 92c15 10 25-6 40 4s25-6 40 4 25-6 40 4" stroke="{CREAM}" stroke-width="5" fill="none"/><path d="M85 12v22" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><circle cx="85" cy="9" r="6" fill="{GOLD}"/><rect x="15" y="128" width="140" height="10" rx="5" fill="{INK}"/></svg></div>
<div style="padding:14px 6px 0;font-size:23px;font-weight:700;line-height:1.3">Custom birthday cakes. Ask us for prices and dates.</div>
<div style="margin:14px 6px 0;background:{GREEN};color:#fff;text-align:center;border-radius:12px;padding:13px;font-size:22px;font-weight:800">Send message</div>
<div style="margin:18px 6px 0;border-top:2px dashed {RULE};padding-top:14px;display:flex;flex-direction:column;gap:6px"><span style="font-size:17px;font-weight:700;color:{MUTED};letter-spacing:0.1em">CHAT OPENS · TYPED FOR YOU</span><span style="align-self:flex-end;background:#DCEFD9;border-radius:14px 14px 4px 14px;padding:10px 14px;font-size:20px;font-weight:600;line-height:1.3">Hi! Can I see prices for a 2-layer cake?</span></div>
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("You've tapped one of these. <i style='color:" + MAROON + "'>Admit it.</i>", 62)}
<div style="display:flex;gap:38px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:24px">
{step("YOU, SCROLLING", "You see a cake ad and tap “Send message”.", "شفت إعلان تورتة ودسيت على الزرار")}
{step("2 SECONDS LATER", "WhatsApp opens. Your question is already typed. You just press send.", "الواتساب فتح والرسالة مكتوبة جاهزة")}
{step("10 MINUTES LATER", "They reply with photos and prices. You book for Friday.", "ردوا عليك بالصور والأسعار، وحجزت")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example):</b> an abaya store spends AED 300 in 7 days. 60 people start a chat, 12 of them order. That's AED 5 per chat and AED 25 per order.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 step 1 get ready
s4 = f'''
{h("Before you spend 1 dirham, get the chat ready", 64)}
<div style="display:flex;flex-direction:column;gap:14px">
{card(1, "WhatsApp Business number on your Page", "Connect it to your Facebook Page, or WhatsApp won't show up as an option", "اربط رقم واتساب بزنس بصفحة الفيسبوك")}
{card(2, "A greeting + quick replies", "Prices, sizes, delivery areas: saved and ready to send", "رسالة ترحيب وردود جاهزة")}
{card(3, "Photos and a price list in one place", "Catalogue or a few clear photos you can send fast", "كتالوج أو صور واضحة بالأسعار")}
{card(4, "Someone who replies in minutes", "Run the ad when you can answer, not while you sleep", "زول يرد في دقايق، ما بعد ساعات")}
</div>
'''
page(4, "STEP 1 · GET READY", s4)

# 5 step 2 setup
def flow(k, t, sub, hi=False):
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK
    return f'<div style="display:flex;align-items:center;gap:22px;background:{bg};color:{fg};border:2px solid {MAROON if hi else RULE};border-radius:20px;padding:18px 26px"><span style="{SERIF}font-weight:800;font-size:36px;width:40px">{k}</span><div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:32px;font-weight:800">{t}</span><span style="font-size:25px;opacity:0.8;line-height:1.3">{sub}</span></div></div>'
gap = f'<div style="height:12px;margin-left:44px;border-left:3px dashed {GOLD}"></div>'
s5 = f'''
{h("Set it up in Ads Manager", 72)}
<div style="display:flex;flex-direction:column">
{flow(1, "Create a campaign", "Pick the objective your account offers for chats (often Engagement or Sales)")}{gap}
{flow(2, "Conversion location: Messaging apps", "Then choose WhatsApp", True)}{gap}
{flow(3, "Audience + budget", "Start small, with your city or area")}{gap}
{flow(4, "Write the typed-for-you message", "The first line the customer sends you (next slide)")}{gap}
{flow(5, "Run it 7 days before you judge", "Day 1 numbers lie. Give it a week.")}
</div>
<div style="font-size:24px;color:{MUTED};line-height:1.35">Menu names can look a little different in each account.</div>
'''
page(5, "STEP 2 · SET UP", s5)

# 6 step 3 pre-filled message
def bub(t, good):
    bg = "#DCEFD9" if good else "#fff"
    return f'<span style="align-self:flex-end;background:{bg};border:2px solid {RULE};border-radius:18px 18px 4px 18px;padding:14px 20px;font-size:29px;font-weight:600;line-height:1.3;max-width:100%">{t}</span>'
def pair(label, bad, good):
    return f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;align-items:start;padding:18px 0;border-top:2px solid {RULE}">
<div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:21px;font-weight:800;letter-spacing:0.14em;color:{MUTED}">VAGUE</span>{bub(bad, False)}</div>
<div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:21px;font-weight:800;letter-spacing:0.14em;color:{GREEN}">CLEAR · {label}</span>{bub(good, True)}</div></div>'''
s6 = f'''
{h("Write the first message <i style='color:" + MAROON + "'>for</i> them", 68)}
<div style="font-size:30px;line-height:1.4">The customer can edit it, but most just press send. Make it say what they want, so you know exactly how to reply.</div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
{pair("ABAYA STORE", "Hello", "Hi! Price for the black abaya in size M?")}
{pair("SALON", "Info please", "Hi! I want to book a haircut this week.")}
{pair("PERFUME SHOP", "Hi", "Hi! Can I get the oud sample set?")}
</div>
{ar("رسالة واضحة = إنت عارف الزول جاي من ياتو إعلان وعايز شنو.", 34, 700, MAROON)}
'''
page(6, "STEP 3 · THE MESSAGE", s6)

# 7 step 4 measure
def stat(big, en, a):
    return f'<div style="flex:1;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:24px 22px;display:flex;flex-direction:column;gap:6px"><span style="{SERIF}font-weight:800;font-size:64px;color:{MAROON};line-height:1">{big}</span><span style="font-size:26px;font-weight:700;line-height:1.3">{en}</span>{ar(a, 24, 600, MUTED)}</div>'
s7 = f'''
{h("Count chats, then count orders", 70)}
<div style="font-size:30px;line-height:1.4">In Ads Manager, look at <b>conversations started</b> and the <b>cost per conversation</b>. Then count the orders yourself: the ad can't see what happens inside the chat.</div>
<div style="font-size:28px;font-weight:700;color:{MAROON}">Example: AED 300 spent, 60 chats, 12 orders</div>
<div style="display:flex;gap:16px">
{stat("60", "chats started", "شات اتفتح")}
{stat("AED 5", "per chat (÷ 60)", "تكلفة الشات")}
{stat("AED 25", "per order (÷ 12)", "تكلفة الطلب")}
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4"><b>Tip:</b> put a label like “Ad · Dec” on every chat from the ad, and mark it when they buy. Cost per order below your break-even (Lesson 10)? Keep going.</div>
'''
page(7, "STEP 4 · MEASURE", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:20px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes that waste the chats you paid for", 66)}
<div style="display:flex;flex-direction:column">
{mis("Replying 5 hours later", "run the ad only in hours someone can answer")}
{mis("Making them ask “how much?” twice", "send price + photo in the first reply")}
{mis("Ad says one thing, chat says another", "same offer, same price, in the ad and the chat")}
{mis("Judging only the cost per chat", "cheap chats that never buy are expensive")}
</div>
{ar("كل شات دفعت فيهو قروش. ما تخلي زول مستني.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your click-to-WhatsApp checklist", 74)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("WhatsApp Business connected to your Page")}
{ck("Greeting, quick replies and price photos ready")}
{ck("Messaging apps → WhatsApp selected")}
{ck("Clear typed-for-you message per ad")}
{ck("Reply within minutes, with the price")}
{ck("Label ad chats and count the orders")}
{ck("Wait 7 days, then judge cost per order")}
</div>
{ar("اعمل سكرينشوت وجرب الأسبوع دا.", 40, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your next campaign</span>
<span>2. <b>Send</b> it to a shop that sells on WhatsApp</span>
<span>3. <b>Follow</b> for Lesson 27 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 27 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="26", topic="Click-to-WhatsApp Ads", tag="META ADS", hook="Stop paying for clicks. Start paying for chats.",
             ar_topic="إعلانات الواتساب", ar_hook="إعلان بيفتح ليك شات طوالي.")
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
