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
LESSON = "LESSON 21"; TOPIC = "YEAR-END RECAP"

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
{h("Year-end recap = <i style='color:" + MAROON + "'>your year in one post.</i>", 66)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">A short carousel that looks back at your year: <b style="color:{INK}">one big number, your best seller, a favourite review, a thank you and what's coming next.</b> No new photoshoot. It's made from things you already have.</div>
<div style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">WHY IT WORKS</div>
<div style="display:flex;gap:14px">
{why("Proof", "Shows you're real and busy", "“312 cakes this year” = people trust this bakery", "إنت شغال وحقيقي", MAROON)}
{why("Story", "People love a journey", "“From my kitchen to a small shop” beats “New stock”", "من وين بديت لوين وصلت", GOLD)}
{why("Reminder", "Old customers remember you", "“Oh right, I loved their karak” and they come back", "الزبون القديم يتذكرك تاني", "#3F6B5A")}
</div>
{ar("الناس بتحب القصة… ما بتحب الإعلان.", 32, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
phone = f'''<div style="width:360px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:22px 16px 24px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE}">
<div style="display:flex;gap:6px;margin-bottom:12px"><span style="flex:1;height:5px;border-radius:3px;background:{INK}"></span><span style="flex:1;height:5px;border-radius:3px;background:{INK}"></span><span style="flex:1;height:5px;border-radius:3px;background:{RULE}"></span><span style="flex:1;height:5px;border-radius:3px;background:{RULE}"></span></div>
<div style="border-radius:22px;background:{MAROON};color:{CREAM};padding:26px 22px 24px;display:flex;flex-direction:column;gap:12px">
<span style="font-weight:800;font-size:17px;letter-spacing:0.2em;color:#D9B26A">YOUR YEAR IN MUSIC</span>
<span style="{SERIF}font-weight:800;font-size:76px;line-height:0.95;color:#D9B26A">41,280</span>
<span style="font-size:22px;font-weight:700;line-height:1.25">minutes listened</span>
<span style="height:2px;background:rgba(246,241,231,0.3)"></span>
<span style="font-size:19px;font-weight:600;color:#EFE4D2">Your top song</span>
<span style="font-size:23px;font-weight:800">played 212 times</span>
<span style="font-size:19px;font-weight:600;color:#EFE4D2;margin-top:4px">You were in the top 2% of listeners</span>
</div>
<div style="margin-top:14px;background:{INK};color:#fff;text-align:center;border-radius:12px;padding:12px;font-size:21px;font-weight:800">Share to story</div>
</div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 26, 600, MUTED)}</div>'
def bar(lbl, n, w, unit):
    return f'<div style="display:flex;align-items:center;gap:14px"><span style="width:200px;font-size:25px;font-weight:700">{lbl}</span><span style="flex:1;height:22px;background:rgba(246,241,231,0.25);border-radius:11px;overflow:hidden"><span style="display:block;width:{w}%;height:100%;background:#D9B26A;border-radius:11px"></span></span><span style="width:150px;text-align:right;font-size:25px;font-weight:800">{n} {unit}</span></div>'
s3 = f'''
{h("You've shared one of these. <i style='color:" + MAROON + "'>Why?</i>", 62)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("YOU", "Your music app showed you your year in numbers. You screenshotted it and posted it within a minute.", "شفت سنتك بالأرقام… وشيرتها طوالي")}
{step("WHY", "It was about <b>you</b>, it had real numbers, and it felt like a little celebration.", "لأنو عنك إنت، وفيهو أرقام حقيقية")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;display:flex;flex-direction:column;gap:12px">
<span style="font-size:27px;font-weight:600;line-height:1.38"><b>The business side (example):</b> a café posts “2026 at our café: 18,400 karaks, our best seller, your favourite review, thank you.” Same account, same followers:</span>
{bar("Normal post", 40, 13, "saves")}{bar("Recap post", 310, 100, "saves")}
<span style="font-size:25px;font-weight:600;line-height:1.35;color:#EFE4D2">Plus 85 shares, and old customers in the DMs: “Do you still have the saffron karak?”</span>
</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 step 1 gather
def lab(n, what, where, a):
    return f'''<div style="display:flex;gap:24px;align-items:center;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:14px 28px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:30px;font-weight:800;line-height:1.25">{what}</span><span style="font-size:25px;color:{MUTED};line-height:1.35">{where}</span>{ar(a, 25, 600, MAROON)}</div></div>'''
s4 = f'''
{h("Gather 5 things in <i style='color:" + MAROON + "'>20 minutes</i>", 66)}
<div style="display:flex;flex-direction:column;gap:12px">
{lab(1, "One big number", "orders, cups or clients, from your sales book or chats", "رقم واحد كبير: كم طلب؟ كم كباية؟")}
{lab(2, "Your best seller", "the item people asked for the most", "الحاجة الأكتر طلباً")}
{lab(3, "Your favourite review", "a screenshot from Google, DMs or WhatsApp", "أحلى ريفيو جاك")}
{lab(4, "One behind-the-scenes photo", "the messy kitchen, the late night, the first stock", "صورة من ورا الكواليس")}
{lab(5, "One “first” or milestone", "first wedding order, new branch, 1,000th client", "أول مرة… أو إنجاز")}
</div>
{ar("كل الحاجات دي في تلفونك هسي. ما محتاج تصوير جديد.", 30, 700, MAROON)}
'''
page(4, "STEP 1 · GATHER", s4)

# 5 step 2 build it: 7-slide map
def sl(n, t, ex):
    return f'''<div style="background:#fff;border:2px solid {RULE};border-radius:18px;padding:16px 18px;display:flex;flex-direction:column;gap:6px">
<span style="display:flex;align-items:center;gap:10px"><span style="width:40px;height:40px;border-radius:50%;background:{MAROON};color:{CREAM};{SERIF}font-weight:800;font-size:22px;display:flex;align-items:center;justify-content:center;flex:none">{n}</span><span style="font-size:26px;font-weight:800;line-height:1.2">{t}</span></span>
<span style="font-size:22px;color:{MUTED};line-height:1.3">{ex}</span></div>'''
s5 = f'''
{h("Build it in 7 slides", 72)}
<div style="font-size:28px;line-height:1.4">One idea per slide. Example: a <b>salon</b> in Sharjah.</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">
{sl(1, "The hook", "“Our 2026 in 7 slides”")}
{sl(2, "The big number", "“2,140 clients in our chairs”")}
{sl(3, "Best seller", "“Most booked: the bridal package”")}
{sl(4, "Favourite review", "a screenshot, names hidden")}
{sl(5, "Behind the scenes", "“The week the AC broke in July”")}
{sl(6, "Thank you", "“You made this year. Thank you.”")}
<div style="grid-column:1/3">{sl(7, "What's next + a question", "“New nail corner in 2027. What should we add next?”")}</div>
</div>
{ar("سلايد واحد… فكرة واحدة.", 32, 700, MAROON)}
'''
page(5, "STEP 2 · BUILD IT", s5)

# 6 step 3 about them
rw = [("We sold 5,000 abayas!", "You wore 5,000 of our abayas to weddings, Eid and the office."),
      ("Our best year ever.", "Your favourite this year? The oud you kept coming back for."),
      ("We opened a 2nd branch.", "Because of you, we're now in Al Barsha too, closer to you.")]
rr = ""
for a_, b_ in rw:
    rr += f'''<div style="display:grid;grid-template-columns:1fr 54px 1.25fr;align-items:center;gap:10px;padding:18px 0;border-top:2px solid {RULE}">
<span style="font-size:27px;font-weight:600;color:{MUTED};line-height:1.3;text-decoration:line-through;text-decoration-color:{MAROON}">{a_}</span>{arr()}
<span style="font-size:28px;font-weight:700;line-height:1.3">{b_}</span></div>'''
s6 = f'''
{h("Make it about <i style='color:" + MAROON + "'>them</i>, not you", 70)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">A recap that only brags gets scrolled past. Put the customer in every line, the way your music app put <b style="color:{INK}">you</b> in yours.</div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
<div style="display:grid;grid-template-columns:1fr 54px 1.25fr;gap:10px;font-size:20px;font-weight:800;letter-spacing:0.16em;padding-bottom:10px"><span style="color:{MUTED}">ABOUT YOU</span><span></span><span style="color:{MAROON}">ABOUT THEM</span></div>
{rr}
</div>
<div style="background:{PAPER};border:2px dashed {GOLD};border-radius:20px;padding:20px 26px;font-size:27px;font-weight:600;line-height:1.35"><b style="color:{GOLD}">Bonus:</b> a “You chose these” slide with your top 3 items. People love seeing what everyone else picked.</div>
{ar("ما تقول: نحنا بعنا… قول: إنتو لبستو.", 32, 700, MAROON)}
'''
page(6, "STEP 3 · MAKE IT ABOUT THEM", s6)

# 7 step 4 post and reuse
def use(t, ex):
    return f'<div style="display:flex;gap:18px;align-items:flex-start">{arr()}<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:29px;font-weight:800;line-height:1.25">{t}</span><span style="font-size:25px;color:{MUTED};line-height:1.35">{ex}</span></div></div>'
s7 = f'''
{h("Post it, then use it 4 more times", 64)}
<div style="display:flex;flex-direction:column;gap:8px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.16em;color:{GOLD}">WHEN</span>
<span style="font-size:29px;line-height:1.38">The last two weeks of December, while everyone is in “looking back” mode. Or on your shop's birthday.</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:20px;padding:22px 28px;display:flex;flex-direction:column;gap:6px">
<span style="font-weight:800;font-size:20px;letter-spacing:0.16em;color:#D9B26A">END THE CAPTION WITH ONE EASY QUESTION</span>
<span style="font-size:30px;font-weight:700;line-height:1.3">“Which one did you try this year? 1, 2 or 3?”</span>
</div>
<div style="display:flex;flex-direction:column;gap:18px">
{use("Pin it to the top of your profile", "new visitors see proof first")}
{use("Share it to your story", "with a poll: “Were you one of the 2,140?”")}
{use("Send it to your WhatsApp list", "a warm “thank you” message, no selling")}
{use("Add slide 4 to your Reviews Highlight", "your favourite review, always on show")}
</div>
{ar("بوست واحد… يشتغل ليك خمسة مرات.", 32, 700, MAROON)}
'''
page(7, "STEP 4 · POST & REUSE", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 recap mistakes", 76)}
<div style="display:flex;flex-direction:column">
{mis("Inflating the numbers", "use your real numbers. “312 cakes” from a home kitchen is impressive and believable")}
{mis("20 random photos, no story", "7 slides, one idea each, in the order: number, best seller, review, thank you, next")}
{mis("Showing customers' names or numbers", "hide names and phone numbers in screenshots, or ask first (Lesson 17)")}
{mis("No next step at the end", "say what's coming in the new year and ask one easy question")}
</div>
{ar("رقم صغير وحقيقي… أحسن من رقم كبير وكضب.", 32, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your recap checklist", 78)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("One real big number")}
{ck("Best seller + favourite review")}
{ck("One behind-the-scenes moment")}
{ck("“You” in every line, not just “we”")}
{ck("Names and numbers hidden")}
{ck("What's next + one easy question")}
{ck("Pinned, shared to story and WhatsApp")}
</div>
{ar("سنتك تعبت فيها… وريها للناس.", 34, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your end-of-year post</span>
<span>2. <b>Send</b> it to a friend with a small business</span>
<span>3. <b>Follow</b> for Lesson 22 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 22 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")


# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="21", topic="Year-End Recap", tag="ORGANIC CONTENT", hook="Your year already wrote your best post. Here's how to turn it into one carousel.",
             ar_topic="ريكاب آخر السنة", ar_hook="سنتك فيها أحسن بوست… بس لِمّو.")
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
