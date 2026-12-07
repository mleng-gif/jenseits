"""Add the Yahoo Finance case, the expanded Public.com card and new lab pieces to Main.dc.html (run after nasa.py + patch_logos.py)."""
import re, sys

YF = ("      { n: '01', tag: 'ON AIR · EDITORIAL', title: 'Yahoo Finance', stat: '8 screens rebuilt · 21 chart kinds', span: 12, h: 480, "
      "img: B + 'e71226b7539e88b825d0a55974b43fc8', pos: 'center', cta: 'View case', url: 'Case-yf.dc.html', "
      "alt: 'Yahoo Finance on-air three-ticker intraday chart', role: 'Senior Designer', "
      "desc: 'On-air market graphics and slates, Monocolor editorial charts that build in reading order, a GTA VI explainer kit and a system for vertical video.' },\n")

LAB_NEW = ("      ['12', 'Space Type Generator', 'Any line of type wrapped around twelve 3D forms, from cylinder to vortex, with bloom, glitch and grain passes.', 'Canvas · 3D type · post FX', '2026', 'https://claude.ai/public/artifacts/2a4f0a90-1497-4161-8b1f-12673e67f126', '7834a95dd846593a1c0ce0759ff1722a'],\n"
           "      ['13', 'Ask Me in Ten Years, the world', 'My novel built out as a world: painted boards, five beasts in ink and a playable island.', 'World board · WebGL game', '2026', 'https://claude.ai/artifact/Xwc1iaGViMWk423hrGAHJB', '9740797d925dbed80d631bd50107a234'],\n")

AMITY = '''
<a href="https://claude.ai/artifact/Xwc1iaGViMWk423hrGAHJB" target="_blank" rel="noopener" data-cursor="Open" class="lift reveal" style="display:flex;flex-direction:column;gap:20px;margin-top:24px">
<div class="g" style="display:grid;grid-template-columns:minmax(0,2.2fr) minmax(0,1fr) minmax(0,1fr);gap:16px;align-items:stretch">
<div style="position:relative;overflow:hidden;aspect-ratio:1344/752;background:#111"><img src="/_blob/9740797d925dbed80d631bd50107a234" alt="The sealed island, painted world board" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block">
<span class="mono" style="position:absolute;top:20px;left:20px;padding:6px 10px;background:#1f1f1f;color:#ffffff;font-size:12px;letter-spacing:.06em">13 / WORLD BOARD · 2025–2026</span></div>
<div style="position:relative;overflow:hidden;background:#111"><img src="/_blob/7b4880fbdb1f41ba5ab59e9533b93aed" alt="A divine beast in ink, rising from the sea" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block"></div>
<div style="position:relative;overflow:hidden;background:#111"><img src="/_blob/8a4d1dbcdbcfbadb3422c74c40e6947d" alt="A divine beast in ink and ice" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block"></div>
</div>
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:16px;border-top:1px solid #111111;padding-top:18px"><h3 class="serif" style="margin:0;font-size:52px;line-height:1">Ask Me in <span class="it" style="color:#8e8c81">Ten Years</span></h3><span class="mono" style="font-size:13px">70 world boards · 41 chapter plates · a playable island</span></div>
<p style="margin:0;font-size:17px;line-height:1.55;max-width:760px">Book Two of my Amity Trilogy, a literary fantasy: a sealed island, five divine beasts and a Stonekeeper learning to stop reading ahead. I built the world alongside the manuscript, with the beasts drawn in ink and the civilizations in paint.</p>
</a>
'''


def patch(p):
    s = open(p).read()
    if 'Case-yf.dc.html' in s:
        print('already patched', p); return
    a = s.index('    const clients = [\n') + len('    const clients = [\n')
    b = s.index('    ];', a)
    body = s[a:b]
    body = re.sub(r"n: '(\d\d)'", lambda m: f"n: '{int(m.group(1)) + 1:02d}'", body)
    body = body.replace("tag: 'AI KEYNOTE', title: 'Public.com', stat: 'AI Keynote · 2024'", "tag: 'MOTION & BRAND', title: 'Public.com', stat: 'Ad system · AI launches'")
    body = body.replace("role: 'Designer, Editor', desc: 'A motion language for AI, where clarity becomes conviction: the Agentic Brokerage keynote film.'",
                        "role: 'Senior Brand & Motion Designer', desc: 'Motion built into the brand, then its AI launches: ad templates, a growth channel and the Agentic Brokerage keynote film.'")
    assert 'Ad system · AI launches' in body and 'Senior Brand & Motion Designer' in body
    s = s[:a] + YF + body + s[b:]
    s = s.replace("const CAT = { 'Case-cbs.dc.html': 'broadcast',", "const CAT = { 'Case-yf.dc.html': 'broadcast', 'Case-cbs.dc.html': 'broadcast',", 1)
    s = s.replace('<sc-for list="{{ clients }}" as="c" hint-placeholder-count="9">', '<sc-for list="{{ clients }}" as="c" hint-placeholder-count="10">', 1)
    # lab index
    k = s.index("      ['11', 'Untitled (I–VIII)'")
    k = s.index('\n', k) + 1
    s = s[:k] + LAB_NEW + s[k:]
    s = s.replace('<sc-for list="{{ lab }}" as="p" hint-placeholder-count="11">', '<sc-for list="{{ lab }}" as="p" hint-placeholder-count="13">', 1)
    s = s.replace('Eleven shaders, toys and tools, built by talking to a machine.', 'Thirteen shaders, toys, tools and worlds, built by talking to a machine.', 1)
    s = s.replace('11 comps · hover to preview · click to open', '13 comps · hover to preview · click to open', 1)
    # Amity feature, after the two featured lab cards
    m = s.index('<div class="reveal" style="display:flex;flex-direction:column;gap:20px;margin-top:40px">\n<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:16px"><h3 class="serif" style="margin:0;font-size:48px;line-height:1">Index, <span class="it">every piece</span>')
    s = s[:m] + AMITY.strip() + '\n\n' + s[m:]
    hero_old = 'Michael Leng is a senior brand &amp; motion designer with over a decade of broadcast, social and digital motion systems, now carried all the way through to working code.'
    assert hero_old in s
    s = s.replace(hero_old, 'Jenseits is a Brooklyn motion and creative-technology studio, founded and led by Michael Leng, a senior brand &amp; motion designer with over a decade of broadcast, social and digital motion systems, now carried all the way through to working code.', 1)
    for t in ('Case-yf.dc.html', 'Space Type Generator', 'Ask Me in <span', "n: '10', tag: 'AI PLATFORM'", 'Thirteen shaders'):
        assert t in s, t
    r = s.index("    const record = [\n") + len("    const record = [\n")
    s = s[:r] + "      ['Yahoo Finance', 'Senior Designer', 'On-air graphics · Monocolor charts · GTA VI kit'],\n" + s[r:]
    s = s.replace("      ['Public.com', 'Senior Brand & Motion Designer', 'Agentic Brokerage AI keynote film'],", "      ['Public.com', 'Senior Brand & Motion Designer', 'Ad system · AI launches · keynote film'],", 1)
    s = s.replace('<sc-for list="{{ record }}" as="r" hint-placeholder-count="5">', '<sc-for list="{{ record }}" as="r" hint-placeholder-count="7">', 1)
    open(p, 'w').write(s)
    print('patched', p)


for p in sys.argv[1:]:
    patch(p)


def patch_marquee(p):
    """Swap the 'Seen on & made at' text crawl for the logo set (heights from the clientWall data)."""
    s = open(p).read()
    a = s.index('<div class="marq"'); a = s.index('>', a) + 1
    b = s.index('</div>', a)
    if '<img' in s[a:b]:
        print('marquee already logos'); return
    rows = re.findall(r"\['([^']+)', '([0-9a-f]{32}|)', (\d+)\]", s[s.index('const clientWall = ['):s.index('].map(([name, id, h])')])
    assert len(rows) == 24, len(rows)
    def item(n, i, h, hide):
        ah = ' aria-hidden="true"' if hide else ''
        if not i:
            return f'<span{ah} style="flex-shrink:0;font-size:24px;font-weight:600;letter-spacing:-0.02em">{n}</span>'
        alt = '' if hide else n
        return f'<img{ah} src="/_blob/{i}" alt="{alt}" loading="lazy" style="display:block;flex-shrink:0;height:{round(int(h) * 0.82)}px;width:auto">'
    seq = ''.join(item(n, i, h, False) for n, i, h in rows) + ''.join(item(n, i, h, True) for n, i, h in rows)
    s = s[:a] + '\n' + seq + '\n' + s[b:]
    s = s.replace('<div class="marq" style="display:flex;width:max-content;gap:80px;padding-left:80px;font-size:24px;',
                  '<div class="marq" style="animation-duration:70s;display:flex;align-items:center;width:max-content;gap:72px;padding-left:72px;font-size:24px;', 1)
    assert 'align-items:center;width:max-content;gap:72px' in s
    open(p, 'w').write(s)
    print('marquee patched', p)


for p in sys.argv[1:]:
    patch_marquee(p)
