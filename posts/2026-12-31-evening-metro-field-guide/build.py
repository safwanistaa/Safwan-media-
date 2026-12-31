"""Build .dc.html slides: field guide to NYE Metro passengers (31 Dec 2026, evening)."""
from pathlib import Path

OUT = Path(__file__).parent / "src"
OUT.mkdir(exist_ok=True)

PAPER = "#EEE4CB"
INK = "#1F2A22"
GREEN = "#2F4A3A"
RUST = "#B5532E"
MUTED = "#6E6452"
AR = "font-family:'IBM Plex Sans Arabic',sans-serif;"
MONO = "font-family:'Special Elite',monospace;"
SERIF = "font-family:'Young Serif',serif;"
TOTAL = 7

ARROW = ('<svg aria-hidden="true" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="{c}" '
         'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>')

LEAF = ('<svg aria-hidden="true" width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#EEE4CB" stroke-width="1.8" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M4 20c0-9 6-15 16-16-1 10-7 16-16 16z"/><path d="M4 20l9-9"/></svg>')


def wrap(n, body, last=False):
    swipe = (f'<span style="display:flex;align-items:center;gap:12px;padding:12px 24px;border-radius:999px;background:{GREEN};'
             f'color:{PAPER};font-family:\'Instrument Sans\',sans-serif;font-size:22px;font-weight:700">Next plate {ARROW.format(c=PAPER)}</span>')
    if last:
        swipe = (f'<span style="{MONO}font-size:22px;letter-spacing:0.12em;padding:10px 20px;border:2px dashed {RUST};color:{RUST}">'
                 'END OF FIELD NOTES</span>')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Metro field guide — slide {n}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Young+Serif&amp;family=Instrument+Sans:wght@400;500;600;700&amp;family=Special+Elite&amp;family=IBM+Plex+Sans+Arabic:wght@500;600;700&amp;display=swap">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="position:relative;width:1080px;height:1350px;box-sizing:border-box;padding:70px 80px;background:{PAPER};
background-image:radial-gradient(circle at 15% 10%, rgba(255,255,255,0.45), transparent 40%),radial-gradient(circle at 90% 95%, rgba(140,110,60,0.18), transparent 45%),repeating-linear-gradient(0deg, rgba(47,74,58,0.06) 0 1px, transparent 1px 54px);
display:flex;flex-direction:column;font-family:'Instrument Sans',sans-serif;color:{INK};overflow:hidden">
<div style="position:absolute;inset:28px;border:2px solid {GREEN};pointer-events:none"></div>
<div style="position:absolute;inset:38px;border:1px solid rgba(47,74,58,0.5);pointer-events:none"></div>
<div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:22px;border-bottom:2px solid {GREEN}">
<span style="display:flex;align-items:center;gap:14px"><span style="display:flex;width:52px;height:52px;border-radius:50%;background:{GREEN};align-items:center;justify-content:center">{LEAF}</span>
<span style="{MONO}font-size:23px;letter-spacing:0.08em;color:{GREEN}">FIELD GUIDE · DUBAI METRO · 31 DEC</span></span>
<span style="{MONO}font-size:22px;letter-spacing:0.08em;padding:8px 16px;background:{RUST};color:{PAPER}">PLATE {n:02d}/{TOTAL:02d}</span>
</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:26px;min-height:0;padding-top:18px">
{body}
</div>
<div style="display:flex;justify-content:space-between;align-items:center;padding-top:22px;border-top:1px solid rgba(47,74,58,0.45)">
<span style="font-size:22px;font-weight:600;color:{MUTED}">@safwanistaa</span>
{swipe}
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


def ar(text, size=38, color=INK, weight=600, extra=""):
    return (f'<span lang="ar" dir="rtl" style="{AR}font-weight:{weight};font-size:{size}px;line-height:1.5;'
            f'text-align:right;color:{color};{extra}">{text}</span>')


def rarity(k, label, label_ar):
    dots = "".join(
        f'<span style="width:22px;height:22px;border-radius:50%;border:2px solid {GREEN};background:{GREEN if i < k else "transparent"}"></span>'
        for i in range(5))
    return (f'<div style="display:flex;align-items:center;gap:16px"><span style="{MONO}font-size:22px;color:{MUTED};width:150px">RARITY</span>'
            f'<span style="display:flex;gap:8px">{dots}</span><span style="font-size:26px;font-weight:600">{label}</span>'
            f'<span lang="ar" dir="rtl" style="{AR}font-size:26px;font-weight:600;color:{MUTED};margin-left:8px">{label_ar}</span></div>')


def plate(n, icon, name, latin, name_ar, habitat, call_en, call_ar, beh_en, beh_ar, rk, rl, rl_ar, photo=False):
    if photo:
        art = (f'<div style="position:relative;width:300px;height:360px;flex:none;background:#fff;padding:14px;box-shadow:6px 8px 0 rgba(31,42,34,0.25);transform:rotate(-2deg)">'
               f'<img src="photo.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 18%;display:block;filter:sepia(0.15)">'
               f'<span style="position:absolute;top:-14px;left:100px;width:100px;height:30px;background:rgba(181,83,46,0.55);transform:rotate(3deg)"></span></div>')
    else:
        art = (f'<div style="width:300px;height:300px;flex:none;border-radius:50%;border:3px solid {GREEN};display:flex;align-items:center;justify-content:center;'
               f'background:rgba(255,255,255,0.35);box-shadow:inset 0 0 0 12px {PAPER}, inset 0 0 0 14px rgba(47,74,58,0.35)">{icon}</div>')
    body = f'''
<div style="display:flex;gap:44px;align-items:center">
{art}
<div style="display:flex;flex-direction:column;gap:8px;min-width:0">
<span style="{MONO}font-size:24px;color:{RUST}">SPECIMEN {n - 1:02d}</span>
<span style="{SERIF}font-size:76px;line-height:1.02;color:{GREEN}">{name}</span>
<span style="font-size:30px;font-style:italic;color:{MUTED}">{latin}</span>
{ar(name_ar, 40, RUST, 700)}
</div>
</div>
<div style="display:flex;flex-direction:column;gap:20px;padding:30px 36px;background:rgba(255,255,255,0.4);border-left:6px solid {GREEN}">
<div style="display:flex;gap:16px;align-items:baseline"><span style="{MONO}font-size:22px;color:{MUTED};width:150px;flex:none">HABITAT</span><span style="font-size:32px;font-weight:500;line-height:1.3">{habitat}</span></div>
<div style="display:flex;gap:16px;align-items:baseline"><span style="{MONO}font-size:22px;color:{MUTED};width:150px;flex:none">CALL</span>
<div style="display:flex;flex-direction:column;gap:4px;flex:1"><span style="{SERIF}font-size:44px;line-height:1.2">“{call_en}”</span>{ar(call_ar, 36)}</div></div>
<div style="display:flex;gap:16px;align-items:baseline"><span style="{MONO}font-size:22px;color:{MUTED};width:150px;flex:none">TONIGHT</span>
<div style="display:flex;flex-direction:column;gap:4px;flex:1"><span style="font-size:32px;font-weight:600;line-height:1.3">{beh_en}</span>{ar(beh_ar, 32, MUTED)}</div></div>
{rarity(rk, rl, rl_ar)}
</div>'''
    return wrap(n, body)


def svg(inner):
    return (f'<svg aria-hidden="true" width="190" height="190" viewBox="0 0 100 100" fill="none" stroke="{GREEN}" '
            f'stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>')


FIREWORK = svg("".join(f'<line x1="50" y1="50" x2="{50 + 40 * c}" y2="{50 + 40 * s}" />' for c, s in
                       [(1, 0), (0.71, 0.71), (0, 1), (-0.71, 0.71), (-1, 0), (-0.71, -0.71), (0, -1), (0.71, -0.71)])
               + f'<circle cx="50" cy="50" r="7" fill="{RUST}" stroke="{RUST}"/>'
               + "".join(f'<circle cx="{50 + 44 * c}" cy="{50 + 44 * s}" r="3" fill="{RUST}" stroke="none"/>' for c, s in
                         [(1, 0), (0, 1), (-1, 0), (0, -1)]))
BATTERY = svg(f'<rect x="14" y="32" width="64" height="36" rx="6"/><rect x="80" y="42" width="7" height="16" rx="2"/>'
              f'<rect x="20" y="38" width="5" height="24" fill="{RUST}" stroke="{RUST}"/>'
              f'<text x="50" y="57" font-family="Special Elite" font-size="16" fill="{RUST}" stroke="none" text-anchor="middle">3%</text>')
FAMILY = svg("".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in
                     [(22, 40, 8), (40, 34, 9), (60, 34, 9), (78, 40, 8), (31, 66, 7), (50, 62, 8), (69, 66, 7)])
             + f'<circle cx="50" cy="86" r="6" stroke="{RUST}" stroke-dasharray="3 4"/>'
             + f'<text x="50" y="16" font-family="Special Elite" font-size="13" fill="{RUST}" stroke="none" text-anchor="middle">8 / 9 ?</text>')
SLEEP = svg('<path d="M64 22a30 30 0 1 0 16 46 24 24 0 0 1-16-46z"/>'
            f'<text x="62" y="40" font-family="Young Serif" font-size="18" fill="{RUST}" stroke="none">z</text>'
            f'<text x="74" y="28" font-family="Young Serif" font-size="13" fill="{RUST}" stroke="none">z</text>')

slides = []

# 1 — cover
slides.append(wrap(1, f'''
<span style="{MONO}font-size:26px;color:{RUST};letter-spacing:0.06em">A FIELD GUIDE · <span lang="ar" dir="rtl" style="{AR}font-weight:600">دليل ميداني</span></span>
<span style="{SERIF}font-size:96px;line-height:1.02;color:{GREEN}">5 passengers you'll meet on the Metro at 12:30 tonight</span>
{ar("الـ٥ ركاب الحتلاقيهم في المترو الليلة الساعة ١٢:٣٠", 46, RUST, 700)}
<div style="display:flex;gap:40px;align-items:center;margin-top:10px">
<div style="position:relative;width:300px;height:360px;flex:none;background:#fff;padding:14px;box-shadow:6px 8px 0 rgba(31,42,34,0.25);transform:rotate(-3deg)">
<img src="photo.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 15%;display:block;filter:sepia(0.15)">
<span style="position:absolute;top:-14px;left:100px;width:100px;height:30px;background:rgba(181,83,46,0.55);transform:rotate(-4deg)"></span>
<span style="position:absolute;bottom:-26px;left:20px;{MONO}font-size:20px;padding:6px 12px;background:{PAPER};border:1px solid {GREEN}">RESEARCHER: ME</span>
</div>
<div style="display:flex;flex-direction:column;gap:14px;padding:28px 32px;background:rgba(255,255,255,0.4);border-left:6px solid {RUST}">
<span style="{MONO}font-size:21px;color:{MUTED}">FIELD CONDITIONS</span>
<span style="font-size:34px;font-weight:600;line-height:1.3">Dubai Metro runs non-stop for 44 hours: 5 AM Thursday → 1 AM Saturday.</span>
{ar("المترو شغال ٤٤ ساعة بدون وقفة، من ٥ صباح الخميس لحدي ١ صباح السبت", 32, MUTED)}
<span style="font-size:26px;font-style:italic;color:{MUTED}">Observations below = my forecast for tonight.</span>
</div>
</div>'''))

slides.append(plate(2, FIREWORK, "The Firework Critic", "Criticus pyrotechnicus", "ناقد الألعاب النارية",
                    "By the doors, so the whole carriage can hear.", "Last year's was better.", "السنة الفاتت كانت أحسن",
                    "Will rate every burst out of 10, while watching it on a stranger's phone.",
                    "حيدّي كل صاروخ درجة من ١٠، وهو بعاين في تلفون زول ما بعرفو", 5, "Everywhere", "في كل عربية"))
slides.append(plate(3, BATTERY, "The 3% Phone", "Batteria desperata", "زول الشحن ٣٪",
                    "Suspiciously close to anyone holding a power bank.", "Bro… got a charger?", "يا زول، عندك شاحن؟",
                    "Will film 40 minutes of fireworks. Will watch 0 of them.",
                    "حيصوّر ٤٠ دقيقة وما حيعاين ليها ولا مرة", 4, "Very common", "كتير شديد"))
slides.append(plate(4, FAMILY, "The Family Captain", "Countus familiaris", "قائد العيلة",
                    "Blocking the door with 9 relatives and 4 bags of snacks.", "Where's Ahmed??", "أحمد وين؟؟",
                    "Will count heads at every station. Will always get 8.",
                    "حيعد الناس في كل محطة… ودايماً يطلعو ٨", 4, "Common", "كتير"))
slides.append(plate(5, SLEEP, "The Sleeper", "Dormus maximus", "النايم",
                    "The one seat everyone wanted.", "…where are we?", "نحنا وين هسي؟",
                    "Will be asleep before the doors close. Wakes up at the last station.",
                    "حينوم قبل الباب يقفل… ويصحى في آخر محطة", 3, "Common after 12", "بعد ١٢ بكترو"))
slides.append(plate(6, "", "The Researcher (me)", "Notebookus safwanus", "الباحث (أنا)",
                    "Corner of the carriage, writing notes about all of you.", "Hmm. Interesting.", "مممم… ملاحظة مهمة",
                    "Will miss my own stop twice. For science.",
                    "حتفوتني محطتي مرتين… عشان العلم", 1, "One of a kind", "واحد بس", photo=True))

# 7 — CTA
items = [("01", "The Firework Critic", "ناقد الألعاب النارية"), ("02", "The 3% Phone", "زول الشحن ٣٪"),
         ("03", "The Family Captain", "قائد العيلة"), ("04", "The Sleeper", "النايم"), ("05", "The Researcher", "الباحث")]
rows = "".join(
    f'<div style="display:flex;align-items:center;gap:22px;padding:12px 0;border-bottom:1px dashed rgba(47,74,58,0.5)">'
    f'<span style="width:34px;height:34px;border:3px solid {GREEN};flex:none"></span>'
    f'<span style="{MONO}font-size:24px;color:{RUST};width:50px">{k}</span>'
    f'<span style="font-size:36px;font-weight:600;flex:1">{e}</span>{ar(a, 32, MUTED)}</div>' for k, e, a in items)
slides.append(wrap(7, f'''
<span style="{SERIF}font-size:76px;line-height:1.05;color:{GREEN}">Which one will you be tonight?</span>
{ar("إنت حتكون ياتو واحد فيهم الليلة؟", 46, RUST, 700)}
<div style="display:flex;flex-direction:column;padding:10px 36px 20px;background:rgba(255,255,255,0.4);border-left:6px solid {GREEN}">{rows}</div>
<div style="display:flex;flex-direction:column;gap:6px;padding:24px 30px;border:2px dashed {RUST}">
<span style="font-size:34px;font-weight:700">Vote with an emoji in the comments. Before midnight.</span>
{ar("صوّت بإيموجي في التعليقات، قبل نص الليل", 32, MUTED)}
<span style="font-size:26px;color:{MUTED};margin-top:8px">Metro runs till 1 AM Saturday. No need to run.</span>
{ar("المترو شغال لحدي ١ صباح السبت، ما في داعي تجري", 26, MUTED, 500)}
</div>''', last=True))

for i, s in enumerate(slides, 1):
    (OUT / f"Slide{i:02d}.dc.html").write_text(s, encoding="utf-8")
print("built", len(slides))
