import sys, pathlib
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
N = 7
INK = "#16140F"; PAPER = "#F3F1EA"; RED = "#D3261C"; MUT = "#6D685E"; HL = "#FFE14D"; RULE = "#BDB6A6"
SERIF = "font-family:'Instrument Serif',serif;font-weight:400;"
SANS = "font-family:'Space Grotesk',Inter,sans-serif;"
AR = "font-family:'IBM Plex Sans Arabic',sans-serif;font-weight:600;"
ARROW = '<svg aria-hidden="true" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>' % INK


def ar(text, size=38, color=INK, extra=""):
    return f'<p lang="ar" dir="rtl" style="{AR}margin:0;font-size:{size}px;line-height:1.6;text-align:right;color:{color};{extra}">{text}</p>'


def hl(text):
    return f'<span style="background:linear-gradient(180deg,transparent 52%,{HL} 52%,{HL} 92%,transparent 92%);padding:0 6px">{text}</span>'


def label(t, color=MUT, size=22):
    return f'<span style="{SANS}font-size:{size}px;font-weight:700;letter-spacing:0.16em;text-transform:uppercase;color:{color}">{t}</span>'


def page(i, left, right, letter, tab_top, body, last=False):
    cue = (f'<span style="{SANS}display:flex;align-items:center;gap:10px;font-size:24px;font-weight:700;color:{INK}">turn the page {ARROW}</span>'
           if not last else f'<span style="{SERIF}font-style:italic;font-size:30px;color:{MUT}">fin.</span>')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Safwan dictionary {i:02d}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="position:relative;width:1080px;height:1350px;box-sizing:border-box;padding:64px 120px 52px 84px;background:{PAPER};display:flex;flex-direction:column;{SANS}color:{INK};overflow:hidden">
<div style="position:absolute;z-index:2;right:0;top:{tab_top}px;width:64px;height:118px;background:{INK};border-radius:16px 0 0 16px;display:flex;align-items:center;justify-content:center"><span style="{SERIF}font-size:62px;color:{PAPER};line-height:1">{letter}</span></div>
<div style="position:absolute;right:26px;top:0;bottom:0;width:2px;background:{RULE}"></div>
<div style="display:flex;justify-content:space-between;align-items:baseline;padding-bottom:16px;border-bottom:5px double {INK}">
<span style="{SERIF}font-style:italic;font-size:34px">{left}</span>
{label("Safwan's Dictionary · 2026 ed.", INK, 20)}
<span style="{SERIF}font-style:italic;font-size:34px">{right}</span>
</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:26px;padding:28px 0">
{body}
</div>
<div style="display:flex;justify-content:space-between;align-items:center;padding-top:18px;border-top:1.5px solid {INK}">
<span style="font-size:24px;font-weight:700">@safwanistaa</span>
<span style="{SERIF}font-size:30px">— {i} —  <span style="{SANS}font-size:20px;font-weight:600;color:{MUT};letter-spacing:0.1em">{i}/{N}</span></span>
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


def headword(word, pron, pos, size=150):
    return f'''<div style="display:flex;flex-direction:column;gap:6px">
<span style="{SERIF}font-size:{size}px;line-height:0.95;letter-spacing:-0.01em">{hl(word)}</span>
<span style="font-size:28px;color:{MUT}"><span style="font-family:Inter,sans-serif">{pron}</span>  <span style="{SERIF}font-style:italic;font-size:36px;color:{RED}">{pos}</span></span>
</div>'''


def official(src, text):
    return f'''<div style="display:flex;gap:18px;align-items:flex-start;padding:20px 24px;border:1.5px dashed {RULE};border-radius:6px">
<span style="flex:none;font-size:18px;font-weight:700;letter-spacing:0.14em;color:{PAPER};background:{MUT};padding:6px 10px;border-radius:4px">OFFICIAL</span>
<span style="font-size:26px;line-height:1.4;color:{MUT}"><b style="color:{INK}">{src}:</b> {text}</span>
</div>'''


def sense(n, text, size=38):
    return f'''<div style="display:flex;gap:20px;align-items:baseline">
<span style="flex:none;font-size:30px;font-weight:700;color:{RED}">{n}.</span>
<span style="font-size:{size}px;line-height:1.3;font-weight:500">{text}</span>
</div>'''


def usage(text):
    return f'<div style="padding-left:22px;border-left:4px solid {RED}"><span style="{SERIF}font-style:italic;font-size:40px;line-height:1.25">“{text}”</span></div>'


def safdef():
    return label("Safwan's definition", RED, 22)


pages = []

# 1 — cover
pages.append(page(1, "safe", "sagacious", "S", 150, f'''
{label("New entry · 2026", RED)}
{headword("Saf·wan", "/sæf·wɑːn/", "n.", 140)}
<div style="display:flex;gap:40px;align-items:stretch">
<div style="flex:none;width:370px;display:flex;flex-direction:column;gap:12px">
<div style="height:430px;border:2px solid {INK};padding:10px;background:#fff"><img src="photo.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 22%;display:block;filter:grayscale(0.15)"></div>
<span style="{SERIF}font-style:italic;font-size:24px;color:{MUT}">Fig. 1 — Safwan, deciding if “mogging” is a real word.</span>
</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:26px">
{sense(1, "Dubai-based marketer.", 34)}
{sense(2, "<i>(informal)</i> the guy who texts “almost there” from bed.", 34)}
{sense(3, "now also: a lexicographer. self-appointed.", 34)}
</div>
</div>
<div style="display:flex;flex-direction:column;gap:6px;padding-top:6px">
<span style="{SERIF}font-size:56px;line-height:1.05">The dictionaries picked their 2026 words. So I wrote {hl("my own.")}</span>
{ar("القواميس اختارت كلمات ٢٠٢٦… وأنا كتبت قاموسي براي", 40)}
</div>
'''))

# 2 — real info
rows = [("Merriam-Webster", "doomscrolling"), ("Collins", "mogging"), ("Dictionary.com", "maxxing"), ("Cambridge", "human")]
rows_html = "".join(
    f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:20px 0;border-bottom:1.5px dotted {RULE}"><span style="font-size:28px;font-weight:600;color:{MUT}">{a}</span><span style="{SERIF}font-size:76px;line-height:1">{b}</span></div>'
    for a, b in rows)
pages.append(page(2, "official", "real", "R", 300, f'''
{label("The real ones · per Euronews 8 Dec + Smithsonian 7 Dec", RED)}
<span style="{SERIF}font-size:96px;line-height:1">2026 words of the year</span>
<div style="display:flex;flex-direction:column">{rows_html}</div>
<div style="display:flex;flex-direction:column;gap:8px;padding:28px 32px;background:{INK};color:{PAPER};border-radius:6px;transform:rotate(-1.2deg)">
<span style="font-size:36px;font-weight:700;line-height:1.3">everything after this page = my own dictionary.</span>
<span style="font-size:28px;color:#CFC9BB">unofficial. unedited. no cap.</span>
{ar("ده الكلام الرسمي. الباقي قاموسي أنا، لا رسمي ولا مراجَع", 34, PAPER)}
</div>
'''))

# 3 — doomscrolling
pages.append(page(3, "doom", "dozing", "D", 440, f'''
{headword("doom·scroll·ing", "/ˈduːm.skroʊ.lɪŋ/", "v.", 132)}
{official("Merriam-Webster", "scrolling content that leaves you sad, anxious or angry.")}
{safdef()}
{sense(1, "Opening the app “for one minute” at 11:58 PM and looking up at 2:47 AM.")}
{sense(2, "Knowing the gold price, a stranger’s cat’s birthday, and nothing about my own life.")}
{usage("I wasn’t doomscrolling. I was doing research. (on the cat)")}
{ar("قلت دقيقة بس… هسي الساعة ٣ الصباح، وعارف سعر الدهب وعيد ميلاد كديسة زول ما بعرفو", 36)}
'''))

# 4 — mogging
pages.append(page(4, "moderate", "mogul", "M", 580, f'''
{headword("mog·ging", "/ˈmɒɡ.ɪŋ/", "v.", 160)}
{official("Collins", "outshining or outperforming someone or something.")}
{safdef()}
{sense(1, "When your little cousin shows up to the family wedding in a sharper suit than you.")}
{sense(2, "Getting outshined by my own profile photo from 2019.")}
{usage("Bro mogged me. At MY birthday.")}
{ar("ود خالتك الصغير يجي العرس لابس بدلة أسمح منك… والمصوّر يصوّرو هو", 36)}
'''))

# 5 — maxxing
subs = [("sleepmaxxing", "6 snoozes, 0 regrets"), ("karakmaxxing", "3 cups a day “because it’s winter”"),
        ("plansmaxxing", "4 plans made, 0 attended"), ("excusemaxxing", "“traffic” (I live 5 min away)")]
subs_html = "".join(
    f'<div style="display:flex;flex-direction:column;gap:2px;padding:14px 0;border-bottom:1.5px dotted {RULE}"><span style="{SERIF}font-size:54px;line-height:1">{a}</span><span style="font-size:30px;font-weight:500;color:{MUT}">{b}</span></div>'
    for a, b in subs)
pages.append(page(5, "maximum", "maybe", "M", 580, f'''
{headword("-maxx·ing", "/ˈmæk.sɪŋ/", "suffix", 150)}
{official("Dictionary.com", "short for “maximizing”.")}
{label("Safwan’s 2026 -maxxing, ranked", RED)}
<div style="display:flex;flex-direction:column">{subs_html}</div>
{ar("كرك ماكسينق: ٣ كبايات في اليوم عشان الشتا… والشتا ٢٥ درجة", 36)}
'''))

# 6 — human
pages.append(page(6, "humble", "humid", "H", 720, f'''
{headword("hu·man", "/ˈhjuː.mən/", "adj.", 170)}
{official("Cambridge", "relating to people, as opposed to machines.")}
{safdef()}
{sense(1, "Typing “almost there” while still in bed.")}
{sense(2, "Leaving a voice note on seen for 3 days, then: “sorry, just saw this”.")}
{sense(3, "Saying “last episode” and meaning four.")}
{usage("I’m only human. (I’m on episode four.)")}
{ar("تكتب ليهم «قربت أصل» وإنت لسه راقد في السرير", 38)}
'''))

# 7 — poll
opts = [("A", "doomscrolling"), ("B", "mogging"), ("C", "-maxxing"), ("D", "“almost there”")]
opts_html = "".join(
    f'<div style="display:flex;align-items:center;gap:26px;padding:18px 26px;border:2px solid {INK};border-radius:6px;background:#fff"><span style="flex:none;width:62px;height:62px;border-radius:50%;background:{INK};color:{PAPER};display:flex;align-items:center;justify-content:center;font-size:32px;font-weight:700">{a}</span><span style="{SERIF}font-size:56px;line-height:1">{b}</span></div>'
    for a, b in opts)
pages.append(page(7, "your", "word", "?", 860, f'''
{label("Submit an entry · Vol. 2", RED)}
<span style="{SERIF}font-size:104px;line-height:0.98">What’s {hl("YOUR")} word of 2026?</span>
<div style="display:flex;flex-direction:column;gap:16px">{opts_html}</div>
<span style="font-size:32px;font-weight:600;line-height:1.35">Pick A–D or drop your own. Best one makes Vol. 2, fr.</span>
{ar("كلمة سنتك شنو؟ أكتبها في الكومنتات، وأحسن واحدة بتدخل الجزء التاني", 36)}
''', last=True))

for i, html in enumerate(pages, 1):
    (out / f"Slide{i:02d}.dc.html").write_text(html, encoding="utf-8")
print("written", len(pages))
