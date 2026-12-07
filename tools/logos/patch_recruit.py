"""Recruiter pass on Main: résumé link, specialization line, studio (not services) framing,
AI wording, contact copy without freelance or 'looking' language, Yahoo Finance as flagship."""
import sys

p = sys.argv[1]
s = open(p).read()
RES = 'https://jenseits-puce.vercel.app/resume.pdf'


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
    "desc: 'Scalable design and motion systems for a financial newsroom, across on-air, editorial and social: market graphics and slates for the live shows, and Monocolor, a chart system with 21 diagram kinds.'")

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

open(p, 'w').write(s)
print('ok')
