import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *
import subprocess
U,S1,S0=upper(),sole(1),sole(0);P0=person('b');N=navy();n=165
def pop(t,d=.18): 
    k=min(1,max(0,t/d));return .6+.4*k+.14*math.sin(math.pi*k)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',S+'out/러닝3편_후킹_맛보기.mp4'],stdin=subprocess.PIPE)
for i in range(n):
    t=i/30
    if t<1.0:
        im=P0.copy();z=1+.06*t;c=im.crop((int(540-540/z),int(960-960/z),int(540+540/z),int(960+960/z))).resize((W,H),Image.BICUBIC);im=c
        cap(im,[('뛰기 전에 ',WHT),('발목',RED),(' 꾹',WHT)],'Lock your ankles before you run',1130,scale=pop(t));stk(im,'시원~',830,330)
    elif t<3.0:
        u=t-1;im=N.copy()
        e=min(1,max(0,(u-.45)/.55));e=e*e*(3-2*e);a=math.pi*3*e       # 한 바퀴 반 돌아 밑창에서 멈춤
        c=math.cos(a);drop=min(1,u/.22);y=-700+1420*drop+(40*math.sin(math.pi*min(1,max(0,(u-.22)/.2)))*-1)
        s=.88+(.16*math.sin(math.pi*min(1,max(0,(u-1.0)/.25))))
        put(im,U if c>=0 else (S1 if u<1.05 else sole(1,.55+.45*abs(math.sin((u-1)*6)))),540,y,s,rot=-6*e,sx=max(.03,abs(c)))
        if u<.95: cap(im,[('잠깐,',WHT)],'Wait',1420,130,scale=pop(u-.2) if u>.2 else .6)
        else: cap(im,[('신발 뒤집어',RED),('보세요',WHT)],'Flip your shoe over',1420,116,scale=pop(u-.95))
    else:
        u=t-3;im=N.copy();put(im,S0,540,620,.86)
        if u>.05:cap(im,[('3개월 신은',WHT)],None,1230,92,scale=pop(u-.05))
        if u>.65:cap(im,[('러닝화 ',WHT),('밑창',RED),('만 보면',WHT)],None,1360,92,scale=pop(u-.65))
        if u>1.35:cap(im,[('내 발이 보여요',YEL)],'Your sole shows how your foot lands',1500,104,scale=pop(u-1.35))
    p.stdin.write(im.tobytes())
    if i in(10,36,48,53,58,75,115,150):im.resize((270,480)).save(S+f'work/c{i:03d}.png')
p.stdin.close();p.wait()
