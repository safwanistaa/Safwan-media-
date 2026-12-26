"""Make ONE 1080x1920 Instagram story that recaps the grid posts of one or more days.

Usage: python3 -I tools/make_recap_story.py <YYYY-MM-DD> posts/<folder1> [posts/<folder2> ...] [--from YYYY-MM-DD] [--variant N] [--workshop TODAY] [--weekly]
  <YYYY-MM-DD> = the (last) day the posts went up (shown on the story).
  --from DATE  = first day of a multi-day recap (every-other-day recap: --from <day before yesterday>).
  folders      = the grid-post folders (each with slide01.jpg), in posting order. 1-12 folders.
Writes posts/recaps/<YYYY-MM-DD>-story.jpg (last day) and prints the path.
The pill + EN + Sudanese-Arabic wording rotates by the number of recap stories already in
posts/STORIES.md (pass --variant N to force one).
--workshop TODAY = add the slim live-workshop banner near the bottom (Safwan's rule: every second
  recap, only up to 2027-01-16; TODAY = the Dubai date the story goes up, shows "TODAY" on 16 Jan).
--weekly     = weekly-recap wording ("THIS WEEK ON MY PAGE", «الأسبوع ده في صفحتي»; Safwan's 23 Dec rule).
Needs fonts: Inter, IBM Plex Sans Arabic (in ~/.fonts).
"""
import sys
import datetime as dt
from pathlib import Path
from playwright.sync_api import sync_playwright

RANGE_VARIANTS = [  # multi-day recap: (pill, English line, Sudanese Arabic line)
    ("LAST 2 DAYS ON MY PAGE", "Missed one? They're all on my grid", "فاتك واحد؟ أمشي البروفايل وشوفهم كلهم"),
    ("IN CASE YOU MISSED IT", "Catch up on the last two days", "بوستات اليومين الفاتو كلها في صفحتي"),
    ("2-DAY RECAP", "Which one was your favourite?", "ياتو واحد عجبك أكتر؟"),
    ("CATCH UP", "Swipe through them on my page", "أدخل الصفحة وقلّب فيهم"),
    ("THE LAST 48 HOURS", "Tell me which one is so you", "قول لي ياتو واحد دا إنت"),
]
WEEK_VARIANTS = [  # weekly recap: (pill, English line, Sudanese Arabic line)
    ("THIS WEEK ON MY PAGE", "Missed one? They're all on my grid", "الأسبوع ده في صفحتي، فاتك واحد؟ أمشي البروفايل"),
    ("THIS WEEK ON MY PAGE", "Catch up on this week's posts", "الأسبوع ده في صفحتي، بوستاته كلها هناك"),
    ("THIS WEEK ON MY PAGE", "Which one was your favourite?", "الأسبوع ده في صفحتي، ياتو واحد عجبك أكتر؟"),
]
VARIANTS = [  # (pill, English line, Sudanese Arabic line)
    ("YESTERDAY ON MY PAGE", "Missed one? They're all on my grid", "فاتك واحد؟ أمشي البروفايل وشوفهم كلهم"),
    ("IN CASE YOU MISSED IT", "Catch up on yesterday's posts", "بوستات أمبارح كلها في صفحتي"),
    ("DAILY RECAP", "Which one was your favourite?", "ياتو واحد عجبك أكتر؟"),
    ("CATCH UP", "Swipe through them on my page", "أدخل الصفحة وقلّب فيهم"),
    ("YESTERDAY'S DROPS", "Tell me which one is so you", "قول لي ياتو واحد دا إنت"),
]
LABELS = {"morning": "MORNING", "afternoon": "AFTERNOON", "evening": "EVENING",
          "night": "NIGHT", "lesson": "MARKETING CLASS", "manual": "BONUS"}

args = [a for a in sys.argv[1:]]
vi = None
if "--variant" in args:
    i = args.index("--variant"); vi = int(args[i + 1]); del args[i:i + 2]
start = None
if "--from" in args:
    i = args.index("--from"); start = dt.date.fromisoformat(args[i + 1]); del args[i:i + 2]
weekly = "--weekly" in args
if weekly:
    args.remove("--weekly")
workshop = None
if "--workshop" in args:
    i = args.index("--workshop"); workshop = dt.date.fromisoformat(args[i + 1]); del args[i:i + 2]
    assert workshop <= dt.date(2027, 1, 16), "workshop banner only until 16 Jan 2027"
day = dt.date.fromisoformat(args[0])
folders = [Path(f).resolve() for f in args[1:]]
assert 1 <= len(folders) <= 12, "give 1-12 post folders"
if start == day:
    start = None
repo = Path(__file__).resolve().parent.parent
for f in folders:
    assert (f / "slide01.jpg").exists(), f"missing {f}/slide01.jpg"
if vi is None:
    log = repo / "posts" / "STORIES.md"
    vi = log.read_text(encoding="utf-8").count("| recap |") if log.exists() else 0
V = WEEK_VARIANTS if weekly else (RANGE_VARIANTS if start else VARIANTS)
pill, en, ar = V[vi % len(V)]

n = len(folders)
cols = 1 if n == 1 else (2 if n <= 4 else (3 if n <= 6 else 4))
w = {1: 720, 2: 450, 3: 400, 4: 400, 5: 300, 6: 300}.get(n, 222)
gap = 28 if n <= 6 else 20
h = int(w * 1350 / 1080)
if start is None:
    date_label = day.strftime("%a %d %b").upper()
elif start.month == day.month:
    date_label = f"{start.strftime('%a %d').upper()} – {day.strftime('%a %d %b').upper()}"
else:
    date_label = f"{start.strftime('%a %d %b').upper()} – {day.strftime('%a %d %b').upper()}"
count_label = "1 NEW POST" if n == 1 else f"{n} NEW POSTS"

def label(f):
    parts = f.name.split("-")
    t = LABELS.get(parts[3] if len(parts) > 3 else "", "POST")
    if t == "AFTERNOON" and w < 300:
        t = "AFTERN."
    return "LESSON" if (t == "MARKETING CLASS" and w < 400) else t

cards = "".join(
    f'<div class="card" style="width:{w}px;height:{h}px"><img src="{(f/"slide01.jpg").as_uri()}" alt="">'
    f'<div class="tag">{i+1:02d} · {label(f)}</div></div>'
    for i, f in enumerate(folders))
bg = (folders[0] / "slide01.jpg").as_uri()
grid_w = cols * w + (cols - 1) * gap
tag_fs = 22 if w >= 400 else (20 if w >= 300 else 15)

banner = ""
wrap_bottom = 0
if workshop:
    is_today = workshop == dt.date(2027, 1, 16)
    when_en = "TODAY · 8 PM UAE" if is_today else "Sat 16 Jan · 8 PM UAE"
    when_ar = "اليوم" if is_today else "السبت 16 يناير"
    banner = (f'<div class="ws"><div class="ws-en"><b>LIVE WORKSHOP</b> · {when_en} · USD 15 · safwanomer.com/workshop</div>'
              f'<div class="ws-ar" lang="ar" dir="rtl">ورشة مدخل إلى عالم التسويق · {when_ar}</div></div>')
    wrap_bottom = 440

html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#0E0E10}}
.bg{{position:absolute;inset:-60px;background:url('{bg}') center/cover;filter:blur(46px) brightness(0.38)}}
.wrap{{position:absolute;top:0;left:0;right:0;bottom:{wrap_bottom}px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:{38 if n <= 6 else 30}px;font-family:Inter,sans-serif;color:#fff}}
.pill{{font-weight:800;font-size:32px;letter-spacing:0.14em;padding:16px 34px;border-radius:999px;background:#fff;color:#111}}
.meta{{font-weight:700;font-size:28px;letter-spacing:0.18em;opacity:.8;margin-top:-14px}}
.grid{{width:{grid_w}px;display:flex;flex-wrap:wrap;justify-content:center;gap:{gap}px}}
.card{{position:relative;border-radius:26px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.55)}}
.card img{{width:100%;height:100%;object-fit:cover;display:block}}
.tag{{position:absolute;left:{14 if w >= 300 else 10}px;top:{14 if w >= 300 else 10}px;font-weight:800;font-size:{tag_fs}px;letter-spacing:0.08em;padding:{"8px 14px" if w >= 300 else "6px 10px"};border-radius:999px;background:rgba(14,14,16,.82);color:#fff}}
.en{{font-weight:700;font-size:44px;text-align:center;padding:0 60px}}
.ar{{font-family:'IBM Plex Sans Arabic',sans-serif;font-weight:700;font-size:42px;line-height:1.4;margin-top:-18px}}
.handle{{font-weight:600;font-size:30px;opacity:.85}}
.ws{{position:absolute;left:48px;right:48px;bottom:250px;background:#0B0B0D;border:2px solid rgba(255,255,255,.22);border-radius:22px;padding:20px 26px;text-align:center;color:#fff;box-shadow:0 18px 50px rgba(0,0,0,.6)}}
.ws-en{{font-family:Inter,sans-serif;font-weight:600;font-size:22px;letter-spacing:0.01em;white-space:nowrap}}
.ws-en b{{font-weight:800;color:#FFD84D}}
.ws-ar{{font-family:'IBM Plex Sans Arabic';font-weight:700;font-size:32px;line-height:1.45;margin-top:6px}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="pill">{pill}</div>
<div class="meta">{date_label} · {count_label}</div>
<div class="grid">{cards}</div>
<div class="en">{en}</div>
<div class="ar" lang="ar" dir="rtl">{ar}</div>
<div class="handle">@safwanistaa</div>
</div>{banner}</body></html>"""

out_dir = repo / "posts" / "recaps"
out_dir.mkdir(parents=True, exist_ok=True)
out = out_dir / f"{day.isoformat()}-story.jpg"
tmp = out_dir / "_recap.html"
tmp.write_text(html, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(tmp.as_uri())
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(out), type="jpeg", quality=92)
    b.close()
tmp.unlink()
print(out, f"(variant {vi % len(V)}: {pill}; {n} posts; {date_label}; workshop banner: {bool(workshop)})")
