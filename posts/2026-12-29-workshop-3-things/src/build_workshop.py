"""Daily workshop post. Reuses the Marketing Class helpers and cover from templates/marketing-class/build_lesson01.py.
Usage (from repo root): python3 -I posts/2026-12-29-workshop-3-things/src/build_workshop.py <slides_dir>"""
import sys
from pathlib import Path
SRC = Path("templates/marketing-class/build_lesson01.py").read_text(encoding="utf-8")
helpers = SRC.split("# 2 what is it")[0]
cov = "def cover(c):" + SRC.split("def cover(c):")[1].rsplit("cover(COVER)", 1)[0]
def sub(s, a, b):
    assert a in s, a
    return s.replace(a, b)
helpers = sub(helpers, ">MARKETING CLASS<", ">LIVE WORKSHOP<")
helpers = sub(helpers, "N = 9\n", "N = 5\n")
helpers = sub(helpers, "Save &amp; share with a marketer", "Save &amp; share with a friend")
helpers = sub(helpers, "{LESSON} · {TOPIC}", "{LESSON} · {TOPIC}")
cov = sub(cov, ">MARKETING CLASS<", ">LIVE WORKSHOP<")
cov = sub(cov, ">LESSON<", ">SAT 16 JAN 2027<")
cov = sub(cov, "a new lesson every day", "live online, in Arabic")
cov = sub(cov, "width:500px", "width:460px")
cov = sub(cov, "font-size:56px;line-height:1.3", "font-size:50px;line-height:1.35")
cov = sub(cov, "object-position:50% 15%", "object-position:46% 15%")
cov = sub(cov, "min(100,", "min(86,")
cov = sub(cov, "line-height:1.02", "line-height:1.1")
exec(helpers)
exec(cov)
LESSON = "16 JAN 2027"; TOPIC = "8 PM UAE"

cover(dict(num="3", topic="Things you'll leave with", tag="WITH SAFWAN OMER",
           hook="Your audience. Your offer. Content that sells.",
           ar_topic="٣ حاجات حتطلع بيها", ar_hook="جمهورك، عرضك، ومحتوى ببيع."))

X = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MUTED}" stroke-width="2.6" stroke-linecap="round" style="flex:none"><path d="M6 6l12 12M18 6L6 18"/></svg>'
V = f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#D9B26A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" style="flex:none"><path d="M5 12l5 5 9-10"/></svg>'

def thing(i, n, kicker, title, sub_, bad, good, a):
    page(i, kicker, f'''
<div style="display:flex;gap:30px;align-items:center"><span style="{SERIF}font-weight:800;font-size:210px;line-height:0.8;color:{GOLD};flex:none">{n}</span>{h(title, 76)}</div>
<div style="font-size:36px;font-weight:500;line-height:1.4;color:{INK}">{sub_}</div>
<div style="display:flex;flex-direction:column;gap:18px">
<span style="font-weight:800;font-size:22px;letter-spacing:0.16em;color:{GOLD}">EXAMPLE: A SMALL PERFUME SHOP</span>
<div style="display:flex;gap:24px;align-items:center;background:{PAPER};border:2px solid {RULE};border-radius:22px;padding:30px 32px">{X}<div style="display:flex;flex-direction:column;gap:4px"><span style="font-size:24px;font-weight:700;color:{MUTED}">Vague</span><span style="font-size:35px;font-weight:600;line-height:1.3;color:{MUTED}">{bad}</span></div></div>
<div style="display:flex;gap:24px;align-items:center;background:{MAROON};color:{CREAM};border-radius:22px;padding:30px 32px">{V}<div style="display:flex;flex-direction:column;gap:4px"><span style="font-size:24px;font-weight:700;color:#D9B26A">Clear</span><span style="font-size:35px;font-weight:700;line-height:1.3">{good}</span></div></div>
</div>
{ar(a, 40, 700, MAROON)}
''')

thing(2, 1, "THING 1 · YOUR AUDIENCE", "Who are you <i style='color:" + MAROON + "'>really</i> selling to?",
      "If you talk to everyone, nobody feels you mean them. Marketing starts with one clear person.",
      "“Anyone who likes perfume”", "“Women who want a soft scent for the office that lasts all day”",
      "قبل ما تبيع، اعرف إنت بتبيع لمنو.")
thing(3, 2, "THING 2 · YOUR OFFER", "Why should they buy it <i style='color:" + MAROON + "'>from you?</i>",
      "An offer is more than a price. It's the reason someone says yes today.",
      "“High quality, best prices”", "“Try 3 small samples at home, then choose your full bottle”",
      "السعر براهو ما عرض. أدي الزول سبب يشتري منك.")
thing(4, 3, "THING 3 · YOUR CONTENT", "What do you post so people <i style='color:" + MAROON + "'>buy?</i>",
      "Good content answers the question in your customer's head before they ask it.",
      "“New stock! DM to order”", "“How to choose a light perfume you can wear to the office”",
      "جاوب على سؤال الزبون قبل ما يسألك.")

def row(l, v, s=""):
    return f'<div style="display:flex;align-items:baseline;gap:24px;padding:18px 0;border-top:2px solid rgba(246,241,231,0.22)"><span style="width:150px;flex:none;font-size:24px;font-weight:800;letter-spacing:0.14em;color:#D9B26A">{l}</span><span style="font-size:42px;font-weight:800;line-height:1.2">{v}<span style="font-weight:500;font-size:34px;color:#E7D9C2">{s}</span></span></div>'
page(5, "BOOK YOUR SEAT", f'''
{h("Introduction to the<br><i style='color:" + MAROON + "'>World of Marketing</i>", 72)}
{ar("مدخل إلى عالم التسويق", 52, 700, MAROON)}
<div style="background:{MAROON};color:{CREAM};border-radius:26px;padding:20px 44px 24px">
<div style="margin-top:-2px">{row("DATE", "Sat 16 Jan 2027").replace("border-top:2px solid rgba(246,241,231,0.22)", "")}</div>
{row("TIME", "8 PM UAE", " &nbsp;/&nbsp; 4 PM GMT")}
{row("WHERE", "Live online", ", in Arabic")}
{row("PRICE", "USD 15")}
</div>
<div style="border:3px solid {MAROON};border-radius:22px;padding:20px 36px;display:flex;flex-direction:column;gap:4px"><span style="font-size:42px;font-weight:800;color:{MAROON}">Book: safwanomer.com/workshop</span><span style="font-size:30px;font-weight:600;color:{MUTED}">(link in bio)</span></div>
{ar("احجز مقعدك، ونتلاقى لايف مع صفوان عمر.", 38, 700, INK)}
''', last=True)
