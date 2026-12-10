# ---- 10/10 template additions -------------------------------------------------
PAL = json.load(open('/home/claude/cs/palettes.json'))
COVER = {
    'yf': '/_blob/e71226b7539e88b825d0a55974b43fc8',
    'cbs': '/_blob/55345fc537341cca2774a9983edc0a56', 'public': '/_blob/2fa0e3b93450d60aa3f99d2fec65d895',
    'fubo': '/_blob/bcaf43d523cd27c3a29baf83ecfed49f', 'cash': '/_blob/282dda3cb8be20465654b4ed778853f6',
    'careerbuilder': '/_blob/e326a34123bffd70684de5592a98b4e0', 'max': '/_blob/201bb90036659809261f6bac89806c2a',
    'intuit': '/_blob/ae166945ff06c85d769c29046f02d402', 'pbs': '/_blob/32fbecde4905719fca06698d843b0c2e',
    'verneek': '/_blob/9a6249c1ade3b22f13e93bfe72ce9b83', 'yuanfen': '/_blob/93b475bbd26ec08ae8153da56866e507',
    'voidmatter': '/_blob/5b9ab4450d0c32f66c5e2b4612691ca4', 'amity': '/_blob/7cef7d8671244c3730901f87f18f271a',
}
CSS += """
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}.prog{display:none}
@supports (animation-timeline:scroll()){.prog{display:block;position:fixed;top:0;left:0;right:0;height:3px;background:#ED1C24;transform-origin:0 50%;z-index:95;animation:grow linear both;animation-timeline:scroll(root)}}
.bleed{width:100vw;margin-left:calc(50% - 50vw)}
.pin{position:absolute;transform:translate(-50%,-50%);width:30px;height:30px;border-radius:50%;background:#ED1C24;color:#121212;font:600 13px/30px 'IBM Plex Mono',monospace;text-align:center;box-shadow:0 0 0 6px rgba(237,28,36,.25)}
@keyframes ping{0%{box-shadow:0 0 0 0 rgba(237,28,36,.55)}100%{box-shadow:0 0 0 18px rgba(237,28,36,0)}}.pin{animation:ping 2.2s ease-out infinite}
.sw{transition:transform .35s cubic-bezier(.2,.7,.1,1)}.sw:hover{transform:translateY(-6px)}
.ix{transition:opacity .3s,transform .4s cubic-bezier(.2,.7,.1,1)}.ix:hover{transform:translateY(-4px)}.ixs:hover .ix:not(:hover){opacity:.55}
.pn img{transition:transform 1.2s cubic-bezier(.2,.7,.1,1),opacity .5s}.pn:hover img{transform:scale(1.05);opacity:.75}"""


def reel_band(items, label, cap, ratio='16/9', url='', fit='cover', cols=1):
    """Motion-first full-bleed band right under the spec sheet."""
    if len(items) > 1 and cols == 1:
        stack = ''.join(f'<img src="{i}" alt="" loading="lazy" style="width:100%;height:100%;object-fit:{fit};display:block;animation-delay:{n*4}s">' for n, i in enumerate(items))
        screen = f'<div class="xf" role="img" aria-label="{e(cap)}" style="position:relative;aspect-ratio:{ratio};border-radius:6px;overflow:hidden;background:#000">{stack}</div>'
    elif cols > 1:
        screen = f'<div class="g" style="display:grid;grid-template-columns:repeat({cols},minmax(0,1fr));gap:16px">' + ''.join(
            f'<div style="aspect-ratio:{ratio};border-radius:6px;overflow:hidden;background:#000"><img src="{i}" alt="{e(cap)}" loading="lazy" style="width:100%;height:100%;object-fit:{fit};display:block"></div>' for i in items) + '</div>'
    else:
        screen = f'<div style="aspect-ratio:{ratio};border-radius:6px;overflow:hidden;background:#000"><img src="{items[0]}" alt="{e(cap)}" loading="lazy" style="width:100%;height:100%;object-fit:{fit};display:block"></div>'
    if cols == 1 and ratio not in ('16/9', '7/2', '21/9'):
        screen = f'<div style="max-width:1080px;margin:0 auto">{screen}</div>'
    link = (f'<a href="{e(url)}" target="_blank" rel="noopener" class="btn mono" style="display:flex;align-items:center;gap:8px;font-size:13px;color:{PAPER}">Watch the full piece <span class="arr">↗</span></a>') if url else ''
    return (f'<section class="bleed dk" style="background:#0b0b0b;color:{PAPER};margin-top:0">'
            f'<div style="{WRAP};padding-top:28px;padding-bottom:40px;display:flex;flex-direction:column;gap:18px">'
            f'<div class="mono" style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#a3a3a0">'
            f'<span style="display:flex;align-items:center;gap:8px"><span class="rec" style="width:8px;height:8px;border-radius:50%;background:{RED}"></span>Reel · {e(label)}</span>'
            f'<span style="display:flex;gap:8px">TC <dc-import name="Ticker" mode="timecode" hint-size="96px,16px"></dc-import></span></div>'
            f'<div class="reveal">{screen}</div>'
            f'<div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;align-items:center"><span class="mono" style="font-size:12px;color:#a3a3a0">{e(cap)}</span>{link}</div>'
            f'</div></section>')


def process_strip(steps):
    cells = ''
    for n, (head, body) in enumerate(steps, 1):
        cells += (f'<div class="reveal" style="display:flex;flex-direction:column;gap:16px;padding:28px 28px 32px;border-radius:10px;background:{"#121212" if n == 3 else "#e9e9e5"};color:{PAPER if n == 3 else INK};min-width:0">'
                  f'<div style="display:flex;justify-content:space-between;align-items:center"><span class="mono" style="font-size:13px;color:{RED if n == 3 else "#6a6a6a"}">0{n}</span>'
                  f'<span aria-hidden="true" style="font-size:20px;color:{RED}">{"→" if n < 3 else "●"}</span></div>'
                  f'<h3 class="serif" style="margin:0;font-size:36px;line-height:1">{e(head)}</h3>'
                  f'<p style="margin:0;font-size:17px;line-height:1.55;color:{"#cfcfcc" if n == 3 else "#3a3a3a"}">{e(body)}</p></div>')
    return section(sec_head('How it came together', 'Brief, process,', 'outcome'),
                   f'<div class="g" style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px">{cells}</div>', pad='96px 0 0')


def system_block(key, frame=None):
    pal = PAL.get(key, [])
    sw = ''.join(f'<div class="sw reveal" style="flex:{max(d["pct"], 8)} 1 0;min-width:96px;display:flex;flex-direction:column;gap:10px">'
                 f'<div style="height:180px;border-radius:8px;background:{d["hex"]};box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)"></div>'
                 f'<span class="mono" style="font-size:13px">{d["hex"]}</span><span class="mono" style="font-size:12px;color:#6a6a6a">{d["pct"]}% of sampled frame area</span></div>' for d in pal)
    swatches = f'<div style="display:flex;flex-wrap:wrap;gap:14px;align-items:flex-end">{sw}</div>'
    parts = [sec_head('Design system', 'The', 'breakdown', 'Colour is sampled straight from the delivered frames; the pins call out how one key frame is built.')]
    if frame:
        img, ratio, pins, safe = frame['img'], frame['ratio'], frame['pins'], frame.get('safe', False)
        dots = ''.join(f'<span class="pin" style="left:{x}%;top:{y}%;animation-delay:{i*.3:.1f}s">{i}</span>' for i, (x, y, _, _) in enumerate(pins, 1))
        guides = ''
        if safe:
            guides = ('<span aria-hidden="true" style="position:absolute;inset:3.5%;border:1px dashed rgba(255,255,255,.55)"></span>'
                      '<span aria-hidden="true" style="position:absolute;inset:5%;border:1px dashed rgba(237,28,36,.8)"></span>'
                      '<span class="mono" style="position:absolute;right:5.5%;bottom:5.8%;font-size:11px;color:#f3f3f1;background:rgba(0,0,0,.6);padding:3px 6px;border-radius:4px">TITLE SAFE 90% · ACTION SAFE 93%</span>')
        legend = ''.join(f'<li class="row" style="display:grid;grid-template-columns:40px minmax(0,1fr);gap:12px;padding:16px 8px;border-top:1px solid #d9d9d6">'
                         f'<span class="mono" style="color:{RED};font-size:14px">0{i}</span><span style="display:flex;flex-direction:column;gap:4px"><b style="font-size:17px">{e(t)}</b><span style="font-size:15px;line-height:1.5;color:#3a3a3a">{e(d)}</span></span></li>'
                         for i, (_, _, t, d) in enumerate(pins, 1))
        wide = ratio not in ('9/16', '4/5', '1/1')
        frame_html = (f'<figure class="reveal" style="margin:0;position:relative;border-radius:10px;overflow:hidden;background:#000;aspect-ratio:{ratio};{"" if wide else "max-width:420px;width:100%;justify-self:center"}">'
                      f'<img src="{img}" alt="{e(frame["alt"])}" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block">{guides}{dots}</figure>')
        cols = 'minmax(0,1.6fr) minmax(0,1fr)' if wide else 'minmax(0,1fr) minmax(0,1fr)'
        parts.append(f'<div class="g" style="display:grid;grid-template-columns:{cols};gap:40px;align-items:start">{frame_html}'
                     f'<div style="display:flex;flex-direction:column;gap:8px"><span class="mono" style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#6a6a6a">Frame anatomy</span><ol style="list-style:none;margin:0;padding:0">{legend}</ol></div></div>')
    parts.append(f'<div style="display:flex;flex-direction:column;gap:14px"><span class="mono" style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#6a6a6a">Palette · sampled from frames</span>{swatches}</div>')
    return section(*parts)


def credits_block(rows):
    body = ''.join(f'<div class="reveal" style="display:grid;grid-template-columns:200px minmax(0,1fr);gap:24px;padding:18px 0;border-top:1px solid #d9d9d6">'
                   f'<dt class="mono" style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#6a6a6a;padding-top:3px">{e(k)}</dt><dd style="margin:0;font-size:18px;line-height:1.45">{e(v)}</dd></div>' for k, v in rows)
    return section(sec_head('Credits', 'Who', 'made it'), f'<dl style="margin:0;border-bottom:1px solid #d9d9d6">{body}</dl>')


def index_strip(key):
    cards = ''
    for n, k in enumerate(ORDER, 1):
        cur = k == key
        t = (P[k]['title'] + ' ' + P[k]['dim']).strip()
        ring = f'box-shadow:0 0 0 2px {RED};' if cur else ''
        tag = f'<span class="mono" style="position:absolute;top:8px;left:8px;padding:4px 8px;border-radius:5px;background:{RED};color:#121212;font-size:11px">YOU ARE HERE</span>' if cur else ''
        if k == 'yf' and not cur:
            tag += '<span class="mono" style="position:absolute;top:8px;right:8px;display:inline-flex;align-items:center;gap:5px;padding:4px 7px;border-radius:5px;background:#121212;color:#f3f3f1;font-size:11px"><svg width=\"10\" height=\"11\" viewBox=\"0 0 10 11\" aria-hidden=\"true\" style=\"flex:none\"><rect x=\"1\" y=\"5\" width=\"8\" height=\"6\" rx=\"1\" fill=\"currentColor\"/><path d=\"M3 5V3.5a2 2 0 0 1 4 0V5\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.4\"/></svg>PASSWORD</span>'
        cards += (f'<a href="{FILE[k]}" class="ix" aria-current="{"page" if cur else "false"}" style="flex:0 0 200px;display:flex;flex-direction:column;gap:10px">'
                  f'<div style="position:relative;aspect-ratio:16/10;border-radius:8px;overflow:hidden;background:#111;{ring}"><img src="{COVER[k]}" alt="" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block;filter:{"none" if cur else "grayscale(1) contrast(1.1)"}">{tag}</div>'
                  f'<span class="mono" style="font-size:12px;color:#6a6a6a">{n:02d} · {e(P[k]["cat"])}</span><span style="font-size:16px;font-weight:600">{e(t)}</span></a>')
    return section(f'<div style="display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap"><h2 class="serif" style="margin:0;font-size:40px;line-height:1">All case <span class="it">studies</span></h2>'
                   f'<a href="Work.dc.html" class="btn mono" style="display:flex;align-items:center;gap:8px;font-size:14px;min-height:44px">Full work index <span class="arr">→</span></a></div>'
                   f'<div class="ixs" style="display:flex;gap:16px;overflow-x:auto;padding:4px 2px 16px;scrollbar-width:thin">{cards}</div>', pad='112px 0 0')


def prevnext(key):
    i = ORDER.index(key)
    out = ''
    for lab, k, align in (('Previous case', ORDER[(i - 1) % len(ORDER)], 'flex-start'), ('Next case', ORDER[(i + 1) % len(ORDER)], 'flex-end')):
        t = (P[k]['title'] + ' ' + P[k]['dim']).strip()
        arr = '←' if lab.startswith('Prev') else '→'
        out += (f'<a href="{FILE[k]}" class="pn btn{" back" if arr == "←" else ""}" style="position:relative;display:block;min-height:300px;border-radius:12px;overflow:hidden;background:#000;color:{PAPER}">'
                f'<img src="{COVER[k]}" alt="" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.5">'
                f'<span aria-hidden="true" style="position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.85),rgba(0,0,0,.1))"></span>'
                f'<span style="position:absolute;left:28px;right:28px;bottom:26px;display:flex;flex-direction:column;align-items:{align};gap:8px;text-align:{"left" if arr == "←" else "right"}">'
                f'<span class="mono" style="font-size:13px;color:#cfcfcc">{lab} · {ORDER.index(k) + 1:02d} · {e(P[k]["cat"])}</span>'
                f'<span class="serif" style="font-size:clamp(40px,4.4vw,64px);line-height:.95">{"<span class=arr>←</span> " if arr == "←" else ""}{e(t)}{" <span class=arr>→</span>" if arr == "→" else ""}</span></span></a>')
    return f'<div class="g" style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px">{out}</div>'
