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
# ---- tranh và hình trên tivi: 4 cột x 2 hàng, ô 6-7 là màn hình
from PIL import ImageDraw, ImageFilter
def ve_tranh():
    S=512; I=Image.new('RGB',(S*4,S*2),'#efe9dd'); r=np.random.default_rng(4)
    def o(i): return Image.new('RGB',(S*2,S*2),'#efe8db')
    def dan(i,q,w=S): I.paste(q.resize((w,S),Image.LANCZOS),((i%4)*S,(i//4)*S))
    q=o(0); d=ImageDraw.Draw(q); d.ellipse((520,150,820,450),fill='#c9835a')
    for k,(m,y,a,f) in enumerate((('#cdbfa8',560,60,1.1),('#a9a58c',680,50,1.7),('#6f7a68',800,45,2.1),('#3d4a48',910,30,2.8))): d.polygon([(0,1024)]+[(x,y+a*np.sin(x/1024*6.28*f/2+k*1.7)+a*.4*np.sin(x/1024*6.28*f+k)) for x in range(0,1025,8)]+[(1024,1024)],fill=m)
    dan(0,q)
    q=o(1); d=ImageDraw.Draw(q)
    for k in range(9): e=70+k*48; d.arc((512-e,620-e,512+e,620+e),180,360,fill=('#b9744c','#d8b48a','#5c6b60')[k%3],width=22)
    d.line((60,640,964,640),fill='#4a4238',width=6); dan(1,q)
    q=o(2); d=ImageDraw.Draw(q); d.ellipse((180,200,620,700),fill='#c8b195'); d.ellipse((430,420,860,840),fill='#7d8674'); d.ellipse((330,130,520,320),fill='#b9744c')
    for k in range(5): d.line([(150+k*14+90*np.sin(t/9+k*.2),120+t*8) for t in range(100)],fill='#3b3630',width=4)
    dan(2,q)
    q=o(3); d=ImageDraw.Draw(q); d.line([(512+40*np.sin(t/14),960-t*8) for t in range(100)],fill='#5a5a46',width=9)
    for k in range(11):
        y=880-k*70; s=1 if k%2 else -1; x=512+40*np.sin((960-y)/8/14); L=230-k*11; P=[(x+s*L*t,y-L*.55*t-34*np.sin(np.pi*t)) for t in np.linspace(0,1,14)]+[(x+s*L*t,y-L*.55*t+34*np.sin(np.pi*t)) for t in np.linspace(1,0,14)]; d.polygon(P,fill=('#7d8468','#98997c','#5f6a55')[k%3])
    dan(3,q)
    q=o(4); d=ImageDraw.Draw(q); d.rectangle((0,0,1024,470),fill='#e3d3bb'); d.ellipse((400,250,640,490),fill='#d9946a'); d.rectangle((0,470,1024,1024),fill='#8fa09c')
    for k in range(26): y=490+k*20; L=60+r.uniform(0,300); x=512+r.uniform(-160,160); d.line((x-L/2,y,x+L/2,y),fill=('#d9b08c','#c9d0c8','#6f8583')[k%3],width=6)
    dan(4,q)
    q=o(5); d=ImageDraw.Draw(q)
    for k in range(46): x=80+k*19; d.line([(x+26*np.sin(t/16+k*.16),90+t*8.4) for t in range(101)],fill='#4b463e' if k%5 else '#b9744c',width=3)
    dan(5,q)
    W,H=1024,512; y,x=np.mgrid[0:H,0:W]; t=y/H; A=np.zeros((H,W,3)); a,b,c_=c('#27476b'),c('#e8a87c'),c('#f6d7a8')
    A[:]=a+(b-a)*np.clip(t/.45,0,1)[...,None]; A+=(c_-A)*np.clip(1-np.hypot(x-640,(y-250)*1.3)/330,0,1)[...,None]**1.6
    for k,(m,h0,am) in enumerate((('#6d6a86',275,46),('#474e6b',318,38),('#28344c',365,30))):
        e=h0-am*(np.abs(np.sin(np.arange(W)/W*(7+k*3)+k*2))*.7+.3*np.sin(np.arange(W)/W*(23+k*9)+k)); A[y>e[None]]=c(m)
    g_=y>410; A[g_]=(A[::-1][np.clip(H-820+0*y+y,0,H-1)[g_],x[g_]]*.0+c('#1d2f45'))+np.clip(1-np.abs(x-640)/260,0,1)[g_][:,None]*(c('#e8a87c')-c('#1d2f45'))*(.35+.3*np.sin(y[g_]*1.1)[:,None])
    I.paste(Image.fromarray(np.clip(A,0,255).astype('uint8')),(S*2,S)); a=np.asarray(I,float); a[:, :]+=no(S*2,S*4,.4,1,1,77)[...,None]*2.2; luu('tranh',a)
ve_tranh()
# thảm dệt hoa văn quả trám
W=512; Y,X=np.mgrid[0:W,0:W]; u=(np.abs((X/W*2)%1-.5)+np.abs((Y/W*2)%1-.5)); v=np.exp(-((u-.5)/.03)**2)+.7*np.exp(-((u-.24)/.02)**2); luu('tham',c('#e6dfd2')*(1-.32*np.clip(v,0,1)[...,None])+no(W,W,.55,1,1,51)[...,None]*8)
W=256; X=np.arange(W); g=no(W,W,.3,1,1,41)*7; w=np.sin(X*2*np.pi/8)[:,None]*np.sin(X*2*np.pi/8)[None]*10; luu('vai',np.repeat((226+g+w)[...,None],3,2))
w=((X[:,None]//16+X[None]//16)%2)*2-1; s=np.where(w>0,np.sin(X*2*np.pi/8)[:,None]+0*X[None],np.sin(X*2*np.pi/8)[None]+0*X[:,None]); luu('len',np.repeat((214+s*20+no(W,W,.4,1,1,44)*6)[...,None],3,2))
