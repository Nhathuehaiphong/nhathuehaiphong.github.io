# vân gỗ, đá, gạch, vải: ảnh lát liền mạch (numpy)
import numpy as np, os; from PIL import Image
O='matbang/3d/tex'; os.makedirs(O,exist_ok=True); R=np.random.default_rng(3)
def no(h,w,b,ax=1,ay=1,seed=0):
    r=np.random.default_rng(seed); f=np.fft.fft2(r.standard_normal((h,w))); fy=np.fft.fftfreq(h)[:,None]*h*ay; fx=np.fft.fftfreq(w)[None]*w*ax; k=np.hypot(fx,fy); k[0,0]=1e9
    a=np.fft.ifft2(f/k**b).real; return (a-a.mean())/a.std()
def c(h): return np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
def luu(n,a): Image.fromarray(np.clip(a,0,255).astype('uint8')).save(f'{O}/{n}.webp',quality=80,method=6)
def go(n,a,b,S,hang,khe,seed,W=1024,cot=2):
    H=W; A=np.zeros((H,W,3)); rh=H//hang; r=np.random.default_rng(seed); van=no(H,W,1.15,9,1,seed); van2=no(H,W,1.6,3,1,seed+1); mn=no(H,W,.5,30,1,seed+2)
    for i in range(hang):
        L=W//cot; of=int(r.integers(0,W)) if hang>1 else 0
        for j in range(cot):
            sh=(int(r.integers(0,H)),int(r.integers(0,W))); xs=(np.arange(L)+j*L+of)%W; ys=np.arange(i*rh,(i+1)*rh)
            v=lambda t:np.roll(t,sh,(0,1))[np.ix_(ys,xs)]
            t=np.clip(.5+.2*v(van)+.13*v(van2)+.05*v(mn)+(r.uniform(-.28,.28) if hang>1 else 0),0,1)[...,None]
            q=c(a)*(1-t)+c(b)*t
            if khe and hang>1: q[:2]=q[:2]*.45+c(khe)*.55; q[:, :2]=q[:, :2]*.45+c(khe)*.55
            A[np.ix_(ys,xs)]=q
    luu(n,A)
go('san','#7a5a3e','#b58f68',0,8,'#4a3524',1); go('tu','#6b4830','#93694a',0,1,None,11,512,1); go('sang','#ad8660','#cfa980',0,1,None,21,512,1); go('ban','#a29d94','#cbc6bd',0,10,'#6b675f',31,512,1)
def da(n,nen,van,o,khe,W=1024,seed=5,d=.09,m=.8):
    a=no(W,W,1.7,1,1,seed)+.25*no(W,W,1.1,1,1,seed+1); b=no(W,W,1.9,1,1,seed+2); v=np.exp(-(np.abs(a-.3)/d)**1.1)*m*np.clip(.55+.4*b,0,1)+np.exp(-(np.abs(b+.5)/(d*.5))**1.1)*m*.45; v=np.clip(v,0,1)[...,None]
    A=c(nen)*(1-v)+c(van)*v; A+=no(W,W,1.2,1,1,seed+4)[...,None]*1.6
    if o:
        for i in range(o): p=i*W//o; A[p:p+2]=c(khe); A[:,p:p+2]=c(khe)
    luu(n,A)
da('gach','#e0dcd5','#a9a298',2,'#aca69c'); da('da','#f2f0ec','#b3ada4',0,None,512,15); da('dawc','#dcd8d0','#bcb5aa',10,'#9d978d',512,25,.12,.6)
def gachw(W=1024):
    a=no(W,W,1.8,1,1,61); b=no(W,W,1.3,1,1,62); v=np.clip(np.exp(-(np.abs(a-.2)/.12)**1.1)*.5+.12*b,0,1)[...,None]; A=c('#d9d3c8')*(1-v)+c('#b7ad9e')*v; r=np.random.default_rng(8)
    for i in range(4):
        for j in range(2): A[i*W//4:(i+1)*W//4,j*W//2:(j+1)*W//2]+=r.uniform(-7,7)
    for i in range(4): A[i*W//4:i*W//4+4]=c('#a39a8c')
    for j in range(2): A[:,j*W//2:j*W//2+4]=c('#a39a8c')
    luu('gachw',A)
gachw()
W=256; g=no(W,W,.35,1,1,41)*5; w=(np.sin(np.arange(W)*2*np.pi/4)[:,None]+np.sin(np.arange(W)*2*np.pi/4)[None])*4; luu('vai',np.repeat((232+g+w)[...,None],3,2))
g=no(W,W,.8,1,1,51)*9; luu('tham',np.repeat((225+g)[...,None],3,2))
