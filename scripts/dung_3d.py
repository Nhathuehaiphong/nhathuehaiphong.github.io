#!/usr/bin/env python3
"""Dựng 3D và chụp mặt bằng từ trên xuống (matbang/anh/<loại>.webp) theo số đo trong mat_bang.py.
Cần: pip install bpy shapely pillow numpy (Python 3.13).  Dùng: python3 scripts/dung_3d.py hc-44 [ty_le] [mau] [thu_muc]"""
import bpy, sys, math, random, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mat_bang as M
from shapely.geometry import box, Polygon, Point, LineString
from shapely.ops import unary_union
TREN=bool(os.environ.get('TREN'))   # TREN=1: ảnh mặt bằng nhìn từ trên với nội thất chi tiết
WEB=TREN or bool(os.environ.get('WEB'))   # WEB=1: xuất mô hình đi vào xem được (scripts/xuat_web.py) thay vì chụp ảnh
ID=sys.argv[1]; KS=float(sys.argv[2]) if len(sys.argv)>2 else 1.6; SP=int(sys.argv[3]) if len(sys.argv)>3 else 96
OUT=sys.argv[4] if len(sys.argv)>4 else os.path.join(M.ROOT,'matbang','anh')
o=M.T[ID]; items=M.FU[ID][0]; rd=random.Random(5)
polys={k:v[1:] for k,v in o['r'].items() if v[0]=='P'}
allr=list(o['mo'])
for k,v in o['r'].items():
    if k in polys: xs=[p[0] for p in v[1:]]; ys=[p[1] for p in v[1:]]; allr.append((min(xs),min(ys),max(xs),max(ys)))
    else: allr+=v
X0=min(r[0] for r in allr);X1=max(r[2] for r in allr);Y0=min(r[1] for r in allr);Y1=max(r[3] for r in allr)
ar=sum((r[2]-r[0])*(r[3]-r[1]) for r in allr); s=760/ar**.5; m=((o['dt'] or M.do_dac.TL[ID])/ar)**.5*1.0   # m: mét trên một đơn vị bản vẽ
cx,cy=(X0+X1)/2,(Y0+Y1)/2
px=lambda x:(x-cx)*m
py=lambda y:-(y-cy)*m
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
# ---------- vật liệu ----------
def mat(name,col,rough=.5,metal=0,trans=0,em=0,bump=None,coat=0):
    t=bpy.data.materials.new(name); t.use_nodes=True; n=t.node_tree; b=n.nodes['Principled BSDF']
    c=tuple(((int(col[i:i+2],16)/255)**2.2) for i in (1,3,5))+(1,)
    b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if trans: b.inputs['Transmission Weight'].default_value=trans; b.inputs['IOR'].default_value=1.1
    if coat: b.inputs['Coat Weight'].default_value=coat
    if em: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=em
    if bump:
        sc_,st=bump; g=n.nodes.new('ShaderNodeTexNoise'); g.inputs['Scale'].default_value=sc_; g.inputs['Detail'].default_value=6
        tc=n.nodes.new('ShaderNodeTexCoord'); n.links.new(tc.outputs['Object'],g.inputs['Vector'])
        u=n.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=st; u.inputs['Distance'].default_value=.02
        n.links.new(g.outputs['Fac'],u.inputs['Height']); n.links.new(u.outputs['Normal'],b.inputs['Normal'])
        r=n.nodes.new('ShaderNodeMix'); r.data_type='RGBA'; r.inputs[6].default_value=tuple(v*.82 for v in c[:3])+(1,); r.inputs[7].default_value=c
        n.links.new(g.outputs['Fac'],r.inputs[0]); n.links.new(r.outputs[2],b.inputs['Base Color'])
    return t
def rgb(col): return tuple(((int(col[i:i+2],16)/255)**2.2) for i in (1,3,5))+(1,)
def go(name,a,b_,rong=.16,dai=1.25,rough=.38,xoay=0,khe='#4a3524'):
    """Gỗ ván sàn / vân gỗ tủ bằng texture tính toán, theo toạ độ thế giới."""
    t=bpy.data.materials.new(name); t.use_nodes=True; n=t.node_tree; L=n.links; b=n.nodes['Principled BSDF']
    N=n.nodes.new; geo=N('ShaderNodeNewGeometry'); mp=N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,xoay); L.new(geo.outputs['Position'],mp.inputs['Vector'])
    br=N('ShaderNodeTexBrick'); br.offset=.37; br.offset_frequency=2; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=dai; br.inputs['Row Height'].default_value=rong
    br.inputs['Mortar Size'].default_value=.0022; br.inputs['Mortar Smooth'].default_value=.1; br.inputs['Bias'].default_value=0
    br.inputs['Color1'].default_value=(0,0,0,1); br.inputs['Color2'].default_value=(1,1,1,1); br.inputs['Mortar'].default_value=(.5,.5,.5,1); L.new(mp.outputs['Vector'],br.inputs['Vector'])
    st=N('ShaderNodeMapping'); st.inputs['Scale'].default_value=(1.6,22,1); L.new(mp.outputs['Vector'],st.inputs['Vector'])
    ad=N('ShaderNodeVectorMath'); ad.operation='ADD'; sc2=N('ShaderNodeVectorMath'); sc2.operation='SCALE'; sc2.inputs['Scale'].default_value=37; L.new(br.outputs['Color'],sc2.inputs[0]); L.new(st.outputs['Vector'],ad.inputs[0]); L.new(sc2.outputs[0],ad.inputs[1])
    no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.6; no.inputs['Detail'].default_value=8; no.inputs['Roughness'].default_value=.62; no.inputs['Distortion'].default_value=.6; L.new(ad.outputs[0],no.inputs['Vector'])
    m1=N('ShaderNodeMix'); m1.data_type='RGBA'; m1.inputs[6].default_value=rgb(a); m1.inputs[7].default_value=rgb(b_)
    ma=N('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=.55; L.new(br.outputs['Color'],ma.inputs[0])
    mb=N('ShaderNodeMath'); mb.operation='MULTIPLY_ADD'; mb.inputs[1].default_value=1.3; mb.inputs[2].default_value=-.42; L.new(no.outputs['Fac'],mb.inputs[0]); L.new(mb.outputs[0],ma.inputs[2]); ma.use_clamp=True
    L.new(ma.outputs[0],m1.inputs[0])
    m2=N('ShaderNodeMix'); m2.data_type='RGBA'; m2.inputs[7].default_value=rgb(khe); L.new(br.outputs['Fac'],m2.inputs[0]); L.new(m1.outputs[2],m2.inputs[6]); L.new(m2.outputs[2],b.inputs['Base Color'])
    bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.25; bu.inputs['Distance'].default_value=.003; bu.invert=True; L.new(br.outputs['Fac'],bu.inputs['Height']); L.new(bu.outputs['Normal'],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=rough
    return t
def da(name,nen,van,o_=.6,khe='#b9b5ae',rough=.2,vs=1.0):
    """Đá / gạch có vân, ô vuông cạnh o_ mét (0 = liền tấm)."""
    t=bpy.data.materials.new(name); t.use_nodes=True; n=t.node_tree; L=n.links; b=n.nodes['Principled BSDF']; N=n.nodes.new
    geo=N('ShaderNodeNewGeometry'); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.7*vs; no.inputs['Detail'].default_value=10; no.inputs['Roughness'].default_value=.6; no.inputs['Distortion'].default_value=1.6; L.new(geo.outputs['Position'],no.inputs['Vector'])
    cr=N('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.43; e[0].color=rgb(nen); e[1].position=.57; e[1].color=rgb(nen); q=e.new(.5); q.color=rgb(van); L.new(no.outputs['Fac'],cr.inputs[0])
    if o_:
        br=N('ShaderNodeTexBrick'); br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=o_; br.inputs['Row Height'].default_value=o_; br.inputs['Mortar Size'].default_value=.003; L.new(geo.outputs['Position'],br.inputs['Vector'])
        m2=N('ShaderNodeMix'); m2.data_type='RGBA'; m2.inputs[7].default_value=rgb(khe); L.new(br.outputs['Fac'],m2.inputs[0]); L.new(cr.outputs[0],m2.inputs[6]); L.new(m2.outputs[2],b.inputs['Base Color'])
    else: L.new(cr.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough; return t
V=dict(san=go('san','#86694c','#b79873'),gach=da('gach','#dedbd5','#b5b0a8',.6),ban=go('ban','#aaa59c','#c9c4ba',.12,2.4,.6,0,'#77736c'),
 dawc=da('dawc','#dcd8d0','#c4beb5',.1,'#a9a49b',.3,3),tuong=mat('tuong','#efece6',.8),nap=mat('nap','#1f2022',.8),
 tu=go('tu','#6f4c33','#8d6547',.5,3,.42,0,'#3a281a'),tun=go('tun','#6f4c33','#8d6547',.5,3,.42,math.pi/2,'#3a281a'),sang=go('sang','#b08a62','#cba67c',.4,2.5,.45,0,'#8a6a48'),
 da=da('da','#f1efeb','#c4bfb7',0,rough=.12,vs=2),trang=mat('trang','#f4f3f0',.35),su=mat('su','#fafafa',.08,coat=.6),
 vai=mat('vai','#e9e6e0',.95,bump=(9,.5)),chan=mat('chan','#7f8d9b',.95,bump=(7,.6)),chan2=mat('chan2','#c9c3b8',.95,bump=(30,.5)),goi=mat('goi','#f6f4f0',.95,bump=(12,.4)),goi2=mat('goi2','#56636f',.95,bump=(60,.4)),goi3=mat('goi3','#b9814f',.9,bump=(60,.4)),
 sofa=mat('sofa','#a9a299',.95,bump=(70,.45)),sofa2=mat('sofa2','#b8b1a7',.95,bump=(70,.45)),ghe=mat('ghe','#c79b6d',.8,bump=(80,.3)),tham=mat('tham','#cfcac1',1,bump=(26,1)),tham2=mat('tham2','#b7b1a6',1,bump=(40,1)),
 kim=mat('kim','#b9bcbf',.25,1),den=mat('den','#141516',.12,coat=.5),denm=mat('denm','#2a2b2d',.5),kinh=mat('kinh','#dff0f5',.02,trans=1),khung=mat('khung','#3f4346',.4,.6),
 la=mat('la','#4d7a35',.55),la2=mat('la2','#7aa24c',.55),dat=mat('dat','#3b2a1e',1),chau=mat('chau','#e7e2d9',.6),denlen=mat('denlen','#ffe3b0',.6,em=2.2),cua=mat('cua','#f3f0ea',.4),cuac=go('cuac','#5b3b26','#74503a',.6,3,.4),rem=mat('rem','#f3f1ec',.9),nuoc=mat('nuoc','#dfe8ea',.05))
CO=sc.collection
def obj(me,name,mt,smooth=False):
    ob=bpy.data.objects.new(name,me); CO.objects.link(ob); ob.data.materials.append(V[mt] if isinstance(mt,str) else mt)
    if smooth:
        for p in me.polygons: p.use_smooth=True
    return ob
def hop(x0,y0,x1,y1,z0,z1,mt,bo=.008,seg=2,mem=False):
    """Hộp theo mét, bo cạnh; mem=True: phồng mềm như nệm, gối."""
    if TREN and (mt=='led' or z0>=1.3 and mt not in('khung','kinh') and not(2.19<z0<2.21)): return   # nhìn từ trên: bỏ tủ treo, tranh, đèn thả che mặt bàn
    if x1<x0:x0,x1=x1,x0
    if y1<y0:y0,y1=y1,y0
    dx,dy,dz=(x1-x0)/2,(y1-y0)/2,(z1-z0)/2; vs=[(a*dx,b*dy,c*dz) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    fs=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new('h'); me.from_pydata(vs,[],fs); me.update(); ob=obj(me,'h',mt,True); ob.location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)
    b=ob.modifiers.new('b','BEVEL'); b.width=min(bo,dx*.95,dy*.95,dz*.95); b.segments=min(seg,2 if mem or bo>=.03 else 1) if WEB else seg; b.limit_method='NONE'
    if not mem: ob.modifiers.new('w','WEIGHTED_NORMAL')
    return ob
def goi(x0,y0,x1,y1,z,mt,xoay=0,day=.15):
    """Gối phồng giữa, mỏng ở mép."""
    w,h=(x1-x0)/2,(y1-y0)/2; n=12 if WEB else 16; vs=[];fs=[]
    for sg in (1,-1):
        for i in range(n+1):
            for j in range(n+1):
                u,v=-1+2*i/n,-1+2*j/n; k=((1-abs(u)**2.6)*(1-abs(v)**2.6))**.45; q=1-.07*(1-abs(u))*(abs(v)>.99)-.0
                vs.append((u*w*(1-.06*(1-v*v)*(abs(u)>.9)),v*h*(1-.06*(1-u*u)*(abs(v)>.9)),sg*k*day/2+rd.uniform(-1,1)*.002))
    N=(n+1)**2
    for c in (0,1):
        for i in range(n):
            for j in range(n):
                a=c*N+i*(n+1)+j; f=(a,a+n+1,a+n+2,a+1); fs.append(f if c==0 else f[::-1])
    me=bpy.data.meshes.new('g'); me.from_pydata(vs,[],fs); me.update(); ob=obj(me,'g',mt,True); ob.location=((x0+x1)/2,(y0+y1)/2,z+day/2); ob.rotation_euler=(0,0,xoay); return ob
def chan(x0,y0,x1,y1,z,mt,seed=0,phong=.05):
    """Chăn có nếp nhăn, rủ xuống hai bên."""
    from mathutils import noise,Vector
    w,h=x1-x0,y1-y0; n=22 if WEB else 70; vs=[];fs=[]
    for i in range(n+1):
        for j in range(n+1):
            u,v=i/n,j/n; X=x0+u*w; Y=y0+v*h; e=min(u*w,(1-u)*w,v*h,(1-v)*h)
            z_=z+phong+.034*noise.noise(Vector((X*2.6+seed,Y*3.4,seed)))+.016*noise.noise(Vector((X*8+seed,Y*5,seed*2)))+.006*noise.noise(Vector((X*19+seed,Y*13,seed*3)))
            if WEB: z_=max(z_,z+.032)
            if e<.07: z_-=.22*(1-e/.07)**2
            vs.append((X,Y,z_))
    for i in range(n):
        for j in range(n): a=i*(n+1)+j; fs.append((a,a+n+1,a+n+2,a+1))
    me=bpy.data.meshes.new('c'); me.from_pydata(vs,[],fs); me.update(); return obj(me,'c',mt,True)
def tru(x,y,z0,z1,r,mt,r2=None,rx=None,ry=None,seg=48,bo=.006):
    if TREN and z0>=1.3 and mt!='denlen': return
    r2=r if r2 is None else r2; vs=[];fs=[]
    if WEB: seg=min(seg,28 if r*(rx or 1)>.08 else 14); bo=0 if r*(rx or 1)<.06 else bo
    for z,rr in ((z0,r),(z1,r2)):
        for i in range(seg): a=2*math.pi*i/seg; vs.append((rr*math.cos(a)*(rx or 1),rr*math.sin(a)*(ry or 1),z))
    fs=[tuple(range(seg))[::-1],tuple(range(seg,2*seg))]+[(i,(i+1)%seg,seg+(i+1)%seg,seg+i) for i in range(seg)]
    me=bpy.data.meshes.new('t'); me.from_pydata(vs,[],fs); me.update(); ob=obj(me,'t',mt,False); ob.location=(x,y,0)
    if bo: b=ob.modifiers.new('b','BEVEL'); b.width=bo; b.segments=2; b.limit_method='ANGLE'; b.angle_limit=.9
    for p in me.polygons: p.use_smooth=len(p.vertices)==4
    return ob
def cay(x,y,R,z=0,pot=True,cao=.35):
    if pot: tru(x,y,z,z+cao*.75,R*.36,'chau',R*.45); tru(x,y,z+cao*.7,z+cao*.76,R*.4,'dat')
    zz=z+(cao*.75 if pot else 0)
    for mt,n in ((('la',12),('la2',8)) if WEB else (('la',22),('la2',14))):
        vs=[];fs=[]
        for i in range(n):
            a=rd.uniform(0,6.28); l=R*rd.uniform(.65,1.1); el=rd.uniform(.25,1.2); wd=l*rd.uniform(.15,.22); b=len(vs); K=4 if WEB else 6
            for q in range(K+1):
                t=q/K; rr=l*t*math.cos(el*(1-t*.6)); h=l*1.05*(math.sin(el)*t-.55*t*t*(1.2-el*.6)); wq=wd*math.sin(math.pi*min(1,t*.93+.05))**.8
                for sg in (-1,0,1): vs.append((x+rr*math.cos(a)-sg*wq*math.sin(a),y+rr*math.sin(a)+sg*wq*math.cos(a),zz+max(h,-.02)+(.0 if sg else -.012)))
            for q in range(K):
                for c in (0,1): p=b+q*3+c; fs.append((p,p+3,p+4,p+1))
        me=bpy.data.meshes.new('la'); me.from_pydata(vs,[],fs); me.update(); obj(me,'la',mt,True)
def dun(geom,z0,z1,mt,mt2=None):
    """Đùn khối từ hình 2D shapely (toạ độ mét)."""
    if geom.is_empty: return
    for g in (geom.geoms if hasattr(geom,'geoms') else [geom]):
        if g.geom_type!='Polygon' or g.area<1e-5: continue
        cu=bpy.data.curves.new('p','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=(z1-z0)/2
        for ring in [g.exterior]+list(g.interiors):
            c=list(ring.coords)[:-1]; sp=cu.splines.new('POLY'); sp.points.add(len(c)-1)
            for p,q in zip(sp.points,c): p.co=(q[0],q[1],0,1)
            sp.use_cyclic_u=True
        ob=bpy.data.objects.new('p',cu); ob.location=(0,0,(z0+z1)/2); CO.objects.link(ob); cu.materials.append(V[mt])
# ---------- khung nhà ----------
bx=lambda r:box(px(r[0]),py(r[3]),px(r[2]),py(r[1]))
pg=lambda P:Polygon([(px(a),py(b)) for a,b in P])
CAO=2.35; W=11/s*m    # nửa bề dày tường
phong={k:(pg(polys[k]) if k in polys else unary_union([bx(r).buffer(.002,join_style=2) for r in v])) for k,v in o['r'].items()}
mo=unary_union([bx(r).buffer(.002,join_style=2) for r in o['mo']]).buffer(.02,join_style=2).buffer(-.02,join_style=2)
san=unary_union([mo]+list(phong.values()))
khoi=unary_union([g.buffer(W,join_style=2) for g in [mo]+list(phong.values())]).buffer(.03,join_style=2).buffer(-.03,join_style=2)
cheo=[LineString([(px(a[0]),py(a[1])),(px(a[2]),py(a[3]))]).buffer(W*2.6,cap_style=2) for k,a,d in items if k=='wx']   # cửa sổ trên tường chéo
lo=[bx(a) for k,a,d in items if k in('do','wi','gl')]+cheo
if o['cua']:
    x,y,h=o['cua']; L=33/s*m; q=[r for r in o['mo'] if (r[1]-1<=y<=r[3]+1 if h in'lr' else r[0]-1<=x<=r[2]+1)]
    if h=='r': b0=px(min(r[0] for r in q)); cb=box(b0-W*1.3,py(y)-L,b0+.02,py(y)+L)
    if h=='l': b0=px(max(r[2] for r in q)); cb=box(b0-.02,py(y)-L,b0+W*1.3,py(y)+L)
    if h=='u': b0=py(max(r[3] for r in q)); cb=box(px(x)-L,b0-W*1.3,px(x)+L,b0+.02)
    if h=='d': b0=py(min(r[1] for r in q)); cb=box(px(x)-L,b0-.02,px(x)+L,b0+W*1.3)
else: cb=None
tuong=khoi.difference(san)
for k,a,d in items:
    if k=='wl': tuong=tuong.union(bx(a))
LG=[]   # lô gia mở ra trời: (ô mở, hướng, x0,y0,x1,y1)
if WEB and not TREN:
    for k,P in phong.items():
        if k[0]!='G': continue
        x0,y0,x1,y1=P.bounds; cx_,cy_=(x0+x1)/2,(y0+y1)/2; ung=[]
        for h,dx,dy,L in (('r',1,0,y1-y0),('l',-1,0,y1-y0),('u',0,1,x1-x0),('d',0,-1,x1-x0)):
            bx_,by_=(x1 if dx>0 else x0 if dx<0 else cx_),(y1 if dy>0 else y0 if dy<0 else cy_)
            xa=[not khoi.contains(Point(bx_+dx*t,by_+dy*t)) for t in (.45,.8,1.6)]
            if all(xa): ung.append((L,h))
        if not ung: continue
        L,h=max(ung); e=.06
        q={'r':(x1-.01,y0+e,x1+W*2.6,y1-e),'l':(x0-W*2.6,y0+e,x0+.01,y1-e),'u':(x0+e,y1-.01,x1-e,y1+W*2.6),'d':(x0+e,y0-W*2.6,x1-e,y0+.01)}[h]; q=box(*q)
        if not any(g_.intersects(q) for g_ in [bx(a) for i_,a,d in items if i_=='wi']): LG.append((q,h)); lo.append(q)
cat=unary_union([g.buffer(.004,join_style=2) for g in lo+([cb] if cb else [])]) if lo else Polygon()
tuongc=tuong.difference(cat)
HT=2.335 if TREN else 2.75 if WEB else CAO; DEN=[]; DENNGU=[]; VATCAN=[]
dun(tuongc,0,HT,'tuong')
if TREN: dun(tuongc,2.335,2.36,'nap')
elif WEB:
    lt=lambda gs,z: dun(unary_union([tuong.intersection(q.buffer(.004,join_style=2)) for q in gs]) if gs else Polygon(),z,HT,'tuong')
    lt([bx(a) for k,a,d in items if k in('wi','gl')]+cheo,CAO); lt([q for q,h in LG],2.45)
    for q,h in LG:   # bệ thấp, lan can kính, tay vịn
        t=tuong.intersection(q.buffer(.004,join_style=2)); dun(t,0,.16,'tuong'); x0,y0,x1,y1=q.bounds; a_,b_=(x0+x1)/2,(y0+y1)/2; ng_=h in 'ud'
        hop(*((x0,b_-.006,x1,b_+.006) if ng_ else (a_-.006,y0,a_+.006,y1)),.16,1.1,'kinh',.001); hop(*((x0,b_-.025,x1,b_+.025) if ng_ else (a_-.025,y0,a_+.025,y1)),1.1,1.14,'khung',.004)
    lt([bx(a) for k,a,d in items if k=='do'],2.05); lt([cb] if cb else [],2.1)
else: dun(tuongc,CAO,CAO+.02,'nap')
dun(khoi,-.12,-.012,'nap')
dun(mo.union(tuong.intersection(cat)).buffer(.001),-.01,0,'san')
for k,g in phong.items(): dun(g,-.01,.001,{'N':'san','W':'gach','G':'ban','S':'san'}[k[0]])
def trong(k,x,y): return phong[k].contains(Point(x,y))
def ten(x,y):
    for k,g in phong.items():
        if g.contains(Point(x,y)): return k
    return 'O' if mo.contains(Point(x,y)) else None
# ---------- cửa, cửa sổ, rèm ----------
CANH=[]; MOLUA=[]   # cánh cửa mở, khoảng đi qua cửa lùa (chỉ dùng cho web)
def vach(a,kieu):
    x0,x1=px(a[0]),px(a[2]); y0,y1=py(a[3]),py(a[1]); ngang=(x1-x0)>(y1-y0); cxm,cym=(x0+x1)/2,(y0+y1)/2
    if kieu=='do' and WEB:   # khuôn cửa và cánh mở sẵn, né đồ đạc
        t=W+.012; k_=.035; L=(x1-x0) if ngang else (y1-y0)
        for q in ((0,k_,0,2.05),(L-k_,L,0,2.05),(0,L,2.01,2.05)): hop(*((x0+q[0],cym-t,x0+q[1],cym+t) if ngang else (cxm-t,y0+q[0],cxm+t,y0+q[1])),q[2],q[3],'cua',.004)
        vat=unary_union([bx(b) for j,b,_ in items if j not in('do','wi','gl','wl','wx','pl','ct','rug')]); tot=None
        for sg in (1,-1):
            for dau in (0,1):
                u=(k_+.02) if dau==0 else L-k_-.02; e=W+.02
                q=(x0+u-.02,cym+sg*e,x0+u+.02,cym+sg*(e+L-2*k_)) if ngang else (cxm+sg*e,y0+u-.02,cxm+sg*(e+L-2*k_),y0+u+.02)
                g=box(min(q[0],q[2]),min(q[1],q[3]),max(q[0],q[2]),max(q[1],q[3])); nm=ten(g.centroid.x,g.centroid.y)
                if nm and nm[0]=='W': tot=None; break   # WC chật: chỉ dựng khuôn cửa
                if nm is None or not san.buffer(.03).contains(g): continue
                diem=g.intersection(vat).area*100+(0 if nm!='O' and nm[0]!='S' else 1)
                if tot is None or diem<tot[0]: tot=(diem,g.bounds)
        if tot and tot[0]<1.05: hop(*tot[1],.01,2.0,'cua',.004); CANH.append(box(*tot[1]))
        return
    if kieu=='gl' and WEB:   # cửa kính lùa: mở một nửa
        L=(x1-x0) if ngang else (y1-y0); R=lambda u0,u1,lech,z0,z1,vm,bo: hop(*((x0+u0,cym+lech-.02,x0+u1,cym+lech+.02) if ngang else (cxm+lech-.02,y0+u0,cxm+lech+.02,y0+u1)),z0,z1,vm,bo)
        for q in ((0,.04,0,CAO),(L-.04,L,0,CAO),(0,L,CAO-.05,CAO),(0,L,0,.015)): 
            for l_ in(-.022,.022): R(*q[:2],l_,q[2],q[3],'khung',.003)
        for l_ in (-.022,.022):
            a0,a1=.04,L/2+.03
            for q in ((a0,a0+.045,.02,CAO-.05),(a1-.045,a1,.02,CAO-.05),(a0,a1,.02,.08),(a0,a1,CAO-.11,CAO-.05)): R(*q[:2],l_,q[2],q[3],'khung',.003)
        hop(*((x0+.08,cym-.004,x0+L/2,cym+.004) if ngang else (cxm-.004,y0+.08,cxm+.004,y0+L/2)),.08,CAO-.1,'kinh',.001)
        MOLUA.append(box(x0+L/2+.03,cym-W-.1,x1-.04,cym+W+.1) if ngang else box(cxm-W-.1,y0+L/2+.03,cxm+W+.1,y1-.04))
    elif kieu=='do':
        t=.022
        hop(*((x0,cym-t,x1,cym+t) if ngang else (cxm-t,y0,cxm+t,y1)),.005,2.05,'cua',.004); return
    duoi=.85 if kieu=='wi' else .03
    if kieu=='wi': dun(box(x0,y0,x1,y1).intersection(tuong.buffer(.01)),0,duoi,'tuong')
    e=.028
    if not(WEB and kieu=='gl'):
      for z0,z1 in ((duoi,duoi+.05),(CAO-.06,CAO)): hop(*((x0,cym-e,x1,cym+e) if ngang else (cxm-e,y0,cxm+e,y1)),z0,z1,'khung',.003)
      n=3 if (x1-x0 if ngang else y1-y0)>1.6 else 2
      for i in range(n+1):
          t=i/n; hop(*((x0+(x1-x0)*t-.018,cym-e,x0+(x1-x0)*t+.018,cym+e) if ngang else (cxm-e,y0+(y1-y0)*t-.018,cxm+e,y0+(y1-y0)*t+.018)),duoi,CAO,'khung',.003)
      hop(*((x0,cym-.004,x1,cym+.004) if ngang else (cxm-.004,y0,cxm+.004,y1)),duoi,CAO-.05,'kinh',.001)
    # rèm ở phía trong phòng, vén hai bên
    for sg in (1,-1):
        d=W+.1; k=ten(cxm,cym+sg*d) if ngang else ten(cxm+sg*d,cym)
        if k and (k[0]=='N' or (k=='O' and kieu=='gl')):
            for side in (0,1):
                Lr=min(.62 if WEB else .42,(x1-x0 if ngang else y1-y0)*(.3 if WEB else .28)); n=40; vs=[];fs=[]
                for i in range(n+1):
                    t=i/n; u=(x0-.04+t*Lr if side==0 else x1+.04-t*Lr) if ngang else (y0-.04+t*Lr if side==0 else y1+.04-t*Lr)
                    off=(cym if ngang else cxm)+sg*(W+.055+.032*math.sin(t*2*math.pi*5.5))
                    for z in (.02,2.585 if WEB else 2.25): vs.append((u,off,z) if ngang else (off,u,z))
                fs=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]
                me=bpy.data.meshes.new('r'); me.from_pydata(vs,[],fs); me.update(); ob=obj(me,'r','rem',True); q=ob.modifiers.new('s','SOLIDIFY'); q.thickness=.012
for k,a,d in items:
    if k in('do','wi','gl'): vach(a,k)
for g in cheo:
    g=g.intersection(tuong); dun(g,0,.85,'tuong'); q=max([g] if g.geom_type=='Polygon' else g.geoms,key=lambda v:v.area).minimum_rotated_rectangle; c=list(q.exterior.coords)[:4]
    if math.dist(c[0],c[1])<math.dist(c[1],c[2]): c=c[1:]+c[:1]
    p0=((c[0][0]+c[3][0])/2,(c[0][1]+c[3][1])/2); p1=((c[1][0]+c[2][0])/2,(c[1][1]+c[2][1])/2); tr=LineString([p0,p1])
    for z0,z1 in ((.85,.9),(CAO-.06,CAO)): dun(tr.buffer(.028,cap_style=2),z0,z1,'khung')
    for i in range(4): dun(tr.interpolate(i/3,True).buffer(.028),.85,CAO,'khung')
    dun(tr.buffer(.004,cap_style=2),.85,CAO-.05,'kinh')
if cb:
    a0,b0_,a1,b1=cb.bounds
    if a1-a0>b1-b0_: ym=(b0_+b1)/2; hop(a0,ym-.03,a1,ym+.03,0,2.1,'cuac',.005)
    else: xm=(a0+a1)/2; hop(xm-.03,b0_,xm+.03,b1,0,2.1,'cuac',.005)
# ---------- đồ đạc ----------
def khung(a,d):
    """Trả hàm f(u0,u1,v0,v1): u từ đầu (phía d) tới chân 0..1 mét, v ngang; tính bằng mét."""
    x0,x1=px(a[0]),px(a[2]); y0,y1=py(a[3]),py(a[1])
    dai=(y1-y0) if d in 'ud' else (x1-x0); rong=(x1-x0) if d in 'ud' else (y1-y0)
    def f(u0,u1,v0,v1):
        if d=='u': return x0+v0,y1-u1,x0+v1,y1-u0
        if d=='d': return x0+v0,y0+u0,x0+v1,y0+u1
        if d=='l': return x0+u0,y0+v0,x0+u1,y0+v1
        return x1-u1,y0+v0,x1-u0,y0+v1
    return f,dai,rong
def canh_tuong(x0,y0,x1,y1):
    """Cạnh dài nào của món đồ sát tường: trả 'u','d','l','r'."""
    ng=(x1-x0)>(y1-y0); r=[]
    for sg in (1,-1):
        for d in (.08,.16,.26,.4,.6,.9):
            p=Point((x0+x1)/2,(y1+d) if sg>0 else (y0-d)) if ng else Point((x1+d) if sg>0 else (x0-d),(y0+y1)/2)
            if tuong.contains(p) or not khoi.contains(p): r.append((d,sg)); break
        else: r.append((9,sg))
    sg=min(r)[1]; return ('u' if sg>0 else 'd') if ng else ('r' if sg>0 else 'l')
if WEB:
    import do_web; do_web.vat_lieu(V,mat); VAT0=unary_union([bx(b) for j,b,_ in items if j in('wd','cab','tv','sofa','tb','kit','bs','wc')]+[bx(b).buffer(.35) for j,b,_ in items if j=='do']+CANH)
gh=M.tab_dau_giuong(o,items)
def den(x,y,z): DENNGU.append((x,y,z)); tru(x,y,z,z+.03,.05,'kim'); tru(x,y,z+.03,z+.2,.008,'kim',seg=12,bo=0); tru(x,y,z+.18,z+.36,.1,'denlen',.075)
for a in gh:
    x0,x1=px(a[0]),px(a[2]); y0,y1=py(a[3]),py(a[1]); hop(x0,y0,x1,y1,.04,.46,'sang',.01); den((x0+x1)/2,(y0+y1)/2,.46)
for k,a,d in items:
    if k in('do','wi','gl','wl','wx'): continue
    if WEB and do_web.ve(globals(),k,a,d): continue
    if k=='pl':
        g=ten(px(a[0]),py(a[1])); cay(px(a[0]),py(a[1]),.27,0,True,.32 if g and g[0]=='G' else .45); continue
    if k=='ct':
        x,y,r=px(a[0]),py(a[1]),a[2]*m; tru(x,y,.36,.4,r,'da',bo=.01); tru(x,y,0,.36,.03,'kim'); tru(x,y,0,.02,r*.55,'kim'); tru(x-r*.25,y+r*.2,.4,.52,.05,'chau',.06); cay(x-r*.25,y+r*.2,.13,.5,False); hop(x+r*.05,y-r*.5,x+r*.55,y-r*.12,.4,.43,'goi2',.003); continue
    x0,x1=px(a[0]),px(a[2]); y0,y1=py(a[3]),py(a[1]); w,h=x1-x0,y1-y0; ng=w>h
    if k=='rug': hop(x0,y0,x1,y1,.002,.02,'tham2',.008); hop(x0+.07,y0+.07,x1-.07,y1-.07,.004,.024,'tham',.008)
    elif k=='bed':
        f,D,R=khung(a,d); don=R<1.2
        hop(*f(.0,.07,-.03,R+.03),.05,1.0,'sofa',.03,4); hop(*f(.05,D,0,R),.08,.3,'tu',.015); hop(*f(.07,D-.02,.02,R-.02),.28,.52,'vai',.06,5)
        n=1 if don else 2; pw=(R-.16)/n if not don else R-.24
        for i in range(n):
            v=(.12 if don else .06+i*(pw+.04)); goi(*f(.11,.52,v,v+pw),.52,'goi',rd.uniform(-.03,.03),.2)
            if not don: goi(*f(.36,.7,v+.09,v+pw-.09),.6,'goi2',rd.uniform(-.06,.06),.16)
        if not don: goi(*f(.58,.84,R*.33,R*.67),.62,'goi3',.04,.14)
        sd=rd.random()*9; chan(*f(.82,D+.03,-.05,R+.05),.5,'chan',sd); chan(*f(.72,1.08,-.06,R+.06),.525,'vai',sd,.06); chan(*f(D-.6,D-.2,-.062,R+.062),.522,'chan2',sd,.055)
    elif k=='sofa':
        f,D,R=khung(a,d); D=max(D,.78); ar_=.16
        hop(*f(.03,D,0,R),.08,.3,'sofa',.04,4); hop(*f(0,.2,0,R),.1,.8,'sofa',.06,5)
        for v in (0,R-ar_): hop(*f(.02,D,v,v+ar_),.1,.6,'sofa',.05,5)
        n=3 if R>1.9 else 2; q=(R-2*ar_)/n
        for i in range(n):
            v=ar_+i*q; hop(*f(.2,D+.03,v+.008,v+q-.008),.29,.46,'sofa2',.05,5); hop(*f(.16,.34,v+.015,v+q-.015),.45,.84,'sofa2',.07,5)
        goi(*f(.24,.62,ar_+.03,ar_+.43),.52,'goi2',.25,.16); goi(*f(.26,.6,R-ar_-.44,R-ar_-.06),.52,'goi3',-.3,.15)
        chan(*f(.3,D+.05,R*.52,R*.52+.36),.45,'chan2',3,.02)
    elif k=='tb':
        hop(x0,y0,x1,y1,.72,.755,'da',.008); 
        for u in (.12,.88):
            for v in (.12,.88): hop(x0+w*u-.025,y0+h*v-.025,x0+w*u+.025,y0+h*v+.025,0,.72,'denm',.004)
        def ghe(gx,gy,c):
            q=.22; hop(gx-q,gy-q,gx+q,gy+q,.42,.49,'ghe',.05,4)
            for i in(-1,1):
                for j in(-1,1): hop(gx+i*.17-.012,gy+j*.17-.012,gx+i*.17+.012,gy+j*.17+.012,0,.42,'denm',.002)
            t=.035; e={'l':(gx-q-.02,gy-q+.01,gx-q+t,gy+q-.01),'r':(gx+q-t,gy-q+.01,gx+q+.02,gy+q-.01),'u':(gx-q+.01,gy+q-t,gx+q-.01,gy+q+.02),'d':(gx-q+.01,gy-q-.02,gx+q-.01,gy-q+t)}[c]; hop(*e,.5,.84,'ghe',.02,4)
        for cs,n in re.findall(r'([a-z]+)(\d)',d):
            for c in cs:
                for i in range(int(n)):
                    t=(i+.5)/int(n); g_=.13
                    if c in'lr': gx=(x0-g_ if c=='l' else x1+g_); gy=y0+h*t; ghe(gx,gy,c); pxx=x0+.17 if c=='l' else x1-.17; pyy=gy
                    else: gx=x0+w*t; gy=(y1+g_ if c=='u' else y0-g_); ghe(gx,gy,c); pxx=gx; pyy=y1-.17 if c=='u' else y0+.17
                    if san.contains(Point(pxx,pyy)): tru(pxx,pyy,.756,.768,.105,'su',.125,bo=.003); tru(pxx,pyy,.768,.775,.07,'chau',.08,bo=.002)
        tru((x0+x1)/2,(y0+y1)/2,.755,.9,.045,'chau',.055); cay((x0+x1)/2,(y0+y1)/2,.17,.88,False)
    elif k in('tv','cab','wd'):
        c=canh_tuong(x0,y0,x1,y1); vm='tu' if ng else 'tun'
        if k=='wd':
            hop(x0,y0,x1,y1,.02,2.2,'trang',.006); n=max(2,round(max(w,h)/.55)); L=max(w,h)/n
            for i in range(n):  # cánh tủ gỗ phía trước
                f_={'u':(x0+i*L+.006,y0-.02,x0+(i+1)*L-.006,y0),'d':(x0+i*L+.006,y1,x0+(i+1)*L-.006,y1+.02),'r':(x0-.02,y0+i*L+.006,x0,y0+(i+1)*L-.006),'l':(x1,y0+i*L+.006,x1+.02,y0+(i+1)*L-.006)}[c]; hop(*f_,.05,2.18,'tun',.003)
            hop(x0+.01,y0+.01,x1-.01,y1-.01,2.2,2.215,vm,.003)
        elif k=='tv':
            hop(x0,y0,x1,y1,.18,.5,vm,.01); L=min(max(w,h)*.8,1.35); xm,ym=(x0+x1)/2,(y0+y1)/2; t=.03
            q={'u':(xm-L/2,y1-t-.02,xm+L/2,y1-.02),'d':(xm-L/2,y0+.02,xm+L/2,y0+t+.02),'r':(x1-t-.02,ym-L/2,x1-.02,ym+L/2),'l':(x0+.02,ym-L/2,x0+t+.02,ym+L/2)}[c]; hop(*q,.56,1.3,'den',.006)
            e=(x0+.12,ym) if ng else (xm,y0+.12); cay(e[0],e[1],.11,.58,False); tru(e[0],e[1],.5,.6,.035,'chau',.045)
        else:
            hop(x0,y0,x1,y1,.03,.76,'sang',.01); e=(x0+.14,(y0+y1)/2) if ng else ((x0+x1)/2,y1-.14); tru(e[0],e[1],.76,.87,.04,'chau',.05); cay(e[0],e[1],.13,.85,False)
            if max(w,h)>.7: q=(x1-.42,(y0+y1)/2-.09,x1-.16,(y0+y1)/2+.09) if ng else ((x0+x1)/2-.09,y0+.16,(x0+x1)/2+.09,y0+.42); hop(*q,.76,.8,'goi2',.003); hop(q[0]+.01,q[1]+.02,q[2]-.03,q[3]-.01,.8,.825,'goi3',.003)
    elif k in('kit','ke'):
        dd={'u':'d','d':'u','l':'r','r':'l'}[d]; f,D,R=khung(a,dd); vm='tu' if ng else 'tun'  # u=0: phía lưng bếp sát tường
        nong=D<.45 or R<.85 or k=='ke'
        hop(*f(0,D-.03,0,R),.0,.82,vm,.004); hop(*f(0,D,-.005,R+.005),.82,.86,'da',.006)
        if not nong:
            hop(*f(0,.34,0,R),1.5,2.25,vm,.004)
            sv=R*.2; f0,f1_=.40,min(D-.07,.40+.34); hop(*f(f0,f1_,sv,sv+.55),.862,.868,'kim',.004); hop(*f(f0+.03,f1_-.03,sv+.03,sv+.33),.8,.872,'khung',.02,3); 
            q=f(f0-.05,f0-.02,sv+.18,sv+.21); hop(*q,.86,1.1,'kim',.008); q=f(f0-.05,f0+.13,sv+.185,sv+.205); hop(*q,1.09,1.11,'kim',.008)
            hv=R*.64; hop(*f(f0-.01,f1_+.01,hv,hv+.6),.862,.872,'den',.004)
            for i in (0,1):
                q=f((f0+f1_)/2-.001,(f0+f1_)/2+.001,hv+.16+.28*i-.001,hv+.16+.28*i+.001); xx,yy=(q[0]+q[2])/2,(q[1]+q[3])/2; tru(xx,yy,.872,.8735,.1,'denm',bo=0); tru(xx,yy,.8735,.8745,.085,'den',bo=0)
            q=f((f0+f1_)/2-.001,(f0+f1_)/2+.001,hv+.16-.001,hv+.16+.001); xx,yy=(q[0]+q[2])/2,(q[1]+q[3])/2; tru(xx,yy,.875,.98,.085,'kim'); tru(xx,yy,.98,.985,.075,'denm',bo=0)
            q=f(f0,f0+.2,R*.48,R*.48+.28); hop(*q,.86,.885,'sang',.008)
    elif k=='wc':
        f,D,R=khung(a,d); hop(*f(0,.17,.0,R),.35,.78,'su',.03,4); q=f(.14,D,0,R); xx,yy=(q[0]+q[2])/2,(q[1]+q[3])/2; rx,ry=(q[2]-q[0])/2,(q[3]-q[1])/2
        tru(xx,yy,.0,.38,1,'su',None,rx*.7,ry*.7); tru(xx,yy,.36,.41,1,'su',None,rx,ry,bo=.01); tru(xx,yy,.41,.435,1,'su',None,rx*.96,ry*.96,bo=.012)
        q=f(.07,.1,R/2-.03,R/2+.03); tru((q[0]+q[2])/2,(q[1]+q[3])/2,.78,.787,.022,'kim',bo=0)
    elif k=='bs':
        f,D,R=khung(a,d); hop(x0,y0,x1,y1,.35,.8,'tu' if ng else 'tun',.006); hop(x0,y0,x1,y1,.8,.83,'da',.006); xx,yy=(x0+x1)/2,(y0+y1)/2; rr=min(w,h)*.38
        ex,ey=(1.25,.95) if ng else (.95,1.25); tru(xx,yy,.83,.93,rr*.8,'su',rr,ex,ey,bo=.004); tru(xx,yy,.931,.933,rr*.88,'nuoc',None,ex,ey,bo=0); tru(xx,yy,.9331,.936,.02,'kim',bo=0)
        q=f(.03,.06,R/2-.015,R/2+.015); hop(*q,.83,1.08,'kim',.006); hop(*f(.03,.16,R/2-.012,R/2+.012),1.06,1.08,'kim',.006)
    elif k=='sh':
        hop(x0,y0,x1,y1,.001,.012,'dawc',.002); xx,yy=(x0+x1)/2,(y0+y1)/2; tru(xx,yy,2.0,2.02,.12,'kim'); tru(xx,yy,.012,.015,.045,'kim',bo=0)
        # vách kính ở cạnh không sát tường
        for q in ((x0-.004,y0,x0+.004,y1),(x1-.004,y0,x1+.004,y1),(x0,y0-.004,x1,y0+.004),(x0,y1-.004,x1,y1+.004)):
            c_=Point((q[0]+q[2])/2,(q[1]+q[3])/2)
            if not tuong.buffer(.1).contains(c_): hop(*q,.01,1.95,'kinh',.001); hop(q[0]-.006,q[1]-.006,q[2]+.006,q[3]+.006,1.94,1.96,'kim',.002)
    elif k=='st':   # cầu thang: bậc gỗ sáng, nẹp tối
        z=int(d[1:] or 0)*.25+.05
        if d[0]=='x': hop(x0,y0,x1,y1,0,z,'sang',.006)
        else:
            n=max(4,round((w if d[0] in 'lr' else h)/.27)); zz=.75/n
            for i in range(n):
                j=i if d[0] in 'ur' else n-1-i; t=z+(i+1)*zz
                q=(x0,y0+h*j/n,x1,y0+h*(j+1)/n) if d[0] in 'ud' else (x0+w*j/n,y0,x0+w*(j+1)/n,y1)
                hop(*q,0,t,'sang',.004); e=.03
                nx={'u':(x0,q[1],x1,q[1]+e),'d':(x0,q[3]-e,x1,q[3]),'r':(q[0],y0,q[0]+e,y1),'l':(q[2]-e,y0,q[2],y1)}[d[0]]; hop(*nx,t,t+.008,'tu',.001)
    elif k=='ws':
        hop(x0,y0,x1,y1,.02,.85,'trang',.02,4); hop(x0+.02,y0+.02,x1-.02,y1-.02,.85,.862,'su',.01); xx,yy=(x0+x1)/2,(y0+y1)/2; tru(xx,yy,.862,.87,min(w,h)*.33,'khung'); tru(xx,yy,.87,.874,min(w,h)*.28,'kinh',bo=0)
if WEB:
    import trang_tri; trang_tri.lam(globals())
if WEB and not TREN:
    import xuat_web
    if os.environ.get('ANH'): import chup_anh; chup_anh.chup(globals()); sys.exit()   # ANH=1: chụp ảnh phủ lên mô hình
    if os.environ.get('DAU'): xuat_web.sua_dau(globals()); sys.exit()
    xuat_web.xuat(globals()); sys.exit()
# ---------- ánh sáng, máy ảnh ----------
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(.86,.92,1,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.85
su=bpy.data.lights.new('s','SUN'); su.energy=3.6; su.angle=math.radians(9); su.color=(1,.94,.85); so=bpy.data.objects.new('s',su); so.rotation_euler=(math.radians(17),math.radians(-19),0); CO.objects.link(so)
P=46; VW=(X1-X0)*s+2*P; VH=(Y1-Y0)*s+2*P; WM=VW/s*m; HM=VH/s*m; Dc=56
cam=bpy.data.cameras.new('c'); cam.sensor_fit='HORIZONTAL'; cam.sensor_width=36; cam.lens=36*Dc/WM; cam.clip_end=100; co=bpy.data.objects.new('c',cam); co.location=(0,0,Dc); CO.objects.link(co); sc.camera=co
if TREN: import chup_anh; chup_anh.tren(globals())
r=sc.render; r.engine='CYCLES'; r.resolution_x=round(VW*KS); r.resolution_y=round(VH*KS); r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'
c=sc.cycles; c.samples=SP; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.max_bounces=7; c.transparent_max_bounces=12; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False; c.filter_width=1.2
r.use_persistent_data=False; r.threads_mode='AUTO'
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.62 if TREN else .45
os.makedirs(OUT,exist_ok=True); tam=os.path.join('/tmp','r_%s.png'%ID); r.filepath=tam; bpy.ops.render.render(write_still=True)
from PIL import Image
im=Image.open(tam).convert('RGBA'); nen=Image.new('RGBA',im.size,(255,255,255,255)); nen.alpha_composite(im); nen.convert('RGB').save(os.path.join(OUT,ID+'.webp'),quality=84,method=6)
print('XONG',ID,im.size)
