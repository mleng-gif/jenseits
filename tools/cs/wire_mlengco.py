#!/usr/bin/env python3
"""Link michael_leng_portfolio.aep (Case-mlengco) into the site as case 15 / 15: every case's counter and index strip, the
In the Picture -> mlengco -> Yahoo Finance prev/next, the Work index row and lab tally, the home Lab row 04 (which used to link
out to the live site), the Fx page list and the canvas boards. Safe to re-run.

  python3 tools/cs/case_mlengco.py tools/cs/mlengco_assets.json && python3 tools/cs/wire_mlengco.py tools/cs/mlengco_assets.json
"""
import os, re, sys, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = lambda n: os.path.join(ROOT, 'design', n)
A = json.load(open(sys.argv[1]))
B = lambda k: '/_blob/' + A[k].split('.')[0]
COVER = B('cover')
ZW = '\u200b'
NAME = 'michael_leng_portfolio.aep'
CARD_TITLE = 'michael_' + ZW + 'leng_' + ZW + 'portfolio.aep'
LABEL = '15 · Lab · Interactive site'
YF_IMG = '/_blob/e71226b7539e88b825d0a55974b43fc8'


def rw(name, fn):
    s = open(D(name)).read(); t = fn(s)
    if t != s: open(D(name), 'w').write(t); print('updated', name)


def pic_cover(s):
    m = re.search(r'<a href="Case-picture\.dc\.html" class="ix".*?<img src="(/_blob/[0-9a-f]+)"', s, re.S)
    return m.group(1)


# plain (non-current) index cards to copy from: (href, label, title)
TEMPLATES = [('Case-voidmatter.dc.html', '12 · Lab · Real-time', 'Untitled (I–VIII)'), ('Case-yuanfen.dc.html', '11 · Lab · Interactive', 'yuánfèn 缘分')]


# 1 · every other case: counter, and a 15th card in the index strip after In the Picture
for f in sorted(glob.glob(D('Case-*.dc.html'))):
    name = os.path.basename(f)
    if name == 'Case-mlengco.dc.html': continue
    def fix(s):
        s = re.sub(r'(Case study \d+) / 14', r'\1 / 15', s)
        if 'href="Case-mlengco.dc.html" class="ix"' not in s:
            for href, lab, title in TEMPLATES:
                m = re.search(r'<a href="' + re.escape(href) + r'" class="ix" aria-current="false".*?</a>', s, re.S)
                if m: break
            tpl = m.group(0)
            img = re.search(r'<img src="(/_blob/[0-9a-f]+)"', tpl).group(1)
            card = (tpl.replace(href, 'Case-mlengco.dc.html').replace(img, COVER).replace(lab, LABEL).replace(title, CARD_TITLE))
            pic = re.search(r'<a href="Case-picture\.dc\.html" class="ix".*?</a>', s, re.S)
            s = s.replace(pic.group(0), pic.group(0) + card)
        return s
    rw(name, fix)


# 2 · In the Picture now leads to this case; Yahoo Finance now follows it
def picture(s):
    s = s.replace('<a href="Case-yf.dc.html" class="btn mono"', '<a href="Case-mlengco.dc.html" class="btn mono"', 1)
    s = s.replace('<a href="Case-yf.dc.html" class="pn btn"', '<a href="Case-mlengco.dc.html" class="pn btn"', 1)
    s = re.sub(r'(<a href="Case-mlengco\.dc\.html" class="pn btn".*?<img src=")' + YF_IMG, r'\1' + COVER, s, count=1, flags=re.S)
    s = s.replace('Next case · 01 · Design &amp; motion systems</span><span class="serif" style="font-size:clamp(40px,4.4vw,64px);line-height:.95">Yahoo Finance',
                  'Next case · ' + LABEL + '</span><span class="serif" style="font-size:clamp(40px,4.4vw,64px);line-height:.95;overflow-wrap:anywhere">' + CARD_TITLE)
    return s


def yf(s):
    pc = pic_cover(s)
    s = s.replace('<a href="Case-picture.dc.html" class="pn btn back"', '<a href="Case-mlengco.dc.html" class="pn btn back"', 1)
    s = re.sub(r'(<a href="Case-mlengco\.dc\.html" class="pn btn back".*?<img src=")' + pc, r'\1' + COVER, s, count=1, flags=re.S)
    s = s.replace('Previous case · 14 · Lab · Animated short', 'Previous case · ' + LABEL)
    s = s.replace('</span> In the Picture</span>', '</span> ' + CARD_TITLE + '</span>', 1)
    return s


rw('Case-picture.dc.html', picture)
rw('Case-yf.dc.html', yf)

# 3 · Work index: count, lab tally and the data row
ROW = json.dumps(dict(n='15', key='mlengco', title='michael_' + ZW + 'leng_', dim='portfolio.aep', disc='lab', dlab='Lab', cat='Lab · Interactive site',
                      role='Design · direction · built with AI', stat='19 stops · 14 layers · 1:57', url='Case-mlengco.dc.html', img=COVER,
                      lede='My own site as an After Effects comp: a 3D path through my career that you scroll, play or scrub, with the timeline as the career itself.',
                      lk='none'), ensure_ascii=False)


def work(s):
    s = s.replace('Index · 14 case studies', 'Index · 15 case studies')
    s = s.replace('Lab</dt><dd class="serif" style="margin:0;font-size:40px;line-height:1">04', 'Lab</dt><dd class="serif" style="margin:0;font-size:40px;line-height:1">05')
    s = re.sub(r', \{"n": "15", "key": "mlengco"[^}]*\}', '', s)  # replace, don't duplicate, on re-runs
    if '"key": "mlengco"' not in s:
        i = s.index('{"n": "14", "key": "picture"'); j = s.index('}', i) + 1
        s = s[:j] + ', ' + ROW + s[j:]
    return s


rw('Work.dc.html', work)

# 4 · Home: Lab row 04 now opens the case study instead of the live site
OLD04 = re.compile(r"\['04', 'michael_leng_portfolio\.aep', '[^']*', '[^']*', '2026', '[^']*', '[0-9a-f]+', 'Interface'\]")
NEW04 = (f"['04', '{NAME}', 'My site as an After Effects comp: a 3D path through my career, with the timeline as the career.', "
         f"'Three.js · scroll-scrubbed comp', '2026', 'Case-mlengco.dc.html', '{COVER.split('/')[-1]}', 'Interface']")
rw('Main.dc.html', lambda s: OLD04.sub(NEW04, s, count=1))

# 5 · the halftone cut knows the new page
rw('Fx.dc.html', lambda s: s if "'Case-mlengco.dc.html'" in s else s.replace("'Case-picture.dc.html': 'In the Picture',", "'Case-picture.dc.html': 'In the Picture', 'Case-mlengco.dc.html': '" + NAME + "',"))


# 6 · canvas boards: both Lab cases sit on the Personal work page
def canvas(s):
    d = json.loads(s); b = d['boards']
    b.setdefault('Case-picture.dc.html', {'expand': 'fill', 'h': 7600, 'is_interactive': True, 'page': 'personal', 'title': 'Case study — In the Picture', 'w': 1440, 'x': 4560, 'y': 0})
    b.setdefault('Case-mlengco.dc.html', {'expand': 'fill', 'h': 7400, 'is_interactive': True, 'page': 'personal', 'title': 'Case study — ' + NAME, 'w': 1440, 'x': 6080, 'y': 0})
    for k in ('Case-picture.dc.html', 'Case-mlengco.dc.html'):
        if k not in d['order']: d['order'].insert(d['order'].index('Case-amity.dc.html') + 1 + (k == 'Case-mlengco.dc.html'), k)
    d['notes']['personal']['maxW'] = 7520
    return json.dumps(d, indent=2, ensure_ascii=False) + '\n'


rw('canvas.json', canvas)
