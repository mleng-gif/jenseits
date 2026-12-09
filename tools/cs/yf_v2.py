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
            f'<span style="display:flex;flex-direction:column;gap:8px"><span class="mono" style="font-size:13px;letter-spacing:.06em;color:{RED}">OPTIONAL DEEP DIVE</span>'
            f'<span class="serif" style="font-size:clamp(32px,3.6vw,52px);line-height:.92">Explore the system</span>'
            f'<span class="ds" style="font-size:16px;line-height:1.45;color:#3a3a3a">The motion verbs, live chart builds, redraws and more on-air screens.</span></span>'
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
                versus(dict(img=B('yf-then-table'), cap='Quote table, before'), dict(img=B('yf-now-table'), cap='Quote table, on air now: one row grammar, read in one pass'), 'BEFORE', 'NOW'),
                yf_rule('SIX RULES, EVERY SURFACE'),
                yf_principles()),
        section(sec_head('03 · The architecture', 'One system,', 'every surface', 'One set of rules, parts and motion that each surface draws on, so the next story starts from parts, not a blank frame.'),
                yf_sysmap()),
        section(sec_head('04 · The applications', 'On air:', 'screens + slates', 'The core market screens rebuilt price-first, eleven new templates, and commercial slates for the breaks rebuilt to follow the producers’ sheet.'),
                grid([dict(img=B('yf-v-slates'), cap='Commercial slates for the breaks · earnings, economic data and the look ahead building in, with the break countdown', span=2),
                      dict(img=B('yf-econ'), cap='Slate · economic data this week'), dict(img=B('yf-earnings'), cap='Slate · earnings this week')], 2, '16/9')),
        section(sec_head('Show package', 'Who eats when', 'GTA drops', 'A ten-chapter feature for the release of Grand Theft Auto VI, built from the same parts as the live shows: bracketed labels, navy panels over footage, cyan for the number and a source line on every data module.'),
                grid([dict(img=B('yf-v-wew-stock'), cap='Data module · Take-Two’s daily close draws in, the delay annotation lands, then the one-day move', span=2),
                      dict(img=B('yf-v-wew-date'), cap='Date callout · the month builds cell by cell and the release day lights up'),
                      dict(img=B('yf-v-wew-chapter'), cap='Chapter card · a block wipe reveals the chapter; the 01–10 track marks progress'),
                      dict(img=B('yf-v-wew-guidance'), cap='Guidance range · the number lands, then the fiscal year runs out to launch month'),
                      dict(img=B('yf-v-wew-stat'), cap='Estimate card · the figure, flagged as a third-party estimate')], 2, '16/9')),
        section(sec_head('Editorial', 'Monocolor:', 'one colour, every story', 'The redraw works like a technical manual: one colour, five fills with a key, callouts on leaders. Measure, don’t decorate.'),
                versus(dict(img=B('yf-mono-before'), cap='As published', ratio='450/562'), dict(img=B('yf-mono-after'), cap='Redrawn in the Monocolor system', ratio='842/562'), 'BEFORE', 'MONOCOLOR', cols='minmax(0,450fr) 40px minmax(0,842fr)')),
        section(sec_head('05 · The implementation', 'How a chart', 'gets made', 'Monocolor is one engine with a fixed rule at every step, from the copy that goes in to the last frame that comes out, so every chart reads and builds the same way.'),
                yf_engine(),
                text2([('On air', ['Templates and slates follow the producers’ sheet, so a screen can be filled live without breaking.'], ['One row grammar per table', 'Slates from 30 seconds to five minutes, with a countdown']),
                       ('In articles', ['Every chart passes the same copy checks before it publishes.'], ['AP dates and hyphen ranges', 'Every source named; estimates marked ~'])])),
        section(sec_head('06 · The impact', 'Live on air', 'and in print', 'All of it is in use today.'),
                yf_live()),
        section(yf_deepdive(
            yf_rule('SEVEN VERBS, IN FRAMES · EVERY MOVE IN THE BUILD'),
            yf_verbs(),
            yf_rule('LIVE BUILDS · BUILT IN THE ORDER IT’S READ'),
            grid([dict(img=B('yf-v-netflix'), cap='Streaming · a year of Netflix closes, drawn in time order', ratio='1440/1800'),
                  dict(img=B('yf-v-micron'), cap='Stocks · Micron against the Nasdaq, gap hatched', ratio='3/2', span=2)], 3, '3/2'),
            yf_rule('REDRAWS · SAME VALUES, A FORM THAT MATCHES THE HEADLINE'),
            grid([dict(img=B('yf-v-sixmonths'), cap='The “worst six months” caught up with the best six', ratio='3/2'), dict(img=B('yf-v-heydude'), cap='HeyDude returns to growth after six declines', ratio='3/2'),
                  dict(img=B('yf-v-chips'), cap='Chipmakers fund their AI customers', ratio='16/9'), dict(img=B('yf-v-aws'), cap='AWS revenue, reported and estimated', ratio='16/9'),
                  dict(img=B('yf-v-ipos'), cap='The most valuable IPOs, as dimensioned bars', ratio='3/2', span=2)], 2, '3/2'),
            yf_rule('MORE ON-AIR SCREENS'),
            grid([dict(img=B('yf-rating'), cap='Rating + price target · implied upside as the hero number'), dict(img=B('yf-jobs'), cap='Jobs report · at a glance'),
                  dict(img=B('yf-v-wew-whoswho'), cap='Who eats when · maker and owner cards, joined by an owned-by connector'), dict(img=B('yf-v-wew-quote'), cap='Who eats when · pull quote, the key phrase highlighted')], 2, '16/9'))),
        section(band('See it', 'on air', [('Yahoo Finance', 'https://finance.yahoo.com/videos/')])),
    ])
