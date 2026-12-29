import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *
import subprocess
from multiprocessing import Pool
def pop(t,d=.18):
    k=min(1,max(0,t/d));return .6+.4*k+.14*math.sin(math.pi*k)
E_=lambda x:(lambda k:k*k*(3-2*k))(min(1,max(0,x)))
def fr(i):
    t=i/30;n=0 if t<4.6 else 1;u=t-4.6*n;K=n+1;sg=1 if K==1 else -1
    if u<2.2:   # 닳은 곳 -> 발목이 기운다
        im=duo(sole(K,.6+.4*abs(math.sin(u*5))),sg*E_((u-.5)/.7));badge(im,K,RED);d=ImageDraw.Draw(im)
        if u>.6:
            o=18*math.sin(u*9);harr(d,*((1000+o,850+o) if K==1 else (520-o,650-o)),900-100)
        A,B,e=(('엄지 쪽 닳으면 ','안으로 무너짐','Inner wear, ankle rolls in'),('바깥이 닳으면 ','밖으로 쏠림','Outer wear, ankle rolls out'))[n]
        cap(im,[(A,WHT)]+([(B,RED)] if u>.6 else []),e,1430,scale=pop(u) if u<.6 else pop(u-.6))
    else:       # 반대쪽을 누르면 제자리로
        v=u-2.2;k=sg*(1-E_((v-.45)/.7));im=duo(sole_press(K,.55+.45*abs(math.sin(v*5))),k);badge(im,K,RED);d=ImageDraw.Draw(im)
        q=30*abs(math.sin(v*5));x=925 if K==1 else 580;darr(d,x,730+q,980+q)
        A,B,e=(('안으로 무너지면','발 바깥쪽','Rolls in? Press the outer side'),('밖으로 쏠리면','발 안쪽','Rolls out? Press the inner side'))[n]
        cap(im,[(A,WHT)],None,1400,88,scale=pop(v))
        if v>.4:cap(im,[(B,YEL),(' 더 꾹',WHT)],e,1530,120,scale=pop(v-.4))
    if i in(5,45,75,95,130,185,215,270):im.resize((270,480)).save(S+f'work/d{i:03d}.png')
    return im.tobytes()
if __name__=='__main__':
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',S+'out/러닝3편_발목누르기_맛보기.mp4'],stdin=subprocess.PIPE)
    with Pool() as P:
        for b in P.imap(fr,range(276),chunksize=4):p.stdin.write(b)
    p.stdin.close();p.wait()
