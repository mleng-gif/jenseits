"""Restyle the Jenseits design files after the NASA Graphics Standards Manual (NHB 1430.2, 1976).

Swiss/International principles from the manual: white or light-neutral grounds, black, one warm
red accent and a warm gray; a Helvetica-style sans in upper and lower case (light for display,
medium for headings), flush left / ragged right; no borders, grain or artificial embellishment;
outline boxes around diagrams; photography on black for "quality" pieces.

Usage: python3 nasa.py <dir-with-.dc.html>   (run on the pre-restyle files; idempotent via marker)
"""
import os, re, sys

MARK = '<!-- nasa-1976 v1 -->'
RED, GRAY = '#e23a2e', '#8e8c81'   # NASA red (PMS 179, "solid red plus solid yellow") and NASA warm gray
HEX = {
    '#ed1c24': RED, '#f3f3f1': '#ffffff', '#8f8f8c': GRAY, '#7a7a7a': GRAY, '#e6e6e2': '#f0efec', '#e9e9e5': '#f0efec',
    '#e4e4e0': '#eeede9', '#d9d9d6': '#d9d8d3', '#cfcfcb': '#d3d2cc', '#6a6a6a': '#66655f', '#0b0b0b': '#000000',
    '#141414': '#0a0a0a', '#121212': '#111111', '#eeeeec': '#ffffff', '#f2f2f2': '#ffffff',
}
RGBA = {'rgba(237,28,36': 'rgba(226,58,46', 'rgba(243,243,241': 'rgba(255,255,255', 'rgba(11,11,11': 'rgba(0,0,0'}
FONTS = 'family=Inter+Tight:wght@300;400;500;600&family=Inter:wght@300;400;500;600'
DISPLAY = "'Inter Tight','Helvetica Neue',Helvetica,Arial,sans-serif"
TEXT = "'Inter','Helvetica Neue',Helvetica,Arial,sans-serif"

EXTRA_CSS = """
.serif{line-height:.98!important}h1.serif,p.serif,.serif.light{font-weight:300!important;letter-spacing:-0.045em!important}
.mask{padding-bottom:.2em!important;margin-bottom:-.12em}
.mono{font-variant-numeric:tabular-nums;letter-spacing:.01em}
.grain{display:none!important}
figure .pin{border-radius:0}"""

DOTS = """    ctx.fillStyle = '#ffffff';
    const cell = band, nx = Math.ceil(w / cell) + 2;
    ctx.beginPath();
    for (let b = 0; b < rows; b++) {
      const yc = b * band + band / 2, off = (b % 2) * cell * 0.5;
      for (let i = 0; i < nx; i++) {
        const x = i * cell - off;
        let L = ring ? this.lumRing(x, yc, t) : flow ? this.lumFlow(x, yc, t) : work ? this.lumWork(x, yc, t) : this.lumSouls(x, yc, t);
        if (lens > 0.01) {
          const dx = x - mx, dy = yc - my;
          if (dy < 200 && dy > -200) L += lens * 0.5 * Math.exp(-(dx * dx + dy * dy) / 14000);
        }
        const r = Math.sqrt(Math.max(0, Math.min(1, L))) * cell * 0.58;
        if (r > 0.4) { ctx.moveTo(x + r, yc); ctx.arc(x, yc, r, 0, 6.2832); }
      }
    }
    ctx.fill();
"""


def restyle(s, name):
    if MARK in s:
        return s, False
    for k, v in HEX.items():
        s = re.sub(re.escape(k) + r'(?![0-9a-fA-F])', v, s, flags=re.I)
    for k, v in RGBA.items():
        s = s.replace(k, v)
    if name == 'Halftone.dc.html':
        # ben-day dot screen instead of scanlines: reads as print, not video
        a = s.find("    ctx.fillStyle = '#ffffff';\n    for (let b = 0; b < rows; b++) {")
        b = s.find('    // one red vertex', a)
        assert a > 0 and b > a, 'halftone loop not found'
        s = s[:a] + DOTS + s[b:]
        s = s.replace("Math.max(6, Math.round(h / 105))", "Math.max(7, Math.round(h / 92))")
    if name != 'LogoSting.dc.html':  # the wordmark keeps its own drawing
        s = re.sub(r'family=Oswald:wght@[\d;]+(&family=Inter:wght@[\d;]+)?(&family=IBM\+Plex\+Mono:wght@[\d;]+)?', FONTS, s)
        s = s.replace("'Oswald','Arial Narrow',sans-serif", DISPLAY).replace("Oswald,Arial Narrow,sans-serif", DISPLAY.replace("'", ''))
        s = s.replace("'IBM Plex Mono',ui-monospace,monospace", TEXT).replace("'IBM Plex Mono',monospace", TEXT)
        s = s.replace("'Inter',system-ui,sans-serif", TEXT)
        s = s.replace('font-weight:600;text-transform:uppercase;letter-spacing:-0.005em', 'font-weight:500;text-transform:none;letter-spacing:-0.035em')
        # square corners: no rounded boxes or pills (phone mockups and circles keep theirs)
        s = re.sub(r'border-radius:(4|5|6|8|10|12|14)px', 'border-radius:0', s)
        # stat numerals: a wide grotesk needs smaller sizes than the condensed face did
        s = s.replace('font-size:clamp(64px,7vw,120px)', 'font-size:clamp(44px,4.6vw,76px)').replace('font-size:clamp(56px,6vw,96px)', 'font-size:clamp(44px,4.6vw,72px)')
        # work tiles: a warm-gray duotone (as the manual specifies for b/w photography) instead of video scanlines
        s = s.replace('background:repeating-linear-gradient(0deg,rgba(0,0,0,.3) 0 2px,transparent 2px 5px)', 'background:#8e8c81;mix-blend-mode:multiply')
        if '</style>' in s:
            s = s.replace('</style>', EXTRA_CSS + '\n</style>', 1)
    s = s.replace('<x-dc>', '<x-dc>\n' + MARK, 1)
    return s, True


if __name__ == '__main__':
    d = sys.argv[1]
    for f in sorted(os.listdir(d)):
        if f.endswith('.dc.html'):
            p = os.path.join(d, f)
            s, ch = restyle(open(p).read(), f)
            if ch:
                open(p, 'w').write(s)
            print(f, 'restyled' if ch else 'already done')
