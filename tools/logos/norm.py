import subprocess, sys, os, glob
from PIL import Image, ImageOps
RAW='raw'; OUT='render2'
WHITE_SRC={'belmont','beech-nut','wgn'}
H=480
def load(path):
    name=os.path.splitext(os.path.basename(path))[0]
    if path.endswith('.svg'):
        png=f'{OUT}/{name}.src.png'
        subprocess.run(['rsvg-convert','-h',str(H),'-o',png,path],check=True)
        im=Image.open(png).convert('RGBA')
    else:
        im=Image.open(path).convert('RGBA')
        s=H/im.height; im=im.resize((max(1,round(im.width*s)),H),Image.LANCZOS)
    return name, im
def ink(name, im):
    px=im.load(); w,h=im.size
    m=Image.new('L',(w,h),0); mp=m.load()
    for y in range(h):
        for x in range(w):
            r,g,b,a=px[x,y]
            if a<40: continue
            if name in WHITE_SRC: mp[x,y]=255; continue
            lum=(0.2126*r+0.7152*g+0.0722*b)/255
            if lum<0.82: mp[x,y]=255
    bb=m.getbbox()
    return m.crop(bb) if bb else m
for p in sorted(glob.glob(f'{RAW}/*.svg')+glob.glob(f'{RAW}/*.png')):
    name,im=load(p)
    m=ink(name,im)
    m=ImageOps.expand(m,border=8,fill=0)
    ImageOps.invert(m).convert('1').save(f'{OUT}/{name}.pbm')
    subprocess.run(['potrace','-s','--flat','-t','6','-a','1.0','-O','0.4','-o',f'{OUT}/{name}.svg',f'{OUT}/{name}.pbm'],check=True)
    print(name, m.size)
