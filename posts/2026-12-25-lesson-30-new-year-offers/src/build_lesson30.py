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
LESSON = "LESSON 30"; TOPIC = "NEW-YEAR OFFERS"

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
{h("A no-discount offer = you <i style='color:" + MAROON + "'>add value</i> instead of cutting the price.", 62)}
<div style="display:flex;gap:18px">
<div style="flex:1;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:24px 28px;display:flex;flex-direction:column;gap:8px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{MUTED}">DISCOUNT</span>
<span style="{SERIF}font-weight:800;font-size:46px">“20% off”</span>
<span style="font-size:26px;color:{MUTED};line-height:1.35">Same product, less money. Customers learn to wait for the next sale.</span>
</div>
<div style="flex:1;background:{MAROON};color:{CREAM};border:2px solid {MAROON};border-radius:22px;padding:24px 28px;display:flex;flex-direction:column;gap:8px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:#D9B26A">NO-DISCOUNT OFFER</span>
<span style="{SERIF}font-weight:800;font-size:46px">“+ a free gift”</span>
<span style="font-size:26px;color:#EFE4D2;line-height:1.35">Same price, more value. Your price stays strong after January.</span>
</div>
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:26px 34px;display:flex;flex-direction:column;gap:12px">
<span style="font-size:30px;font-weight:600;line-height:1.4"><b style="color:{GOLD}">Quick math (example):</b> you sell an item for AED 100 and keep AED 40 profit.</span>
<span style="font-size:30px;font-weight:600;line-height:1.4">20% off = AED 20 less = only <b>AED 20 profit</b>. You must sell <b style="color:{MAROON}">twice as many</b> just to earn the same.</span>
</div>
{ar("الخصم بياكل ربحك. زيد القيمة وخلّي السعر زي ما هو.", 34, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
phone = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:24px 18px 26px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:14px">
<div style="display:flex;align-items:center;gap:12px"><span style="width:44px;height:44px;border-radius:50%;background:{GOLD};flex:none"></span><span style="font-size:21px;font-weight:800">your_corner_cafe</span><span style="font-size:18px;color:{MUTED};margin-left:auto">2h</span></div>
<div style="display:flex;gap:6px"><span style="flex:1;height:5px;border-radius:3px;background:{INK}"></span><span style="flex:1;height:5px;border-radius:3px;background:#E3DACB"></span><span style="flex:1;height:5px;border-radius:3px;background:#E3DACB"></span></div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:26px 22px;display:flex;flex-direction:column;gap:12px">
<span style="font-weight:800;font-size:18px;letter-spacing:0.18em;color:#D9B26A">NEW YEAR, NEW REGULAR</span>
<span style="{SERIF}font-weight:800;font-size:34px;line-height:1.1">Your first coffee of 2027 comes with a free cookie</span>
<span style="font-size:20px;font-weight:600;line-height:1.35;color:#EFE4D2">+ double stamps on your card all January</span>
<span style="align-self:flex-start;background:{CREAM};color:{MAROON};font-size:18px;font-weight:800;padding:8px 14px;border-radius:999px">Until 15 Jan</span>
</div>
<div style="border:2px solid #E3DACB;border-radius:999px;padding:12px 18px;font-size:18px;color:{MUTED}">Send message</div>
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("You've seen this. <i style='color:" + MAROON + "'>And it worked on you.</i>", 62)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:24px">
{step("HOW IT FELT", "Like a welcome, not a cheap sale.", "حسّيت إنهم مرحبين بيك، ما إنو حاجة رخيصة")}
{step("WHY YOU WENT", "A small gift with a real end date.", "هدية صغيرة وليها آخر يوم")}
{step("WHY YOU CAME BACK", "Double stamps: you want to fill the card.", "الختم الدبل خلاك ترجع تاني")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example numbers):</b> a salon haircut is AED 150. 20% off costs AED 30 per client. “First booking of 2027 gets a free hair mask” costs AED 15. For 40 January bookings: <b>AED 600 instead of AED 1,200</b>, and the price stays AED 150.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 STEP 1 — pick the bonus
def rw(name, ex, a, hi=False):
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK; sub = "#EFE4D2" if hi else MUTED
    return f'''<div style="background:{bg};color:{fg};border:2px solid {MAROON if hi else RULE};border-radius:22px;padding:20px 30px;display:flex;flex-direction:column;gap:4px">
<span style="{SERIF}font-weight:800;font-size:38px">{name}</span>
<span style="font-size:27px;color:{sub};line-height:1.35">{ex}</span>
<div lang="ar" dir="rtl" style="{AR}font-size:26px;font-weight:600;text-align:right;color:{sub}">{a}</div></div>'''
s4 = f'''
{h("Pick a bonus that <i style='color:" + MAROON + "'>costs you little</i> but feels big", 62)}
<div style="display:flex;flex-direction:column;gap:14px">
{rw("A free extra", "Perfume shop: a free travel-size with any bottle.", "حاجة صغيرة مجاناً مع الطلب", True)}
{rw("A free service", "Abaya store: free hemming to your size.", "خدمة مجاناً زي التقصير")}
{rw("An upgrade", "Restaurant: free dessert platter for tables of 4.", "ترقية بدون قروش زيادة")}
{rw("A voucher for next month", "Café: AED 20 off your next visit in February.", "قسيمة للشهر الجاي، بترجّع الزبون")}
</div>
<div style="font-size:27px;font-weight:600;line-height:1.4"><b style="color:{GOLD}">The test:</b> would a customer tell a friend about it? And does it cost you much less than the discount would?</div>
'''
page(4, "STEP 1 · THE BONUS", s4)

# 5 STEP 2 — give it a new-year reason
rewr = [("20% off everything", "Your first oud of 2027 comes with a free travel-size. Until 15 Jan."),
        ("Abayas on sale", "Start 2027 right: any abaya + free hemming, ready in 2 days."),
        ("New year discount on cuts", "First booking of 2027 gets a free hair mask. Book this week.")]
rr = ""
for w_, s_ in rewr:
    rr += f'<div style="display:grid;grid-template-columns:300px 1fr;gap:26px;border-top:2px solid {RULE};padding:20px 0;align-items:center"><span style="font-size:27px;color:{MUTED};text-decoration:line-through;line-height:1.3">{w_}</span><span style="font-size:29px;font-weight:700;line-height:1.3">{s_}</span></div>'
s5 = f'''
{h("Give it a <i style='color:" + MAROON + "'>new-year reason</i>", 74)}
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;display:flex;flex-direction:column;gap:8px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:#D9B26A">FILL IN THE BLANKS</span>
<span style="font-size:33px;font-weight:600;line-height:1.35">“Your first <u>[product]</u> of 2027 comes with <u>[bonus]</u>, until <u>[real date]</u>.”</span>
</div>
<div style="display:grid;grid-template-columns:300px 1fr;gap:26px;font-size:21px;font-weight:800;letter-spacing:0.16em;color:{GOLD}"><span>BORING</span><span>NEW-YEAR OFFER</span></div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE};margin-top:-14px">{rr}</div>
{ar("«أول طلب في ٢٠٢٧» أحلى من «خصم ٢٠٪». الناس بتحب البداية الجديدة.", 31, 700, MAROON)}
'''
page(5, "STEP 2 · THE REASON", s5)

# 6 STEP 3 — timeline with a real deadline
tl = [("BEFORE 31 DEC", "Tease it + let people pre-book", "Story: “Something for your first visit of 2027.”"),
      ("1–3 JAN", "Launch post + WhatsApp message", "The full offer, the bonus and the end date."),
      ("MID-JANUARY", "Show real customers using it", "A photo or a review, with their OK."),
      ("LAST 2 DAYS", "One honest reminder", "“Ends Thursday.” Then really end it.")]
tr = ""
for d_, a_, b_ in tl:
    tr += f'<div style="display:grid;grid-template-columns:250px 1fr;gap:24px;border-top:2px solid {RULE};padding:20px 0"><span style="font-weight:800;font-size:24px;letter-spacing:0.12em;color:{GOLD};padding-top:4px">{d_}</span><div style="display:flex;flex-direction:column;gap:4px"><span style="font-size:31px;font-weight:800;color:{MAROON};line-height:1.25">{a_}</span><span style="font-size:27px;color:{MUTED};line-height:1.35">{b_}</span></div></div>'
s6 = f'''
{h("Plan it with a <i style='color:" + MAROON + "'>real deadline</i>", 72)}
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{tr}</div>
<div style="font-size:29px;font-weight:600;line-height:1.4">Only say “limited” if it really is: a real end date, or real stock (“only 50 gift boxes”). People notice when a “last day” comes back.</div>
{ar("الموعد لو قلتو، التزم بيهو. الثقة أغلى من بيعة زيادة.", 33, 700, MAROON)}
'''
page(6, "STEP 3 · THE TIMELINE", s6)

# 7 STEP 4 — do the math
def row(lbl, a, b, bold=False):
    fw = 800 if bold else 600
    return f'<div style="display:grid;grid-template-columns:1fr 230px 230px;border-top:2px solid {RULE};padding:16px 0;font-size:28px;font-weight:{fw}"><span>{lbl}</span><span style="justify-self:end">{a}</span><span style="justify-self:end;color:{MAROON}">{b}</span></div>'
s7 = f'''
{h("Do the math <i style='color:" + MAROON + "'>before</i> you post", 74)}
<div style="font-size:28px;color:{MUTED};line-height:1.4">Example: perfume shop, bottle AED 200, it costs the shop AED 100. They sell 100 bottles in January.</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:22px 32px 6px">
<div style="display:grid;grid-template-columns:1fr 230px 230px;font-size:20px;font-weight:800;letter-spacing:0.14em;color:{GOLD};padding-bottom:12px"><span></span><span style="justify-self:end">20% OFF</span><span style="justify-self:end">FREE GIFT</span></div>
{row("Customer pays", "AED 160", "AED 200")}
{row("Cost of the bottle", "AED 100", "AED 100")}
{row("Cost of the gift", "AED 0", "AED 12")}
{row("Profit per bottle", "AED 60", "AED 88", True)}
{row("Profit on 100 bottles", "AED 6,000", "AED 8,800", True)}
</div>
<div style="font-size:29px;font-weight:600;line-height:1.4"><b style="color:{MAROON}">After January, count:</b> how many used the offer, how many were new, and how many came back in February.</div>
'''
page(7, "STEP 4 · THE MATH", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:36px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes with new-year offers", 70)}
<div style="display:flex;flex-direction:column">
{mis("A bonus nobody wants (a random keychain)", "something your customers already ask for")}
{mis("A “last day” that keeps coming back", "one real end date, then stop")}
{mis("Hidden conditions (“T&amp;C apply”)", "write the conditions in the post, in plain words")}
{mis("Giving a discount AND a bonus", "pick one, and keep the profit you planned")}
</div>
{ar("العرض الصاح بيجيب زبون، والكضب بيطرّدو.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:36px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your new-year offer checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:44px 44px;display:flex;flex-direction:column;gap:30px">
{ck("Same price, plus a bonus")}
{ck("Bonus costs less than the discount")}
{ck("A “first of 2027” name in one sentence")}
{ck("A real end date (or real stock)")}
{ck("Tease, launch, proof, one reminder")}
{ck("Count new and returning customers")}
</div>
{ar("اعمل سكرينشوت وجهّز عرضك قبل راس السنة.", 40, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA (+ workshop line until 16 Jan 2027)
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:16px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it before you plan January</span>
<span>2. <b>Send</b> it to a friend with a small shop</span>
<span>3. <b>Follow</b> for Lesson 31 tomorrow</span>
</div>
<div style="border:3px solid {GOLD};border-radius:24px;padding:20px 34px;display:flex;flex-direction:column;gap:4px">
<span style="font-size:29px;font-weight:700;line-height:1.35">Start 2027 knowing the basics: my live workshop, <b style="color:{MAROON};white-space:nowrap">Sat 16 Jan</b>.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:29px;font-weight:600;text-align:right;color:{MAROON}">ورشتي «مدخل إلى عالم التسويق»، السبت ١٦ يناير</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 31 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="30", topic="New-Year Offers", tag="SALES STRATEGY", hook="Bring in January customers without cutting your price.",
             ar_topic="عروض السنة الجديدة", ar_hook="جيب زباين يناير من غير ما تكسّر سعرك.")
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
