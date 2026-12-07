import glob,subprocess,os,sys
from PIL import Image, ImageDraw
d0=sys.argv[1]
files=sorted(glob.glob(d0+'/*.svg'))
cells=[]
for f in files:
    png=f.replace('.svg','.chk.png'); subprocess.run(['rsvg-convert','-h','70','-b','white','-o',png,f],check=True)
    cells.append((os.path.basename(f)[:-4],Image.open(png)))
W=420;Hc=120;cols=4;rows=(len(cells)+cols-1)//cols
sheet=Image.new('RGB',(W*cols,Hc*rows),'white');d=ImageDraw.Draw(sheet)
for i,(n,im) in enumerate(cells):
    x=(i%cols)*W;y=(i//cols)*Hc
    im.thumbnail((W-30,80)); sheet.paste(im,(x+15,y+10)); d.text((x+15,y+98),n,fill='red')
    d.rectangle([x,y,x+W-1,y+Hc-1],outline='#ccc')
sheet.save(sys.argv[2])
