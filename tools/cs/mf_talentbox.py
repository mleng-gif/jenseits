"""Replace on-air talent (camera) areas in Market Frames boards with a frosted, labelled schematic box."""
import sys
from PIL import Image, ImageFilter, ImageDraw, ImageFont

SRC = '/home/claude/mf/fr/'
OUT = '/home/claude/mf/out/'
FONT = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
NAVY = (13, 22, 35)
SPONSOR = (1598, 14, 1892, 88)  # opaque sponsor box
TEXT_ZONES = [(14, 16, 300, 84), (1340, 8, 1600, 92)]  # logo + 'Proudly presented by': restore near-white text only

# name: (source, camera rect, graphics rects kept sharp, label anchor)
JOBS = {
    'mf-onair-shoulder': ('d03-005-005.png', (0, 0, 1920, 900), [(1176, 100, 1894, 882)], (588, 470)),
    'mf-onair-movers':   ('d03-006-008.png', (0, 0, 1920, 900), [(26, 102, 1126, 882)], (1520, 470)),
    'mf-onair-bigchart': ('d03-007-009.png', (0, 0, 548, 900), [], (274, 470)),
}


def frost(im, rect):
    reg = im.crop(rect).filter(ImageFilter.GaussianBlur(90))
    reg = Image.blend(reg, Image.new('RGB', reg.size, NAVY), 0.62)
    return reg


def label(d, cx, cy):
    f = ImageFont.truetype(FONT, 22)
    t = 'CAMERA  ·  TALENT'
    w = d.textlength(t, font=f)
    pad = 18
    x0, y0, x1, y1 = cx - w / 2 - pad, cy - 24, cx + w / 2 + pad, cy + 24
    d.rounded_rectangle((x0, y0, x1, y1), radius=24, outline=(255, 255, 255, 90), width=2)
    d.text((cx - w / 2, cy - 13), t, font=f, fill=(255, 255, 255, 200))


for name, (src, cam, keep, (lx, ly)) in JOBS.items():
    orig = Image.open(SRC + src).convert('RGB')
    im = orig.copy()
    im.paste(frost(orig, cam), cam[:2])
    for r in keep + [SPONSOR]:
        im.paste(orig.crop(r), r[:2])
    for r in TEXT_ZONES:
        o = orig.crop(r)
        m = o.point(lambda v: 255 if v > 200 else 0).convert('L')
        # near-white, low-saturation pixels only (text), grown 1px for antialiasing
        px = o.load(); mp = m.load()
        for y in range(o.size[1]):
            for x in range(o.size[0]):
                rr, gg, bb = px[x, y]
                mp[x, y] = 255 if min(rr, gg, bb) > 150 and max(rr, gg, bb) - min(rr, gg, bb) < 40 else 0
        m = m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
        im.paste(o, r[:2], m)
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    label(ImageDraw.Draw(ov), lx, ly)
    im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
    im.save(OUT + name + '.png')
    print(name, im.size)
