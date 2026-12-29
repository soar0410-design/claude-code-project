import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *;from tl import *;import subprocess
from functools import lru_cache;from multiprocessing import Pool
def pop(t,d=.17):
    k=min(1,max(0,t/d));return .6+.4*k+.14*math.sin(math.pi*k)
E_=lambda x:(lambda k:k*k*(3-2*k))(min(1,max(0,x)))
@lru_cache(40)
def pf(k,i):return Image.open(S+f'{k}/{i:03d}.png').convert('RGB')
@lru_cache(64)
def so(k,g):return sole(k,g/8)
@lru_cache(64)
def sp(k,g):return sole_press(k,g/8)
UP=upper();NV=navy()
q8=lambda v:int(round(v*8))
NS=len(__import__('glob').glob(S+'ps/*'));NF=len(__import__('glob').glob(S+'pq/*'))
def side(f):return pf('ps',min(NS,max(1,int(round(f))+1)))
def front(f):return pf('pq',min(NF,max(1,int(round(f))+1)))
def zoom(im,z,cx=540,cy=900):
    if z<=1.001:return im.copy()
    w,h=W/z,H/z;x=min(max(cx-w/2,0),W-w);y=min(max(cy-h/2,0),H-h);return im.resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h))
def ring(d,x,y,r,c,w=11):d.ellipse([x-r,y-r,x+r,y+r],outline=c,width=w)
def sc1(u,L):
    im=zoom(side(u*37),1+.05*E_(u/L));cap(im,[('뛰기 전에 ',WHT),('발목',RED),(' 꾹',WHT)],'Lock your ankles before you run',1180,scale=pop(u) if u>.0 else 1);stk(im,'시원~',850,330,rot=8+3*math.sin(u*7));return im
def sc2(u,L):
    im=NV.copy();e=E_((u-.5)/.6);c=math.cos(3*math.pi*e);dr=min(1,u/.2);y=-700+1420*dr-40*math.sin(math.pi*min(1,max(0,(u-.2)/.2)))
    s=.88+.16*math.sin(math.pi*min(1,max(0,(u-1.1)/.25)))
    g=8 if u<1.1 else q8(.55+.45*abs(math.sin((u-1.1)*6)))
    put(im,UP if c>=0 else so(1,g),540,y,s,rot=-6*e,sx=max(.03,abs(c)))
    if u<.62:cap(im,[('잠깐,',WHT)],'Wait',1420,130,scale=pop(u-.12))
    else:cap(im,[('신발 뒤집어',RED),('보세요',WHT)],'Flip your shoe over',1420,116,scale=pop(u-.62))
    return im
def sc3(u,L):
    im=NV.copy();put(im,so(0,8),540,620,.86*(1+.03*u/L))
    cap(im,[('3개월 신은',WHT)],None,1230,92,scale=pop(u-.02))
    if u>.75:cap(im,[('러닝화 ',WHT),('밑창',RED),('만 보면',WHT)],None,1360,92,scale=pop(u-.75))
    if u>1.75:cap(im,[('내 발이 보여요',YEL)],'Your sole shows how your foot lands',1500,104,scale=pop(u-1.75))
    return im
def wear(K,u,L,a,b,en,t2):
    sg={1:1,2:-1,3:0}[K];im=duo(so(K,q8(.6+.4*abs(math.sin(u*4)))),sg*E_((u-t2+.15)/.6));badge(im,K,GRN if K==3 else RED);d=ImageDraw.Draw(im)
    if u>t2-.1 and K<3:
        o=18*math.sin(u*9);harr(d,*((1000+o,850+o) if K==1 else (520-o,650-o)),800)
    if K==3 and u>t2-.1:d.line([(694,330),(694,330+460*E_((u-t2+.1)/.35))],fill=GRN,width=12)
    if u<t2:cap(im,[(a,WHT)],None,1430,scale=pop(u))
    else:cap(im,[(a+' ',WHT),(b,GRN if K==3 else RED)],en,1430,scale=pop(u-t2))
    return im
def sc7(u,L):
    im=NV.copy();d=ImageDraw.Draw(im)
    for i in(1,2,3):
        if u<(i-1)*.12:continue
        x=[190,540,890][i-1];d.rounded_rectangle([x-160,430,x+160,1050],36,fill=(246,241,230));put(im,so(i,8),x,740,.5,shadow=False);d.text((x,1115),['1 안쪽','2 바깥쪽','3 보통'][i-1],font=F('j',62),fill=YEL,anchor='mm')
    cap(im,[('나는 ',WHT),('몇 번?',RED)],'Which one are you?',1400,116,scale=pop(u));return im
def foot(im,u):  # 앞발 강조 화살표
    d=ImageDraw.Draw(im);q=26*abs(math.sin(u*5));darr(d,270,1500+q,1740+q)
def sc8(u,L):
    im=front(6+u*36).copy();foot(im,u);cap(im,[('런지할 때 ',WHT),('누르는 곳',RED),('이 달라요',WHT)],'Where you press is different',1130,scale=pop(u));return im
def press(K,u,L,rows,t):
    sg={1:1,2:-1,3:0}[K];k=sg*(1-E_((u-t[-1])/.65));im=duo(sp(K,q8(.55+.45*abs(math.sin(u*5)))),k);badge(im,K,GRN if K==3 else RED);d=ImageDraw.Draw(im)
    if u>t[-1]-.15:
        q=28*abs(math.sin(u*5));darr(d,{1:925,2:580,3:766}[K],730+q,980+q)
    if K==1 and u>t[1]:
        r=62+8*abs(math.sin(u*6));ring(d,154,480,r,GRN);ring(d,665+int(-22*max(k,0)),1125,r,GRN)
    for (segs,en,y,s),tt in zip(rows,t):
        if u>=tt:cap(im,segs,en,y,s,scale=pop(u-tt))
    return im
def sc9(u,L):return press(1,u,L,[([('안으로 무너지면',WHT)],None,1380,84),([('엄지는 ',WHT),('떼지 말고',GRN)],None,1500,88),([('발 바깥쪽',YEL),(' 더 꾹',WHT)],'Big toe down, press the outer side',1630,116)],[0,1.15,2.45])
def sc10(u,L):return press(2,u,L,[([('밖으로 쏠리면',WHT)],None,1400,88),([('발 안쪽',YEL),(' 더 꾹',WHT)],'Rolls out? Press the inner side',1530,120)],[0,1.15])
def sc11(u,L):return press(3,u,L,[([('보통이면',WHT)],None,1400,88),([('발 중앙',YEL),(' 꾹',WHT)],'Neutral? Press the center',1530,120)],[0,.9])
def sc12(u,L):
    im=zoom(front(NF-1-(L-u)*31),1+.06*E_(u/L),540,1000);foot(im,u) if u<1 else None
    cap(im,[('그대로 누르고',WHT)],None,1010,84,scale=pop(u))
    if u>.93:cap(im,[('무릎은 ',WHT),('정면',YEL)],None,1130,84,scale=pop(u-.93))
    if u>1.95:cap(im,[('10번씩 3세트',RED)],'10 reps each side, 3 sets',1260,108,scale=pop(u-1.95))
    return im
AN=anat()
def sc13(u,L):
    im=zoom(AN,1+.07*E_(u/L),540,900);d=ImageDraw.Draw(im);d.text((1050,1545),CR,font=F('e',24),fill=(170,182,198),anchor='rm')
    if u>.25:
        for t,x,y,ax,ay in(('뒤정강근',540,330,762,600),('긴종아리근',190,330,240,560)):
            f=F('j',50);l=f.getlength(t)/2+24;d.line([(x,y),(ax,ay)],fill=YEL,width=6);d.rounded_rectangle([x-l,y-42,x+l,y+42],18,fill=(225,45,40));d.text((x,y),t,font=f,fill=WHT,anchor='mm')
    cap(im,[('발목 잡는 ',WHT),('근육',RED),('이 일해요',WHT)],'These muscles steady your ankle',1660,scale=pop(u));return im
def sc14(u,L):
    im=zoom(side(NS-1-(L-u)*NS/L),1)
    if u>.1:stk(im,'시원~',850,330,rot=8+3*math.sin(u*7))
    if u<1.2:cap(im,[('팔로우 ',RED),('먼저 하시고',WHT)],'Follow first',1130,scale=pop(u))
    else:cap(im,[('댓글에 ',WHT),("'러닝'",RED)],'Then leave a comment',1130,112,scale=pop(u-1.2))
    d=ImageDraw.Draw(im);d.text((540,1500),'통증이 2주 넘게 가시면 진료 받아보세요',font=F('j',50),fill=WHT,stroke_width=5,stroke_fill=(0,0,0),anchor='mm');d.text((540,1566),'See a doctor if pain lasts 2+ weeks',font=F('e',36),fill=YEL,stroke_width=4,stroke_fill=(0,0,0),anchor='mm');return im
SC=[sc1,sc2,sc3,lambda u,L:wear(1,u,L,'엄지 쪽 닳으면','안으로 무너짐','Inner wear, ankle rolls in',1.3),lambda u,L:wear(2,u,L,'바깥이 닳으면','밖으로 쏠림','Outer wear, ankle rolls out',1.35),lambda u,L:wear(3,u,L,'고르게 닳으면','보통','Even wear, neutral',.85),sc7,sc8,sc9,sc10,sc11,sc12,sc13,sc14]
def raw(i):
    for k,(a,n) in enumerate(T):
        if a<=i<a+n:return SC[k]((i-a)/30,n/30)
def fr(i):
    im=raw(i);r=i-(N-10)
    if r>=0:im=Image.blend(im,raw(0),E_((r+1)/11))   # 루프
    return im.tobytes()
if __name__=='__main__':
    if len(sys.argv)>1:
        ims=[raw(a+int(n*f)) for a,n in T for f in(.45,.92)]
        o=Image.new('RGB',(10*216,3*384))
        for j,m in enumerate(ims):o.paste(m.resize((216,384),Image.LANCZOS),(j%10*216,j//10*384))
        o.save(S+'work/con.png');print(N/30,[(a/30,n/30) for a,n in T]);sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',S+'work/v.mp4'],stdin=subprocess.PIPE)
    with Pool() as P:
        for b in P.imap(fr,range(N),chunksize=6):p.stdin.write(b)
    p.stdin.close();print(p.wait(),N/30)
