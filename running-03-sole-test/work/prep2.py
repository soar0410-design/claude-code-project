import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *;from PIL import ImageEnhance;from multiprocessing import Pool;import glob
def f(a):
    s,d=a;im=Image.open(s).convert('RGB').resize((W,H),Image.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(1.05);im=ImageEnhance.Color(im).enhance(0.95)
    im.filter(ImageFilter.UnsharpMask(2,65,2)).save(d,compress_level=1)
if __name__=='__main__':
    J=[(p,p.replace('/os/','/ps/').replace('/of/','/pq/')) for k in('os','of') for p in sorted(glob.glob(S+k+'/*.png'))]
    with Pool() as p:p.map(f,J)
