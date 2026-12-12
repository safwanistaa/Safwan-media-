import sys, pathlib
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
N = 7
INK="#15171C"; BG="#F5F3EE"; VIO="#4B2FE0"; LIME="#D3F24B"; CORAL="#FF5C39"; MUT="#6A6A70"
AR="font-family:'IBM Plex Sans Arabic',sans-serif;font-weight:600;"
MAG='<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg>'
ARROW='<svg aria-hidden="true" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>'

def ar(text, size=38, color=INK, extra=""):
    return f'<p lang="ar" dir="rtl" style="{AR}margin:0;font-size:{size}px;line-height:1.55;text-align:right;color:{color};{extra}">{text}</p>'

def page(i, query, body, last=False):
    cue = (f'<span style="display:flex;align-items:center;gap:12px;padding:14px 26px;border-radius:99px;background:{INK};color:#fff;font-size:24px;font-weight:700">Next result {ARROW}</span>'
           if not last else f'<span style="font-family:\'DM Mono\',monospace;font-size:22px;color:{MUT}">— end of results —</span>')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Year in search {i:02d}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width:1080px;height:1350px;box-sizing:border-box;padding:64px 72px 56px;background:{BG};background-image:radial-gradient(#DAD6CC 1.6px,transparent 1.6px);background-size:36px 36px;display:flex;flex-direction:column;font-family:Figtree,Inter,sans-serif;color:{INK}">
<div style="display:flex;align-items:center;gap:22px">
<div style="flex:1;display:flex;align-items:center;gap:20px;padding:22px 30px;background:#fff;border:3px solid {INK};border-radius:99px;box-shadow:6px 6px 0 {INK}">
{MAG % INK}<span style="font-size:32px;font-weight:600;white-space:nowrap;overflow:hidden">{query}<span style="color:{VIO}">|</span></span>
</div>
<span style="font-family:'DM Mono',monospace;font-size:24px;font-weight:500;padding:14px 18px;border-radius:14px;background:{LIME};border:3px solid {INK}">{i:02d}/{N:02d}</span>
</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:26px;padding:30px 0">
{body}
</div>
<div style="display:flex;justify-content:space-between;align-items:center">
<span style="font-size:24px;font-weight:700">@safwanistaa</span>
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

def card(inner, bg="#fff", pad="36px 40px", extra=""):
    return f'<div style="background:{bg};border:3px solid {INK};border-radius:28px;box-shadow:8px 8px 0 {INK};padding:{pad};{extra}">{inner}</div>'

tag = lambda t, bg=LIME, fg=INK: f'<span style="align-self:flex-start;font-family:\'DM Mono\',monospace;font-size:22px;font-weight:500;padding:8px 16px;border-radius:10px;background:{bg};color:{fg};border:2px solid {INK}">{t}</span>'

slides = []
# 1 cover
slides.append(page(1, "safwan year in search 2026", f'''
{tag("YEAR IN SEARCH · 2026")}
<h1 style="margin:0;font-size:84px;line-height:1.02;font-weight:900;letter-spacing:-0.02em">The UAE's #4 search of 2026 was <span style="background:{LIME};padding:0 12px">"67"</span>.<br>Mine were <span style="color:{CORAL}">worse.</span></h1>
{ar("ناس الإمارات بحثوا عن 67… بحثي أنا أسوأ من كده", 40)}
{card(f"""<div style="display:flex;gap:34px;align-items:center">
<img src="photo.jpg" style="width:250px;height:300px;object-fit:cover;object-position:50% 18%;border-radius:20px;border:3px solid {INK}">
<div style="display:flex;flex-direction:column;gap:12px">
<span style="font-family:'DM Mono',monospace;font-size:22px;color:{VIO};font-weight:500">TOP RESULT</span>
<span style="font-size:54px;font-weight:900">Safwan</span>
<span style="font-size:28px;color:{MUT};font-weight:600">Searcher · Dubai · 2 AM regular</span>
<span style="font-size:28px;font-weight:700">Most searched: <span style="color:{VIO}">"karak near me"</span></span>
</div></div>""", pad="28px")}
'''))
# 2 real facts
rows = [("#1","FIFA World Cup 2026",""),("#4","the \"67\" trend","pronounced six-seven · no fixed meaning"),("#5","Flight Radar","")]
rh = "".join(f'''<div style="display:flex;gap:26px;align-items:baseline;padding:18px 0;border-bottom:2px dashed #CFCBC2">
<span style="font-family:'DM Mono',monospace;font-size:36px;font-weight:500;color:{VIO};width:80px">{a}</span>
<div style="display:flex;flex-direction:column;gap:4px"><span style="font-size:42px;font-weight:800">{b}</span>{f'<span style="font-size:26px;color:{MUT};font-weight:600">{c}</span>' if c else ''}</div></div>''' for a,b,c in rows)
slides.append(page(2, "uae year in search 2026", f'''
{tag("REAL NEWS · KHALEEJ TIMES · 10 DEC")}
{card(f"""<span style="font-size:30px;font-weight:700;color:{MUT}">Google's Year in Search 2026 — UAE</span>
{rh}
<p style="margin:22px 0 0;font-size:28px;font-weight:600">Also in the top 10: iPhone 18 Pro Max, GTA 6</p>""")}
<div style="align-self:flex-end;transform:rotate(-2deg);background:{LIME};border:3px solid {INK};padding:22px 30px;border-radius:8px;max-width:760px">
<p style="margin:0;font-size:34px;font-weight:800">Everything after this = my own search history. Leaked by me.</p>
{ar("ده الحقيقي. الباقي ده بحثي أنا… فضيحة", 34)}
</div>
'''))
# 3 what does 67 mean
slides.append(page(3, "what does 67 mean", f'''
<span style="font-size:26px;color:{MUT};font-weight:600">About 6,700,000 results (I read 0 of them)</span>
{card(f"""<span style="font-family:'DM Mono',monospace;font-size:22px;color:{VIO}">dictionary-ish.example › 67</span>
<p style="margin:10px 0 0;font-size:46px;font-weight:800;line-height:1.15">"67" — internet slang with no fixed meaning.</p>
<p style="margin:14px 0 0;font-size:30px;color:{MUT};font-weight:600">Me: okay but what does it MEAN though</p>""")}
<div style="display:flex;gap:20px">
<div style="flex:1;background:{INK};color:#fff;border-radius:24px;padding:26px 30px"><span style="font-size:72px;font-weight:900;color:{LIME}">14×</span><br><span style="font-size:28px;font-weight:600">searched it again</span></div>
<div style="flex:1;background:{CORAL};color:#fff;border-radius:24px;padding:26px 30px;border:3px solid {INK}"><span style="font-size:72px;font-weight:900">0</span><br><span style="font-size:28px;font-weight:600">times I understood it</span></div>
</div>
{card(f"""<span style="font-size:28px;font-weight:800">People also ask</span>
<div style="display:flex;justify-content:space-between;padding:16px 0;border-bottom:2px solid #E4E0D8;font-size:32px;font-weight:600"><span>Am I too old to get it?</span><span style="color:{VIO}">▾</span></div>
<div style="padding:14px 0 0;font-size:32px;font-weight:800;color:{CORAL}">Yes. Next question.</div>""", pad="26px 36px")}
{ar("بحثت عن 67 تاني وتاني… ولسه ما فهمت حاجة", 38)}
'''))
# 4 autocomplete
sugg = ["why is my salary gone on the 5th","why is my phone always on 3%","why is my karak finished already","why does my mom know everything"]
sh = "".join(f'''<div style="display:flex;align-items:center;gap:22px;padding:22px 34px;border-top:2px solid #E4E0D8">{MAG % "#9A979E"}<span style="font-size:36px;font-weight:500">why {"does" if "does" in s else "is"} my<b style="font-weight:800">{s.split(" my",1)[1]}</b></span></div>''' for s in sugg)
slides.append(page(4, "why is my", f'''
{tag("AUTOCOMPLETE KNOWS TOO MUCH", CORAL, "#fff")}
<h2 style="margin:0;font-size:68px;font-weight:900;line-height:1.05">I typed 3 words.<br>It finished my whole personality.</h2>
<div style="background:#fff;border:3px solid {INK};border-radius:28px;box-shadow:8px 8px 0 {INK};overflow:hidden">
<div style="padding:22px 34px;font-size:36px;font-weight:700;color:{VIO}">why is my|</div>{sh}
</div>
{ar("ليه القروش بتخلص بدري كده؟ حتى الكيبورد عارف", 40)}
'''))
# 5 top searches
tops = [("karak near me",100,"312×"),("how to reply to the family group without replying",64,"daily"),("is it cold enough for a jacket in Dubai",48,"Dec"),("67",40,"14×"),("how to wake up early",30,"at 2 AM")]
th = "".join(f'''<div style="display:flex;align-items:center;gap:24px;padding:16px 0;border-bottom:2px dashed #CFCBC2">
<span style="font-size:54px;font-weight:900;color:{VIO};width:50px">{n}</span>
<div style="flex:1;display:flex;flex-direction:column;gap:10px"><span style="font-size:33px;font-weight:700;line-height:1.2">{q}</span>
<div style="height:14px;border-radius:7px;background:#ECE9E2"><div style="width:{w}%;height:14px;border-radius:7px;background:{LIME if n%2 else CORAL};border:2px solid {INK};box-sizing:border-box"></div></div></div>
<span style="font-family:'DM Mono',monospace;font-size:24px;color:{MUT};width:120px;text-align:right">{c}</span></div>''' for n,(q,w,c) in enumerate(tops,1))
slides.append(page(5, "my top searches 2026", f'''
{tag("SAFWAN'S TOP 5 · 2026")}
{card(th, pad="20px 40px 30px")}
{ar("أكتر حاجات بحثت عنها السنة دي… ولا واحدة فيها شغل", 38)}
'''))
# 6 numbers
tiles = [("312",'"near me" searches',LIME,INK),("47","searches after 2 AM",VIO,"#fff"),("0","times I clicked page 2",CORAL,"#fff"),("1",'"how to be productive" tab — still open',"#fff",INK)]
tl = "".join(f'<div style="background:{b};color:{f};border:3px solid {INK};border-radius:26px;box-shadow:6px 6px 0 {INK};padding:30px 32px;display:flex;flex-direction:column;gap:6px"><span style="font-size:110px;font-weight:900;line-height:1">{n}</span><span style="font-size:30px;font-weight:700;line-height:1.2">{t}</span></div>' for n,t,b,f in tiles)
slides.append(page(6, "safwan 2026 in numbers", f'''
<h2 style="margin:0;font-size:72px;font-weight:900;line-height:1.05">My year in numbers.<br><span style="color:{MUT};font-size:40px;font-weight:700">No cap, the algorithm saw everything.</span></h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">{tl}</div>
{ar("الصفحة التانية دي زول ما مشى ليها", 40)}
'''))
# 7 poll
opts = [("A",'something "near me"'),("B",'"is it Friday yet"'),("C",'"67" (no judgment… ok, some)'),("D",'"how to save money" (still searching)')]
oh = "".join(f'<div style="display:flex;align-items:center;gap:24px;background:#fff;border:3px solid {INK};border-radius:22px;padding:22px 28px;box-shadow:5px 5px 0 {INK}"><span style="width:64px;height:64px;border-radius:16px;background:{LIME if k in "AC" else VIO};color:{INK if k in "AC" else "#fff"};display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:900;border:2px solid {INK}">{k}</span><span style="font-size:36px;font-weight:700">{t}</span></div>' for k,t in opts)
slides.append(page(7, "your #1 search of 2026", f'''
{tag("YOUR TURN", VIO, "#fff")}
<h2 style="margin:0;font-size:76px;font-weight:900;line-height:1.05">What was YOUR #1 search of 2026? Be honest.</h2>
<div style="display:flex;flex-direction:column;gap:18px">{oh}</div>
{ar("قولوا الصاح: أكتر حاجة بحثتوا عنها السنة دي شنو؟ اكتبوا الحرف في الكومنتات", 38)}
''', last=True))
for i,s in enumerate(slides,1):
    (out/f"Slide{i:02d}.dc.html").write_text(s, encoding="utf-8")
print("built", len(slides))
