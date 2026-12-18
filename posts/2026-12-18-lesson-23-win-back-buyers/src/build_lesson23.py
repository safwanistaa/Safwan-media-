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
LESSON = "LESSON 23"; TOPIC = "WIN THEM BACK"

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

def arr():
    return f'<span style="display:flex;align-items:center;flex:none">{ARROW}</span>'
MONO = "font-family:Inter,sans-serif;letter-spacing:-0.01em;"
def tag(t, c=MAROON):
    return f'<span style="color:{c};font-weight:700">{t}</span>'


# 2 what it is
def why(t, sub, ex, a, c):
    return f'''<div style="flex:1;display:flex;flex-direction:column;gap:8px;border-top:6px solid {c};background:#fff;border-radius:0 0 18px 18px;padding:18px 20px 20px">
<span style="font-size:30px;font-weight:800;line-height:1.2;color:{c}">{t}</span>
<span style="font-size:24px;font-weight:600;line-height:1.3">{sub}</span>
<span style="font-size:22px;color:{MUTED};line-height:1.3">{ex}</span>
<span lang="ar" dir="rtl" style="{AR}font-size:23px;font-weight:600;line-height:1.4;color:{c};text-align:right">{a}</span></div>'''
flow_steps = [("Bought once", "اشترى مرة"), ("Thank you", "شكراً"), ("Reminder", "تذكير"), ("Buys again", "اشترى تاني")]
flow = ""
for k, (e, a) in enumerate(flow_steps):
    hi = k == 3
    flow += f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;background:{MAROON if hi else PAPER};color:{CREAM if hi else INK};border:2px solid {MAROON if hi else RULE};border-radius:18px;padding:16px 8px"><span style="font-size:25px;font-weight:800;text-align:center;line-height:1.2">{e}</span><span lang="ar" dir="rtl" style="{AR}font-size:22px;font-weight:600;opacity:0.85">{a}</span></div>'
    if k < 3:
        flow += f'<span style="display:flex;align-items:center;flex:none">{ARROW}</span>'
s2 = f'''
{h("Retention = <i style='color:" + MAROON + "'>turning one sale into many.</i>", 66)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">Most small shops chase <b style="color:{INK}">new</b> customers all day and forget the ones who <b style="color:{INK}">already paid</b>. Retention means bringing those people back, often with a simple WhatsApp message.</div>
<div style="display:flex;gap:10px;align-items:stretch">{flow}</div>
<div style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">WHY IT'S WORTH IT</div>
<div style="display:flex;gap:14px">
{why("No ad needed", "They already know you", "A message costs you nothing. A new customer usually costs ad money", "ما محتاج إعلان", MAROON)}
{why("They trust you", "They tried you and liked it", "No need to convince them from zero", "جربوك وعجبتهم", GOLD)}
{why("They spend more", "Regulars try more things", "The second order is often bigger than the first", "الزبون القديم بيصرف أكتر", "#3F6B5A")}
</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
phone = f'''<div style="width:370px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:22px 16px 24px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE}">
<div style="display:flex;align-items:center;gap:10px;padding:0 6px 12px;border-bottom:2px solid {RULE}"><span style="width:38px;height:38px;border-radius:50%;background:{GOLD}"></span><div style="display:flex;flex-direction:column"><span style="font-size:20px;font-weight:800">Your salon</span><span style="font-size:15px;color:{MUTED}">Business account</span></div></div>
<div style="margin-top:14px;width:88%;background:#E8F1E4;border-radius:18px 18px 18px 4px;padding:12px 14px;font-size:20px;font-weight:600;line-height:1.35">Hi Sara! It's been 5 weeks since your last cut. Want your usual Thursday 6 PM slot?</div>
<div style="margin-top:12px;margin-left:auto;width:52%;background:{PAPER};border:2px solid {RULE};border-radius:18px 18px 4px 18px;padding:10px 14px;font-size:20px;font-weight:600;text-align:right">Yes please!</div>
<div style="margin-top:12px;width:70%;background:#E8F1E4;border-radius:18px 18px 18px 4px;padding:10px 14px;font-size:20px;font-weight:600;line-height:1.35">Booked. See you Thursday</div>
</div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 26, 600, MUTED)}</div>'
def stat(n, t):
    return f'<div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="{SERIF}font-weight:800;font-size:42px;line-height:1.05;color:#D9B26A;white-space:nowrap">{n}</span><span style="font-size:21px;font-weight:600;line-height:1.25;color:#EFE4D2">{t}</span></div>'
s3 = f'''
{h("You were going to book <i style='color:" + MAROON + "'>“someday”.</i>", 66)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("YOU", "You kept telling yourself “I need a haircut”. Then this message arrived, and you said yes in 10 seconds.", "كل يوم تقول لازم أقص… والرسالة جات في وقتها")}
{step("THE SALON", "Didn't run an ad. It just remembered when you came last, and asked at the right time.", "ما عمل إعلان… بس اتذكرك في الوقت الصاح")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;display:flex;flex-direction:column;gap:16px">
<span style="font-size:27px;font-weight:600;line-height:1.38"><b>The business side (example):</b> a perfume shop has 300 one-time buyers who said yes to WhatsApp. One evening, it sends each a short personal “refill time?” message:</span>
<div style="display:flex;gap:30px">{stat("300", "messages")}{stat("36", "came back")}{stat("AED 180", "average order")}{stat("AED 6,480", "from one evening")}</div>
</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 step 1 keep a list
def tr(cells, head=False):
    st = f"font-size:{20 if head else 24}px;font-weight:{800 if head else 600};" + (f"letter-spacing:0.12em;color:{GOLD};" if head else "")
    return '<div style="display:grid;grid-template-columns:0.8fr 1.1fr 0.8fr 1.3fr;gap:10px;padding:14px 0;border-top:2px solid ' + RULE + '">' + "".join(f'<span style="{st}">{c}</span>' for c in cells) + '</div>'
s4 = f'''
{h("Write down <i style='color:" + MAROON + "'>who bought what, and when</i>", 64)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">You can't bring people back if you don't remember them. A simple sheet is enough. Add one column most shops forget: <b style="color:{INK}">when will they need you again?</b></div>
<div style="background:#fff;border:2px solid {RULE};border-radius:22px;padding:18px 28px 8px">
{tr(["NAME", "BOUGHT", "DATE", "NEXT NUDGE"], True)}
{tr(["Sara", "Haircut", "2 Nov", "~5 weeks: early Dec"])}
{tr(["Ahmed", "Oud oil 12ml", "15 Oct", "~3 months: mid Jan"])}
{tr(["Huda", "2 abayas", "1 Dec", "new collection drop"])}
</div>
<div style="background:{PAPER};border:2px dashed {GOLD};border-radius:20px;padding:20px 26px;display:flex;flex-direction:column;gap:6px">
<span style="font-size:27px;font-weight:600;line-height:1.35"><b style="color:{GOLD}">Ask at checkout:</b> “Can we WhatsApp you when it's time for a refill?” A yes = permission. No yes = no messages.</span>
{ar("اسأله: نرسل ليك لمن يجي وقت التعبئة؟", 26, 600, MAROON)}
</div>
'''
page(4, "STEP 1 · KEEP A LIST", s4)

# 5 step 2 the 3 messages
def lab(n, what, when, ex, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:20px 28px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:32px;font-weight:800;line-height:1.25">{what} <span style="font-size:24px;font-weight:700;color:{GOLD};letter-spacing:0.06em">· {when}</span></span><span style="font-size:26px;color:{MUTED};line-height:1.35">{ex}</span>{ar(a, 26, 600, MAROON)}</div></div>'''
s5 = f'''
{h("Send just <i style='color:" + MAROON + "'>3 messages</i>", 72)}
<div style="display:flex;flex-direction:column;gap:14px">
{lab(1, "Thank you", "1–2 DAYS AFTER", "Thanks + one useful tip. Café: “Thanks for the beans! Best within 3 weeks of opening.”", "شكراً ونصيحة صغيرة")}
{lab(2, "Reminder", "WHEN THEY'D NEED YOU AGAIN", "Salon at ~5 weeks, perfume at ~3 months, café beans every few weeks. Car wash: “Dusty week? Your usual Saturday slot is free.”", "تذكير في الوقت البيحتاجك فيهو")}
{lab(3, "We miss you", "WHEN THEY'RE OVERDUE", "A real reason to come back: new stock, their favourite is back, a small gift with the next order.", "اشتقنا ليك… وفي حاجة جديدة")}
</div>
<div style="font-size:26px;color:{MUTED};line-height:1.35">Timings are examples. Use your own: how long does your product last?</div>
'''
page(5, "STEP 2 · THE 3 MESSAGES", s5)

# 6 step 3 write it
def bubble(label, col, text, good):
    icon = (f'<svg aria-hidden="true" width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#3F6B5A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>' if good else
            f'<svg aria-hidden="true" width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>')
    bg = "#E8F1E4" if good else "#fff"
    return f'''<div style="display:flex;flex-direction:column;gap:10px"><span style="display:flex;align-items:center;gap:10px;font-weight:800;font-size:22px;letter-spacing:0.16em;color:{col}">{icon}{label}</span>
<div style="background:{bg};border:2px solid {RULE};border-radius:22px 22px 22px 6px;padding:20px 24px;font-size:28px;font-weight:600;line-height:1.38">{text}</div></div>'''
s6 = f'''
{h("Sound like a person, <i style='color:" + MAROON + "'>not a flyer</i>", 66)}
{bubble("BLAST", MAROON, "Dear valued customer!! 20% OFF EVERYTHING this weekend only!!! Visit us now!!", False)}
{bubble("PERSONAL", "#3F6B5A", "Hi Ahmed, it's Layla from the perfume shop. The oud oil you took in October is probably running low. Want me to keep one aside for you this week?", True)}
<div lang="ar" dir="rtl" style="{AR}background:#E8F1E4;border:2px solid {RULE};border-radius:22px 22px 6px 22px;padding:18px 24px;font-size:28px;font-weight:600;line-height:1.6;text-align:right">أهلاً أحمد، معاك ليلى من محل العطور. العود الشلتو في أكتوبر قرّب يخلص؟ نحجز ليك واحد الأسبوع ده؟</div>
<div style="display:flex;gap:12px;flex-wrap:wrap;font-size:24px;font-weight:700">
<span style="background:{MAROON};color:{CREAM};border-radius:999px;padding:10px 20px">Their name</span>
<span style="background:{MAROON};color:{CREAM};border-radius:999px;padding:10px 20px">Who you are</span>
<span style="background:{MAROON};color:{CREAM};border-radius:999px;padding:10px 20px">What they bought</span>
<span style="background:{MAROON};color:{CREAM};border-radius:999px;padding:10px 20px">One easy question</span>
</div>
'''
page(6, "STEP 3 · WRITE IT", s6)

# 7 step 4 measure
s7 = f'''
{h("Track one number: <i style='color:" + MAROON + "'>repeat rate</i>", 66)}
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:30px 34px;display:flex;flex-direction:column;gap:14px">
<span style="font-size:30px;font-weight:700;line-height:1.35">Repeat rate = customers who bought <b style="color:#D9B26A">2+ times</b> ÷ all customers</span>
<span style="font-size:27px;font-weight:600;color:#EFE4D2;line-height:1.35">Example: a café had 400 customers this month. 120 came more than once.</span>
<span style="{SERIF}font-weight:800;font-size:56px;color:#D9B26A;line-height:1.05">120 ÷ 400 = 30%</span>
</div>
{rows_tbl([
 ("Check it monthly", "same day each month, same sheet. Is it going up?"),
 ("Count the replies", "how many people answered your reminder, and how many bought"),
 ("Ask “how did you hear?”", "when someone returns, note if a message brought them"),
], 330)}
{ar("الرقم ده لو طلع… معناها الناس بتحبك وبترجع.", 32, 700, MAROON)}
'''
page(7, "STEP 4 · MEASURE IT", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 win-back mistakes", 76)}
<div style="display:flex;flex-direction:column">
{mis("Messaging people who never said yes", "ask at checkout, and make it easy to say “stop”. Spam gets you blocked")}
{mis("One blast to everyone", "match the message to what they bought and when")}
{mis("Always a discount", "give a reason instead: new stock, their usual slot, a refill reminder")}
{mis("Too many messages", "thank you, reminder, one “we miss you”. Then once a month at most")}
</div>
{ar("رسالة وحدة في وقتها… أحسن من عشرة رسايل ساكت.", 32, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your win-back checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("Ask permission at checkout")}
{ck("Sheet: name, bought, date, next nudge")}
{ck("Thank-you message in 1–2 days")}
{ck("Reminder when they'd need you again")}
{ck("One “we miss you” with a real reason")}
{ck("Name + what they bought, no blasts")}
{ck("Repeat rate, checked every month")}
</div>
{ar("الزبون الاشترى منك مرة… هو أقرب زول يشتري تاني.", 32, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your quiet January</span>
<span>2. <b>Send</b> it to a friend with a small shop</span>
<span>3. <b>Follow</b> for Lesson 24 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 24 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="23", topic="Win Them Back", tag="WHATSAPP · RETENTION", hook="They bought once. Here's how to make it twice.",
             ar_topic="رجّع الزبون", ar_hook="اشترى منك مرة؟ خليهو يرجع تاني.")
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
