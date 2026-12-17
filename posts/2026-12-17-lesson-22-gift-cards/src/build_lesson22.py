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
LESSON = "LESSON 22"; TOPIC = "GIFT CARDS"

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
s2 = f'''
{h("Gift card = <i style='color:" + MAROON + "'>a visit, paid for today.</i>", 66)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">Someone pays you <b style="color:{INK}">now</b> for a coffee, a haircut or a perfume that <b style="color:{INK}">someone else</b> will enjoy later. You sell a future visit, and the buyer does your marketing by gifting it.</div>
<div style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">WHY SHOPS LOVE IT</div>
<div style="display:flex;gap:14px">
{why("Cash now", "Money comes in before the visit", "Sold in December, used in January, the quiet month", "القروش تجيك هسي", MAROON)}
{why("New people", "The receiver often never tried you", "A friend brings someone new through your door", "زول جديد يجيك من غير إعلان", GOLD)}
{why("Spend more", "People rarely spend exactly the card", "A 200 card often ends as a bigger bill", "غالباً بيصرف أكتر من الكرت", "#3F6B5A")}
</div>
{ar("إنت ما بتبيع كرت… بتبيع زيارة جاية.", 32, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
phone = f'''<div style="width:360px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:22px 16px 24px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE}">
<div style="display:flex;align-items:center;gap:10px;padding:0 6px 12px;border-bottom:2px solid {RULE}"><span style="width:38px;height:38px;border-radius:50%;background:{RULE}"></span><span style="font-size:20px;font-weight:800">Your friend</span></div>
<div style="margin-top:14px;background:#E8F1E4;border-radius:18px 18px 18px 4px;padding:12px;display:flex;flex-direction:column;gap:10px">
<div style="border-radius:14px;background:{MAROON};color:{CREAM};padding:18px 16px;display:flex;flex-direction:column;gap:6px">
<span style="font-weight:800;font-size:15px;letter-spacing:0.2em;color:#D9B26A">GIFT CARD</span>
<span style="{SERIF}font-weight:800;font-size:52px;line-height:1;color:#D9B26A">AED 200</span>
<span style="font-size:17px;font-weight:600;color:#EFE4D2">For you · Valid till 31 Mar</span>
<span style="font-size:15px;font-weight:700;letter-spacing:0.12em;color:#EFE4D2">CODE GC-0417</span>
</div>
<span style="font-size:20px;font-weight:600;line-height:1.3">Happy birthday! Go treat yourself this week</span>
</div>
<div style="margin-top:12px;align-self:flex-end;margin-left:auto;width:70%;background:{PAPER};border:2px solid {RULE};border-radius:18px 18px 4px 18px;padding:10px 14px;font-size:20px;font-weight:600;text-align:right">Omg thank you!! Booking now</div>
</div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 26, 600, MUTED)}</div>'
def stat(n, t):
    return f'<div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="{SERIF}font-weight:800;font-size:42px;line-height:1.05;color:#D9B26A;white-space:nowrap">{n}</span><span style="font-size:21px;font-weight:600;line-height:1.25;color:#EFE4D2">{t}</span></div>'
s3 = f'''
{h("You got one. <i style='color:" + MAROON + "'>Then you went.</i>", 66)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("YOU", "A friend sent you a gift card on WhatsApp for a salon you'd never tried. You booked the same week.", "صاحبك رسل ليك كرت… وإنت مشيت طوالي")}
{step("THE SALON", "Got paid weeks earlier, and got a new client without spending a dirham on ads.", "قبضت قروشها بدري… وكسبت زبونة جديدة")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;display:flex;flex-direction:column;gap:16px">
<span style="font-size:27px;font-weight:600;line-height:1.38"><b>The business side (example):</b> a salon sells 40 gift cards of AED 200 in December = <b style="color:#D9B26A">AED 8,000 before January even starts.</b> Then in January:</span>
<div style="display:flex;gap:30px">{stat("34", "cards used")}{stat("22", "first-time clients")}{stat("AED 260", "average bill")}{stat("9", "booked again")}</div>
</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 step 1 pick the card
def lab(n, what, where, a):
    return f'''<div style="display:flex;gap:24px;align-items:center;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:18px 28px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:32px;font-weight:800;line-height:1.25">{what}</span><span style="font-size:26px;color:{MUTED};line-height:1.35">{where}</span>{ar(a, 26, 600, MAROON)}</div></div>'''
s4 = f'''
{h("Pick your card: <i style='color:" + MAROON + "'>3 types</i>", 68)}
<div style="display:flex;flex-direction:column;gap:14px">
{lab(1, "Amount card", "AED 100 / 200 / 300 to spend on anything. Easy for the buyer, like cash for your shop.", "كرت بمبلغ: يصرف بيهو أي حاجة")}
{lab(2, "Experience card", "“Brunch for 2”, “Hair + nails day”, “Perfume try-on session”. Feels like a real present, not money.", "كرت تجربة: فطور لي اتنين، يوم سبا")}
{lab(3, "Bundle card", "“10 coffees for the price of 9”. Perfect for someone who visits a lot, and it brings them back 10 times.", "كرت باقة: عشرة قهوة… يرجع ليك عشرة مرات")}
</div>
<div style="background:{PAPER};border:2px dashed {GOLD};border-radius:20px;padding:20px 26px;font-size:27px;font-weight:600;line-height:1.35"><b style="color:{GOLD}">Start simple:</b> 2–3 fixed amounts or 1 experience. Too many choices = the buyer just leaves.</div>
'''
page(4, "STEP 1 · PICK THE CARD", s4)

# 5 step 2 make it gift-ready
def use(t, ex):
    return f'<div style="display:flex;gap:18px;align-items:flex-start">{arr()}<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:29px;font-weight:800;line-height:1.25">{t}</span><span style="font-size:25px;color:{MUTED};line-height:1.35">{ex}</span></div></div>'
card = f'''<div style="width:400px;flex:none;border-radius:24px;background:{MAROON};color:{CREAM};padding:28px 26px;display:flex;flex-direction:column;gap:10px;box-shadow:12px 12px 0 {RULE}">
<span style="font-weight:800;font-size:18px;letter-spacing:0.2em;color:#D9B26A">GIFT CARD · YOUR SHOP</span>
<span style="{SERIF}font-weight:800;font-style:italic;font-size:44px;line-height:1.05">Brunch for 2</span>
<span style="height:2px;background:rgba(246,241,231,0.3)"></span>
<span style="font-size:21px;font-weight:600;color:#EFE4D2">To: Mariam · From: Huda</span>
<span style="font-size:21px;font-weight:600;color:#EFE4D2;font-style:italic">“For surviving December with me”</span>
<span style="font-size:19px;font-weight:700;letter-spacing:0.1em;color:#D9B26A;margin-top:6px">CODE BR-0108 · VALID TILL 31 MAR</span>
<span style="font-size:18px;color:#EFE4D2;line-height:1.3">Book on WhatsApp · Show this at the counter</span>
</div>'''
s5 = f'''
{h("Make it <i style='color:" + MAROON + "'>feel like a gift</i>", 70)}
<div style="display:flex;gap:40px;align-items:center">
{card}
<div style="flex:1;display:flex;flex-direction:column;gap:20px">
{use("A nice design", "an image or PDF they can forward, or a printed card in an envelope")}
{use("To / From + a short note", "the buyer's words make it personal")}
{use("One clear code", "so you know which card is which")}
{use("Expiry + how to use it", "written on the card, not hidden")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:20px;padding:22px 28px;display:flex;flex-direction:column;gap:6px">
<span style="font-weight:800;font-size:20px;letter-spacing:0.16em;color:#D9B26A">THE LAST-MINUTE BUYER IS YOUR BEST BUYER</span>
<span style="font-size:29px;font-weight:700;line-height:1.3">A digital card on WhatsApp in 5 minutes saves someone who forgot a birthday.</span>
</div>
{ar("خلي الكرت يشبه الهدية… ما يشبه الفاتورة.", 32, 700, MAROON)}
'''
page(5, "STEP 2 · MAKE IT GIFT-READY", s5)

# 6 step 3 sell it
s6 = f'''
{h("Sell it where <i style='color:" + MAROON + "'>gifters</i> already are", 64)}
{rows_tbl([
 ("At the counter", "a small sign next to the card machine: “Gift cards here, any amount”"),
 ("On Instagram", "a story + a pinned post: “Last-minute gift? On WhatsApp in 5 minutes”"),
 ("On WhatsApp", "one message to your list a week before a big gifting day"),
 ("In the box", "a small “give this to a friend” card inside every order"),
], 290)}
<div style="display:flex;flex-direction:column;gap:8px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.16em;color:{GOLD}">BEST TIMES TO PUSH IT</span>
<span style="font-size:29px;line-height:1.38">New Year, Mother's Day, birthdays, graduations, weddings, Teacher's Day, and “thank you” gifts for staff and clients.</span>
</div>
{ar("الناس بتدور على هدية… خليها تلقاها عندك.", 32, 700, MAROON)}
'''
page(6, "STEP 3 · SELL IT", s6)

# 7 step 4 track + turn into regulars
def tr(cells, head=False):
    st = f"font-size:{20 if head else 24}px;font-weight:{800 if head else 600};" + (f"letter-spacing:0.12em;color:{GOLD};" if head else "")
    return '<div style="display:grid;grid-template-columns:1.1fr 0.9fr 1fr 1fr;gap:10px;padding:14px 0;border-top:2px solid ' + RULE + '">' + "".join(f'<span style="{st}">{c}</span>' for c in cells) + '</div>'
s7 = f'''
{h("Track every card. <i style='color:" + MAROON + "'>Then win the receiver.</i>", 60)}
<div style="background:#fff;border:2px solid {RULE};border-radius:22px;padding:18px 28px 8px">
{tr(["CODE", "VALUE", "SOLD", "USED"], True)}
{tr(["GC-0417", "AED 200", "12 Dec", "8 Jan ✓"])}
{tr(["BR-0108", "Brunch 2", "20 Dec", "—"])}
{tr(["GC-0422", "AED 100", "28 Dec", "AED 40 left"])}
</div>
<div style="font-size:27px;color:{MUTED};line-height:1.35">A simple sheet stops a card being used twice and shows you who still hasn't come.</div>
<div style="display:flex;flex-direction:column;gap:16px">
{use("Treat the receiver like a VIP", "they're meeting you for the first time")}
{use("Ask for their WhatsApp (with permission)", "so you can invite them again")}
{use("Give a reason to come back", "“Your next visit: free dessert”, valid for 30 days")}
</div>
{ar("الكرت بيجيب الزول مرة… إنت خليهو يرجع.", 32, 700, MAROON)}
'''
page(7, "STEP 4 · TRACK & KEEP THEM", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 gift card mistakes", 76)}
<div style="display:flex;flex-direction:column">
{mis("Hidden rules and surprise expiry", "write the expiry and how to use it on the card itself, and check your local rules")}
{mis("No record of who bought what", "one code per card and a simple sheet: sold, used, balance left")}
{mis("Discounting the card too much", "add a small bonus (“+ free dessert”) instead of selling AED 200 for 150")}
{mis("Forgetting the receiver after one visit", "welcome them, ask for their WhatsApp and give them a reason to come back")}
</div>
{ar("الكرت ما نهاية البيعة… دي بداية زبون.", 32, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your gift card checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("2–3 amounts or 1 experience card")}
{ck("Nice design + To / From + note")}
{ck("One code, expiry and rules on the card")}
{ck("Digital version ready in 5 minutes")}
{ck("Sign at the counter + pinned post")}
{ck("Sheet: sold, used, balance left")}
{ck("A “come back” offer for the receiver")}
</div>
{ar("شهر الهدايا ده… بيع فيهو زيارات السنة الجاية.", 34, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it before the next gifting day</span>
<span>2. <b>Send</b> it to a friend with a small business</span>
<span>3. <b>Follow</b> for Lesson 23 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 23 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")


# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="22", topic="Gift Cards", tag="SALES STRATEGY", hook="Sell January's visits in December, and turn every gift into a new customer.",
             ar_topic="كروت الهدايا", ar_hook="بيع زيارة الشهر الجاي هسي… والهدية تجيب ليك زبون جديد.")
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
