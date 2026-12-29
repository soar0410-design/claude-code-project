import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *;from PIL import ImageEnhance;from multiprocessing import Pool
def f(i):
    a=np.array(Image.open(S+f'lf/{i:02d}.png').convert('RGB')).astype(float)
    t=a[330:338].mean(0);b=a[566:572].mean(0);k=25  # 예전 자막 자리(천장)를 위아래 색으로 메움
    sm=lambda r:np.stack([np.convolve(np.pad(r[:,c],(k,k),'edge'),np.ones(2*k+1)/(2*k+1),'valid') for c in range(3)],1)
    t,b=sm(t),b;w=np.linspace(0,1,230)[:,None,None];a[338:568]=t*(1-w)+b*w
    im=Image.fromarray(a.clip(0,255).astype('uint8')).crop((150,320,1050,1920)).resize((W,H),Image.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(1.06);im=ImageEnhance.Color(im).enhance(1.06)
    im.filter(ImageFilter.UnsharpMask(2.2,70,2)).save(S+f'pf/{i-1:02d}.png')
if __name__=='__main__':
    with Pool() as p:p.map(f,range(1,37))
