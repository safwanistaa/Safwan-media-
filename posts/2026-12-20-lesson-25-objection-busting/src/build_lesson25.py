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
LESSON = "LESSON 25"; TOPIC = "OBJECTION BUSTING"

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
def but(en, a):
    return f'''<div style="display:flex;flex-direction:column;gap:6px;background:#fff;border:2px solid {RULE};border-radius:26px 26px 26px 6px;padding:20px 24px"><span style="font-size:32px;font-weight:700;line-height:1.25">{en}</span>{ar(a, 26, 600, MUTED)}</div>'''
s2 = f'''
{h("An objection = <i style='color:" + MAROON + "'>the “but…” that stops the sale.</i>", 64)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">They like the product. Then a small worry pops up in their head. Most people <b style="color:{INK}">never ask it</b>. They just scroll away.</div>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px">
{but("“But it's expensive…”", "بس غالي شوية…")}
{but("“But will my size fit?”", "المقاس حيجي صاح؟")}
{but("“But when will it arrive?”", "بيصل متين؟")}
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:26px 32px;display:flex;flex-direction:column;gap:8px"><span style="font-size:31px;font-weight:600;line-height:1.38"><b>Objection busting</b> = answering those “buts” in your post, page or chat <b>before</b> anyone has to ask.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:28px;font-weight:600;line-height:1.5;text-align:right;color:#EFE4D2">رد على السؤال قبل الزبون يسألو</span></div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
def jacket(fill):
    return f'<svg width="120" height="120" viewBox="0 0 120 120" fill="none"><path d="M40 18l20 12 20-12 26 16-10 26-12-6v52H36V54l-12 6-10-26z" fill="{fill}"/><path d="M60 30v74" stroke="{CREAM}" stroke-width="4"/></svg>'
def pcard(lines, hi):
    bd = MAROON if hi else RULE
    li = "".join(f'<span style="display:flex;gap:6px;align-items:center;font-size:17px;font-weight:700;color:{INK};white-space:nowrap"><svg style="flex:none" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>{l}</span>' for l in lines)
    return f'''<div style="background:#fff;border:2px solid {bd};border-radius:16px;padding:12px 14px;display:flex;gap:12px;align-items:center;{'' if hi else 'opacity:0.6;'}">
<div style="width:100px;height:100px;flex:none;border-radius:12px;background:#EFE6D6;display:flex;align-items:center;justify-content:center">{jacket(MAROON if hi else "#A89B88")}</div>
<div style="display:flex;flex-direction:column;gap:6px"><span style="font-size:19px;font-weight:800">Winter jacket</span>{li if li else f'<span style="font-size:18px;font-weight:600;color:{MUTED}">DM for price</span>'}</div></div>'''
phone = f'''<div style="width:370px;flex:none;background:{PAPER};border:3px solid {INK};border-radius:44px;padding:24px 16px 24px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:14px">
<span style="font-weight:800;font-size:17px;letter-spacing:0.14em;color:{MUTED};padding-left:6px">SHOP A</span>
{pcard([], False)}
<span style="font-weight:800;font-size:17px;letter-spacing:0.14em;color:{MAROON};padding-left:6px">SHOP B</span>
{pcard(["AED 220", "Size guide", "Free exchange", "Delivery tomorrow"], True)}
</div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 26, 600, MUTED)}</div>'
def stat(n, t):
    return f'<div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="{SERIF}font-weight:800;font-size:42px;line-height:1.05;color:#D9B26A;white-space:nowrap">{n}</span><span style="font-size:21px;font-weight:600;line-height:1.25;color:#EFE4D2">{t}</span></div>'
s3 = f'''
{h("You closed the app <i style='color:" + MAROON + "'>because of one question.</i>", 64)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("SHOP A", "You loved the jacket. No price, no sizes. “I'll ask later…” You never did.", "عجبتك… بس ما في سعر ولا مقاس، فمشيت")}
{step("SHOP B", "Same jacket. Price, size guide and delivery date right there. You ordered in 2 minutes.", "كل حاجة مكتوبة… طلبت في دقيقتين")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;display:flex;flex-direction:column;gap:16px">
<span style="font-size:27px;font-weight:600;line-height:1.38"><b>The business side (example):</b> an abaya store adds one last slide to every post: price, size guide, delivery and exchange. Same abayas, same followers:</span>
<div style="display:flex;gap:30px">{stat("8 to 15", "orders a week")}{stat("−60%", "“how much?” DMs")}{stat("AED 0", "extra spent")}</div>
</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 step 1 find your top 3
def bar(q, a, n, w):
    return f'''<div style="display:flex;flex-direction:column;gap:8px">
<div style="display:flex;justify-content:space-between;align-items:baseline;gap:20px"><span style="font-size:31px;font-weight:700">{q}</span><span style="{SERIF}font-weight:800;font-size:40px;color:{MAROON}">{n}</span></div>
<div style="height:20px;background:{RULE};border-radius:10px;overflow:hidden"><div style="width:{w}%;height:100%;background:{MAROON if w > 40 else GOLD};border-radius:10px"></div></div>
{ar(a, 25, 600, MUTED)}</div>'''
s4 = f'''
{h("Find your top 3 “buts”", 74)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">Open your last 30 DMs, WhatsApp chats and comments. Write down every question. Count them. Also note the <b style="color:{INK}">last message before a chat went silent</b>.</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:30px 34px;display:flex;flex-direction:column;gap:22px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">EXAMPLE · PERFUME SHOP, 30 CHATS</span>
{bar("“How much?”", "بكم؟", 14, 100)}
{bar("“Does it last all day?”", "الريحة بتقعد طول اليوم؟", 9, 64)}
{bar("“Delivery to Sharjah?”", "بتوصلو الشارقة؟", 5, 36)}
</div>
{ar("الأسئلة البتتكرر دي… هي الحاجات الواقفة بينك وبين البيعة.", 31, 700, MAROON)}
'''
page(4, "STEP 1 · LISTEN", s4)

# 5 step 2 answer formula
def fstep(n, t, sub, ex, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:22px 28px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:34px;font-weight:800">{t} <span style="font-size:26px;font-weight:600;color:{MUTED}">· {sub}</span></span><span style="font-size:28px;font-weight:500;line-height:1.35;font-style:italic">{ex}</span>{ar(a, 25, 600, MAROON)}</div></div>'''
s5 = f'''
{h("Answer every “but” in <i style='color:" + MAROON + "'>3 moves</i>", 62)}
<div style="display:flex;flex-direction:column;gap:16px">
{fstep(1, "Say it", "show you get it", "“Worried it won't last all day?”", "قول الخوف بصوت عالي")}
{fstep(2, "Answer it", "short and clear", "“It's an oil, not a spray, so it stays on your skin longer.”", "رد بجملة واضحة")}
{fstep(3, "Prove it", "or make it safe", "“Read this review from a nurse after a 12-hour shift. Not sure? Try a free sample first.”", "ورّي دليل أو أمّن الزبون")}
</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4">Proof = a review, a photo, a number. Safety net = sample, exchange, pay on delivery.</div>
'''
page(5, "STEP 2 · THE FORMULA", s5)

# 6 step 3 the big 3
s6 = f'''
{h("Ready answers for the big 3", 72)}
<div style="display:grid;grid-template-columns:300px 1fr;font-size:22px;font-weight:800;letter-spacing:0.16em;color:{GOLD}"><span>THEY THINK…</span><span>YOU SHOW…</span></div>
{rows_tbl([
 ("“Too expensive”<br><span style='font-size:23px;font-weight:600;color:" + MUTED + "'>price</span>", "The price clearly, what's included, and the cost per use: <b>AED 150 bottle, 3 months = under AED 2 a day</b>"),
 ("“Will it fit me?”<br><span style='font-size:23px;font-weight:600;color:" + MUTED + "'>size</span>", "A size chart in cm, <b>“model is 165 cm, wearing M”</b>, and your exchange rule"),
 ("“When will it come?”<br><span style='font-size:23px;font-weight:600;color:" + MUTED + "'>delivery</span>", "<b>“Order by 2 PM, get it tomorrow in Dubai &amp; Sharjah”</b>, the delivery fee, and pay on delivery if you offer it"),
], 300)}
{ar("السعر، المقاس، التوصيل… رد عليهم مرة واحدة، واكتبهم في كل مكان.", 30, 700, MAROON)}
'''
page(6, "STEP 3 · THE BIG 3", s6)

# 7 step 4 where to put them
def place(n, t, ex, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;padding:18px 0;border-bottom:2px solid {RULE}">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:33px;font-weight:800">{t}</span><span style="font-size:27px;color:{MUTED};line-height:1.35">{ex}</span>{ar(a, 25, 600, MAROON)}</div></div>'''
s7 = f'''
{h("Put the answers where they hesitate", 68)}
<div style="display:flex;flex-direction:column">
{place(1, "Caption", "Price + delivery in the first lines. Not “DM for price”.", "السعر في أول الكابشن")}
{place(2, "Last carousel slide", "A small FAQ: price, sizes, delivery, exchange.", "آخر سلايد: أسئلة وأجوبة")}
{place(3, "Story Highlight", "One “FAQ” highlight next to your “Reviews” one.", "هايلايت للأسئلة")}
{place(4, "WhatsApp quick replies", "Save your 3 answers so every reply takes 5 seconds.", "ردود جاهزة في الواتساب")}
</div>
'''
page(7, "STEP 4 · WHERE", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 objection mistakes", 76)}
<div style="display:flex;flex-direction:column">
{mis("Hiding the price", "people who must ask often don't. Show it, then show why it's worth it")}
{mis("Arguing: “it's NOT expensive!”", "agree it's a fair worry, then answer it calmly")}
{mis("Answering every “but” with a discount", "use proof and safety nets first; save discounts for real offers")}
{mis("Promises you can't keep", "only say “tomorrow” or “free exchange” if it's always true")}
</div>
{ar("ما تتغالط مع الزبون… فهّمو وطمّنو.", 32, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your objection checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("Read your last 30 chats and comments")}
{ck("Count the questions, pick the top 3")}
{ck("Write each answer: say it, answer it, prove it")}
{ck("Price + delivery in the caption")}
{ck("FAQ slide, FAQ highlight, quick replies")}
{ck("Proof or a safety net, not a discount")}
{ck("Check again every month")}
</div>
{ar("اعمل سكرينشوت… وجهّز ردودك التلاتة الليلة.", 32, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it before your next post</span>
<span>2. <b>Send</b> it to a friend with a small shop</span>
<span>3. <b>Follow</b> for Lesson 26 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 26 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="25", topic="Objection Busting", tag="COPYWRITING", hook="They want it. Then comes the “but…”. Answer it first.",
             ar_topic="الرد على الاعتراضات", ar_hook="عاجبو، بس عندو «لكن». رد عليها.")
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
