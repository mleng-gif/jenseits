# ---- Site pages: Work index + Studio (run from gen_cases.py after the case pages) ----
DISC = {'yf': 'broadcast', 'cbs': 'broadcast', 'fubo': 'broadcast', 'pbs': 'broadcast', 'public': 'brand', 'intuit': 'brand', 'verneek': 'brand',
        'cash': 'campaign', 'careerbuilder': 'campaign', 'max': 'installation', 'yuanfen': 'lab', 'voidmatter': 'lab', 'amity': 'lab'}
DLAB = {'broadcast': 'Broadcast', 'brand': 'Brand & film', 'campaign': 'Campaign', 'installation': 'Installation', 'lab': 'Lab'}
STAT = {'yf': 'Visual systems lead · 3 surfaces', 'cbs': 'Sports Emmy · 100M+ viewers', 'public': 'Ad system · AI launches', 'fubo': 'Full channel identity', 'cash': '98 assets · under 3 weeks',
        'careerbuilder': '6 kinetic-type assets', 'max': '10′×40′ media wall · 4K', 'intuit': '16 assets · 4 hero films', 'pbs': '700K+ subscribers',
        'verneek': 'Identity + motion', 'yuanfen': 'Live in the browser', 'voidmatter': 'Live in the browser', 'amity': '119K words · 41 chapter plates'}
RES = 'https://www.jenseits.xyz/resume.pdf'
EXT = ' target="_blank" rel="noopener"'
SITE_NAV = lambda here: (
    '<div class="prog" aria-hidden="true"></div><div style="position:sticky;top:0;z-index:80;height:0"><nav aria-label="Site" class="rise" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;padding:18px 24px">'
    f'<a href="Main.dc.html" aria-label="Jenseits, home" style="display:flex;align-items:center;height:52px;padding:0 6px;box-sizing:border-box;background:{INK};border:1px solid rgba(243,243,241,.22);border-radius:10px;overflow:hidden">'
    '<dc-import name="LogoSting" compact="{{ true }}" ground="black" cw="{{ 176 }}" ch="{{ 50 }}" hint-size="176px,50px"></dc-import></a>'
    f'<span class="mono nl" style="display:flex;border-radius:10px;overflow:hidden;background:{INK};border:1px solid rgba(243,243,241,.22);font-size:14px;color:{PAPER}">'
    + ''.join(f'<a href="{u}"{EXT if u.endswith(".pdf") else ""} style="padding:15px 18px;{"background:#f3f3f1;color:#121212" if l == here else ""}">{l}</a>' for l, u in (('Home', 'Main.dc.html'), ('Work', 'Work.dc.html'), ('Studio', 'Studio.dc.html'), ('Lab', 'Main.dc.html#lab'), ('Résumé', RES), ('Contact', 'Main.dc.html#contact')))
    + '</span>'
    + '<details class="mnav"><summary aria-label="Menu"><span class="bars" aria-hidden="true"><i></i><i></i></span>Menu</summary><div class="panel">'
    + ''.join(f'<a href="{u}"{EXT if u.endswith(".pdf") else ""}>{l}</a>' for l, u in (('Home', 'Main.dc.html'), ('Work', 'Work.dc.html'), ('Studio', 'Studio.dc.html'), ('Lab', 'Main.dc.html#lab'), ('Résumé (PDF)', RES), ('Contact', 'Main.dc.html#contact'))[:-1])
    + '<a href="Main.dc.html#contact" class="cta">Get in touch →</a></div></details>'
    f'<a href="Main.dc.html#contact" class="btn ctab" style="display:flex;align-items:stretch;height:52px;background:{PAPER};color:{INK};font-size:15px;font-weight:600;border-radius:10px;overflow:hidden;box-shadow:0 0 0 1px {INK}"><span style="display:flex;align-items:center;padding:0 18px">Get in touch</span><span style="display:flex;align-items:center;padding:0 16px;background:{RED}"><span class="arr">→</span></span></a>'
    '</nav></div>')


LOCKED = {'yf'}  # password-gated on the live site (middleware.js)


def doc_wrap(title, body, h, logic):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{e(title)}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
{CSS}
.wrow{{transition:background .35s,color .35s}}.wrow:hover{{background:#121212;color:#f3f3f1}}.wrow img{{filter:grayscale(1) contrast(1.1);transition:filter .5s,transform .9s cubic-bezier(.2,.7,.1,1)}}.wrow:hover img{{filter:none;transform:scale(1.06)}}.wrow .go{{transition:transform .35s cubic-bezier(.2,.7,.1,1)}}.wrow:hover .go{{transform:translateX(8px);color:#ED1C24}}
.wcard img{{transition:transform 1s cubic-bezier(.2,.7,.1,1)}}.wcard:hover img{{transform:scale(1.04)}}
@media (max-width:860px){{.wrow{{grid-template-columns:56px 120px minmax(0,1fr)!important}}.wrow .hide{{display:none!important}}}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{h}}}}}'>
{logic}
</script>
</body>
</html>
'''


# ---------------- Work index ----------------
items = []
for n, k in enumerate(ORDER, 1):
    role = dict(P[k]['spec']).get('Role', '')
    items.append(dict(n=f'{n:02d}', key=k, title=P[k]['title'], dim=P[k]['dim'], disc=DISC[k], dlab=DLAB[DISC[k]], cat=P[k]['cat'],
                      role=role, stat=STAT[k], url=FILE[k], img=COVER[k], lede=P[k]['lede'], lk='inline-flex' if k in LOCKED else 'none'))
counts = {d: sum(1 for i in items if i['disc'] == d) for d in DLAB}
work_body = f'''<div style="font-family:'Inter',system-ui,sans-serif;color:{INK};background:{PAPER};min-width:0;overflow:clip">
<div class="grain" aria-hidden="true"></div>
{SITE_NAV('Work')}
<header class="dk" style="background:#0b0b0b;color:{PAPER};padding:150px 0 56px">
<div style="{WRAP};display:flex;flex-direction:column;gap:28px">
<span class="mono rise" style="font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:#b4b4b0">Index · {len(ORDER)} case studies · 2015–2026</span>
<h1 class="serif" style="margin:0;font-size:clamp(80px,12vw,200px);line-height:.84;letter-spacing:-0.01em">{title_html('The', 'work')}</h1>
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:24px">
<p class="rise" style="margin:0;max-width:560px;font-size:19px;line-height:1.5;color:#cfcfcc;animation-delay:.5s">Broadcast packages, brand films, performance systems, a museum wall and pieces that run live in the browser. Filter by discipline, or open any case for the full breakdown.</p>
<dl class="rise mono" style="margin:0;display:flex;gap:28px;font-size:13px;animation-delay:.7s">''' + ''.join(
    f'<div style="display:flex;flex-direction:column;gap:6px"><dt style="color:#a3a3a0">{e(DLAB[d])}</dt><dd class="serif" style="margin:0;font-size:40px;line-height:1">{counts[d]:02d}</dd></div>' for d in DLAB) + f'''</dl>
</div></div></header>
<main style="{WRAP}">
<div style="position:sticky;top:88px;z-index:20;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;padding:18px 0;background:{PAPER};border-bottom:2px solid {INK}">
<div role="group" aria-label="Filter by discipline" style="display:flex;flex-wrap:wrap;gap:8px">
<sc-for list="{{{{ tabs }}}}" as="t" hint-placeholder-count="6">
<button type="button" onClick="{{{{ t.pick }}}}" aria-pressed="{{{{ t.on }}}}" class="mono" style="font-size:13px;min-height:44px;padding:0 16px;border-radius:8px;cursor:pointer;border:1px solid {INK};background:{{{{ t.bg }}}};color:{{{{ t.fg }}}};transition:background .3s,color .3s">{{{{ t.label }}}} <span style="opacity:.55">{{{{ t.n }}}}</span></button>
</sc-for>
</div>
<div role="group" aria-label="View" style="display:flex;border:1px solid {INK};border-radius:8px;overflow:hidden">
<sc-for list="{{{{ views }}}}" as="v" hint-placeholder-count="2">
<button type="button" onClick="{{{{ v.pick }}}}" aria-pressed="{{{{ v.on }}}}" class="mono" style="font-size:13px;min-height:44px;padding:0 16px;cursor:pointer;border:0;background:{{{{ v.bg }}}};color:{{{{ v.fg }}}}">{{{{ v.label }}}}</button>
</sc-for>
</div>
</div>
<p class="mono" aria-live="polite" style="margin:18px 0 0;font-size:13px;color:#6a6a6a">{{{{ shown }}}}</p>
<sc-if value="{{{{ isList }}}}">
<ol style="list-style:none;margin:8px 0 0;padding:0">
<sc-for list="{{{{ rows }}}}" as="r" hint-placeholder-count="11">
<li style="border-bottom:1px solid #cfcfcb"><a href="{{{{ r.url }}}}" class="wrow" style="display:grid;grid-template-columns:56px 200px minmax(0,1.4fr) minmax(0,1fr) 40px;gap:28px;align-items:center;padding:22px 16px">
<span class="mono" style="font-size:13px;color:#8f8f8c">{{{{ r.n }}}}</span>
<span style="display:block;aspect-ratio:16/10;border-radius:6px;overflow:hidden;background:#111"><img src="{{{{ r.img }}}}" alt="" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block"></span>
<span style="display:flex;flex-direction:column;gap:8px;min-width:0"><span style="display:flex;align-items:center;gap:14px;flex-wrap:wrap"><span class="serif" style="font-size:clamp(34px,3.6vw,52px);line-height:.95">{{{{ r.title }}}} <span class="it">{{{{ r.dim }}}}</span></span><span class="mono" style="display:{{{{ r.lk }}}};align-items:center;gap:6px;padding:4px 8px;border:1px solid currentColor;font-size:11px;letter-spacing:.06em;vertical-align:middle"><svg width="10" height="11" viewBox="0 0 10 11" aria-hidden="true" style="flex:none"><rect x="1" y="5" width="8" height="6" rx="1" fill="currentColor"/><path d="M3 5V3.5a2 2 0 0 1 4 0V5" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>PASSWORD</span></span><span class="hide" style="font-size:15px;line-height:1.5;opacity:.8">{{{{ r.lede }}}}</span></span>
<span class="mono hide" style="display:flex;flex-direction:column;gap:6px;font-size:12px;line-height:1.5"><span style="color:#ED1C24">{{{{ r.dlab }}}} · {{{{ r.cat }}}}</span><span>{{{{ r.role }}}}</span><span style="opacity:.6">{{{{ r.stat }}}}</span></span>
<span class="go" aria-hidden="true" style="font-size:28px">→</span>
</a></li>
</sc-for>
</ol>
</sc-if>
<sc-if value="{{{{ isGrid }}}}">
<div class="g" style="margin-top:24px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px 20px">
<sc-for list="{{{{ rows }}}}" as="r" hint-placeholder-count="11">
<a href="{{{{ r.url }}}}" class="wcard" style="display:flex;flex-direction:column;gap:14px;min-width:0">
<span style="position:relative;display:block;aspect-ratio:4/3;border-radius:10px;overflow:hidden;background:#111"><img src="{{{{ r.img }}}}" alt="" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block">
<span class="mono" style="position:absolute;top:12px;left:12px;padding:5px 9px;border-radius:6px;background:#121212;color:#f3f3f1;font-size:12px">{{{{ r.n }}}} / {{{{ r.dlab }}}}</span><span class="mono" style="position:absolute;top:12px;right:12px;display:{{{{ r.lk }}}};align-items:center;gap:6px;padding:5px 9px;border-radius:6px;background:#ED1C24;color:#121212;font-size:12px"><svg width="10" height="11" viewBox="0 0 10 11" aria-hidden="true" style="flex:none"><rect x="1" y="5" width="8" height="6" rx="1" fill="currentColor"/><path d="M3 5V3.5a2 2 0 0 1 4 0V5" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>PASSWORD</span></span>
<span style="display:flex;justify-content:space-between;align-items:baseline;gap:12px;border-top:1px solid {INK};padding-top:12px"><span class="serif" style="font-size:34px;line-height:1">{{{{ r.title }}}} <span class="it">{{{{ r.dim }}}}</span></span><span class="mono" style="font-size:12px;text-align:right">{{{{ r.stat }}}}</span></span>
<span class="mono" style="font-size:12px;color:#6a6a6a">{{{{ r.role }}}}</span>
</a>
</sc-for>
</div>
</sc-if>
<section style="margin:112px 0 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px" class="g">
<a href="Main.dc.html#lab" class="pn btn" style="position:relative;display:flex;flex-direction:column;justify-content:flex-end;gap:10px;min-height:260px;padding:28px;border-radius:12px;overflow:hidden;background:#0b0b0b;color:{PAPER}">
<img src="{B('lab-vd-field')}" alt="" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.45">
<span class="mono" style="position:relative;font-size:13px;color:#cfcfcc">Lab · 13 pieces</span><span class="serif" style="position:relative;font-size:56px;line-height:.95">More in the <span class="it" style="color:#a3a3a0">lab</span> <span class="arr">→</span></span></a>
<a href="Studio.dc.html" class="pn btn" style="position:relative;display:flex;flex-direction:column;justify-content:flex-end;gap:10px;min-height:260px;padding:28px;border-radius:12px;overflow:hidden;background:{RED};color:{INK}">
<span class="mono" style="font-size:13px">Studio · Brooklyn, NY</span><span class="serif" style="font-size:56px;line-height:.95">About Jenseits <span class="arr">→</span></span></a>
</section>
<footer style="margin-top:72px;padding:24px 0 72px;border-top:2px dashed {INK};display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px" class="mono">
<a href="Main.dc.html" class="btn back" style="font-size:15px;min-height:44px;display:flex;align-items:center;gap:8px"><span class="arr">←</span> Home</a>
<a href="mailto:mleng@mleng.co" style="font-size:15px;min-height:44px;display:flex;align-items:center">mleng@mleng.co</a>
<a href="Main.dc.html#contact" class="btn" style="font-size:15px;min-height:44px;display:flex;align-items:center;gap:8px;color:{RED}">Get in touch <span class="arr">→</span></a>
</footer>
</main>
</div>'''
work_logic = '''class Component extends DCLogic {
  state = { f: 'all', view: 'list' };
  renderVals() {
    const s = this.state;
    const ITEMS = ''' + json.dumps(items, ensure_ascii=False) + ''';
    const LAB = ''' + json.dumps(DLAB, ensure_ascii=False) + ''';
    const ids = ['all'].concat(Object.keys(LAB));
    const tabs = ids.map((id) => ({
      label: id === 'all' ? 'All' : LAB[id], n: String(id === 'all' ? ITEMS.length : ITEMS.filter((i) => i.disc === id).length).padStart(2, '0'),
      on: s.f === id ? 'true' : 'false', bg: s.f === id ? '#121212' : 'transparent', fg: s.f === id ? '#f3f3f1' : '#121212',
      pick: () => this.setState({ f: id }),
    }));
    const views = [['list', 'List'], ['grid', 'Grid']].map(([id, label]) => ({
      label, on: s.view === id ? 'true' : 'false', bg: s.view === id ? '#121212' : 'transparent', fg: s.view === id ? '#f3f3f1' : '#121212',
      pick: () => this.setState({ view: id }),
    }));
    const rows = ITEMS.filter((i) => s.f === 'all' || i.disc === s.f);
    const shown = 'Showing ' + rows.length + ' of ' + ITEMS.length + (s.f === 'all' ? ' case studies' : ' · ' + LAB[s.f]);
    return { tabs, views, rows, shown, isList: s.view === 'list', isGrid: s.view === 'grid' };
  }
}'''
open(f'{OUT}/Work.dc.html', 'w').write(doc_wrap('Jenseits — Work index', work_body, 3400, work_logic))

# ---------------- Studio ----------------
caps = [('Motion & broadcast', 'Broadcast packages, show opens, social ads, endcards and expression-driven templates, so a brand can scale its output without losing craft.', 'After Effects · Expressions · Cinema 4D'),
        ('Brand & film', 'Identity in motion, keynote and brand films, and systems that tell a team how a brand should move.', 'Styleframes · Editing · Compositing'),
        ('Real-time & web', 'Interactive pieces and product moments with a cinematic grade, shipped as one view-source-able URL.', 'Three.js · GLSL · Tone.js · React'),
        ('AI-assisted production', 'Generated imagery, video and voice folded into a real pipeline, with a designer’s hand on every frame.', 'Kling · Higgsfield · Midjourney · ElevenLabs')]
steps = [('01', 'Frame', 'Style frames and motion tests that settle the look before anything is built.'),
         ('02', 'Prototype', 'The idea moving in a browser or a comp early, so feedback lands on the real thing.'),
         ('03', 'Build', 'After Effects and Cinema 4D, or Three.js, GLSL and React, whichever the screen needs.'),
         ('04', 'Ship', 'A broadcast package your team can run, or a deployed URL with handoff notes.')]
record = [('Yahoo Finance', 'Senior Designer', 'Design lead · broadcast, editorial and social systems'),
          ('CBS Sports', 'Designer, Animator, Lead Designer', 'Sports Emmy 2016 · Super Bowl 50 · 100M+ viewers'),
          ('Public.com', 'Senior Brand & Motion Designer', 'Ad system · AI launches · keynote film'),
          ('Fubo TV', 'Art Director, Animator', 'Fubo Sports Network broadcast package'),
          ('PBS Space Time', 'Original Designer, Animator', 'Show identity · 700K+ subscribers'),
          ('Parsons', 'Faculty · BFA Communication Design', 'Motion graphics & AI-assisted production'),
          ('Jenseits LLC', 'Founder', 'Studio · systems, motion & AI-assisted R&D')]
honors = [('2016', 'Sports Emmy Award, Best Technical Team', 'CBS Sports'),
          ('2013', 'Color-Hunting exhibition, directed by Dai Fujiwara', '21_21 Design Sight, Tokyo'),
          ('2013', 'Crossing Screens', 'Sheila C. Johnson Design Center, Parsons')]
clients = ['CBS Sports', 'Google', 'Hulu', 'Marvel Entertainment', 'T-Mobile', 'Cash App', 'Intuit', 'Public.com', 'Fubo TV', 'PBS', 'New York Jets', 'The Belmont Stakes',
           'Tishman Speyer', 'SC Johnson', 'UnitedHealthcare', 'Trulia', 'WGN', 'CareerBuilder', 'Verneek', 'Kinky Boots', 'Beech-Nut', 'SEI', 'Infor', 'The MAX, Mississippi']
cap_html = ''.join(f'<div class="reveal" style="display:flex;flex-direction:column;gap:16px;padding:28px 24px 30px;border-top:2px solid {INK}"><span class="mono" style="font-size:13px;color:{RED}">0{i}</span>'
                   f'<h3 class="serif" style="margin:0;font-size:38px;line-height:1">{e(t)}</h3><p style="margin:0;font-size:17px;line-height:1.55;color:#3a3a3a">{e(d)}</p><span class="mono" style="font-size:12px;color:#6a6a6a">{e(tl)}</span></div>'
                   for i, (t, d, tl) in enumerate(caps, 1))
step_html = ''.join(f'<li class="reveal" style="display:flex;flex-direction:column;gap:14px;padding:24px;border-radius:10px;background:#1b1b1b"><span class="mono" style="font-size:13px;color:{RED}">{n}</span>'
                    f'<span class="serif" style="font-size:40px;line-height:1">{t}</span><span style="font-size:16px;line-height:1.55;color:#cfcfcc">{e(d)}</span></li>' for n, t, d in steps)
rec_html = ''.join(f'<li class="row" style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1.2fr);gap:24px;padding:20px 10px;border-top:1px solid #cfcfcb"><span class="serif" style="font-size:30px;line-height:1">{e(o)}</span><span style="font-size:16px">{e(r)}</span><span class="mono" style="font-size:13px;color:#6a6a6a">{e(nt)}</span></li>' for o, r, nt in record)
hon_html = ''.join(f'<li class="reveal" style="display:grid;grid-template-columns:96px minmax(0,1fr);gap:20px;padding:20px 0;border-top:1px solid rgba(243,243,241,.2)"><span class="serif" style="font-size:40px;line-height:1;color:{RED}">{y}</span><span style="display:flex;flex-direction:column;gap:6px"><b style="font-size:19px">{e(t)}</b><span class="mono" style="font-size:13px;color:#a3a3a0">{e(pl)}</span></span></li>' for y, t, pl in honors)
cl_html = ''.join(f'<span style="{"font-family:Oswald,Arial Narrow,sans-serif;text-transform:uppercase;font-size:30px" if i % 3 == 1 else "font-size:20px"};font-weight:600;color:{"#8f8f8c" if i % 3 == 1 else INK}">{e(c)}</span>' for i, c in enumerate(clients))
studio_body = f'''<div style="font-family:'Inter',system-ui,sans-serif;color:{INK};background:{PAPER};min-width:0;overflow:clip">
<div class="grain" aria-hidden="true"></div>
{SITE_NAV('Studio')}
<header class="dk" style="position:relative;height:820px;overflow:hidden;background:#0b0b0b;color:{PAPER};display:flex;flex-direction:column;justify-content:flex-end">
<div style="position:absolute;inset:0"><dc-import name="Halftone" scene="ring" height="820px" hint-size="100%,820px"></dc-import></div>
<div aria-hidden="true" style="position:absolute;inset:0;pointer-events:none;background:linear-gradient(to top,rgba(11,11,11,.97) 0%,rgba(11,11,11,.88) 40%,rgba(11,11,11,.4) 62%,rgba(11,11,11,0) 80%),linear-gradient(to bottom,rgba(11,11,11,.75) 0,rgba(11,11,11,0) 160px)"></div>
<div style="position:relative;{WRAP};padding-bottom:64px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:32px;pointer-events:none">
<div style="flex:1 1 640px;display:flex;flex-direction:column;gap:18px">
<span class="mono rise" style="font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:#b4b4b0">Studio · Jenseits LLC · Brooklyn, NY</span>
<h1 class="serif" style="margin:0;text-shadow:0 2px 24px rgba(0,0,0,.6);font-size:clamp(72px,10vw,164px);line-height:.84">{title_html('Michael', 'Leng.')}</h1></div>
<p class="rise" style="flex:0 1 460px;margin:0;font-size:19px;line-height:1.55;color:#cfcfcc;animation-delay:.6s">Jenseits is German for “beyond”, and it’s the name of my studio. I’m a design-systems lead for motion, data-viz and on-air graphics, and a creative technologist who takes the frame all the way through to working code.</p>
</div></header>
<main style="{WRAP}">
<section style="padding:96px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 24px" class="g">''' + ''.join(
    f'<div class="reveal" style="display:flex;flex-direction:column;gap:12px;padding:28px 24px 28px 0;border-top:2px solid {INK}"><span class="serif" style="font-size:clamp(48px,5vw,80px);line-height:.85">{b}</span><span style="font-size:15px;line-height:1.45;color:#3a3a3a">{e(c)}</span></div>'
    for b, c in (('Emmy', 'Sports Emmy 2016, Best Technical Team, with CBS Sports'), ('10+ YR', 'Broadcast, social and digital motion systems'), ('100M+', 'Viewers reached by the CBS Sports work'), ('Parsons', 'Faculty: motion graphics & AI-assisted production'))) + f'''</section>
<section style="padding:112px 0 0" class="g"><div class="g" style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:48px">
<h2 class="serif reveal" style="margin:0;font-size:clamp(44px,5vw,76px);line-height:.92">One designer, <span class="it">the whole pipeline.</span></h2>
<div class="reveal" style="display:flex;flex-direction:column;gap:20px;font-size:19px;line-height:1.6">
<p style="margin:0">Jenseits is my Brooklyn motion and creative-technology studio: the home for my portfolio, my teaching and the experiments that feed the systems work. What ties it together is systems: design and motion that other people can run, at the pace of live media.</p>
<p style="margin:0">My background is broadcast. At CBS Sports I was part of the team that redesigned the entire broadcast package and launched it at Super Bowl 50, work that won a Sports Emmy. Since then I’ve led motion and brand work in-house at Fubo TV and Public.com, designed for clients from Cash App and Intuit to a permanent museum installation in Mississippi, and now build on-air graphics and editorial chart systems at Yahoo Finance.</p>
<p style="margin:0">The same hands that design the frame build it: After Effects and Cinema 4D for broadcast, Three.js, GLSL and React when the screen is a browser, and AI-assisted tools folded into a real production pipeline, with a designer’s hand on every frame.</p>
<p style="margin:0">I also teach motion graphics and AI-assisted production at Parsons School of Design.</p>
</div></div></section>
</main>
<section class="dk" style="margin-top:112px;background:{INK};color:{PAPER};padding:96px 0">
<div style="{WRAP};display:flex;flex-direction:column;gap:40px">{sec_head('Process', 'From frame', 'to ship', 'Every project gets a framework that scales, and gets to the real thing early.', dark=True)}
<ol class="g" style="list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px">{step_html}</ol></div></section>
<main style="{WRAP}">
<section style="padding:112px 0 0;display:flex;flex-direction:column;gap:32px">{sec_head('Record', 'Where the', 'work happened')}
<ol style="list-style:none;margin:0;padding:0;border-bottom:1px solid #cfcfcb">{rec_html}</ol>
<a href="{RES}" target="_blank" rel="noopener" class="btn mono" style="align-self:flex-start;font-size:15px;min-height:44px;display:flex;align-items:center;gap:8px;color:{RED}">Download the résumé (PDF) <span class="arr">↓</span></a></section>
<section style="padding:112px 0 0;display:flex;flex-direction:column;gap:32px">{sec_head('Clients', 'Seen on &', 'made at')}
<div class="reveal" style="display:flex;flex-wrap:wrap;gap:22px 44px;align-items:baseline">{cl_html}</div></section>
</main>
<section class="dk" style="margin-top:112px;background:#0b0b0b;color:{PAPER};padding:96px 0">
<div class="g" style="{WRAP};display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:48px">
<h2 class="serif reveal" style="margin:0;font-size:clamp(44px,5vw,76px);line-height:.92">Recognition <span class="it">&amp; shows</span></h2>
<ol style="list-style:none;margin:0;padding:0">{hon_html}</ol></div></section>
<main style="{WRAP}">
<section class="reveal" style="margin:112px 0 0;border-radius:12px;background:{RED};color:{INK};padding:64px 56px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:32px">
<h2 class="serif" style="margin:0;font-size:clamp(56px,7vw,112px);line-height:.86">The short <br><span style="color:#f3f3f1">version.</span></h2>
<div style="display:flex;flex-direction:column;gap:12px">
<a href="{RES}" target="_blank" rel="noopener" class="btn" style="display:flex;align-items:stretch;background:{INK};color:{PAPER};font-size:18px;font-weight:600;border-radius:8px"><span style="padding:18px 24px">Résumé (PDF)</span><span style="display:flex;align-items:center;padding:0 20px;background:{PAPER};color:{INK}"><span class="arr">↓</span></span></a>
<a href="Main.dc.html#contact" class="btn mono" style="font-size:15px;min-height:44px;display:flex;align-items:center;gap:8px">Get in touch <span class="arr">→</span></a>
<a href="mailto:mleng@mleng.co" class="mono" style="font-size:15px;min-height:44px;display:flex;align-items:center">mleng@mleng.co</a></div></section>
<footer style="margin-top:72px;padding:24px 0 72px;border-top:2px dashed {INK};display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px" class="mono">
<a href="Main.dc.html" class="btn back" style="font-size:15px;min-height:44px;display:flex;align-items:center;gap:8px"><span class="arr">←</span> Home</a>
<a href="Work.dc.html" class="btn" style="font-size:15px;min-height:44px;display:flex;align-items:center;gap:8px">See the work <span class="arr">→</span></a>
</footer>
</main>
</div>'''
open(f'{OUT}/Studio.dc.html', 'w').write(doc_wrap('Jenseits — Studio', studio_body, 5200, 'class Component extends DCLogic {\n  renderVals() { return {}; }\n}'))
print('site pages written')
