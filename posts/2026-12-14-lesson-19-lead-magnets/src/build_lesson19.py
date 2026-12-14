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
LESSON = "LESSON 19"; TOPIC = "LEAD MAGNETS"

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


def star(c=GOLD, s=22):
    return f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.5 1.3 6.6L12 17.3l-5.9 3.2 1.3-6.6L2.5 9.4l6.6-.8z" fill="{c}"/></svg>'
def stars(n=5, c=GOLD, s=22):
    return f'<span style="display:inline-flex;gap:3px;vertical-align:middle">{"".join(star(c, s) for _ in range(n))}</span>'
def rows_tbl(rows, c1=330):
    t = ""
    for a_, b_ in rows:
        t += f'<div style="display:grid;grid-template-columns:{c1}px 1fr;border-top:2px solid {RULE}"><div style="padding:20px 24px 20px 0;font-size:30px;font-weight:800;color:{MAROON};line-height:1.25">{a_}</div><div style="padding:20px 0;font-size:29px;font-weight:500;line-height:1.35">{b_}</div></div>'
    return f'<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{t}</div>'

# 2 what it is — a small free thing, traded for a number
def flow(t, a, hot=False):
    bg = MAROON if hot else "#fff"; fg = CREAM if hot else INK; bd = MAROON if hot else RULE
    return f'''<div style="flex:1;background:{bg};color:{fg};border:2px solid {bd};border-radius:20px;padding:20px 14px;display:flex;flex-direction:column;gap:8px;align-items:center;text-align:center">
<span style="font-size:26px;font-weight:800;line-height:1.2">{t}</span>
<span lang="ar" dir="rtl" style="{AR}font-size:22px;font-weight:600;line-height:1.4;opacity:0.85">{a}</span></div>'''
def arr():
    return f'<span style="display:flex;align-items:center;flex:none">{ARROW}</span>'
s2 = f'''
{h("Lead magnet = a <i style='color:" + MAROON + "'>free gift</i> for a phone number.", 64)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">Most people who visit your page are not ready to buy today. They look, they like, they leave, and you never see them again. A lead magnet is a small, useful free thing you give them in exchange for their WhatsApp number or email.</div>
<div style="display:flex;gap:8px;align-items:stretch">
{flow("Visitor looks", "زول بيعاين")}{arr()}
{flow("Gets a free gift", "شال الهدية")}{arr()}
{flow("You have their number", "رقمو معاك")}{arr()}
{flow("Buys later", "اشترى بعدين", True)}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:22px 28px;display:flex;flex-direction:column;gap:8px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.16em;color:{GOLD}">WORD OF THE DAY: LEAD</span>
<span style="font-size:30px;font-weight:700;line-height:1.35">A lead = <span style="color:{MAROON}">someone who might buy, and who said you can contact them.</span></span>
{ar("الهدية الصغيرة بتخلي الزول ما يضيع منك.", 29, 700, MAROON)}
</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE — the 10% pop-up you filled in
phone = f'''<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:22px 18px 26px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};position:relative">
<div style="display:flex;align-items:center;gap:10px;padding:4px 6px 14px"><span style="width:40px;height:40px;border-radius:50%;background:{GOLD}"></span><span style="font-size:21px;font-weight:800">sneaker.shop</span><span style="margin-left:auto;font-size:26px;font-weight:700;color:{MUTED}">✕</span></div>
<div style="background:#EFE6D6;border-radius:20px;padding:22px 20px;display:flex;flex-direction:column;gap:12px;align-items:center;text-align:center">
<span style="font-weight:800;font-size:18px;letter-spacing:0.16em;color:{GOLD}">BEFORE YOU GO</span>
<span style="{SERIF}font-weight:800;font-size:40px;line-height:1.05;color:{MAROON}">10% off your first order</span>
<span style="font-size:20px;color:{MUTED};line-height:1.3">Get the code on WhatsApp</span>
<span style="align-self:stretch;background:#fff;border:2px solid {RULE};border-radius:12px;padding:12px 14px;font-size:20px;color:{MUTED};text-align:left">+971 5_ ___ ____</span>
<span style="align-self:stretch;background:{MAROON};color:{CREAM};border-radius:12px;padding:13px 14px;font-size:21px;font-weight:800">Send my code</span>
<span style="font-size:17px;color:{MUTED}">No thanks</span>
</div>
</div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f'''
{h("That pop-up you <i style='color:" + MAROON + "'>filled in.</i>", 64)}
<div style="display:flex;gap:44px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("MONDAY", "You were only looking. You typed your number for 10% off and left.", "كنت بتعاين بس، كتبت رقمك ومشيت")}
{step("THURSDAY", "“Your 10% code ends tonight.” You bought the sneakers.", "جاتك رسالة… واشتريت")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:28px;font-weight:600;line-height:1.4"><b>The business side (example):</b> an abaya store gets 1,000 visits a month. 20 buy, 980 leave forever. It adds “Free size guide: send SIZE on WhatsApp.” 120 people send it. Over the next month, 18 of them buy. Sales that were walking out the door.</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 pick the gift — 4 types
def fix(n, name, ex, biz, a):
    return f'''<div style="display:flex;gap:22px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:18px 26px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="display:flex;justify-content:space-between;align-items:baseline;gap:16px"><span style="font-size:31px;font-weight:800">{name}</span><span lang="ar" dir="rtl" style="{AR}font-size:25px;font-weight:600;color:{MAROON}">{a}</span></span>
<span style="font-size:25px;line-height:1.3"><b style="color:{GOLD}">Everyday:</b> {ex}</span>
<span style="font-size:25px;line-height:1.3"><b style="color:{MAROON}">Your shop:</b> {biz}</span></div></div>'''
s4 = f'''
{h("Pick your <i style='color:" + MAROON + "'>free gift.</i>", 70)}
<div style="display:flex;flex-direction:column;gap:14px">
{fix(1, "A guide or checklist", "the recipe card a shop gives with the spices.", "abaya size guide · “what to wear to a wedding” list.", "دليل صغير")}
{fix(2, "A sample or first try", "the free bite at the food stall.", "a perfume sample with the first order.", "جرب ببلاش")}
{fix(3, "A quick quiz", "the “which one suits you?” test you took.", "“Find your scent in 3 questions” → reply on WhatsApp.", "اختبار سريع")}
{fix(4, "First in line", "the restock alert for the size you wanted.", "“Join the list for the Eid collection.”", "أول زول يعرف")}
</div>
<div style="font-size:27px;color:{MUTED};line-height:1.35">A first-order discount works too, but a useful gift attracts people who care, not only bargain hunters.</div>
'''
page(4, "STEP 1 · PICK THE GIFT", s4)

# 5 the 3-question test
s5 = f'''
{h("Test it with <i style='color:" + MAROON + "'>3 questions.</i>", 70)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">A good lead magnet passes all three. If one answer is “no”, change the gift.</div>
{rows_tbl([("1. Is it about what I sell?", "A size guide brings abaya buyers. “Win a free phone” brings people who want a free phone"), ("2. Does it solve one small problem now?", "“Which size am I?” beats a 30-page catalogue nobody opens"), ("3. Can they use it in 2 minutes?", "One page, one voice note, one short list. Quick win = they trust you")], 400)}
<div style="background:#EFE6D6;border-radius:22px;padding:22px 28px;display:flex;flex-direction:column;gap:8px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.16em;color:{GOLD}">EXAMPLE · CAFÉ</span>
<span style="font-size:28px;font-weight:600;line-height:1.35">Weak: “Enter our draw.” Strong: “Your first karak is free. Show this WhatsApp message at the counter.”</span>
</div>
{ar("الهدية لازم تكون عن الحاجة البتبيعها.", 32, 700, MAROON)}
'''
page(5, "STEP 2 · TEST IT", s5)

# 6 ask simply + where to show it
def chip(t):
    return f'<span style="background:#fff;border:2px solid {RULE};border-radius:999px;padding:12px 22px;font-size:26px;font-weight:700">{t}</span>'
s6 = f'''
{h("Ask simply. <i style='color:" + MAROON + "'>Ask everywhere.</i>", 66)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">Ask for ONE thing: a WhatsApp number or an email. Every extra box loses people. Say clearly what they'll get from you after.</div>
<div style="background:#fff;border:2px solid {RULE};border-radius:24px;padding:26px 30px;display:flex;flex-direction:column;gap:12px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.16em;color:{GOLD}">COPY THIS</span>
<span style="font-size:29px;font-weight:600;line-height:1.4">“Not sure about your size? Send the word <b style="color:{MAROON}">SIZE</b> on WhatsApp and get our free size guide in 1 minute. We'll also send new arrivals; reply STOP any time.”</span>
{ar("ما عارف مقاسك؟ أرسل كلمة SIZE في الواتساب ونرسل ليك دليل المقاسات هسي، ببلاش. ولو ما دايرنا تاني أكتب STOP.", 28, 600, INK)}
</div>
<div style="display:flex;flex-direction:column;gap:12px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.16em;color:{GOLD}">WHERE TO SHOW IT</span>
<div style="display:flex;flex-wrap:wrap;gap:12px">{chip("Link in bio")}{chip("Pinned post")}{chip("Stories")}{chip("QR at the counter")}{chip("End of every Reel")}</div>
</div>
'''
page(6, "STEP 3 · ASK", s6)

# 7 follow up — timeline
def tl(day, en, a, hot=False):
    dot = f'<span style="width:30px;height:30px;border-radius:50%;background:{MAROON if hot else CREAM};border:4px solid {MAROON};box-sizing:border-box;flex:none;margin-top:6px"></span>'
    return f'<div style="display:flex;gap:24px;align-items:flex-start">{dot}<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 26, 600, MUTED)}</div></div>'
s7 = f'''
{h("The gift is the start. <i style='color:" + MAROON + "'>Follow up.</i>", 64)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">Example: a perfume shop's “find your scent” quiz on WhatsApp.</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:32px 36px;display:flex;flex-direction:column;gap:24px">
{tl("RIGHT AWAY", "Send the gift instantly: “Your match is a soft oud. Here's why.”", "أرسل الهدية طوالي")}
{tl("DAY 2", "Something useful: “How to make perfume last all day.”", "نصيحة مفيدة، ما بيع")}
{tl("DAY 5", "One clear offer: “Free sample of your match with any order this week.”", "عرض واحد واضح", True)}
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:22px 30px;display:flex;flex-direction:column;gap:6px"><span style="font-size:28px;font-weight:700;line-height:1.35">Then keep it light: about one useful message a week. For email, this is your welcome series (Lesson 13). For WhatsApp chats, see Lesson 04.</span></div>
'''
page(7, "STEP 4 · FOLLOW UP", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 lead magnet mistakes", 72)}
<div style="display:flex;flex-direction:column">
{mis("A giveaway that has nothing to do with you", "give something about your product. A free phone brings 500 numbers and 0 buyers")}
{mis("Asking for name, email, phone, birthday…", "ask for one thing. Learn the rest later")}
{mis("The gift arrives tomorrow (or never)", "send it in the first minute, while they still care")}
{mis("Adding numbers without asking, then spamming", "only message people who asked, and make STOP easy")}
</div>
{ar("الرقم أمانة… ما تزهج الزول بالرسايل.", 34, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your lead magnet checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("One free gift about what I sell")}
{ck("Solves one small problem in 2 minutes")}
{ck("Ask for one thing: WhatsApp or email")}
{ck("Say what they'll get + how to stop")}
{ck("Gift sent in the first minute")}
{ck("Useful tip, then one clear offer")}
{ck("Shown in bio, stories, pinned post, counter")}
</div>
{ar("هدية مفيدة، رقم واحد، ومتابعة بي ذوق.", 40, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for when you make your free gift</span>
<span>2. <b>Send</b> it to a friend with a small shop</span>
<span>3. <b>Follow</b> for Lesson 20 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 20 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")



# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="19", topic="Lead Magnets", tag="EMAIL & WHATSAPP", hook="Most visitors leave forever. Give them a reason to stay.",
             ar_topic="الهدية المجانية", ar_hook="أغلب الناس بعاينوا ويمشوا… أديهم سبب يخلوا رقمهم.")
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
