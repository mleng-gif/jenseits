# ---- Yahoo Finance: Market Frames (on-air system) blocks. exec'd inside case_yf.py --------------------------
# Token values and the playout table are transcribed from Mikey's Market Frames boards (December 2026).

MF_BG, MF_CARD, MF_MUTED, MF_FG, MF_MFG = '#090a0c', '#131416', '#1d1e20', '#fafafa', '#a1a1a1'
MF_GAIN, MF_GAIN_SOFT, MF_LOSS, MF_LOSS_SOFT = '#14cc61', '#002b05', '#ff4c4d', '#400c0c'
MF_STROKE = 'linear-gradient(135deg,rgba(20,204,97,.8),rgba(20,204,97,.1),rgba(20,204,97,.6))'

CSS += ("\n.mfk .sw{transition:transform .4s cubic-bezier(.2,.7,.1,1)}.mfk .sw:hover{transform:translateY(-4px)}"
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
    w, h, n = 560, 200, 96
    v, pts = 0.0, []
    for i in range(n):
        v += r.gauss(0.015, 0.22)
        pts.append(v)
    end = pts[-1]
    pts = [p + (0.9 - end) * i / (n - 1) for i, p in enumerate(pts)]  # close up on the day, as the card says
    lo, hi = min(pts + [0]), max(pts + [0])
    y = lambda p: 12 + (hi - p) / (hi - lo) * (h - 24)
    xy = [(i * w / (n - 1), y(p)) for i, p in enumerate(pts)]
    d = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in xy)
    fill = d + f' L{w},{h} L0,{h} Z'
    y0 = y(0)
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true" style="display:block;width:100%;height:200px;overflow:visible">'
            f'<defs><linearGradient id="mfg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{MF_GAIN}" stop-opacity=".28"/><stop offset="1" stop-color="{MF_GAIN}" stop-opacity="0"/></linearGradient></defs>'
            f'<path d="{fill}" fill="url(#mfg)"/>'
            f'<line x1="0" x2="{w}" y1="{y0:.1f}" y2="{y0:.1f}" stroke="rgba(255,255,255,.55)" stroke-width="1.5" stroke-dasharray="5 6" vector-effect="non-scaling-stroke"/>'
            f'<path class="mfline" pathLength="1" d="{d}" fill="none" stroke="{MF_GAIN}" stroke-width="2.5" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>'
            f'<circle cx="{xy[-1][0]:.1f}" cy="{xy[-1][1]:.1f}" r="5" fill="{MF_GAIN}"/></svg>')


def _mf_card():
    """The single-stock price card, rebuilt in HTML from the tokens (sample values from the board)."""
    pill = lambda t: f'<span class="mono" style="font-size:12px;padding:3px 8px;border-radius:999px;background:{MF_MUTED};color:{MF_MFG}">{e(t)}</span>'
    return (f'<div style="border:2px solid transparent;border-radius:14px;background:linear-gradient({MF_CARD},{MF_CARD}) padding-box,{MF_STROKE} border-box;'
            f'padding:24px 24px 18px;display:flex;flex-direction:column;gap:16px;min-width:0;font-family:Inter,system-ui,sans-serif;color:{MF_FG}">'
            f'<div style="display:flex;align-items:center;gap:10px"><span style="width:30px;height:22px;border-radius:4px;background:{MF_FG}"></span>'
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
