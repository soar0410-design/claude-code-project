import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *
R=RED;w=WHT;ps=[]
def add(t,k,im):ps.append((t,k,im))
im=person('b');cap(im,[('뛰기 전에 ',w),('발목',R),(' 꾹',w)],'Lock your ankles before you run',1130);stk(im,'시원~',830,330);add('0~1.5초','핵심 동작 먼저',im)
im=navy();put(im,upper(),330,760,.72,rot=8,sx=.55);put(im,sole(1),760,760,.86,rot=-6);d=ImageDraw.Draw(im)
d.arc([330,150,800,420],200,340,fill=YEL,width=16);d.polygon([(812,345),(738,322),(792,262)],fill=YEL)
cap(im,[('잠깐, ',w),('신발 뒤집어',R),('보세요',w)],'Wait, flip your shoe over',1420,104);add('1.5~3.5초','신발 뒤집기 후킹',im)
im=navy();put(im,sole(0),540,620,.86)
cap(im,[('3개월 신은',w)],None,1230,92);cap(im,[('러닝화 ',w),('밑창',R),('만 보면',w)],None,1360,92);cap(im,[('내 발이 보여요',YEL)],'Your sole shows how your foot lands',1500,104);add('3.5~6초','새 기법 N  조건이 쌓이는 자막',im)
def wear(k,ko,en,lab,c,n):
    im=cream();put(im,sole(k),540,720,1.0);d=ImageDraw.Draw(im)
    for x,t in((140,'안쪽'),(940,'바깥쪽')):d.text((x,720),t,font=F('j',54),fill=(90,98,112),anchor='mm')
    o=Image.new('RGBA',(150,150));q=ImageDraw.Draw(o);q.ellipse([3,3,147,147],fill=c);q.text((75,75),str(n),font=F('d',96),fill=w,anchor='mm');put(im,o,140,300)
    cap(im,ko,en,1450);return im
im=wear(1,[('엄지 쪽이 닳으면 ',w),('안으로 쏠리는 편',R)],'Inner wear, rolls in','',R,1);add('6~8초','밑창 1  안쪽',im)
im=wear(2,[('바깥 전체면 ',w),('밖으로 쏠리는 편',R)],'Outer wear, rolls out','',R,2);add('8~10초','밑창 2  바깥쪽',im)
im=wear(3,[('고르게 닳으면 ',w),('보통',GRN)],'Even wear, neutral','',GRN,3);add('10~12초','밑창 3  보통',im)
im=navy();d=ImageDraw.Draw(im)
for i in(1,2,3):
    x=[190,540,890][i-1];d.rounded_rectangle([x-160,430,x+160,1050],36,fill=(246,241,230));put(im,sole(i),x,740,.5,shadow=False);d.text((x,1115),['1 안쪽','2 바깥쪽','3 보통'][i-1],font=F('j',62),fill=YEL,anchor='mm')
cap(im,[('나는 ',w),('몇 번?',R)],'Which one are you?',1400,116);add('12~14초','댓글 유도 질문',im)
im=person('c');cap(im,[('발바닥 꾹 누르고',w)],None,1010,86);cap(im,[('무릎은 정면,',w)],None,1130,86);cap(im,[('10번씩 3세트',R)],'10 reps each side, 3 sets',1255,100);add('14~21초','운동  동작 중엔 그림 없이',im)
im=anat();d=ImageDraw.Draw(im);d.text((1050,1545),'BodyParts3D, DBCLS, CC BY 4.0 (modified)',font=F('e',24),fill=(170,182,198),anchor='rm')
for t,x,y,ax,ay in(('뒤정강근',540,330,755,600),('긴종아리근',190,330,250,560)):
    f=F('j',50);L=f.getlength(t)/2+24;d.line([(x,y),(ax,ay)],fill=YEL,width=6);d.rounded_rectangle([x-L,y-42,x+L,y+42],18,fill=(225,45,40));d.text((x,y),t,font=f,fill=w,anchor='mm')
cap(im,[('발목 잡는 ',w),('근육',R),('이 일해요',w)],'These muscles steady your ankle',1660);add('21~23.5초','새 기법 O  결과 말할 때만 3D',im)
im=person('b');stk(im,'시원~',830,330);cap(im,[('팔로우 하고 ',w),("'러닝'",R),(' 댓글',w)],'Follow, then leave a comment',1130)
d=ImageDraw.Draw(im);d.text((540,1500),'통증이 2주 넘게 가시면 진료 받아보세요',font=F('j',46),fill=w,stroke_width=5,stroke_fill=(0,0,0),anchor='mm');d.text((540,1560),'See a doctor if pain lasts 2+ weeks',font=F('e',34),fill=YEL,stroke_width=4,stroke_fill=(0,0,0),anchor='mm');add('23.5~28초','첫 장면과 같은 자세로 루프',im)
pw,ph=400,711;g=26;hh=112;BW=5*pw+6*g;BH=150+2*(ph+hh+g)+20
B=Image.new('RGB',(BW,BH),(250,250,248));d=ImageDraw.Draw(B);d.text((g,72),'러닝 3편  밑창 테스트',font=F('d',68),fill=NAVY,anchor='lm');d.text((BW-g,76),'1월 7일 목요일  약 28초',font=F('j',42),fill=(90,98,112),anchor='rm')
for i,(t,k,p) in enumerate(ps):
    p.save(S+f'work/p{i}.png');x=g+(i%5)*(pw+g);y=150+(i//5)*(ph+hh+g)
    d.text((x,y+26),t,font=F('d',40),fill=(220,50,40),anchor='lm');d.text((x,y+76),k,font=F('j',32 if F('j',34).getlength(k)<=pw else 28),fill=NAVY,anchor='lm')
    B.paste(p.resize((pw,ph),Image.LANCZOS),(x,y+hh))
B.save(S+'out/러닝3편_밑창테스트_미리보기보드.png')
