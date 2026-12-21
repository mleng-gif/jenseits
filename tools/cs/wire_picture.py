#!/usr/bin/env python3
"""Link In the Picture (Case-picture) into the Work index, every case's index strip and prev/next, the home Lab section and the Fx page list. Safe to re-run.

  python3 tools/cs/case_picture.py tools/cs/picture_assets.json && python3 tools/cs/wire_picture.py tools/cs/picture_assets.json
"""
import os, re, sys, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = lambda n: os.path.join(ROOT, 'design', n)
A = json.load(open(sys.argv[1]))
B = lambda k: '/_blob/' + A[k].split('.')[0]
AMITY_IMG = '/_blob/7cef7d8671244c3730901f87f18f271a'
COVER = B('cover')


def rw(name, fn):
    s = open(D(name)).read(); t = fn(s)
    if t != s: open(D(name), 'w').write(t); print('updated', name)


# 1 · every other case: counter, and the index strip gets a 14th card after Amity
for f in sorted(glob.glob(D('Case-*.dc.html'))):
    name = os.path.basename(f)
    if name == 'Case-picture.dc.html': continue
    def fix(s):
        s = re.sub(r'(Case study \d+) / 13', r'\1 / 14', s)
        if 'href="Case-picture.dc.html" class="ix"' not in s:
            void = re.search(r'<a href="Case-voidmatter\.dc\.html" class="ix" aria-current="false".*?</a>', s, re.S)
            amity = re.search(r'<a href="Case-amity\.dc\.html" class="ix".*?</a>', s, re.S)
            tpl = void.group(0) if void else None
            if tpl is None:  # on the voidmatter page itself, use yuanfen's card as the plain template
                y = re.search(r'<a href="Case-yuanfen\.dc\.html" class="ix" aria-current="false".*?</a>', s, re.S).group(0)
                tpl = (y.replace('Case-yuanfen.dc.html', 'Case-voidmatter.dc.html').replace('/_blob/93b475bbd26ec08ae8153da56866e507', '/_blob/5b9ab4450d0c32f66c5e2b4612691ca4')
                       .replace('11 · Lab · Interactive', '12 · Lab · Real-time').replace('yuánfèn 缘分', 'Untitled (I–VIII)'))
            card = (tpl.replace('Case-voidmatter.dc.html', 'Case-picture.dc.html').replace('/_blob/5b9ab4450d0c32f66c5e2b4612691ca4', COVER)
                    .replace('12 · Lab · Real-time', '14 · Lab · Animated short').replace('Untitled (I–VIII)', 'In the Picture'))
            s = s.replace(amity.group(0), amity.group(0) + card)
        return s
    rw(name, fix)


# 2 · Amity now leads to In the Picture; Yahoo Finance now follows it
def amity(s):
    s = s.replace('<a href="Case-yf.dc.html" class="btn mono" data-fxfill="inv"', '<a href="Case-picture.dc.html" class="btn mono" data-fxfill="inv"', 1)
    s = s.replace('<a href="Case-yf.dc.html" class="pn btn"', '<a href="Case-picture.dc.html" class="pn btn"', 1)
    s = re.sub(r'(<a href="Case-picture\.dc\.html" class="pn btn".*?<img src=")/_blob/e71226b7539e88b825d0a55974b43fc8', r'\1' + COVER, s, count=1, flags=re.S)
    s = s.replace('Next case · 01 · Design &amp; motion systems</span><span class="serif" style="font-size:clamp(40px,4.4vw,64px);line-height:.95">Yahoo Finance',
                  'Next case · 14 · Lab · Animated short</span><span class="serif" style="font-size:clamp(40px,4.4vw,64px);line-height:.95">In the Picture')
    return s


def yf(s):
    s = s.replace('<a href="Case-amity.dc.html" class="pn btn back"', '<a href="Case-picture.dc.html" class="pn btn back"', 1)
    s = re.sub(r'(<a href="Case-picture\.dc\.html" class="pn btn back".*?<img src=")' + AMITY_IMG, r'\1' + COVER, s, count=1, flags=re.S)
    s = s.replace('Previous case · 13 · Lab · Novel &amp; world', 'Previous case · 14 · Lab · Animated short')
    s = s.replace('</span> Ask Me in Ten Years</span>', '</span> In the Picture</span>', 1)
    return s


rw('Case-amity.dc.html', amity)
rw('Case-yf.dc.html', yf)

# 3 · Work index: count, lab tally and the data row
ROW = ('{"n": "14", "key": "picture", "title": "In the", "dim": "Picture", "disc": "lab", "dlab": "Lab", "cat": "Lab · Animated short", '
       '"role": "Story · boards · direction", "stat": "1:15 · 20 boards · 6 characters", "url": "Case-picture.dc.html", "img": "' + B('title') + '", '
       '"lede": "My first AI-animated short: a raccoon, a lava lamp and a photographer who is never in her own photos. Written and boarded in full before a single shot was generated.", "lk": "none"}')


def work(s):
    s = s.replace('Index · 13 case studies', 'Index · 14 case studies').replace('Lab · 13 pieces', 'Lab · 14 pieces')
    s = s.replace('Lab</dt><dd class="serif" style="margin:0;font-size:40px;line-height:1">03', 'Lab</dt><dd class="serif" style="margin:0;font-size:40px;line-height:1">04')
    if '"key": "picture"' not in s:
        i = s.index('{"n": "13", "key": "amity"'); j = s.index('}', i) + 1
        s = s[:j] + ', ' + ROW + s[j:]
    return s


rw('Work.dc.html', work)

# 4 · Home: featured card under Ask Me in Ten Years, and a 14th row in the lab index
CARD = f'''
<a href="Case-picture.dc.html" data-cursor="Watch" class="lift reveal" style="display:flex;flex-direction:column;gap:20px;margin-top:24px">
<div class="g" style="display:grid;grid-template-columns:minmax(0,2.2fr) minmax(0,1fr) minmax(0,1fr);gap:16px;align-items:stretch">
<div style="position:relative;overflow:hidden;aspect-ratio:16/9;background:#111"><img src="{B('title')}" alt="Title card: In the Picture, over a rainy Brooklyn shop window" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block">
<span class="mono" style="position:absolute;top:20px;left:20px;padding:6px 10px;background:#1f1f1f;color:#ffffff;font-size:12px;letter-spacing:.06em">14 / ANIMATED SHORT · 2026</span></div>
<div style="position:relative;overflow:hidden;background:#111"><img src="{B('b_keeper')}" alt="Storyboard: the keeper, the friends squeezed into one frame" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block"></div>
<div style="position:relative;overflow:hidden;background:#111"><img src="{B('f_47')}" alt="The linocut sequence: ink raccoons march across Vera" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block"></div>
</div>
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:16px;border-top:1px solid #111111;padding-top:18px"><h3 class="serif" style="margin:0;font-size:52px;line-height:1">In the <span class="it" style="color:#8e8c81">Picture</span></h3><span class="mono" style="font-size:13px">1:15 film · 20 storyboards · 6 character turnarounds</span></div>
<p style="margin:0;font-size:17px;line-height:1.55;max-width:760px">My first AI-animated short: a raccoon, a lava lamp and a photographer who is never in her own photos. Written, boarded and cast in a full storybook before a single shot was generated.</p>
</a>
'''
LABROW = (f"      ['14', 'In the Picture', 'My first AI-animated short, from storybook to finished film.', 'Animated short · 1:15', '2026', 'Case-picture.dc.html', '{A['cover'].split('.')[0]}', 'Film'],\n")


def main(s):
    if 'href="Case-picture.dc.html"' not in s:
        i = s.index('<a href="Case-amity.dc.html" data-cursor="Read"'); j = s.index('</a>', i) + 4
        s = s[:j] + CARD + s[j:]
    if "'Case-picture.dc.html'" not in s:
        i = s.index("['13', 'Ask Me in Ten Years, the world'"); j = s.index('\n', i) + 1
        s = s[:j] + LABROW + s[j:]
    s = s.replace('Thirteen shaders, toys, tools and worlds', 'Fourteen shaders, toys, tools, worlds and films')
    s = s.replace('13 comps · hover to preview', '14 comps · hover to preview').replace('<sc-for list="{{ lab }}" as="p" hint-placeholder-count="13">', '<sc-for list="{{ lab }}" as="p" hint-placeholder-count="14">')
    return s


rw('Main.dc.html', main)

# 5 · the halftone cut knows the new page
rw('Fx.dc.html', lambda s: s if "'Case-picture.dc.html'" in s else s.replace("'Case-amity.dc.html': 'Ask Me in Ten Years',", "'Case-amity.dc.html': 'Ask Me in Ten Years', 'Case-picture.dc.html': 'In the Picture',"))

# 6 · the Work page's "More in the lab" card counts the home lab index (now 14 rows)
rw('Work.dc.html', lambda s: s.replace('Lab · 13 pieces', 'Lab · 14 pieces'))
