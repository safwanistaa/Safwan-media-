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
LESSON = "LESSON 16"; TOPIC = "COMMENT CAPTIONS"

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

# shared helpers
def everyday(en, a, label="YOU'VE SEEN THIS"):
    return f'''<div style="background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:20px 28px;display:flex;flex-direction:column;gap:4px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{label}</span>
<span style="font-size:30px;font-weight:600;line-height:1.35">{en}</span>{ar(a, 26, 600, MUTED)}</div>'''
def rule3(items):
    out = ""
    for k, (t, s) in enumerate(items):
        out += f'<div style="display:flex;gap:22px;align-items:flex-start;padding:16px 0;border-top:2px solid {RULE}">{num(k+1)}<div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:31px;font-weight:800">{t}</span><span style="font-size:26px;color:{MUTED};line-height:1.35">{s}</span></div></div>'
    return f'<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">{out}</div>'

# 2 what is it — hard question vs easy question
def qcard(label, q, note, a, good=False):
    bg = MAROON if good else "#fff"; fg = CREAM if good else INK; bd = MAROON if good else RULE
    lab = "#D9B26A" if good else MUTED
    return f'''<div style="flex:1;background:{bg};color:{fg};border:2px solid {bd};border-radius:22px;padding:26px 28px;display:flex;flex-direction:column;gap:12px">
<span style="font-weight:800;font-size:21px;letter-spacing:0.14em;color:{lab}">{label}</span>
<span style="{SERIF}font-weight:800;font-size:46px;line-height:1.1">{q}</span>
<span style="font-size:26px;line-height:1.35;opacity:0.9">{note}</span>
<div lang="ar" dir="rtl" style="{AR}font-weight:600;font-size:25px;line-height:1.5;text-align:right;opacity:0.9">{a}</div></div>'''
s2 = f'''
{h("People comment when the question is <i style='color:" + MAROON + "'>easy to answer.</i>", 64)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">A comment is a customer talking to you. Most captions end with a question nobody can answer fast, so people scroll on. Compare:</div>
<div style="display:flex;gap:22px;align-items:stretch">
{qcard("HARD TO ANSWER", "“Thoughts?”", "Thoughts about what? People have to think, write a sentence and risk sounding silly.", "داير يفكر ويكتب جملة كاملة؟ بيمشي")}
{qcard("EASY TO ANSWER", "“Karak or coffee?”", "One word. Three seconds. Everyone has an opinion.", "كلمة واحدة، تلاتة ثواني، وأي زول عندو رأي", True)}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:22px 28px;font-size:30px;font-weight:700;line-height:1.35">The rule: if your thumb can't answer it in <span style="color:{MAROON}">3 seconds</span>, change the question.</div>
'''
page(2, "WHAT IT IS", s2)

# 3 REAL-LIFE EXAMPLE — post mock-up with comments
def cm(name, txt, col):
    return f'<div style="display:flex;gap:10px;align-items:flex-start"><span style="width:34px;height:34px;border-radius:50%;background:{col};flex:none"></span><span style="font-size:20px;line-height:1.3"><b>{name}</b> {txt}</span></div>'
phone = f'''<div style="width:400px;flex:none;background:#fff;border:3px solid {INK};border-radius:44px;padding:22px 20px 24px;box-sizing:border-box;box-shadow:12px 12px 0 {RULE};display:flex;flex-direction:column;gap:12px">
<div style="display:flex;align-items:center;gap:12px;padding:0 4px"><span style="width:44px;height:44px;border-radius:50%;background:{GOLD}"></span><span style="font-size:22px;font-weight:800">corner.cafe</span></div>
<div style="height:150px;border-radius:16px;display:flex;overflow:hidden"><div style="flex:1;background:#C89B6D;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800;font-size:26px">KARAK</div><div style="flex:1;background:#5A3A2A;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800;font-size:26px">COFFEE</div></div>
<div style="font-size:21px;line-height:1.3;padding:0 4px"><b>corner.cafe</b> Cold morning. Karak or coffee? One word only.</div>
<div style="font-size:18px;color:{MUTED};padding:0 4px">View all 46 comments</div>
<div style="display:flex;flex-direction:column;gap:10px;padding:0 4px">
{cm("sara.k", "karak. always.", "#D7B98E")}
{cm("omar_91", "coffee, no debate", "#9FB3A8")}
{cm("lina.dxb", "karak! where are you?", "#C9A0A8")}
</div></div>'''
def step(day, en, a):
    return f'<div style="display:flex;flex-direction:column;gap:4px"><span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">{day}</span><span style="font-size:30px;font-weight:600;line-height:1.3">{en}</span>{ar(a, 27, 600, MUTED)}</div>'
s3 = f'''
{h("You've answered one of these <i style='color:" + MAROON + "'>without thinking.</i>", 62)}
<div style="display:flex;gap:40px;align-items:center">
{phone}
<div style="flex:1;display:flex;flex-direction:column;gap:26px">
{step("WHAT YOU SAW", "Two drinks and one easy question.", "شفت صورتين وسؤال ساهل")}
{step("WHAT YOU DID", "Typed “karak” before you even decided to comment.", "كتبت «كرك» طوالي")}
{step("WHAT IT STARTED", "A reply, a chat and maybe a visit.", "رد، ونسة، ويمكن زيارة")}
</div>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4"><b>The business side (example):</b> a café posts its new menu with “New menu! Thoughts?” and gets 2 comments. Same photo, new caption: “Karak or coffee? One word.” 46 comments, and 9 people ask where the café is.</div>
'''
page(3, "REAL-LIFE EXAMPLE", s3)

# 4 + 5 question types
def qtype(n, name, ex, biz, a):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:22px 28px">{num(n)}
<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:34px;font-weight:800">{name}</span>
<span style="font-size:27px;line-height:1.35"><b style="color:{GOLD}">Everyday:</b> {ex}</span>
<span style="font-size:27px;line-height:1.35"><b style="color:{MAROON}">Your shop:</b> {biz}</span>{ar(a, 26, 600, MAROON)}</div></div>'''
s4 = f'''
{h("5 questions people <i style='color:" + MAROON + "'>actually</i> answer", 68)}
<div style="font-size:28px;color:{MUTED};line-height:1.4">Pick one per post. Part 1:</div>
<div style="display:flex;flex-direction:column;gap:16px">
{qtype(1, "This or that", "“Beach or mountains?”", "Perfume shop: “Oud or fresh? Pick one.”", "ده ولا داك؟ عود ولا فريش؟")}
{qtype(2, "Pick a number", "“Which outfit, 1, 2 or 3?”", "Abaya store: “Which colour should we restock, 1, 2 or 3?”", "اختار رقم: 1 ولا 2 ولا 3؟")}
{qtype(3, "Finish the sentence", "“The best part of Friday is…”", "Salon: “The one hair problem I'm tired of is…”", "كمّل الجملة: أكتر حاجة بتزعجني في شعري…")}
</div>
'''
page(4, "QUESTION TYPES · 1", s4)

s5 = f'''
{h("5 questions people <i style='color:" + MAROON + "'>actually</i> answer", 68)}
<div style="font-size:28px;color:{MUTED};line-height:1.4">Part 2:</div>
<div style="display:flex;flex-direction:column;gap:16px">
{qtype(4, "Your first / your favourite", "“What was your first phone?”", "Restaurant: “What's the first dish you always order here?”", "شنو أول حاجة بتطلبها دايماً؟")}
{qtype(5, "Help us decide", "A friend asking: “Should I get the black one or the white one?”", "Café: “Next week's special: pistachio or saffron cake? You choose, we bake it.”", "انتو اختاروا ونحن بنعمل")}
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:22px;padding:24px 30px;font-size:29px;font-weight:600;line-height:1.4">Type 5 is the strongest: when you really do what they voted for, people come back to see the result.</div>
'''
page(5, "QUESTION TYPES · 2", s5)

# 6 caption anatomy + copy-ready caption
def part(tag, txt, a):
    return f'''<div style="display:flex;gap:22px;align-items:stretch;padding:18px 0;border-top:2px solid {RULE}">
<span style="width:170px;flex:none;font-weight:800;font-size:21px;letter-spacing:0.14em;color:{GOLD};padding-top:6px">{tag}</span>
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:30px;font-weight:600;line-height:1.35">{txt}</span>{ar(a, 26, 600, MUTED)}</div></div>'''
s6 = f'''
{h("Where the question goes: <i style='color:" + MAROON + "'>the last line</i>", 64)}
<div style="font-size:26px;font-weight:700;color:{MUTED}">Copy-ready caption: an abaya store</div>
<div style="display:flex;flex-direction:column;border-bottom:2px solid {RULE}">
{part("LINE 1 · HOOK", "3 new winter colours just landed.", "تلاتة ألوان شتوية جديدة وصلت")}
{part("MIDDLE · VALUE", "Soft crepe, light for the day, warm enough for the evening. Sizes 52 to 60.", "قماش ناعم، خفيف بالنهار ودافي بالليل")}
{part("LAST LINE · ONE QUESTION", "Sand, olive or navy? Tell us which one you'd wear first.", "رملي، زيتي ولا كحلي؟ قولي لينا حتلبسي ياتو أول")}
</div>
<div style="background:{PAPER};border:2px solid {RULE};border-radius:20px;padding:20px 28px;font-size:28px;font-weight:600;line-height:1.4">Put the same question on the photo or the first frame too. Some people read the picture, not the caption.</div>
'''
page(6, "CAPTION ANATOMY", s6)

# 7 reply: comments into chats
chat = f'''<div style="display:flex;flex-direction:column;gap:12px;background:#ECE3D3;border-radius:22px;padding:22px 24px">
<div style="align-self:flex-start;max-width:82%;background:#fff;border-radius:16px 16px 16px 4px;padding:12px 18px;font-size:26px;font-weight:600"><b>noor.m</b> olive!! is it available in 56?</div>
<div style="align-self:flex-end;max-width:82%;background:{MAROON};color:{CREAM};border-radius:16px 16px 4px 16px;padding:12px 18px;font-size:26px;font-weight:600;line-height:1.35">Olive is our favourite too! Yes, 56 is in stock. Sent you the price in DM.</div>
<div style="align-self:flex-start;max-width:82%;background:#fff;border-radius:16px 16px 16px 4px;padding:12px 18px;font-size:26px;font-weight:600">just replied, thank you!</div>
</div>'''
s7 = f'''
{h("A comment is an <i style='color:" + MAROON + "'>open door.</i>", 70)}
<div style="font-size:30px;color:{MUTED};line-height:1.4">Asking is half the job. Replying is where the sales come from.</div>
{ar("الكومنت باب فاتح، أدخل منو بالرد.", 30, 700, MAROON)}
{chat}
{rule3([("Reply to every comment, the same day", "A question nobody answers teaches people not to comment next time"), ("Reply with more than an emoji", "Answer, then add one small question or a next step"), ("Price or size questions? Answer, then move to DM", "The public reply shows you're active, the DM closes the sale")])}
'''
page(7, "AFTER THEY COMMENT", s7)

# 8 mistakes
def mis(t, fix):
    x = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    return f'<div style="display:flex;gap:22px;align-items:flex-start;padding:22px 0;border-bottom:2px solid {RULE}">{x}<div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:35px;font-weight:800;line-height:1.2">{t}</span><span style="font-size:29px;color:{MUTED};line-height:1.35"><b style="color:{GOLD}">Fix:</b> {fix}</span></div></div>'
s8 = f'''
{h("4 mistakes that kill the comments", 66)}
<div style="display:flex;flex-direction:column">
{mis("Ending with “Thoughts?” or “Agree?”", "ask something they can answer in one word")}
{mis("Asking three questions in one caption", "one question, at the end")}
{mis("Questions only you care about", "“Do you like our new logo?” → “Which flavour should we bring back?”")}
{mis("“Comment YES! Tag 10 friends!” on every post", "it feels like a trick; ask a real question instead")}
</div>
{ar("سؤال واحد، ساهل، في الآخر. وبعداك رد على الكل.", 34, 700, MAROON)}
'''
page(8, "AVOID THIS", s8)

# 9 checklist
def ck(t):
    b = f'<span style="width:46px;height:46px;border:3px solid {MAROON};border-radius:10px;flex:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{MAROON}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
    return f'<div style="display:flex;gap:24px;align-items:center;font-size:35px;font-weight:600;line-height:1.3">{b}<span>{t}</span></div>'
s9 = f'''
{h("Your comment checklist", 76)}
<div style="background:{PAPER};border:2px solid {RULE};border-radius:26px;padding:40px 44px;display:flex;flex-direction:column;gap:28px">
{ck("Hook in the first line")}
{ck("ONE question, on the last line")}
{ck("Answerable in 3 seconds")}
{ck("Same question on the photo")}
{ck("Reply to every comment the same day")}
{ck("Move price questions to DM")}
</div>
{ar("اعمل سكرينشوت، وجرب في البوست الجاي.", 40, 700, MAROON)}
'''
page(9, "SCREENSHOT THIS", s9)

# 10 CTA
s10 = f'''
{h('Learned something?<br><span style="font-style:italic;font-weight:700;color:' + MAROON + '">Pass it on.</span>', 104)}
<div style="display:flex;flex-direction:column;gap:22px;font-size:40px;font-weight:600">
<span>1. <b>Save</b> it before your next post</span>
<span>2. <b>Send</b> it to a friend with a shop</span>
<span>3. <b>Follow</b> for Lesson 17 tomorrow</span>
</div>
<div style="background:{MAROON};color:{CREAM};border-radius:24px;padding:34px 40px;display:flex;flex-direction:column;gap:8px">
<span style="font-size:36px;font-weight:700">What should Lesson 17 be? Tell me in the comments.</span>
<span lang="ar" dir="rtl" style="{AR}font-size:34px;font-weight:600;text-align:right">الدرس الجاي يكون عن شنو؟ كلمني في الكومنتات</span>
</div>
'''
page(10, "NEW LESSON EVERY DAY", s10, last=True)
print("ok")

# ---- UNIFIED SERIES COVER (same layout every lesson; only the fields below change)
COVER = dict(num="16", topic="Captions That Get Comments", tag="COPYWRITING", hook="Stop ending with “Thoughts?”",
             ar_topic="أسئلة الكابشن", ar_hook="بطّل تختم بي «رأيكم؟»")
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
