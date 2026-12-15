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
LESSON = "LESSON 20"; TOPIC = "UTM LINKS"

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

# 2 what it is — a link with labels
def part(code, label, sub, a, c):
    return f'''<div style="flex:1;display:flex;flex-direction:column;gap:8px;border-top:6px solid {c};background:#fff;border-radius:0 0 18px 18px;padding:18px 18px 20px">
<span style="{MONO}font-size:22px;font-weight:700;color:{c}">{code}</span>
<span style="font-size:28px;font-weight:800;line-height:1.2">{label}</span>
<span style="font-size:23px;color:{MUTED};line-height:1.3">{sub}</span>
<span lang="ar" dir="rtl" style="{AR}font-size:24px;font-weight:600;line-height:1.4;color:{c};text-align:right">{a}</span></div>'''
s2 = f'''
{h("UTM link = your normal link + <i style='color:" + MAROON + "'>a name tag.</i>", 64)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">You add a few short labels to the end of a link to your website. When someone taps it, Google Analytics reads the labels and records <b style="color:{INK}">where that visitor came from</b>.</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:24px 26px;{MONO}font-size:25px;line-height:1.6;">shop.com/abayas<span style="color:{MUTED}">?</span>{tag("utm_source=instagram", MAROON)}<span style="color:{MUTED}">&amp;</span>{tag("utm_medium=story", GOLD)}<br><span style="color:{MUTED}">&amp;</span>{tag("utm_campaign=winter_sale", "#3F6B5A")}</div>
<div style="display:flex;gap:14px">
{part("source", "Where?", "the app or place", "من وين جا؟", MAROON)}
{part("medium", "How?", "story, bio, email, ad", "بي ياتو طريقة؟", GOLD)}
{part("campaign", "Which promo?", "the offer or season", "ياتو عرض؟", "#3F6B5A")}
</div>
{ar("زي ما تسأل الزبون في الكاشير: عرفتنا من وين؟ بس براها.", 32, 700, MAROON)}
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE
phone = f'''<div style="width:380px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:22px 16px 24px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE}">
<div style="background:#EFE6D6;border-radius:14px;padding:10px 14px;{MONO}font-size:16px;line-height:1.45;color:{INK};">perfume.shop/oud<span style="color:{MAROON};font-weight:700">?utm_source=instagram<br>&amp;utm_medium=story<br>&amp;utm_campaign=gift_week</span></div>
<div style="margin-top:14px;height:200px;border-radius:18px;background:{MAROON};display:flex;align-items:center;justify-content:center"><svg width="120" height="160" viewBox="0 0 120 160" fill="none"><rect x="46" y="8" width="28" height="22" rx="4" fill="#D9B26A"/><rect x="52" y="30" width="16" height="14" fill="#D9B26A"/><rect x="18" y="44" width="84" height="108" rx="18" fill="{CREAM}"/><rect x="34" y="78" width="52" height="34" rx="6" fill="#D9B26A"/></svg></div>
<div style="padding:14px 4px 0;font-size:24px;font-weight:800">Oud Oil · AED 180</div>
<div style="margin-top:14px;background:{MAROON};color:{CREAM};text-align:center;border-radius:12px;padding:13px;font-size:22px;font-weight:800">Add to cart</div>
</div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:29px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 26, 600, MUTED)}</div>'
def bar(lbl, n, w):
    return f'<div style="display:flex;align-items:center;gap:14px"><span style="width:210px;font-size:25px;font-weight:700">{lbl}</span><span style="flex:1;height:22px;background:rgba(246,241,231,0.25);border-radius:11px;overflow:hidden"><span style="display:block;width:{w}%;height:100%;background:#D9B26A;border-radius:11px"></span></span><span style="width:110px;text-align:right;font-size:25px;font-weight:800">{n} sales</span></div>'
s3 = f'''
{h("That long, messy link? <i style='color:" + MAROON + "'>It counted you.</i>", 62)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("YOU", "You tap “Shop now” on a perfume story. Look at the address bar: <span style='white-space:nowrap'>“?utm_source=instagram…”</span>", "دقيت على الستوري… وشوف الرابط فوق")}
{step("THE SHOP", "Those words don't change the page. They just told the shop: this visitor came from the story.", "الكلام دا بقول للمحل: الزول دا جا من الستوري")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;display:flex;flex-direction:column;gap:12px">
<span style="font-size:27px;font-weight:600;line-height:1.38"><b>The business side (example):</b> a perfume shop shares its site in the bio, a WhatsApp broadcast and an email. 60 sales this month, but from where? With a UTM link on each:</span>
{bar("WhatsApp", 32, 100)}{bar("Email", 18, 56)}{bar("Instagram bio", 10, 31)}
<span style="font-size:25px;font-weight:600;line-height:1.35;color:#EFE4D2">Now the shop knows where to spend its time.</span>
</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 step 1 the labels
def lab(n, code, what, ex, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:22px 28px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:5px"><span style="display:flex;align-items:baseline;gap:16px;flex-wrap:wrap"><span style="{MONO}font-size:28px;font-weight:700;color:{MAROON}">{code}</span><span style="font-size:30px;font-weight:800">{what}</span></span><span style="font-size:26px;color:{MUTED};line-height:1.35">{ex}</span>{ar(a, 26, 600, MAROON)}</div></div>'''
s4 = f'''
{h("Fill these 3 labels on every link", 66)}
<div style="display:flex;flex-direction:column;gap:14px">
{lab(1, "utm_source", "where they came from", "instagram · tiktok · whatsapp · newsletter · qr_counter", "المكان: إنستقرام، واتساب، الإيميل")}
{lab(2, "utm_medium", "what kind of link", "bio · story · broadcast · email · paid_social", "النوع: بايو، ستوري، برودكاست")}
{lab(3, "utm_campaign", "which offer or season", "winter_sale · eid_gifts · new_menu", "العرض: تخفيضات الشتاء، هدايا العيد")}
</div>
<div style="background:#fff;border:2px dashed {GOLD};border-radius:20px;padding:20px 26px;display:flex;flex-direction:column;gap:6px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.16em;color:{GOLD}">OPTIONAL BONUS</span>
<span style="font-size:27px;font-weight:600;line-height:1.35"><span style="{MONO}color:{MAROON};font-weight:700">utm_content</span> tells two links in the same place apart. Example: the photo button vs the text link in one email.</span>
</div>
'''
page(4, "STEP 1 · THE LABELS", s4)

# 5 step 2 build it
def box(lbl, val):
    return f'<div style="display:flex;flex-direction:column;gap:6px"><span style="font-size:21px;font-weight:700;color:{MUTED}">{lbl}</span><span style="background:#fff;border:2px solid {RULE};border-radius:10px;padding:10px 16px;{MONO}font-size:23px">{val}</span></div>'
form = f'''<div style="background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:24px 28px;display:grid;grid-template-columns:1fr 1fr;gap:16px 22px">
<div style="grid-column:1/3">{box("Website URL", "cafe.com/menu")}</div>
{box("Campaign source", "whatsapp")}{box("Campaign medium", "broadcast")}
<div style="grid-column:1/3">{box("Campaign name", "free_cookie")}</div>
</div>'''
s5 = f'''
{h("Build one in <i style='color:" + MAROON + "'>1 minute</i> (free)", 68)}
<div style="display:flex;flex-direction:column;gap:12px;font-size:29px;line-height:1.35">
<span><b>1.</b> Search “Campaign URL Builder” (Google's free tool).</span>
<span><b>2.</b> Paste your page and fill the boxes. Example for a café:</span>
</div>
{form}
<div style="display:flex;flex-direction:column;gap:10px"><span style="font-size:29px;line-height:1.35"><b>3.</b> Copy the finished link and use it <b>only</b> in that broadcast:</span>
<div style="background:{MAROON};color:{CREAM};border-radius:16px;padding:18px 22px;{MONO}font-size:22px;line-height:1.5;">cafe.com/menu?utm_source=whatsapp<br>&amp;utm_medium=broadcast&amp;utm_campaign=free_cookie</div></div>
{ar("رابط واحد لكل مكان. الستوري ليها رابط، والبرودكاست ليهو رابط تاني.", 30, 700, MAROON)}
'''
page(5, "STEP 2 · BUILD IT", s5)

# 6 step 3 naming rules
def rule(n, t, ex):
    return f'<div style="display:flex;gap:22px;align-items:flex-start">{num(n)}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:32px;font-weight:800;line-height:1.25">{t}</span><span style="font-size:26px;color:{MUTED};line-height:1.4">{ex}</span></div></div>'
sheet_rows = [("Bio", "instagram / bio / always"), ("Friday broadcast", "whatsapp / broadcast / free_cookie"), ("Counter QR", "qr_counter / print / new_menu")]
sh = "".join(f'<div style="display:grid;grid-template-columns:260px 1fr;border-top:2px solid {RULE}"><span style="padding:12px 0;font-size:25px;font-weight:700">{a_}</span><span style="padding:12px 0;{MONO}font-size:22px;color:{MAROON}">{b_}</span></div>' for a_, b_ in sheet_rows)
s6 = f'''
{h("3 rules so your numbers stay clean", 66)}
<div style="display:flex;flex-direction:column;gap:24px">
{rule(1, "Always lowercase", "Google counts “Instagram” and “instagram” as two different sources. Your numbers get split in half.")}
{rule(2, "No spaces, use _ instead", "winter_sale, not “Winter Sale”. Spaces turn into messy symbols.")}
{rule(3, "Same words every time, in one sheet", "Write every link you make in one list, so next month you don't invent “insta”, “IG” and “ig_story”.")}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:16px 26px 8px"><div style="display:grid;grid-template-columns:260px 1fr;font-size:19px;font-weight:800;letter-spacing:0.16em;color:{GOLD};padding-bottom:8px"><span>WHERE</span><span>SOURCE / MEDIUM / CAMPAIGN</span></div>{sh}</div>
{ar('حروف صغيرة، نفس الكلمات، وكلو في شيت واحد.', 32, 700, MAROON)}
'''
page(6, "STEP 3 · NAME THEM RIGHT", s6)

# 7 step 4 read results
res = [("instagram / bio", "400", "4", False), ("whatsapp / broadcast", "120", "9", True), ("newsletter / email", "80", "6", False), ("(not set)", "150", "?", False)]
rt = ""
for a_, v, s_, hi in res:
    c = MAROON if hi else INK
    rt += f'<div style="display:grid;grid-template-columns:1fr 160px 150px;border-top:2px solid {RULE};{"background:#F1E4E0;" if hi else ""}"><span style="padding:16px 12px;{MONO}font-size:24px;font-weight:700;color:{c}">{a_}</span><span style="padding:16px 12px;text-align:right;font-size:30px;font-weight:700">{v}</span><span style="padding:16px 12px;text-align:right;font-size:30px;font-weight:800;color:{c}">{s_}</span></div>'
s7 = f'''
{h("Then read the scoreboard", 70)}
<div style="font-size:28px;line-height:1.4">In Google Analytics: <b>Reports → Acquisition → Traffic acquisition.</b> Look at <b>Session source / medium</b> (or <b>Session campaign</b>).</div>
<div style="display:flex;flex-direction:column;gap:6px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.16em;color:{GOLD}">EXAMPLE · ABAYA STORE · ONE MONTH</span>
<div style="background:#fff;border:2px solid {RULE};border-radius:18px;overflow:hidden">
<div style="display:grid;grid-template-columns:1fr 160px 150px;font-size:20px;font-weight:800;letter-spacing:0.14em;color:{MUTED}"><span style="padding:12px">SOURCE / MEDIUM</span><span style="padding:12px;text-align:right">VISITS</span><span style="padding:12px;text-align:right">ORDERS</span></div>{rt}</div>
</div>
<div style="display:flex;flex-direction:column;gap:10px;font-size:28px;line-height:1.38">
<span><b style="color:{MAROON}">Most visits ≠ most orders.</b> The bio brought the crowd, WhatsApp brought the buyers.</span>
<span><b style="color:{MAROON}">“(not set)”</b> = links you forgot to tag. Shrink it every month.</span>
</div>
{ar("الشغلة ما في كترة الزيارات… في منو البشتري.", 32, 700, MAROON)}
'''
page(7, "STEP 4 · READ IT", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 UTM mistakes", 76)}
<div style="display:flex;flex-direction:column">
{mis("One link pasted everywhere", "a different link for each place: bio, story, broadcast, email, QR")}
{mis("“Instagram”, “insta”, “IG” all mixed", "lowercase, same words, one sheet")}
{mis("UTMs on links inside your own website", "only tag links that bring people in from outside. Inside links can overwrite where the visitor really came from")}
{mis("Tagging everything, never checking", "look at the report once a week, move effort to what sells")}
</div>
{ar("الرابط بدون تاغ… زي زبون دخل وما عرفت جا من وين.", 32, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your UTM checklist", 78)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("Google Analytics is on my website")}
{ck("Every outside link has source, medium, campaign")}
{ck("One link per place (bio, story, email, QR)")}
{ck("Lowercase, underscores, no spaces")}
{ck("All links saved in one sheet")}
{ck("No UTMs on my own site's inside links")}
{ck("Weekly look at Traffic acquisition")}
</div>
{ar("كل رابط بي اسمو، وكل أسبوع شوف منو الجاب القروش.", 34, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for the next link you share</span>
<span>2. <b>Send</b> it to a friend with an online shop</span>
<span>3. <b>Follow</b> for Lesson 21 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 21 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")



# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="20", topic="UTM Links", tag="ANALYTICS", hook="Which post actually brought the sale? Tag your links and find out.",
             ar_topic="روابط UTM", ar_hook="ياتو بوست جاب البيعة؟ هسي بتعرف.")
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
