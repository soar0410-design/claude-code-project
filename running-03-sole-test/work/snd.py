import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from tl import *;import numpy as np,wave
R=48000;rng=np.random.default_rng(3);n=int(N/30*R);V=np.zeros(n);X=np.zeros(n)
def add(B,s,t,g=1):
    i=int(t*R);m=min(len(s),n-i)
    if m>0:B[i:i+m]+=s[:m]*g
def tt(d):return np.arange(int(d*R))/R
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
def boom():t=tt(.35);return np.sin(2*np.pi*(55*t+9*(1-np.exp(-t*18))))*np.exp(-t*11)
def whoosh(d=.35):t=tt(d);w=rng.normal(0,1,len(t));return (lp(w,9)-lp(w,60))*np.sin(np.pi*t/d)**2*1.4
def pop():t=tt(.09);return np.sin(2*np.pi*(420*t+1800*t*t))*np.exp(-t*45)
def tick():t=tt(.03);return np.sin(2*np.pi*2100*t)*np.exp(-t*160)
def bell(f=1320):t=tt(.8);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.01*t)+.25*np.sin(2*np.pi*f*3.02*t))*np.exp(-t*6)*.6
def slide(a,b,d=.4):t=tt(d);return np.sin(2*np.pi*(a*t+(b-a)*t*t/2/d))*np.sin(np.pi*t/d)**.7
def press():t=tt(.28);return np.sin(2*np.pi*(150*t-180*t*t))*np.exp(-t*9)
def boing():t=tt(.45);return np.sin(2*np.pi*260*t+5*np.sin(2*np.pi*9*t))*np.exp(-t*6)
def shim():return sum(np.pad(bell(f)*.4,(int(i*.06*R),int((4-i)*.06*R))) for i,f in enumerate((1568,1976,2349,3136)))
for i in range(14):
    w=wave.open(S+f'vo/{i+1:02d}.wav');a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
    a=a/ (np.sqrt((a[abs(a)>.02]**2).mean())+1e-9)*.13
    f=int(.012*R);a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f);add(V,a,T[i][0]/30+lead[i])
s=lambda k:T[k-1][0]/30
E=[(boing(),s(1)+.05,.30),(whoosh(.3),s(2),.5),(boom(),s(2)+.2,.9),(whoosh(.55),s(2)+.5,.6),(boom(),s(2)+1.1,.8),
(pop(),s(3)+.02,.4),(pop(),s(3)+.75,.4),(bell(1568),s(3)+1.75,.35),
(pop(),s(4),.4),(slide(520,190),s(4)+1.25,.28),(pop(),s(5),.4),(slide(230,480),s(5)+1.3,.28),(pop(),s(6),.4),(bell(1175),s(6)+.8,.32),
(tick(),s(7),.6),(tick(),s(7)+.12,.6),(tick(),s(7)+.24,.6),(boom(),s(7)+.4,.6),(whoosh(.3),s(8)-.1,.5),
(tick(),s(9),.5),(bell(1760),s(9)+1.15,.22),(press(),s(9)+2.45,.8),(tick(),s(10),.5),(press(),s(10)+1.15,.8),(tick(),s(11),.5),(press(),s(11)+.9,.8),
(whoosh(.3),s(12)-.1,.5),(tick(),s(12)+.93,.5),(bell(988),s(12)+1.95,.35),(shim(),s(13),.35),(whoosh(.35),s(14)-.12,.45),(pop(),s(14)+.05,.4),(bell(1318),s(14)+1.2,.3),(boing(),s(14)+2.9,.22)]
for a,t,g in E:add(X,a,t,g*.33)
env=lp(abs(V),4800);X*=1-.45*np.clip(env/.05,0,1)
m=np.clip(V+X,-.98,.98);w=wave.open(S+'work/a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((m*32767).astype('<i2').tobytes());print('ok',len(m)/R)
