"""Workshop carousel, ticket style v1.1 (design: Nora; approved by Safwan 1 Jan 2027).
Usage: python3 build.py content.json OUT_DIR   -> OUT_DIR/slide01..05.jpg + OUT_DIR/src/carousel-0N.svg
Needs IBM Plex Sans Arabic + Fraunces installed (google/fonts). Facts are fixed here; only content.json changes daily.
content.json: {"hook": str, "sub": str, "points": [{"title": [1-2 lines], "body": [1-2 lines], "en": str} x3]}
"""
import json, subprocess, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

PAPER, INK, VERM, MUTE, MUTE_D = '#F2ECE1', '#16130F', '#E0482D', '#857A6C', '#A79C8D'
AR, FR = "'IBM Plex Sans Arabic'", "'Fraunces'"
# TEMPORARY booking rule (Safwan, 2 Jan 2027): site checkout broken, so no safwanomer.com URL on slides; book via link in bio.
FOOT, STUB = 'Book: link in bio', 'Link in bio · الرابط في البايو'
W, H, M = 1080, 1350, 90
NUM = "font-weight:900;font-variation-settings:'opsz' 144,'wght' 900,'SOFT' 100,'WONK' 0"


def ar(x, y, s, size, weight=700, fill=INK, anchor='start'):  # rtl: 'start' = right edge at x
    return (f'<text x="{x}" y="{y}" direction="rtl" text-anchor="{anchor}" font-family="{AR}" '
            f'font-size="{size}" font-weight="{weight}" fill="{fill}">{s}</text>')


def en(x, y, s, size, weight=500, fill=INK, anchor='start', family=AR, extra=''):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" {extra}>{s}</text>')


def rect(x, y, w, h, fill, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'


def time_ar(x, y, big, small):
    return (f'<text x="{x}" y="{y}" direction="rtl" text-anchor="start" font-family="{AR}" fill="{PAPER}">'
            f'<tspan font-size="{big}" font-weight="700">8:00 مساءً\u00A0\u00A0</tspan>'
            f'<tspan font-size="{small}" font-weight="500" fill="{MUTE_D}">بتوقيت الإمارات</tspan></text>')


def ticket(x, y, w):
    h, r, py = 360, 34, y + 231
    g = [f'<path fill="{INK}" d="M{x+r},{y} H{x+w-r} A{r},{r} 0 0 1 {x+w},{y+r} V{py-26} A26,26 0 0 0 {x+w},{py+26} '
         f'V{y+h-r} A{r},{r} 0 0 1 {x+w-r},{y+h} H{x+r} A{r},{r} 0 0 1 {x},{y+h-r} V{py+26} A26,26 0 0 0 {x},{py-26} '
         f'V{y+r} A{r},{r} 0 0 1 {x+r},{y} Z"/>']
    d = x + w - 40; t = d - 268; f = t - 370
    ly, vy, sy = y + 86, y + 140, y + 182
    g += [rect(d-254, y+60, 2, 128, '#3A342C'), rect(d-620, y+60, 2, 128, '#3A342C'),
          ar(d, ly, 'التاريخ', 24, 400, MUTE_D), ar(d, vy, 'السبت 16 يناير', 36, 700, PAPER),
          en(d, sy, 'Sat 16 Jan 2027', 24, 500, MUTE_D, 'end'),
          ar(t, ly, 'الوقت', 24, 400, MUTE_D), time_ar(t, vy, 36, 26),
          en(t, sy, 'UAE · 4:00 PM GMT', 24, 500, MUTE_D, 'end'),
          ar(f, ly, 'الرسوم', 24, 400, MUTE_D), ar(f, vy, '15 دولارًا', 36, 700, PAPER),
          en(f, sy, 'USD 15 · AED 55', 24, 500, MUTE_D, 'end'),
          f'<line x1="{x+46}" y1="{py}" x2="{x+w-46}" y2="{py}" stroke="#6E655A" stroke-width="3" '
          f'stroke-dasharray="2 13" stroke-linecap="round"/>']
    s, bx = py + 66, x + w - 244
    g += [en(x+44, s+12, STUB, 40, 600, PAPER), rect(bx, s-31, 200, 62, VERM, 31),
          ar(bx+100, s+11, 'احجز الآن', 30, 700, PAPER, 'middle')]
    return ''.join(g)


def frame(n, body):
    head = (f'<circle cx="{M+9}" cy="115" r="9" fill="{VERM}"/>'
            + en(M+30, 125, 'LIVE WORKSHOP', 26, 600, extra='letter-spacing="5"')
            + ar(W-M, 125, 'ورشة عمل مباشرة', 34, 500) + rect(M, 156, W-2*M, 3, INK)
            + en(W-M, 202, f'0{n} / 05', 24, 600, MUTE, 'end', extra='letter-spacing="3"'))
    foot = (rect(M, H-130, W-2*M, 2, INK) + en(M, H-82, FOOT, 28, 600)
            + ar(W-M, H-82, 'مدخل إلى عالم التسويق', 26, 400, MUTE))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            + rect(0, 0, W, H, PAPER) + head + ''.join(body) + foot + '</svg>')


def build(c):
    it = 'font-style="italic"'
    R = W - M
    out = [frame(1, [
        ar(R, 370, 'مدخل إلى', 92), ar(R, 500, 'عالم التسويق', 130),
        en(R, 580, 'Introduction to the World of Marketing', 34, 400, MUTE, 'end', FR, it),
        ar(R, 765, c['hook'], 58), en(R, 835, c['sub'], 34, 400, MUTE, 'end'),
        rect(M, 950, W-2*M, 150, INK, 26),
        ar(R-36, 1012, 'السبت 16 يناير', 34, 700, PAPER), en(R-36, 1060, 'Sat 16 Jan 2027', 24, 500, MUTE_D, 'end'),
        rect(R-286, 978, 2, 94, '#3A342C'), time_ar(R-312, 1012, 34, 24),
        en(R-312, 1060, 'UAE · 4:00 PM GMT', 24, 500, MUTE_D, 'end'),
        rect(M+245, 978, 2, 94, '#3A342C'), ar(M+222, 1012, '15 دولارًا', 34, 700, PAPER),
        en(M+222, 1060, 'USD 15 · AED 55', 24, 500, MUTE_D, 'end')])]
    for i, p in enumerate(c['points'], 1):
        b = [f'<text x="{M-14}" y="560" font-family="{FR}" font-size="330" fill="{VERM}" style="{NUM}" '
             f'letter-spacing="-14">0{i}</text>']
        y = 806 - 76 * (len(p['title']) - 1)
        b += [ar(R, y + 76*k, s, 60) for k, s in enumerate(p['title'])]
        b.append(rect(R-120, 848, 120, 7, VERM))
        b += [ar(R, 935 + 58*k, s, 38, 400) for k, s in enumerate(p['body'])]
        b.append(en(R, 945 + 58*len(p['body']) + 12, p['en'], 34, 400, MUTE, 'end'))
        out.append(frame(i+1, b))
    out.append(frame(5, [ar(R, 420, 'احجز مكانك', 110), ar(R, 505, 'في الورشة المباشرة', 56, 500),
                         en(R, 565, 'Introduction to the World of Marketing', 32, 400, MUTE, 'end', FR, it),
                         ar(R, 625, 'مدخل إلى عالم التسويق', 44, 700, VERM), ticket(M, 740, W-2*M)]))
    return out


if __name__ == '__main__':
    fonts = subprocess.run(['fc-list', ':', 'family'], capture_output=True, text=True).stdout
    for f in ('IBM Plex Sans Arabic', 'Fraunces'):
        assert f in fonts, f'missing font: {f}'
    c = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    out = Path(sys.argv[2]); (out / 'src').mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); page = b.new_page(viewport={'width': W, 'height': H})
        for n, s in enumerate(build(c), 1):
            (out / 'src' / f'carousel-0{n}.svg').write_text(s, encoding='utf-8')
            page.set_content(f'<meta charset="utf-8"><style>body{{margin:0}}svg{{display:block}}</style>{s}')
            page.evaluate('document.fonts.ready'); page.wait_for_timeout(200)
            bad = page.evaluate('''() => [...document.querySelectorAll('text')].filter(t => {
                const r = t.getBoundingClientRect(); return r.left < 70 || r.right > 1000 }).map(t => t.textContent)''')
            assert not bad, f'slide {n} outside margins: {bad}'
            page.screenshot(path=str(out / f'slide0{n}.jpg'), type='jpeg', quality=94)
        b.close()
    print('ok')
