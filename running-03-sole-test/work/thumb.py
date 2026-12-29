import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
def thumb(fr,out):
    z=1.35;im=Image.open(S+f'pq/{fr:03d}.png').convert('RGB');w,h=W/z,H/z;x=560-w/2;y=300
    im=im.resize((W,H),Image.LANCZOS,box=(x,y,x+w,y+h))
    # 아래쪽 네이비로 깔기
    g=np.clip((np.arange(H)-760)/420,0,1)**1.1*.88;a=np.array(im).astype(float);a=a*(1-g[:,None,None])+np.array([10,24,56])*g[:,None,None];im=Image.fromarray(a.astype('uint8'))
    put(im,sole(1,1),845,1485,.33,rot=14);put(im,upper(),235,1485,.33,rot=-14)
    d=ImageDraw.Draw(im)
    for t,y,s,c in(('밑창 보면',985,190,WHT),('내 발이 보인다',1185,166,YEL)):
        f=F('d',s)
        while f.getlength(t)>960:s-=2;f=F('d',s)
        d.text((540,y+9),t,font=f,fill=(4,10,28),stroke_width=20,stroke_fill=(4,10,28),anchor='mm');d.text((540,y),t,font=f,fill=c,stroke_width=14,stroke_fill=(13,33,84),anchor='mm')
    d.line([(400,1485),(660,1485)],fill=YEL,width=20);d.polygon([(700,1485),(640,1442),(640,1528)],fill=YEL)
    im.save(out,quality=95);return im
if __name__=='__main__':
    im=thumb(int(sys.argv[1]),S+'output/러닝3편_썸네일.jpg')
    o=Image.new('RGB',(1500,960));o.paste(im.resize((540,960)),(0,0));o.paste(im.crop((0,240,1080,1680)).resize((360,480)),(560,0))
    for i,k in enumerate((31,38,41,44,76,186)):
        j=Image.open(S+f'pq/{k:03d}.png').convert('RGB');b=np.array(j)[400:800,420:700].astype(int).sum(2)<150;y0=400+next(q for q,v in enumerate(b.sum(1)) if v>40)
        c=j.crop((430,y0+60,650,y0+190)).resize((440,260),Image.LANCZOS);ImageDraw.Draw(c).text((5,5),str(k),fill='red');o.paste(c,(560+i%2*460,490+i//2*160) if i<0 else (940+0*i,0+i*160))
    o.save(S+'work/thumbchk.jpg',quality=92)
