"""Recruiter pass on Main: résumé link, specialization line, studio (not services) framing,
AI wording, contact copy without freelance or 'looking' language, Yahoo Finance as flagship."""
import sys

p = sys.argv[1]
s = open(p).read()
RES = 'https://www.jenseits.xyz/resume.pdf'


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)


# ---- Nav: Services -> Résumé (desktop + phone menu) -----------------------------------------
rep('<a href="#services" style="padding:12px 18px">Services</a>',
    f'<a href="{RES}" target="_blank" rel="noopener" style="padding:12px 18px">Résumé</a>')
rep('<a href="#services" onClick="{{ closeMenu }}">Services</a>',
    f'<a href="{RES}" target="_blank" rel="noopener" onClick="{{{{ closeMenu }}}}">Résumé (PDF)</a>')

# ---- Hero: the one-line specialization ---------------------------------------------------
rep('Jenseits is a Brooklyn motion and creative-technology studio, founded and led by Michael Leng, a senior brand &amp; motion designer with over a decade of broadcast, social and digital motion systems, now carried all the way through to working code.',
    'Jenseits is the Brooklyn studio of Michael Leng, a design-systems lead for motion, data-viz and on-air graphics. More than a decade of broadcast, brand and editorial systems, carried all the way through to working code.')

# ---- Lab: AI-assisted creative R&D -------------------------------------------------------
rep('Thirteen shaders, toys, tools and worlds, built by talking to a machine.',
    'Thirteen shaders, toys, tools and worlds: AI-assisted creative R&amp;D, designed and directed by hand.')

# ---- Services console -> practice --------------------------------------------------------
rep('<section id="services" aria-label="Services"', '<section id="services" aria-label="Practice"')
rep('<span style="padding:10px 0;color:#9a9a96">/ services</span>', '<span style="padding:10px 0;color:#9a9a96">/ practice</span>')
rep('Showing {{ count }} ways to work together', 'Showing {{ count }} disciplines')
rep('aria-label="Filter services"', 'aria-label="Filter disciplines"')

# ---- Yahoo Finance card on Home: systems framing -----------------------------------------
rep("tag: 'ON AIR · EDITORIAL'", "tag: 'ON AIR · EDITORIAL · SOCIAL'")
rep("desc: 'On-air market graphics and commercial slates for the live shows, and Monocolor, an editorial chart system with 21 diagram kinds that builds in reading order.'",
    "desc: 'Leading the modernization of Yahoo Finance’s visual systems: the on-air data-viz system, interstitials and slates, the editorial chart system and social.'")
rep("role: 'Senior Designer', ", "role: 'Senior Designer · design lead', ")
# ---- Contact: studio framing, no freelance / project-inquiry language ---------------------
rep('Have something<br>that should <span class="it">move?</span>', 'Let&#39;s talk<br><span class="it">systems.</span>')
rep('I take on a few freelance projects and collaborations at a time, alongside my staff work. A full broadcast package, a brand motion system or a single killer animation: let&#39;s talk.',
    'Questions about the work, a design system you&#39;re building, teaching or a talk: write to me. The résumé has the full record.')
rep('<a href="https://linkedin.com/in/michaelleng/" target="_blank" rel="noopener" class="under">LinkedIn ↗</a>',
    f'<a href="{RES}" target="_blank" rel="noopener" class="under" style="color:#ffffff">Résumé (PDF) ↓</a><a href="https://linkedin.com/in/michaelleng/" target="_blank" rel="noopener" class="under">LinkedIn ↗</a>')
rep('>What are we making?</legend>', '>What&#39;s it about?</legend>')
rep("const kinds = ['Broadcast', 'Interactive / WebGL', 'AI production', 'Something else']",
    "const kinds = ['The work', 'Design systems', 'Teaching & talks', 'Something else']")
rep("kind: 'Broadcast', sent: false", "kind: 'The work', sent: false")
rep("kindLabel: ({ 'Broadcast': 'broadcast work', 'Interactive / WebGL': 'an interactive piece', 'AI production': 'AI-assisted production' })[s.kind] || 'your project',",
    "kindLabel: ({ 'The work': 'the work', 'Design systems': 'design systems', 'Teaching & talks': 'teaching and talks' })[s.kind] || 'your note',")
rep("encodeURIComponent('Project inquiry · ' + s.kind)", "encodeURIComponent('Hello · ' + s.kind)")

# ---- No links to michaelleng.com (Squarespace is being retired) -----------------------------
rep('<a href="https://www.michaelleng.com/" target="_blank" rel="noopener" class="btn reveal" style="align-self:center;display:flex;align-items:stretch;background:#111111;color:#ffffff;font-size:17px;font-weight:500"><span style="padding:16px 24px">Full motion portfolio</span><span style="display:flex;align-items:center;padding:0 18px;background:#e23a2e;color:#1f1f1f"><span class="arr">↗</span></span></a>',
    '<a href="Work.dc.html" class="btn reveal" style="align-self:center;display:flex;align-items:stretch;background:#111111;color:#ffffff;font-size:17px;font-weight:500"><span style="padding:16px 24px">All case studies</span><span style="display:flex;align-items:center;padding:0 18px;background:#e23a2e;color:#1f1f1f"><span class="arr">→</span></span></a>')
rep('<a href="https://www.michaelleng.com/" target="_blank" rel="noopener" class="under">michaelleng.com ↗</a>', '')
rep("url: 'https://www.michaelleng.com/' + page,", "url: page === 'ion' ? 'Work.dc.html' : 'Case-cbs.dc.html',")
rep('<a href="{{ l.url }}" target="_blank" rel="noopener" data-cursor="View" class="loop"', '<a href="{{ l.url }}" data-cursor="View" class="loop"')
assert 'michaelleng.com' not in s

# ---- Outlined type: hide the variable font's overlapping contours --------------------------
# -webkit-text-stroke traces every contour, including where a glyph's pieces overlap (the e's bar,
# the g's tail). Paint the stroke first, then fill with the page white on top: the fill covers the
# inner seams and the inside half of the stroke, so 3px reads as the old 1.5px outline.
rep('.outline{color:transparent;-webkit-text-stroke:1.5px #111111}.dk .outline{-webkit-text-stroke-color:#ffffff}',
    '.outline{color:#ffffff;-webkit-text-stroke:3px #111111;paint-order:stroke fill}.dk .outline{color:transparent;-webkit-text-stroke:1.5px #ffffff;paint-order:normal}')

# ---- Story part 2: Yahoo Finance joins the scattered work (first on phones) ------------------
rep('<figure class="sc" style="position:absolute;left:3%;top:27%;margin:0;width:290px;transform:rotate(-7deg);--a:flyl;--tl:--s3;--r:contain 2% contain 22%;">',
    '<figure class="sc" style="position:absolute;left:80%;top:65%;z-index:2;margin:0;width:230px;transform:rotate(-3deg);--a:flyr;--tl:--s3;--r:contain 34% contain 54%;"><div style="padding:8px;background:#ffffff;border-radius:0;box-shadow:0 24px 50px rgba(0,0,0,.45)"><img src="/_blob/e71226b7539e88b825d0a55974b43fc8" alt="Yahoo Finance work" style="width:100%;height:120px;object-fit:cover;display:block;border-radius:3px"></div><figcaption class="mono" style="margin-top:8px;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:#9a9a96">Yahoo Finance</figcaption></figure>'
    '<figure class="sc" style="position:absolute;left:3%;top:27%;margin:0;width:290px;transform:rotate(-7deg);--a:flyl;--tl:--s3;--r:contain 2% contain 22%;">')

# ---- Story part 2 closing line ------------------------------------------------------------
import re as _re
_m = _re.search(r'(<span class="sc" style="display:inline-block;--a:blurin;--tl:--s3;--r:contain 62\.0% contain 70\.0%;">So</span>.*?frame\.</span>)', s, _re.S)
assert _m, 'closing line not found'
_words = [('So', ''), ('I', ''), ('gathered', ''), ('it', ''), ('in', ''), ('one', ' it'), ('place.', ' it')]
_step = 22.0 / (len(_words) - 1)
_new = ' '.join(f'<span class="sc{c}" style="display:inline-block;--a:blurin;--tl:--s3;--r:contain {62 + i * _step:.1f}% contain {70 + i * _step:.1f}%;">{w}</span>' for i, (w, c) in enumerate(_words))
s = s[:_m.start()] + _new + s[_m.end():]

open(p, 'w').write(s)
print('ok')
