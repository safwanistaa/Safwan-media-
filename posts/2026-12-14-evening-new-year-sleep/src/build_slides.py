import sys
from pathlib import Path
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
N = 7
AR = "font-family:'IBM Plex Sans Arabic',sans-serif;"
MONO = "font-family:'Azeret Mono',monospace;"
CARD = "background:rgba(255,255,255,0.06);border:2px solid rgba(255,255,255,0.12);border-radius:36px;"
MOON = '<svg width="26" height="26" viewBox="0 0 24 24" fill="#F7D774"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>'
ARROW = '<svg aria-hidden="true" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#0E0B2C" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>'

def ar(text, size=40, color="#CFC8FF", weight=600, extra=""):
    return f'<div lang="ar" dir="rtl" style="{AR}font-weight:{weight};font-size:{size}px;line-height:1.55;text-align:right;color:{color};{extra}">{text}</div>'

def page(i, body, title):
    last = i == N
    cue = ('<span style="display:flex;align-items:center;gap:12px;padding:16px 30px;border-radius:999px;background:#2A2360;color:#CFC8FF;font-size:24px;font-weight:700">Good night · end of plan</span>' if last else
           f'<span style="display:flex;align-items:center;gap:12px;padding:16px 30px;border-radius:999px;background:#A99CFF;color:#0E0B2C;font-size:24px;font-weight:800">Swipe · next night {ARROW}</span>')
    stars = ",".join(f"radial-gradient(circle at {x}% {y}%, rgba(255,255,255,{a}) 0 {r}px, transparent {r+1}px)" for x,y,a,r in
                     [(8,6,.7,2),(22,14,.5,1.5),(37,4,.6,2),(63,9,.4,1.5),(81,5,.7,2.5),(93,17,.5,1.5),(5,40,.3,1.5),(96,48,.35,2),(12,82,.3,1.5),(88,90,.3,2),(55,95,.25,1.5)])
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px 80px 64px;background:{stars},radial-gradient(ellipse at 85% 0%, #3B2C8F 0%, transparent 55%),linear-gradient(180deg,#0E0B2C 0%,#171246 60%,#221A5C 100%);display:flex;flex-direction:column;font-family:Manrope,sans-serif;color:#F3F0FF">
<div style="display:flex;justify-content:space-between;align-items:center">
<span style="display:flex;align-items:center;gap:14px;font-size:24px;font-weight:800;letter-spacing:0.16em;color:#A99CFF">{MOON} SLEEP PLAN · 2027</span>
<span style="{MONO}font-size:22px;font-weight:600;padding:10px 22px;border-radius:999px;border:2px solid rgba(169,156,255,.5);color:#CFC8FF">NIGHT {i:02d}/{N:02d}</span>
</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:30px;min-height:0">
{body}
</div>
<div style="display:flex;justify-content:space-between;align-items:center">
<span style="font-size:24px;font-weight:700;color:#9C94D6">@safwanistaa</span>
{cue}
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
    (out / f"Slide{i:02d}.dc.html").write_text(html, encoding="utf-8")

def pred(text="PREDICTED"):
    return f'<span style="align-self:flex-start;{MONO}font-size:20px;font-weight:700;letter-spacing:.12em;padding:8px 18px;border-radius:10px;background:rgba(247,215,116,.14);color:#F7D774">{text}</span>'

# 1 cover
page(1, f'''
<div style="display:flex;gap:36px;align-items:stretch">
  <div style="width:380px;height:470px;border-radius:40px;overflow:hidden;border:3px solid #A99CFF;position:relative;flex-shrink:0">
    <img src="photo.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 18%">
    <span style="position:absolute;left:18px;bottom:18px;{MONO}font-size:18px;font-weight:700;padding:8px 14px;border-radius:10px;background:#0E0B2CDD;color:#F7D774">PLANNING MODE</span>
  </div>
  <div style="display:flex;flex-direction:column;justify-content:center;gap:18px">
    <span style="{MONO}font-size:22px;color:#9C94D6;letter-spacing:.08em">FRI 1 → SUN 3 JAN</span>
    <span style="font-size:150px;font-weight:800;line-height:.9;color:#F7D774">72h</span>
    <span style="font-size:30px;font-weight:700;color:#CFC8FF;line-height:1.3">sleep target<br>(ambitious, I know)</span>
  </div>
</div>
<div style="font-size:64px;font-weight:800;line-height:1.08;letter-spacing:-.01em">1 Jan 2027 is a public holiday. Calling it now: I'm sleeping through all of it.</div>
{ar("الجمعة ١ يناير إجازة رسمية… ومن هسي قررت: حأنوم التلاتة أيام كلها", 42)}
''', "Cover")

# 2 real news
page(2, f'''
<div style="{CARD}padding:48px 52px;display:flex;flex-direction:column;gap:26px">
  <span style="align-self:flex-start;{MONO}font-size:20px;font-weight:700;letter-spacing:.12em;padding:8px 18px;border-radius:10px;background:rgba(110,231,200,.16);color:#6EE7C8">REAL NEWS · CONFIRMED</span>
  <div style="font-size:52px;font-weight:800;line-height:1.12">Friday 1 January 2027 = public holiday</div>
  <div style="display:flex;flex-direction:column;gap:18px;font-size:34px;font-weight:600;line-height:1.35;color:#DCD7FF">
    <div>· Federal government + private sector</div>
    <div>· Sat–Sun weekend? 3 days off, Fri 1–Sun 3 Jan</div>
    <div>· Federal staff back Monday 4 Jan</div>
  </div>
  <div style="{MONO}font-size:20px;color:#8D86C4">per FAHR + MOHRE announcement, reported 13 Dec</div>
</div>
<div style="align-self:flex-start;padding:22px 30px;border-radius:22px;background:#F7D774;color:#0E0B2C;font-size:34px;font-weight:800;transform:rotate(-2deg)">everything after this = my predictions</div>
{ar("الخبر صاح ١٠٠٪ · الباقي كلو توقعاتي", 40)}
''', "Real news")

# 3 alarms
def alarm(day, time, label, on):
    knob = ("#6EE7C8", "flex-end") if on else ("#4A437F", "flex-start")
    op = "1" if on else ".55"
    return f'''<div style="{CARD}padding:18px 36px;display:flex;justify-content:space-between;align-items:center;opacity:{op}">
  <div style="display:flex;flex-direction:column;gap:4px"><span style="{MONO}font-size:50px;font-weight:600">{time}</span><span style="font-size:26px;font-weight:700;color:#B8B1EE">{day} · {label}</span></div>
  <div style="width:110px;height:60px;border-radius:999px;background:{knob[0]};display:flex;justify-content:{knob[1]};align-items:center;padding:6px;box-sizing:border-box"><div style="width:48px;height:48px;border-radius:50%;background:#fff"></div></div>
</div>'''
page(3, f'''
{pred("PREDICTED · ALARMS")}
<div style="font-size:56px;font-weight:800;line-height:1.1">The alarm app, 1–3 Jan:</div>
{alarm("Fri 1 Jan","7:00","OFF. respectfully.",False)}
{alarm("Sat 2 Jan","7:00","OFF. no cap.",False)}
{alarm("Sun 3 Jan","7:00","OFF. it's giving hibernation",False)}
{alarm("Mon 4 Jan","6:30","snoozed 9× (\"5 more min\")",True)}
{ar("المنبه حيكون مقفول من الجمعة للأحد… والإتنين حأقول «خمسة دقايق بس» تسعة مرات", 38)}
''', "Alarms")

# 4 hypnogram
bars = [(0,40,"#A99CFF"),(40,30,"#6E5FE0"),(70,25,"#A99CFF"),(95,35,"#3D2FB0"),(130,20,"#A99CFF"),(150,40,"#6E5FE0"),(190,30,"#3D2FB0")]
levels = {"#A99CFF":0, "#6E5FE0":1, "#3D2FB0":2}
segs = "".join(f'<div style="position:absolute;left:{x*3.9}px;width:{w*3.9-6}px;top:{levels[c]*70+10}px;height:60px;border-radius:14px;background:{c}"></div>' for x,w,c in bars)
page(4, f'''
{pred("PREDICTED · THU 31 DEC NIGHT")}
<div style="display:flex;gap:24px">
  <div style="{CARD}flex:1;padding:28px 32px;display:flex;flex-direction:column;gap:6px"><span style="font-size:24px;font-weight:700;color:#9C94D6">PLANNED BEDTIME</span><span style="{MONO}font-size:64px;font-weight:600;color:#6EE7C8">10:00 PM</span></div>
  <div style="{CARD}flex:1;padding:28px 32px;display:flex;flex-direction:column;gap:6px"><span style="font-size:24px;font-weight:700;color:#9C94D6">ACTUAL (my guess)</span><span style="{MONO}font-size:64px;font-weight:600;color:#FF8A7A">3:12 AM</span></div>
</div>
<div style="{CARD}padding:34px 36px;display:flex;flex-direction:column;gap:18px">
  <div style="display:flex;justify-content:space-between;font-size:24px;font-weight:700;color:#9C94D6"><span>AWAKE · LIGHT · DEEP</span><span>sleep score: 41</span></div>
  <div style="position:relative;height:220px">{segs}</div>
  <div style="font-size:32px;font-weight:700;color:#DCD7FF;line-height:1.35">Reason: watching every fireworks video in the group chat. Twice.</div>
</div>
{ar("قلت حأنوم بدري… بس عارف نفسي، حأنوم ٣ الفجر عادي", 40)}
''', "Bedtime")

# 5 weekend stats
def tile(num, label, color):
    return f'<div style="{CARD}padding:30px 32px;display:flex;flex-direction:column;gap:8px"><span style="font-size:84px;font-weight:800;line-height:1;color:{color}">{num}</span><span style="font-size:28px;font-weight:700;color:#DCD7FF;line-height:1.3">{label}</span></div>'
page(5, f'''
{pred("PREDICTED · WEEKEND REPORT")}
<div style="font-size:56px;font-weight:800;line-height:1.1">My 3-day stats, calling it now:</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px">
  {tile("31h","sleep (new personal best)","#A99CFF")}
  {tile("212","steps · all bed → fridge","#6EE7C8")}
  {tile("6","karak, delivered to bed-ish","#F7D774")}
  {tile("4 / 0","plans made in group chat / plans done","#FF8A7A")}
</div>
{ar("تلاتة أيام نوم وكرك… والخطط كلها حتفضل في القروب بس", 40)}
''', "Stats")

# 6 sunday night
page(6, f'''
{pred("PREDICTED · SUN 3 JAN, 11:47 PM")}
<div style="{CARD}padding:30px 36px;display:flex;gap:22px;align-items:center">
  <div style="width:72px;height:72px;border-radius:20px;background:#A99CFF;display:flex;align-items:center;justify-content:center;flex-shrink:0">{MOON.replace('#F7D774','#0E0B2C').replace('26','40')}</div>
  <div style="display:flex;flex-direction:column;gap:4px"><span style="font-size:24px;font-weight:700;color:#9C94D6">SLEEP APP · now</span><span style="font-size:36px;font-weight:800;line-height:1.25">Bedtime! Work tomorrow.<br>Current sleepiness: 0%</span></div>
</div>
<div style="font-size:60px;font-weight:800;line-height:1.1">Slept 31 hours in 3 days. Now I can't sleep at all.</div>
<div style="align-self:flex-start;max-width:820px;padding:28px 36px;border-radius:36px 36px 36px 10px;background:#2A2360;display:flex;flex-direction:column;gap:8px">
  <span style="font-size:22px;font-weight:800;letter-spacing:.12em;color:#F7D774">MOM</span>
  <span style="font-size:36px;font-weight:700;line-height:1.3">you slept through the whole new year?</span>
</div>
{ar("الأحد بالليل حأكون صاحي للصباح… خلاص ما فضل لي نوم تاني", 40)}
''', "Sunday night")

# 7 poll
def opt(letter, en, a):
    return f'''<div style="{CARD}padding:22px 30px;display:flex;align-items:center;gap:24px">
<span style="width:64px;height:64px;border-radius:18px;background:#A99CFF;color:#0E0B2C;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:800;flex-shrink:0">{letter}</span>
<div style="flex:1;display:flex;justify-content:space-between;align-items:center;gap:20px"><span style="font-size:34px;font-weight:800">{en}</span>{ar(a, 32, "#B8B1EE", 600)}</div></div>'''
page(7, f'''
<div style="font-size:60px;font-weight:800;line-height:1.1">Your long-weekend plan, fr?</div>
{opt("A","Sleep. Like me.","نوم بس، زيي")}
{opt("B","Quick trip somewhere","سفرة قصيرة")}
{opt("C","Family visits all 3 days","زيارات الأهل التلاتة أيام")}
{opt("D","Work Saturday anyway","شغال السبت عادي")}
<div style="font-size:28px;font-weight:600;color:#9C94D6;line-height:1.4">Weekend includes Saturday? Your break may look different. Check with your company.</div>
{ar("قولوا لي حتعملوا شنو في الإجازة؟", 40, "#F7D774", 700)}
''', "Poll")
print("done")
