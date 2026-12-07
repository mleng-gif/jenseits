"""Audit fixes for Main.dc.html (run last, after patch_main_yf.py).
Story trimmed to three parts with the work right after it, phone menu, part 3 stacks on phones,
first-person voice, tagline used twice, ask console hands the question to ask-mikey,
Home keeps the work (record/process live on Studio), contact fallback, dead count-up removed."""
import sys

p = sys.argv[1]
s = open(p).read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)


def cut(a_marker, b_marker):
    """Remove from a_marker up to (not including) b_marker."""
    global s
    a = s.index(a_marker); b = s.index(b_marker, a)
    s = s[:a] + s[b:]


# ---- CSS: phone menu, part 3 stack, contact copy ----------------------------------------
CSS = """
html,body{overflow-x:clip}
.mnav{display:none;position:relative}
.mnav>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:10px;height:52px;padding:0 18px;box-sizing:border-box;background:#111111;color:#ffffff;border:1px solid #111111;font-size:15px;font-weight:500}
.mnav>summary::-webkit-details-marker{display:none}
.mnav>summary .bars{display:inline-flex;flex-direction:column;gap:4px}.mnav>summary .bars i{display:block;width:16px;height:2px;background:#ffffff;transition:transform .25s,opacity .25s}
.mnav[open]>summary .bars i:first-child{transform:translateY(3px) rotate(45deg)}.mnav[open]>summary .bars i:last-child{transform:translateY(-3px) rotate(-45deg)}
.mnav .panel{position:fixed;left:12px;right:12px;top:84px;background:#111111;color:#ffffff;padding:8px;display:flex;flex-direction:column;box-shadow:0 24px 60px rgba(0,0,0,.35)}
.mnav .panel a{padding:16px 18px;font-size:22px;font-weight:500;border-bottom:1px solid rgba(255,255,255,.12)}
.mnav .panel a.cta{margin-top:8px;border:0;background:#ffffff;color:#1f1f1f;display:flex;justify-content:space-between}
@media (max-width:980px){nav .nl,nav .clk,nav .ctab{display:none!important}.mnav{display:block}}
@media (max-width:700px){
.p3{height:auto!important}
.p3 .stg{position:relative!important;height:auto!important;display:block!important;overflow:visible!important}
.p3 .stg>div{position:relative!important;inset:auto!important;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 14px;padding:150px 16px 64px;border-radius:0!important}
.p3 figure{position:static!important;width:auto!important;transform:none!important;animation:none!important}
.p3 figure img{height:auto!important;aspect-ratio:4/3}
.p3 p.serif{position:static!important;grid-column:1/-1;padding:0!important;pointer-events:auto}
.p3 p.serif:first-of-type{order:-1}
.p3 .sc{animation:none!important}
}
"""
rep('figure .pin{border-radius:0}\n</style>', 'figure .pin{border-radius:0}\n' + CSS + '</style>')

# ---- Nav: one link set everywhere, phone menu, "Get in touch" ---------------------------
rep('<div style="display:flex;flex-wrap:wrap;gap:2px;padding:4px;background:#111111;border:1px solid #111111;font-size:15px;font-weight:500">\n'
    '<a href="#top" style="padding:12px 18px;background:#ffffff;color:#1f1f1f">Home</a><a href="#work" style="padding:12px 18px">Work</a><a href="Studio.dc.html" style="padding:12px 18px">Studio</a><a href="#lab" style="padding:12px 18px">Lab</a><a href="#services" style="padding:12px 18px">Services</a><a href="#record" style="padding:12px 18px">Record</a><a href="#contact" style="padding:12px 18px">Contact</a>\n</div>',
    '<div class="nl" style="display:flex;flex-wrap:wrap;gap:2px;padding:4px;background:#111111;border:1px solid #111111;font-size:15px;font-weight:500">\n'
    '<a href="#top" style="padding:12px 18px;background:#ffffff;color:#1f1f1f">Home</a><a href="#work" style="padding:12px 18px">Work</a><a href="Studio.dc.html" style="padding:12px 18px">Studio</a><a href="#lab" style="padding:12px 18px">Lab</a><a href="#services" style="padding:12px 18px">Services</a><a href="#contact" style="padding:12px 18px">Contact</a>\n</div>')
rep('<span class="mono" style="display:flex;align-items:center;gap:8px;padding:0 14px;height:52px;box-sizing:border-box;background:#111111;border:1px solid #111111;font-size:13px"><span class="rec"',
    '<span class="mono clk" style="display:flex;align-items:center;gap:8px;padding:0 14px;height:52px;box-sizing:border-box;background:#111111;border:1px solid #111111;font-size:13px"><span class="rec"')
rep('<a href="#contact" class="btn" style="display:flex;align-items:stretch;background:#ffffff;color:#1f1f1f;font-size:15px;font-weight:500"><span style="display:flex;align-items:center;padding:0 18px">Start a project</span>',
    '<a href="#contact" class="btn ctab" style="display:flex;align-items:stretch;background:#ffffff;color:#1f1f1f;font-size:15px;font-weight:500"><span style="display:flex;align-items:center;padding:0 18px">Get in touch</span>')
MENU = ('<details class="mnav"><summary aria-label="Menu"><span class="bars" aria-hidden="true"><i></i><i></i></span>Menu</summary><div class="panel">'
        + ''.join(f'<a href="{h}" onClick="{{{{ closeMenu }}}}">{t}</a>' for h, t in [('#top', 'Home'), ('#work', 'Work'), ('Studio.dc.html', 'Studio'), ('#lab', 'Lab'), ('#services', 'Services')])
        + '<a href="#contact" class="cta" onClick="{{ closeMenu }}"><span>Get in touch</span><span style="color:#e23a2e">→</span></a></div></details>\n')
rep('</a>\n</div>\n</nav>\n</div>', '</a>\n' + MENU + '</div>\n</nav>\n</div>')

# ---- Story: keep parts 1, 3 and 5 ----------------------------------------------------------
cut('<section class="scn" aria-label="Story, part 2"', '<section class="scn dk" aria-label="Story, part 3"')
cut('<section class="scn" aria-label="Story, part 4"', '<section class="scn" aria-label="Story, part 5"')
rep('<section class="scn dk" aria-label="Story, part 3"', '<section class="scn dk p3" aria-label="Story, part 2"')
rep('<section class="scn" aria-label="Story, part 5"', '<section class="scn" aria-label="Story, part 3"')
rep('>03 — The work</span>', '>02 — The work</span>')
rep('>05 — The record</span>', '>03 — The record</span>')
import re as _re
_l1 = _re.search(r'(<p class="serif" style="margin:0;font-size:clamp\(48px,6.4vw,104px\);line-height:.95">)(.*?)(</p>)', s)
assert _l1 and '>Most</span>' in _l1.group(2)
_words = ['I', 'don’t', 'design', 'frames.']
_spans = ' '.join(f'<span class="sc" style="display:inline-block;--a:blurin;--tl:--s1;--r:contain {2 + 8 * i:.1f}% contain {10 + 8 * i:.1f}%;">{w}</span>' for i, w in enumerate(_words))
s = s[:_l1.start(2)] + _spans + s[_l1.end(2):]
rep('contain 40.0% contain 48.0%;">Ours</span>', 'contain 40.0% contain 48.0%;">I</span>')
rep('contain 46.0% contain 54.0%;">keeps</span>', 'contain 46.0% contain 54.0%;">design</span>')
rep('contain 52% contain 60%;">going.</span>', 'contain 52% contain 60%;">systems.</span>')
rep('contain 65.3% contain 73.3%;">we</span>', 'contain 65.3% contain 73.3%;">I</span>')

# ---- Order: story -> work, archive, lab, clients -> reel, services -> marquee -> contact -----
m1 = s.index('<main style="max-width:1280px;margin:0 auto;padding:0 32px">\n<section style="height:120px" aria-hidden="true"></section>\n<!-- REEL MONITOR -->')
e1 = s.index('</main>', m1) + len('</main>')
mq = s.index('<!-- KINETIC MARQUEE -->', e1)
m2 = s.index('<main style="max-width:1280px;margin:0 auto;padding:0 32px">', mq)
block1 = s[m1:e1].replace('<main style=', '<div style=', 1)[:-len('</main>')] + '</div>'
block1 = block1.replace('<section style="height:120px" aria-hidden="true"></section>\n', '', 1)
block1 = block1.replace('<div style="max-width:1280px;margin:0 auto;padding:0 32px">', '<div style="max-width:1280px;margin:0 auto;padding:112px 32px 0">', 1)
marquee = s[e1:m2].strip('\n')
s = s[:m1] + s[m2:]
ct = s.index('<!-- CONTACT + WORDMARK FOOTER -->')
s = s[:ct] + block1 + '\n' + marquee + '\n\n' + s[ct:]

# ---- Clients stay on Home; roles, recognition and process move to Studio ----------------------
rep('<h2 class="serif" style="margin:0;font-size:clamp(52px,6.5vw,96px);line-height:.9;letter-spacing:-0.03em">The <span class="it">record.</span></h2>',
    '<h2 class="serif" style="margin:0;font-size:clamp(52px,6.5vw,96px);line-height:.9;letter-spacing:-0.03em">Clients &amp; <span class="it">collaborators.</span></h2>')
rep('<span class="mono" style="font-size:13px">Clients &amp; collaborators</span>\n', '')
a = s.index('<span class="mono reveal" style="font-size:13px;margin-top:24px">Roles</span>')
b = s.index('</ol>', a) + len('</ol>')
s = s[:a] + ('<a href="Studio.dc.html" class="mono reveal under" style="align-self:flex-start;font-size:15px">Roles, recognition and process are on the Studio page →</a>') + s[b:]
cut('<!-- PROCESS -->', '</main>')

# ---- Tagline: twice at most (hero + story). The type marquee names the studio instead --------
row = ('<span class="outline">Jenseits</span><span>Michael</span><span class="outline">Leng</span><span>Brooklyn</span>')
rep('<span class="outline">Jenseits</span><span>beyond</span><span class="outline">the</span><span>export</span><span class="outline">Jenseits</span><span>beyond</span><span class="outline">the</span><span>export</span>',
    row + row, 2)

# ---- Client wall: 26 logos fill every row (6 / 4 / 2 columns; the last two widen to close the row)
rep('<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));border-top:1px solid #111111;border-left:1px solid #111111">',
    '<div class="cwall" style="display:grid;border-top:1px solid #111111;border-left:1px solid #111111">')
rep('figure .pin{border-radius:0}\n', 'figure .pin{border-radius:0}\n.cwall{grid-template-columns:repeat(6,minmax(0,1fr))}.cwall .cw:nth-last-child(-n+2){grid-column:span 3}\n@media (max-width:1100px){.cwall{grid-template-columns:repeat(4,minmax(0,1fr))}.cwall .cw:nth-last-child(-n+2){grid-column:span 2}}\n@media (max-width:640px){.cwall{grid-template-columns:repeat(2,minmax(0,1fr))}.cwall .cw:nth-last-child(-n+2){grid-column:auto}}\n')

# ---- Live reel: twin orbit text under the flow field
rep('<dc-import name="Halftone" scene="flow" height="600px" hint-size="100%,600px">', '<dc-import name="Halftone" scene="flow" orbit="twin" height="600px" hint-size="100%,600px">')

# ---- Ask console: hand the question to ask-mikey ----------------------------------------------
rep('<a href="https://ask-mikey.vercel.app" target="_blank" rel="noopener" class="under" style="color:#9a9a96">Continue in the Ask Mikey chat ↗</a>',
    '<a href="{{ askUrl }}" target="_blank" rel="noopener" class="under" style="color:#9a9a96">Morbius answers in the Ask Mikey chat ↗</a>')
rep("ask: (e) => { e.preventDefault(); if (s.q.trim()) this.setState({ asked: s.q.trim(), q: '' }); },",
    "ask: (e) => { e.preventDefault(); const q = s.q.trim(); if (!q) return; const u = 'https://ask-mikey.vercel.app/?q=' + encodeURIComponent(q);\n"
    "        try { window.open(u, '_blank', 'noopener'); } catch (err) {}\n"
    "        this.setState({ asked: q, q: '' }); },\n"
    "      askUrl: 'https://ask-mikey.vercel.app/' + (s.asked ? '?q=' + encodeURIComponent(s.asked) : ''),\n"
    "      closeMenu: (e) => { const d = e.currentTarget && e.currentTarget.closest ? e.currentTarget.closest('details') : null; if (d) d.open = false; },")

rep('<form onSubmit="{{ ask }}" class="mono" style="display:flex;align-items:center;gap:10px;background:#ffffff;color:#111111;padding:6px 6px 6px 16px;min-width:340px;',
    '<form onSubmit="{{ ask }}" class="mono" style="display:flex;align-items:center;gap:10px;background:#ffffff;color:#111111;padding:6px 6px 6px 16px;min-width:min(340px,100%);flex:1 1 340px;max-width:520px;box-sizing:border-box;')

# ---- Contact: honest availability, and a way out when no mail app opens ------------------------
rep('Open for freelance projects, collaborations and interesting problems that need systematic solutions. A full broadcast package or a single killer animation: let&#39;s talk.',
    'I take on a few freelance projects and collaborations at a time, alongside my staff work. A full broadcast package, a brand motion system or a single killer animation: let&#39;s talk.')
rep("this.setState({ sent: true, error: '' });", "this.setState({ sent: true, error: '', to, note: body, copied: '' });")
rep("Your email app should open with a note about {{ kindLabel }}, ready to send. Hit send there and you'll hear back at {{ email }}.</p>",
    "Your email app should open with a note about {{ kindLabel }}, ready to send. Hit send there and you'll hear back at {{ email }}.</p>\n"
    '<p style="margin:0;font-size:15px;line-height:1.5;color:#9a9a96">No email app opened? Copy the note and send it to {{ to }} from wherever you write email.</p>\n'
    '<button type="button" onClick="{{ copyNote }}" class="mono" style="align-self:flex-start;min-height:44px;padding:0 16px;border:1px solid #ffffff;background:transparent;color:#ffffff;font-size:14px;cursor:pointer">{{ copyLabel }}</button>')
rep("      sent: s.sent, notSent: !s.sent,",
    "      sent: s.sent, notSent: !s.sent, to: s.to || '',\n"
    "      copyLabel: s.copied || 'Copy the note and address',\n"
    "      copyNote: () => { const t = (s.to ? 'To: ' + s.to + '\\n\\n' : '') + (s.note || ''); const ok = () => this.setState({ copied: 'Copied ✓' }), no = () => this.setState({ copied: 'Copy blocked here: select the address above' });\n"
    "        try { navigator.clipboard.writeText(t).then(ok, no); } catch (err) { no(); } },")

# ---- Dead code: the count-up nothing reads ------------------------------------------------------
rep("  setStats = (el) => { this.statsEl = el; };\n", "")
a = s.index('    // count-up when the numbers scroll into view')
b = s.index('    } else run();\n', a) + len('    } else run();\n')
s = s[:a] + s[b:]
rep("      n100: Math.round(100 * n), n98: Math.round(98 * n),\n", "")
rep("const s = this.state, n = s.n, f = s.filter;", "const s = this.state, f = s.filter;")
rep("sent: false, error: '', n: 0, cur:", "sent: false, error: '', to: '', note: '', copied: '', cur:")

open(p, 'w').write(s)
print('audit patched', p)
