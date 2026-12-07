"""Marketing Class lesson builder (Lesson 12: Instagram Bio).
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
LESSON = "LESSON 12"; TOPIC = "INSTAGRAM BIO"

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


# 2 what it is — bio = shop window; 3 questions; 4 parts
def part(n, name, en, a):
    return f'''<div style="display:flex;gap:24px;align-items:center;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:12px 28px">{num(n)}<div style="flex:1;display:flex;flex-direction:column;gap:2px"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:16px"><span style="font-size:33px;font-weight:800">{name}</span><span lang="ar" dir="rtl" style="{AR}font-size:27px;font-weight:600;color:{MAROON}">{a}</span></div><span style="font-size:27px;color:{MUTED};line-height:1.35">{en}</span></div></div>'''
def q(t):
    return f'<span style="flex:1;background:{MAROON};color:{CREAM};border-radius:16px;padding:16px 18px;font-size:26px;font-weight:700;text-align:center;line-height:1.25">{t}</span>'
s2 = f'''
{h("Your bio = your <i style='color:" + MAROON + "'>shop window.</i>", 70)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">Someone taps your name after a Reel. In seconds they decide: stay or leave. Your bio must answer:</div>
<div style="display:flex;gap:14px">{q("Who is this?")}{q("Is it for me?")}{q("What do I do next?")}</div>
<div style="font-size:24px;font-weight:800;letter-spacing:0.16em;color:{GOLD}">THE 4 PARTS OF A BIO THAT SELLS</div>
<div style="display:flex;flex-direction:column;gap:12px">
{part(1, "Name + keyword", "so people find you in search", "الاسم والكلمة")}
{part(2, "What you do, for who", "the result you give, in one line", "بتعمل شنو")}
{part(3, "Proof", "why you: area, speed, numbers", "ليه إنت")}
{part(4, "One next step", "one action + one link", "خطوة واحدة")}
</div>
{ar("البايو بتاعك هو واجهة دكانك.", 36, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE — two profile mock-ups + abaya store numbers
def prof(handle, name, lines, btn, good):
    bd = f"4px solid {MAROON}" if good else f"3px solid {INK}"
    ls = "".join(f'<div style="font-size:21px;line-height:1.35">{l}</div>' for l in lines)
    b = (f'<div style="margin-top:12px;background:{MAROON};color:{CREAM};text-align:center;border-radius:10px;padding:10px;font-size:20px;font-weight:800">{btn}</div>' if btn
         else f'<div style="margin-top:12px;background:#EFE6D6;color:{MUTED};text-align:center;border-radius:10px;padding:10px;font-size:20px;font-weight:700">Follow</div>')
    tag = (f'<span style="align-self:flex-start;font-size:16px;font-weight:800;letter-spacing:0.14em;background:{"#D9B26A" if good else RULE};color:{INK};border-radius:6px;padding:4px 10px">{"PROFILE B" if good else "PROFILE A"}</span>')
    return f'''<div style="flex:1;background:#fff;border:{bd};border-radius:30px;padding:20px 22px;box-sizing:border-box;box-shadow:10px 10px 0 {RULE};display:flex;flex-direction:column;gap:6px">
{tag}
<div style="display:flex;align-items:center;gap:14px;padding:6px 0 4px"><span style="width:62px;height:62px;border-radius:50%;background:{GOLD if good else RULE};flex:none"></span><div style="display:flex;flex-direction:column"><span style="font-size:21px;font-weight:800">{handle}</span><span style="font-size:17px;color:{MUTED}">120 posts</span></div></div>
<div style="font-size:21px;font-weight:800">{name}</div>
{ls}
{b}
</div>'''
def step(lbl, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{lbl}</span><span style="font-size:28px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f"""
{h("Why you followed one shop <i style='color:" + MAROON + "'>and not the other.</i>", 56)}
<div style="display:flex;gap:26px;align-items:stretch">
{prof("noor.style", "Noor", ["Dreamer", "Living my best life", "DM for info"], "", False)}
{prof("noor.abayas", "Noor | Abayas Dubai", ["Abayas for work &amp; occasions", "Made to your size in 7 days", "Delivery across the UAE"], "Order on WhatsApp", True)}
</div>
{step("YOUR SIDE", "You loved an abaya in a Reel, opened Profile A, couldn't tell what they sell, and left. Profile B told you everything in 3 lines.", "فتحت البروفايل، ما فهمت حاجة، طلعت طوالي")}
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:22px 30px;font-size:27px;font-weight:600;line-height:1.4"><b>The business side (example numbers):</b> an abaya store gets 1,000 profile visits a month. Old vague bio: 8 WhatsApp chats. New clear bio + WhatsApp button: 30 chats. Same visitors, same posts, <b>almost 4× the chats.</b></div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 steps 1-2 — name keyword + what you do
def ba(bad, good):
    return f'''<div style="display:flex;gap:14px;align-items:stretch">
<div style="flex:1;background:{PAPER};border:2px solid {RULE};border-radius:18px;padding:16px 20px;display:flex;flex-direction:column;gap:4px"><span style="font-size:18px;font-weight:800;letter-spacing:0.14em;color:{MUTED}">BEFORE</span><span style="font-size:27px;font-weight:600;color:{MUTED};line-height:1.3">{bad}</span></div>
<div style="display:flex;align-items:center">{ARROW}</div>
<div style="flex:1;background:#fff;border:3px solid {MAROON};border-radius:18px;padding:16px 20px;display:flex;flex-direction:column;gap:4px"><span style="font-size:18px;font-weight:800;letter-spacing:0.14em;color:{MAROON}">AFTER</span><span style="font-size:27px;font-weight:700;line-height:1.3">{good}</span></div>
</div>'''
def stp(n, title, en):
    return f'<div style="display:flex;gap:22px;align-items:center">{num(n)}<div style="display:flex;flex-direction:column;gap:2px"><span style="font-size:36px;font-weight:800">{title}</span><span style="font-size:27px;color:{MUTED};line-height:1.35">{en}</span></div></div>'
s4 = f'''
{h("Get found, then <i style='color:" + MAROON + "'>be clear</i>", 68)}
{stp(1, "Add a keyword to your name", "Your name and username show up in Instagram search. Add what you sell and where.")}
<div style="font-size:27px;line-height:1.4"><b>Everyday example:</b> a shop sign that says "Bakery" gets more walk-ins than one that only says "Lulu".</div>
{ba("Lulu", "Lulu | Cakes Sharjah")}
{stp(2, "Line 1: what you do, for who", "Say the result you give and who it's for. Not your feelings, their benefit.")}
{ba("Beauty is my passion", "Hair &amp; makeup for brides in Ajman")}
{ar("خلّي الزول يلقاك لمن يفتّش، ويفهم بتعمل شنو ولمنو.", 33, 700, MAROON)}
'''
page(4, "STEPS 1–2", s4)

# 5 steps 3-4 — proof + one next step
def door(lbl, n, good):
    return f'<div style="flex:1;background:{MAROON if good else PAPER};color:{CREAM if good else INK};border:2px solid {RULE};border-radius:20px;padding:20px 22px;display:flex;flex-direction:column;gap:6px"><span style="font-size:20px;font-weight:800;letter-spacing:0.14em;opacity:0.85">{lbl}</span><span style="font-size:26px;font-weight:600;line-height:1.35">{n}</span></div>'
s5 = f'''
{h("Prove it, then <i style='color:" + MAROON + "'>point the way</i>", 66)}
{stp(3, "Line 2: proof", "Give them a reason to trust you: your area, your speed, a real number.")}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:18px;padding:18px 24px;font-size:27px;line-height:1.45"><b>Café (example):</b> "Specialty coffee in Al Barsha · open from 7am"<br><b>Salon (example):</b> "300+ brides styled since 2020" <span style="color:{MUTED}">(only if it's true)</span></div>
{stp(4, "Line 3: one next step", "Tell them exactly what to do. One action, one link, right under it.")}
<div style="display:flex;gap:16px">
{door("ONE CLEAR DOOR", "Tap WhatsApp to order. People know where to go.", True)}
{door("FIVE DOORS", "Website, shop, menu, offers, TikTok... people pick none.", False)}
</div>
<div style="font-size:27px;line-height:1.4"><b>Everyday example:</b> a shop with one big entrance feels easy. A building with five small doors makes you stop and think.</div>
{ar("رابط واحد، خطوة واحدة، وما تخلّي الزبون يحتار.", 33, 700, MAROON)}
'''
page(5, "STEPS 3–4", s5)

# 6 formula + rewrites
def frow(lbl, t):
    return f'<div style="display:flex;gap:18px;align-items:baseline;padding:12px 0;border-bottom:1px dashed {RULE}"><span style="width:150px;flex:none;font-size:20px;font-weight:800;letter-spacing:0.12em;color:#D9B26A">{lbl}</span><span style="font-size:28px;font-weight:600;line-height:1.3">{t}</span></div>'
def rw(biz, bad, good):
    return f'''<div style="background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:18px 24px;display:flex;flex-direction:column;gap:6px">
<span style="font-size:20px;font-weight:800;letter-spacing:0.14em;color:{GOLD}">{biz}</span>
<span style="font-size:25px;color:{MUTED};line-height:1.35;text-decoration:line-through">{bad}</span>
<span style="font-size:26px;font-weight:700;line-height:1.4">{good}</span>
</div>'''
s6 = f'''
{h("Copy this formula", 70)}
<div style="background:{INK};color:{CREAM};border-radius:22px;padding:18px 30px;display:flex;flex-direction:column">
{frow("NAME", "[You] | [what you sell] [area]")}
{frow("LINE 1", "[Result] for [who]")}
{frow("LINE 2", "[Proof: area, speed or a real number]")}
{frow("LINE 3", "[One action] + your link")}
</div>
{rw("PERFUME SHOP (EXAMPLE)", "Luxury lifestyle. Scents of the soul.", "Oud &amp; perfume oils, gift-wrapped free · Same-day delivery in Dubai · Order on WhatsApp below")}
{rw("PERSONAL TRAINER (EXAMPLE)", "Fitness | Motivation | Discipline", "Home workouts for busy mums · 20 minutes a day, no gym · DM “START” for a free week plan")}
{ar("انسخ الفورمولا وعدّل البايو بتاعك هسي.", 35, 700, MAROON)}
'''
page(6, "THE FORMULA", s6)

# 7 beyond the bio — photo, highlights, pinned posts
def extra(n, title, en, ex, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:22px 28px">{num(n)}<div style="flex:1;display:flex;flex-direction:column;gap:4px"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:16px"><span style="font-size:33px;font-weight:800">{title}</span><span lang="ar" dir="rtl" style="{AR}font-size:26px;font-weight:600;color:{MAROON}">{a}</span></div><span style="font-size:27px;line-height:1.35">{en}</span><span style="font-size:25px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Like:</b> {ex}</span></div></div>'''
def hl(t):
    return f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px"><span style="width:84px;height:84px;border-radius:50%;border:3px solid {MAROON};background:{CREAM};box-sizing:border-box"></span><span style="font-size:20px;font-weight:700">{t}</span></div>'
s7 = f'''
{h("The rest of your profile <i style='color:" + MAROON + "'>sells too</i>", 62)}
{extra(1, "Profile photo", "Your logo or your face, clear even when tiny.", "the contact photo you spot in a second in your chats", "الصورة")}
{extra(2, "Highlights = your menu", "Answer the questions people DM you every day.", "a restaurant menu: you don't ask the waiter for everything", "الهايلايت")}
<div style="display:flex;justify-content:space-around;background:#fff;border:2px solid {RULE};border-radius:22px;padding:18px 10px">{hl("Prices")}{hl("Reviews")}{hl("How to order")}{hl("Location")}</div>
{extra(3, "Pinned posts", "Pin your best 3: a bestseller, a review, your offer.", "the window display at the front of a shop", "البوستات المثبّتة")}
{ar("البروفايل كلو بيبيع، مش البايو براهو.", 35, 700, MAROON)}
'''
page(7, "BEYOND THE BIO", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:35px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 bio mistakes", 74)}
<div style="display:flex;flex-direction:column">
{mis("A quote instead of a clue", "“Dream big” tells no one what you sell; say what you do and for who")}
{mis("No next step", "“DM for info” is vague; give one clear action and a link")}
{mis("No area or delivery info", "add your city or “delivery across the UAE”")}
{mis("Old info", "check your offer, phone number and opening hours every month")}
</div>
{ar("الكلام الغامض ما بجيب زبون.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist + 5-second test
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:33px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("The 5-second test", 76)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">Show your profile to a friend for 5 seconds, then hide it. Can they tell you all of this?</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:36px 44px;display:flex;flex-direction:column;gap:26px">
{ck("What you sell (keyword in the name)")}
{ck("Who it's for")}
{ck("Why trust you: area, speed, proof")}
{ck("How to order: one action, one link")}
{ck("Highlights answer the usual DMs")}
{ck("Nothing old: offer, number, hours")}
</div>
{ar("ورّيهو لصاحبك خمسة ثواني بس، وشوف فهم ولا لا.", 34, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it before you edit your bio</span>
<span>2. <b>Send</b> it to a friend who runs a shop</span>
<span>3. <b>Follow</b> for Lesson 13 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 13 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="12", topic="Your Bio in 5 Seconds", tag="INSTAGRAM", hook="Visitors decide fast. Make your bio do the selling.",
             ar_topic="البايو البيبيع", ar_hook="الزول بقرر في ثواني: يتابعك ولا يمشي.")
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
