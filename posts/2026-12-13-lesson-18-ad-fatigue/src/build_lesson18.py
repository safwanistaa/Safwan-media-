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
LESSON = "LESSON 18"; TOPIC = "AD FATIGUE"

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

# 2 what it is — the same ad, seen again and again
def tile(f, en, a, hot=False):
    bg = MAROON if hot else "#fff"; fg = CREAM if hot else INK; bd = MAROON if hot else RULE
    lab = "#D9B26A" if hot else GOLD
    return f'''<div style="flex:1;background:{bg};color:{fg};border:2px solid {bd};border-radius:20px;padding:20px 18px;display:flex;flex-direction:column;gap:8px;align-items:center;text-align:center">
<span style="font-weight:800;font-size:19px;letter-spacing:0.14em;color:{lab}">SEEN</span>
<span style="{SERIF}font-weight:800;font-size:60px;line-height:1">{f}×</span>
<span style="font-size:25px;font-weight:700;line-height:1.25">{en}</span>
<span lang="ar" dir="rtl" style="{AR}font-size:22px;font-weight:600;line-height:1.4;opacity:0.85">{a}</span></div>'''
s2 = f'''
{h("Ad fatigue = people are <i style='color:" + MAROON + "'>bored of your ad.</i>", 64)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">The same people see the same ad again and again. At first they look. Later their thumb skips it without reading.</div>
<div style="display:flex;gap:14px;align-items:stretch">
{tile(1, "“Ooh, what's this?”", "شنو دا؟")}
{tile(3, "“Seen it.”", "شفتو قبل كدة")}
{tile(6, "Scrolls past", "طوالي فات")}
{tile(9, "“Hide this ad.”", "زهجنا منو", True)}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:22px 28px;display:flex;flex-direction:column;gap:8px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.16em;color:{GOLD}">THE NUMBER TO WATCH: FREQUENCY</span>
<span style="font-size:30px;font-weight:700;line-height:1.35">Frequency = impressions ÷ reach = <span style="color:{MAROON}">how many times each person saw your ad, on average.</span></span>
<span style="font-size:27px;color:{MUTED};line-height:1.35">Example: 10,000 views ÷ 2,500 people = 4. Each person saw it about 4 times.</span>
</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE — the ad your thumb skips
phone = f'''<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:22px 18px 24px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};position:relative">
<div style="display:flex;align-items:center;gap:12px;padding:4px 6px 14px"><span style="width:46px;height:46px;border-radius:50%;background:{GOLD}"></span><div style="display:flex;flex-direction:column"><span style="font-size:22px;font-weight:800">burger.spot</span><span style="font-size:18px;color:{MUTED}">Sponsored</span></div><span style="margin-left:auto;font-size:28px;font-weight:800;color:{MUTED}">···</span></div>
<div style="height:230px;border-radius:18px;background:#EFE6D6;display:flex;align-items:center;justify-content:center;opacity:0.55"><svg width="190" height="140" viewBox="0 0 190 140" fill="none"><path d="M20 62c0-30 34-48 75-48s75 18 75 48z" fill="{GOLD}"/><rect x="14" y="70" width="162" height="14" rx="7" fill="#5C8A3A"/><rect x="18" y="86" width="154" height="20" rx="8" fill="{MAROON}"/><path d="M20 110h150c0 12-8 20-20 20H40c-12 0-20-8-20-20z" fill="{GOLD}"/></svg></div>
<div style="padding:14px 6px 0;font-size:23px;font-weight:700;line-height:1.3;opacity:0.55">Double smash burger. Order now!</div>
<div style="margin-top:16px;display:flex;justify-content:center"><span style="background:{MAROON};color:{CREAM};border-radius:999px;padding:10px 22px;font-size:20px;font-weight:800;letter-spacing:0.06em">8TH TIME THIS WEEK</span></div>

</div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f'''
{h("That ad you <i style='color:" + MAROON + "'>stopped seeing.</i>", 64)}
<div style="display:flex;gap:44px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("DAY 1", "You stopped scrolling. That burger looked good.", "أول يوم وقفت وعاينت")}
{step("DAY 8", "Same photo, same words. Your thumb skipped it before your brain read it.", "اليوم التامن صباعك فات براهو")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:28px;font-weight:600;line-height:1.4"><b>The business side (example):</b> a perfume shop runs one ad, AED 50 a day, same audience. Week 1: each sale costs AED 40. Week 4: each sale costs AED 110. Same perfume, same budget. The ad got tired, not the product.</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 spot it — weekly numbers table
def trow(cells, head=False):
    st = f"font-size:21px;font-weight:800;letter-spacing:0.14em;color:{GOLD}" if head else "font-size:30px;font-weight:600"
    out = ""
    for k, c in enumerate(cells):
        al = "left" if k == 0 else "center"
        w = "800" if (k == 0 and not head) else ""
        col = f"color:{MAROON};" if (k == 4 and not head) else ""
        out += f'<div style="padding:16px 10px;text-align:{al};{st};{"font-weight:" + w + ";" if w else ""}{col}">{c}</div>'
    bt = "none" if head else f"2px solid {RULE}"
    return f'<div style="display:grid;grid-template-columns:260px 1fr 1fr 1fr 1fr;border-top:{bt}">{out}</div>'
s4 = f'''
{h("Spot it: check <i style='color:" + MAROON + "'>3 numbers</i> every week.", 64)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">The perfume shop's ad, week by week (example numbers):</div>
<div style="background:#fff;border:2px solid {RULE};border-radius:22px;padding:12px 24px 8px">
{trow(["", "WEEK 1", "WEEK 2", "WEEK 3", "WEEK 4"], True)}
{trow(["Frequency", "1.8", "3.1", "4.6", "6.2 ↑"])}
{trow(["CTR", "2.0%", "1.6%", "1.0%", "0.6% ↓"])}
{trow(["Cost per sale", "AED 40", "55", "80", "110 ↑"])}
</div>
<div style="display:flex;flex-direction:column;gap:12px">
<span style="font-size:30px;font-weight:700;line-height:1.35"><span style="color:{MAROON}">Tired ad =</span> frequency goes up while CTR goes down and cost per sale climbs. All three together.</span>
<span style="font-size:27px;color:{MUTED};line-height:1.35">There's no magic frequency number. Compare with your own week 1. (CTR and cost per sale: Lesson 05.)</span>
{ar("لو الفريكونسي طالع والـCTR نازل، الإعلان تعب.", 30, 700, MAROON)}
</div>
'''
page(4, "STEP 1 · SPOT IT", s4)

# 5 is it really fatigue
s5 = f'''
{h("Is it really fatigue? <i style='color:" + MAROON + "'>Check first.</i>", 66)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">Not every bad week is a tired ad. Read the signs before you change anything:</div>
<div style="display:grid;grid-template-columns:400px 1fr;font-size:22px;font-weight:800;letter-spacing:0.16em;color:{GOLD}"><span>WHAT YOU SEE</span><span>WHAT IT USUALLY MEANS</span></div>
{rows_tbl([("Frequency up, CTR down", "<b>Fatigue.</b> Refresh the ad (next slide)"), ("Frequency flat, CTR down", "The ad or offer isn't working for these people. Test a new one (Lesson 14)"), ("Good CTR, but no sales", "The problem is after the click: the page, the price or slow WhatsApp replies (Lesson 04)"), ("Everything dropped on the same day", "Outside reason: holiday, end of month, a broken link. Check before you panic")], 400)}
{ar("قبل ما تغير أي حاجة، أعرف المشكلة وين.", 32, 700, MAROON)}
'''
page(5, "STEP 2 · CHECK", s5)

# 6 refresh — cheapest first
def fix(n, name, ex, biz, a):
    return f'''<div style="display:flex;gap:22px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:18px 26px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="display:flex;justify-content:space-between;align-items:baseline;gap:16px"><span style="font-size:31px;font-weight:800">{name}</span><span lang="ar" dir="rtl" style="{AR}font-size:25px;font-weight:600;color:{MAROON}">{a}</span></span>
<span style="font-size:25px;line-height:1.3"><b style="color:{GOLD}">Everyday:</b> {ex}</span>
<span style="font-size:25px;line-height:1.3"><b style="color:{MAROON}">Your shop:</b> {biz}</span></div></div>'''
s6 = f'''
{h("Refresh the ad, <i style='color:" + MAROON + "'>not the product.</i>", 62)}
<div style="display:flex;flex-direction:column;gap:14px">
{fix(1, "New hook", "a café changes the sign outside.", "new first line or first 3 seconds (Lesson 02).", "غير البداية بس")}
{fix(2, "New picture", "same dish, shot from a new angle.", "the abaya on a person, not a hanger.", "نفس الحاجة، صورة تانية")}
{fix(3, "New format", "the same story as a video, not a photo.", "photo → short video → review carousel.", "صورة؟ جرب فيديو")}
{fix(4, "New people", "a new neighbourhood hears about the café.", "a wider audience or a new area.", "ناس جداد يشوفوهو")}
</div>
<div style="font-size:27px;color:{MUTED};line-height:1.35">Start at 1: it's the cheapest fix, and often enough.</div>
'''
page(6, "STEP 3 · REFRESH", s6)

# 7 prevent it — creative bank
def chip(t):
    return f'<span style="background:#fff;border:2px solid {RULE};border-radius:999px;padding:12px 22px;font-size:26px;font-weight:700">{t}</span>'
s7 = f'''
{h("Prevent it: keep a <i style='color:" + MAROON + "'>bank of ads.</i>", 66)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">Don't wait for one ad to die. Run 3 or 4 clearly different ads at the same time, and keep new ones ready.</div>
<div style="background:#EFE6D6;border-radius:26px;padding:28px 30px;display:flex;flex-direction:column;gap:18px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.16em;color:{GOLD}">EXAMPLE · A SALON FILMS ONE AFTERNOON → 6 ADS</span>
<div style="display:flex;flex-wrap:wrap;gap:12px">{chip("Before / after")}{chip("Client review")}{chip("Price menu")}{chip("Behind the scenes")}{chip("Meet the stylist")}{chip("This week's offer")}</div>
<span style="font-size:27px;line-height:1.4">Run 3 now. When one gets tired, swap in a fresh one. One afternoon = about a month of ads.</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:22px 30px;display:flex;flex-direction:column;gap:6px"><span style="font-size:29px;font-weight:700;line-height:1.35">Small audience + same ad every day = tired faster. The smaller your area, the more often you need fresh ads.</span><span lang="ar" dir="rtl" style="{AR}font-size:27px;font-weight:600;text-align:right">جهز إعلانات جديدة قبل ما القديم يموت.</span></div>
'''
page(7, "STEP 4 · PREVENT IT", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes with tired ads", 72)}
<div style="display:flex;flex-direction:column">
{mis("“The product doesn't sell anymore”", "check frequency first. Often people are bored of the ad, not the product")}
{mis("Changing everything at once", "change one thing, so you know what worked (Lesson 14)")}
{mis("Turning off a winner with nothing ready", "have the next ad ready before you pause the old one")}
{mis("Judging after one bad day", "look at the week. One day is just noise")}
</div>
{ar("الإعلان زي النكتة… لو قلتها عشرة مرات ما بتضحك زول.", 34, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your weekly ad check", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("Add Frequency next to CTR and cost per sale")}
{ck("Compare this week with week 1")}
{ck("Frequency up + CTR down? It's tired")}
{ck("Rule out the page, prices and holidays")}
{ck("Refresh the hook first, then the picture")}
{ck("Keep 3–4 different ads running")}
{ck("Have 2 fresh ads ready")}
</div>
{ar("كل أسبوع عاين الأرقام التلاتة دي.", 40, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your next weekly ad check</span>
<span>2. <b>Send</b> it to a friend who runs ads</span>
<span>3. <b>Follow</b> for Lesson 19 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 19 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")



# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="18", topic="Ad Fatigue", tag="PAID ADS", hook="Your ad didn't break. People got bored of it.",
             ar_topic="الإعلان التعبان", ar_hook="الإعلان ما خرب… الناس زهجت منو.")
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
