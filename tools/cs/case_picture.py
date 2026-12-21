#!/usr/bin/env python3
"""Generate design/Case-picture.dc.html (In the Picture, AI-animated short) from the Amity case's layout.

  python3 tools/cs/case_picture.py tools/cs/picture_assets.json

The JSON maps keys to asset file names in public/assets/ (<md5>.<ext>).
"""
import sys, re, json, html, os
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = json.load(open(sys.argv[1]))
B = lambda k: '/_blob/' + A[k].split('.')[0]
e = lambda s: html.escape(s, quote=True)

src = open(os.path.join(ROOT, 'design/Case-amity.dc.html')).read()
head, rest = src.split('<header', 1)
main_open = re.search(r'<main[^>]*>', rest).group(0)
mbody = rest[rest.index(main_open):rest.index('</main>') + 7]
tail = rest[rest.index('</main>') + 7:]


class Top(HTMLParser):  # top-level children of <main>
    VOID = {'img', 'br', 'source', 'meta', 'link', 'input', 'hr'}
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

# ---------- shared pieces (styles copied from the case layout) ----------
SEC = '<section style="padding:112px 0 0;display:flex;flex-direction:column;gap:40px">'
TAG = '<span class="mono" style="align-self:flex-start;background:#f0efec;color:#111111;padding:7px 12px;border-radius:0;font-size:13px">{}</span>'
H2 = '<h2 class="serif" style="margin:0;font-size:clamp(40px,5vw,72px);line-height:.92">{} <span class="it">{}</span></h2>'
NOTE = '<p style="margin:0;max-width:420px;font-size:17px;line-height:1.55;color:#3a3a3a">{}</p>'


def head2(tag, a, b, note=''):
    n = NOTE.format(e(note)) if note else ''
    return ('<div class="reveal" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px 40px">'
            '<div style="display:flex;flex-direction:column;gap:16px">' + TAG.format(e(tag)) + H2.format(e(a), e(b)) + '</div>' + n + '</div>')


def fig(key, cap, ratio):
    return ('<figure class="reveal" style="margin:0;display:flex;flex-direction:column;gap:10px;min-width:0">'
            f'<div class="media" style="aspect-ratio:{ratio};background:#111"><img src="{B(key)}" alt="{e(cap)}" loading="lazy" '
            'style="width:100%;height:100%;object-fit:cover;object-position:center;display:block"></div>'
            f'<figcaption class="mono" style="font-size:12px;line-height:1.4;color:#66655f">{e(cap)}</figcaption></figure>')


def loop(key, poster, cap):  # a GIF-style clip: silent, autoplaying, looping
    return ('<figure class="reveal" style="margin:0;display:flex;flex-direction:column;gap:10px;min-width:0">'
            f'<div class="media" style="aspect-ratio:16/9;background:#111"><video src="{B(key)}" poster="{B(poster)}" autoplay muted loop playsinline preload="metadata" '
            f'aria-label="{e(cap)}" style="width:100%;height:100%;object-fit:cover;object-position:center;display:block"></video></div>'
            f'<figcaption class="mono" style="font-size:12px;line-height:1.4;color:#66655f">{e(cap)}</figcaption></figure>')


def grid(n, items, gap='28px 20px'):
    return f'<div class="g" style="display:grid;grid-template-columns:repeat({n},minmax(0,1fr));gap:{gap}">' + ''.join(items) + '</div>'


def card(num, title, body, dark=False, mark='→'):
    bg, fg, sub, nc = ('#111111', '#ffffff', '#cfcfcc', '#e23a2e') if dark else ('#f0efec', '#111111', '#3a3a3a', '#66655f')
    return (f'<div class="reveal" style="display:flex;flex-direction:column;gap:16px;padding:28px 28px 32px;border-radius:0;background:{bg};color:{fg};min-width:0">'
            f'<div style="display:flex;justify-content:space-between;align-items:center"><span class="mono" style="font-size:13px;color:{nc}">{e(num)}</span>'
            f'<span aria-hidden="true" style="font-size:20px;color:#e23a2e">{mark}</span></div>'
            f'<h3 class="serif" style="margin:0;font-size:36px;line-height:1">{e(title)}</h3>'
            f'<p style="margin:0;font-size:17px;line-height:1.55;color:{sub}">{e(body)}</p></div>')


# ---------- header ----------
TITLE = 'In the Picture'
LEDE = ('My first AI-animated short: a raccoon, a lava lamp and a photographer who is never in her own photos. '
        'No dialogue, 75 seconds, and a full storybook written and boarded before a single shot was generated.')
header = f'''<header class="dk" style="position:relative;height:760px;overflow:hidden;background:#000000;color:#ffffff;display:flex;flex-direction:column;justify-content:flex-end">
<div style="position:absolute;inset:0"><dc-import name="Halftone" scene="work" field="{B('cover')}" poster="{B('cover')}" alt="Halftone render of the key art: Mira framed inside the lava lamp, her friends crowded around her" height="760px" hint-size="100%,760px"></dc-import></div>
<div aria-hidden="true" style="position:absolute;inset:0;pointer-events:none;background:linear-gradient(to top,rgba(0,0,0,.97) 0%,rgba(0,0,0,.9) 42%,rgba(0,0,0,.55) 62%,rgba(0,0,0,0) 82%),linear-gradient(to bottom,rgba(0,0,0,.75) 0,rgba(0,0,0,0) 120px)"></div>
<div style="position:relative;max-width:1376px;width:100%;margin:0 auto;box-sizing:border-box;padding:0 32px;padding-bottom:56px;display:flex;flex-direction:column;gap:16px;pointer-events:none">
<span class="mono rise" style="font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:#b4b4b0;animation-delay:.15s">Lab · Animated short · 2026</span>
<h1 class="serif" style="margin:0;text-shadow:0 2px 24px rgba(0,0,0,.6);font-size:clamp(64px,9vw,148px);line-height:.86;letter-spacing:-0.01em"><span class="mask"><span style="animation-delay:0.30s">In</span></span> <span class="mask"><span style="animation-delay:0.40s">the</span></span> <span class="mask"><span class="it" style="animation-delay:0.50s">Picture</span></span></h1>
<p class="rise" style="margin:0;max-width:620px;font-size:19px;line-height:1.5;color:#cfcfcc;animation-delay:.6s">{e(LEDE)}</p>
</div>
</header>
'''

# ---------- main ----------
facts = [('Role', 'Writer · director · designer'), ('Format', 'Animated short · no dialogue'), ('Runtime', '1:15 · 1080p'),
         ('Pre-production', 'Hand sketches · 20 boards · 6 turnarounds'), ('Tools', 'Kling 4.5 · Seedance · GPT Image 2.6 · GPT Astra')]
DT = '<div style="padding:28px 24px 28px 0;display:flex;flex-direction:column;gap:8px;min-width:0"><dt class="mono" style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#66655f">{}</dt><dd style="margin:0;font-size:17px;line-height:1.4">{}</dd></div>'
dl = ('<dl class="reveal g" style="margin:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));border-bottom:2px dashed #111111">'
      + ''.join(DT.format(e(a), e(b)) for a, b in facts) + '</dl>')

film = f'''<section class="bleed dk" style="background:#000000;color:#ffffff;margin-top:0"><div style="max-width:1376px;width:100%;margin:0 auto;box-sizing:border-box;padding:0 32px;padding-top:28px;padding-bottom:40px;display:flex;flex-direction:column;gap:18px"><div class="mono" style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#a3a3a0"><span style="display:flex;align-items:center;gap:8px"><span class="rec" style="width:8px;height:8px;border-radius:50%;background:#e23a2e"></span>Film · IN THE PICTURE · 1:15</span><span>Sound on</span></div><div class="reveal"><div style="max-width:1180px;margin:0 auto"><div style="aspect-ratio:16/9;border-radius:0;overflow:hidden;background:#000"><video src="{B('film')}" poster="{B('title')}" controls playsinline preload="none" aria-label="In the Picture, full film, 1 minute 15 seconds, no dialogue" style="width:100%;height:100%;object-fit:contain;display:block;background:#000"></video></div></div></div><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;align-items:center"><span class="mono" style="font-size:12px;color:#a3a3a0">The full film · a print shop in Brooklyn, one group portrait and the one face missing from it</span></div></div></section>'''

# How it was made: the storybook as a system, then the tools that answered to it
made = (SEC.replace('112px', '96px') + head2('* 01 · How it was made', 'Rules on paper,', 'then every shot',
                                              'I ran it like a design system: lock the characters, the beats and the timing first, then make every generated shot answer to them.')
        + grid(4, [card('01', 'Sketch', 'Every character started as a hand sketch, then became a portrait and a six-view turnaround with a performance note.'),
                   card('02', 'Board', 'A four-act outline and twenty boards, each with a timecode and one line of action, plus a plan for the sound.'),
                   card('03', 'Generate', 'Shots animated in Kling 4.5 and Seedance against the boards and turnarounds. The linocut sunburst sequence in GPT Image 2.6. GPT Astra alongside.'),
                   card('04', 'Cut', 'Edited to the timing the storybook set: 75 seconds, no dialogue, with the sound carrying the structure.', dark=True, mark='●')], '16px')
        + '</section>')

STRIP = ['street', 'hold', 'missing', 'wrong', 'bubble', 'negative', 'invite', 'signed']
BNAME = dict([('street', '01 · Puddle height'), ('hold', '02 · Everybody hold it'), ('missing', '03 · The missing face'), ('wrong', '07 · Wrong angle'),
              ('bubble', '09 · Through the bubble'), ('negative', '14 · The negative'), ('invite', '16 · An invitation'), ('signed', '20 · Signed')])
strip_items = ''.join(fig('b_' + k, BNAME[k], '836/470').replace('<figure class="reveal" style="margin:0;', '<figure class="reveal" style="margin:0;flex:0 0 min(440px,80vw);scroll-snap-align:start;') for k in STRIP)
boards = (SEC + head2('* 02 · Storyboards', 'Twenty panels,', 'timed to the second',
                      'Five pages of boards, each panel with a timecode and a single line of action. Eight of them here; four more sit beside their shots below.')
          + '<div style="display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:2px 2px 16px;scrollbar-width:thin">' + strip_items + '</div>'
          + '<span class="mono" style="font-size:12px;color:#66655f">Scroll sideways · 8 of 20 panels</span></section>')

PAIRS = [('polish', 'f_18', 'Polish'), ('surf', 'f_35.5', 'The paper surfer'), ('copies', 'f_47', 'More where that came from'), ('keeper', 'f_67', 'The keeper')]  # (board, poster still, title); clips are l_<board>
b2f = (SEC + head2('* 03 · Board to frame', 'From the page', 'to the screen',
                   'The drawn board on the left, the shot it became on the right.')
       + ''.join(grid(2, [fig('b_' + b, f'Board · {t}', '836/470'), loop('l_' + b, f, f'Film · {t}')], '0 16px') for b, f, t in PAIRS)
       + '</section>').replace('gap:0 16px">', 'gap:0 16px;margin-bottom:12px">')

CAST = [('mira', 'Mira', 'the photographer', 'Her eyes move first. Let her fingers loosen around the camera before the smile reaches her mouth.'),
        ('pip', 'Pip', 'the raccoon', 'His feet stop before his tail does. When he finally holds still, one open paw is all he needs.'),
        ('luma', 'Luma', 'the living lamp', 'Lead with the heels. Let the wax keep moving after the glass has stopped.'),
        ('poppy', 'Poppy', 'the optimist', 'Lead with her nose when she leans in. Let the ends of her bob swing past her cheeks as she stops.'),
        ('vera', 'Vera', 'the skeptic', 'Hold the jaw still and let one pupil follow the paw. Save her first real smile for the last portrait.'),
        ('inez', 'Inez', 'the printmaker', 'Play the stamp like a percussion instrument. The tiny printed version of Inez gets the wink.')]


def castfig(k, name, role, note):
    return ('<figure class="reveal" style="margin:0;display:flex;flex-direction:column;gap:12px;min-width:0">'
            f'<div class="media" style="aspect-ratio:1536/1024;background:#111"><img src="{B("t_" + k)}" alt="{e(name)}, {e(role)}: six-view turnaround" loading="lazy" '
            'style="width:100%;height:100%;object-fit:cover;object-position:center;display:block"></div>'
            f'<figcaption style="display:flex;flex-direction:column;gap:6px"><span class="serif" style="font-size:28px;line-height:1">{e(name)} <span class="it">{e(role)}</span></span>'
            f'<span style="font-size:17px;line-height:1.5;color:#3a3a3a">{e(note)}</span></figcaption></figure>')


cast = (SEC + head2('* 04 · The cast', 'Six turnarounds,', 'one direction each',
                    'Each character went from a hand sketch to a portrait, a six-view turnaround and a performance note written like animation direction.')
        + grid(3, [castfig(*c) for c in CAST], '40px 20px') + '</section>')

sound = (SEC + head2('* 05 · The sound of the shop', 'Scored by', 'the props', 'With no dialogue, the sound carries the structure. It was planned in the storybook, beat by beat.')
         + grid(3, [card('01', 'Shutter', 'A camera shutter starts the rhythm in the opening portrait.'),
                    card('02', 'Stamp', 'Inez’s rubber stamp takes it over when the print reaches her bench.'),
                    card('03', 'Silence', 'At the biggest collision the music drops out. A few soft notes return when Pip offers Mira his paw.', dark=True, mark='●')], '16px')
         + '</section>')

ink = (SEC + head2('* 06 · The ink sequence', 'A print shop', 'turns to linocut',
                   'When one stamp becomes a parade of copies, the film leaves 3D for a woodcut sunburst made in GPT Image 2.6, so the chaos is drawn in the shop’s own medium.')
       + grid(1, [fig('f_47', 'Film · the ink raccoons march across Vera', '16/9')]) + '</section>')

quote = SEC + '<p class="serif reveal" style="margin:0;max-width:1100px;font-size:clamp(34px,4vw,58px);line-height:1.02;font-weight:500">The one face she never gets to see in her photos is her own.</p></section>'

nexttime = (SEC + head2('* 07 · Next time', 'What I’d do', 'differently',
                        'A first film shows you where the system leaks. Three things I’m carrying into the next one.')
            + grid(3, [card('01', 'Lock the characters', 'The turnarounds were right, but faces drift from shot to shot. Next time every generation carries its character references, not just the hero shots.'),
                       card('02', 'Land the motive early', 'Mira’s sadness can read as a ruined photo instead of never being in one. One shot of a wall of portraits without her would set it up.'),
                       card('03', 'Give the ending room', 'The wax ride runs long and the last beats come fast. Seconds belong where the feeling is: Mira looking up, Vera’s first smile.', dark=True, mark='●')], '16px')
            + '</section>')

CR = '<div class="reveal" style="display:grid;grid-template-columns:200px minmax(0,1fr);gap:24px;padding:18px 0;border-top:1px solid #d9d8d3"><dt class="mono" style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#66655f;padding-top:3px">{}</dt><dd style="margin:0;font-size:18px;line-height:1.45">{}</dd></div>'
credits = (SEC + head2('* Credits', 'Who', 'made it') + '<dl style="margin:0;border-bottom:1px solid #d9d8d3">'
           + CR.format('Michael Leng', 'Story · character sketches · storyboards · direction')
           + CR.format('Tools', 'Kling 4.5 · Seedance · GPT Image 2.6 · GPT Astra')
           + CR.format('Format', 'AI-animated short, 2026') + '</dl></section>')

# ---------- index + footer: this page is 14 / 14 ----------
VOID_IX = re.search(r'<a href="Case-voidmatter\.dc\.html" class="ix".*?</a>', INDEX, re.S).group(0)
AMITY_IX = re.search(r'<a href="Case-amity\.dc\.html" class="ix".*?</a>', INDEX, re.S).group(0)


def ix_plain(href, img, label, title):  # a non-current index card, built from the voidmatter card
    return (VOID_IX.replace('Case-voidmatter.dc.html', href).replace('/_blob/5b9ab4450d0c32f66c5e2b4612691ca4', img)
            .replace('12 · Lab · Real-time', label).replace('Untitled (I–VIII)', title))


PIC = dict(href='Case-picture.dc.html', img=B('cover'), label='14 · Lab · Animated short', title='In the Picture')
pic_current = (AMITY_IX.replace('Case-amity.dc.html', PIC['href']).replace('/_blob/7cef7d8671244c3730901f87f18f271a', PIC['img'])
               .replace('13 · Lab · Novel &amp; world', PIC['label']).replace('Ask Me in Ten Years', PIC['title']))
amity_plain = ix_plain('Case-amity.dc.html', '/_blob/7cef7d8671244c3730901f87f18f271a', '13 · Lab · Novel &amp; world', 'Ask Me in Ten Years')
index = INDEX.replace(AMITY_IX, amity_plain)  # Lab piece: not part of the case-study sequence

footer = FOOTER
footer = footer.replace('href="Case-voidmatter.dc.html" class="pn btn back"', 'href="Case-amity.dc.html" class="pn btn back"', 1)
footer = footer.replace('/_blob/5b9ab4450d0c32f66c5e2b4612691ca4', '/_blob/7cef7d8671244c3730901f87f18f271a', 1)
footer = footer.replace('Previous case · 12 · Lab · Real-time', 'Previous case · 13 · Lab · Novel &amp; world').replace('</span> Untitled (I–VIII)</span>', '</span> Ask Me in Ten Years</span>')

top = (head.replace('Ask Me in Ten Years case study', 'In the Picture case study')
       .replace('Case study 13 / 13 · Lab · Novel &amp; world', 'Lab · Animated short')
       .replace('<a href="Work.dc.html" class="btn back mono allw"', '<a href="Main.dc.html#lab" class="btn back mono allw"', 1)
       .replace('<span class="arr">←</span> All work</a>', '<span class="arr">←</span> The lab</a>', 1))
body = (main_open + '\n' + dl + '\n' + film + '\n' + made + '\n' + boards + b2f + cast + sound + ink + quote + nexttime + '\n'
        + credits + '\n' + index + '\n' + footer + '\n</main>')
out = top + header + body + tail.replace('"height":6200', '"height":7600')
open(os.path.join(ROOT, 'design/Case-picture.dc.html'), 'w').write(out)
print('wrote design/Case-picture.dc.html', len(out))
