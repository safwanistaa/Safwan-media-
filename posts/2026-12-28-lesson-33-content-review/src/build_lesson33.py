"""Marketing Class lesson builder (Lesson 33: Content Review).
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
LESSON = "LESSON 33"; TOPIC = "CONTENT REVIEW"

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


# 2 what is it — loop
steps = [("Post as usual", "نزّل بوستاتك عادي"), ("Once a month: check 3 numbers", "مرة في الشهر: شوف ٣ أرقام"), ("Spot the winners", "اعرف الكسبانين"), ("Make more like them", "سوّي زيّهم تاني"), ("Repeat next month", "وكرّرها الشهر الجاي")]
flow = ""
for k, (e, a) in enumerate(steps):
    hi = k >= 2
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK
    flow += f'<div style="display:flex;align-items:center;gap:24px;background:{bg};color:{fg};border:2px solid {MAROON if hi else RULE};border-radius:20px;padding:20px 28px"><span style="{SERIF}font-weight:800;font-size:36px;width:40px">{k+1}</span><span style="flex:1;font-size:33px;font-weight:700">{e}</span><span lang="ar" dir="rtl" style="{AR}font-size:28px;font-weight:600;opacity:0.85">{a}</span></div>'
    if k < 4:
        flow += f'<div style="height:14px;margin-left:46px;border-left:3px dashed {GOLD}"></div>'
s2 = f'''
{h("A content review = letting your old posts tell you what to post next.", 62)}
<div style="display:flex;flex-direction:column">{flow}</div>
<div style="font-size:30px;color:{MUTED};line-height:1.4">Likes feel nice. <b style="color:{INK}">Saves, shares and DMs</b> show what people actually want from you.</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
ICON = lambda d, c=INK, fill="none": f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="{fill}" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
HEART = '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>'
BUBBLE = '<path d="M4 5h16v11H9l-5 4z"/>'
PLANE = '<path d="M21 3L3 10.5l7 2.5 2.5 7z"/><path d="M10 13l11-10"/>'
MARK = '<path d="M6 3h12v18l-6-4-6 4z"/>'
phone = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:22px 18px 26px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE}">
<div style="display:flex;align-items:center;gap:12px;padding:4px 6px 14px"><span style="width:46px;height:46px;border-radius:50%;background:{GOLD}"></span><div style="display:flex;flex-direction:column"><span style="font-size:22px;font-weight:800">oud.corner</span><span style="font-size:18px;color:{MUTED}">Perfume shop</span></div></div>
<div style="height:230px;border-radius:18px;background:{MAROON};color:{CREAM};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:0 20px;text-align:center"><span style="font-size:20px;font-weight:800;letter-spacing:0.16em;color:#D9B26A">3 TIPS</span><span style="{SERIF}font-weight:800;font-size:36px;line-height:1.1">Make your perfume last all day</span></div>
<div style="display:flex;align-items:center;gap:18px;padding:16px 6px 4px">{ICON(HEART)}{ICON(BUBBLE)}{ICON(PLANE)}<span style="flex:1"></span>{ICON(MARK, MAROON, MAROON)}</div>
<div style="margin:12px 6px 0;background:{INK};color:#fff;border-radius:12px;padding:12px 16px;font-size:20px;font-weight:700">Saved · Sent to Sister</div>
</div>"""
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 26, 600, MUTED)}</div>'
s3 = f"""
{h("You've voted on posts. <i style='color:" + MAROON + "'>Without knowing it.</i>", 62)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:22px">
{step("YOU SAVE IT", "A post shows “3 tips to make perfume last all day”. You tap Save.", "شفت بوست مفيد… عملتلو سيف")}
{step("YOU SEND IT", "You send it to your sister: “we need this”.", "رسلتو لأختك: محتاجين ده")}
{step("YOU DM", "A week later you message the shop: “Is the oud one in stock?”", "بعد أسبوع رسلت للمحل: العود موجود؟")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;font-size:28px;font-weight:600;line-height:1.4"><b>The business side:</b> a perfume shop checks its last 30 posts. Tip posts got 5× the saves and most of the DMs. Next month it posts one tip a week, and DMs go from 12 to 30. <i>(example numbers)</i></div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 the 3 numbers
def numcard(n, title, means, ex, a):
    return f'''<div style="display:flex;gap:26px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:24px 30px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:36px;font-weight:800">{title} <span style="font-weight:600;color:{MAROON}">= {means}</span></span><span style="font-size:26px;color:{MUTED};line-height:1.35">{ex}</span>{ar(a, 27, 600, MAROON)}</div></div>'''
s4 = f'''
{h("Only 3 numbers matter here", 70)}
<div style="display:flex;flex-direction:column;gap:16px">
{numcard(1, "Saves", "“useful”", "Like screenshotting a recipe to cook later.", "مفيد، داير يرجع ليهو")}
{numcard(2, "Shares", "“my friend needs this”", "Like forwarding a video to the family group. Brings you new people.", "قال: صاحبي محتاج ده")}
{numcard(3, "DMs", "“I want to buy”", "Like asking a shop “how much?”. The closest number to sales.", "داير يسأل أو يشتري")}
</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4"><b style="color:{INK}">Where:</b> on a professional (business or creator) account, open the post and tap <b style="color:{INK}">View insights</b>. Count DMs from your inbox.</div>
'''
page(4, "STEP 1 · THE NUMBERS", s4)

# 5 the sheet
rows = [("Tip: perfume that lasts all day", "Reel", "212", "64", "9", (1, 0, 0)),
        ("Gift guide under AED 200", "Carousel", "160", "90", "15", (0, 1, 0)),
        ("New oud arrival + price", "Carousel", "40", "12", "22", (0, 0, 1)),
        ("Customer review", "Carousel", "55", "18", "7", (0, 0, 0)),
        ("Shop front photo", "Photo", "6", "1", "0", (0, 0, 0))]
G = "grid-template-columns:1fr 130px 120px 150px 90px"
tbl = ""
for t, f_, s, sh, d, hi in rows:
    cell = lambda v, on: f'<div style="padding:20px 0;text-align:right;font-size:32px;font-weight:{800 if on else 500};color:{MAROON if on else INK}">{v}</div>'
    tbl += f'<div style="display:grid;{G};border-top:2px solid {RULE};align-items:center"><div style="padding:20px 16px 20px 0;font-size:28px;font-weight:700;line-height:1.25">{t}</div><div style="font-size:24px;color:{MUTED}">{f_}</div>{cell(s, hi[0])}{cell(sh, hi[1])}{cell(d, hi[2])}</div>'
s5 = f'''
{h("Put your last 30 posts in one sheet", 66)}
<div style="display:grid;{G};font-size:22px;font-weight:800;letter-spacing:0.14em;color:{GOLD}"><span>POST</span><span>TYPE</span><span style="text-align:right">SAVES</span><span style="text-align:right">SHARES</span><span style="text-align:right">DMS</span></div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{tbl}</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4">Perfume shop, 5 of its 30 rows <i>(example numbers)</i>. Count a post only after it has been up about a week, so new posts aren't judged too early.</div>
{ar("نص ساعة، أول يوم في الشهر. بس.", 34, 700, MAROON)}
'''
page(5, "STEP 2 · THE SHEET", s5)

# 6 find the pattern
def q(n, question, answer, a):
    return f'''<div style="display:flex;gap:26px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:36px;font-weight:800">{question}</span><span style="font-size:29px;line-height:1.35"><b style="color:{GOLD}">Perfume shop:</b> {answer}</span>{ar(a, 27, 600, MUTED)}</div></div>'''
s6 = f'''
{h("Sort each column. Look at the top 5. Ask 3 questions.", 62)}
<div style="display:flex;flex-direction:column">
{q(1, "What was it about?", "tips and gift ideas", "الموضوع شنو؟")}
{q(2, "What format was it?", "carousels and short Reels", "شكلو كان شنو؟ ريل ولا كاروسيل؟")}
{q(3, "What did the first line promise?", "a clear result: “last all day”, “under AED 200”", "أول سطر وعد بشنو؟")}
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;display:flex;flex-direction:column;gap:6px"><span style="font-size:32px;font-weight:700">Write the pattern in one line: “Useful tip + a clear price = saves AND DMs.”</span>{ar("ما تسأل: البوست ده نجح؟ اسأل: ليه نجح؟", 30, 600, CREAM)}</div>
'''
page(6, "STEP 3 · THE PATTERN", s6)

# 7 repeat / fix / drop
def rfd(label, who, ex, a, col):
    return f'''<div style="display:flex;gap:26px;align-items:stretch;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:18px 28px"><div style="width:10px;border-radius:5px;background:{col};flex:none"></div>
<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="display:flex;align-items:baseline;gap:16px"><span style="{SERIF}font-weight:800;font-size:46px;color:{col}">{label}</span><span style="font-size:26px;font-weight:700;color:{MUTED}">{who}</span></span><span style="font-size:28px;line-height:1.32">{ex}</span>{ar(a, 26, 600, MAROON)}</div></div>'''
s7 = f'''
{h("Then sort every post into 3 piles", 60)}
<div style="display:flex;flex-direction:column;gap:12px">
{rfd("Repeat", "your top 5", "Same idea, new angle. The perfume shop's gift guide becomes “gifts under AED 100”.", "الكسبان: نفس الفكرة بزاوية جديدة", MAROON)}
{rfd("Fix", "good idea, weak numbers", "A salon's before/after got few saves? Keep it, change the hook and first frame (Lesson 02).", "فكرة كويسة؟ غيّر البداية بس", GOLD)}
{rfd("Drop", "bottom 5, two months running", "An abaya store's “good morning” posts got 0 DMs. Use that slot for a styling tip.", "الما شغال؟ خلّيهو وجرّب حاجة تانية", "#A89B88")}
</div>
<div style="font-size:27px;color:{MUTED};line-height:1.35">Then fill next month's calendar (Lesson 28) mostly with repeats, some fixes and one or two new experiments.</div>
'''
page(7, "STEP 4 · REPEAT, FIX, DROP", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:35px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes that make the review useless", 70)}
<div style="display:flex;flex-direction:column">
{mis("Judging posts by likes only", "rank by saves, shares and DMs")}
{mis("Judging a post the day after", "wait about a week before you count")}
{mis("Comparing a Reel with a story", "compare Reels with Reels, carousels with carousels")}
{mis("Copy-pasting the winner", "repeat the idea, change the hook and the photo")}
</div>
{ar("ما تحكم على بوست من لايكاتو.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:35px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your monthly review checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:28px">
{ck("Pick one fixed day each month")}
{ck("List your last 30 posts in a sheet")}
{ck("Add saves, shares and DMs")}
{ck("Mark the top 5 and the bottom 5")}
{ck("Write the pattern in one line")}
{ck("Plan next month: repeat, fix, drop")}
</div>
{ar("اعمل سكرينشوت وراجع بوستاتك قبل ٢٠٢٧.", 38, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA (+ workshop line until 16 Jan 2027)
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:16px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your first review of 2027</span>
<span>2. <b>Send</b> it to a friend who posts for a shop</span>
<span>3. <b>Follow</b> for Lesson 34 tomorrow</span>
</div>
<div style="border:3px solid {GOLD};border-radius:24px;padding:20px 34px;display:flex;flex-direction:column;gap:4px">
<span style="font-size:29px;font-weight:700;line-height:1.35">Want the full picture? Join my live workshop, <b style="color:{MAROON};white-space:nowrap">Sat 16 Jan</b>.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:29px;font-weight:600;text-align:right;color:{MAROON}">ورشتي «مدخل إلى عالم التسويق»، السبت ١٦ يناير</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 34 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="33", topic="Content Review", tag="ANALYTICS", hook="Your old posts already know what to post next.",
             ar_topic="مراجعة المحتوى", ar_hook="بوستاتك القديمة بتوريك تنزّل شنو.")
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
