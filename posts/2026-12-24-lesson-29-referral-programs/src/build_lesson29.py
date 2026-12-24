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
LESSON = "LESSON 29"; TOPIC = "REFERRAL PROGRAMS"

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
s2 = f'''
{h("A referral program = a small reward for bringing a friend <i style='color:" + MAROON + "'>who buys</i>.", 62)}
<div style="display:flex;gap:10px;align-items:center">
{flowbox("Happy customer", "زبون مبسوط")}{ARROW}
{flowbox("Shares a code", "بيرسل الكود")}{ARROW}
{flowbox("Friend buys", "صاحبو بيشتري")}{ARROW}
{flowbox("Both get a gift", "الاتنين بيكسبوا", True)}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:28px 34px;display:flex;flex-direction:column;gap:14px">
<span style="font-size:31px;font-weight:600;line-height:1.4">People already tell friends about places they love. That's <b>word of mouth</b>.</span>
<span style="font-size:31px;font-weight:600;line-height:1.4">A referral program just makes it <b style="color:{MAROON}">easy to share</b>, gives a <b style="color:{MAROON}">reason to do it now</b>, and lets you <b style="color:{MAROON}">count it</b>.</span>
</div>
{ar("الناس أصلاً بتحكي لأصحابها. إنت بس سهّل ليهم الموضوع واديهم سبب.", 34, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
def bub(t, me=False):
    al = "flex-end" if me else "flex-start"; bg = "#E4EFD9" if me else "#F3EEE5"
    return f'<div style="align-self:{al};max-width:86%;background:{bg};border-radius:18px;padding:12px 16px;font-size:20px;font-weight:600;line-height:1.35">{t}</div>'
phone = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:24px 18px 26px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:12px">
<div style="display:flex;align-items:center;gap:12px;padding-bottom:10px;border-bottom:2px solid #EEE6D8"><span style="width:44px;height:44px;border-radius:50%;background:{GOLD};flex:none"></span><span style="font-size:21px;font-weight:800">Sara</span></div>
{bub("Try this place, best burgers ever")}
{bub("Use my code <b>SARA20</b>: you get AED 20 off your first order and I get AED 20 too")}
{bub("ok ordering now lol", True)}
<div style="margin-top:6px;border:2px dashed {RULE};border-radius:16px;padding:14px 16px;display:flex;flex-direction:column;gap:6px;font-size:19px;font-weight:600">
<div style="display:flex;justify-content:space-between"><span>Order</span><span>AED 65</span></div>
<div style="display:flex;justify-content:space-between;color:{MAROON}"><span>Friend's code SARA20</span><span>−AED 20</span></div>
<div style="display:flex;justify-content:space-between;font-weight:800;border-top:2px solid #EEE6D8;padding-top:6px"><span>Total</span><span>AED 45</span></div>
</div>
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("You've been referred before. <i style='color:" + MAROON + "'>And you said yes.</i>", 60)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:24px">
{step("WHY IT WORKED", "You didn't trust an ad. You trusted Sara.", "ما صدّقت الإعلان، صدّقت صاحبتك")}
{step("WHY SHE SENT IT", "She liked the food, and she gets AED 20 too.", "عجبها الأكل، وهي كمان بتكسب")}
{step("WHY NOW", "The discount gave you a reason to try it today.", "الخصم خلاك تجرب هسي ما بكرة")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example numbers):</b> a salon offers “bring a friend, you both get a free hair treatment” (costs it AED 25 each). 30 clients bring a friend in a month: <b>30 new clients</b> × AED 150 = AED 4,500 in first visits, for AED 1,500 in treatments.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 STEP 1 — the reward
def rw(name, ex, a, hi=False):
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK; sub = "#EFE4D2" if hi else MUTED
    return f'''<div style="background:{bg};color:{fg};border:2px solid {MAROON if hi else RULE};border-radius:22px;padding:24px 32px;display:flex;flex-direction:column;gap:6px">
<span style="{SERIF}font-weight:800;font-size:42px">{name}</span>
<span style="font-size:28px;color:{sub};line-height:1.35">{ex}</span>
<div lang="ar" dir="rtl" style="{AR}font-size:27px;font-weight:600;text-align:right;color:{sub}">{a}</div></div>'''
s4 = f'''
{h("Pick a reward <i style='color:" + MAROON + "'>both people</i> actually want", 66)}
<div style="display:flex;flex-direction:column;gap:16px">
{rw("Money off for both", "Perfume shop: AED 30 off for you and for your friend.", "خصم للاتنين، ما لواحد بس", True)}
{rw("A free extra", "Café: a free dessert for both. Salon: a free treatment.", "حاجة زيادة مجاناً")}
{rw("A gift they can keep", "Abaya store: a free shayla with the friend's first order.", "هدية بيشيلوها معاهم")}
</div>
<div style="font-size:28px;font-weight:600;line-height:1.4"><b style="color:{GOLD}">The money rule:</b> both rewards together must cost well below what one new customer is worth to you. (See Lesson 10, Break-Even, and Lesson 27, Lifetime Value.)</div>
'''
page(4, "STEP 1 · THE REWARD", s4)

# 5 STEP 2 — make sharing take 10 seconds
s5 = f'''
{h("Make sharing take <i style='color:" + MAROON + "'>10 seconds</i>", 72)}
<div style="display:flex;flex-direction:column;gap:14px">
<div style="display:flex;gap:24px;align-items:center">{num(1)}<span style="font-size:31px;font-weight:600;line-height:1.3"><b>One rule in one sentence.</b> “Bring a friend, you both get a free shayla.”</span></div>
<div style="display:flex;gap:24px;align-items:center">{num(2)}<span style="font-size:31px;font-weight:600;line-height:1.3"><b>A personal code</b> per customer: name + number, like NOOR20.</span></div>
<div style="display:flex;gap:24px;align-items:center">{num(3)}<span style="font-size:31px;font-weight:600;line-height:1.3"><b>A ready message</b> they can forward on WhatsApp:</span></div>
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-left:10px solid {MAROON};border-radius:20px;padding:26px 32px;display:flex;flex-direction:column;gap:14px">
<span style="font-size:29px;font-weight:500;line-height:1.4;font-style:italic">“I love the oud from [shop name]. Show them this message on your first order and you get a free travel-size perfume. Code: NOOR20”</span>
{ar("«عطور [اسم المحل] حلوة شديد. وريهم الرسالة دي في أول طلب وبتلقى عطر صغير هدية. الكود: NOOR20»", 28, 600, MAROON)}
</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4">Put the same line on a small card in the bag and in your thank-you message.</div>
'''
page(5, "STEP 2 · MAKE IT EASY", s5)

# 6 STEP 3 — ask at the happy moment
moments = [("They praise you", "Café regular: “best karak in the area”", "Reply: “Thank you! Bring a friend, your next karak is on us.”"),
           ("The order arrives", "Perfume shop, the day after delivery", "Thank-you WhatsApp + the ready message + their code"),
           ("They see the result", "Salon, at the mirror after the cut", "Hand over the card: “Your friend gets a free treatment.”")]
mr = ""
for a_, b_, c_ in moments:
    mr += f'<div style="display:grid;grid-template-columns:330px 1fr;border-top:2px solid {RULE};padding:22px 0;gap:22px"><div style="display:flex;flex-direction:column;gap:4px"><span style="font-size:33px;font-weight:800;color:{MAROON}">{a_}</span><span style="font-size:24px;color:{MUTED};line-height:1.3">{b_}</span></div><span style="font-size:29px;font-weight:500;line-height:1.35;align-self:center">{c_}</span></div>'
s6 = f'''
{h("Ask at the <i style='color:" + MAROON + "'>happy moment</i>, not randomly", 68)}
<div style="display:grid;grid-template-columns:330px 1fr;gap:22px;font-size:22px;font-weight:800;letter-spacing:0.16em;color:{GOLD}"><span>WHEN</span><span>WHAT YOU SAY OR SEND</span></div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{mr}</div>
<div style="font-size:29px;color:{MUTED};line-height:1.4">Also keep it visible: a counter sign, a pinned post and a “Bring a friend” story Highlight. (Same happy moments as asking for reviews, Lesson 17.)</div>
{ar("اسأل وهو مبسوط، ما بعد أسبوعين لمن ينسى.", 34, 700, MAROON)}
'''
page(6, "STEP 3 · WHEN TO ASK", s6)

# 7 STEP 4 — track it
rows = [("NOOR20", "Noor", "Huda", "AED 280", True), ("AMAL20", "Amal", "Reem", "AED 340", True), ("NOOR20", "Noor", "Mona", "AED 260", False)]
tr = ""
for c_, by, fr, amt, done in rows:
    mark = f'<span style="color:{MAROON};font-weight:800">Given</span>' if done else f'<span style="color:{GOLD};font-weight:800">Send today</span>'
    tr += f'<div style="display:grid;grid-template-columns:170px 150px 150px 170px 1fr;border-top:2px solid {RULE};padding:16px 0;font-size:27px;font-weight:600"><span style="font-weight:800">{c_}</span><span>{by}</span><span>{fr}</span><span>{amt}</span><span style="justify-self:end">{mark}</span></div>'
s7 = f'''
{h("Track every referral in <i style='color:" + MAROON + "'>one simple sheet</i>", 66)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:22px 32px 6px">
<div style="display:grid;grid-template-columns:170px 150px 150px 170px 1fr;font-size:20px;font-weight:800;letter-spacing:0.14em;color:{GOLD};padding-bottom:12px"><span>CODE</span><span>FROM</span><span>FRIEND</span><span>1ST ORDER</span><span style="justify-self:end">REWARD</span></div>
{tr}
</div>
<div style="display:flex;flex-direction:column;gap:12px">
<span style="font-size:30px;font-weight:600;line-height:1.35"><b style="color:{MAROON}">Once a month, count:</b> new customers from referrals and what the rewards cost.</span>
<span style="font-size:30px;font-weight:600;line-height:1.35"><b style="color:{MAROON}">Example:</b> 18 friends came, rewards cost AED 720 = <b>AED 40 per new customer</b>. If ads cost you AED 70 per customer (Lesson 05), referrals win.</span>
</div>
{ar("الهدية ادّيها في نفس اليوم. الزول لو اتأخرت عليهو ما بيجيب زول تاني.", 32, 700, MAROON)}
'''
page(7, "STEP 4 · TRACK IT", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:36px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes that kill referrals", 74)}
<div style="display:flex;flex-direction:column">
{mis("A reward nobody cares about (“5% off”)", "something people would tell a friend about")}
{mis("Rules that need a paragraph", "one sentence: who gets what, and when")}
{mis("Rewarding before the friend buys", "reward after the friend's first order")}
{mis("Forgetting to give the reward", "tick it in the sheet and send it the same day")}
</div>
{ar("الوعد لو ما وفّيتو، بتخسر الزبونين الاتنين.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:36px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your referral checklist", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:44px 44px;display:flex;flex-direction:column;gap:30px">
{ck("A reward for both people")}
{ck("Costs less than a new customer is worth")}
{ck("The rule fits in one sentence")}
{ck("Personal code + ready-to-forward message")}
{ck("Ask at the happy moment")}
{ck("Track it, give rewards the same day")}
</div>
{ar("اعمل سكرينشوت وابدأ بأحسن تلاتة زبائن عندك.", 40, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA (+ workshop line until 16 Jan 2027)
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:16px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your next slow week</span>
<span>2. <b>Send</b> it to a friend with a small shop</span>
<span>3. <b>Follow</b> for Lesson 30 tomorrow</span>
</div>
<div style="border:3px solid {GOLD};border-radius:24px;padding:20px 34px;display:flex;flex-direction:column;gap:4px">
<span style="font-size:29px;font-weight:700;line-height:1.35">Want the full picture? Join my live workshop, <b style="color:{MAROON};white-space:nowrap">Sat 16 Jan</b>.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:29px;font-weight:600;text-align:right;color:{MAROON}">ورشتي «مدخل إلى عالم التسويق»، السبت ١٦ يناير</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 30 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="29", topic="Referral Programs", tag="GROWTH STRATEGY", hook="Turn happy customers into your best salespeople.",
             ar_topic="جيب صاحبك", ar_hook="خلّي زبونك المبسوط يجيب زبون تاني.")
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
