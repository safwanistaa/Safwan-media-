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
LESSON = "LESSON 17"; TOPIC = "ASK FOR REVIEWS"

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

# 2 what it is — you say vs a customer says
def qcard(label, q, note, a, good=False):
    bg = MAROON if good else "#fff"; fg = CREAM if good else INK; bd = MAROON if good else RULE
    lab = "#D9B26A" if good else MUTED
    return f'''<div style="flex:1;background:{bg};color:{fg};border:2px solid {bd};border-radius:22px;padding:26px 28px;display:flex;flex-direction:column;gap:12px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.14em;color:{lab}">{label}</span>
<span style="{SERIF}font-weight:800;font-size:40px;line-height:1.15">{q}</span>
<span style="font-size:26px;line-height:1.35;opacity:0.9">{note}</span>
<div lang="ar" dir="rtl" style="{AR}font-weight:600;font-size:25px;line-height:1.5;text-align:right;opacity:0.9">{a}</div></div>'''
s2 = f'''
{h("A review is a customer <i style='color:" + MAROON + "'>selling for you.</i>", 66)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">People trust other customers more than they trust the shop. Same perfume, two different speakers:</div>
<div style="display:flex;gap:22px;align-items:stretch">
{qcard("THE SHOP SAYS", "“Best oud in Dubai.”", "They think: of course you'd say that. It's your shop.", "طبعاً حتقول كدة، دا محلك")}
{qcard("A CUSTOMER SAYS", "“Wore it to a wedding. Still smelled it the next morning.”", "They think: I want that.", "دا الكلام الزول بصدقو", True)}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:22px 28px;display:flex;flex-direction:column;gap:6px"><span style="font-size:30px;font-weight:700;line-height:1.35">The catch: upset customers write reviews on their own. <span style="color:{MAROON}">Happy ones almost never do, because nobody asked them.</span></span>{ar("الزبون الزعلان بكتب براهو. المبسوط لازم تطلب منو.", 30, 700, MAROON)}</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE — product page reviews mock-up
def rv(name, txt):
    return f'<div style="display:flex;flex-direction:column;gap:6px;padding:12px 4px;border-top:1.5px solid {RULE}"><span style="display:flex;align-items:center;gap:10px"><span style="font-size:19px;font-weight:800">{name}</span>{stars(5, GOLD, 16)}</span><span style="font-size:20px;line-height:1.35">{txt}</span></div>'
phone = f'''<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:22px 20px 22px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:10px">
<div style="display:flex;align-items:center;gap:12px;padding:0 4px"><span style="width:40px;height:40px;border-radius:50%;background:{GOLD}"></span><span style="font-size:21px;font-weight:800">abaya.store</span></div>
<div style="display:flex;gap:14px;align-items:center;padding:0 4px"><div style="width:96px;height:112px;border-radius:14px;background:#EFE6D6;display:flex;align-items:center;justify-content:center"><svg width="56" height="90" viewBox="0 0 56 90"><path d="M20 4h16l4 10 12 8-6 64H10L4 22l12-8z" fill="{INK}"/></svg></div>
<div style="display:flex;flex-direction:column;gap:4px"><span style="font-size:20px;font-weight:800;line-height:1.2">Black Linen Abaya</span><span style="font-size:20px;font-weight:700;color:{MAROON}">AED 280</span><span style="display:flex;align-items:center;gap:6px">{stars(5, GOLD, 16)}<span style="font-size:17px;color:{MUTED};font-weight:600">4.8 · 126</span></span></div></div>
<div style="font-size:17px;font-weight:800;letter-spacing:0.14em;color:{MUTED};padding:6px 4px 0">CUSTOMER REVIEWS</div>
{rv("Noor", "Fabric is thick, not see-through. Size runs small, order one up.")}
{rv("Huda", "Arrived in 2 days. Wore it to work and got 3 compliments.")}
</div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f'''
{h("You read reviews <i style='color:" + MAROON + "'>before you pay.</i> Everyone does.", 60)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("WHAT YOU DID", "Skipped the nice photos and scrolled straight to the reviews.", "نطيت الصور ومشيت للريفيوهات طوالي")}
{step("WHAT DECIDED IT", "A stranger said “size runs small”. You believed her and ordered one size up.", "زولة ما بتعرفيها قالت المقاس صغير… وصدقتيها")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example):</b> a salon has about 40 happy clients a week but only 6 reviews, because nobody asks. It starts sending one short WhatsApp after every visit. About 10 clients a week write one: 6 reviews become 100+ in 10 weeks.</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 timing
def moment(n, name, ex, biz, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:22px 28px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800">{name}</span>
<span style="font-size:27px;line-height:1.35"><b style="color:{GOLD}">Everyday:</b> {ex}</span>
<span style="font-size:27px;line-height:1.35"><b style="color:{MAROON}">Your shop:</b> {biz}</span>{ar(a, 26, 600, MAROON)}</div></div>'''
s4 = f'''
{h("Ask at the <i style='color:" + MAROON + "'>happy moment.</i>", 72)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">Not weeks later. Ask while they're still smiling:</div>
<div style="display:flex;flex-direction:column;gap:16px">
{moment(1, "When they praise you", "a friend says “this place is amazing”.", "“best karak around!” Reply: “Would you write that in a review?”", "قال ليك الكرك حلو؟ اطلب منو هسي")}
{moment(2, "When the order arrives", "you open the parcel and smile. That feeling fades fast.", "a perfume shop sends the link the day after delivery.", "يوم بعد ما الطلب يوصل")}
{moment(3, "Right after the result", "you look in the mirror after a haircut and smile.", "a salon asks during the mirror selfie, with a QR code by the mirror.", "وهي بتصور نفسها في المراية")}
</div>
'''
page(4, "STEP 1 · TIMING", s4)

# 5 the message
def bubble(t, rtl=False):
    if rtl:
        return f'<div lang="ar" dir="rtl" style="{AR}align-self:flex-end;max-width:820px;background:#DCF2D2;border-radius:24px 24px 6px 24px;padding:20px 26px;font-size:29px;font-weight:500;line-height:1.55;text-align:right">{t}</div>'
    return f'<div style="align-self:flex-start;max-width:820px;background:#fff;border:2px solid {RULE};border-radius:24px 24px 24px 6px;padding:20px 26px;font-size:29px;font-weight:500;line-height:1.4">{t}</div>'
parts = ""
for k, (t, a) in enumerate([("Their name + thank you", "اسمو وشكراً"), ("What they bought", "اشترى شنو"), ("One small ask", "طلب صغير"), ("The direct link", "الرابط طوالي")]):
    parts += f'<div style="display:flex;gap:16px;align-items:center;background:{PAPER};border:2px solid {RULE};border-radius:18px;padding:14px 18px">{num(k+1)}<div style="display:flex;flex-direction:column"><span style="font-size:27px;font-weight:800;line-height:1.2">{t}</span><span lang="ar" dir="rtl" style="{AR}font-size:23px;font-weight:600;color:{MUTED};text-align:left">{a}</span></div></div>'
L = "<u style='color:" + MAROON + "'>[link]</u>"
s5 = f'''
{h("The 4-part ask. <i style='color:" + MAROON + "'>Copy it.</i>", 72)}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">{parts}</div>
<div style="background:#EFE6D6;border-radius:26px;padding:26px 26px;display:flex;flex-direction:column;gap:16px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.16em;color:{GOLD}">WHATSAPP · COPY-READY</span>
{bubble("Hi Mariam, thank you for choosing us for your abaya! If you love it, would you leave us a quick review? One line is enough: " + L)}
{bubble("أهلاً مريم، شكراً إنك اخترتينا للعباية! لو عجبتك، ممكن تكتبي لينا ريفيو صغير؟ سطر واحد بكفي: " + "<u style='color:" + MAROON + "'>[الرابط]</u>", True)}
</div>
<div style="font-size:28px;color:{MUTED};line-height:1.4">“One line is enough” matters: people say yes to small asks.</div>
'''
page(5, "STEP 2 · THE MESSAGE", s5)

# 6 make it specific
def rcard(label, q, note, good=False):
    bg = MAROON if good else "#fff"; fg = CREAM if good else INK; bd = MAROON if good else RULE
    lab = "#D9B26A" if good else MUTED
    return f'''<div style="flex:1;background:{bg};color:{fg};border:2px solid {bd};border-radius:22px;padding:24px 26px;display:flex;flex-direction:column;gap:10px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.14em;color:{lab}">{label}</span>{stars(5, "#D9B26A" if good else GOLD, 22)}
<span style="{SERIF}font-weight:700;font-size:33px;line-height:1.2">{q}</span>
<span style="font-size:25px;line-height:1.35;opacity:0.9">{note}</span></div>'''
s6 = f'''
{h("Ask one question, get a <i style='color:" + MAROON + "'>better review.</i>", 64)}
<div style="font-size:29px;color:{MUTED};line-height:1.4">“Leave a review” gets something vague. One small question gets the details the next buyer is worried about.</div>
<div style="display:flex;gap:22px;align-items:stretch">
{rcard("AFTER “LEAVE A REVIEW”", "“Great shop.”", "Nice, but it answers nothing.")}
{rcard("AFTER ONE QUESTION", "“Ordered at 2 PM, arrived by 7. The oud lasted till morning.”", "Answers: is it fast? Does it last?", True)}
</div>
<div style="display:grid;grid-template-columns:330px 1fr;font-size:22px;font-weight:800;letter-spacing:0.16em;color:{GOLD}"><span>YOUR SHOP</span><span>ADD THIS QUESTION</span></div>
{rows_tbl([("Perfume shop", "“How long did the scent last on you?”"), ("Café", "“What did you order, and would you get it again?”"), ("Salon", "“How did you feel walking out?”")])}
'''
page(6, "STEP 3 · MAKE IT SPECIFIC", s6)

# 7 use them
s7 = f'''
{h("Don't just collect reviews. <i style='color:" + MAROON + "'>Use them.</i>", 66)}
<div style="display:grid;grid-template-columns:330px 1fr;font-size:22px;font-weight:800;letter-spacing:0.16em;color:{GOLD}"><span>PUT THEM…</span><span>HOW</span></div>
{rows_tbl([("In a Highlight", "A “Reviews” highlight full of screenshots, right on your profile"), ("Next to the price", "On your product page, menu or price list"), ("In WhatsApp replies", "Customer unsure? Send the one review that answers their worry"), ("In your ads", "Proof for people who already know you (Lesson 01)"), ("At the counter", "Print your best one next to the QR code")])}
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:22px 30px;display:flex;flex-direction:column;gap:6px"><span style="font-size:29px;font-weight:700;line-height:1.35">Before you post a WhatsApp screenshot: ask first, and hide their number.</span><span lang="ar" dir="rtl" style="{AR}font-size:28px;font-weight:600;text-align:right">اطلب الإذن واخفي الرقم قبل ما تنشر أي سكرينشوت.</span></div>
'''
page(7, "STEP 4 · USE THEM", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:28px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes that kill your reviews", 72)}
<div style="display:flex;flex-direction:column">
{mis("Fake reviews, or “5 stars = 10% off”", "ask real customers for an honest review, never for a rating. Fake ones get spotted and can be removed")}
{mis("Asking weeks later", "ask within a day of the happy moment")}
{mis("“Search for us and leave a review”", "send the direct link or a QR code. One tap, no searching")}
{mis("Asking someone who had a problem", "fix it privately first. Ask only once they're happy again")}
</div>
{ar("ريفيو واحد صاح أحسن من عشرة مضروبين.", 36, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:34px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your review checklist", 80)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:26px">
{ck("Get your direct review link + a QR code")}
{ck("Ask at the happy moment")}
{ck("Send the 4-part message")}
{ck("Add one easy question")}
{ck("Fix problems privately first")}
{ck("Thank every review by name")}
{ck("Show the best ones (with permission)")}
</div>
{ar("ابدأ الليلة بآخر 10 زبائن اشتروا منك.", 40, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it for your next happy customer</span>
<span>2. <b>Send</b> it to a friend with a small business</span>
<span>3. <b>Follow</b> for Lesson 18 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 18 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")


# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="17", topic="Ask for Reviews", tag="TRUST &amp; PROOF", hook="Happy clients stay quiet. Here's how to ask.",
             ar_topic="اطلب الريفيو", ar_hook="الزبون المبسوط ساكت… اطلب منو.")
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
