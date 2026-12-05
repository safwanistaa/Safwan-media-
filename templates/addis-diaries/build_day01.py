"""Addis Diaries — reference builder (Day 01, 30 Nov 2026).

Copy to a scratch dir as build_dayNN.py, change DAY / the slide list, run:
    python3 -I build_dayNN.py <slides_dir>
Then copy the chosen photos from posts/addis/material/<date>/ into <slides_dir>
under the names used below (p1.jpg, p2.jpg ...) and render with tools/render_dc.py.

FIXED (never change): CSS, frame(), cover(), stamp(), word_card(), last_slide() layout,
palette, fonts. Only the DAY dict and the inner slide bodies change per day.
"""
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- per-day fields
DAY = {
    "num": "01",                 # day number in Addis, 2 digits
    "date": "30·11·26",          # dd·mm·yy for the stamp
    "smoke_free_day": 110,       # days since 12 Aug 2026 on that date (12 Aug = day 0)
    "cover_photo": "p1.jpg",
    "cover_pos": "50% 30%",      # object-position so his face is clear
    "cover_en": "The plane turned back.",
    "cover_ar": "الطيارة رجعت للبوابة… وقلبي وقف",
}

# ---------------------------------------------------------------- fixed look
CSS = """
body{margin:0}
.f{width:1080px;height:1350px;box-sizing:border-box;background:#EFE6D4;position:relative;overflow:hidden;font-family:'Fraunces',serif;color:#2A1A12}
.mono{font-family:'Spline Sans Mono',monospace}
.ar{font-family:'IBM Plex Sans Arabic',sans-serif;direction:rtl;text-align:right;font-weight:600}
.am{font-family:'Noto Sans Ethiopic',sans-serif}
.band{position:absolute;left:0;right:0;top:0;height:14px;background:repeating-linear-gradient(90deg,#1F6F5C 0 120px,#E2A13B 120px 240px,#2A1A12 240px 360px)}
.pg{padding:84px 80px 64px;display:flex;flex-direction:column}
.hd{display:flex;justify-content:space-between;align-items:center}
.body{flex:1;display:flex;flex-direction:column;justify-content:center;gap:24px;min-height:0;padding:18px 0}
.ft{display:flex;justify-content:space-between;align-items:center;border-top:2px dashed #BFAE95;padding-top:22px}
.kick{align-self:flex-start;font-family:'Spline Sans Mono',monospace;font-size:22px;letter-spacing:.2em;padding:10px 18px;background:#1F6F5C;color:#EFE6D4}
.h{font-size:60px;font-weight:800;font-style:italic;line-height:1.02;letter-spacing:-.02em;margin:0}
.p{font-size:36px;line-height:1.35;margin:0;font-weight:500}
.print{background:#FBF7EE;padding:18px 18px 64px;box-shadow:0 18px 40px rgba(42,26,18,.25);position:relative}
.print img{display:block;width:100%;height:100%;object-fit:cover}
.print .cap{position:absolute;left:18px;right:18px;bottom:14px;font-family:'Spline Sans Mono',monospace;font-size:20px;color:#7A6656}
.tape{position:absolute;top:-16px;left:50%;width:150px;height:38px;margin-left:-75px;background:rgba(226,161,59,.55);transform:rotate(-3deg)}
.quote{border-left:8px solid #E2A13B;padding:8px 0 8px 28px;display:flex;flex-direction:column;gap:10px}
"""

FONTS = ""  # fonts are installed locally (~/.fonts); render_dc.py drops <helmet>


def wrap(title, body):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>{CSS}</style>
</helmet>
{body}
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
"""


def stamp(d, date, size=210):
    return f"""<svg width="{size}" height="{size}" viewBox="0 0 210 210" aria-hidden="true" style="transform:rotate(-12deg)">
<circle cx="105" cy="105" r="96" fill="#EFE6D4" fill-opacity="0.9" stroke="#1F6F5C" stroke-width="6"/>
<circle cx="105" cy="105" r="78" fill="none" stroke="#1F6F5C" stroke-width="2" stroke-dasharray="6 6"/>
<text x="105" y="88" text-anchor="middle" font-family="Spline Sans Mono" font-size="20" font-weight="700" fill="#1F6F5C" letter-spacing="3">ADDIS</text>
<text x="105" y="128" text-anchor="middle" font-family="Fraunces" font-size="44" font-weight="800" fill="#1F6F5C">DAY {d}</text>
<text x="105" y="156" text-anchor="middle" font-family="Spline Sans Mono" font-size="16" fill="#1F6F5C" letter-spacing="2">{date}</text>
</svg>"""


def cover(n):
    return f"""<div class="f">
<div class="band"></div>
<div style="position:absolute;left:56px;right:56px;top:66px;height:960px;overflow:hidden;background:#2A1A12">
<img src="{DAY['cover_photo']}" style="width:100%;height:100%;object-fit:cover;object-position:{DAY['cover_pos']};display:block">
</div>
<div style="position:absolute;right:76px;top:796px">{stamp(DAY['num'], DAY['date'])}</div>
<div style="position:absolute;left:60px;right:60px;bottom:60px;display:flex;flex-direction:column;gap:12px">
<div style="display:flex;justify-content:space-between;align-items:baseline">
<span class="mono" style="font-size:24px;letter-spacing:.3em;font-weight:700;color:#1F6F5C">ADDIS DIARIES</span>
<span class="mono" style="font-size:22px;color:#7A6656">@safwanistaa · 1/{n} · swipe &#8594;</span>
</div>
<div style="font-size:74px;font-weight:800;font-style:italic;line-height:1;letter-spacing:-.02em">{DAY['cover_en']}</div>
<div class="ar" lang="ar" dir="rtl" style="font-size:36px">{DAY['cover_ar']}</div>
</div>
</div>"""


def frame(i, n, body, last=False):
    cue = ('<span class="mono" style="font-size:22px;color:#7A6656">see you tomorrow</span>' if last
           else '<span class="mono" style="font-size:22px;font-weight:700;color:#2A1A12">next stop &#8594;</span>')
    return f"""<div class="f pg">
<div class="band"></div>
<div class="hd">
<span class="mono" style="font-size:22px;letter-spacing:.3em;font-weight:700;color:#1F6F5C">ADDIS DIARIES · DAY {DAY['num']}</span>
<span class="mono" style="font-size:22px;color:#7A6656">{i}/{n}</span>
</div>
<div class="body">
{body}
</div>
<div class="ft">
<span class="mono" style="font-size:22px;color:#7A6656">@safwanistaa</span>
{cue}
</div>
</div>"""


def print_photo(src, cap, w, h, rot=-2, pos="50% 50%"):
    return f"""<div class="print" style="width:{w}px;height:{h}px;transform:rotate({rot}deg);align-self:center">
<span class="tape"></span>
<img src="{src}" style="object-position:{pos}">
<span class="cap">{cap}</span>
</div>"""


def quote(ar, en):
    return f"""<div class="quote">
<span class="ar" lang="ar" dir="rtl" style="font-size:34px;line-height:1.5">{ar}</span>
<span class="mono" style="font-size:24px;color:#7A6656">{en}</span>
</div>"""


def word_card(am, translit, meaning_en, meaning_ar):
    return f"""<span class="kick" style="margin-top:6px">AMHARIC WORD OF THE DAY</span>
<div class="am" lang="am" style="font-size:140px;font-weight:700;line-height:1.1">{am}</div>
<div class="mono" style="font-size:40px;color:#1F6F5C">{translit}</div>
<div style="height:3px;background:#2A1A12;opacity:.15"></div>
<div style="font-size:54px;font-weight:700;font-style:italic;line-height:1.1">{meaning_en}</div>
<div class="ar" lang="ar" dir="rtl" style="font-size:40px;line-height:1.5">{meaning_ar}</div>"""


def last_slide(story_en, story_ar, q_en, q_ar):
    return f"""<div style="display:flex;gap:30px;align-items:center">
<div style="flex:0 0 auto">{stamp(DAY['num'], DAY['date'], 170)}</div>
<div style="display:flex;flex-direction:column;gap:6px">
<span class="mono" style="font-size:22px;letter-spacing:.16em;color:#1F6F5C;font-weight:700">SMOKE-FREE · DAY {DAY['smoke_free_day']}</span>
<span style="font-size:30px;font-weight:600;line-height:1.3">{story_en}</span>
</div>
</div>
<div class="ar" lang="ar" dir="rtl" style="font-size:36px;line-height:1.5">{story_ar}</div>
<div style="background:#2A1A12;color:#EFE6D4;padding:40px 44px;display:flex;flex-direction:column;gap:14px">
<span class="mono" style="font-size:22px;letter-spacing:.2em;color:#E2A13B">YOUR TURN</span>
<span style="font-size:52px;font-weight:800;font-style:italic;line-height:1.08">{q_en}</span>
<span class="ar" lang="ar" dir="rtl" style="font-size:38px;line-height:1.5;color:#F3E7CF">{q_ar}</span>
</div>"""


# ---------------------------------------------------------------- Day 01 slides
# photos (copied into the slides dir from posts/addis/material/2026-11-30/):
# p1.jpg car selfie hat | p2.jpg seat selfie hat | p3.jpg gate selfie | p4.jpg plane on tarmac
# p5.jpg seat selfie w/ screen | p6.jpg wing at sunset (video still) | p7.jpg night descent (video still)
N = 9
slides = [cover(N)]

slides.append(frame(2, N, f"""
<span class="kick" style="margin-top:6px">STEP 1 · THE CHECK-IN</span>
<h1 class="h">Checked in from bed at dawn.<br>Seat selection fee? <span style="color:#1F6F5C">Respectfully, no.</span></h1>
{print_photo("p2.jpg", "random seat · 19F · free", 520, 470, -2, "50% 45%")}
{quote("قاعدين في أي مكان عشوائي، ما راح أدفع لكرسي", "random seat. not paying for a chair.")}
"""))

slides.append(frame(3, N, f"""
<span class="kick" style="margin-top:6px">STEP 2 · THE GATE</span>
{print_photo("p3.jpg", "DXB T2 · lunch done · boarding soon", 560, 540, 2, "50% 40%")}
<h1 class="h">Calm. Organised.<br><span style="color:#E2A13B">Suspiciously smooth.</span></h1>
{quote("خلصت التشيك إن… حالياً بتغدى مستني الطيارة إن شاء الله", "check-in done, having lunch, waiting for the plane")}
"""))

slides.append(frame(4, N, f"""
<span class="kick" style="margin-top:6px">PLOT TWIST · ON THE TARMAC</span>
{print_photo("p4.jpg", "boarded on time. then…", 680, 600, -2, "50% 55%")}
<h1 class="h">Pilot: "We're returning to the gate."</h1>
<p class="p">Reason: a passenger couldn't find her passport. We waited at the gate until she did.</p>
"""))

slides.append(frame(5, N, f"""
<span class="kick" style="margin-top:6px">MY BRAIN, MEANWHILE</span>
<h1 class="h" style="font-size:62px">Me, 0.5 seconds in:<br><span style="color:#C8442B">"it's a security thing."</span><br>Reality: a passport.</h1>
{print_photo("p5.jpg", "seat 19F · processing", 460, 430, 2, "50% 40%")}
{quote("أنا عندي مشكلة في السفر، دايماً بتوتر من أي حاجة تحصل… كنت قايل في حاجة أمنية حاصلة", "travel me: anxious about everything.")}
"""))

slides.append(frame(6, N, f"""
<span class="kick" style="margin-top:6px">SHE FOUND IT · WE FLEW</span>
{print_photo("p6.jpg", "wheels up · Dubai at sunset", 600, 720, -2, "50% 50%")}
<h1 class="h">Worth the wait, ngl.</h1>
<div class="ar" lang="ar" dir="rtl" style="font-size:38px;line-height:1.5">لقت الجواز، وطرنا… والمنظر دا يستاهل الانتظار</div>
"""))

slides.append(frame(7, N, f"""
<span class="kick" style="margin-top:6px">ARRIVAL · ADDIS, NIGHT</span>
{print_photo("p7.jpg", "landing · Addis city lights", 520, 500, 2, "50% 50%")}
<h1 class="h" style="font-size:58px">The airport taxi guys read "tourist" on my face.</h1>
<p class="p" style="font-size:32px">So I walked past them, out of the airport, and flagged a street taxi like I live here.</p>
<div class="ar" lang="ar" dir="rtl" style="font-size:34px;line-height:1.5">قروني سايح من وشي… طلعت برّه المطار وأخدت تاكسي من الشارع</div>
"""))

slides.append(frame(8, N, word_card("ችግር የለም", "chigir yelewum", "= \"no problem.\"<br>Also my Day 1 mood, eventually.",
                                    "يعني: ما في مشكلة. ودي بقت حالتي آخر اليوم")))

slides.append(frame(9, N, last_slide(
    "Night one: the whole crew lit up around me. I didn't touch one.",
    "أول ليلة: الشلة كلها بتدخن قدامي، وأنا ما لمست ولا سيجارة",
    "Ever had a flight turn back on you?",
    "رحلتك رجعت بيك قبل كده؟ أحكي لي"), last=True))

for i, html in enumerate(slides, 1):
    (OUT / f"Slide{i:02d}.dc.html").write_text(wrap(f"Addis Diaries Day {DAY['num']} slide {i}", html), encoding="utf-8")
print("written", len(slides))
