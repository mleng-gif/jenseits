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
        tb = RED if lab == lb else INK
        return (f'<figure class="reveal" style="margin:0;display:flex;flex-direction:column;gap:10px;min-width:0">'
                f'<span class="mono" style="align-self:flex-start;padding:5px 10px;background:{tb};color:#f3f3f1;font-size:12px;letter-spacing:.08em">{e(lab)}</span>'
                f'<div class="media" style="aspect-ratio:{x.get("ratio", ratio)};background:#111">'
                f'{_tag(x["img"], x["cap"], x.get("fit", "cover"))}</div>'
                f'<figcaption class="mono" style="font-size:12px;color:#6a6a6a">{e(x["cap"])}</figcaption></figure>')
    arrow = f'<div class="vsa" aria-hidden="true" style="display:flex;align-items:center;justify-content:center;font-size:28px;color:{RED};padding-top:calc(18% + 32px)">→</div>'
    return f'<div class="g vs" style="display:grid;grid-template-columns:{cols};gap:20px;align-items:start">{side(a, la)}{arrow}{side(b, lb)}</div>'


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
    core_cols = [('Rules', 'Colour tokens, a type scale and one row grammar. The number leads.'),
                 ('Parts', 'Logo plates, pills, sparklines, panels, source lines and one chart engine.'),
                 ('Motion', 'Eight beats, built in the order it’s read.')]
    core = (f'<div class="reveal" style="background:{INK};color:{PAPER};padding:28px 28px 30px;display:flex;flex-direction:column;gap:22px">'
            f'<div style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap"><span class="mono" style="font-size:13px;letter-spacing:.06em;color:#a3a3a0">00 · CORE</span><span class="mono" style="font-size:13px;color:{RED}">● ONE SOURCE OF TRUTH</span></div>'
            f'<span class="serif" style="font-size:clamp(34px,4vw,60px);line-height:.9">Central design &amp; motion system</span>'
            f'<div class="g sm3" style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 24px">'
            + ''.join(f'<div style="border-top:1px solid #3a3a3a;padding-top:12px;display:flex;flex-direction:column;gap:6px"><span class="mono" style="font-size:12px;letter-spacing:.06em;color:#a3a3a0">{e(h.upper())}</span><span style="font-size:16px;line-height:1.45">{e(b)}</span></div>' for h, b in core_cols)
            + '</div></div>')
    branches = [('01', 'Broadcast', 'Live graphics', [('On-air data-viz system', 'Overhauled'), ('Market Frames screens', '8 rebuilt'), ('On-air layouts', '12 mapped'), ('Interstitials + slates', '11 new'), ('Show packages', 'Who eats when'), ('Screen-share frames', 'In the Loop')]),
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


# ---- Yahoo Finance: Market Frames (on-air system) blocks. exec'd inside case_yf.py --------------------------
# Token values and the playout table are transcribed from Mikey's Market Frames boards (December 2026).

MF_BG, MF_CARD, MF_MUTED, MF_FG, MF_MFG = '#090a0c', '#131416', '#1d1e20', '#fafafa', '#a1a1a1'
MF_GAIN, MF_GAIN_SOFT, MF_LOSS, MF_LOSS_SOFT = '#14cc61', '#002b05', '#ff4c4d', '#400c0c'
MF_STROKE = 'linear-gradient(135deg,rgba(20,204,97,.8),rgba(20,204,97,.1),rgba(20,204,97,.6))'

CSS += ("\n@media (max-width:860px){.vs{grid-template-columns:minmax(0,1fr)!important;gap:28px!important}.vs .vsa{display:none!important}}"
        "\n.mfk .sw{transition:transform .4s cubic-bezier(.2,.7,.1,1)}.mfk .sw:hover{transform:translateY(-4px)}"
        "\n@media (max-width:860px){.mfk .mfrow{grid-template-columns:minmax(0,1fr)!important}.mfk .mfdemo{grid-template-columns:minmax(0,1fr)!important}.mfpl{grid-template-columns:minmax(0,1fr)!important}}"
        "\n@media (max-width:520px){.mfk .swg{grid-template-columns:repeat(2,minmax(0,1fr))!important}.mfk{padding:22px!important}.mfpl td:nth-child(2){display:none}}"
        "\n@keyframes mfdraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}.mfline{stroke-dasharray:1;stroke-dashoffset:0;animation:mfdraw 2.4s cubic-bezier(.4,0,.2,1) .3s both}"
        "\n@supports (animation-timeline:view()){.mfline{animation:mfdraw linear both;animation-timeline:view();animation-range:entry 10% cover 45%}}")


def _mf_label(t, c=MF_MFG):
    return f'<span class="mono" style="font-size:12px;letter-spacing:.08em;color:{c}">{e(t)}</span>'


def _mf_swatches(title, items):
    cells = ''.join(
        f'<div class="sw" style="display:flex;flex-direction:column;gap:8px;min-width:0">'
        f'<span style="display:block;height:64px;border-radius:8px;background:{v};box-shadow:inset 0 0 0 1px rgba(255,255,255,.10)"></span>'
        f'<span style="font-size:14px;line-height:1.2;color:{MF_FG}">{e(n)}</span>'
        f'<span class="mono" style="font-size:12px;line-height:1.3;color:{MF_MFG}">{e(h)}<br>{e(r)}</span></div>'
        for n, v, h, r in items)
    return (f'<div style="display:flex;flex-direction:column;gap:14px;min-width:0">{_mf_label(title)}'
            f'<div class="swg" style="display:grid;grid-template-columns:repeat({len(items)},minmax(0,1fr));gap:12px">{cells}</div></div>')


def _mf_spark():
    """Deterministic intraday walk, drawn the Market Frames way: gain line, soft fill, dashed previous close."""
    import random
    r = random.Random(333)
    w, h, n = 640, 220, 190
    v, pts = 0.0, []
    for i in range(n):
        v += r.gauss(0.004, 0.16)
        pts.append(v)
    end = pts[-1]
    pts = [p + (0.9 - end) * i / (n - 1) for i, p in enumerate(pts)]  # close up on the day, as the card says
    lo, hi = min(pts + [0]), max(pts + [0])
    y = lambda p: 12 + (hi - p) / (hi - lo) * (h - 24)
    xy = [(i * w / (n - 1), y(p)) for i, p in enumerate(pts)]
    d = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in xy)
    fill = d + f' L{w},{h} L0,{h} Z'
    y0 = y(0)
    return (f'<svg viewBox="0 0 {w} {h}" aria-hidden="true" style="display:block;width:100%;height:auto;overflow:visible">'
            f'<defs><linearGradient id="mfg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{MF_GAIN}" stop-opacity=".28"/><stop offset="1" stop-color="{MF_GAIN}" stop-opacity="0"/></linearGradient></defs>'
            f'<path d="{fill}" fill="url(#mfg)"/>'
            f'<line x1="0" x2="{w}" y1="{y0:.1f}" y2="{y0:.1f}" stroke="rgba(255,255,255,.55)" stroke-width="1.4" stroke-dasharray="5 6"/>'
            f'<path class="mfline" pathLength="1" d="{d}" fill="none" stroke="{MF_GAIN}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<circle cx="{xy[-1][0]:.1f}" cy="{xy[-1][1]:.1f}" r="5" fill="{MF_GAIN}"/></svg>')


def _mf_card():
    """The single-stock price card, rebuilt in HTML from the tokens (sample values from the board)."""
    pill = lambda t: f'<span class="mono" style="font-size:12px;padding:3px 8px;border-radius:999px;background:{MF_MUTED};color:{MF_MFG}">{e(t)}</span>'
    return (f'<div style="border:2px solid transparent;border-radius:13px;background:linear-gradient({MF_CARD},{MF_CARD}) padding-box,{MF_STROKE} border-box;'
            f'padding:24px 24px 18px;display:flex;flex-direction:column;gap:16px;min-width:0;font-family:Inter,system-ui,sans-serif;color:{MF_FG}">'
            f'<div style="display:flex;align-items:center;gap:10px"><span style="display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;background:{MF_FG};box-shadow:0 0 0 2px {MF_CARD},0 0 0 4px #9658ff;color:#090a0c;font-size:15px;font-weight:700">A</span>'
            f'<span style="font-size:18px;font-weight:600">Apple</span>{pill("AAPL")}</div>'
            f'<div style="display:flex;align-items:baseline;flex-wrap:wrap;gap:10px 16px">'
            f'<span style="font-size:clamp(48px,6vw,76px);font-weight:700;letter-spacing:-.02em;line-height:.9;font-variant-numeric:tabular-nums">333.74</span>'
            f'<span style="font-size:16px;font-weight:600;padding:5px 10px;border-radius:999px;background:{MF_GAIN_SOFT};color:{MF_GAIN}">▲ +0.25%</span>'
            f'<span style="font-size:15px;color:{MF_MFG}">Today <b style="color:{MF_FG};font-weight:600">+0.84</b></span></div>'
            f'{_mf_spark()}'
            f'<div class="mono" style="display:flex;justify-content:space-between;font-size:11px;color:{MF_MFG}"><span>9:30</span><span>- - - previous close</span><span>4 pm</span></div></div>')


def mf_kit():
    surfaces = [('Background', MF_BG, '#090a0c', 'Frame ground'), ('BlueSteel', '#0d1623', '#0d1623', 'On-air ground'),
                ('Card', MF_CARD, '#131416', 'Cards, slots'), ('Muted', MF_MUTED, '#1d1e20', 'Pills, callouts')]
    market = [('Gain', MF_GAIN, '#14cc61', 'Up moves, lines'), ('Gain soft', MF_GAIN_SOFT, '#002b05', 'Up pill fill'),
              ('Loss', MF_LOSS, '#ff4c4d', 'Down moves, lines'), ('Loss soft', MF_LOSS_SOFT, '#400c0c', 'Down pill fill')]
    series = [('AAPL', '#9658ff', '#9658ff', 'Series 1'), ('MSFT', '#00addc', '#00addc', 'Series 2'), ('NVDA', '#e29936', '#e29936', 'Series 3'),
              ('META', '#9e45b1', '#9e45b1', 'Series 4'), ('GOOGL', '#a1a1a1', '#a1a1a1', 'Series 5')]
    type_rows = [('Centra No2', 'Prices, names and titles'), ('GT America', 'Supporting text, captions, values'),
                 ('GT America Condensed', 'Tickers, labels and eyebrows'), ('Tabular figures', 'Every number; sentence case except tickers')]
    trows = ''.join(f'<div style="display:flex;justify-content:space-between;gap:16px;padding:14px 0;border-top:1px solid rgba(255,255,255,.12)">'
                    f'<span style="font-size:17px;color:{MF_FG}">{e(a)}</span><span class="mono" style="font-size:12px;color:{MF_MFG};text-align:right">{e(b)}</span></div>' for a, b in type_rows)
    imgs = ''.join(
        f'<figure style="margin:0;display:flex;flex-direction:column;gap:10px;min-width:0"><div class="media" style="aspect-ratio:{r};background:{MF_BG};box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)">'
        f'{_tag(B(k), c)}</div><figcaption class="mono" style="font-size:12px;color:{MF_MFG}">{e(c)}</figcaption></figure>'
        for k, r, c in [('mf-type', '1920/1480', 'Type scale, sized for broadcast'), ('mf-components', '1920/1640', 'Shared parts: ticker and change pills, logo chips, card stroke, callouts, sparklines, day range, reference line, table row')])
    return (f'<div class="reveal mfk dk" style="border-radius:14px;background:{MF_BG};color:{MF_FG};padding:40px;display:flex;flex-direction:column;gap:40px;'
            f'background-image:radial-gradient(120% 70% at 100% 0%,rgba(150,88,255,.16),transparent 60%),radial-gradient(90% 60% at 0% 100%,rgba(20,204,97,.10),transparent 60%)">'
            f'<div style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap">{_mf_label("MARKET FRAMES · BRAND KIT", MF_GAIN)}{_mf_label("YAHOO FINANCE ON-AIR · 1920 × 1080")}</div>'
            f'<div class="mfrow" style="display:grid;grid-template-columns:4fr 4fr 5fr;gap:32px">{_mf_swatches("SURFACES", surfaces)}{_mf_swatches("MARKET", market)}{_mf_swatches("SERIES · MULTI-LINE CHARTS AND LOGO RINGS", series)}</div>'
            f'<div class="mfdemo" style="display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:32px;align-items:start">'
            f'<div style="display:flex;flex-direction:column;gap:12px;min-width:0">{_mf_label("CARD STROKE · 2PX, 135°, GAIN 80% → 10% → 60%")}{_mf_card()}'
            f'<span class="mono" style="font-size:12px;color:{MF_MFG}">The single-stock card, redrawn here in HTML from the tokens above.</span></div>'
            f'<div style="display:flex;flex-direction:column;gap:12px;min-width:0">{_mf_label("TYPE")}<div>{trows}</div>'
            f'<p style="margin:8px 0 0;font-size:16px;line-height:1.55;color:#cfcfcc">Green and red are kept for price movement. Series colours identify tickers in multi-line charts and logo rings, never direction.</p></div></div>'
            f'<div class="mfrow" style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;align-items:start">{imgs}</div></div>')


def mf_rule(t):
    return f'<div class="reveal" style="display:flex;align-items:center;gap:16px"><span class="mono" style="font-size:13px;letter-spacing:.06em;line-height:1.5">{e(t)}</span><span style="flex:1;min-width:40px;height:2px;background:{INK}"></span></div>'


MF_PLAYOUT = [('Opening bell', 'Left box (NYSE)', 1), ('1 little + 1 big', 'Little slot, left', 1), ('1 little + 1 big (rev)', 'Big slot, left', 1),
              ('2 little + 1 big', 'Top little slot', 2), ('3 little + 1 big', 'Top little slot', 3), ('4 little + 1 big', 'Top-left little slot', 4),
              ('Multi-stock', 'Wide column, right', 3), ('2 box', 'Left box', 1), ('3 box', 'Left column', 2), ('4 box', 'Left column', 3),
              ('2 × 2', 'Top-left box', 3), ('3 × 2', 'Top-left box', 5)]


def mf_playout():
    dot = lambda n: (f'<span style="display:inline-block;width:12px;height:12px;background:{RED};vertical-align:-1px" title="Graphics shell"></span>'
                     + ''.join(f'<span style="display:inline-block;width:12px;height:12px;border-radius:50%;border:2px solid {INK};box-sizing:border-box;margin-left:5px;vertical-align:-1px"></span>' for _ in range(n)))
    rows = ''.join(f'<tr class="row"><td style="padding:13px 10px;border-top:1px solid #d9d9d6">{e(a)}</td><td style="padding:13px 10px;border-top:1px solid #d9d9d6;color:#3a3a3a">{e(b)}</td>'
                   f'<td style="padding:13px 10px;border-top:1px solid #d9d9d6;white-space:nowrap">{dot(n)}<span style="margin-left:10px;color:#8f8f8c">{n}</span></td></tr>' for a, b, n in MF_PLAYOUT)
    th = lambda t: f'<th style="text-align:left;font-weight:400;padding:0 10px 10px;color:#8f8f8c;font-size:12px;letter-spacing:.06em">{t}</th>'
    table = (f'<table class="mono reveal" style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.3">'
             f'<thead><tr>{th("LAYOUT")}{th("GRAPHICS SHELL")}{th("SHELL + TALENT")}</tr></thead><tbody>{rows}</tbody></table>')
    left = (f'<div class="reveal" style="display:flex;flex-direction:column;gap:20px;min-width:0">'
            f'<h3 class="serif" style="margin:0;font-size:40px;line-height:1">The rule</h3>'
            f'<p style="margin:0;font-size:20px;line-height:1.5">One playout box carries graphics. Every other box in the shot is on-air talent.</p>'
            f'<p style="margin:0;font-size:17px;line-height:1.6;color:#3a3a3a">The graphic takes the left-hand shell where there is a choice, so talent keeps the right and the big slot. In the reversed layout the big slot is on the left, so the graphic gets it and talent stays right.</p>'
            f'<p style="margin:0;font-size:17px;line-height:1.6;color:#3a3a3a">The graphic is picked by the shell: a quote list for tall slots, a single quote tile for short or narrow ones, a chart or rating card for half-screen and big shells.</p>'
            f'<div class="mono" style="display:flex;gap:18px;flex-wrap:wrap;font-size:12px;color:#6a6a6a;padding-top:6px">'
            f'<span><span style="display:inline-block;width:10px;height:10px;background:{RED};margin-right:8px"></span>Graphics shell</span>'
            f'<span><span style="display:inline-block;width:10px;height:10px;border-radius:50%;border:2px solid {INK};box-sizing:border-box;margin-right:8px"></span>Talent box</span></div></div>')
    return f'<div class="g mfpl" style="display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;align-items:start">{left}{table}</div>'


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
        section(sec_head('03 · Broadcast', 'Market Frames,', 'the on-air system', 'The market graphics, rebuilt as one system: price first, logo plates step back, a dashed previous close anchors every move, and change sits in a pill.'),
                versus(dict(img=B('yf-then-card'), cap='Price card, as it aired'), dict(img=B('mf-price-card'), cap='Market Frames price card: price first, the intraday line against the previous close'), 'THEN', 'NOW'),
                versus(dict(img=B('yf-then-table'), cap='Quote table, four rows, as it aired'), dict(img=B('yf-now-table'), cap='Quote table, refreshed: one row grammar, read in one pass'), 'THEN', 'NOW')),
        section(sec_head('Brand kit', 'Built from', 'tokens', 'Every Market Frames graphic draws on the same colour, type and parts, so a new screen starts from the kit and not from a blank frame.'),
                mf_kit()),
        section(sec_head('Templates', 'Every screen,', 'one grammar', 'Single stocks, multi-stock charts, tables, movers, earnings and editorial data: the same card, the same pills, the same reference line.'),
                grid([dict(img=B('mf-single-chart'), cap='Single chart · price and change up top, the full intraday line against the previous close'),
                      dict(img=B('mf-multi'), cap='Three stocks, one chart · percent-change scale, ticker tags in series colour at the line end'),
                      dict(img=B('mf-table'), cap='Stock table · logo plate, price, change, intraday line and day range on every row'),
                      dict(img=B('mf-movers'), cap='Intraday movers · bars share one scale, so moves compare directly'),
                      dict(img=B('mf-indexes'), cap='U.S. indexes · the same bars on the Bloom background'),
                      dict(img=B('mf-earnings-beat'), cap='Earnings · actual against estimate, so the size of the beat reads at a glance'),
                      dict(img=B('mf-timeline'), cap='Editorial timeline · milestones spaced to scale'),
                      dict(img=B('mf-flows'), cap='Fund flows · weekly flows with a moving average and a callout'),
                      dict(img=B('mf-single-point'), cap='Single point · headline-led, one number')], 3, '16/9'),
                mf_rule('ANALYST RATINGS · ONE LAYOUT, ONLY THE DIRECTION COLOUR CHANGES'),
                grid([dict(img=B('mf-rating-reiterate'), cap='Reiterate · implied upside as the hero number'),
                      dict(img=B('mf-rating-upgrade'), cap='Upgrade · template'),
                      dict(img=B('mf-rating-downgrade'), cap='Downgrade · template')], 3, '16/9')),
        section(sec_head('On-air layouts', 'One graphics shell', 'per shot', 'The second playout system carries cameras, so every multi-box shot pairs one graphic with on-air talent. Twelve layouts, each mapped to its graphics shell.'),
                mf_playout(),
                grid([dict(img=B('mf-safe'), cap='Safe area · everything sits clear of the sponsor slot and the lower third; the full-frame card is 1864 × 776'),
                      dict(img=B('mf-layout-1big'), cap='1 little + 1 big · a quote list in the little slot, a multi-stock chart in the big one'),
                      dict(img=B('mf-layout-2x2'), cap='2 × 2 · quote tiles fill the grid'),
                      dict(img=B('mf-onair-shoulder'), cap='Over the shoulder · a chart floats over the full-screen camera'),
                      dict(img=B('mf-onair-movers'), cap='Movers panel · for sector stories, beside the talent'),
                      dict(img=B('mf-onair-bigchart'), cap='Small talent, big chart · when the chart is the story, the chart takes the frame')], 3, '16/9'),
                f'<p class="mono reveal" style="margin:0;font-size:12px;color:#6a6a6a">Camera boxes are shown as placeholders.</p>'),
        section(sec_head('Slates + new screens', 'Built for', 'the breaks', 'Commercial slates for the breaks, from 30 seconds to five minutes with a countdown, rebuilt to follow the producers’ sheet, plus new full-screen templates from jobs reports to analyst ratings.'),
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
                text2([('Templates', ['Market Frames templates and slates are built from one brand kit and follow the producers’ sheet, so a screen can be filled live without breaking.'], ['One row grammar per table', 'One graphics shell per shot, across 12 layouts', 'A 1920 × 1080 safe area; the full-frame card is 1864 × 776', 'Slates from 30 seconds to five minutes, with a countdown']),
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
