"""Đồ nội thất chi tiết cho mô hình đi vào xem (WEB=1), thay cho khối đơn giản trong dung_3d.py.  ve(g,k,a,d) trả True nếu đã dựng món đó."""
import math, re, random
import bpy
from mathutils import noise, Vector
from shapely.geometry import box, Point
HU={'u':(0,-1),'d':(0,1),'l':(1,0),'r':(-1,0)}   # hướng từ lưng món đồ ra phía trước
rd=random.Random(11)

def vat_lieu(V,mat):
    for n,c,r,mt in (('led','#ffdca8',.5,0),('dong','#b08d57',.3,1),('guong','#dfe5e6',.02,1),('lam','#7a5236',.5,0),('nen','#2a2622',.8,0),('nap2','#8f8579',.9,0),('to1','#c46f4a',.9,0),('to2','#2f4858',.9,0),('to3','#d9b382',.9,0),('to4','#efe8dc',.9,0),('to5','#6d7f6b',.9,0),('khan','#d8cfc2',1,0),('may','#b99b72',.9,0),('kho','#a89a78',.9,0),('phao','#efebe4',.7,0),('tranh','#cbbfae',.9,0),('manhinh','#4a5560',.3,0)): V[n]=mat(n,c,r,mt)

def nem(g,q,z0,z1,mt,r=.06,ph=.02,nga=(0,0),n=5,nhan=0,seed=0):
    """Khối nệm bo tròn, phồng nhẹ; nga: độ ngả (m trên mỗi m cao)."""
    x0,x1=sorted((q[0],q[2])); y0,y1=sorted((q[1],q[3])); h=((x1-x0)/2,(y1-y0)/2,(z1-z0)/2); r=min(r,*(v*.98 for v in h)); c=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)
    T=[]
    for v in h:
        i=v-r; t=[-v,-v+r*.12,-v+r*.45,-i]+[-i+2*i*k/n for k in range(1,n)]+[i,v-r*.45,v-r*.12,v]; T.append(sorted(set(round(x,5) for x in t)))
    vs=[];fs=[];kho={}
    def dinh(p,ax,sg):
        k=tuple(round(x,5) for x in p)
        if k in kho: return kho[k]
        a,b=[i for i in range(3) if i!=ax]; m=[max(-(h[i]-r),min(h[i]-r,p[i])) for i in range(3)]; v=[p[i]-m[i] for i in range(3)]; L=math.sqrt(sum(x*x for x in v)) or 1; o=[m[i]+r*v[i]/L for i in range(3)]
        o[ax]+=sg*ph*(1-(p[a]/h[a])**2)*(1-(p[b]/h[b])**2)
        if nhan: w=noise.noise(Vector((o[0]*7+seed,o[1]*7,o[2]*7+seed)))*nhan; o[0]+=w; o[1]+=w; o[2]+=w
        o[0]+=nga[0]*(o[2]+h[2]); o[1]+=nga[1]*(o[2]+h[2]); kho[k]=len(vs); vs.append(tuple(o)); return kho[k]
    for ax in range(3):
        a,b=[i for i in range(3) if i!=ax]
        for sg in (-1,1):
            for i in range(len(T[a])-1):
                for j in range(len(T[b])-1):
                    ds=[]
                    for ii,jj in ((i,j),(i+1,j),(i+1,j+1),(i,j+1)): p=[0,0,0]; p[ax]=sg*h[ax]; p[a]=T[a][ii]; p[b]=T[b][jj]; ds.append(dinh(p,ax,sg))
                    if (sg>0)==(ax==1): ds=ds[::-1]
                    if len(set(ds))>2: fs.append(tuple(dict.fromkeys(ds)))
    me=bpy.data.meshes.new('n'); me.from_pydata(vs,[],fs); me.update(); ob=g['obj'](me,'n',mt,True); ob.location=c; return ob

def chan_ru(g,f,u0,u1,R,z,mt,ru=.3,day=.05,seed=0,cuoi=True,ra=.0,n=46):
    """Chăn phủ giường, rủ hai bên (và cuối giường nếu cuoi) có nếp."""
    vs=[];fs=[]; dv=R+2*ru; du=u1-u0+(ru if cuoi else 0); nu=max(6,round(n*du/2.2)); nv=n
    for i in range(nu+1):
        for j in range(nv+1):
            u=u0+du*i/nu; s=-R/2-ru+dv*j/nv; xu=max(0,abs(s)-R/2); xc=max(0,u-u1); sg=1 if s>0 else -1
            nep=.5+.5*math.sin(u*13+seed+sg); nep2=.5+.5*math.sin(s*12+seed*2)
            v=R/2+(s if xu==0 else sg*(R/2+.028+ra+.05*nep*min(1,xu/.2))); uu=min(u,u1)+(.028+ra+.05*nep2*min(1,xc/.2) if xc else 0)
            # góc cuối giường: rủ chung
            t=max(xu,xc); bo=.05
            e=min(R/2-abs(s) if xu==0 else 0,(u1-u) if (cuoi and xc==0) else 9)
            zz=z+day*(1 if e>.12 else max(0,1-(1-e/.12)**2))-t
            zz+=.02*noise.noise(Vector((u*2.3+seed,s*2.6,seed)))+.011*noise.noise(Vector((u*6,s*5+seed,seed*2)))
            if t==0: zz=max(zz,z+.012)
            q=f(uu,uu,v,v); vs.append((q[0],q[1],max(.06,zz)))
    for i in range(nu):
        for j in range(nv): a=i*(nv+1)+j; fs.append((a,a+nv+1,a+nv+2,a+1))
    me=bpy.data.meshes.new('c'); me.from_pydata(vs,[],fs); me.update()
    if sum(p.normal.z for p in me.polygons)<0: me.flip_normals()
    return g['obj'](me,'c',mt,True)

def ghe_an(g,gx,gy,c):
    """Ghế ăn lưng cong ôm, đệm tròn, chân gỗ thuôn."""
    dx,dy={'l':(-1,0),'r':(1,0),'u':(0,1),'d':(0,-1)}[c]; a0=math.atan2(dy,dx); q=.225
    nem(g,(gx-q,gy-q,gx+q,gy+q),.41,.49,'ghe',.075,.018,n=4)
    vs=[];fs=[]; na,nz=18,6
    for lop in (0,1):
        for i in range(na+1):
            t=-1+2*i/na; an=a0+t*1.28; top=.8-.17*abs(t)**2.4; bot=.55+.02*abs(t)
            for j in range(nz+1):
                w=j/nz; z=bot+(top-bot)*w; day=.022*(1-(2*w-1)**4)*(1-abs(t)**6)+.003; rr=.232+.03*(w-.3)+(day if lop else -day); vs.append((gx+rr*math.cos(an),gy+rr*math.sin(an),z))
    N=(na+1)*(nz+1)
    for i in range(na):
        for j in range(nz):
            a=i*(nz+1)+j; b=a+nz+1; fs.append((a,a+1,b+1,b)); fs.append((N+a,N+b,N+b+1,N+a+1))
    for i in range(na):
        for j in (0,nz): a=i*(nz+1)+j; b=a+nz+1; fs.append((a,b,N+b,N+a) if j==0 else (a,N+a,N+b,b))
    for i in (0,na):
        for j in range(nz): a=i*(nz+1)+j; fs.append((a,N+a,N+a+1,a+1) if i==0 else (a,a+1,N+a+1,N+a))
    me=bpy.data.meshes.new('g'); me.from_pydata(vs,[],fs); me.update(); g['obj'](me,'g','ghe',True)
    for s in (-.75,.75): an=a0+s; g['tru'](gx+.225*math.cos(an),gy+.225*math.sin(an),.44,.6,.011,'tu',bo=0)
    for sx in (-1,1):
        for sy in (-1,1): g['tru'](gx+sx*.17,gy+sy*.17,0,.43,.011,'tu',.018,bo=0)

def sach(g,x,y,z,n=3,ngang=True):
    """Chồng sách nằm."""
    for i in range(n):
        w,h=(.24-.02*i,.17-.015*i); ox,oy=rd.uniform(-.012,.012),rd.uniform(-.012,.012); a,b=(w,h) if ngang else (h,w); m=('to2','to4','to3','to5','to1')[(i+int(x*10))%5]; t=.026+.008*(i%2)
        g['hop'](x-a/2+ox,y-b/2+oy,x+a/2+ox,y+b/2+oy,z,z+.004,m,.001); g['hop'](x-a/2+ox+.004,y-b/2+oy+.004,x+a/2+ox-.004,y+b/2+oy-.004,z+.004,z+t-.004,'to4',.001); g['hop'](x-a/2+ox,y-b/2+oy,x+a/2+ox,y+b/2+oy,z+t-.004,z+t,m,.001); z+=t
    return z

def binh(g,x,y,z,h,r,mt,canh=0):
    """Bình gốm eo thon, tuỳ chọn cắm cành khô."""
    P=[(.55,0),(.85,.12),(1,.35),(.86,.62),(.45,.84),(.36,.92),(.44,1)]; vs=[];fs=[]; S=20
    for rr,t in P+[(.36,.99),(.3,.8)]:
        for i in range(S): a=2*math.pi*i/S; vs.append((x+r*rr*math.cos(a),y+r*rr*math.sin(a),z+h*t))
    for k in range(len(P)+1):
        for i in range(S): j=(i+1)%S; fs.append((k*S+i,k*S+j,(k+1)*S+j,(k+1)*S+i))
    me=bpy.data.meshes.new('b'); me.from_pydata(vs,[],fs); me.update(); g['obj'](me,'b',mt,True)
    for _ in range(canh):
        a=rd.uniform(0,6.28); L=h*rd.uniform(1.3,2.1); px_,py_,pz=x,y,z+h*.85; vs=[];fs=[]; n=7
        for i in range(n+1):
            t=i/n; X=x+math.cos(a)*L*.42*t**1.5; Y=y+math.sin(a)*L*.42*t**1.5; Z=z+h*.8+L*t*(1-.12*t)
            for e in range(3): b=e*2.094; vs.append((X+.0028*math.cos(b),Y+.0028*math.sin(b),Z))
            if i>2:
                for s in (-1,1):   # lá nhỏ hai bên cành
                    k=len(LA[0]); lx,ly=-math.sin(a)*s,math.cos(a)*s; w=.035; LA[0].extend([(X,Y,Z),(X+lx*w+math.cos(a)*.012,Y+ly*w+math.sin(a)*.012,Z+.022),(X+lx*w*2,Y+ly*w*2,Z+.03),(X+lx*w-math.cos(a)*.012,Y+ly*w-math.sin(a)*.012,Z+.012)]); LA[1].append((k,k+1,k+2,k+3))
        for i in range(n):
            for e in range(3): j=(e+1)%3; fs.append((i*3+e,i*3+j,i*3+3+j,i*3+3+e))
        me=bpy.data.meshes.new('c'); me.from_pydata(vs,[],fs); me.update(); g['obj'](me,'c','to3',True)
    if LA[0]: me=bpy.data.meshes.new('l'); me.from_pydata(LA[0],[],LA[1]); me.update(); g['obj'](me,'l','kho',True); LA[0]=[]; LA[1]=[]
LA=[[],[]]

def cay_lon(g,x,y,cao=1.65):
    """Cây cảnh lớn trong chậu mây: thân mảnh, tán lá bầu."""
    g['tru'](x,y,0,.34,.15,'may',.185); g['tru'](x,y,.31,.335,.165,'dat',bo=0); vs=[];fs=[]
    for _ in range(3):
        a=rd.uniform(0,6.28); T=cao*rd.uniform(.72,1); ve=[]; n=8
        for i in range(n+1): t=i/n; ve.append((x+math.cos(a)*(.05+.2*t*t),y+math.sin(a)*(.05+.2*t*t),.32+(T-.32)*t))
        v2=[];f2=[]
        for i,p in enumerate(ve):
            for e in range(5): b=e*1.2566; v2.append((p[0]+(.012-.007*i/n)*math.cos(b),p[1]+(.012-.007*i/n)*math.sin(b),p[2]))
        for i in range(n):
            for e in range(5): j=(e+1)%5; f2.append((i*5+e,i*5+j,i*5+5+j,i*5+5+e))
        me=bpy.data.meshes.new('t'); me.from_pydata(v2,[],f2); me.update(); g['obj'](me,'t','tu',True)
        for i in range(24):
            t=rd.uniform(.35,1); p=ve[min(n,int(t*n))]; b=rd.uniform(0,6.28); el=rd.uniform(-.25,.75); L=rd.uniform(.13,.22); w=L*.34; dx,dy,dz=math.cos(b)*math.cos(el),math.sin(b)*math.cos(el),math.sin(el); sx,sy=-math.sin(b),math.cos(b); k=len(vs)
            for t_,ww,ha in ((.12,0,0),(.4,.8,.0),(.7,1,-.012),(.9,.55,-.03),(1.05,0,-.05)):
                for s in (-1,0,1): vs.append((p[0]+dx*L*t_+sx*w*ww*s,p[1]+dy*L*t_+sy*w*ww*s,p[2]+dz*L*t_+ha+(.012*ww if s else 0)))
            for r in range(4):
                for c in (0,1): o=k+r*3+c; fs.append((o,o+3,o+4,o+1))
    me=bpy.data.meshes.new('la'); me.from_pydata(vs,[],fs); me.update(); g['obj'](me,'la','la',True)

def ve(g,k,a,d):
    px,py,khung,hop,tru,goi,cay,san,m=[g[i] for i in 'px py khung hop tru goi cay san m'.split()]
    if k=='pl':
        x,y=px(a[0]),py(a[1]); t=g['ten'](x,y)
        if t and t[0]=='G': return False
        cay_lon(g,x,y,1.7 if t=='O' else 1.35); return True
    if k=='ct':   # hai bàn trà tròn lồng nhau, khay, sách, bình
        x,y,r=px(a[0]),py(a[1]),a[2]*m; tru(x,y,.35,.385,r*.94,'da',bo=.012); tru(x,y,.02,.35,.05,'dong',.035); tru(x,y,0,.022,r*.5,'dong'); x2,y2=x+r*.75,y-r*.6
        if san.buffer(-.2).contains(Point(x2,y2)): tru(x2,y2,.45,.475,r*.52,'tu',bo=.01); tru(x2,y2,.0,.45,.016,'dong',bo=0); tru(x2,y2,0,.015,r*.3,'dong'); binh(g,x2,y2,.475,.14,.05,'to4')
        z=sach(g,x-r*.35,y+r*.12,.385,3); tru(x-r*.35,y+r*.12,z,z+.05,.03,'to1',.034); binh(g,x+r*.25,y+r*.35,.385,.2,.065,'chau',5); tru(x+r*.05,y-r*.35,.385,.392,.09,'dong'); tru(x+r*.05-.03,y-r*.35,.392,.46,.028,'to4'); tru(x+r*.05+.04,y-r*.35+.02,.392,.43,.024,'to5'); return True
    if k in('do','wi','gl','wl','wx','rug'): return False
    x0,x1=px(a[0]),px(a[2]); y0,y1=py(a[3]),py(a[1]); w,h=x1-x0,y1-y0; ng=w>h
    if k=='bed':
        f,D,R=khung(a,d); don=R<1.2; hx,hy=HU[d]
        nem(g,f(0,.09,-.05,R+.05),.12,1.02,'sofa',.045,.012); hop(*f(.06,D,-.02,R+.02),.1,.28,'tu',.02)
        for u in (.16,D-.12):
            for v in (.08,R-.08): q=f(u,u,v,v); tru(q[0],q[1],0,.1,.018,'den',.022,bo=0)
        nem(g,f(.08,D-.02,.01,R-.01),.27,.5,'vai',.07,.012,n=6); sd=rd.random()*9
        chan_ru(g,lambda u0,u1,v0,v1:f(u0,u1,v0,v1),.86,D-.02,R,.505,'chan',.3,.075,sd)
        chan_ru(g,f,.74,1.06,R,.56,'vai',.27,.05,sd+2,False,.018,40)   # mép chăn gấp ngược
        chan_ru(g,f,D-.72,D-.3,R,.575,'chan2',.24,.035,sd+4,False,.03,40)
        n=1 if don else 2; pw=(R-.12)/n
        for i in range(n):
            v=.06+i*pw; goi(*f(.12,.56,v+.015,v+pw-.015),.5,'goi',rd.uniform(-.04,.04),.24); goi(*f(.26,.66,v+.05,v+pw-.05),.6,'goi',rd.uniform(-.06,.06),.22)
            goi(*f(.44,.8,v+.1,v+pw-.14),.66,'goi2',rd.uniform(-.1,.1),.2)
        if not don: goi(*f(.66,.92,R*.34,R*.66),.66,'goi3',.05,.17)
        u=D+.12; q=f(u,u+.42,R*.14,R*.86); b=box(min(q[0],q[2]),min(q[1],q[3]),max(q[0],q[2]),max(q[1],q[3]))   # ghế dài cuối giường nếu còn lối đi
        q2=f(u,u+1.05,R*.14,R*.86); b2=box(min(q2[0],q2[2]),min(q2[1],q2[3]),max(q2[0],q2[2]),max(q2[1],q2[3]))
        if not don and san.contains(b2) and not b2.intersects(g['VAT0']):
            nem(g,q,.32,.46,'sofa2',.05,.015)
            for uu in (u+.06,u+.36):
                for v in (R*.19,R*.81): p=f(uu,uu,v,v); tru(p[0],p[1],0,.33,.012,'dong',.016,bo=0)
            g['VATCAN'].append(b); p=f(u+.21,u+.21,R*.3,R*.3); sach(g,p[0],p[1],.475,2,not ng)
        return True
    if k=='sofa':
        f,D,R=khung(a,d); D=max(D,.86); hx,hy=HU[d]; t=.17
        hop(*f(.06,D-.05,.05,R-.05),.12,.17,'tu',.01)
        for u in (.12,D-.12):
            for v in (.1,R-.1): q=f(u,u,v,v); tru(q[0],q[1],0,.13,.016,'dong',.022,bo=0)
        nem(g,f(0,D-.02,0,R),.16,.31,'sofa',.05,.004); nem(g,f(0,.2,.02,R-.02),.18,.74,'sofa',.08,.012,(-hx*.06,-hy*.06))
        for v in (0,R-t): nem(g,f(.01,D,v,v+t),.16,.6,'sofa',.075,.012)
        n=3 if R>1.95 else 2; q=(R-2*t)/n
        for i in range(n):
            v=t+i*q; nem(g,f(.19,D+.03,v+.004,v+q-.004),.3,.475,'sofa2',.06,.028,nhan=.004,seed=i); nem(g,f(.17,.38,v+.01,v+q-.01),.46,.86,'sofa2',.085,.035,(-hx*.16,-hy*.16),nhan=.006,seed=i+5)
        z=.5
        goi(*f(.34,.72,t+.02,t+.44),z,'goi2',.35,.2); goi(*f(.42,.76,t+.3,t+.66),z+.02,'goi',-.25,.17); goi(*f(.34,.7,R-t-.46,R-t-.04),z,'goi3',-.35,.2); goi(*f(.44,.76,R-t-.74,R-t-.4),z+.01,'goi2',.2,.16)
        # khăn vắt tay ghế
        vs=[];fs=[]; nn=26
        for i in range(nn+1):
            for j in range(13):
                s=-.34+.86*i/nn; u=.36+.42*j/12+.01*math.sin(i*.8); vv,zz=(R-t/2+max(-t/2-.012,min(t/2+.012,s)),.625-max(0,abs(s)-t/2)); vv+=.008*math.sin(j*1.3+i*.3)*(1 if abs(s)>t/2 else 0); p=f(u,u,vv,vv); vs.append((p[0],p[1],zz))
        for i in range(nn):
            for j in range(12): b=i*13+j; fs.append((b,b+13,b+14,b+1))
        me=bpy.data.meshes.new('k'); me.from_pydata(vs,[],fs); me.update(); g['obj'](me,'k','chan2',True)
        return True
    if k=='tb':
        r=.06; nem(g,(x0,y0,x1,y1),.715,.75,'da',.017,0,n=6); hop(x0+.1,y0+.1,x1-.1,y1-.1,.67,.715,'tu',.01)
        for u in (.13,.87):
            for v in (.15,.85): tru(x0+w*u,y0+h*v,0,.7,.02,'tu',.034,bo=0)
        for cs,n in re.findall(r'([a-z]+)(\d)',d):
            for c in cs:
                for i in range(int(n)):
                    t=(i+.5)/int(n); e=.16
                    if c in'lr': gx=(x0-e if c=='l' else x1+e); gy=y0+h*t; X=x0+.17 if c=='l' else x1-.17; Y=gy
                    else: gx=x0+w*t; gy=(y1+e if c=='u' else y0-e); X=gx; Y=y1-.17 if c=='u' else y0+.17
                    if not san.contains(Point(X,Y)): continue
                    ghe_an(g,gx,gy,c); tru(X,Y,.751,.755,.17,'may',bo=0); tru(X,Y,.756,.77,.1,'su',.125,bo=.003); tru(X,Y,.77,.778,.068,'to5',.08,bo=.002); nx,ny=(0,1) if c in 'lr' else (1,0); hop(X-.012+nx*.15,Y-.012+ny*.15,X+.012+nx*.15,Y+.012+ny*.15,.752,.757,'dong',.001); lx,ly=(.1 if c=='l' else -.1 if c=='r' else 0),(.1 if c=='d' else -.1 if c=='u' else 0); tru(X+lx+nx*.12,Y+ly+ny*.12,.752,.86,.026,'kinh',.034,bo=0)
        binh(g,(x0+x1)/2,(y0+y1)/2,.75,.24,.075,'to4',7); return True
    return False
