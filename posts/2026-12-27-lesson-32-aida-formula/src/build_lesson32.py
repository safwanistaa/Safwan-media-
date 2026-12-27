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
LESSON = "LESSON 32"; TOPIC = "AIDA FORMULA"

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
{h("AIDA = the 4 steps every buyer takes <i style='color:" + MAROON + "'>in their head</i>", 62)}
<div style="display:flex;gap:10px;align-items:center">
{flowbox("Attention<br>“Oh, what's this?”", "انتباه")}{ARR}{flowbox("Interest<br>“Tell me more”", "اهتمام")}{ARR}{flowbox("Desire<br>“I want that”", "رغبة")}{ARR}{flowbox("Action<br>“OK, ordering”", "خطوة", True)}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:26px 34px;display:flex;flex-direction:column;gap:12px">
<span style="font-size:30px;font-weight:600;line-height:1.4">Your post, ad or message should walk people through <b style="color:{MAROON}">all 4 steps, in this order</b>.</span>
<span style="font-size:30px;font-weight:600;line-height:1.4">Skip one and they scroll away. Most shop posts jump straight from a photo to “Order now”.</span>
</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4"><b style="color:{GOLD}">vs PAS (Lesson 06):</b> PAS starts from a problem. AIDA works even when there is no problem, just something nice to want: a cake, a perfume, a new abaya.</div>
{ar("الزول لازم يشوف، يهتم، يتمنّى، وبعدين يشتري.", 34, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
def tagline(letter, t):
    return f'<div style="display:flex;gap:10px;align-items:flex-start"><span style="width:30px;height:30px;border-radius:8px;background:{GOLD};color:#fff;font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center;flex:none;margin-top:2px">{letter}</span><span style="font-size:19px;line-height:1.35">{t}</span></div>'
phone = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:22px 18px 22px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:12px">
<div style="display:flex;align-items:center;gap:10px;padding:0 4px"><span style="width:38px;height:38px;border-radius:50%;background:{MAROON};flex:none"></span><span style="font-size:19px;font-weight:800">Sweet Corner</span><span style="margin-left:auto;font-size:16px;color:{MUTED}">3:40 PM</span></div>
<div style="height:200px;border-radius:18px;background:linear-gradient(135deg,#E9B86A,#B9762A);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center;gap:4px"><span style="{SERIF}font-weight:800;font-size:40px;line-height:1.05">Kunafa out<br>at 4 PM</span><span style="font-size:18px;font-weight:700;letter-spacing:0.1em">STILL WARM</span></div>
{tagline("A", "<b>Kunafa out of the oven at 4 PM.</b>")}
{tagline("I", "Soft cheese, crispy top, made in small trays.")}
{tagline("D", "Picture the cheese stretching on the first bite.")}
{tagline("A", "<b>Reply 1 and we keep a piece for you.</b>")}
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 26, 600, MUTED)}</div>'
s3 = f"""
{h("You weren't hungry. <i style='color:" + MAROON + "'>Then you saw this.</i>", 62)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:20px">
{step("ATTENTION", "The warm photo stopped your thumb.", "الصورة وقّفت صباعك")}
{step("INTEREST", "Two lines told you what it is.", "عرفت هي شنو بالضبط")}
{step("DESIRE", "You could almost taste it.", "حسّيت بطعمها قبل تاكلها")}
{step("ACTION", "Replying “1” took 2 seconds.", "كتبت «1» وخلاص")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example numbers):</b> a dessert shop posts “Kunafa available, AED 18” and gets 3 orders. Same photo, same price, written with AIDA: <b>21 pieces reserved</b> before 4 PM.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4/5 the four letters
def letter(L, name, job, every, weak, strong, a):
    return f'''<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:24px 30px;display:flex;flex-direction:column;gap:10px">
<div style="display:flex;gap:20px;align-items:center"><span style="width:72px;height:72px;border-radius:18px;background:{MAROON};color:{CREAM};{SERIF}font-weight:800;font-size:46px;display:flex;align-items:center;justify-content:center;flex:none">{L}</span>
<div style="display:flex;flex-direction:column;gap:2px;flex:1"><span style="{SERIF}font-weight:800;font-size:40px;line-height:1.1">{name}</span><span style="font-size:27px;font-weight:600;line-height:1.3">{job}</span></div></div>
<span style="font-size:25px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Everyday:</b> {every}</span>
<div style="display:flex;flex-direction:column;gap:6px;border-top:2px solid {RULE};padding-top:10px">
<span style="font-size:26px;color:{MUTED};line-height:1.3"><s>{weak}</s></span>
<span style="font-size:28px;font-weight:700;color:{MAROON};line-height:1.3">{strong}</span>
</div>
{ar(a, 26, 600, MUTED)}
</div>'''
s4 = f'''
{h("Step 1 and 2: <i style='color:" + MAROON + "'>stop them, then hook them</i>", 60)}
{letter("A", "Attention", "Stop the thumb in the first line or first second.", "the seller in the souq who says the one thing that makes you turn around.", "“New perfume in stock.”", "“The perfume strangers stop you in the mall to ask about.”", "أول سطر لازم يوقّف الزول")}
{letter("I", "Interest", "Say what it is and why it is for them.", "the seller saying “this one is light, made for the heat”.", "“Great quality, best price.”", "“Oud with vanilla. Soft, lasts all day, made for people who hate strong perfume.”", "قول هو شنو، وليه يهمّو هو بالذات")}
'''
page(4, "STEP 1–2 · A + I", s4)

s5 = f'''
{h("Step 3 and 4: <i style='color:" + MAROON + "'>make them want it, then ask</i>", 60)}
{letter("D", "Desire", "Help them picture life with it, and show proof.", "a friend showing you holiday photos. Suddenly you want to go too.", "“Amazing perfume, you will love it!”", "“Picture walking into the wedding and someone asks what you're wearing.” + one real review.", "خلّي الزول يتخيّل نفسو وهو مستعملو")}
{letter("A", "Action", "Give ONE easy next step, and say it clearly.", "the waiter asking “Shall I bring it?” instead of waiting for you.", "“For more info, contact us.”", "“Reply OUD and we send the price and delivery time.”", "خطوة واحدة وسهلة، ما تحيّر الزول")}
'''
page(5, "STEP 3–4 · D + A", s5)

# 6 BEFORE / AFTER (salon)
def line(L, t, a):
    return f'<div style="display:flex;gap:18px;align-items:flex-start;padding:14px 0;border-top:2px solid {RULE}"><span style="width:50px;height:50px;border-radius:12px;background:{GOLD};color:#fff;font-weight:800;font-size:28px;display:flex;align-items:center;justify-content:center;flex:none">{L}</span><div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:29px;font-weight:600;line-height:1.35">{t}</span>{ar(a, 25, 600, MUTED)}</div></div>'
s6 = f'''
{h("Same salon, <i style='color:" + MAROON + "'>two captions</i>", 74)}
<div style="background:{PAPER};border:2px dashed {RULE};border-radius:22px;padding:20px 30px;display:flex;gap:16px;align-items:center">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{MUTED};flex:none">BEFORE</span>
<span style="font-size:30px;font-weight:600;color:{MUTED}">“Keratin treatment available. Book now.”</span>
</div>
<div style="background:#fff;border:3px solid {MAROON};border-radius:24px;padding:18px 32px 8px">
<div style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{MAROON};padding-bottom:10px">AFTER, WITH AIDA (EXAMPLE)</div>
{line("A", "<b>Wake up, shake your hair, and go.</b>", "اصحى، هزّ شعرك، وامرق")}
{line("I", "Our keratin treatment calms frizz, so blow-drying takes minutes, not an hour.", "الكيراتين بيهدّي الهيشان والسشوار ما بياخد ساعة")}
{line("D", "Picture no more hair ties in your bag. A client told us: “I stopped carrying a brush.”", "تخيّل شنطتك من غير فرشة ولا ربّاطة")}
{line("A", "<b>Send KERATIN on WhatsApp for this week's times.</b>", "رسّل «كيراتين» في الواتساب عشان مواعيد الأسبوع ده")}
</div>
<div style="font-size:26px;color:{MUTED};line-height:1.4">Only use quotes and results that are real. A screenshot of a real review is the best Desire line you have.</div>
'''
page(6, "BEFORE / AFTER", s6)

# 7 formula + where to use it
def use(t, ex):
    return f'<div style="flex:1;min-width:0;background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:18px 22px;display:flex;flex-direction:column;gap:6px"><span style="font-size:28px;font-weight:800;color:{MAROON}">{t}</span><span style="font-size:24px;color:{MUTED};line-height:1.35">{ex}</span></div>'
s7 = f'''
{h("Copy this formula", 80)}
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:28px 34px;display:flex;flex-direction:column;gap:12px">
<span style="font-size:30px;font-weight:600;line-height:1.35"><b>A</b> · [one line that stops the scroll]</span>
<span style="font-size:30px;font-weight:600;line-height:1.35"><b>I</b> · [what it is] + [who it's for]</span>
<span style="font-size:30px;font-weight:600;line-height:1.35"><b>D</b> · [picture the result] + [real proof]</span>
<span style="font-size:30px;font-weight:600;line-height:1.35"><b>A</b> · [one easy step] + [by when, if it's real]</span>
</div>
<div style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">IT WORKS EVERYWHERE</div>
<div style="display:flex;gap:16px">
{use("Reel", "First 2 seconds = A. Middle = I + D. Last line on screen = A.")}
{use("Ad", "Picture = A. Headline + text = I + D. Button = A.")}
</div>
<div style="display:flex;gap:16px">
{use("WhatsApp", "First line in the preview = A. One short paragraph, then the reply word.")}
{use("Shop poster", "Big word = A. Small text = I + D. QR code = A.")}
</div>
{ar("نفس الأربعة خطوات في الريل، الإعلان، الواتساب والبوستر.", 30, 700, MAROON)}
'''
page(7, "THE FORMULA", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:36px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 AIDA mistakes", 76)}
<div style="display:flex;flex-direction:column">
{mis("Opening with “Welcome to our shop”", "open with them or the product, not your name")}
{mis("“Order now” before they care", "earn the ask with Interest and Desire first")}
{mis("Hype instead of desire: “best in the world!”", "real details, a real feeling, real proof")}
{mis("Four actions: call, DM, website, visit", "one step only, the easiest one")}
</div>
{ar("ما تطلب البيعة قبل الزول ما يتمنّاها.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:36px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your AIDA checklist", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:44px 44px;display:flex;flex-direction:column;gap:30px">
{ck("First line stops the scroll")}
{ck("Says what it is and who it's for")}
{ck("Makes them picture the result")}
{ck("Has real proof: a review, a photo, a number")}
{ck("Ends with ONE easy next step")}
{ck("Read it as a customer: would I tap?")}
</div>
{ar("اعمل سكرينشوت وجرّبها في بوستك الجاي.", 40, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA (+ workshop line until 16 Jan 2027)
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:16px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your next caption</span>
<span>2. <b>Send</b> it to a friend who writes captions</span>
<span>3. <b>Follow</b> for Lesson 33 tomorrow</span>
</div>
<div style="border:3px solid {GOLD};border-radius:24px;padding:20px 34px;display:flex;flex-direction:column;gap:4px">
<span style="font-size:29px;font-weight:700;line-height:1.35">Want the full picture? Join my live workshop, <b style="color:{MAROON};white-space:nowrap">Sat 16 Jan</b>.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:29px;font-weight:600;text-align:right;color:{MAROON}">ورشتي «مدخل إلى عالم التسويق»، السبت ١٦ يناير</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 33 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="32", topic="The AIDA Formula", tag="COPYWRITING", hook="4 steps from scroll to sale.",
             ar_topic="معادلة AIDA", ar_hook="٤ خطوات من السكرول للبيعة.")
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
