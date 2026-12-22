#!/usr/bin/env python3
"""Generate design/Case-mlengco.dc.html (michael_leng_portfolio.aep, my site as an After Effects comp) from the In the Picture case's layout.

  python3 tools/cs/case_mlengco.py tools/cs/mlengco_assets.json

The JSON maps keys to asset file names in public/assets/ (<asset id>.<ext>). Stops and their years come from STOPS in the portfolio repo
(mleng-gif/portfolio, tools/content.py); the stills are its own no-WebGL fallbacks (assets/trip) and the ride is filmed from the live comp.
"""
import sys, re, json, html, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = json.load(open(sys.argv[1]))
B = lambda k: '/_blob/' + A[k].split('.')[0]
e = lambda s: html.escape(s, quote=True)
ZW = '\u200b'  # lets the file name wrap after its underscores on small screens
NAME = 'michael_leng_portfolio.aep'
SITE = 'https://mlengco.vercel.app'

src = open(os.path.join(ROOT, 'design/Case-picture.dc.html')).read()
head, rest = src.split('<header', 1)
main_open = re.search(r'<main[^>]*>', rest).group(0)
mbody = rest[rest.index(main_open):rest.index('</main>') + 7]
tail = rest[rest.index('</main>') + 7:]

from html.parser import HTMLParser


class Top(HTMLParser):  # top-level children of <main>; the index strip and footer are the last two
    VOID = {'img', 'br', 'source', 'meta', 'link', 'input', 'hr', 'wbr'}
    def __init__(s):
        super().__init__(convert_charrefs=False); s.d = 0; s.starts = []
    def handle_starttag(s, t, at):
        if t in s.VOID: return
        if s.d == 1: s.starts.append(s.getpos())
        s.d += 1
    def handle_endtag(s, t):
        if t not in s.VOID: s.d -= 1


p = Top(); p.feed(mbody)
lines = mbody.split('\n')
off = lambda pos: sum(len(l) + 1 for l in lines[:pos[0] - 1]) + pos[1]
offs = [off(x) for x in p.starts] + [len(mbody) - 7]
chunks = [mbody[offs[i]:offs[i + 1]] for i in range(len(offs) - 1)]
INDEX, FOOTER = chunks[-2], chunks[-1]
assert 'class="ix"' in INDEX and 'pn btn back' in FOOTER
# once wire_mlengco.py has run, the template already links here: undo that so re-runs give the same page
YF_IMG = '/_blob/e71226b7539e88b825d0a55974b43fc8'
INDEX = re.sub(r'<a href="Case-mlengco\.dc\.html" class="ix".*?</a>', '', INDEX, flags=re.S)
if 'href="Case-mlengco.dc.html" class="pn btn"' in FOOTER:
    FOOTER = FOOTER.replace('href="Case-mlengco.dc.html" class="pn btn"', 'href="Case-yf.dc.html" class="pn btn"').replace(B('cover'), YF_IMG)
    FOOTER = re.sub(r'Next case · 15 · Lab · Interactive site</span><span class="serif" style="([^"]*?);overflow-wrap:anywhere">[^<]*?( ?)(?=<)',
                    r'Next case · 01 · Design &amp; motion systems</span><span class="serif" style="\1">Yahoo Finance\2', FOOTER)
head = head.replace('href="Case-mlengco.dc.html" class="btn mono"', 'href="Case-yf.dc.html" class="btn mono"')
head = re.sub(r'Case study 14 / 1[45] · Lab · Animated short', 'Case study 14 / 14 · Lab · Animated short', head)

# ---------- shared pieces (styles copied from the case layout) ----------
SEC = '<section style="padding:112px 0 0;display:flex;flex-direction:column;gap:40px">'
TAG = '<span class="mono" style="align-self:flex-start;background:#f0efec;color:#111111;padding:7px 12px;border-radius:0;font-size:13px">{}</span>'
H2 = '<h2 class="serif" style="margin:0;font-size:clamp(40px,5vw,72px);line-height:.92">{} <span class="it">{}</span></h2>'
NOTE = '<p style="margin:0;max-width:420px;font-size:17px;line-height:1.55;color:#3a3a3a">{}</p>'
CAP = 'font-size:12px;line-height:1.4;color:#66655f'


def head2(tag, a, b, note=''):
    n = NOTE.format(e(note)) if note else ''
    return ('<div class="reveal" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px 40px">'
            '<div style="display:flex;flex-direction:column;gap:16px">' + TAG.format(e(tag)) + H2.format(e(a), e(b)) + '</div>' + n + '</div>')


def fig(key, cap, ratio, extra=''):
    return (f'<figure class="reveal" style="margin:0;display:flex;flex-direction:column;gap:10px;min-width:0{extra}">'
            f'<div class="media" style="aspect-ratio:{ratio};background:#111"><img src="{B(key)}" alt="{e(cap)}" loading="lazy" '
            'style="width:100%;height:100%;object-fit:cover;object-position:center;display:block"></div>'
            f'<figcaption class="mono" style="{CAP}">{e(cap)}</figcaption></figure>')


def grid(n, items, gap='28px 20px'):
    return f'<div class="g" style="display:grid;grid-template-columns:repeat({n},minmax(0,1fr));gap:{gap}">' + ''.join(items) + '</div>'


def card(num, title, body, dark=False, mark='→'):
    bg, fg, sub, nc = ('#111111', '#ffffff', '#cfcfcc', '#e23a2e') if dark else ('#f0efec', '#111111', '#3a3a3a', '#66655f')
    return (f'<div class="reveal" style="display:flex;flex-direction:column;gap:16px;padding:28px 28px 32px;border-radius:0;background:{bg};color:{fg};min-width:0">'
            f'<div style="display:flex;justify-content:space-between;align-items:center"><span class="mono" style="font-size:13px;color:{nc}">{e(num)}</span>'
            f'<span aria-hidden="true" style="font-size:20px;color:#e23a2e">{mark}</span></div>'
            f'<h3 class="serif" style="margin:0;font-size:36px;line-height:1;overflow-wrap:anywhere">{e(title)}</h3>'
            f'<p style="margin:0;font-size:17px;line-height:1.55;color:{sub}">{e(body)}</p></div>')


# ---------- header ----------
LEDE = ('My own site, built as an After Effects comp. The playback window is a 3D path through my career: scroll, press play or drag the playhead, '
        'and the timeline underneath is the career itself, with every chapter a layer.')
h1 = ('<span class="mask"><span style="animation-delay:0.30s">michael_' + ZW + 'leng_' + ZW + '</span></span>'
      '<span class="mask"><span class="it" style="animation-delay:0.42s">portfolio.aep</span></span>')
header = f'''<header class="dk" style="position:relative;height:760px;overflow:hidden;background:#000000;color:#ffffff;display:flex;flex-direction:column;justify-content:flex-end">
<div style="position:absolute;inset:0"><dc-import name="Halftone" scene="work" field="{B('cover')}" poster="{B('cover')}" alt="Halftone render of the first stop: my name as 3D lettering, with a transform gizmo, on a blue grid" height="760px" hint-size="100%,760px"></dc-import></div>
<div aria-hidden="true" style="position:absolute;inset:0;pointer-events:none;background:linear-gradient(to top,rgba(0,0,0,.97) 0%,rgba(0,0,0,.9) 42%,rgba(0,0,0,.55) 62%,rgba(0,0,0,0) 82%),linear-gradient(to bottom,rgba(0,0,0,.75) 0,rgba(0,0,0,0) 120px)"></div>
<div style="position:relative;max-width:1376px;width:100%;margin:0 auto;box-sizing:border-box;padding:0 32px;padding-bottom:56px;display:flex;flex-direction:column;gap:16px;pointer-events:none">
<span class="mono rise" style="font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:#b4b4b0;animation-delay:.15s">Case study · Lab · Interactive site · 2026</span>
<h1 class="serif" style="margin:0;text-shadow:0 2px 24px rgba(0,0,0,.6);font-size:clamp(44px,7.2vw,124px);line-height:.9;letter-spacing:-0.02em">{h1}</h1>
<p class="rise" style="margin:0;max-width:640px;font-size:19px;line-height:1.5;color:#cfcfcc;animation-delay:.6s">{e(LEDE)}</p>
</div>
</header>
'''

# ---------- facts ----------
LINK = f'<a href="{SITE}" target="_blank" rel="noopener" style="text-decoration:underline;text-underline-offset:3px">mlengco.vercel.app ↗</a>'
facts = [('Role', e('Design · direction · built with AI')), ('Format', e('Interactive site · WebGL')), ('Running time', e('1:57 at play speed · 19 stops')),
         ('Built with', e('Three.js · esbuild · Python')), ('Live', LINK)]
DT = '<div style="padding:28px 24px 28px 0;display:flex;flex-direction:column;gap:8px;min-width:0"><dt class="mono" style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#66655f">{}</dt><dd style="margin:0;font-size:17px;line-height:1.4">{}</dd></div>'
dl = ('<dl class="reveal g" style="margin:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));border-bottom:2px dashed #111111">'
      + ''.join(DT.format(e(a), b) for a, b in facts) + '</dl>')

# ---------- the ride: the whole path, filmed from the live comp ----------
film = f'''<section class="bleed dk" style="background:#000000;color:#ffffff;margin-top:0"><div style="max-width:1376px;width:100%;margin:0 auto;box-sizing:border-box;padding:0 32px;padding-top:28px;padding-bottom:40px;display:flex;flex-direction:column;gap:18px"><div class="mono" style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#a3a3a0"><span style="display:flex;align-items:center;gap:8px"><span class="rec" style="width:8px;height:8px;border-radius:50%;background:#e23a2e"></span>The ride · {e(NAME)} · 4× speed</span><span>Silent loop</span></div><div class="reveal"><div style="max-width:1180px;margin:0 auto"><div style="aspect-ratio:16/9;border-radius:0;overflow:hidden;background:#000"><video src="{B('ride')}" poster="{B('ride_poster')}" autoplay muted loop playsinline preload="metadata" aria-label="The whole path at four times speed: nineteen stops, from my lettering to what is next, with the timeline running underneath" style="width:100%;height:100%;object-fit:contain;display:block;background:#000"></video></div></div></div><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;align-items:center"><span class="mono" style="font-size:12px;color:#a3a3a0">The whole path in play mode, sped up four times: nineteen stops, and the playhead crossing the timeline underneath</span><a href="{SITE}" target="_blank" rel="noopener" class="mono" style="font-size:12px;color:#ffffff;text-decoration:underline;text-underline-offset:3px">Travel it yourself ↗</a></div></div></section>'''

# ---------- 01 · the idea ----------
idea = (SEC.replace('112px', '96px') + head2('* 01 · The idea', 'A career,', 'as a comp',
                                              'After Effects is where I have spent most of my working life, so the site behaves like it. The comp is the career, and the timeline is how you move through it.')
        + grid(4, [card('01', 'The comp', 'The playback window. Scroll, press play or drag the playhead to travel it; at play speed the whole path runs 1:57.'),
                   card('02', 'The layers', 'Fourteen layers with in and out points, from forum signatures in the mid-2000s through CBS Sports and Fubo to Yahoo Finance now.'),
                   card('03', 'The keyframes', 'Nineteen keyframes, one 3D world at each, 6.5 seconds apart. Most worlds open their case study.'),
                   card('04', 'The fallback', 'No WebGL gets a still for every stop. Ask for less motion and it jumps from stop to stop.', dark=True, mark='●')], '16px')
        + grid(1, [fig('ui', 'The opening frame: my lettering in the comp, and the career laid out as layers on the timeline underneath', '16/9')])
        + '</section>')

# ---------- 02 · the worlds ----------
STOPS = [('start', '', 'Michael Leng'), ('tags', 'Mid-2000s', 'Forum signatures'), ('parsons', '2013', 'Parsons'), ('cbs', '2014', 'CBS Sports'),
         ('pbs', '2015', 'PBS Space Time'), ('sb50', '2016', 'Super Bowl 50'), ('max', '2018', 'The MAX'), ('fubo', '2019', 'Fubo Sports Network'),
         ('intuit', '2021', 'Intuit'), ('cash', '2022', 'Cash App'), ('careerbuilder', '', 'CareerBuilder'), ('verneek', '2024', 'Verneek'),
         ('yuanfen', '2025', 'yuánfèn'), ('public', '', 'Public.com'), ('amity', '', 'Ask Me in Ten Years'), ('yahoo', '2026', 'Yahoo Finance'),
         ('picture', '', 'In the Picture'), ('untitled', '', 'Untitled (I–VIII)'), ('next', '', 'What’s next')]
strip = ''.join(fig('s_' + k, f'{i:02d} · ' + (f'{y} · ' if y else '') + t, '16/9', ';flex:0 0 min(440px,80vw);scroll-snap-align:start')
                for i, (k, y, t) in enumerate(STOPS))
worlds = (SEC + head2('* 02 · The worlds', 'Nineteen stops,', 'one path',
                      'Each stop is its own world in Three.js, dressed around the work: a stadium for CBS Sports, a ring of type for Fubo, a lava lamp for In the Picture.')
          + '<div style="display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:2px 2px 16px;scrollbar-width:thin">' + strip + '</div>'
          + '<span class="mono" style="font-size:12px;color:#66655f">Scroll sideways · 19 stops, in the order you travel them</span></section>')

# ---------- 03 · effects and shy layers ----------
FX = ['split', 'glow', 'echo', 'mosaic', 'kaleido', 'tube']
effects = (SEC + head2('* 03 · Effects & shy layers', 'Six live effects,', 'nine hidden layers',
                       'The effects run live over the comp, on any stop. The hidden layers are shy layers, named for what goes wrong in After Effects.')
           + grid(3, [fig('fx_' + k, f'{k.capitalize()} · live over the CBS Sports stop', '16/9') for k in FX], '24px 16px')
           + grid(3, [card('Shy layer', 'Wiggle', 'The most famous expression there is. Type it anywhere.'),
                      card('Shy layer', 'final_v2_FINAL', 'Save early, save often. At least three times.'),
                      card('Shy layer', 'Unexpected quit', 'What’s left if you hide every layer?', dark=True, mark='●')], '16px')
           + '</section>')

# ---------- 04 · four passes ----------
passes = (SEC + head2('* 04 · Four passes', 'Serial', 'experiments',
                      'The idea held from the first sketch; the build kept changing around it. Four passes over a year.')
          + grid(4, [card('Feb', 'A project window', 'The first pass: one HTML page dressed as an After Effects project, with a timeline, a transform panel and editable expressions.'),
                     card('Nov', 'The light table', 'A vibe-coded page in the comp-window look: slides load into a projector and the camera pushes in.'),
                     card('Dec 21', 'A working reel', 'The home page as a comp with a timeline that plays, scrubs and steps cut by cut. Live effects and nine shy layers.'),
                     card('Dec 22', 'The 3D path', 'The playback window becomes a path through nineteen worlds, with a keyframe at every stop.', dark=True, mark='●')], '16px')
          + '</section>')

CR = '<div class="reveal" style="display:grid;grid-template-columns:200px minmax(0,1fr);gap:24px;padding:18px 0;border-top:1px solid #d9d8d3"><dt class="mono" style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#66655f;padding-top:3px">{}</dt><dd style="margin:0;font-size:18px;line-height:1.45">{}</dd></div>'
credits = (SEC + head2('* Credits', 'Who', 'made it') + '<dl style="margin:0;border-bottom:1px solid #d9d8d3">'
           + CR.format('Michael Leng', e('Design · direction · built with AI'))
           + CR.format('Built with', e('Three.js · esbuild · Python'))
           + CR.format('Live', LINK) + '</dl></section>')

# ---------- index + footer: this page is 15 / 15 ----------
PIC_IX = re.search(r'<a href="Case-picture\.dc\.html" class="ix".*?</a>', INDEX, re.S).group(0)
VOID_IX = re.search(r'<a href="Case-voidmatter\.dc\.html" class="ix".*?</a>', INDEX, re.S).group(0)
PIC_COVER = re.search(r'<img src="(/_blob/[0-9a-f]+)"', PIC_IX).group(1)
picture_plain = (VOID_IX.replace('Case-voidmatter.dc.html', 'Case-picture.dc.html').replace('/_blob/5b9ab4450d0c32f66c5e2b4612691ca4', PIC_COVER)
                 .replace('12 · Lab · Real-time', '14 · Lab · Animated short').replace('Untitled (I–VIII)', 'In the Picture'))
me_current = (PIC_IX.replace('Case-picture.dc.html', 'Case-mlengco.dc.html').replace(PIC_COVER, B('cover'))
              .replace('14 · Lab · Animated short', '15 · Lab · Interactive site').replace('In the Picture', 'michael_' + ZW + 'leng_' + ZW + 'portfolio.aep'))
index = INDEX.replace(PIC_IX, picture_plain + me_current)

AMITY_IMG = '/_blob/7cef7d8671244c3730901f87f18f271a'
footer = FOOTER
footer = footer.replace('href="Case-amity.dc.html" class="pn btn back"', 'href="Case-picture.dc.html" class="pn btn back"', 1)
footer = footer.replace(AMITY_IMG, PIC_COVER, 1)
footer = footer.replace('Previous case · 13 · Lab · Novel &amp; world', 'Previous case · 14 · Lab · Animated short').replace('</span> Ask Me in Ten Years</span>', '</span> In the Picture</span>')

top = (head.replace('In the Picture case study', NAME + ' case study')
       .replace('Case study 14 / 14 · Lab · Animated short', 'Case study 15 / 15 · Lab · Interactive site'))
body = (main_open + '\n' + dl + '\n' + film + '\n' + idea + worlds + effects + passes + '\n' + credits + '\n' + index + '\n' + footer + '\n</main>')
out = top + header + body + tail.replace('"height":7600', '"height":7400')
for bad in ('Case-picture.dc.html" class="ix" aria-current="true"',):
    assert bad not in out, bad
open(os.path.join(ROOT, 'design/Case-mlengco.dc.html'), 'w').write(out)
print('wrote design/Case-mlengco.dc.html', len(out))
