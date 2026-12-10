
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
    section(sec_head('Product spot', 'Any idea,', 'one index', 'A 30-second spot for Generated Assets: one prompt, “companies building infrastructure for space exploration,” becomes a 44-stock index, then gets backtested and narrowed with plain-language filters.'),
            formats_row([(1, '16/9', B('pub-v-gen'), 'Generated Assets · 30-second product spot', 'f169')])),
    section(sec_head('Social spot', 'Inner', 'Monologue', 'A 30-second spot for Public’s AI-generated indexes, written as an investor’s train of thought, from the Nasdaq-100 to a company that’s already profitable, landing on “Turn any idea into an investable index with AI.”'),
            formats_row([(1778, '16/9', B('pub-v-im169'), '16:9 · Long Game Leaders', 'f169'),
                          (562, '9/16', B('pub-v-im916'), '9:16', 'f916'),
                          (1000, '1/1', B('pub-v-im11'), '1:1', 'f11')]))] + b[2:])(orig())
    f._x = True
    return f


P['public']['blocks'] = _wrap_pub(P['public']['blocks'])
