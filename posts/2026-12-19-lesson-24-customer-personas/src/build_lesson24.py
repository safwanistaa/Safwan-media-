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
LESSON = "LESSON 24"; TOPIC = "CUSTOMER PERSONAS"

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
def pbox(lbl, val, a):
    return f'''<div style="display:flex;flex-direction:column;gap:4px;background:#fff;border:2px solid {RULE};border-radius:16px;padding:14px 18px"><span style="font-weight:800;font-size:19px;letter-spacing:0.14em;color:{GOLD}">{lbl}</span><span style="font-size:24px;font-weight:600;line-height:1.3">{val}</span><span lang="ar" dir="rtl" style="{AR}font-size:21px;font-weight:600;line-height:1.4;color:{MUTED};text-align:right">{a}</span></div>'''
s2 = f'''
{h("A persona = <i style='color:" + MAROON + "'>one typical customer, written down.</i>", 64)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">Not a made-up dream buyer. A short profile of the kind of person who <b style="color:{INK}">really</b> buys from you, so every post, ad and message talks to them.</div>
<div style="display:flex;gap:20px;align-items:stretch">
<div style="flex:0.8;display:flex;flex-direction:column;justify-content:center;gap:10px;background:{PAPER};border:2px dashed {RULE};border-radius:22px;padding:24px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{MUTED}">WITHOUT</span>
<span style="{SERIF}font-weight:800;font-size:44px;line-height:1.1;color:{MUTED}">“My customer is everyone.”</span>
<span style="font-size:24px;color:{MUTED};line-height:1.35">So your posts speak to no one in particular.</span>
{ar("بتكلم كل الناس… يعني ما بتكلم زول", 24, 600, MUTED)}
</div>
<div style="flex:1.2;display:flex;flex-direction:column;gap:10px;background:{MAROON};border-radius:22px;padding:22px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:#D9B26A">WITH: MEET “MARIAM”</span>
{pbox("WHO", "28, works in an office, buys gifts for family", "شغالة في مكتب وبتشتري هدايا")}
{pbox("WANTS", "A gift that looks expensive, ready fast", "هدية شكلها فخم وجاهزة بسرعة")}
{pbox("WORRIES", "“What if they don't like the smell?”", "خايفة الريحة ما تعجبهم")}
</div>
</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
def adcard(title, line, cta, hi):
    bd = MAROON if hi else RULE
    return f'''<div style="background:#fff;border:2px solid {bd};border-radius:16px;padding:12px 14px;display:flex;flex-direction:column;gap:8px;{'' if hi else 'opacity:0.6;'}">
<div style="display:flex;align-items:center;gap:8px"><span style="width:30px;height:30px;border-radius:50%;background:{GOLD if hi else RULE}"></span><span style="font-size:17px;font-weight:800">{title}</span><span style="font-size:14px;color:{MUTED}">· Sponsored</span></div>
<span style="font-size:20px;font-weight:700;line-height:1.3">{line}</span>
<span style="background:{MAROON if hi else RULE};color:{CREAM if hi else INK};text-align:center;border-radius:10px;padding:8px;font-size:17px;font-weight:800">{cta}</span></div>'''
phone = f'''<div style="width:370px;flex:none;background:{PAPER};border:3px solid {INK};border-radius:44px;padding:24px 16px 24px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:14px">
{adcard("fitness.club", "Best gym in town. All equipment. Join now!", "Learn more", False)}
{adcard("fitness.club", "Busy mum? 30-minute classes at 9 AM, while the kids are at school. Kids' corner on weekends.", "Book a free class", True)}
</div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 26, 600, MUTED)}</div>'
def stat(n, t):
    return f'<div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="{SERIF}font-weight:800;font-size:42px;line-height:1.05;color:#D9B26A;white-space:nowrap">{n}</span><span style="font-size:21px;font-weight:600;line-height:1.25;color:#EFE4D2">{t}</span></div>'
s3 = f'''
{h("That ad felt like it <i style='color:" + MAROON + "'>knew you.</i>", 68)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("YOU", "You scroll past “Best gym in town” every day. Then one ad names your exact life: busy mornings, kids at school. You stop.", "إعلان وصف حياتك بالظبط… وقفت عندو")}
{step("THE GYM", "Same gym, same price. It just picked one person, a busy mum, and wrote to her.", "نفس الجيم… بس اختار زول واحد وكلمو")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;display:flex;flex-direction:column;gap:16px">
<span style="font-size:27px;font-weight:600;line-height:1.38"><b>The business side (example):</b> an abaya store posts “Abayas for every woman”. Then it writes for one persona, a teacher who needs simple, no-iron abayas for work:</span>
<div style="display:flex;gap:30px">{stat("4", "DMs on the old post")}{stat("23", "DMs on the persona post")}{stat("9", "orders that week")}{stat("AED 0", "extra spent")}</div>
</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 step 1 find them
def src(n, what, ex, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:16px 26px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:30px;font-weight:800;line-height:1.25">{what}</span><span style="font-size:25px;color:{MUTED};line-height:1.32">{ex}</span>{ar(a, 25, 600, MAROON)}</div></div>'''
s4 = f'''
{h("Start from <i style='color:" + MAROON + "'>real buyers</i>, not guesses", 58)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">Look at your last 20 customers. Most of the answers are already on your phone.</div>
<div style="display:flex;flex-direction:column;gap:12px">
{src(1, "Read your chats and DMs", "What do people ask before buying? Café: “Do you have parking?” = they come by car.", "اقرأ الشات: الناس بيسألوا عن شنو؟")}
{src(2, "Read your reviews", "The words customers use are the words your posts should use.", "كلام الزبون في الريفيو… استعملو في بوستك")}
{src(3, "Ask 3 buyers 3 questions", "Why did you buy? What almost stopped you? Where did you find us?", "ليه اشتريت؟ شنو الكان حيخليك ما تشتري؟ لقيتنا وين؟")}
{src(4, "Check your Instagram insights", "Top age range, top city, the hours your followers are online.", "شوف الأعمار والمدن والوقت البيكونوا فيهو أونلاين")}
</div>
'''
page(4, "STEP 1 · FIND THEM", s4)

# 5 step 2 fill the card
def cell(lbl, en, a, span=False):
    return f'''<div style="{'grid-column:1 / span 2;' if span else ''}display:flex;flex-direction:column;gap:4px;background:#fff;border:2px solid {RULE};border-radius:18px;padding:16px 20px"><span style="font-weight:800;font-size:20px;letter-spacing:0.14em;color:{GOLD}">{lbl}</span><span style="font-size:25px;font-weight:600;line-height:1.32">{en}</span><span lang="ar" dir="rtl" style="{AR}font-size:22px;font-weight:600;line-height:1.4;color:{MAROON};text-align:right">{a}</span></div>'''
s5 = f'''
{h("Fill <i style='color:" + MAROON + "'>5 boxes</i> on one page", 72)}
<div style="display:flex;align-items:center;gap:18px"><span style="width:70px;height:70px;border-radius:50%;background:{GOLD};flex:none"></span><div style="display:flex;flex-direction:column"><span style="{SERIF}font-weight:800;font-size:40px">“Omar”, café regular</span><span style="font-size:23px;color:{MUTED}">Example persona for a small café</span></div></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">
{cell("1 · WHO", "27, office job two streets away, drives in", "عمر ٢٧ سنة، شغال قريب وجاي بعربيتو")}
{cell("2 · WANTS", "Good coffee in under 5 minutes before 8 AM", "قهوة سمحة في أقل من ٥ دقايق")}
{cell("3 · WORRIES", "Queues, no parking, being late to work", "الصف الطويل والباركنق والتأخير")}
{cell("4 · WHERE &amp; WHEN", "Instagram stories, 7–8 AM and lunch break", "إنستقرام ستوري، الصباح والغدا")}
{cell("5 · HIS WORDS", "“I just need my karak and go.” Use his words in your posts.", "داير الكرك بتاعي وأمشي: استعمل كلامو", True)}
</div>
'''
page(5, "STEP 2 · THE PERSONA CARD", s5)

# 6 step 3 use it
s6 = f'''
{h("Now let Omar <i style='color:" + MAROON + "'>decide everything</i>", 68)}
<div style="display:grid;grid-template-columns:250px 1fr 1fr;font-size:22px;font-weight:800;letter-spacing:0.14em;color:{GOLD};gap:16px"><span>PART</span><span style="color:{MUTED}">BEFORE</span><span>AFTER</span></div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
''' + "".join(f'<div style="display:grid;grid-template-columns:250px 1fr 1fr;gap:16px;border-top:2px solid {RULE};padding:18px 0"><span style="font-size:28px;font-weight:800;color:{MAROON}">{a_}</span><span style="font-size:25px;color:{MUTED};line-height:1.35">{b_}</span><span style="font-size:25px;font-weight:600;line-height:1.35">{c_}</span></div>' for a_, b_, c_ in [
 ("Post", "Pretty latte art photo", "“Order on WhatsApp, pick up in 2 minutes”"),
 ("Words", "“Artisan specialty blends”", "“Your karak, ready before you park”"),
 ("Time", "Whenever you remember", "Stories at 7 AM, before the rush"),
 ("Offer", "10% off everything", "Free 2nd karak before 8 AM on Sundays"),
]) + f'''
</div>
{ar("قبل ما تنزل أي بوست، اسأل: عمر حيهتم بيهو؟", 32, 700, MAROON)}
'''
page(6, "STEP 3 · USE IT", s6)

# 7 more than one persona
def pers(name, who, msg, a, c):
    return f'''<div style="display:flex;gap:22px;align-items:flex-start;background:#fff;border-left:8px solid {c};border-radius:0 20px 20px 0;padding:20px 26px">
<span style="width:58px;height:58px;border-radius:50%;background:{c};flex:none"></span>
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:30px;font-weight:800;line-height:1.2">{name} <span style="font-size:24px;font-weight:600;color:{MUTED}">· {who}</span></span><span style="font-size:26px;font-weight:600;line-height:1.35"><b style="color:{c}">Say:</b> {msg}</span>{ar(a, 24, 600, MUTED)}</div></div>'''
s7 = f'''
{h("One shop, <i style='color:" + MAROON + "'>2–3 personas</i> max", 70)}
<div style="font-size:28px;color:{MUTED};line-height:1.4">Example: a perfume shop. Same bottles, three different people, three different messages.</div>
<div style="display:flex;flex-direction:column;gap:16px">
{pers("The gift buyer", "needs a present by Friday", "“Gift-wrapped and delivered tomorrow. Free sample so they can try first.”", "الداير هدية: مغلفة وتوصل بكرة", MAROON)}
{pers("The oud lover", "knows perfume well", "“New oud batch just in. Here's how it lasts after 8 hours.”", "البحب العود: في دفعة جديدة وريحتها ثابتة", GOLD)}
{pers("The first-timer", "doesn't know what to choose", "“Not sure? Take our 3-question quiz, we'll pick for you.”", "الما عارف يختار: نختار ليك نحن", "#3F6B5A")}
</div>
{ar("ابدأ بشخصية وحدة… أهم زبون عندك.", 32, 700, MAROON)}
'''
page(7, "MORE THAN ONE?", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 persona mistakes", 76)}
<div style="display:flex;flex-direction:column">
{mis("Inventing your dream customer", "build it from real chats, reviews and buyers, not wishes")}
{mis("Only age and gender", "“Woman, 25–35” says nothing. Add what she wants and what worries her")}
{mis("Ten personas", "start with one. Two or three is plenty for a small shop")}
{mis("Write it once, forget it", "re-read your chats every 3 months and update the card")}
</div>
{ar("ما في زبون اسمو كل الناس… اختار زول واحد.", 32, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your persona checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("Look at your last 20 buyers")}
{ck("Read chats, DMs and reviews")}
{ck("Ask 3 buyers the 3 questions")}
{ck("Fill the 5 boxes, give them a name")}
{ck("Write every post to that one person")}
{ck("Start with 1 persona, max 3")}
{ck("Update the card every 3 months")}
</div>
{ar("اعمل سكرينشوت… واكتب شخصية زبونك الليلة.", 32, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it before your next post</span>
<span>2. <b>Send</b> it to a friend with a small shop</span>
<span>3. <b>Follow</b> for Lesson 25 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 25 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="24", topic="Customer Personas", tag="STRATEGY", hook="Stop selling to everyone. Talk to one person.",
             ar_topic="شخصية الزبون", ar_hook="بتبيع لكل الناس؟ كلّم زول واحد بس.")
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
