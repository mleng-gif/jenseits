import re, sys, math, json
IDS = {'Beech-Nut':'ec0ba398f9aac83e8b3c50d59ca93a1d','The Belmont Stakes':'ed8cd9e1fd023f97c034532a2632148e','CareerBuilder':'d8176a2642a5b0c1a727357f8c49b4ec','Cash App':'3b07c515788885c4a940c7bd5652c3eb','CBS Sports':'14442a02216f9f37a25538fa7af3bb19','Fubo TV':'511a857aa4c1a8f0f9e4fe85a721482f','Google':'857548a3a7ff2208c856793ed5546b3c','Hulu':'a7902c47456a5a7576bc236623a176ea','Infor':'8bee2bf5fc4f59e35c6352d0af3798f3','Intuit':'4dc9ac5a30248b307b931b0f256d06ee','Marvel Entertainment':'6cffd563d8ab7df7658957d7131968cf','New York Jets':'5deccb161ecc6c32d10ce626d7c73ffa','PBS':'baa94531bbce6493cb1f07e1afdfec50','Public.com':'8546d5ccb978b525eb820b90490563e5','SC Johnson':'a360d322035510603c33d1a3be695532','SEI':'7f9ab4af29b7d90c5370f5066fc1656a','T-Mobile':'66852f31aa817ee7d2417638b619a716','The MAX, Mississippi':'ba337809de94f954dbbca4ec3550e164','Tishman Speyer':'edb28036b534e5c47b16fdd4d6c43458','Trulia':'64bdf233d82ce02b7093f7188a2d2507','UnitedHealthcare':'2b271f36da52e8ac21167a6ae4322599','Verneek':'284d070cb18e953989b9262cdd419990','WGN':'a31bf62f1099f9b86f2902c434fedc6d','Kinky Boots':'a367013f2a1eedebedba5b9b551014a1','Yahoo':'e0580595ba964d2094c8c14417377152','Fox':'5959116518b00a896f0095b1ab4551a8'}
FILE = {'Beech-Nut':'beech-nut','The Belmont Stakes':'belmont','CareerBuilder':'careerbuilder','Cash App':'cash-app','CBS Sports':'cbs-sports','Fubo TV':'fubo','Google':'google','Hulu':'hulu','Infor':'infor','Intuit':'intuit','Marvel Entertainment':'marvel','New York Jets':'ny-jets','PBS':'pbs','Public.com':'public','SC Johnson':'sc-johnson','SEI':'sei','T-Mobile':'t-mobile','The MAX, Mississippi':'the-max','Tishman Speyer':'tishman-speyer','Trulia':'trulia','UnitedHealthcare':'unitedhealthcare','Verneek':'verneek','WGN':'wgn','Kinky Boots':'kinky-boots','Yahoo':'yahoo','Fox':'fox'}
DENSE = {'Fox':0.8,'Yahoo':0.92,'Infor':0.68,'SEI':0.74,'Marvel Entertainment':0.9,'New York Jets':0.92,'Tishman Speyer':1.3,'The MAX, Mississippi':1.2,'CareerBuilder':1.1}
ORDER = ['CBS Sports','Yahoo','Fox','Google','Hulu','Marvel Entertainment','T-Mobile','Cash App','Intuit','Public.com','Fubo TV','PBS','New York Jets','The Belmont Stakes','Tishman Speyer','SC Johnson','UnitedHealthcare','Trulia','WGN','CareerBuilder','Verneek','Kinky Boots','Beech-Nut','SEI','Infor','The MAX, Mississippi']
def size(name, A=3400, hmax=46, hmin=15, wmax=150):
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', open(f'/home/claude/logos/render2/{FILE[name]}.svg').read())
    ar = float(vb.group(1))/float(vb.group(2))
    h = math.sqrt(A/ar) * DENSE.get(name,1)
    h = max(hmin, min(hmax, h))
    if h*ar > wmax: h = wmax/ar
    return round(h)
TXT = "'Inter Tight','Helvetica Neue',Helvetica,Arial,sans-serif"
def patch_main(p):
    s = open(p).read()
    a = s.index('const clientWall = ['); b = s.index('});', a) + 3
    rows = []
    for n in ORDER:
        if n in IDS: rows.append(f"['{n}', '{IDS[n]}', {size(n)}]")
        else: rows.append(f"['{n}', '', 0]")
    new = ("const clientWall = [\n      " + ",\n      ".join(rows) + "\n    ].map(([name, id, h]) => ({ name, logo: !!id, text: !id, src: id ? B + id : '', h: h + 'px' }));")
    s = s[:a] + new + s[b:]
    old_tpl = re.search(r'<span class="cw" style="[^"]*">\{\{ w\.name \}\}</span>', s).group(0)
    tpl = ('<span class="cw" style="display:flex;align-items:center;justify-content:center;min-height:104px;padding:0 22px;border-right:1px solid #111111;border-bottom:1px solid #111111">'
           '<sc-if value="{{ w.logo }}" hint-placeholder-val="{{ true }}"><img src="{{ w.src }}" alt="{{ w.name }}" title="{{ w.name }}" loading="lazy" style="display:block;height:{{ w.h }};width:auto;max-width:100%"></sc-if>'
           f'<sc-if value="{{{{ w.text }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="font-family:{TXT};font-size:22px;font-weight:600;letter-spacing:-0.02em;line-height:1">{{{{ w.name }}}}</span></sc-if></span>')
    s = s.replace(old_tpl, tpl)
    s = s.replace('.cw:hover{background:#111111;color:#ffffff}', '.cw:hover{background:#111111;color:#ffffff}.cw img{transition:filter .3s}.cw:hover img{filter:invert(1)}')
    assert '.cw:hover img' in s and 'w.src' in s
    open(p,'w').write(s)
def patch_studio(p):
    s = open(p).read()
    i = s.index('>CBS Sports</span>', s.index('Seen on')); a = s.rfind('<div class="reveal" style="display:flex;flex-wrap:wrap;gap:22px 44px;align-items:baseline">', 0, i)
    assert 0 < a < i and s.index('Seen on') < a, 'client list not found'
    b = s.index('</div>', i)
    items = []
    for n in ORDER:
        if n in IDS:
            items.append(f'<img src="/_blob/{IDS[n]}" alt="{n}" title="{n}" loading="lazy" style="display:block;height:{round(size(n)*0.9)}px;width:auto">')
        else:
            items.append(f'<span style="font-family:{TXT.replace(chr(39),"")};font-size:20px;font-weight:600;letter-spacing:-0.02em;color:#111111">{n}</span>')
    new = '<div class="reveal" style="display:flex;flex-wrap:wrap;gap:36px 52px;align-items:center">' + ''.join(items)
    s = s[:a] + new + s[b:]
    open(p,'w').write(s)
for d in sys.argv[1:]:
    patch_main(d + '/Main.dc.html'); patch_studio(d + '/Studio.dc.html'); print('patched', d)
print(json.dumps({n: size(n) for n in IDS}))
