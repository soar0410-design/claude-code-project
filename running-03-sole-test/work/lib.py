import numpy as np, math
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
S=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/'
W,H=1080,1920
def F(n,s): return ImageFont.truetype(S+'fonts/'+{'j':'BMJUA.ttf','d':'BMDOHYEON.ttf','e':'Poppins-BoldItalic.ttf'}[n],s)
WHT=(255,255,255);RED=(255,59,48);YEL=(255,214,40);NAVY=(14,30,52);BLU=(45,140,255);GRN=(47,190,150)
# 왼쪽 신발을 아래에서 본 모양: 엄지(안쪽)=왼쪽
P=[(0.50,0.0),(0.27,0.03),(0.10,0.12),(0.04,0.25),(0.09,0.40),(0.19,0.53),(0.20,0.66),(0.15,0.80),(0.19,0.93),(0.36,1.0),(0.55,1.0),(0.72,0.93),(0.78,0.80),(0.80,0.66),(0.88,0.50),(0.96,0.34),(0.93,0.18),(0.76,0.05)]
def spl(p,n=16):
    o=[];N=len(p)
    for i in range(N):
        a,b,c,d=[np.array(p[(i+k)%N]) for k in(-1,0,1,2)]
        for t in np.linspace(0,1,n,endpoint=False): o.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o
C=spl(P)
SW,SH=460,1120
def mask(inset=0):
    m=Image.new('L',(SW+80,SH+80));ImageDraw.Draw(m).polygon([(40+x*SW,40+y*SH) for x,y in C],fill=255)
    return m.filter(ImageFilter.MinFilter(inset*2+1)) if inset else m
WEAR={1:[(.17,.24,.17,.17),(.27,.82,.10,.11)],2:[(.86,.30,.11,.20),(.76,.70,.09,.26)],3:[(.50,.24,.30,.10),(.67,.92,.10,.05)]}
def sole(kind=0,glow=1.0):
    m=mask();mi=mask(9);sz=m.size
    im=Image.new('RGBA',sz);im.paste((38,48,66,255),(0,0),m)
    base=Image.new('RGB',sz,(236,238,240));d=ImageDraw.Draw(base)
    for y in range(20,sz[1],46):           # 물결 무늬 고무
        pts=[(x,y+13*math.sin(x/26)) for x in range(0,sz[0],6)]
        d.line(pts,fill=(172,180,190),width=15);d.line([(a,b+7) for a,b in pts],fill=(140,149,161),width=3)
    d.rectangle([0,40+.50*SH,sz[0],40+.63*SH],fill=(120,190,196))
    d.line([(sz[0]*.46,40+.06*SH),(sz[0]*.44,40+.95*SH)],fill=(104,114,128),width=7)
    if kind:
        w=Image.new('L',sz);dw=ImageDraw.Draw(w)
        for cx,cy,rx,ry in WEAR[kind]:
            x,y=40+cx*SW,40+cy*SH;dw.ellipse([x-rx*SW,y-ry*SH if ry>.12 and kind!=1 else y-ry*SH*.8,x+rx*SW,y+ry*SH*.8],fill=255)
        w=w.filter(ImageFilter.GaussianBlur(11))
        base=Image.composite(Image.new('RGB',sz,(206,201,194)),base,w)   # 무늬가 닳아 없어짐
        col=(255,62,48) if kind<3 else (47,190,150)
        base=Image.composite(Image.new('RGB',sz,col),base,w.point(lambda v:int(v*.62*glow)))
    im.paste(base,(0,0),mi);return im
def upper():
    m=ImageChops.offset(mask(),0).transpose(0);mi=mask(16).transpose(0);sz=m.size
    im=Image.new('RGBA',sz);im.paste((240,242,245,255),(0,0),m);b=Image.new('RGB',sz,(27,150,150));d=ImageDraw.Draw(b)
    cx=sz[0]*.5
    d.ellipse([cx-120,40+.58*SH,cx+120,40+.95*SH],fill=(20,38,64));d.ellipse([cx-88,40+.62*SH,cx+88,40+.92*SH],fill=(12,22,40))
    d.rounded_rectangle([cx-72,40+.25*SH,cx+72,40+.66*SH],50,fill=(20,112,116))
    for i in range(6):
        y=40+(.30+i*.055)*SH;d.line([(cx-86,y),(cx+86,y+26)],fill=WHT,width=15);d.line([(cx+86,y),(cx-86,y+26)],fill=(222,228,234),width=13)
    d.arc([cx-190,40+.02*SH,cx+190,40+.32*SH],190,350,fill=(20,112,116),width=9)
    im.paste(b,(0,0),mi);return im
def put(bg,o,cx,cy,s=1,rot=0,sx=1,shadow=True):
    o=o.resize((max(2,int(o.width*s*abs(sx))),int(o.height*s)),Image.LANCZOS)
    if rot:o=o.rotate(rot,Image.BICUBIC,expand=True)
    x,y=int(cx-o.width/2),int(cy-o.height/2)
    if shadow:
        a=Image.new('L',bg.size);a.paste(o.split()[3],(x+14,y+26));a=a.filter(ImageFilter.GaussianBlur(20)).point(lambda v:int(v*.42))
        bg.paste(Image.new('RGB',bg.size,(0,0,0)),(0,0),a)
    bg.paste(o,(x,y),o)
def cap(im,segs,en,y,s=100,scale=1):
    s=int(s*scale)
    while sum(F('j',s).getlength(t) for t,_ in segs)>990:s-=2
    f=F('j',s);x=(W-sum(f.getlength(t) for t,_ in segs))/2;d=ImageDraw.Draw(im)
    for t,c in segs:
        d.text((x,y),t,font=f,fill=c,stroke_width=max(5,s//10),stroke_fill=(0,0,0),anchor='lm');x+=f.getlength(t)
    if en:d.text((W/2,y+s*.95),en,font=F('e',44),fill=YEL,stroke_width=5,stroke_fill=(0,0,0),anchor='mm')
def stk(im,t,x,y,s=110,c=BLU,rot=8):
    f=F('j',s);w=int(f.getlength(t))+60;o=Image.new('RGBA',(w,s+70));ImageDraw.Draw(o).text((w/2,(s+70)/2),t,font=f,fill=c,stroke_width=11,stroke_fill=WHT,anchor='mm')
    put(im,o,x,y,rot=rot)
def cream():
    im=Image.new('RGB',(W,H),(246,241,230));return im
def navy():
    y,x=np.mgrid[0:H,0:W];r=np.hypot((x-540)/900,(y-800)/1200)[...,None];k=np.clip(1-r,0,1)
    return Image.fromarray((np.array([10,22,44])+k*np.array([20,42,66])).astype('uint8'))
def person(n):
    im=Image.open(S+f'work/f_{n}.png').convert('RGB');top=575
    im.paste(im.crop((0,top,1080,top+80)).transpose(Image.FLIP_TOP_BOTTOM),(0,top-80))
    return im.crop((200,498,1000,1920)).resize((W,H),Image.LANCZOS)
def anat(i=80):
    im=Image.new('RGB',(W,H),NAVY);im.paste(Image.open(S+f'a3d/{i:03d}.png'),(0,250));return im

PRESS={1:[(.84,.27,.11,.17),(.66,.84,.10,.12)],2:[(.20,.22,.14,.16),(.30,.84,.10,.12)],3:[(.50,.24,.24,.13),(.47,.88,.17,.09)]}
def sole_press(k,a=1.0):
    im=sole(0);sz=im.size;w=Image.new('L',sz);d=ImageDraw.Draw(w)
    for cx,cy,rx,ry in PRESS[k]:
        x,y=40+cx*SW,40+cy*SH;d.ellipse([x-rx*SW,y-ry*SH*.8,x+rx*SW,y+ry*SH*.8],fill=255)
    w=w.filter(ImageFilter.GaussianBlur(9));o=im.copy();o.paste((255,196,0,255),(0,0),w.point(lambda v:int(v*.9*a)));o.putalpha(im.split()[3]);return o
def ank(k,w=640):
    a=Image.open(S+f'ank/{int(round(k*20)):+03d}.png');x=(1080-w)//2;return a.crop((x,0,x+w,1000))
def darr(d,x,y0,y1,c=YEL,w=30):
    d.line([(x,y0),(x,y1-50)],fill=c,width=w);d.polygon([(x-52,y1-56),(x+52,y1-56),(x,y1)],fill=c)
def harr(d,x0,x1,y,c=RED,w=24):
    s=1 if x1>x0 else -1;d.line([(x0,y),(x1-s*42,y)],fill=c,width=w);d.polygon([(x1-s*46,y-44),(x1-s*46,y+44),(x1,y)],fill=c)
CR='BodyParts3D, DBCLS, CC BY 4.0 (modified)'
def duo(soleim,k):
    im=Image.new('RGB',(W,H),NAVY);im.paste(ank(k),(440,290));put(im,soleim,240,800,.72,shadow=False)
    ImageDraw.Draw(im).text((1050,1290),CR,font=F('e',22),fill=(170,182,198),anchor='rm');return im
def badge(im,n,c):
    o=Image.new('RGBA',(150,150));q=ImageDraw.Draw(o);q.ellipse([3,3,147,147],fill=c);q.text((75,75),str(n),font=F('d',96),fill=WHT,anchor='mm');put(im,o,540,190)
