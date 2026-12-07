"""Retro-future restyle for the Jenseits design files (70s NASA / space-age).
Usage: python3 retro.py <dir-with-.dc.html>   (idempotent: skips files already marked)
"""
import os, re, sys

MARK = '<!-- retro-future v1 -->'
HEX = {
    '#121212': '#17140f', '#f3f3f1': '#efe8d8', '#ed1c24': '#f0541e', '#0b0b0b': '#0e0c09', '#141414': '#16120d',
    '#eeeeec': '#f1e6cf', '#6a6a6a': '#716857', '#3a3a3a': '#3c362c', '#d9d9d6': '#d6cbb4', '#e6e6e2': '#e5dbc5',
    '#cfcfcc': '#d9cfbb', '#a3a3a0': '#a99f8c', '#9a9a96': '#a0967f', '#8f8f8c': '#968c79', '#e9e9e5': '#e7ddc8',
    '#1f1f1f': '#221d16', '#7a7a7a': '#857b69', '#b4b4b0': '#bbb19c', '#cfcfcb': '#d2c7b0', '#e4e4e0': '#e3d9c2',
    '#c4c4c0': '#c9bea7', '#1b1b1b': '#1f1a13', '#bdbdb9': '#c3b8a1', '#f2f2f2': '#efe8d8', '#111111': '#15120d',
    '#2c2c2c': '#2e281f', '#111': '#15120d',
}
RGBA = {'rgba(11,11,11': 'rgba(14,12,9', 'rgba(243,243,241': 'rgba(239,232,216', 'rgba(237,28,36': 'rgba(240,84,30'}
FONTS_LINK = 'family=Unbounded:wght@500;700;800&family=Jost:wght@400;500;600&family=Space+Mono:wght@400;700'
DISPLAY_SCALE = 0.72

EXTRA_CSS = """
.stripes{display:grid;grid-template-rows:repeat(3,7px);gap:3px;padding:3px 0;background:#efe8d8}.stripes i:nth-child(1){background:#f0541e}.stripes i:nth-child(2){background:#f4a340}.stripes i:nth-child(3){background:#2f6e6c}
header.dk>div:not([style*="absolute"]){position:relative;z-index:2}
.orbit{position:absolute;z-index:1;right:-8%;top:-14%;width:min(64vw,880px);height:auto;opacity:.55;pointer-events:none;mix-blend-mode:screen}
.orbit .spin{transform-origin:300px 300px;animation:orbit 90s linear infinite}.orbit .spin2{transform-origin:300px 300px;animation:orbit 40s linear infinite reverse}
@keyframes orbit{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.orbit .spin,.orbit .spin2{animation:none}}
.serif{font-weight:700!important;letter-spacing:-0.015em!important}"""

ORBIT = ('<svg class="orbit" viewBox="0 0 600 600" aria-hidden="true" fill="none">'
         '<g stroke="#efe8d8" stroke-width="1"><circle cx="300" cy="300" r="286" stroke-opacity=".18"/>'
         '<circle cx="300" cy="300" r="232" stroke-opacity=".28" stroke-dasharray="2 6"/>'
         '<ellipse cx="300" cy="300" rx="270" ry="96" stroke-opacity=".35" transform="rotate(-24 300 300)"/>'
         '<ellipse cx="300" cy="300" rx="190" ry="62" stroke-opacity=".25" stroke-dasharray="4 5" transform="rotate(32 300 300)"/>'
         '<path d="M300 0v24M300 576v24M0 300h24M576 300h24" stroke-opacity=".5"/></g>'
         '<circle cx="300" cy="300" r="42" fill="#f4a340" fill-opacity=".9"/><circle cx="300" cy="300" r="42" stroke="#efe8d8" stroke-opacity=".4"/>'
         '<g class="spin"><circle cx="300" cy="14" r="9" fill="#f0541e"/><path d="M300 14 L300 300" stroke="#f0541e" stroke-opacity=".35" stroke-dasharray="2 4"/></g>'
         '<g class="spin2"><circle cx="532" cy="300" r="5" fill="#efe8d8"/></g>'
         '<g fill="#efe8d8" fill-opacity=".6" font-family="Space Mono,monospace" font-size="11" letter-spacing="1">'
         '<text x="312" y="40">TRAJ. 01</text><text x="34" y="296">T+00:00</text></g></svg>')
STRIPES = '<div class="stripes" aria-hidden="true"><i></i><i></i><i></i></div>'


def scale_size(style):
    def num(m):
        v = float(m.group(1)) * DISPLAY_SCALE
        return (f'{v:.1f}'.rstrip('0').rstrip('.')) + m.group(2)
    return re.sub(r'font-size:([^;"]+)', lambda m: 'font-size:' + re.sub(r'(\d+(?:\.\d+)?)(px|vw)', num, m.group(1)), style)


def restyle(s, name):
    if MARK in s:
        return s, False
    for k, v in HEX.items():
        s = re.sub(re.escape(k) + r'(?![0-9a-fA-F])', v, s, flags=re.I)
    for k, v in RGBA.items():
        s = s.replace(k, v)
    if name != 'LogoSting.dc.html':  # the wordmark keeps its own typeface
        s = re.sub(r'family=Oswald:wght@[\d;]+(&family=Inter:wght@[\d;]+)?(&family=IBM\+Plex\+Mono:wght@[\d;]+)?', FONTS_LINK, s)
        s = s.replace("'Oswald','Arial Narrow',sans-serif", "'Unbounded','Arial Black',sans-serif")
        s = s.replace("Oswald,Arial Narrow,sans-serif", "Unbounded,Arial Black,sans-serif")
        s = s.replace("'Inter',system-ui,sans-serif", "'Jost',system-ui,sans-serif").replace("'Inter',sans-serif", "'Jost',sans-serif")
        s = s.replace("'IBM Plex Mono',ui-monospace,monospace", "'Space Mono',ui-monospace,monospace").replace("'IBM Plex Mono',monospace", "'Space Mono',monospace")
        # display type: Unbounded is far wider than Oswald, so scale every .serif size down
        s = re.sub(r'<([a-z0-9]+)([^>]*\bclass="[^"]*\bserif\b[^"]*"[^>]*)>', lambda m: '<' + m.group(1) + re.sub(r'style="([^"]*)"', lambda t: 'style="' + scale_size(t.group(1)) + '"', m.group(2)) + '>', s)
        s = re.sub(r'(\.serif[^{]*\{[^}]*?)font-size:([^;}]+)', lambda m: m.group(1) + 'font-size:' + re.sub(r'(\d+(?:\.\d+)?)(px|vw)', lambda n: f'{float(n.group(1)) * DISPLAY_SCALE:.1f}'.rstrip('0').rstrip('.') + n.group(2), m.group(2)), s)
        if '</style>' in s:
            s = s.replace('</style>', EXTRA_CSS + '\n</style>', 1)
        # mission language in the case nav
        s = re.sub(r'Case study (\d\d) / (\d\d)', r'Mission \1 / \2', s)
        # stripes under the first hero, orbit inside dark heroes
        hero = re.search(r'<header[^>]*class="dk"[^>]*>', s)
        if hero:
            end = s.find('</header>', hero.end())
            if end > 0 and 'class="stripes"' not in s:
                s = s[:end + 9] + '\n' + STRIPES + s[end + 9:]
            tag = hero.group(0)
            newtag = tag if 'position:relative' in tag else tag.replace('style="', 'style="position:relative;overflow:hidden;', 1)
            s = s.replace(tag, newtag + ORBIT, 1)
    s = s.replace('<x-dc>', '<x-dc>\n' + MARK, 1)
    return s, True


if __name__ == '__main__':
    d = sys.argv[1]
    for f in sorted(os.listdir(d)):
        if not f.endswith('.dc.html'):
            continue
        p = os.path.join(d, f)
        s, changed = restyle(open(p).read(), f)
        if changed:
            open(p, 'w').write(s)
        print(f, 'restyled' if changed else 'already done')
