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
LESSON = "LESSON 08"; TOPIC = "GET FOUND ON MAPS"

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

# 2 what it is — the profile + 3 ranking factors
def fcard(n, title, en, ex, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:22px 28px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:6px"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:12px"><span style="font-size:34px;font-weight:800">{title}</span><span lang="ar" dir="rtl" style="{AR}font-size:27px;font-weight:700;color:{MAROON}">{a}</span></div>
<span style="font-size:27px;line-height:1.35">{en}</span>
<span style="font-size:24px;color:{MUTED};line-height:1.35;font-style:italic">e.g. {ex}</span></div></div>'''
s2 = f'''
{h("Your free shop sign <i style='color:" + MAROON + "'>on Google Maps.</i>", 66)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">A Google Business Profile is the box that shows your name, pin, hours, phone, photos and reviews when someone searches for you or for “… near me”. It's free.</div>
<div style="font-weight:800;font-size:24px;letter-spacing:0.16em;color:{GOLD}">GOOGLE RANKS LOCAL RESULTS BY 3 THINGS</div>
<div style="display:flex;flex-direction:column;gap:14px">
{fcard(1, "Relevance", "Does your profile match what they searched?", "“abaya store”, not just “store”", "بتطابق البحث؟")}
{fcard(2, "Distance", "How close you are to them.", "you can't move the shop, so win the other two", "قريب ولا بعيد؟")}
{fcard(3, "Prominence", "How known and trusted you are.", "reviews, ratings, photos, mentions online", "الناس بتعرفك؟")}
</div>
{ar("زي لافتة محلك… بس جوه تلفون كل زول.", 34, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE — "near me" search on a phone
pin = f'<svg width="34" height="34" viewBox="0 0 24 24"><path d="M12 2a7 7 0 00-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 00-7-7z" fill="{MAROON}"/><circle cx="12" cy="9" r="2.6" fill="#fff"/></svg>'
pin2 = pin.replace(MAROON, "#B9AE9C")
stars = f'<span style="color:{GOLD};font-size:20px;letter-spacing:1px">&#9733;&#9733;&#9733;&#9733;&#9733;</span>'
thumb = lambda c: f'<span style="width:58px;height:58px;border-radius:10px;background:{c};flex:none"></span>'
mapbox = f'''<div style="height:120px;border-radius:16px;background:#E9E3D6;position:relative;overflow:hidden">
<div style="position:absolute;left:0;right:0;top:52px;height:14px;background:#fff"></div><div style="position:absolute;top:0;bottom:0;left:150px;width:14px;background:#fff"></div>
<div style="position:absolute;left:72px;top:20px">{pin}</div><div style="position:absolute;left:250px;top:58px">{pin2}</div></div>'''
res_a = f'''<div style="border:2px solid {MAROON};border-radius:16px;padding:14px 16px;display:flex;flex-direction:column;gap:8px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:22px;font-weight:800">Grill Corner</span><span style="font-size:17px;color:{MUTED}">0.9 km</span></div>
<div style="display:flex;align-items:center;gap:8px"><span style="font-size:19px;font-weight:700">4.8</span>{stars}<span style="font-size:17px;color:{MUTED}">(320)</span></div>
<span style="font-size:18px;font-weight:700;color:#2E7D4F">Open now · closes 2 am</span>
<div style="display:flex;gap:8px">{thumb("#C9A46A")}{thumb("#8E5B3A")}{thumb(MAROON)}{thumb("#D9C3A0")}</div></div>'''
res_b = f'''<div style="border:2px solid {RULE};border-radius:16px;padding:14px 16px;display:flex;flex-direction:column;gap:8px;opacity:0.75">
<div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:22px;font-weight:800">Grill Spot</span><span style="font-size:17px;color:{MUTED}">0.3 km</span></div>
<span style="font-size:18px;color:{MUTED}">No reviews · No photos</span>
<span style="font-size:18px;font-weight:700;color:{MUTED}">Hours unknown</span></div>'''
phone = f"""<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:24px 18px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:12px">
<div style="border:2px solid {RULE};border-radius:30px;padding:10px 18px;font-size:20px;font-weight:600;color:{MUTED}">shawarma near me</div>
{mapbox}{res_a}{res_b}
</div>"""
def step(lbl, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{lbl}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 26, 600, MUTED)}</div>'
s3 = f"""
{h("You've done this <i style='color:" + MAROON + "'>at 11 pm.</i>", 70)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:22px">
{step("YOU SEARCH", "Hungry, you type “shawarma near me”.", "جعان وفتشت: شاورما قريبة مني")}
{step("YOU COMPARE", "One is closer. The other has photos, 320 reviews and says “open now”.", "واحد قريب… والتاني عندو صور وريفيوز")}
{step("YOU CHOOSE", "You drive the extra 600 metres. The closer shop never knew you existed.", "مشيت للبعيد. القريب ما عرف إنك فتشت أصلاً")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 32px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example numbers):</b> a salon completes its profile and asks every happy client for a review. In one month: 2,000 people see it on Maps → 180 tap “Directions” → 45 call to book.</div>
"""
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 step 1 — set it up right
def scard(n, title, en, ex, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;padding:18px 0;border-bottom:2px solid {RULE}">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:6px"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:12px"><span style="font-size:33px;font-weight:800;line-height:1.2">{title}</span><span lang="ar" dir="rtl" style="{AR}font-size:26px;font-weight:700;color:{MAROON};flex:none">{a}</span></div>
<span style="font-size:26px;line-height:1.35">{en}</span>
<span style="font-size:24px;color:{MUTED};line-height:1.35;font-style:italic">e.g. {ex}</span></div></div>'''
s4 = f'''
{h("Set it up <i style='color:" + MAROON + "'>right</i>", 80)}
<div style="display:flex;flex-direction:column">
{scard(1, "Claim &amp; verify it", "Find your shop on Google Maps. Claim it, or add it if it's missing.", "a new café adds itself before opening day", "سجّل محلك وأكّده")}
{scard(2, "Pick the exact main category", "This is how Google knows what you sell.", "“Hair salon”, “Abaya store”, “Perfume store”", "اختار النوع الصاح")}
{scard(3, "Fill every field", "Pin, phone, website or WhatsApp link, services, description.", "a restaurant lists “breakfast, family seating, delivery”", "املأ كل حاجة")}
{scard(4, "Real photos", "Front door, inside, products, team. Add new ones often.", "an abaya store shows its shopfront so people find the door", "صور حقيقية للمحل")}
</div>
'''
page(4, "STEP 1 · SET UP", s4)

# 5 step 2 — reviews
bubble = f'''<div style="align-self:flex-end;max-width:760px;background:#DDEFD6;border-radius:24px 24px 6px 24px;padding:22px 28px;display:flex;flex-direction:column;gap:10px">
<span style="font-size:28px;line-height:1.4">Thank you for visiting today! If you loved your hair, could you leave us a quick review? It helps other ladies find us: <u style="color:{MAROON}">your review link</u></span>
<span lang="ar" dir="rtl" style="{AR}font-size:27px;font-weight:600;line-height:1.5;text-align:right">شكراً إنك جيتينا الليلة! لو عجبك الشغل، ممكن تكتبي لينا ريفيو صغير؟</span>
<span style="font-size:18px;color:{MUTED};text-align:right">sent 1 hour after the visit</span></div>'''
def tip(t, e):
    return f'<div style="display:flex;gap:18px;align-items:baseline"><span style="font-size:30px;font-weight:800;color:{GOLD};flex:none">→</span><span style="font-size:29px;line-height:1.35"><b>{t}</b> <span style="color:{MUTED}">{e}</span></span></div>'
s5 = f'''
{h("Reviews: <i style='color:" + MAROON + "'>ask, then reply</i>", 72)}
<div style="display:flex;flex-direction:column;gap:14px">
{tip("Ask at the happy moment.", "Right after a great haircut, a delivered order, a full plate.")}
{tip("Make it one tap.", "Copy your profile's review link and send it on WhatsApp.")}
{tip("Reply to every review.", "Thank the good ones. Answer bad ones calmly, offer to fix it.")}
</div>
<div style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">COPY THIS MESSAGE</div>
{bubble}
{ar("ما تشتري ريفيوز وما تكتبها براك. الناس بتعرف.", 33, 700, MAROON)}
'''
page(5, "STEP 2 · REVIEWS", s5)

# 6 step 3 — weekly 10-minute routine
rows = [("Mon", "Add 2 new photos", "today's special, a new cake, the team"),
        ("Wed", "Post an update or offer", "“Weekend brunch, 2 for 1 on karak”"),
        ("Daily", "Reply to new reviews &amp; questions", "a thank-you reply the same day"),
        ("Before holidays", "Update special hours", "Ramadan, Eid, National Day")]
tbl = ""
for d, t, e in rows:
    tbl += f'<div style="display:grid;grid-template-columns:230px 1fr;border-top:2px solid {RULE}"><div style="padding:24px 20px 24px 0;{SERIF}font-size:38px;font-weight:800;color:{MAROON};line-height:1.15">{d}</div><div style="padding:24px 0;display:flex;flex-direction:column;gap:6px"><span style="font-size:32px;font-weight:700;line-height:1.3">{t}</span><span style="font-size:26px;color:{MUTED}">e.g. {e}</span></div></div>'
s6 = f'''
{h("Stay active: a <i style='color:" + MAROON + "'>10-minute</i> week", 70)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">A profile that looks alive gets more taps. Example routine for a café:</div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{tbl}</div>
{ar("عشرة دقايق في الأسبوع بس… وما تنساها تاني.", 34, 700, MAROON)}
'''
page(6, "STEP 3 · STAY ACTIVE", s6)

# 7 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:20px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:33px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s7 = f'''
{h("4 Maps mistakes", 80)}
<div style="display:flex;flex-direction:column">
{mis("Stuffing keywords in the name: “Best Cheap Abaya Dubai”", "use your real shop name. Say what you sell in the category &amp; description")}
{mis("Wrong hours: customer arrives, door is closed", "update hours before every holiday")}
{mis("Fake or bought reviews", "ask real customers. Fake reviews break Google's rules")}
{mis("Fighting angry reviewers in public", "stay calm, apologise, move it to a private chat")}
</div>
{ar("الزول البجي يلقى الباب مقفول… ما برجع تاني.", 33, 700, MAROON)}
'''
page(7, "AVOID THIS", s7)

# 8 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s8 = f'''
{h("Your Maps checklist", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:28px">
{ck("Profile claimed and verified")}
{ck("Exact main category + real shop name")}
{ck("Hours, phone, pin and link all correct")}
{ck("At least 10 real photos")}
{ck("Review link saved, sent after every sale")}
{ck("Every review answered, good or bad")}
</div>
{ar("اعمل سكرينشوت وافتح بروفايل محلك هسي.", 38, 700, MAROON)}
'''
page(8, "SCREENSHOT THIS", s8)

# 9 CTA
s9 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for when you set up your profile</span>
<span>2. <b>Send</b> it to someone with a local shop</span>
<span>3. <b>Follow</b> for Lesson 09 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 09 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(9, "NEW LESSON EVERY DAY", s9, last=True)

print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="08", topic="Get Found on Maps", tag="LOCAL SEO", hook="They search “near me”. Make sure they find you.",
             ar_topic="اظهر في الخريطة", ar_hook="بفتشوا قريب مني؟ خليهم يلقوك إنت.")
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
