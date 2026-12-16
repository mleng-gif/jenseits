#!/usr/bin/env python3
"""Build the static Jenseits site from the design's page files.

  python3 build.py            # reads design/*.dc.html, writes public/*.html (media stays in public/assets/)

Each page template + its components are inlined into one HTML file and booted by
public/dc-lite.js. Asset URLs (/_blob/<id>) and page links (*.dc.html) are rewritten
to the site's own paths.
"""
import os, re, shutil, html

ROOT = os.path.dirname(os.path.abspath(__file__))
DESIGN, OUT = os.path.join(ROOT, 'design'), os.path.join(ROOT, 'public')
ASSETS = os.path.join(OUT, 'assets')  # media lives here directly; named <asset id>.<ext>
SITE = os.environ.get('SITE_URL', 'https://www.jenseits.xyz')

ROUTES = {'Main': ('index.html', '/'), 'Work': ('work/index.html', '/work'), 'Studio': ('studio.html', '/studio')}
for f in sorted(os.listdir(DESIGN)):
    m = re.match(r'Case-([a-z]+)\.dc\.html$', f)
    if m:
        ROUTES['Case-' + m.group(1)] = (f'work/{m.group(1)}.html', f'/work/{m.group(1)}')
COMPONENTS = ['Halftone', 'Ticker', 'LogoSting', 'Embed', 'Fx']
ASSET_EXT = {f.split('.')[0]: f for f in os.listdir(ASSETS)}


def rewrite(text):
    text = re.sub(r'(Main|Work|Studio|Case-[a-z]+)\.dc\.html(#[\w-]+)?', lambda m: ROUTES[m.group(1)][1] + (m.group(2) or ''), text)
    text = re.sub(r'/?_blob/([0-9a-f]{32})', lambda m: '/assets/' + ASSET_EXT[m.group(1)], text)
    text = text.replace("'/_blob/'", "'/assets/'")
    for host in ('https://jenseits-puce.vercel.app', 'https://www.jenseits.xyz'):
        text = text.replace(host + '/play/', '/play/').replace(host + '/resume.pdf', '/resume.pdf')
    text = re.sub(r"(['\"])([0-9a-f]{32})\1", lambda m: m.group(1) + ASSET_EXT.get(m.group(2), m.group(2)) + m.group(1), text)
    return text


def parts(name):
    s = open(os.path.join(DESIGN, name + '.dc.html')).read()
    body = re.search(r'<x-dc>(.*)</x-dc>', s, re.S).group(1)
    sc = re.search(r'<script type="text/x-dc" data-dc-script data-props=\'(.*?)\'>(.*?)</script>', s, re.S)
    title = re.search(r'<title>(.*?)</title>', s, re.S)
    return rewrite(body), sc.group(1), rewrite(sc.group(2)), (title.group(1) if title else 'Jenseits')


META = {
    'Main': 'Jenseits is the studio of Michael Leng: Emmy-winning broadcast design, brand film and motion systems, carried all the way through to working code. Brooklyn, NY.',
    'Work': 'Case studies from CBS Sports, Public.com, Fubo, Cash App, Intuit, PBS Space Time and more, plus live real-time pieces.',
    'Studio': 'About Jenseits LLC, the Brooklyn motion and creative-technology studio of Michael Leng.',
}


# Mid-transition the last page ends on black: hold this one black until Fx has drawn its cover, so nothing flashes light
ARRIVE = '''<script>try{var j=sessionStorage.getItem('jzfx'),h=document.documentElement;if(j&&Date.now()-JSON.parse(j.slice(5)).at<8000){h.style.background='#000';addEventListener('DOMContentLoaded',function(){setTimeout(function(){h.style.background=''},0)})}}catch(e){}</script>'''


def page(name):
    body, props, code, title = parts(name)
    used = [c for c in COMPONENTS if f'name="{c}"' in body]
    defs = []
    for c in used:
        cb, cp, cc, _ = parts(c)
        defs.append(f'<template data-dc="{c}">{cb}</template>\n<script type="text/x-dc" data-for="{c}" data-props=\'{cp}\'>{cc}</script>')
    out, url = ROUTES[name]
    desc = META.get(name)
    if not desc:
        m = re.search(r'<p class="rise"[^>]*>(.*?)</p>', body, re.S)
        desc = html.unescape(re.sub('<[^>]+>', '', m.group(1))).strip() if m else META['Main']
    plain = html.unescape(title)
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(plain)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(plain)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}{url}">
<meta property="og:image" content="{SITE}/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121212">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>html{{background:#f3f3f1}}body{{margin:0}}</style>
{ARRIVE}
<script src="/dc-lite.js" defer></script>
<script defer src="/_vercel/insights/script.js"></script>
</head>
<body>
<div data-dc-root="{name}"><noscript><div style="padding:48px;font-family:system-ui,sans-serif">Jenseits, the studio of Michael Leng. This site needs JavaScript to run.</div></noscript></div>
<template data-dc="{name}">{body}</template>
<script type="text/x-dc" data-for="{name}" data-props='{props}'>{code}</script>
{chr(10).join(defs)}
</body>
</html>
'''
    path = os.path.join(OUT, out)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(doc)
    return out, len(doc)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    shutil.copy(os.path.join(ROOT, 'src', 'dc-lite.js'), os.path.join(OUT, 'dc-lite.js'))
    for f in os.listdir(os.path.join(ROOT, 'src', 'static')):
        shutil.copy(os.path.join(ROOT, 'src', 'static', f), os.path.join(OUT, f))
    for name in ROUTES:
        print(page(name))
    urls = ''.join(f'<url><loc>{SITE}{u}</loc></url>' for _, u in ROUTES.values() if u != '/work/yf')  # password-gated
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /work/yf\nSitemap: {SITE}/sitemap.xml\n')
    import subprocess, sys
    subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'gen_gate.py')], check=True)
