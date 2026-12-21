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
         ('Pre-production', 'Outline · 20 boards · 6 turnarounds'), ('Year', '2026')]
DT = '<div style="padding:28px 24px 28px 0;display:flex;flex-direction:column;gap:8px;min-width:0"><dt class="mono" style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#66655f">{}</dt><dd style="margin:0;font-size:17px;line-height:1.4">{}</dd></div>'
dl = ('<dl class="reveal g" style="margin:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));border-bottom:2px dashed #111111">'
      + ''.join(DT.format(e(a), e(b)) for a, b in facts) + '</dl>')

film = f'''<section class="bleed dk" style="background:#000000;color:#ffffff;margin-top:0"><div style="max-width:1376px;width:100%;margin:0 auto;box-sizing:border-box;padding:0 32px;padding-top:28px;padding-bottom:40px;display:flex;flex-direction:column;gap:18px"><div class="mono" style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#a3a3a0"><span style="display:flex;align-items:center;gap:8px"><span class="rec" style="width:8px;height:8px;border-radius:50%;background:#e23a2e"></span>Film · IN THE PICTURE · 1:15</span><span>Sound on</span></div><div class="reveal"><div style="max-width:1180px;margin:0 auto"><div style="aspect-ratio:16/9;border-radius:0;overflow:hidden;background:#000"><video src="{B('film')}" poster="{B('poster')}" controls playsinline preload="none" aria-label="In the Picture, full film, 1 minute 15 seconds, no dialogue" style="width:100%;height:100%;object-fit:contain;display:block;background:#000"></video></div></div></div><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;align-items:center"><span class="mono" style="font-size:12px;color:#a3a3a0">The full film · a print shop in Brooklyn, one group portrait and the one face missing from it</span></div></div></section>'''

how = (SEC.replace('112px', '96px') + head2('* How it came together', 'Story first,', 'shots last') + grid(3, [
    card('01', 'Idea', 'A photographer who gets everyone into the picture except herself. Her friends need a mirror; all they have is a lava lamp with a silver cap.'),
    card('02', 'Storybook', 'Before generating anything: a four-act outline, twenty boards timed to the second, turnarounds for all six characters, performance notes and a plan for the sound.'),
    card('03', 'Film', 'Every shot generated against the boards and the turnarounds, then cut to the timing the storybook set: 75 seconds, no dialogue.', dark=True, mark='●'),
], '16px') + '</section>')

STAT = '<div class="reveal" style="display:flex;flex-direction:column;gap:12px;padding:28px 24px 28px 0;border-top:2px solid #111111"><span class="serif" style="font-size:clamp(44px,4.6vw,72px);line-height:.85">{}</span><span style="font-size:15px;line-height:1.45;color:#3a3a3a">{}</span></div>'
stats = (SEC.replace('112px', '96px') + '<div class="g" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 24px">'
         + ''.join(STAT.format(e(a), e(b)) for a, b in [('20', 'Storyboard panels, each timed to the second'), ('6', 'Characters, each with a turnaround and performance notes'),
                                                        ('4', 'Acts in a 90-second outline, cut to 75'), ('0', 'Lines of dialogue')]) + '</div></section>')

story = (SEC + head2('* 01 · The story', 'One face', 'short',
                     'A raccoon wants the photographer in the group picture. All he needs is a mirror. What he has is a lava lamp.')
         + grid(4, [card('00:00', 'A ruined portrait', 'Mira gets everyone else in the picture. Pip’s tail gets in the way. He catches a falling print, sees a glint on the lamp and has an idea.'),
                    card('00:22', 'The studio tilts', 'A tail makes a fine polishing cloth. While the friends try to aim the new mirror, gravity slips and Poppy pokes a bubble loose.'),
                    card('00:41', 'A runaway print', 'Pip surfs the photo to Inez’s workbench. One stamp becomes a parade of copies. Vera sneezes them through a tunnel of film.'),
                    card('01:08', 'Room for everyone', 'Pip reaches through the chaos. Mira lowers the camera just far enough to see her own smile. Inez adds one final face in ink.', dark=True, mark='●')], '16px')
         + '</section>')

BOARDS = [('street', '01 · Puddle height'), ('hold', '02 · Everybody hold it'), ('missing', '03 · The missing face'), ('glint', '04 · A glint'),
          ('polish', '05 · Polish'), ('left', '06 · A little to the left'), ('wrong', '07 · Wrong angle'), ('wax', '08 · Loose wax'),
          ('bubble', '09 · Through the bubble'), ('thread', '10 · Pull the thread'), ('surf', '11 · The paper surfer'), ('dryland', '12 · Dry land'),
          ('copies', '13 · More where that came from'), ('negative', '14 · The negative'), ('splat', '15 · Splat'), ('invite', '16 · An invitation'),
          ('lookup', '17 · Look up'), ('keeper', '18 · The keeper'), ('inez', '19 · One more'), ('signed', '20 · Signed')]
boards = (SEC + head2('* 02 · Storyboards', 'Twenty panels,', 'timed to the second',
                      'Five pages of boards, each panel with a timecode and a single line of action. They set the pace of the cut and gave every generation a target frame.')
          + grid(4, [fig('b_' + k, c, '836/470') for k, c in BOARDS], '24px 16px') + '</section>')

PAIRS = [('polish', 'f_18', 'Polish'), ('surf', 'f_35.5', 'The paper surfer'), ('copies', 'f_47', 'More where that came from'), ('keeper', 'f_67', 'The keeper')]  # (board, poster still, title); clips are l_<board>
b2f = (SEC + head2('* 03 · Board to frame', 'From the page', 'to the screen',
                   'The boards are drawn; the film is rendered. Holding the composition, the eyeline and the joke of each panel is what keeps a generated shot on story.')
       + ''.join(grid(2, [fig('b_' + b, f'Board · {t}', '836/470'), loop('l_' + b, f, f'Film · {t}')], '0 16px') for b, f, t in PAIRS)
       + '</section>').replace('gap:0 16px">', 'gap:0 16px;margin-bottom:12px">')

CAST = [('mira', 'Mira · the photographer', 'Her eyes move first. Let her fingers loosen around the camera before the smile reaches her mouth.'),
        ('pip', 'Pip · the raccoon', 'His feet stop before his tail does. When he finally holds still, one open paw is all he needs.'),
        ('luma', 'Luma · the living lamp', 'Lead with the heels. Let the wax keep moving after the glass has stopped.'),
        ('poppy', 'Poppy · the optimist', 'Lead with her nose when she leans in. Let the ends of her bob swing past her cheeks as she stops.'),
        ('vera', 'Vera · the skeptic', 'Hold the jaw still and let one pupil follow the paw. Save her first real smile for the last portrait.'),
        ('inez', 'Inez · the printmaker', 'Play the stamp like a percussion instrument. The tiny printed version of Inez gets the wink.')]
cast = (SEC + head2('* 04 · The cast', 'Six turnarounds,', 'one direction each',
                    'Every character got a portrait, a six-view turnaround and a performance note written like animation direction, so each shot had a reference to hold and a beat to play.')
        + grid(3, [fig('t_' + k, f'{n} — {note}', '1536/1024') for k, n, note in CAST]) + '</section>')

sound = (SEC + head2('* 05 · The sound of the shop', 'Scored by', 'the props', 'With no dialogue, the sound carries the structure. It was planned in the storybook, beat by beat.')
         + grid(3, [card('01', 'Shutter', 'A camera shutter starts the rhythm in the opening portrait.'),
                    card('02', 'Stamp', 'Inez’s rubber stamp takes it over when the print reaches her bench.'),
                    card('03', 'Silence', 'At the biggest collision the music drops out. A few soft notes return when Pip offers Mira his paw.', dark=True, mark='●')], '16px')
         + '</section>')

ink = (SEC + head2('* 06 · The ink sequence', 'A print shop', 'turns to linocut',
                   'When one stamp becomes a parade of copies, the film leaves 3D for a woodcut look, so the chaos is drawn in the shop’s own medium.')
       + grid(1, [fig('f_47', 'Film · the ink raccoons march across Vera', '16/9')]) + '</section>')

quote = SEC + '<p class="serif reveal" style="margin:0;max-width:1100px;font-size:clamp(34px,4vw,58px);line-height:1.02;font-weight:500">The one face she never gets to see in her photos is her own.</p></section>'

CR = '<div class="reveal" style="display:grid;grid-template-columns:200px minmax(0,1fr);gap:24px;padding:18px 0;border-top:1px solid #d9d8d3"><dt class="mono" style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#66655f;padding-top:3px">{}</dt><dd style="margin:0;font-size:18px;line-height:1.45">{}</dd></div>'
credits = (SEC + head2('* Credits', 'Who', 'made it') + '<dl style="margin:0;border-bottom:1px solid #d9d8d3">'
           + CR.format('Michael Leng', 'Story · storyboards · character design · direction') + CR.format('Format', 'AI-animated short, 2026') + '</dl></section>')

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
body = (main_open + '\n' + dl + '\n' + film + '\n' + how + '\n' + stats + story + boards + b2f + cast + sound + ink + quote + '\n'
        + credits + '\n' + index + '\n' + footer + '\n</main>')
out = top + header + body + tail.replace('"height":6200', '"height":7600')
open(os.path.join(ROOT, 'design/Case-picture.dc.html'), 'w').write(out)
print('wrote design/Case-picture.dc.html', len(out))
