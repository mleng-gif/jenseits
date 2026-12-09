import re as _re_m
_re_yt = _re_m.compile(r'youtube\.com/watch\?v=([\w-]{6,})')
# ---- Yahoo Finance case + Public.com additions (exec'd from gen_cases.py before ext_helpers) ----
VIDS = {B(k) for k in IDS if k.startswith(('yf-v-', 'pub-v-', 'fubo-v-'))}


def _tag(src, alt, fit='cover', pos='center'):
    st = f'width:100%;height:100%;object-fit:{fit};object-position:{pos};display:block'
    if src in VIDS:
        return f'<video src="{src}" autoplay muted loop playsinline preload="metadata" aria-label="{e(alt)}" style="{st}"></video>'
    return f'<img src="{src}" alt="{e(alt)}" loading="lazy" style="{st}">'


def media(img, alt, ratio, cap='', url='', span=1, fit='cover', pos='center', bg='#111'):
    _yt = _re_yt.search(url or '')
    if _yt:
        sp = f'grid-column:span {span};' if span > 1 else ''
        cls = ' sp' if span > 1 else ''
        c = f'<figcaption class="mono" style="font-size:12px;line-height:1.4;color:#6a6a6a">{e(cap)}</figcaption>' if cap else ''
        q = lambda v: e(v).replace('{', '&#123;')
        return (f'<figure class="reveal{cls}" style="{sp}margin:0;display:flex;flex-direction:column;gap:10px;min-width:0">'
                f'<dc-import name="Embed" src="https://www.youtube-nocookie.com/embed/{_yt.group(1)}?autoplay=1&amp;rel=0&amp;modestbranding=1" poster="{q(img)}" title="{q(cap.split(" · ")[0] or alt)}" label="Film" note="" cta="Watch" compact="{{{{ true }}}}" ratio="{ratio}" hint-size="100%,400px"></dc-import>{c}</figure>')
    sp = f'grid-column:span {span};' if span > 1 else ''
    cls = ' sp' if span > 1 else ''
    inner = f'<div class="media" style="aspect-ratio:{ratio};background:{bg}">{_tag(img, alt, fit, pos)}</div>'
    if url:
        inner = inner[:-6] + f'<span class="mono" style="position:absolute;left:12px;bottom:12px;display:flex;align-items:center;gap:8px;padding:8px 12px;border-radius:8px;background:rgba(0,0,0,.72);color:#f3f3f1;font-size:13px"><span style="width:0;height:0;border-left:9px solid {RED};border-top:6px solid transparent;border-bottom:6px solid transparent"></span>Watch</span></div>'
    c = f'<figcaption class="mono" style="font-size:12px;line-height:1.4;color:#6a6a6a">{e(cap)}</figcaption>' if cap else ''
    body = f'<figure class="reveal{cls}" style="{sp}margin:0;display:flex;flex-direction:column;gap:10px;min-width:0">{inner}{c}</figure>'
    if url:
        body = f'<a href="{e(url)}" target="_blank" rel="noopener" class="reveal{cls}" style="{sp}display:block;min-width:0">' + body.replace(f'class="reveal{cls}" style="{sp}', 'style="', 1) + '</a>'
    return body


def versus(a, b, la, lb, ratio='16/9', cols='minmax(0,1fr) 40px minmax(0,1fr)'):
    """Before/after pair with custom labels."""
    def side(x, lab):
        return (f'<figure class="reveal" style="margin:0;display:flex;flex-direction:column;gap:10px;min-width:0"><div class="media" style="aspect-ratio:{x.get("ratio", ratio)};background:#111">'
                f'{_tag(x["img"], x["cap"], x.get("fit", "cover"))}'
                f'<span class="mono" style="position:absolute;top:12px;left:12px;padding:6px 10px;border-radius:6px;background:rgba(0,0,0,.72);color:#f3f3f1;font-size:12px;letter-spacing:.06em">{e(lab)}</span></div>'
                f'<figcaption class="mono" style="font-size:12px;color:#6a6a6a">{e(x["cap"])}</figcaption></figure>')
    arrow = f'<div aria-hidden="true" style="display:flex;align-items:center;justify-content:center;font-size:28px;color:{RED};padding-top:18%">→</div>'
    return f'<div class="g" style="display:grid;grid-template-columns:{cols};gap:20px;align-items:start">{side(a, la)}{arrow}{side(b, lb)}</div>'


def vphones(items, cols=4):
    cells = ''
    for i in items:
        cells += (f'<figure class="reveal" style="margin:0;display:flex;flex-direction:column;gap:10px;min-width:0">'
                  f'<div style="padding:7px;border-radius:26px;background:{INK};box-shadow:0 18px 40px rgba(0,0,0,.18)"><div style="aspect-ratio:9/16;border-radius:20px;overflow:hidden;background:#000">'
                  f'{_tag(i["img"], i["cap"])}</div></div>'
                  f'<figcaption class="mono" style="font-size:12px;color:#6a6a6a">{e(i["cap"])}</figcaption></figure>')
    return f'<div class="g" style="display:grid;grid-template-columns:repeat({cols},minmax(0,1fr));gap:24px 18px">{cells}</div>'


# ---- Yahoo Finance: system map + principles ------------------------------------------------
CSS += "\n@media (max-width:860px){.cx{display:none!important}.sm3{grid-template-columns:minmax(0,1fr)!important}.smap{gap:20px!important}}"

def _cx(up=False):
    """Connector row: one centre stem plus a bus to the three columns (or the reverse)."""
    stem = f'<span style="position:absolute;left:50%;{"bottom" if up else "top"}:0;height:50%;border-left:2px solid {INK}"></span>'
    bus = f'<span style="position:absolute;left:16.66%;right:16.66%;top:50%;border-top:2px solid {INK}"></span>'
    drops = ''.join(f'<span style="position:absolute;left:{x}%;{"top" if up else "bottom"}:0;height:50%;border-left:2px solid {INK}"></span>' for x in (16.66, 50, 83.33))
    return f'<div class="cx" aria-hidden="true" style="position:relative;height:56px">{stem}{bus}{drops}</div>'

def yf_sysmap():
    core_cols = [('Rules', 'Type, colour and one row grammar. The number leads.'),
                 ('Parts', 'Navy panels, bracketed labels, source lines and one chart engine.'),
                 ('Motion', 'Eight beats, built in the order it’s read.')]
    core = (f'<div class="reveal" style="background:{INK};color:{PAPER};padding:28px 28px 30px;display:flex;flex-direction:column;gap:22px">'
            f'<div style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap"><span class="mono" style="font-size:13px;letter-spacing:.06em;color:#a3a3a0">00 · CORE</span><span class="mono" style="font-size:13px;color:{RED}">● ONE SOURCE OF TRUTH</span></div>'
            f'<span class="serif" style="font-size:clamp(34px,4vw,60px);line-height:.9">Central design &amp; motion system</span>'
            f'<div class="g sm3" style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 24px">'
            + ''.join(f'<div style="border-top:1px solid #3a3a3a;padding-top:12px;display:flex;flex-direction:column;gap:6px"><span class="mono" style="font-size:12px;letter-spacing:.06em;color:#a3a3a0">{e(h.upper())}</span><span style="font-size:16px;line-height:1.45">{e(b)}</span></div>' for h, b in core_cols)
            + '</div></div>')
    branches = [('01', 'Broadcast', 'Live graphics', [('On-air data-viz system', 'Overhauled'), ('Market screens', '8 rebuilt'), ('Interstitials + slates', '11 new'), ('Show packages', 'Who eats when'), ('Screen-share frames', 'In the Loop')]),
                ('02', 'Editorial', 'Data visualization', [('Chart + data-viz system', 'Rebuilt'), ('Monocolor chart engine', '21 kinds'), ('Live chart builds', '8 beats'), ('Redraws to the headline', '')]),
                ('03', 'Social', 'Content systems', [('Social platform + system', 'Redesigned'), ('The on-air type and colour', ''), ('The chart builds’ motion', ''), ('The number leads at any size', '')])]
    cells = ''
    for n, name, sub, rows in branches:
        lis = ''.join(f'<li style="display:flex;justify-content:space-between;gap:12px;padding:11px 0;border-top:1px solid #d9d9d6"><span>{e(a)}</span><span style="color:#8f8f8c;white-space:nowrap">{e(b)}</span></li>' for a, b in rows)
        cells += (f'<div class="reveal" style="border:2px solid {INK};background:#ffffff;padding:22px 22px 10px;display:flex;flex-direction:column;gap:14px">'
                  f'<span class="mono" style="font-size:13px;letter-spacing:.06em;color:#8f8f8c">{n} · SURFACE</span>'
                  f'<div><span class="serif" style="display:block;font-size:clamp(30px,3vw,44px);line-height:.9">{e(name)}</span><span class="mono" style="font-size:14px;color:#3a3a3a">{e(sub)}</span></div>'
                  f'<ul class="mono" style="list-style:none;margin:0;padding:0;font-size:14px;line-height:1.35">{lis}</ul></div>')
    surf = f'<div class="g" style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px">{cells}</div>'
    outs = [('8', 'Core market screens rebuilt'), ('11', 'New templates and slates'), ('21', 'Chart kinds from one engine'), ('10', 'Chapters in the Who eats when package')]
    out = (f'<div class="reveal" style="border-top:6px solid {RED};background:#ffffff;outline:2px solid {INK};outline-offset:-2px;padding:24px 28px 28px;display:flex;flex-direction:column;gap:18px">'
           f'<div style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap"><span class="mono" style="font-size:13px;letter-spacing:.06em;color:#8f8f8c">04 · OUTPUT</span><span class="mono" style="font-size:13px;color:#8f8f8c">Results so far</span></div>'
           f'<div class="g" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 24px">'
           + ''.join(f'<div style="display:flex;flex-direction:column;gap:8px;border-top:2px solid {INK};padding-top:14px"><span class="serif" style="font-size:clamp(48px,5vw,84px);line-height:.85">{e(a)}</span><span style="font-size:15px;line-height:1.4;color:#3a3a3a">{e(b)}</span></div>' for a, b in outs)
           + '</div></div>')
    return f'<div class="smap" style="display:flex;flex-direction:column;gap:0">{core}{_cx()}{surf}{_cx(up=True)}{out}</div>'

def yf_principles():
    rules = [('The number leads', 'Price first, logo second; the hero number is the largest thing on screen.'),
             ('Every move has a reference', 'A dashed previous close sits behind every move; change sits in a pill.'),
             ('One grammar, read in one pass', 'Rows never wrap. Labels are bracketed: [ SECTION ] // DETAIL.'),
             ('One colour, five fills, a key', 'Colour carries meaning or nothing. Measure, don’t decorate.'),
             ('Build in the order it’s read', 'Eight beats; the last frame is the export still.'),
             ('Show the source', 'A source line on every data module; estimates are flagged as estimates.')]
    rows = ''.join(f'<div class="reveal" style="display:grid;grid-template-columns:72px minmax(0,1fr);gap:16px;padding:20px 0;border-top:2px solid {INK}"><span class="mono" style="font-size:14px;color:{RED}">{i:02d}</span><div style="display:flex;flex-direction:column;gap:6px"><span class="serif" style="font-size:clamp(24px,2.4vw,34px);line-height:1">{e(h)}</span><span style="font-size:17px;line-height:1.5;color:#3a3a3a">{e(b)}</span></div></div>' for i, (h, b) in enumerate(rules, 1))
    return f'<div class="g" style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 40px">{rows}</div>'


P['yf'] = dict(
    title='Yahoo', dim='Finance', cat='Design & motion systems', kicker='Case study · Design & motion systems · On-air · Editorial · Social · 2026',
    lede='Leading the modernization of Yahoo Finance’s visual systems: the redesign and implementation of scalable visual infrastructure across live broadcast, financial data visualization, editorial storytelling and social content.',
    hero=dict(field=B('yf-logo-field'), fieldm=B('yf-logo-field-m'), alt='Halftone render of the Yahoo Finance logo'),
    spec=[('Client', 'Yahoo Finance'), ('Title', 'Senior Designer'), ('Role', 'Design lead · system architect · builder'), ('Scope', 'Broadcast data-viz · slates · editorial charts · social'), ('Surfaces', 'Live shows · articles · social · streaming'), ('Year', '2026')],
    blocks=lambda: [
        section(sec_head('My role', 'Lead, architect,', 'builder', 'My title is Senior Designer. In practice I led the charge on these design initiatives: I set the direction, designed the system and built it hands-on.'),
                text2([('Design lead', ['Led the modernization across broadcast, editorial and social, from the first audit to what airs and publishes.'], ['On-air data-viz system, overhauled', 'Interstitials and slates, rebuilt', 'Social platform and system, redesigned', 'Editorial chart system, rebuilt']),
                       ('System architect', ['Designed the rules, parts and motion that every surface is built from, so the next story starts from parts, not a blank frame.'], ['Six rules for every surface', 'One set of parts', 'One build order']),
                       ('Hands-on builder', ['Built the system myself: templates, slates, show packages and the chart engine.'], ['8 market screens rebuilt', '11 templates and slates', '21 chart kinds from one engine'])]), pad='96px 0 0'),
        section(sec_head('00 · The system', 'One system,', 'every surface', 'A financial newsroom publishes all day: live shows, articles, social and streaming. I led the rebuild of its visual layer as one design and motion system, so every surface draws on the same rules and the same parts.'),
                yf_sysmap()),
        section(sec_head('01 · Where it started', 'Every surface,', 'its own rules', 'On air and in articles, the graphics followed different rules, and neither let the number lead.'),
                text2([('On air', ['The market graphics treated every element as equally important, so nothing led.'], ['Logos as loud as prices', 'Rows that ran onto two lines', 'A move with nothing to measure against']),
                       ('In articles', ['Published charts drifted from the brand, chart by chart.'], ['A multi-colour palette', 'Off-palette reds and greens', 'A warm ground under every chart'])])),
        section(sec_head('02 · Principles', 'Six rules,', 'every surface', 'The rules come first; templates, slates, packages and charts are built from them.'),
                yf_principles()),
        section(sec_head('03 · Broadcast', 'Market graphics,', 'refreshed', 'The refresh puts price first: logo plates step back, a dashed previous close anchors every move, and change sits in a pill.'),
                versus(dict(img=B('yf-then-card'), cap='Price card, as it airs today'), dict(img=B('yf-now-card'), cap='Price card, refreshed: price first, intraday line against the previous close'), 'THEN', 'NOW'),
                versus(dict(img=B('yf-then-table'), cap='Quote table, four rows, as it airs today'), dict(img=B('yf-now-table'), cap='Quote table, refreshed: one row grammar, read in one pass'), 'THEN', 'NOW')),
        section(sec_head('New screens + slates', 'Every screen,', 'one system', 'Eleven new full-screen templates, from jobs reports to analyst ratings where the implied upside is the hero number, and commercial slates for the breaks (30 seconds to five minutes, with a countdown), rebuilt to follow the producers’ sheet.'),
                grid([dict(img=B('yf-v-slates'), cap='Commercial slates for the breaks · earnings, economic data and the look ahead building in, with the break countdown', span=2),
                      dict(img=B('yf-econ'), cap='Commercial slate · economic data this week'), dict(img=B('yf-earnings'), cap='Commercial slate · earnings this week'),
                      dict(img=B('yf-rating'), cap='Rating + price target · implied upside as the hero number'), dict(img=B('yf-jobs'), cap='Jobs report · at a glance')], 2, '16/9')),
        section(sec_head('Show package', 'Who eats when', 'GTA drops', 'A ten-chapter feature for the release of Grand Theft Auto VI, built from the same parts as the live shows: bracketed labels, navy panels over footage, cyan for the number and a source line on every data module. Each module builds in reading order, so the whole segment reads as one system.'),
                grid([dict(img=B('yf-v-wew-stock'), cap='Data module · Take-Two’s daily close draws in, the delay annotation lands, then the one-day move', span=2),
                      dict(img=B('yf-v-wew-date'), cap='Date callout · the month builds cell by cell and the release day lights up'),
                      dict(img=B('yf-v-wew-whoswho'), cap='Who’s who · maker and owner cards, joined by an owned-by connector'),
                      dict(img=B('yf-v-wew-chapter'), cap='Chapter card · a block wipe reveals the chapter; the 01–10 track marks progress'),
                      dict(img=B('yf-v-wew-guidance'), cap='Guidance range · the number lands, then the fiscal year runs out to launch month'),
                      dict(img=B('yf-v-wew-quote'), cap='Pull quote · the key phrase is highlighted'),
                      dict(img=B('yf-v-wew-stat'), cap='Estimate card · the figure, flagged as a third-party estimate')], 2, '16/9')),
        section(sec_head('04 · Editorial', 'Monocolor:', 'one colour, every story', 'The redraw works like a technical manual: one colour, five fills with a key, callouts on leaders. Measure, don’t decorate.'),
                versus(dict(img=B('yf-mono-before'), cap='As published', ratio='450/562'), dict(img=B('yf-mono-after'), cap='Redrawn in the Monocolor system', ratio='842/562'), 'BEFORE', 'AFTER', cols='minmax(0,450fr) 40px minmax(0,842fr)')),
        section(sec_head('Live builds', 'Built in the order', 'it’s read', 'Every chart builds in eight beats at 30 fps (blank, frame, credit, stage, context, story, point, read): bars grow from their baseline, lines draw in time order, labels fade in place, and the last frame is the export still.'),
                grid([dict(img=B('yf-v-netflix'), cap='Streaming · a year of Netflix closes, drawn in time order', ratio='1440/1800'),
                      dict(img=B('yf-v-micron'), cap='Stocks · Micron against the Nasdaq, gap hatched', ratio='3/2', span=2)], 3, '3/2')),
        section(sec_head('Redraws', 'Redraw what the', 'headline says', 'Same values, a form that matches the headline: grouped columns become one dumbbell per period, so the hatched gap is what closes; declines are hatched below a labelled zero line; money flows carry every label on its arrow.'),
                grid([dict(img=B('yf-v-sixmonths'), cap='The “worst six months” caught up with the best six', ratio='3/2'), dict(img=B('yf-v-heydude'), cap='HeyDude returns to growth after six declines', ratio='3/2'),
                      dict(img=B('yf-v-chips'), cap='Chipmakers fund their AI customers', ratio='16/9'), dict(img=B('yf-v-aws'), cap='AWS revenue, reported and estimated', ratio='16/9'),
                      dict(img=B('yf-v-ipos'), cap='The most valuable IPOs, as dimensioned bars', ratio='3/2', span=2)], 2, '3/2')),
        section(sec_head('05 · How it’s built', 'Templates, an engine,', 'one build order', 'Built to be filled live and on deadline without breaking the rules.'),
                text2([('Templates', ['On-air templates and slates are built to follow the producers’ sheet, so a screen can be filled live without breaking.'], ['One row grammar per table', 'Slates from 30 seconds to five minutes, with a countdown', 'Bracketed labels and a source line on every module']),
                       ('Chart engine', ['Monocolor is one engine that draws 21 diagram kinds with the same fills, key and callouts.'], ['One colour, five fills, a key', 'Redraws keep the values and change the form', 'Callouts on leaders']),
                       ('Motion', ['Every chart builds in eight named beats at 30 fps, in the order it’s read.'], ['Blank, frame, credit, stage', 'Context, story, point, read', 'The last frame is the export still'])])),
        section(statement('Measure, don’t decorate. The number leads; the logo steps back.')),
        section(band('See it', 'on air', [('Yahoo Finance', 'https://finance.yahoo.com/videos/')])),
    ])

# ---- Public.com: both parts of the engagement --------------------------------------------
P['public'].update(
    cat='Motion & brand', kicker='Case study · Motion & brand · Campaigns to AI launches',
    lede='Building motion into the Public.com brand, then launching its AI products: ad templates and a growth channel first, then an editorial system for keynotes, explainers and the Agentic Brokerage film.',
    spec=[('Client', 'Public.com'), ('Role', 'Senior Brand & Motion Designer'), ('Scope', 'Motion system · ad templates · keynotes · AI launches'), ('Format', 'Ads · keynotes · launch films'), ('Title', 'The Agentic Brokerage')])
_pub_blocks = P['public']['blocks']


def _pub():
    b = _pub_blocks()
    extra = [
        section(sec_head('Part 1 · Motion into the brand', 'An online', 'presence', 'A strong identity with no repeatable motion system. Motion templates for every ad came first, then variable creative: UGC, narrative explainers, partner collaborations and a TikTok presence for the growth platform. Several ads reached multi-million impressions.'),
                vphones([dict(img=B('pub-v-rebates'), cap='Active trading · rebates vs fees'), dict(img=B('pub-v-options'), cap='Options · what you could save'),
                         dict(img=B('pub-v-rebate'), cap='Rebate payment · product moment')], 3)),
        section(sec_head('Part 2 · Launching AI products', 'Agentic swarms,', 'made legible', 'Translating complex AI investing concepts into a clear, credible story: agent, analysis, assets, action, in one sequence, extending the first launch’s design language.'),
                grid([dict(img=B('pub-v-swarms'), cap='The swarms sequence · agent → analysis → assets → action', ratio='16/9')], 1, '16/9')),
        section(sec_head('Scaling', 'A reusable', 'editorial system', 'Keynote v1 to v2: frosted-glass systems, smoother animation and deeper product demos, then bento explainers, custom plugins and AI video from the same framework.'),
                grid([dict(img=B('pub-v-keynote2'), cap='Keynote v2 · product demo'), dict(img=B('pub-v-explainer'), cap='Explainer · talent and UI'),
                      dict(img=B('pub-v-nasdaq'), cap='Explainer · the Nasdaq-100', span=2)], 2, '16/9')),
    ]
    return b[:-2] + extra + b[-2:]


P['public']['blocks'] = _pub


# ---- Fubo: Man Cave Movies programming block ---------------------------------------------
P['fubo']['lede'] = 'Art direction and animation for the launch of Fubo Sports Network, a brand-new streaming channel with hours of original programming every week, and identities for programming blocks like Man Cave Movies.'
_fubo_blocks = P['fubo']['blocks']


def _mcm_grid():
    ph = vphones([dict(img=B('fubo-v-mcm-transition916'), cap='Transition · 9×16 cut')], 1)
    ph = ph.replace('<div class="g" style="display:grid;grid-template-columns:repeat(1,minmax(0,1fr));gap:24px 18px">', '', 1)[:-6]
    cells = (media(B('fubo-v-mcm-transition'), 'Man Cave Movies transition', '16/9', 'Transition · the cave light resolves on the mark', span=3) + ph
             + media(B('fubo-mcm-keyart'), 'Man Cave Movies EPG key art', '16/9', 'EPG key art · 16×9 lockup with the Fubo mark', span=2)
             + media(B('fubo-mcm-explore'), 'Man Cave Movies logo exploration', '16/9', 'Logo exploration · stacked rings, an earlier direction', span=2))
    return f'<div class="g" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px 20px;align-items:start">{cells}</div>'


def _fubo():
    b = _fubo_blocks()
    mcm = section(sec_head('Programming block', 'Man Cave', 'Movies', 'An identity for Fubo’s action-movie block: a heavy stacked wordmark and an arch mark that reads as a cave mouth, a doorway and a lens. Logo exploration first, then a cave-light transition that resolves on the mark, cut for 16×9 and 9×16, and EPG key art for every guide size.'),
                  _mcm_grid())
    return b[:1] + [mcm] + b[1:]


P['fubo']['blocks'] = _fubo
