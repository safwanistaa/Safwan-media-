import sys
from pathlib import Path
out = Path(sys.argv[1])
N = 6
BG, CARD, CARD2, LINE = "#101215", "#1B1E23", "#24282F", "#2E333B"
LIME, CORAL, LAV, TXT, MUT = "#C8F53A", "#FF6B57", "#A89BFF", "#F2F4F0", "#8D949E"
AR = "font-family:'IBM Plex Sans Arabic',sans-serif"
D = "font-family:Manrope,sans-serif"

def ar(text, size=40, color=TXT, weight=600, extra=""):
    return f'<div lang="ar" dir="rtl" style="{AR};font-weight:{weight};font-size:{size}px;line-height:1.55;text-align:right;color:{color};{extra}">{text}</div>'

CHECK = f'<svg aria-hidden="true" width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{BG}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"></path></svg>'

def shell(i, body, swipe=True):
    swipe_html = (f'<span style="display:flex;align-items:center;gap:12px;font-size:24px;font-weight:700;color:{LIME}">Swipe '
                  f'<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{LIME}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"></path><path d="M13 6l6 6-6 6"></path></svg></span>') if swipe else f'<span style="font-size:24px;font-weight:700;color:{MUT}">fin.</span>'
    dots = "".join(f'<span style="width:{36 if k==i else 12}px;height:12px;border-radius:6px;background:{LIME if k==i else LINE}"></span>' for k in range(1, N+1))
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Goals 2026 slide {i}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width:1080px;height:1350px;box-sizing:border-box;padding:64px 72px 56px;background:{BG};display:flex;flex-direction:column;font-family:Inter,sans-serif;color:{TXT};position:relative;overflow:hidden">
<div style="position:absolute;right:-220px;top:-220px;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle,rgba(200,245,58,0.13),rgba(200,245,58,0) 70%)"></div>
<div style="display:flex;justify-content:space-between;align-items:center;position:relative">
<div style="display:flex;align-items:center;gap:14px"><span style="width:44px;height:44px;border-radius:12px;background:{LIME};display:flex;align-items:center;justify-content:center">{CHECK}</span><span style="{D};font-size:36px;font-weight:800;letter-spacing:-0.02em">dun.</span><span style="font-size:22px;color:{MUT};font-weight:500;margin-left:6px">/ Goals 2026</span></div>
<span style="{D};font-size:24px;font-weight:700;color:{MUT};letter-spacing:0.08em">{i:02d} / {N:02d}</span>
</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;position:relative">
{body}
</div>
<div style="display:flex;justify-content:space-between;align-items:center;position:relative;padding-top:24px;border-top:1px solid {LINE}">
<span style="font-size:24px;font-weight:600;color:{MUT}">@safwanistaa</span>
<div style="display:flex;gap:8px;align-items:center">{dots}</div>
{swipe_html}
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

def pill(t, bg, fg=BG):
    return f'<span style="display:inline-block;padding:8px 18px;border-radius:999px;background:{bg};color:{fg};font-size:22px;font-weight:700;letter-spacing:0.04em">{t}</span>'

slides = []

# 1 cover
slides.append(f'''
<div style="display:flex;gap:28px;align-items:stretch">
<div style="width:330px;height:420px;border-radius:28px;overflow:hidden;border:3px solid {LIME};flex-shrink:0"><img src="photo.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 18%"></div>
<div style="flex:1;background:{CARD};border-radius:28px;padding:34px 36px;display:flex;flex-direction:column;gap:18px">
<span style="font-size:22px;font-weight:700;letter-spacing:0.14em;color:{MUT}">PROJECT OWNER</span>
<span style="{D};font-size:46px;font-weight:800">Safwan</span>
<div style="display:flex;flex-direction:column;gap:12px;margin-top:6px">
<div style="display:flex;justify-content:space-between;font-size:26px"><span style="color:{MUT}">Goals</span><span style="font-weight:700">12</span></div>
<div style="display:flex;justify-content:space-between;font-size:26px"><span style="color:{MUT}">Done</span><span style="font-weight:700;color:{CORAL}">1</span></div>
<div style="display:flex;justify-content:space-between;font-size:26px"><span style="color:{MUT}">Due</span><span style="font-weight:700">31 Dec</span></div>
</div>
<div style="margin-top:auto">{pill("STATUS: OPTIMISTIC", LAV)}</div>
</div>
</div>
<div style="margin-top:56px;{D};font-weight:800;font-size:84px;line-height:1.02;letter-spacing:-0.03em">December has 31 days.<br><span style="color:{LIME}">Calling it now:</span> I'm finishing all 12 goals.</div>
<div style="margin-top:28px">{ar("فضل شهر واحد في ٢٠٢٦… وحأخلص كل أهدافي فيه، صاح؟", 42)}</div>
''')

# 2 progress
rows = [("Gym 3x a week", 0, "starting next Monday", CORAL),
        ("Read 12 books", 8, "bought them tho", LAV),
        ("Learn a new language", 3, "streak: 0", LAV),
        ("Sleep before 12", 0, "lol", CORAL),
        ("Save money", 5, "loading…", LAV),
        ("Drink water", 100, "did it. once.", LIME)]
rh = ""
for name, p, note, col in rows:
    done = p == 100
    box = (f'<span style="width:40px;height:40px;border-radius:10px;background:{LIME};display:flex;align-items:center;justify-content:center;flex-shrink:0">{CHECK}</span>' if done
           else f'<span style="width:40px;height:40px;border-radius:10px;border:3px solid {LINE};box-sizing:border-box;flex-shrink:0"></span>')
    rh += f'''<div style="display:flex;align-items:center;gap:22px;background:{CARD};border-radius:20px;padding:22px 28px">
{box}
<div style="flex:1;display:flex;flex-direction:column;gap:10px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:32px;font-weight:700">{name}</span><span style="font-size:22px;color:{MUT};font-style:italic">{note}</span></div>
<div style="height:10px;border-radius:5px;background:{CARD2}"><div style="width:{max(p,1.5)}%;height:100%;border-radius:5px;background:{col}"></div></div>
</div>
<span style="{D};width:110px;text-align:right;font-size:32px;font-weight:800;color:{col}">{p}%</span>
</div>'''
slides.append(f'''
<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:30px">
<div><div style="font-size:24px;font-weight:700;letter-spacing:0.14em;color:{MUT}">PROGRESS SO FAR</div><div style="{D};font-size:110px;font-weight:800;letter-spacing:-0.04em;line-height:1">1<span style="color:{MUT}">/12</span></div></div>
{pill("8% COMPLETE", CORAL)}
</div>
<div style="display:flex;flex-direction:column;gap:14px">{rh}</div>
<div style="margin-top:28px">{ar("لحدي هسي اتعملت حاجة واحدة بس… شربت موية. مرة.", 40)}</div>
''')

# 3 plan
weeks = [("WEEK 1", "Gym + all 12 books + a new language", LIME),
         ("WEEK 2", "Become a morning person", LAV),
         ("WEEK 3", "Save money (after the long weekend)", LAV),
         ("WEEK 4", "Glow up. Rest. I earned it.", CORAL)]
wh = ""
for w, t, c in weeks:
    wh += f'''<div style="display:flex;gap:24px;align-items:center;background:{CARD};border-radius:22px;padding:28px 30px;border-left:8px solid {c}">
<span style="{D};font-size:24px;font-weight:800;letter-spacing:0.1em;color:{c};width:120px;flex-shrink:0">{w}</span>
<span style="font-size:36px;font-weight:700;line-height:1.2;flex:1">{t}</span>
{pill("PLANNED", CARD2, MUT)}
</div>'''
slides.append(f'''
<div style="font-size:24px;font-weight:700;letter-spacing:0.14em;color:{MUT}">SPRINT · 1–31 DEC</div>
<div style="{D};font-size:78px;font-weight:800;letter-spacing:-0.03em;line-height:1.05;margin:14px 0 36px">The plan: a whole year<br>in <span style="color:{LIME}">31 days.</span></div>
<div style="display:flex;flex-direction:column;gap:16px">{wh}</div>
<div style="margin-top:30px;font-size:30px;font-weight:600;color:{MUT}">it's giving main character. no cap.</div>
<div style="margin-top:8px">{ar("الخطة: سنة كاملة في ٣١ يوم. ساهلة… صاح؟", 42)}</div>
''')

# 4 calendar  (Dec 2026: 1 Dec = Tuesday, Mon-first grid)
cells = [""] + [str(d) for d in range(1, 32)]
while len(cells) % 7: cells.append("")
ch = "".join(f'<span style="font-size:22px;font-weight:700;color:{MUT};text-align:center">{d}</span>' for d in ["MON","TUE","WED","THU","FRI","SAT","SUN"])
for idx, d in enumerate(cells):
    col = idx % 7
    if not d:
        ch += '<span></span>'; continue
    n = int(d)
    if n in (2, 3): bg, fg, lab = CORAL, BG, "holiday"
    elif n == 31: bg, fg, lab = LAV, BG, "NYE"
    elif n in (9, 16, 23, 30): bg, fg, lab = LIME, BG, "free"
    elif col >= 5: bg, fg, lab = CARD2, MUT, "rest"
    else: bg, fg, lab = CARD, TXT, "work"
    ch += f'<div style="height:104px;border-radius:16px;background:{bg};color:{fg};padding:12px 14px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between"><span style="{D};font-size:32px;font-weight:800">{n}</span><span style="font-size:18px;font-weight:600;opacity:0.85">{lab}</span></div>'
leg = "".join(f'<span style="display:flex;align-items:center;gap:10px;font-size:22px;color:{MUT}"><span style="width:20px;height:20px;border-radius:6px;background:{c}"></span>{t}</span>' for c, t in [(CORAL,"Eid Al Etihad long weekend"),(CARD2,"weekend = “next week”"),(LIME,"actually free evenings")])
slides.append(f'''
<div style="font-size:24px;font-weight:700;letter-spacing:0.14em;color:{MUT}">RISK CHECK · DECEMBER 2026</div>
<div style="{D};font-size:66px;font-weight:800;letter-spacing:-0.03em;line-height:1.05;margin:14px 0 30px">Free time I'll <span style="color:{LIME}">actually</span> have: maybe 4 evenings.</div>
<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:10px">{ch}</div>
<div style="display:flex;gap:28px;flex-wrap:wrap;margin-top:22px">{leg}</div>
<div style="margin-top:24px">{ar("فاضي فعلاً؟ يمكن ٤ أمسيات… والقال ١٢ هدف", 42)}</div>
''')

# 5 predicted notifications
notes = [("dun.", "“Gym 3x a week” moved to 2027", "11:59 PM"),
         ("dun.", "“Read 12 books” moved to 2027", "11:59 PM"),
         ("dun.", "“Sleep before 12” moved to 2027", "11:59 PM"),
         ("dun.", "+8 more goals moved to 2027", "11:59 PM"),
         ("Mom", "so what did you do this year?", "now")]
nh = ""
for app, t, tm in notes:
    is_mom = app == "Mom"
    icon = (f'<span style="width:58px;height:58px;border-radius:16px;background:{LAV};display:flex;align-items:center;justify-content:center;{D};font-weight:800;font-size:28px;color:{BG}">M</span>' if is_mom
            else f'<span style="width:58px;height:58px;border-radius:16px;background:{LIME};display:flex;align-items:center;justify-content:center">{CHECK}</span>')
    nh += f'''<div style="display:flex;gap:22px;align-items:center;background:rgba(255,255,255,0.07);border:1px solid {LINE};border-radius:26px;padding:24px 28px">
{icon}
<div style="flex:1;display:flex;flex-direction:column;gap:4px"><div style="display:flex;justify-content:space-between"><span style="font-size:24px;font-weight:700;color:{MUT}">{app}</span><span style="font-size:22px;color:{MUT}">{tm}</span></div><span style="font-size:32px;font-weight:600;line-height:1.25">{t}</span></div>
</div>'''
slides.append(f'''
<div style="text-align:center">{pill("MY PREDICTION", CORAL)}</div>
<div style="text-align:center;{D};font-size:150px;font-weight:300;letter-spacing:-0.04em;line-height:1;margin-top:20px">11:59</div>
<div style="text-align:center;font-size:30px;font-weight:600;color:{MUT};margin:8px 0 28px">Thursday, 31 December 2026 · calling it now</div>
<div style="display:flex;flex-direction:column;gap:14px">{nh}</div>
<div style="margin-top:28px">{ar("توقّعي: يوم ٣١ ديسمبر كل الأهداف حتتنقل ٢٠٢٧ تاني", 42)}</div>
''')

# 6 poll
opts = [("A", "All of them (cap)", ""), ("B", "1–2, like me", "me fr"), ("C", "Wait… I had goals?", "")]
oh = ""
for l, t, tag in opts:
    hl = l == "B"
    oh += f'''<div style="display:flex;align-items:center;gap:26px;background:{CARD if not hl else CARD2};border:2px solid {LIME if hl else LINE};border-radius:24px;padding:30px 32px">
<span style="width:72px;height:72px;border-radius:20px;background:{LIME if hl else CARD2};color:{BG if hl else TXT};display:flex;align-items:center;justify-content:center;{D};font-size:38px;font-weight:800;flex-shrink:0">{l}</span>
<span style="font-size:42px;font-weight:700;flex:1">{t}</span>
{pill(tag.upper(), LIME) if tag else ""}
</div>'''
slides.append(f'''
<div style="display:flex;align-items:center;gap:22px;margin-bottom:30px">
<div style="width:96px;height:96px;border-radius:50%;overflow:hidden;border:3px solid {LIME}"><img src="photo.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 16%"></div>
<div><div style="font-size:26px;font-weight:700">Poll by Safwan</div><div style="font-size:22px;color:{MUT}">closes 31 Dec · be honest</div></div>
</div>
<div style="{D};font-size:76px;font-weight:800;letter-spacing:-0.03em;line-height:1.05">How many 2026 goals have you <span style="color:{LIME}">actually</span> finished?</div>
<div style="display:flex;flex-direction:column;gap:16px;margin-top:40px">{oh}</div>
<div style="margin-top:30px;font-size:32px;font-weight:600;color:{MUT}">Comment your letter. No lying in the comments.</div>
<div style="margin-top:8px">{ar("قول الصاح: كم هدف خلصتو؟ أكتب الحرف تحت", 42)}</div>
''')

for i, b in enumerate(slides, 1):
    (out / f"Slide{i:02d}.dc.html").write_text(shell(i, b, swipe=(i < N)), encoding="utf-8")
print("written", len(slides))
