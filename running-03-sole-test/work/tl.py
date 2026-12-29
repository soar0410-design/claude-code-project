import wave
S=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/'
D=[]
for i in range(1,15):
    w=wave.open(S+f'vo/{i:02d}.wav');D.append(w.getnframes()/w.getframerate())
pad=[.12]*14;pad[1]=.65;pad[6]=.55;pad[10]=.25;pad[12]=.45;pad[13]=1.7
lead=[.05]*14;lead[1]=.15;lead[6]=.1
T=[];t=0
for i in range(14):
    n=round((lead[i]+D[i]+pad[i])*30);T.append((t,n));t+=n
N=t                      # 전체 프레임
