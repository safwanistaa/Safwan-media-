"""Marketing Class lesson builder (Lesson 01 = reference example).
Usage: python3 -I build_lessonNN.py <slides_dir>   then copy assets/photos/02-arms-crossed.jpg to <slides_dir>/photo.jpg and render with tools/render_dc.py.
To make a new lesson: copy this file, change LESSON/TOPIC/N and the COVER dict, rewrite the inner slides (2..N-1).
Do NOT change page(), cover(), the palette, fonts or the last-slide CTA structure: the series look must stay identical.
"""
import sys
from pathlib import Path
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
N = 9
CREAM = "#F6F1E7"; PAPER = "#FBF8F2"; MAROON = "#6B1E2E"; GOLD = "#8C6420"; INK = "#1E1A17"; MUTED = "#6A6158"; RULE = "#DDD2C0"
AR = "font-family:'IBM Plex Sans Arabic',sans-serif;"
SERIF = "font-family:'Playfair Display',serif;font-variant-numeric:lining-nums;"
LESSON = "LESSON 06"; TOPIC = "PAS COPYWRITING"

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

# 2 what it is: P-A-S
def pas(code, name, q, a, hi=False):
    bg = MAROON if hi else PAPER; fg = CREAM if hi else INK; sub = "#EFE4D2" if hi else MUTED
    return f'''<div style="display:flex;align-items:center;gap:26px;background:{bg};color:{fg};border:2px solid {MAROON if hi else RULE};border-radius:20px;padding:24px 30px">
<span style="{SERIF}font-weight:800;font-size:64px;width:70px;flex:none;color:{CREAM if hi else MAROON}">{code}</span>
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:24px;font-weight:800;letter-spacing:0.14em;color:{"#D9B26A" if hi else GOLD}">{name}</span><span style="font-size:33px;font-weight:700;line-height:1.25">{q}</span>
<span lang="ar" dir="rtl" style="{AR}font-size:28px;font-weight:600;line-height:1.5;text-align:right;color:{sub}">{a}</span></div></div>'''
def link():
    return f'<div style="height:16px;margin-left:64px;border-left:3px dashed {GOLD}"></div>'
s2 = f'''
{h("Most captions start with the product. <i style='color:" + MAROON + "'>PAS</i> starts with the customer.", 62)}
<div style="display:flex;flex-direction:column">
{pas("P", "PROBLEM", "Name one problem they have, in their words.", "قول المشكلة البعانيها الزبون، بي كلامو هو")}{link()}
{pas("A", "AGITATE", "Show what that problem costs them: time, money, stress.", "وريهو المشكلة دي بتكلفو شنو: وقت، قروش، وجع راس")}{link()}
{pas("S", "SOLVE", "Bring your product in as the fix, then say what to do next.", "هسي جيب منتجك كحل، وقول ليهو يعمل شنو", True)}
</div>
<div style="font-size:30px;color:{MUTED};line-height:1.4">PAS is a copywriting formula: 3 short steps for any caption, ad, WhatsApp message or email.</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
def tagline(letter, t):
    return f'<div style="display:flex;gap:12px;align-items:flex-start"><span style="width:34px;height:34px;border-radius:8px;background:{MAROON};color:{CREAM};font-size:20px;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none;margin-top:2px">{letter}</span><span style="font-size:21px;font-weight:600;line-height:1.35">{t}</span></div>'
phone = f'''<div style="width:390px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:30px 22px 30px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:14px">
<div style="display:flex;align-items:center;gap:12px;padding:0 4px"><span style="width:40px;height:40px;border-radius:50%;background:{GOLD};flex:none"></span><span style="height:14px;width:140px;background:{INK};border-radius:7px"></span></div>
<div style="height:150px;border-radius:16px;background:#E3D8C5;display:flex;align-items:center;justify-content:center"><span style="width:56px;height:96px;border-radius:12px 12px 18px 18px;background:{MAROON};opacity:0.85"></span></div>
{tagline("P", "Perfume gone by lunch?")}
{tagline("A", "You spray at 8am. By your 1pm meeting nobody can smell it, and the bottle cost you AED 300.")}
{tagline("S", "Our oud oil is made to last all day. Ask for a free sample on WhatsApp.")}
</div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:31px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f'''
{h("The post that felt like it <i style='color:" + MAROON + "'>knew you.</i>", 64)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("YOU, SCROLLING", "You stop on a post: “Perfume gone by lunch?” You think: that's me. You read every line.", "وقفت عند بوست حسيتو بتكلم عنك إنت")}
{step("WHY YOU STOPPED", "It talked about YOUR problem before its product. That's PAS.", "اتكلم عن مشكلتك قبل ما يتكلم عن بضاعتو")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:26px 32px;font-size:28px;font-weight:600;line-height:1.4"><b>The business side (example):</b> a perfume shop posts the same oud oil twice. Caption 1: “New oud oil, AED 120. DM to order.” → 3 DMs. Caption 2 (PAS) → 20 DMs. Same photo, same price, different words.</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 the 3 steps with everyday examples (salon)
def scard(n, title, do, ex, a):
    return f'''<div style="background:{PAPER};border:2px solid {RULE};border-radius:24px;padding:22px 32px;display:flex;gap:24px;align-items:flex-start">
{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:8px">
<span style="{SERIF}font-weight:800;font-size:40px;color:{MAROON}">{title}</span>
<span style="font-size:29px;font-weight:600;line-height:1.3">{do}</span>
<span style="font-size:27px;color:{MUTED};line-height:1.35"><b style="color:{INK}">Salon example:</b> {ex}</span>
{ar(a, 27, 600, MAROON)}
</div></div>'''
s4 = f'''
{h("One caption, <i style='color:" + MAROON + "'>3 steps</i>", 70)}
{scard("P", "Problem", "One specific moment, not a vague wish.", "“Hair frizzy 10 minutes after you leave the house?”", "لحظة محددة، ما كلام عام")}
{scard("A", "Agitate", "Make the cost real, but stay kind and honest.", "“You paid for a blow-dry and the humidity ruined it before the wedding photos.”", "وريهو الخسارة، بس بي صدق وبدون تخويف")}
{scard("S", "Solve", "Your offer as the fix + one clear next step.", "“Our humidity-proof blow-dry. Book Thursday's slot on WhatsApp.”", "الحل + خطوة واحدة واضحة")}
'''
page(4, "THE 3 STEPS", s4)

# 5 fill in the blanks
def blank(t):
    return f'<span style="border-bottom:3px solid {GOLD};color:{MAROON};font-weight:800">{t}</span>'
s5 = f'''
{h("Fill in the blanks", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:36px 40px;display:flex;flex-direction:column;gap:18px;font-size:34px;font-weight:600;line-height:1.45">
<span><b style="color:{GOLD}">P</b> &nbsp;Tired of {blank("[problem]")}?</span>
<span><b style="color:{GOLD}">A</b> &nbsp;Every {blank("[when]")}, you {blank("[painful moment]")}.</span>
<span><b style="color:{GOLD}">S</b> &nbsp;{blank("[Product]")} {blank("[result]")}. {blank("[Next step]")}.</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:32px 38px;display:flex;flex-direction:column;gap:14px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:#D9B26A">FILLED IN: A RESTAURANT</span>
<span style="font-size:31px;font-weight:600;line-height:1.4">“Tired of a cold lunch at your desk? Every day you order at 1, it lands at 1:45 and your break is over. Our office lunch box arrives in 20 minutes. Order on WhatsApp before 12.”</span>
</div>
{ar("ملي الفراغات دي، وعندك كابشن جاهز.", 36, 700, MAROON)}
'''
page(5, "THE FORMULA", s5)

# 6 boring -> PAS rewrites
def rw(biz, bad, good):
    return f'''<div style="border-top:2px solid {RULE};padding:22px 0;display:flex;flex-direction:column;gap:10px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{biz}</span>
<span style="font-size:28px;color:{MUTED};line-height:1.35;text-decoration:line-through;text-decoration-color:{MAROON}">{bad}</span>
<span style="font-size:30px;font-weight:600;line-height:1.35"><b style="color:{MAROON}">PAS:</b> {good}</span></div>'''
s6 = f'''
{h("Boring caption <span style='font-family:Inter,sans-serif;font-weight:700;color:" + MAROON + "'>→</span> PAS caption", 60)}
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
{rw("ABAYA STORE", "New abayas in stock. DM to order.", "Abaya wrinkled after one car ride? Ironing again before every event. Our crepe abayas stay smooth all day. DM “crepe” for sizes.")}
{rw("AC CLEANING", "AC cleaning service, best prices.", "AC on full and the room still warm? You're paying for power that isn't cooling. A deep clean in 90 minutes. Book this week on WhatsApp.")}
{rw("CAFÉ", "Try our new breakfast!", "Skipping breakfast because there's no time? Hungry by 10, cranky by 11. Breakfast ready in 3 minutes at the counter. Show this post for free karak.")}
</div>
{ar("نفس البضاعة، بس الكلام اتغير: بقى عن الزبون، ما عنك إنت.", 34, 700, MAROON)}
'''
page(6, "REWRITES", s6)

# 7 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:35px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s7 = f'''
{h("4 mistakes that kill PAS", 76)}
<div style="display:flex;flex-direction:column">
{mis("A vague problem (“Want to look good?”)", "pick one moment they can picture")}
{mis("Agitating with fear or shame", "show the cost honestly; never insult the reader")}
{mis("Great problem, no next step", "end with ONE action: DM, book, visit, order")}
{mis("Promising what you can't deliver", "only claim results you can prove")}
</div>
{ar("ما تخوف الناس. وريهم المشكلة وأديهم الحل صاح.", 34, 700, MAROON)}
'''
page(7, "AVOID THIS", s7)

# 8 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s8 = f'''
{h("Before you hit post", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:42px 44px;display:flex;flex-direction:column;gap:28px">
{ck("First line names ONE problem")}
{ck("It uses words your customer would say")}
{ck("It shows what the problem costs them")}
{ck("Your product appears only as the fix")}
{ck("Every claim is true and provable")}
{ck("It ends with one clear next step")}
</div>
{ar("اعمل سكرينشوت وراجعو قبل أي بوست تاني.", 40, 700, MAROON)}
'''
page(8, "SCREENSHOT THIS", s8)

# 9 CTA
s9 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your next caption</span>
<span>2. <b>Send</b> it to someone who sells online</span>
<span>3. <b>Follow</b> for Lesson 07 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 07 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(9, "NEW LESSON EVERY DAY", s9, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="06", topic="The PAS Formula", tag="COPYWRITING", hook="3 steps to write captions that make people buy, not just scroll.",
             ar_topic="معادلة PAS", ar_hook="تلاتة خطوات عشان الكابشن يبيع، ما بس يتقرى.")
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
