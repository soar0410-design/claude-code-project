# 왼발을 앞에서 본 뼈 모형. k: +1 안으로 무너짐, -1 밖으로 쏠림, 0 바로
import json,re,sys,numpy as np
from multiprocessing import Pool
from PIL import Image
S=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/';R=S+'atlas/h/public'
A=json.load(open(R+'/models/atlas.json'));B=[open(R+c['url'],'rb').read() for c in A['chunks']]
M=[]
for p in A['parts']:
    n=p['name']
    if p['system']=='skeletal' and re.search('left',n,re.I) and re.search(r'tibia$|fibula$|calcaneus|talus|cuboid|cuneiform|navicular|metatarsal|toe$|of left foot',n,re.I) and not re.search('finger|thumb|metacarpal',n,re.I):
        b=B[p['chunk']];M.append((n,np.frombuffer(b,'<f4',p['vertexCount']*3,p['positions']).reshape(-1,3).astype(float),np.frombuffer(b,'<u4',p['indexCount'],p['indices']).reshape(-1,3)))
_z=.02;_x=.09;_a=np.radians(20)
M=[(n,np.stack([_x+(v[:,0]-_x)*np.cos(_a)-(v[:,2]-_z)*np.sin(_a),v[:,1],_z+(v[:,0]-_x)*np.sin(_a)+(v[:,2]-_z)*np.cos(_a)],1),i) for n,v,i in M]
al=np.concatenate([v for _,v,_ in M]);lo=al[:,1].min();ft=al[al[:,1]<lo+.05];cx=(ft[:,0].min()+ft[:,0].max())/2
W,H=1080,1000;SC=3300;PIT=np.radians(16);ZC=ft[:,2].mean()
def warp(V,k):
    y=V[:,1]-lo;s=np.clip(y/.085,0,1);s=s*s*(3-2*s)
    d=.021*s-.10*np.maximum(0,y-.085)          # 발목은 안쪽(-x)으로, 정강이는 다시 바깥으로
    o=V.copy();o[:,0]-=k*d
    arch=np.exp(-((V[:,2]-ZC)/.05)**2)*np.clip((cx-V[:,0])/.03,0,1)*(y<.09)
    o[:,1]-=max(k,0)*.007*arch*np.clip(y/.03,0,1)
    return o
def render(k):
    img=np.zeros((H,W,3))+np.array([14,30,52.]);zb=np.full((H,W),1e9);L=np.array([-.35,.6,.75]);L/=np.linalg.norm(L)
    for n,V0,I in M:
        V=warp(V0,k);x=V[:,0]-cx;y=V[:,1]-lo;z=V[:,2]-ZC
        up=y*np.cos(PIT)-z*np.sin(PIT);dep=-z*np.cos(PIT)-y*np.sin(PIT)
        P=np.stack([W/2+x*SC,H*.80-up*SC,dep],1)[I]
        N=np.cross(V[I[:,1]]-V[I[:,0]],V[I[:,2]]-V[I[:,0]]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-12;sh=.3+.7*np.abs(N@L)
        for t,(a,b,c) in enumerate(P):
            x0,x1=int(max(0,min(a[0],b[0],c[0]))),int(min(W-1,max(a[0],b[0],c[0])))+1
            y0,y1=int(max(0,min(a[1],b[1],c[1]))),int(min(H-1,max(a[1],b[1],c[1])))+1
            if x1<=x0 or y1<=y0:continue
            d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
            if abs(d)<1e-9:continue
            gx,gy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1))
            u=((b[1]-c[1])*(gx-c[0])+(c[0]-b[0])*(gy-c[1]))/d;v=((c[1]-a[1])*(gx-c[0])+(a[0]-c[0])*(gy-c[1]))/d;w=1-u-v
            m=(u>=-.01)&(v>=-.01)&(w>=-.01);zz=u*a[2]+v*b[2]+w*c[2];m&=zz<zb[y0:y1,x0:x1]
            zb[y0:y1,x0:x1][m]=zz[m];img[y0:y1,x0:x1][m]=np.array([226,214,190])*sh[t]
    Image.fromarray(img.astype('uint8')).save(S+f'ank/{int(round(k*20)):+03d}.png')
if __name__=='__main__':
    print(len(M),lo,cx,ZC,ft.min(0),ft.max(0),[n for n,*_ in M][:40])
    ks=[-1,0,1] if len(sys.argv)<2 else [i/20 for i in range(-20,21)]
    with Pool() as p:p.map(render,ks)
