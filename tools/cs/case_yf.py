import re as _re_m
_re_yt = _re_m.compile(r'youtube\.com/watch\?v=([\w-]{6,})')
# ---- Yahoo Finance case + Public.com additions (exec'd from gen_cases.py before ext_helpers) ----
VIDS = {B(k) for k in IDS if k.startswith(('yf-v-', 'pub-v-', 'fubo-v-', 'max-v-', 'cbs-v-'))}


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
# ---- Yahoo Finance case, edited down (Dec 2026): six chapters + an expandable deep dive -------------------
# exec'd at the end of case_yf.py; replaces P['yf'] and the sysmap. Engine facts are Mikey's documented Monocolor rules.

CSS += ("\n@media (max-width:860px){.vs{grid-template-columns:minmax(0,1fr)!important;gap:28px!important}.vs .vsa{display:none!important}"
        ".eng{grid-template-columns:minmax(0,1fr)!important}.btl .bl,.btl .bf{display:none!important}.lvr{grid-template-columns:minmax(0,1fr) auto!important;gap:8px 16px!important}.lvr .lvd{grid-column:1/-1;grid-row:2}.eng .ear{transform:rotate(90deg)}.yfst{grid-template-columns:repeat(2,minmax(0,1fr))!important}}"
        "\n.dd>summary{list-style:none;cursor:pointer}.dd>summary::-webkit-details-marker{display:none}.dd .pl{transition:transform .35s cubic-bezier(.2,.7,.1,1)}.dd[open] .pl{transform:rotate(45deg)}"
        "\n.dd>summary:hover{background:#121212;color:#f3f3f1}.dd>summary:hover .ds{color:#a3a3a0}")


def versus(a, b, la, lb, ratio='16/9', cols='minmax(0,1fr) 40px minmax(0,1fr)'):
    """Before/after pair; the tag sits above each frame so it never covers the graphic."""
    def side(x, lab):
        tb = RED if lab == lb else INK
        return (f'<figure class="reveal" style="margin:0;display:flex;flex-direction:column;gap:10px;min-width:0">'
                f'<span class="mono" style="align-self:flex-start;padding:5px 10px;background:{tb};color:#f3f3f1;font-size:12px;letter-spacing:.08em">{e(lab)}</span>'
                f'<div class="media" style="aspect-ratio:{x.get("ratio", ratio)};background:#111">{_tag(x["img"], x["cap"], x.get("fit", "cover"))}</div>'
                f'<figcaption class="mono" style="font-size:12px;color:#6a6a6a">{e(x["cap"])}</figcaption></figure>')
    arrow = f'<div class="vsa" aria-hidden="true" style="display:flex;align-items:center;justify-content:center;font-size:28px;color:{RED};padding-top:calc(18% + 32px)">→</div>'
    return f'<div class="g vs" style="display:grid;grid-template-columns:{cols};gap:20px;align-items:start">{side(a, la)}{arrow}{side(b, lb)}</div>'


def yf_rule(t):
    return f'<div class="reveal" style="display:flex;align-items:center;gap:16px;padding-top:24px"><span class="mono" style="font-size:13px;letter-spacing:.06em;line-height:1.5">{e(t)}</span><span style="flex:1;min-width:40px;height:2px;background:{INK}"></span></div>'


def yf_scope():
    items = [('8', 'Core market screens rebuilt'), ('11', 'New templates and slates'), ('21', 'Chart kinds from one engine'), ('10', 'Chapters in the Who eats when package')]
    cells = ''.join(f'<div class="reveal" style="display:flex;flex-direction:column;gap:10px;border-top:2px solid {INK};padding-top:14px"><span class="serif" style="font-size:clamp(56px,6vw,96px);line-height:.85">{e(a)}</span><span style="font-size:15px;line-height:1.4;color:#3a3a3a">{e(b)}</span></div>' for a, b in items)
    return (f'<div style="display:flex;flex-direction:column;gap:14px"><span class="mono" style="font-size:12px;letter-spacing:.06em;color:#6a6a6a">SCOPE · WHAT WAS BUILT</span>'
            f'<div class="g yfst" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 24px">{cells}</div></div>')


def yf_sysmap():
    core_cols = [('Rules', 'Type, colour and one row grammar. The number leads.'),
                 ('Parts', 'Logo plates, pills, panels, bracketed labels, source lines and one chart engine.'),
                 ('Motion', 'Eight beats, built in the order it’s read.')]
    core = (f'<div class="reveal" style="background:{INK};color:{PAPER};padding:28px 28px 30px;display:flex;flex-direction:column;gap:22px">'
            f'<div style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap"><span class="mono" style="font-size:13px;letter-spacing:.06em;color:#a3a3a0">00 · CORE</span><span class="mono" style="font-size:13px;color:{RED}">● ONE SOURCE OF TRUTH</span></div>'
            f'<span class="serif" style="font-size:clamp(34px,4vw,60px);line-height:.9">Central design &amp; motion system</span>'
            f'<div class="g sm3" style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 24px">'
            + ''.join(f'<div style="border-top:1px solid #3a3a3a;padding-top:12px;display:flex;flex-direction:column;gap:6px"><span class="mono" style="font-size:12px;letter-spacing:.06em;color:#a3a3a0">{e(h.upper())}</span><span style="font-size:16px;line-height:1.45">{e(b)}</span></div>' for h, b in core_cols)
            + '</div></div>')
    branches = [('01', 'Broadcast', 'Live graphics', [('On-air data-viz system', 'Market Frames'), ('Core market screens', '8 rebuilt'), ('Templates + slates', '11 new'), ('Show packages', 'Who eats when')]),
                ('02', 'Editorial', 'Data visualization', [('Chart + data-viz system', 'Monocolor'), ('Diagram kinds', '21, one engine'), ('Live chart builds', '8 beats'), ('Redraws to the headline', '')]),
                ('03', 'Social', 'Content system', [('Monocolor in 4:5', 'Phones + social'), ('The on-air type and colour', ''), ('The chart builds’ motion', '')])]
    cells = ''
    for n, name, sub, rows in branches:
        lis = ''.join(f'<li style="display:flex;justify-content:space-between;gap:12px;padding:11px 0;border-top:1px solid #d9d9d6"><span>{e(a)}</span><span style="color:#8f8f8c;white-space:nowrap">{e(b)}</span></li>' for a, b in rows)
        cells += (f'<div class="reveal" style="border:2px solid {INK};background:#ffffff;padding:22px 22px 10px;display:flex;flex-direction:column;gap:14px">'
                  f'<span class="mono" style="font-size:13px;letter-spacing:.06em;color:#8f8f8c">{n} · SURFACE</span>'
                  f'<div><span class="serif" style="display:block;font-size:clamp(30px,3vw,44px);line-height:.9">{e(name)}</span><span class="mono" style="font-size:14px;color:#3a3a3a">{e(sub)}</span></div>'
                  f'<ul class="mono" style="list-style:none;margin:0;padding:0;font-size:14px;line-height:1.35">{lis}</ul></div>')
    surf = f'<div class="g" style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px">{cells}</div>'
    return f'<div class="smap" style="display:flex;flex-direction:column;gap:0">{core}{_cx()}{surf}</div>'


def _fill_svg(kind):
    """The five Monocolor fills, in their fixed order."""
    g = '#037b66'
    pat = {'gradient': f'<linearGradient id="fg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{g}" stop-opacity=".9"/><stop offset="1" stop-color="{g}" stop-opacity=".15"/></linearGradient>',
           'diagonal': f'<pattern id="fd" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="{g}" stroke-width="1.6"/></pattern>',
           'dots': f'<pattern id="fo" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.3" fill="{g}"/></pattern>',
           'crosshatch': f'<pattern id="fx" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V6M0 0H6" stroke="{g}" stroke-width="1.2"/></pattern>',
           'vertical': f'<pattern id="fv" width="5" height="5" patternUnits="userSpaceOnUse"><line x1="2.5" y1="0" x2="2.5" y2="5" stroke="{g}" stroke-width="1.4"/></pattern>'}[kind]
    pid = {'gradient': 'fg', 'diagonal': 'fd', 'dots': 'fo', 'crosshatch': 'fx', 'vertical': 'fv'}[kind]
    return (f'<span style="display:inline-flex;flex-direction:column;gap:4px;align-items:flex-start"><svg viewBox="0 0 40 26" width="40" height="26" aria-hidden="true" style="display:block">'
            f'<defs>{pat.replace(f'id="{pid}"', f'id="{pid}x"')}</defs><rect x="1" y="1" width="38" height="24" fill="#e6f2ef"/><rect x="1" y="1" width="38" height="24" fill="url(#{pid}x)" stroke="{g}" stroke-width="1.2"/></svg>'
            f'<span class="mono" style="font-size:10px;color:#6a6a6a">{kind}</span></span>')


def yf_engine():
    """How a Monocolor chart is made, from Mikey's Monocolor system documentation."""
    chip = lambda c, l: f'<span style="display:inline-flex;align-items:center;gap:6px;font-size:13px"><span style="width:14px;height:14px;background:{c}"></span><span class="mono">{l}</span></span>'
    stages = [('IN', 'One story', ['Copy and data, entered once', 'The headline states the point', 'The source line says how sure it is; estimates marked ~'], ''),
              ('01', 'Pick the form', ['One of 21 diagram kinds', 'Eight everyday templates, each with its own fill grammar', 'A redraw keeps the values and changes the form'], ''),
              ('02', 'Encode', ['One cool colour draws every mark; text stays in ink', 'One warm accent for the subject the headline names', 'Story solid, context dashed, the gap hatched and named'],
               f'<div style="display:flex;flex-wrap:wrap;gap:8px 12px;padding-top:4px">{chip("#037b66", "green")}{chip("#1967d2", "neo blue")}{chip("#e55400", "accent")}</div>'
               f'<div style="display:flex;flex-wrap:wrap;gap:8px">{"".join(_fill_svg(k) for k in ("gradient", "diagonal", "dots", "crosshatch", "vertical"))}</div>'),
              ('03', 'Lay out', ['3:2 for articles, laid out at 960–1200 px', '4:5 for phones and social, at 720–1080 px', 'The 4:5 board lays the same copy and data out again', 'Dark mode is a theme switch, never a redraw'], ''),
              ('04', 'Build', ['Eight beats, 150 frames at 30 fps', 'Seven verbs, each with fixed frames and easing'], ''),
              ('OUT', 'Two outputs', ['The animated build', 'Its last frame: the finished still'], '')]
    cells = []
    for n, h, pts, extra in stages:
        dark = n in ('IN', 'OUT')
        bg, fg, sub, rule = (INK, PAPER, '#b4b4b0', '#3a3a3a') if dark else ('#ffffff', INK, '#3a3a3a', '#d9d9d6')
        lis = ''.join(f'<li style="padding:8px 0;border-top:1px solid {rule};font-size:14px;line-height:1.35;color:{sub}">{e(p)}</li>' for p in pts)
        cells.append(f'<div class="reveal" style="border:2px solid {INK};background:{bg};color:{fg};padding:16px 16px 10px;display:flex;flex-direction:column;gap:10px;min-width:0">'
                     f'<span class="mono" style="font-size:12px;letter-spacing:.06em;color:{RED}">{e(n)}</span>'
                     f'<span class="serif" style="font-size:clamp(22px,2vw,28px);line-height:.95">{e(h)}</span>'
                     f'<ul style="list-style:none;margin:0;padding:0">{lis}</ul>{extra}</div>')
    arrow = f'<div class="ear" aria-hidden="true" style="display:flex;align-items:center;justify-content:center;color:{RED};font-size:22px">→</div>'
    cols = ' 24px '.join(['minmax(0,1fr)'] * len(stages))
    beats = [('Blank', 6, 'The ground only'), ('Frame', 24, 'Top rule, kicker, headline, dek, footer rule'), ('Credit', 12, 'Source line, then the logo: the frame is closed'),
             ('Stage', 15, 'Grid, zero line, axes and their labels'), ('Context', 18, 'The key, then grey and dashed series, benchmarks'), ('Story', 36, 'Bars grow, lines draw, areas and fills uncover'),
             ('Point', 21, 'Points, highlights, leaders, callout cards'), ('Read', 18, 'Values, end names, annotations')]
    t, bars, notes = 0, '', ''
    for b, f, d in beats:
        t += f
        hot = b == 'Story'
        bars += (f'<div style="flex:{f} 1 0;min-width:0;display:flex;flex-direction:column;gap:6px">'
                 f'<span class="mono bl" style="font-size:11px;letter-spacing:.04em;white-space:nowrap;overflow:hidden;text-overflow:clip">{b.upper()}</span>'
                 f'<span class="mono" style="display:block;padding:8px 6px;font-size:12px;background:{"#037b66" if hot else "#e6f2ef"};color:{"#ffffff" if hot else "#037b66"};outline:1px solid #037b66;outline-offset:-1px">{f}f</span>'
                 f'<span class="mono bf" style="font-size:10px;color:#8f8f8c">f{t}</span></div>')
        notes += (f'<div class="reveal" style="display:flex;flex-direction:column;gap:4px;padding:10px 0;border-top:2px solid {"#037b66" if hot else INK};min-width:0">'
                  f'<span class="mono" style="font-size:12px">{b.upper()} · f{t}</span><span style="font-size:14px;line-height:1.4;color:#3a3a3a">{e(d)}</span></div>')
    timeline = (f'<div class="reveal" style="display:flex;flex-direction:column;gap:12px"><span class="mono" style="font-size:12px;letter-spacing:.06em;color:#6a6a6a">THE BUILD · EIGHT BEATS, BLANK TO STILL · FRAME COUNTS AT 30 FPS</span>'
                f'<div class="btl" style="display:flex;gap:3px;align-items:flex-end">{bars}</div>'
                f'<div class="mono" style="display:flex;justify-content:space-between;font-size:11px;color:#8f8f8c;border-top:1px solid {INK};padding-top:6px"><span>0 s</span><span>1 s</span><span>2 s</span><span>3 s</span><span>4 s</span><span>5 s · f150</span></div></div>')
    return (f'<div style="display:flex;flex-direction:column;gap:40px">'
            f'<div class="eng" style="display:grid;grid-template-columns:{cols};gap:8px;align-items:stretch">{arrow.join(cells)}</div>'
            f'{timeline}'
            f'<div class="g" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 20px">{notes}</div>'
            f'<p class="reveal" style="margin:0;max-width:900px;font-size:17px;line-height:1.6;color:#3a3a3a">A beat with nothing in it takes no time. Each mark starts at its place inside the beat and lands by the beat’s end, and nothing plays in reverse: back jumps to the end of the last beat.</p></div>')


def yf_verbs():
    rows = [('draw-x', 'A rule scales out from its left end', 'Top, ghost and footer rules', 12, 'out'), ('rise', 'Fades in, 10 px up', 'Headline, callout cards', 10, 'out'),
            ('fade', 'Fades in, 4 px up (marks: no move)', 'Kicker, dek, labels, grid, source line, logo', 8, 'ease'), ('grow', 'Scales from the baseline it is measured from', 'Bars, columns, slabs, tints', 18, 'out, no overshoot'),
            ('draw', 'Strokes on from start to end', 'Lines, arrows, outlines', 30, 'even'), ('wipe', 'Uncovers left to right', 'Areas, hatching, dashed lines', 24, 'even'),
            ('pop', 'Scales up from its centre, settles by ≤6%', 'Points, dots, badges', 9, 'out')]
    th = lambda t: f'<th style="text-align:left;font-weight:400;padding:0 10px 10px;color:#8f8f8c;font-size:12px;letter-spacing:.06em">{t}</th>'
    body = ''.join(f'<tr class="row"><td style="padding:12px 10px;border-top:1px solid #d9d9d6;color:#037b66">{e(v)}</td><td style="padding:12px 10px;border-top:1px solid #d9d9d6">{e(m)}</td>'
                   f'<td style="padding:12px 10px;border-top:1px solid #d9d9d6;color:#3a3a3a">{e(u)}</td><td style="padding:12px 10px;border-top:1px solid #d9d9d6;text-align:right">{f}</td>'
                   f'<td style="padding:12px 10px;border-top:1px solid #d9d9d6;color:#3a3a3a">{e(z)}</td></tr>' for v, m, u, f, z in rows)
    return (f'<div style="overflow-x:auto"><table class="mono reveal" style="width:100%;min-width:640px;border-collapse:collapse;font-size:14px;line-height:1.3">'
            f'<thead><tr>{th("VERB")}{th("MOVE")}{th("USED FOR")}<th style="text-align:right;font-weight:400;padding:0 10px 10px;color:#8f8f8c;font-size:12px;letter-spacing:.06em">FRAMES</th>{th("EASING")}</tr></thead><tbody>{body}</tbody></table></div>')


def yf_live():
    rows = [('On-air market graphics', 'Market Frames: price card, tables and multi-stock charts', 'On air'),
            ('Commercial slates', 'Breaks from 30 seconds to five minutes, with a countdown', 'On air'),
            ('Monocolor charts', 'The editorial chart system, in published articles', 'Published'),
            ('Who eats when', 'The ten-chapter GTA VI show package', 'Aired')]
    body = ''.join(f'<li class="row reveal lvr" style="display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1.6fr) auto;gap:20px;align-items:center;padding:18px 10px;border-top:1px solid #d9d9d6">'
                   f'<span class="serif" style="font-size:clamp(22px,2.2vw,30px);line-height:1">{e(a)}</span><span class="lvd" style="font-size:16px;line-height:1.45;color:#3a3a3a">{e(b)}</span>'
                   f'<span class="mono" style="display:flex;align-items:center;gap:8px;font-size:13px;letter-spacing:.06em"><span class="rec" style="width:8px;height:8px;border-radius:50%;background:{RED}"></span>{e(c.upper())}</span></li>'
                   for a, b, c in rows)
    return f'<ul style="list-style:none;margin:0;padding:0;border-bottom:1px solid #d9d9d6">{body}</ul>'


def yf_deepdive(*parts):
    inner = ''.join(parts)
    return (f'<details class="dd reveal" style="border:2px solid {INK}">'
            f'<summary style="display:flex;justify-content:space-between;align-items:center;gap:20px;padding:24px 28px;transition:background .3s,color .3s">'
            f'<span style="display:flex;flex-direction:column;gap:8px"><span class="mono" style="font-size:13px;letter-spacing:.06em;color:{RED}">MORE WORK</span>'
            f'<span class="serif" style="font-size:clamp(32px,3.6vw,52px);line-height:.92">More examples</span>'
            f'<span class="ds" style="font-size:16px;line-height:1.45;color:#3a3a3a">More Monocolor redraws and on-air screens.</span></span>'
            f'<span class="pl" aria-hidden="true" style="font-size:44px;line-height:1;color:{RED}">+</span></summary>'
            f'<div style="padding:8px 28px 36px;display:flex;flex-direction:column;gap:40px">{inner}</div></details>')


P['yf'] = dict(
    title='Yahoo', dim='Finance', cat='Design & motion systems', kicker='Case study · Design & motion systems · On-air · Editorial · 2026',
    lede='Leading the modernization of Yahoo Finance’s visual systems: the on-air graphics for its live shows and Monocolor, the editorial chart engine, built on one set of rules.',
    hero=P['yf']['hero'],
    spec=[('Client', 'Yahoo Finance'), ('Title', 'Senior Designer'), ('Role', 'Design lead · system architect · builder'), ('Scope', 'On-air graphics · slates · editorial charts'), ('Status', 'Live on air and in articles'), ('Year', '2026')],
    blocks=lambda: [
        section(sec_head('01 · The transformation', 'Lead, architect,', 'builder', 'My title is Senior Designer. In practice I led the modernization of the visual layer: I set the direction, designed the system and built it hands-on.'),
                yf_scope(), pad='96px 0 0'),
        section(sec_head('02 · The problem', 'Every surface,', 'its own rules', 'On air and in articles, the graphics followed different rules, and neither let the number lead.'),
                text2([('On air', ['The market graphics treated every element as equally important, so nothing led.'], ['Logos as loud as prices', 'Rows that ran onto two lines', 'A move with nothing to measure against']),
                       ('In articles', ['Published charts drifted from the brand, chart by chart.'], ['A multi-colour palette', 'Off-palette reds and greens', 'A warm ground under every chart'])]),
                versus(dict(img=B('yf-then-card'), cap='Price card, before'), dict(img=B('yf-now-card'), cap='Price card, on air now: price first, the intraday line against the previous close'), 'BEFORE', 'NOW'),
                versus(dict(img=B('yf-then-table'), cap='Quote table, before'), dict(img=B('yf-now-table'), cap='Quote table, on air now: one row grammar, read in one pass'), 'BEFORE', 'NOW')),
        section(sec_head('03 · The system', 'One system,', 'every surface', 'I designed one set of rules, parts and motion that every surface draws on, so the next story starts from parts, not a blank frame.'),
                yf_sysmap(),
                yf_rule('SIX RULES, EVERY SURFACE'),
                yf_principles()),
        section(sec_head('04 · The work', 'On air:', 'screens + slates', 'The core market screens rebuilt price-first, eleven new templates, and commercial slates for the breaks rebuilt to follow the producers’ sheet.'),
                grid([dict(img=B('yf-v-slates'), cap='Commercial slates for the breaks · earnings, economic data and the look ahead building in, with the break countdown', span=2),
                      dict(img=B('yf-econ'), cap='Slate · economic data this week'), dict(img=B('yf-earnings'), cap='Slate · earnings this week')], 2, '16/9')),
        section(sec_head('Show package', 'Who eats when', 'GTA drops', 'A ten-chapter feature for the release of Grand Theft Auto VI, built from the same parts as the live shows: bracketed labels, navy panels over footage, cyan for the number and a source line on every data module.'),
                grid([dict(img=B('yf-v-wew-stock'), cap='Data module · Take-Two’s daily close draws in, the delay annotation lands, then the one-day move', span=2),
                      dict(img=B('yf-v-wew-date'), cap='Date callout · the month builds cell by cell and the release day lights up'),
                      dict(img=B('yf-v-wew-chapter'), cap='Chapter card · a block wipe reveals the chapter; the 01–10 track marks progress'),
                      dict(img=B('yf-v-wew-guidance'), cap='Guidance range · the number lands, then the fiscal year runs out to launch month'),
                      dict(img=B('yf-v-wew-stat'), cap='Estimate card · the figure, flagged as a third-party estimate')], 2, '16/9')),
        section(sec_head('Editorial', 'Monocolor:', 'one colour, every story', 'Charts drawn like a technical manual: one colour, five fills with a key, callouts on leaders. Every chart builds in reading order and lands on the finished still.'),
                versus(dict(img=B('yf-mono-before'), cap='As published', ratio='450/562'), dict(img=B('yf-mono-after'), cap='Redrawn in the Monocolor system', ratio='842/562'), 'BEFORE', 'MONOCOLOR', cols='minmax(0,450fr) 40px minmax(0,842fr)'),
                grid([dict(img=B('yf-v-netflix'), cap='Streaming · a year of Netflix closes, drawn in time order', ratio='1440/1800'),
                      dict(img=B('yf-v-micron'), cap='Stocks · Micron against the Nasdaq, gap hatched', ratio='3/2', span=2)], 3, '3/2')),
        section(sec_head('05 · The impact', 'Live on air', 'and in print', 'All of it is in use today.'),
                yf_live()),
        section(yf_deepdive(
            yf_rule('REDRAWS · SAME VALUES, A FORM THAT MATCHES THE HEADLINE'),
            grid([dict(img=B('yf-v-sixmonths'), cap='The “worst six months” caught up with the best six', ratio='3/2'), dict(img=B('yf-v-heydude'), cap='HeyDude returns to growth after six declines', ratio='3/2'),
                  dict(img=B('yf-v-chips'), cap='Chipmakers fund their AI customers', ratio='16/9'), dict(img=B('yf-v-aws'), cap='AWS revenue, reported and estimated', ratio='16/9'),
                  dict(img=B('yf-v-ipos'), cap='The most valuable IPOs, as dimensioned bars', ratio='3/2', span=2)], 2, '3/2'),
            yf_rule('MORE ON-AIR SCREENS'),
            grid([dict(img=B('yf-rating'), cap='Rating + price target · implied upside as the hero number'), dict(img=B('yf-jobs'), cap='Jobs report · at a glance'),
                  dict(img=B('yf-v-wew-whoswho'), cap='Who eats when · maker and owner cards, joined by an owned-by connector'), dict(img=B('yf-v-wew-quote'), cap='Who eats when · pull quote, the key phrase highlighted')], 2, '16/9'))),
        section(band('See it', 'on air', [('Yahoo Finance', 'https://finance.yahoo.com/videos/')])),
    ])

# ---- CBS Super Bowl LIII runout + Public "Inner Monologue" formats (Dec 2026) -------------------------------
CSS += ("\n@media (max-width:860px){.rnx{grid-template-columns:minmax(0,1fr)!important}.rnx .rnv{max-width:360px}"
        ".fmt3{grid-template-columns:minmax(0,1fr)!important}.fmt3 .f916{max-width:320px}.fmt3 .f11{max-width:420px}}")


def runout_split(img, cap, beats, note):
    rows = ''.join(f'<li class="reveal" style="display:grid;grid-template-columns:48px minmax(0,1fr);gap:12px;padding:16px 0;border-top:1px solid #d9d9d6">'
                   f'<span class="mono" style="font-size:13px;color:{RED}">{n}</span><span><span class="serif" style="display:block;font-size:clamp(22px,2.2vw,30px);line-height:1">{e(h)}</span>'
                   f'<span style="display:block;margin-top:6px;font-size:16px;line-height:1.45;color:#3a3a3a">{e(b)}</span></span></li>' for n, h, b in beats)
    left = (f'<figure class="reveal rnv" style="margin:0;display:flex;flex-direction:column;gap:10px;min-width:0">'
            f'<div class="media" style="aspect-ratio:2/3;background:#000">{_tag(img, cap, "cover", "left")}</div>'
            f'<figcaption class="mono" style="font-size:12px;line-height:1.4;color:#6a6a6a">{e(cap)}</figcaption></figure>')
    right = (f'<div style="display:flex;flex-direction:column;gap:18px;min-width:0"><ul style="list-style:none;margin:0;padding:0;border-bottom:1px solid #d9d9d6">{rows}</ul>'
             f'<p class="reveal" style="margin:0;font-size:17px;line-height:1.6;color:#3a3a3a">{e(note)}</p></div>')
    return f'<div class="rnx" style="display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:48px;align-items:start">{left}{right}</div>'


def formats_row(items):
    """Same spot in several aspect ratios, shown at one shared height (columns sized by aspect)."""
    cols = ' '.join(f'minmax(0,{w}fr)' for w, _, _, _, _ in items)
    figs = ''.join(f'<figure class="reveal {cls}" style="margin:0;display:flex;flex-direction:column;gap:10px;min-width:0">'
                   f'<div class="media" style="aspect-ratio:{r};background:#fff;border:1px solid #cfcfcc">{_tag(img, cap)}</div>'
                   f'<figcaption class="mono" style="font-size:12px;line-height:1.4;color:#6a6a6a">{e(cap)}</figcaption></figure>' for w, r, img, cap, cls in items)
    return f'<div class="fmt3" style="display:grid;grid-template-columns:{cols};gap:20px;align-items:start">{figs}</div>'


def _wrap_cbs(orig):
    if getattr(orig, '_x', False):
        return orig
    f = lambda: (lambda b: b[:2] + [
    section(sec_head('Super Bowl LIII', 'Quarterback', 'runout', 'The quarterback runout for Super Bowl LIII on CBS: a three-sided prism keyed to the left of the live shot.'),
            runout_split(B('cbs-v-brady'), 'Super Bowl LIII · Tom Brady runout, keyed left of the live shot',
                         [('01', 'The cut-out', 'Brady on the navy panel, under his name.'),
                          ('02', 'The turn', 'The prism rotates through the red Patriots face.'),
                          ('03', 'The record', '9th Super Bowl appearance, 5 Super Bowl wins: both the most all-time for a quarterback.')],
                         'Built in Cinema 4D, with a matching Rams version for the other side of the matchup.'))] + b[2:])(orig())
    f._x = True
    return f


P['cbs']['blocks'] = _wrap_cbs(P['cbs']['blocks'])

def _wrap_pub(orig):
    if getattr(orig, '_x', False):
        return orig
    f = lambda: (lambda b: b[:2] + [
    section(sec_head('Social spot', 'Inner', 'Monologue', 'A 30-second spot for Public’s AI-generated indexes, written as an investor’s train of thought, from the Nasdaq-100 to a company that’s already profitable, landing on “Turn any idea into an investable index with AI.”'),
            formats_row([(1778, '16/9', B('pub-v-im169'), '16:9 · Long Game Leaders', 'f169'),
                          (562, '9/16', B('pub-v-im916'), '9:16', 'f916'),
                          (1000, '1/1', B('pub-v-im11'), '1:1', 'f11')]))] + b[2:])(orig())
    f._x = True
    return f


P['public']['blocks'] = _wrap_pub(P['public']['blocks'])
