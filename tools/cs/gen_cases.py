"""Generate Jenseits case-study artboards from one layout system.
Usage: python3 gen_cases.py <ids.txt> <outdir>
"""
import sys, html, json

IDS = {l.split()[0]: '/_blob/' + l.split()[1] for l in open(sys.argv[1]) if l.strip()}
OUT = sys.argv[2]
B = lambda k: IDS[k]
# assets uploaded earlier in the session
X = {
    'cbs-eye': '/_blob/55345fc537341cca2774a9983edc0a56', 'ncaa': '/_blob/7127437bbd521c8b8e87e4b3df509de6',
    'nfl-gb': '/_blob/6034b90a32a56b65d8e135f62b935b62', 'nfl-sea': '/_blob/97a6fe204fb4d0b012f13120a9aead76',
    'nfl-arz': '/_blob/d0a69cdcb8dc47cd8671532f7a598254', 'nfl-cin': '/_blob/085e64dba2207cb8efdf5a070c71134d',
    'nfl-pit': '/_blob/ee0d637b401c84e3fbe24677e7cfe520', 'nfl-fitz': '/_blob/145780a3b594037138d7dfcd00a2f77c',
    'minshew': '/_blob/b95b69bc1fa7246da892b00b760e0383', 'watson': '/_blob/eb3b65323a4a6f1aa2240459fe60f9d4',
    'newyear': '/_blob/6f4f693d17a640f7c690dd2bd5c08327', 'thanks': '/_blob/26d422e3283954132f7092c05cbf7eff',
    'public': '/_blob/2fa0e3b93450d60aa3f99d2fec65d895', 'msmax': '/_blob/201bb90036659809261f6bac89806c2a',
    'fubo-fsn': '/_blob/bcaf43d523cd27c3a29baf83ecfed49f', 'lab-yuanfen': '/_blob/93b475bbd26ec08ae8153da56866e507',
    'lab-void': '/_blob/5b9ab4450d0c32f66c5e2b4612691ca4',
}
e = lambda s: html.escape(s, quote=True)
INK, PAPER, RED, DIM = '#121212', '#f3f3f1', '#ED1C24', '#8f8f8c'

CSS = """body{margin:0;background:#f3f3f1}a{color:inherit;text-decoration:none}::selection{background:#121212;color:#f3f3f1}
.mono{font-family:'IBM Plex Mono',ui-monospace,monospace}.serif{font-family:'Oswald','Arial Narrow',sans-serif;font-weight:600;text-transform:uppercase;letter-spacing:-0.005em}.it{color:#8f8f8c}.dk .it{color:#7a7a7a}header.dk .it{color:#a3a3a0}
@keyframes rise{from{opacity:0;transform:translateY(28px)}to{opacity:1;transform:none}}.rise{animation:rise 1s cubic-bezier(.2,.7,.1,1) both}
@keyframes up{from{transform:translateY(108%)}to{transform:none}}.mask{display:inline-block;overflow:hidden;vertical-align:top;padding:0 .04em .08em}.mask>span{display:inline-block;animation:up 1.2s cubic-bezier(.2,.8,.1,1) both}
@keyframes pulse{50%{opacity:.25}}@keyframes xf{0%{opacity:0}3%,25%{opacity:1}28%,100%{opacity:0}}.xf img{position:absolute;inset:0;animation:xf 16s linear infinite both}.xf img:first-child{opacity:1}.rec{animation:pulse 1.2s ease-in-out infinite}
@keyframes grain{0%,100%{transform:translate(0,0)}25%{transform:translate(-3%,2%)}50%{transform:translate(2%,-3%)}75%{transform:translate(3%,3%)}}
.grain{position:fixed;inset:-20%;background:url(/_blob/ee52c9808ee1afb3303957de954220e0) repeat;opacity:.05;pointer-events:none;z-index:90;animation:grain .9s steps(4) infinite}
.btn{border-radius:8px;overflow:hidden}.btn .arr{display:inline-block;transition:transform .35s cubic-bezier(.2,.7,.1,1)}.btn:hover .arr{transform:translateX(6px)}.back:hover .arr{transform:translateX(-6px)}
.media{position:relative;border-radius:10px;overflow:hidden;background:#111}.media img{transition:transform 1.1s cubic-bezier(.2,.7,.1,1)}.media:hover img{transform:scale(1.035)}
.row{transition:background .3s,color .3s}.row:hover{background:#121212;color:#f3f3f1}
@supports (animation-timeline:view()){.reveal{animation:rise linear both;animation-timeline:view();animation-range:entry 0% entry 70%}}
@media (max-width:860px){.g{grid-template-columns:repeat(2,minmax(0,1fr))!important}.sp{grid-column:span 2!important}}@media (max-width:520px){.g{grid-template-columns:minmax(0,1fr)!important}.sp{grid-column:auto!important}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
.mnav{display:none;position:relative}.mnav>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:10px;height:52px;padding:0 18px;box-sizing:border-box;background:#121212;color:#f3f3f1;border:1px solid rgba(243,243,241,.22);border-radius:10px;font-size:15px;font-weight:500}.mnav>summary::-webkit-details-marker{display:none}
.mnav .bars{display:inline-flex;flex-direction:column;gap:4px}.mnav .bars i{display:block;width:16px;height:2px;background:#f3f3f1}
.mnav .panel{position:fixed;left:12px;right:12px;top:84px;background:#121212;color:#f3f3f1;padding:8px;border-radius:12px;display:flex;flex-direction:column;box-shadow:0 24px 60px rgba(0,0,0,.35)}.mnav .panel a{padding:16px 18px;font-size:22px;font-weight:500;border-bottom:1px solid rgba(255,255,255,.12)}.mnav .panel a.cta{margin-top:8px;border:0;border-radius:8px;background:#f3f3f1;color:#121212}
@media (max-width:980px){nav .nl,nav .ctab{display:none!important}.mnav{display:block}}@media (max-width:760px){nav .chipc{display:none!important}}@media (max-width:520px){nav .allw{display:none!important}}"""

WRAP = 'max-width:1376px;width:100%;margin:0 auto;box-sizing:border-box;padding:0 32px'
CHIP = f'display:flex;align-items:center;gap:8px;height:52px;padding:0 16px;box-sizing:border-box;background:{INK};color:{PAPER};border:1px solid rgba(243,243,241,.22);border-radius:10px;font-size:14px'


def title_html(words, dim):
    out, d = [], 0.3
    for w in words.split():
        out.append(f'<span class="mask"><span style="animation-delay:{d:.2f}s">{e(w)}</span></span>'); d += .1
    for w in dim.split():
        out.append(f'<span class="mask"><span class="it" style="animation-delay:{d:.2f}s">{e(w)}</span></span>'); d += .1
    return ' '.join(out)


def sec_head(label, title, dim='', note='', dark=False):
    sub = '#cfcfcc' if dark else '#3a3a3a'
    chip = '#2a2a2a;color:#f3f3f1' if dark else '#e6e6e2;color:#121212'
    n = f'<p style="margin:0;max-width:420px;font-size:17px;line-height:1.55;color:{sub}">{e(note)}</p>' if note else ''
    d = f' <span class="it">{e(dim)}</span>' if dim else ''
    return (f'<div class="reveal" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px 40px">'
            f'<div style="display:flex;flex-direction:column;gap:16px"><span class="mono" style="align-self:flex-start;background:{chip};padding:7px 12px;border-radius:6px;font-size:13px">* {e(label)}</span>'
            f'<h2 class="serif" style="margin:0;font-size:clamp(40px,5vw,72px);line-height:.92">{e(title)}{d}</h2></div>{n}</div>')


def media(img, alt, ratio, cap='', url='', span=1, fit='cover', pos='center', bg='#111'):
    sp = f'grid-column:span {span};' if span > 1 else ''
    cls = ' sp' if span > 1 else ''
    inner = f'<div class="media" style="aspect-ratio:{ratio};background:{bg}"><img src="{img}" alt="{e(alt)}" loading="lazy" style="width:100%;height:100%;object-fit:{fit};object-position:{pos};display:block"></div>'
    if url:
        inner = inner.replace('</div>', f'<span class="mono" style="position:absolute;left:12px;bottom:12px;display:flex;align-items:center;gap:8px;padding:8px 12px;border-radius:8px;background:rgba(0,0,0,.72);color:#f3f3f1;font-size:13px"><span style="width:0;height:0;border-left:9px solid {RED};border-top:6px solid transparent;border-bottom:6px solid transparent"></span>Watch</span></div>', 1)
    c = f'<figcaption class="mono" style="font-size:12px;line-height:1.4;color:#6a6a6a">{e(cap)}</figcaption>' if cap else ''
    body = f'<figure class="reveal{cls}" style="{sp}margin:0;display:flex;flex-direction:column;gap:10px;min-width:0">{inner}{c}</figure>'
    if url:
        body = f'<a href="{e(url)}" target="_blank" rel="noopener" class="reveal{cls}" style="{sp}display:block;min-width:0">' + body.replace(f'class="reveal{cls}" style="{sp}', 'style="', 1) + '</a>'
    return body


def grid(items, cols, ratio, **kw):
    cells = ''.join(media(i['img'], i.get('alt', i.get('cap', '')), i.get('ratio', ratio), i.get('cap', ''), i.get('url', ''), i.get('span', 1), i.get('fit', 'cover'), i.get('pos', 'center')) for i in items)
    return f'<div class="g" style="display:grid;grid-template-columns:repeat({cols},minmax(0,1fr));gap:28px 20px">{cells}</div>'


def phones(items, cols=6):
    cells = ''
    for i in items:
        cells += (f'<figure class="reveal" style="margin:0;display:flex;flex-direction:column;gap:10px;min-width:0">'
                  f'<div style="padding:7px;border-radius:26px;background:{INK};box-shadow:0 18px 40px rgba(0,0,0,.18)"><div style="aspect-ratio:9/16;border-radius:20px;overflow:hidden;background:#000">'
                  f'<img src="{i["img"]}" alt="{e(i["cap"])}" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block"></div></div>'
                  f'<figcaption class="mono" style="font-size:12px;color:#6a6a6a">{e(i["cap"])}</figcaption></figure>')
    return f'<div class="g" style="display:grid;grid-template-columns:repeat({cols},minmax(0,1fr));gap:24px 18px">{cells}</div>'


def monitor(img, label, cap, ratio='16/9'):
    corners = ''.join(f'<span aria-hidden="true" style="position:absolute;{v}:18px;{h}:18px;width:26px;height:26px;border-{v}:2px solid #f3f3f1;border-{h}:2px solid #f3f3f1"></span>' for v in ('top', 'bottom') for h in ('left', 'right'))
    return (f'<figure class="reveal" style="margin:0;display:flex;flex-direction:column;gap:12px">'
            f'<div style="position:relative;border-radius:12px;overflow:hidden;background:#0b0b0b;padding:56px 56px 64px;color:#f3f3f1">'
            f'<div class="mono" style="position:absolute;top:22px;left:60px;right:60px;display:flex;justify-content:space-between;gap:12px;font-size:12px;letter-spacing:.06em">'
            f'<span style="display:flex;align-items:center;gap:8px"><span class="rec" style="width:8px;height:8px;border-radius:50%;background:{RED}"></span>PGM · {e(label)}</span>'
            f'<span style="display:flex;gap:8px">TC <dc-import name="Ticker" mode="timecode" hint-size="96px,16px"></dc-import></span></div>'
            f'<div style="aspect-ratio:{ratio};border-radius:4px;overflow:hidden;background:#000"><img src="{img}" alt="{e(cap)}" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block"></div>'
            f'{corners}</div><figcaption class="mono" style="font-size:12px;color:#6a6a6a">{e(cap)}</figcaption></figure>')


def reel(imgs, label, cap, ratio='16/9'):
    """Monitor that cross-fades through a set of frames (4 frames, 4s each)."""
    stack = ''.join(f'<img src="{i}" alt="" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block;animation-delay:{n*4}s">' for n, i in enumerate(imgs))
    m = monitor('X', label, cap, ratio)
    old = '<img src="X" alt="' + e(cap) + '" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block">'
    assert old in m
    return m.replace('background:#000">' + old, 'background:#000;position:relative" class="xf" role="img" aria-label="' + e(cap) + '">' + stack)


def wall(img, cap):
    person = ('<svg aria-hidden="true" viewBox="0 0 20 60" style="position:absolute;left:4%;bottom:0;height:57.5%;width:auto" fill="#ED1C24">'
              '<circle cx="10" cy="5" r="4.2"/><path d="M5 12h10l2 22h-3l-1.5 26h-3.5l-0.5-20-0.5 20H4.5L3 34H0z"/></svg>')
    return (f'<figure class="reveal" style="margin:0;display:flex;flex-direction:column;gap:12px">'
            f'<div style="display:flex;gap:14px;align-items:stretch">'
            f'<div class="mono" aria-hidden="true" style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;font-size:12px;color:#6a6a6a"><span style="flex:1;width:1px;background:#bdbdb9"></span>10′<span style="flex:1;width:1px;background:#bdbdb9"></span></div>'
            f'<div style="position:relative;flex:1;border-radius:6px;overflow:hidden;background:#000;aspect-ratio:905/339"><img src="{img}" alt="{e(cap)}" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block">{person}</div></div>'
            f'<figcaption class="mono" style="font-size:12px;color:#6a6a6a;padding-left:34px">{e(cap)} · Red figure shows a 5′9″ visitor at scale.</figcaption></figure>')


def pair(a, b):
    def side(x, lab):
        return (f'<figure class="reveal" style="margin:0;display:flex;flex-direction:column;gap:10px;min-width:0"><div class="media" style="aspect-ratio:16/9">'
                f'<img src="{x["img"]}" alt="{e(x["cap"])}" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block">'
                f'<span class="mono" style="position:absolute;top:12px;left:12px;padding:6px 10px;border-radius:6px;background:rgba(0,0,0,.72);color:#f3f3f1;font-size:12px;letter-spacing:.06em">{lab}</span></div>'
                f'<figcaption class="mono" style="font-size:12px;color:#6a6a6a">{e(x["cap"])}</figcaption></figure>')
    arrow = f'<div aria-hidden="true" style="display:flex;align-items:center;justify-content:center;font-size:28px;color:{RED}">→</div>'
    return f'<div class="g" style="display:grid;grid-template-columns:minmax(0,1fr) 40px minmax(0,1fr);gap:20px;align-items:start">{side(a, "ON SET")}{arrow}{side(b, "FINAL")}</div>'


def stats(items):
    cells = ''.join(f'<div class="reveal" style="display:flex;flex-direction:column;gap:12px;padding:28px 24px 28px 0;border-top:2px solid {INK}"><span class="serif" style="font-size:clamp(56px,6vw,96px);line-height:.85">{e(b)}</span><span style="font-size:15px;line-height:1.45;color:#3a3a3a">{e(c)}</span></div>' for b, c in items)
    return f'<div class="g" style="display:grid;grid-template-columns:repeat({len(items)},minmax(0,1fr));gap:0 24px">{cells}</div>'


def text2(cols):
    out = ''
    for head, paras, bullets in cols:
        body = ''.join(f'<p style="margin:0;font-size:18px;line-height:1.6">{e(p)}</p>' for p in paras)
        if bullets:
            body += '<ul class="mono" style="list-style:none;margin:0;padding:0;font-size:14px;line-height:1.5">' + ''.join(
                f'<li class="row" style="padding:14px 10px;border-top:1px solid #d9d9d6">{e(b)}</li>' for b in bullets) + '</ul>'
        out += f'<div class="reveal" style="display:flex;flex-direction:column;gap:20px;min-width:0"><h3 class="serif" style="margin:0;font-size:40px;line-height:1">{e(head)}</h3>{body}</div>'
    return f'<div class="g" style="display:grid;grid-template-columns:repeat({len(cols)},minmax(0,1fr));gap:48px">{out}</div>'


def statement(t):
    return f'<p class="serif reveal" style="margin:0;max-width:1100px;font-size:clamp(34px,4vw,58px);line-height:1.02;font-weight:500">{e(t)}</p>'


def band(title, dim, links):
    btns = ''.join(f'<a href="{e(u)}" target="_blank" rel="noopener" class="btn" style="display:flex;align-items:stretch;background:#f3f3f1;color:#121212;font-size:17px;font-weight:600"><span style="padding:16px 22px">{e(l)}</span><span style="display:flex;align-items:center;padding:0 18px;background:{RED};color:#121212"><span class="arr">↗</span></span></a>' for l, u in links)
    return (f'<section class="reveal dk" style="border-radius:12px;background:{INK};color:{PAPER};padding:56px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:32px">'
            f'<p class="serif" style="margin:0;font-size:clamp(36px,4vw,56px);line-height:.95;max-width:680px">{e(title)} <span class="it">{e(dim)}</span></p><div style="display:flex;flex-wrap:wrap;gap:12px">{btns}</div></section>')


def embed(src, poster, title, label='Runs in this page', note='', cta='Play here', ratio='16/9'):
    q = lambda v: e(v).replace('{', '&#123;')
    return (f'<div class="reveal"><dc-import name="Embed" src="{q(src)}" poster="{q(poster)}" title="{q(title)}" label="{q(label)}" note="{q(note)}" cta="{q(cta)}" ratio="{ratio}" '
            f'hint-size="100%,720px"></dc-import></div>')


def section(*parts, pad='112px 0 0'):
    return f'<section style="padding:{pad};display:flex;flex-direction:column;gap:40px">{"".join(parts)}</section>'


ORDER = ['yf', 'cbs', 'public', 'fubo', 'cash', 'careerbuilder', 'max', 'intuit', 'pbs', 'verneek', 'yuanfen', 'voidmatter', 'amity']
FILE = {k: f'Case-{k}.dc.html' for k in ORDER}
P = {}

P['cbs'] = dict(
    title='CBS', dim='Sports', cat='Broadcast design', kicker='Case study · Broadcast design · Sports Emmy',
    lede='A full broadcast package redesign that launched during Super Bowl 50 and won a Sports Emmy, then carried into college football studios, NFL transitions and title design.',
    hero=dict(field=B('field-cbs'), alt='Halftone render of the CBS Sports college football studio'),
    spec=[('Client', 'CBS Sports'), ('Role', 'Designer, Animator, Lead Designer'), ('Scope', 'Broadcast package · studio monitors · transitions · titles'), ('Recognition', 'Sports Emmy 2016, Best Technical Team'), ('Reach', '100M+ viewers')],
    blocks=lambda: [
        section(stats([('Emmy', 'Sports Emmy Award 2016, Best Technical Team'), ('SB50', 'The new design language launched during Super Bowl 50'), ('100M+', 'Viewers reached by the body of work')]), pad='96px 0 0'),
        section(sec_head('On air', 'NFL on', 'CBS', 'A team-transition bump: the shield breaks into the package’s lines and type.'), monitor(B('cbs-nflt-bump'), 'NFL BUMP', 'NFL on CBS · team transition bump')),
        section(sec_head('Studio redesign', 'College', 'football', 'A complete rehaul of the studio where the pregame, halftime and postgame shows are filmed: a sleeker, smoother animation language that sped up production and simplified the monitors.'),
                grid([dict(img=B('cbs-studio1'), cap='Studio backplates · Inside College Football', span=2), dict(img=B('cbs-top25'), cap='Top 25 rankings'),
                      dict(img=B('cbs-matchups'), cap="Today's matchups"), dict(img=B('cbs-baylor'), cap='Team graphic · Baylor'), dict(img=B('cbs-villanova'), cap='Team graphic · Villanova')], 3, '16/9')),
        section(sec_head('Transitions', 'NFL team', 'transitions', 'Team transitions, bumps and player transitions for the NFL on CBS.'),
                grid([dict(img=X['nfl-gb'], cap='Packers'), dict(img=X['nfl-sea'], cap='Seahawks'), dict(img=X['nfl-arz'], cap='Cardinals'),
                      dict(img=X['nfl-cin'], cap='Bengals'), dict(img=X['nfl-pit'], cap='Steelers bump'), dict(img=X['nfl-fitz'], cap='Player transition · Larry Fitzgerald')], 3, '16/9')),
        section(sec_head('Title design', 'Titles &', 'greetings'),
                grid([dict(img=X['minshew'], cap='Player title · Minshew Mania'), dict(img=X['watson'], cap='Player title · Deshaun Watson'),
                      dict(img=X['newyear'], cap='Holiday greeting · New Year'), dict(img=X['thanks'], cap='Holiday greeting · Thanksgiving')], 4, '16/9')),
    ])

P['public'] = dict(
    title='Public', dim='.com', cat='Brand film', kicker='Case study · Brand film · AI keynote · 2025',
    lede='A motion language for artificial intelligence, where clarity becomes conviction and infrastructure becomes trust: the Agentic Brokerage keynote film.',
    hero=dict(field=B('field-public'), alt='Halftone render of The Agentic Brokerage title frame'),
    spec=[('Client', 'Public.com'), ('Role', 'Designer, Editor'), ('Format', 'Keynote brand film'), ('Year', '2025'), ('Title', 'The Agentic Brokerage')],
    blocks=lambda: [
        section(sec_head('Screening', 'The Agentic', 'Brokerage', 'Public’s keynote film introducing its agentic brokerage. It plays right here.'),
                grid([dict(img=X['public'], cap='The Agentic Brokerage · Public.com keynote film, 2025', url='https://www.youtube.com/watch?v=p7KujM7Pbng')], 1, '16/9'), pad='96px 0 0'),
        section(sec_head('Styleframes', 'Design', 'frames', 'Styleframes for the film’s generated-asset sequences: a prompt, an AI index build, an agent recap.'),
                grid([dict(img=B('pub-sfD'), cap='Styleframe D · the prompt'), dict(img=B('pub-sfB'), cap='Styleframe B · index generated'),
                      dict(img=B('pub-sfC'), cap='Styleframe C · Red Planet Index'), dict(img=B('pub-sfA'), cap='Styleframe A · agent recap')], 2, '16/9')),
        section(statement('Clarity becomes conviction. Infrastructure becomes trust.')),
    ])

P['fubo'] = dict(
    title='Fubo', dim='Sports Network', cat='Broadcast identity', kicker='Case study · Broadcast identity · Art direction',
    lede='Art direction and animation for the launch of Fubo Sports Network: a brand-new streaming channel with hours of original programming every week.',
    hero=dict(field=B('field-fubo'), alt='Halftone render of the Fubo Sports Network ring slate'),
    spec=[('Client', 'Fubo'), ('Role', 'Art Director, Animator, Designer'), ('Scope', 'Full channel identity · brand library'), ('Package', 'Lower thirds · score bugs · transitions · show opens · logo animations'), ('Channel', 'Fubo Sports Network')],
    blocks=lambda: [
        section(sec_head('Promo', 'Movie', 'Network', 'Loops cut from the Fubo Movie Network promo.'),
                grid([dict(img=B('fubo-movie-genres'), cap='Fubo Movie Network promo · genre cards'), dict(img=B('fubo-movie-drama'), cap='Fubo Movie Network promo · Drama, Sci-Fi')], 2, '16/9')),
        section(sec_head('Identity', 'Logo', 'animations'),
                grid([dict(img=B('fubo-logo1'), cap='Logo animation · ring'), dict(img=B('fubo-logo2'), cap='Logo animation · brackets')], 2, '10/3')),
        section(sec_head('Interstitials', 'Slates', 'that move', 'Break slates built as a system: the rings spin up, THIS · IS · fubo types through the bracket, then the frame holds for the break. The movies channel slate wipes in and out on gold bars.'),
                grid([dict(img=B('fubo-v-fsn-slate'), cap='Fubo Sports Network break slate · ring build into the lockup'),
                      dict(img=B('fubo-v-movie-slate'), cap='Fubo Movies break slate · gold-bar wipe in and out')], 2, '16/9')),
        section(sec_head('Programming', 'Show', 'packages', 'Show opens and graphics across the channel’s original programming.'),
                grid([dict(img=B('fubo-football'), cap='Football Report'), dict(img=B('fubo-movie'), cap='Double Play Movie Night'), dict(img=B('fubo-soccer'), cap='Soccer field graphic'),
                      dict(img=B('fubo-clickr'), cap='Clickr'), dict(img=B('fubo-ring'), cap='Type ring loop', fit='contain'), dict(img=B('fubo-slate'), cap='Channel slate')], 3, '16/9')),
        section(sec_head('Show package', 'Call It', 'a Night', 'The late-night show with Julie Stewart-Binks: torn paper, a neon bracket lockup and the New York skyline, carried through the open, transitions and lower thirds.'),
                grid([dict(img=B('fubo-v-cian-assembly'), cap='Show open · the bracket draws on, the lockup builds and the skyline rises'),
                      dict(img=B('fubo-v-cian-transition'), cap='Transition · a paper-tear wipe through the Best of lockup'),
                      dict(img=B('fubo-v-cian-l3rd'), cap='Lower third · the show tag with the host cutout')], 3, '16/9')),
    ])

P['cash'] = dict(
    title='Cash', dim='App', cat='Performance marketing', kicker='Case study · Performance marketing · Systems',
    lede='A scalable performance-marketing system for Cash App: 98 assets across messaging, color, palettes and app features, from ideation to trafficking in under three weeks.',
    hero=dict(field=B('field-cash'), alt='Halftone render of a Cash App debit card ad'),
    spec=[('Client', 'Cash App'), ('Role', 'Lead Animator, Systems Designer'), ('Credits', 'Producer: Thao Le · Designer: Yaya Xu'), ('Delivered', '98 assets in 16×9 and 9×16'), ('Timeline', 'Under 3 weeks')],
    blocks=lambda: [
        section(stats([('98', 'Final assets delivered'), ('96', 'Messaging, feature and color combinations to scale'), ('<3 WK', 'Ideation, system, testing, QA and trafficking')]), pad='96px 0 0'),
        section(sec_head('9×16', 'The variant', 'matrix', 'One animation system, many headlines, palettes and products, built so messaging tests could run across social platforms.'),
                phones([dict(img=B('cash-ph01'), cap='Cash Card · yellow'), dict(img=B('cash-ph04'), cap='Bitcoin · black'), dict(img=B('cash-ph05'), cap='Cash back · black'),
                        dict(img=B('cash-ph07'), cap='Bitcoin 101 · black'), dict(img=B('cash-ph09'), cap='Bitcoin 101 · yellow'), dict(img=B('cash-ph10'), cap='Bitcoin 101 · yellow B')])),
        section(sec_head('R&D', 'Stroke', 'explorations', 'Studies for the signature line that ties every asset together.'),
                phones([dict(img=B('cash-st11'), cap='Stroke · grey'), dict(img=B('cash-st12'), cap='Stroke · B'), dict(img=B('cash-st13'), cap='Stroke · C'), dict(img=B('cash-st14'), cap='Stroke · D')], 4)),
        section(sec_head('System', 'Every', 'combination', 'The production matrix: every messaging, feature and color combination, mapped and scaled.'), '<div style="max-width:760px">' + grid([dict(img=B('cash-system'), cap='The production matrix', fit='contain', ratio='973/1193')], 1, '973/1193') + '</div>'),
    ])

P['careerbuilder'] = dict(
    title='Career', dim='Builder', cat='Social campaign', kicker='Case study · Social campaign · Kinetic type',
    lede='A typography-driven social campaign that leaned into the pain points of job hunting: six 4×5 assets with bold kinetic type, built to stop the scroll.',
    hero=dict(field=B('field-cb'), alt='Halftone render of CareerBuilder kinetic type'),
    spec=[('Client', 'CareerBuilder'), ('Role', 'Creative direction, Design, Animation'), ('Scope', '6 social assets · 4×5'), ('Platforms', 'Instagram · Facebook · LinkedIn'), ('Audience', 'Job seekers and employers')],
    blocks=lambda: [
        section(sec_head('The set', 'Six', 'themes', 'Job searching, resume tips, interview success, hiring trends, workplace insights and CareerBuilder’s own tools.'),
                grid([dict(img=B('cb-01'), cap='Discover new jobs'), dict(img=B('cb-03'), cap='Job search'), dict(img=B('cb-05'), cap='Build a resume')], 3, '4/5')),
    ])

P['max'] = dict(
    title='MS', dim='Max', cat='Museum installation', kicker='Case study · Museum installation · Permanent',
    lede='Lead animation and design for a 10′×40′ media wall at the Mississippi Arts + Entertainment Experience: one motion template that turns each of the state’s cultural icons into a film.',
    hero=dict(field=B('field-max'), alt='Halftone render of the media wall portrait grid'),
    spec=[('Client', 'Gallagher Design · Mississippi Arts + Entertainment Experience'), ('Role', 'Lead Animator, Designer, Compositor'), ('Format', '10′×40′ media wall · 4K'), ('Status', 'Permanent installation'), ('Press', 'Featured in DesignRush’s Best Videos')],
    blocks=lambda: [
        section(stats([('10′×40′', 'Media wall in the permanent exhibit'), ('4', 'Icon films from one template: Elvis Presley, Morgan Freeman, Oprah Winfrey, Tennessee Williams'), ('4608×1728', 'Full-frame render, delivered as left and right halves')]), pad='96px 0 0'),
        section(sec_head('The wall', 'Every icon,', 'in context', 'Around each icon, the globe carries the people they shaped and were shaped by: a quote, an archival photo and data tags that land on the globe as the story moves.'),
                grid([dict(img=B('max-v-story'), cap='Oprah Winfrey · Shonda Rhimes’ quote, the archival photo and the data tags cycle around the globe', span=2)], 2, '8/3')),
        section(sec_head('The system', 'One template,', 'every icon', 'Each film runs the same beats, so a new icon drops straight into the template: the portrait is pulled from a wall of Mississippians, the wall becomes a globe, the circle of peers orbits in, and the globe hands off to the next icon.'),
                grid([dict(img=B('max-v-wall'), cap='01 · The wall of faces scatters into particles that form the globe'),
                      dict(img=B('max-v-peers'), cap='02 · Tennessee Williams’ circle of peers orbits in, then docks in the corner'),
                      dict(img=B('max-v-handoff'), cap='03 · The globe dissolves and the next icon is pulled from the wall'),
                      dict(img=B('max-r4'), cap='Same frame, any icon · Morgan Freeman with Tim Robbins, Rita Moreno and Denzel Washington')], 2, '8/3')),
    ])

P['intuit'] = dict(
    title='Intuit', dim='Employer Brand', cat='Employer brand', kicker='Case study · Employer brand · Remote shoot',
    lede='Rebranding the culture of Intuit for top tech talent: four hero films shot remotely during the pandemic, wrapped in a sci-fi visual language.',
    hero=dict(field=B('field-intuit'), alt='Halftone render of the Intuit Disruptor title card'),
    spec=[('Client', 'Intuit'), ('Role', 'Lead Designer, Animator, Compositor'), ('Delivered', '16 assets · 4 hero films'), ('Timeline', '~4–5 weeks, ideation to trafficking'), ('Production', 'Directed remotely')],
    blocks=lambda: [
        section(stats([('4', 'Engineers, shot and directed remotely'), ('16', 'Assets delivered'), ('~5 WK', 'From ideation through shooting, post and trafficking')]), pad='96px 0 0'),
        section(sec_head('Shoot to final', 'Green screen', 'to sci-fi', 'Each engineer was filmed at home on green screen, then composited into the campaign’s world.'),
                pair(dict(img=B('intuit-gs1'), cap='Remote green-screen setup · Justin'), dict(img=B('intuit-justin'), cap='Final composite · Justin')),
                grid([dict(img=B('intuit-gs2'), cap='Remote green-screen setup · Simon'), dict(img=B('intuit-creator'), cap='Campaign title card')], 2, '16/9')),
        section(sec_head('Out of home', 'In the', 'wild'), grid([dict(img=B('intuit-volta'), cap='Volta screen · Stonestown, San Francisco'), dict(img=B('intuit-taxi'), cap='Taxi tops')], 2, '16/10')),
        section(sec_head('Also for Intuit', 'Product', 'notifications', 'An Intuit brand animation from 2021: TurboTax, QuickBooks and Mint notifications stacking into the masterbrand.'), monitor(B('intuit-notif'), 'INTUIT · NOTIFICATIONS', 'Intuit brand · notifications animation, 2021')),
    ])

P['pbs'] = dict(
    title='PBS', dim='Space Time', cat='Show identity', kicker='Case study · Show identity · Science',
    lede='The original visual identity and episode animation for PBS Space Time, the astrophysics series hosted by Gabe Perez-Giz, produced at Kornhaber Brown.',
    hero=dict(field=B('field-pbs'), alt='Halftone render of the Space Time title card'),
    spec=[('Client', 'PBS Digital Studios'), ('Role', 'Original Designer, Animator'), ('Studio', 'Kornhaber Brown'), ('Host', 'Gabe Perez-Giz'), ('Audience', '700K+ subscribers')],
    blocks=lambda: [
        section(statement('The outer reaches of space, the craziness of astrophysics, the possibilities of sci-fi, and anything else beyond Planet Earth.'), pad='96px 0 0'),
        section(sec_head('Motion', 'Episode', 'animation', 'A diagram sequence cut from a 2015 animation export: the show’s flat, labelled explainer language.'),
                monitor(B('st-diagram'), 'SPACE TIME · EP. DIAGRAM', 'Satellite dish → Earth’s rotation · Fg = Gm₁m₂/r²', '3/2')),
        section(sec_head('Episodes', 'Watch', 'an episode', 'Each one plays right here, no new tab.'),
                grid([dict(img=B('pbs-ep1'), cap='The Edge of the Universe', url='https://www.youtube.com/watch?v=AwwIFcdUFrE'),
                      dict(img=B('pbs-ep2'), cap='Are Space and Time an Illusion?', url='https://www.youtube.com/watch?v=YycAzdtUIko'),
                      dict(img=B('pbs-ep3'), cap='Black Holes', url='https://www.youtube.com/watch?v=vNaEBbFbvcY')], 3, '16/9')),
    ])

P['verneek'] = dict(
    title='Verneek', dim='AI', cat='Brand identity', kicker='Case study · Brand identity · AI',
    lede='Brand development for Verneek, an AI startup: exploring the voice of AI, and what a conversational AI brain could look like.',
    hero=dict(field=B('field-verneek'), alt='Halftone render of a Verneek orb study'),
    spec=[('Client', 'Verneek'), ('Role', 'Senior Brand Designer'), ('Scope', 'Brand development · asset ideation · direction'), ('Key solve', 'Defining the voice of AI'), ('Year', '2024')],
    blocks=lambda: [
        section(statement('What does a conversational AI brain look like?'), pad='96px 0 0'),
        section(sec_head('Logo in motion', 'The mark,', 'assembling', 'Particles find each other and become the mark, then the iridescent brain comes alive inside it.'),
                grid([dict(img=B('vk-intro'), cap='Logo build · particles to mark'), dict(img=B('vk-iris'), cap='Iridescent mark · loop'), dict(img=B('vk-green'), cap='Alternate mark · green')], 3, '4/5')),
        section(sec_head('Exploration board', 'Orb', 'studies', 'Iterations on the voice of AI, and on what a future of AI could, and would, look like.'),
                grid([dict(img=B('verneek-orb'), cap='Composite orb · loop'), dict(img=B('vk-o1'), cap='Orb study 01'), dict(img=B('vk-o2'), cap='Orb study 02'),
                      dict(img=B('vk-o3'), cap='Orb study 03'), dict(img=B('vk-o4'), cap='Orb study 04'), dict(img=B('vk-logo'), cap='Wordmark lockup')], 3, '1/1')),
        section(sec_head('In context', 'The brain,', 'at work'), grid([dict(img=B('vk-c1'), cap='Composite · scene 01'), dict(img=B('vk-c2'), cap='Composite · scene 02')], 2, '16/9')),
    ])

P['yuanfen'] = dict(
    title='yuánfèn', dim='缘分', cat='Lab · Interactive', kicker='Case study · Lab · Interactive · 2025',
    lede='An interactive piece about destined connection: two particle souls, a flow field, and an exchange that can’t be undone.',
    hero=dict(scene='souls'),
    spec=[('Role', 'Concept, design, code, sound'), ('Stack', 'WebGL · Three.js · Tone.js'), ('Version', 'v14.2'), ('Year', '2025'), ('Status', 'Live on Vercel')],
    blocks=lambda: [
        section(text2([('Under the hood', [], ['Two 25K-particle systems on a toroidal flow field', 'Permanent particle exchange on merge', 'FM-synthesis audio in Tone.js', 'ACES tonemapping, halation, split-toning, shadow density lift, contrast pivot', 'Flat inline GLSL for Windows/ANGLE; one view-source-able file'])]), pad='96px 0 0'),
        section(sec_head('The piece', 'Live', 'in the browser'), embed('https://www.jenseits.xyz/play/yuanfen/', X['lab-yuanfen'], 'yuánfèn', 'Live · WebGL + sound', 'Best with sound and full screen. Move the cursor; let the two souls meet.', 'Run it here')),
    ])

P['voidmatter'] = dict(
    title='Untitled', dim='(I–VIII)', cat='Lab · Real-time', kicker='Case study · Lab · Real-time · 2026',
    lede='A universe that learns how you move, then a black hole takes it apart.',
    hero=dict(scene='ring'),
    spec=[('Role', 'Concept, design, code'), ('Stack', 'Three.js · GLSL · Tone.js'), ('Year', '2026'), ('Status', 'Live on Vercel'), ('Grade', 'Matched to yuánfèn')],
    blocks=lambda: [
        section(text2([('Under the hood', [], ['Accretion disc and particle systems', 'Screen-space gravitational lensing', 'Relativistic Doppler beaming', 'Blackbody temperature ramp', 'Cinematic grade pass matched to yuánfèn'])]), pad='96px 0 0'),
        section(sec_head('The piece', 'Live', 'in the browser'), embed('https://www.jenseits.xyz/play/untitled/', X['lab-void'], 'Untitled (I–VIII)', 'Live · WebGL + sound', 'A universe that learns how you move. Watch it come apart.', 'Run it here')),
    ])


exec(open('/home/claude/cs/case_yf.py').read())
exec(open('/home/claude/cs/case_amity.py').read())
exec(open('/home/claude/cs/ext_helpers.py').read())
exec(open('/home/claude/cs/ext_data.py').read())


def page(key):
    p = P[key]
    i = ORDER.index(key)
    nxt = ORDER[(i + 1) % len(ORDER)]
    nt = (P[nxt]['title'] + ' ' + P[nxt]['dim']).strip()
    h = p['hero']
    if 'scene' in h:
        hero_imp = f'<dc-import name="Halftone" scene="{h["scene"]}" height="760px" hint-size="100%,760px"></dc-import>'
    else:
        hero_imp = f'<dc-import name="Halftone" scene="work" field="{h["field"]}"{(' fieldm="' + h["fieldm"] + '"') if h.get("fieldm") else ''} poster="{h["field"]}" alt="{e(h["alt"])}" height="760px" hint-size="100%,760px"></dc-import>'
    sting = '<dc-import name="LogoSting" compact="{{ true }}" ground="black" cw="{{ 176 }}" ch="{{ 50 }}" hint-size="176px,50px"></dc-import>'
    nav = (f'<div class="prog" aria-hidden="true"></div><div style="position:sticky;top:0;z-index:80;height:0"><nav aria-label="Case study" class="rise" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;padding:18px 24px">'
           f'<a href="Main.dc.html" aria-label="Jenseits, home" style="display:flex;align-items:center;height:52px;padding:0 6px;box-sizing:border-box;background:{INK};border:1px solid rgba(243,243,241,.22);border-radius:10px;overflow:hidden">{sting}</a>'
           f'<span class="mono chipc" style="{CHIP};color:#9a9a96">Case study {i + 1:02d} / {len(ORDER):02d} · {e(p["cat"])}</span>'
           f'<span style="display:flex;gap:8px"><a href="Work.dc.html" class="btn back mono allw" style="{CHIP}"><span class="arr">←</span> All work</a>'
           f'<a href="{FILE[nxt]}" class="btn mono" style="{CHIP}">Next <span class="arr">→</span></a></span></nav></div>')
    spec = ''.join(f'<div style="padding:28px 24px 28px 0;display:flex;flex-direction:column;gap:8px;min-width:0"><dt class="mono" style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#6a6a6a">{e(k)}</dt><dd style="margin:0;font-size:17px;line-height:1.4">{e(v)}</dd></div>' for k, v in p['spec'])
    blocks = ''.join(p['blocks']())
    x = EXT[key]
    r = x['reel']
    reel = wall(X['msmax'], 'The MAX media wall · Morgan Freeman sequence').replace('<figure class="reveal"', '<figure class="reveal bleed" ', 0) if r == 'WALL' else reel_band(r['items'], r['label'], r['cap'], r.get('ratio', '16/9'), r.get('url', ''), r.get('fit', 'cover'), r.get('cols', 1))
    if r == 'WALL':
        reel = f'<section class="bleed dk" style="background:#0b0b0b;color:{PAPER}"><div style="{WRAP};padding-top:40px;padding-bottom:40px">' + wall(X['msmax'], 'The MAX media wall · Morgan Freeman sequence').replace('color:#6a6a6a', 'color:#a3a3a0') + '</div></section>'
    process = process_strip(x['process']) if x.get('process') else ''
    system = '' if x.get('system') is False else system_block(key, x.get('frame'))
    credits = credits_block(x['credits'])
    index = index_strip(key)
    pn = prevnext(key)
    body = f'''<div style="font-family:'Inter',system-ui,sans-serif;color:{INK};background:{PAPER};min-width:0;overflow:clip">
<div class="grain" aria-hidden="true"></div>
{nav}
<header class="dk" style="position:relative;height:760px;overflow:hidden;background:#0b0b0b;color:{PAPER};display:flex;flex-direction:column;justify-content:flex-end">
<div style="position:absolute;inset:0">{hero_imp}</div>
<div aria-hidden="true" style="position:absolute;inset:0;pointer-events:none;background:linear-gradient(to top,rgba(11,11,11,.97) 0%,rgba(11,11,11,.9) 42%,rgba(11,11,11,.55) 62%,rgba(11,11,11,0) 82%),linear-gradient(to bottom,rgba(11,11,11,.75) 0,rgba(11,11,11,0) 120px)"></div>
<div style="position:relative;{WRAP};padding-bottom:56px;display:flex;flex-direction:column;gap:16px;pointer-events:none">
<span class="mono rise" style="font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:#b4b4b0;animation-delay:.15s">{e(p["kicker"])}</span>
<h1 class="serif" style="margin:0;text-shadow:0 2px 24px rgba(0,0,0,.6);font-size:clamp(64px,9vw,148px);line-height:.86;letter-spacing:-0.01em">{title_html(p["title"], p["dim"])}</h1>
<p class="rise" style="margin:0;max-width:620px;font-size:19px;line-height:1.5;color:#cfcfcc;animation-delay:.6s">{e(p["lede"])}</p>
</div>
</header>
<main style="{WRAP}">
<dl class="reveal g" style="margin:0;display:grid;grid-template-columns:repeat({len(p["spec"])},minmax(0,1fr));border-bottom:2px dashed {INK}">{spec}</dl>
{reel}
{process}
{blocks}
{system}
{credits}
{index}
<footer style="margin-top:72px;padding:0 0 72px;display:flex;flex-direction:column;gap:28px">
{pn}
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px;padding-top:24px;border-top:2px dashed {INK}">
<a href="Work.dc.html" class="btn back mono" style="font-size:15px;min-height:44px;display:flex;align-items:center;gap:8px"><span class="arr">←</span> Back to all work</a>
<a href="Studio.dc.html" class="btn mono" style="font-size:15px;min-height:44px;display:flex;align-items:center;gap:8px">About the studio <span class="arr">→</span></a>
<a href="Main.dc.html#contact" class="btn mono" style="font-size:15px;min-height:44px;display:flex;align-items:center;gap:8px;color:{RED}">Get in touch <span class="arr">→</span></a>
</div>
</footer>
</main>
</div>'''
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Jenseits — {e(p["title"] + " " + p["dim"]).strip()} case study</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{p.get("h", 4000)}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
    open(f'{OUT}/{FILE[key]}', 'w').write(doc)
    return FILE[key], len(doc)


HEIGHTS = {'yf': 7000, 'cbs': 5600, 'public': 6400, 'fubo': 4700, 'cash': 5800, 'careerbuilder': 3700, 'max': 3500, 'intuit': 4300, 'pbs': 3400, 'verneek': 5300, 'yuanfen': 2700, 'voidmatter': 2700, 'amity': 6200}
for k in ORDER:
    P[k]['h'] = HEIGHTS[k]
    print(page(k))
json.dump({'order': ORDER, 'files': FILE, 'heights': HEIGHTS, 'titles': {k: (P[k]['title'] + ' ' + P[k]['dim']).strip() for k in ORDER}}, open(f'{OUT}/../cases.json', 'w'), ensure_ascii=False)

exec(open('/home/claude/cs/gen_site.py').read())
