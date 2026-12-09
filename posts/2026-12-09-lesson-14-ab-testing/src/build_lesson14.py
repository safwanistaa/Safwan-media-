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
LESSON = "LESSON 14"; TOPIC = "A/B TESTING"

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

# 2 what is it — split diagram
def vcard(letter, title, sub, a, win=False):
    bg = MAROON if win else PAPER; fg = CREAM if win else INK; bd = MAROON if win else RULE
    tag = f'<span style="align-self:flex-start;background:{CREAM};color:{MAROON};font-weight:800;font-size:20px;letter-spacing:0.14em;padding:6px 12px;border-radius:6px">WINNER</span>' if win else ''
    return f'''<div style="flex:1;background:{bg};color:{fg};border:2px solid {bd};border-radius:22px;padding:26px 28px;display:flex;flex-direction:column;gap:8px">
<span style="{SERIF}font-weight:800;font-size:60px;line-height:1">{letter}</span>
<span style="font-size:31px;font-weight:700;line-height:1.25">{title}</span>
<span style="font-size:26px;opacity:0.8;line-height:1.3">{sub}</span>
<span lang="ar" dir="rtl" style="{AR}font-size:27px;font-weight:600;text-align:right;opacity:0.9">{a}</span>{tag}</div>'''
s2 = f'''
{h("A/B test = two versions, <i style='color:" + MAROON + "'>one difference</i>, let customers pick.", 64)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:20px 28px;display:flex;justify-content:space-between;align-items:center"><span style="font-size:32px;font-weight:700">Same people, budget &amp; days</span><span lang="ar" dir="rtl" style="{AR}font-size:28px;font-weight:600;color:{MUTED}">نفس الناس ونفس القروش</span></div>
<div style="display:flex;gap:24px">
{vcard("A", "Photo of the dish", "Everything else the same", "صورة الأكلة", False)}
{vcard("B", "Video of the dish", "Everything else the same", "فيديو الأكلة", True)}
</div>
<div style="font-size:30px;color:{MUTED};line-height:1.4">You change <b style="color:{INK}">one thing</b>, check <b style="color:{INK}">one number</b>, and keep the winner. No more guessing what your customers like.</div>
{ar("ما تسأل نفسك شنو الأحسن. خلي الزباين يقولوا ليك.", 34, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
def mini(who, line, btn, art):
    return f'''<div style="flex:1;background:#fff;border:3px solid {INK};border-radius:34px;padding:18px 16px 20px;box-sizing:border-box;box-shadow:10px 10px 0 {RULE};display:flex;flex-direction:column;gap:12px">
<span style="font-weight:800;font-size:20px;letter-spacing:0.14em;color:{GOLD}">{who}</span>
<div style="display:flex;align-items:center;gap:10px"><span style="width:38px;height:38px;border-radius:50%;background:{GOLD}"></span><div style="display:flex;flex-direction:column"><span style="font-size:20px;font-weight:800">burger.spot</span><span style="font-size:16px;color:{MUTED}">Sponsored</span></div></div>
<div style="height:150px;border-radius:16px;background:#EFE6D6;display:flex;align-items:center;justify-content:center">{art}</div>
<div style="font-size:22px;font-weight:700;line-height:1.3">{line}</div>
<div style="background:{MAROON};color:{CREAM};text-align:center;border-radius:10px;padding:10px;font-size:19px;font-weight:800">{btn}</div></div>'''
burger = f'<svg width="150" height="110" viewBox="0 0 150 110" fill="none"><path d="M20 50c0-24 24-40 55-40s55 16 55 40z" fill="{GOLD}"/><rect x="14" y="56" width="122" height="12" rx="6" fill="#4F7A3A"/><rect x="16" y="70" width="118" height="14" rx="7" fill="{MAROON}"/><path d="M20 88h110v6c0 8-6 12-14 12H34c-8 0-14-4-14-12z" fill="{GOLD}"/></svg>'
play = f'<svg width="150" height="110" viewBox="0 0 150 110" fill="none">{burger[burger.index(">")+1:burger.rindex("<")]}<circle cx="75" cy="55" r="26" fill="{INK}" opacity="0.8"/><path d="M68 42l20 13-20 13z" fill="{CREAM}"/></svg>'
s3x = f'''
{h("You've been in an A/B test. <i style='color:" + MAROON + "'>You just didn't know.</i>", 62)}
<div style="display:flex;gap:28px;align-items:stretch">
{mini("WHAT YOU SAW", "Combo meal, AED 25 today", "Order now", burger)}
{mini("WHAT YOUR FRIEND SAW", "Watch the cheese melt. AED 25", "Order now", play)}
</div>
<div style="font-size:30px;font-weight:600;line-height:1.35">Same restaurant, same deal, same day, but you and your friend saw different ads. The restaurant was testing which one gets more orders.</div>
{ar("إنت وصاحبك شفتوا نفس العرض بي إعلانين مختلفين. ده اختبار.", 30, 600, MUTED)}
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example):</b> a café splits AED 200 into two ads. A, a latte photo, brings 12 orders. B, a 6-second pouring video, brings 27. Next week, all AED 200 go to B.</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3x)

# 4 what to test
def test(n, title, ex, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:22px 28px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:34px;font-weight:800">{title}</span><span style="font-size:26px;color:{MUTED};line-height:1.35">{ex}</span>{ar(a, 26, 600, MAROON)}</div></div>'''
s4 = f'''
{h("What to test first: big things before small things", 62)}
<div style="display:flex;flex-direction:column;gap:14px">
{test(1, "The hook (first image or 1st second)", "Perfume shop: bottle on a table vs spray on a wrist", "أول صورة أو أول ثانية")}
{test(2, "The offer", "Salon: 20% off vs a free hair mask with every cut", "العرض نفسو")}
{test(3, "The first line of text", "Abaya store: a question vs a price up front", "أول سطر في الكلام")}
{test(4, "The button or next step", "“Order on WhatsApp” vs “Shop the website”", "الزر أو الخطوة الجاية")}
</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4">Button colours and tiny word swaps come last. They rarely change much.</div>
'''
page(4, "STEP 1 · PICK ONE THING", s4)

# 5 fair setup
rules = [("Change ONE thing only", "Two changes = you won't know which one worked", "حاجة واحدة بس"),
         ("Same budget, same days", "AED 100 each, running at the same time", "نفس القروش ونفس الأيام"),
         ("Same audience", "Don't show A to Dubai and B to Sharjah", "نفس الناس"),
         ("Pick your number before you start", "Hook test: clicks (CTR). Offer test: cost per sale (CPA)", "حدد الرقم من الأول")]
rl = ""
for k, (t, s, a) in enumerate(rules):
    rl += f'<div style="display:flex;gap:24px;align-items:flex-start;padding:20px 0;border-top:2px solid {RULE}">{num(k+1)}<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:34px;font-weight:800">{t}</span><span style="font-size:27px;color:{MUTED};line-height:1.35">{s}</span>{ar(a, 26, 600, MAROON)}</div></div>'
s5 = f'''
{h("Make it a <i style='color:" + MAROON + "'>fair</i> fight", 76)}
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{rl}</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4">CTR and CPA are from Lesson 05. Write your guess down first: “I think B wins because…”</div>
'''
page(5, "STEP 2 · SET IT UP", s5)

# 6 wait for enough data
def bar(label, a_val, b_val, scale, note, col):
    return f'''<div style="display:flex;flex-direction:column;gap:12px;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:26px 30px">
<span style="font-weight:800;font-size:24px;letter-spacing:0.16em;color:{GOLD}">{label}</span>
<div style="display:flex;align-items:center;gap:18px"><span style="{SERIF}font-weight:800;font-size:38px;width:40px">A</span><div style="flex:1;height:30px;background:{RULE};border-radius:15px;overflow:hidden"><div style="width:{a_val/scale*100:.0f}%;height:100%;background:#A89B88;border-radius:15px"></div></div><span style="font-size:32px;font-weight:800;width:150px;text-align:right">{a_val} sales</span></div>
<div style="display:flex;align-items:center;gap:18px"><span style="{SERIF}font-weight:800;font-size:38px;width:40px">B</span><div style="flex:1;height:30px;background:{RULE};border-radius:15px;overflow:hidden"><div style="width:{b_val/scale*100:.0f}%;height:100%;background:{col};border-radius:15px"></div></div><span style="font-size:32px;font-weight:800;width:150px;text-align:right">{b_val} sales</span></div>
<span style="font-size:29px;font-weight:600;line-height:1.35">{note}</span></div>'''
s6 = f'''
{h("Don't pick a winner on day one", 64)}
{bar("AFTER 1 DAY", 2, 4, 60, "Too small. Two more sales for A and it's a tie. This is luck, not a result.", "#A89B88")}
{bar("AFTER 7 DAYS", 30, 52, 60, "Now B is clearly ahead. This gap is worth acting on.", MAROON)}
<div style="font-size:28px;color:{MUTED};line-height:1.4"><b style="color:{INK}">Rule of thumb:</b> give each version a few days and dozens of results, not a handful, before you decide.</div>
{ar("ما تحكم من أول يوم. أصبر لحدي ما الأرقام تبقى واضحة.", 32, 700, MAROON)}
'''
page(6, "STEP 3 · BE PATIENT", s6)

# 7 keep the winner, test again
weeks = [("WEEK 1", "Test the hook", "Video beats photo", "AED 90"),
         ("WEEK 2", "Test the offer (video kept)", "Free delivery beats 10% off", "AED 70"),
         ("WEEK 3", "Test the first line", "Question beats price", "AED 55")]
wk = ""
for k, (w, t, r, c) in enumerate(weeks):
    wk += f'''<div style="display:flex;align-items:center;gap:24px;background:{MAROON if k == 2 else PAPER};color:{CREAM if k == 2 else INK};border:2px solid {MAROON if k == 2 else RULE};border-radius:20px;padding:22px 28px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.14em;width:110px;color:{'#D9B26A' if k == 2 else GOLD}">{w}</span>
<div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:31px;font-weight:800">{t}</span><span style="font-size:26px;opacity:0.8">{r}</span></div>
<div style="display:flex;flex-direction:column;align-items:flex-end"><span style="font-size:18px;font-weight:700;letter-spacing:0.12em;opacity:0.75">COST PER SALE</span><span style="{SERIF}font-weight:800;font-size:44px">{c}</span></div></div>'''
    if k < 2:
        wk += f'<div style="height:14px;margin-left:60px;border-left:3px dashed {GOLD}"></div>'
s7 = f'''
{h("Keep the winner. <i style='color:" + MAROON + "'>Then test again.</i>", 70)}
<div style="font-size:29px;font-weight:600;color:{MUTED}">Example: an abaya store, one test a week</div>
<div style="display:flex;flex-direction:column">{wk}</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4"><b style="color:{INK}">No ad budget?</b> Send two WhatsApp broadcast messages to two halves of your list and count the replies.</div>
{ar("كل أسبوع حاجة واحدة. الربح بيزيد شوية شوية.", 32, 700, MAROON)}
'''
page(7, "STEP 4 · REPEAT", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:35px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes that make tests lie", 66)}
<div style="display:flex;flex-direction:column">
{mis("Changing the photo, text and offer at once", "one change per test")}
{mis("Calling a winner after a few hours", "wait for days and dozens of results")}
{mis("Judging by likes instead of sales", "use the number you picked at the start")}
{mis("Forgetting what you learned", "keep a simple note: test, winner, by how much")}
</div>
{ar("الإعلان الجاب لايكات كتيرة ما بالضرورة جاب قروش.", 34, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:35px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your A/B test checklist", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:28px">
{ck("One thing changed, the rest the same")}
{ck("Start with the hook or the offer")}
{ck("Same budget, same days, same audience")}
{ck("Number picked before you start")}
{ck("Wait for days, not hours")}
{ck("Keep the winner, note it, test the next")}
</div>
{ar("اعمل سكرينشوت وجرب الأسبوع ده.", 40, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your next ad or post</span>
<span>2. <b>Send</b> it to a friend who always guesses</span>
<span>3. <b>Follow</b> for Lesson 15 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 15 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="14", topic="A/B Testing", tag="ADS + CONTENT", hook="Stop guessing which post works. Test it.",
             ar_topic="اختبار A/B", ar_hook="بطّل تخمّن. خلي الزباين يختاروا.")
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
