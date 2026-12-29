"""Chụp ảnh chất lượng cao (Cycles) ở từng góc quay rộng để phủ lên mô hình 3D: matbang/3d/<loại>-<phòng>-<góc>-<n|t>.webp
Chạy sau khi đã có matbang/3d/<loại>.bin:  ANH=1 WEB=1 python3 scripts/dung_3d.py <loại>   (CHI=L-0-n: chỉ một ảnh; MAU_=số mẫu; RONG_=bề ngang)
Máy ảnh phải khớp hàm PM() trong scripts/xem3d.js: lùi tối đa 0,85 m sau tường gần (đồ kê sát tường gần càng dày thì lùi càng ít), cao 1,32 m, tan nửa góc ngang và dọc 1,3."""
import bpy, os, re, json, struct, gzip, math, time
import xuat_web
from mathutils import Vector
LUI,CAO_,TN=.85,1.32,1.3

def bang(M):
    s=open(os.path.join(M.ROOT,'scripts','xem3d.js'),encoding='utf-8').read(); i=s.index('const VL={'); t=s[i:s.index('};',i)]; r={}
    for n,v in re.findall(r"(\w+):\[([^\]]*)\]",t): a=[x.strip().strip("'") for x in v.split(',')]; r[n]=(a[0],a[1] if len(a)>1 else '',float(a[2]) if len(a)>2 and a[2] else 1,float(a[3]) if len(a)>3 else 0,float(a[4]) if len(a)>4 else 0)
    return r
VAI=('vai','chan','chan2','goi','goi2','goi3','sofa','sofa2','ghe','tham','tham2','rem','khan','nap2','may')

def vat_lieu(g,n,v,tex):
    hx,anh,ti,px_,mip=v; hx=hx if len(hx)==7 else '#'+''.join(c*2 for c in hx[1:]); m=bpy.data.materials.new('p_'+n); m.use_nodes=True; nt=m.node_tree; L=nt.links; N=nt.nodes.new; b=nt.nodes['Principled BSDF']; mau=g['rgb'](hx)
    def toan(op,a,c=None):
        q=N('ShaderNodeMath'); q.operation=op
        for i,x in enumerate((a,c)):
            if x is None: continue
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            else: L.new(x,q.inputs[i])
        return q.outputs[0]
    if n in('led','denlen'): 
        b.inputs['Base Color'].default_value=mau; b.inputs['Emission Color'].default_value=mau; b.inputs['Emission Strength'].default_value=1; m['sang']=n; return m
    if n=='kinh':
        nt.nodes.clear(); o=N('ShaderNodeOutputMaterial'); x=N('ShaderNodeMixShader'); t=N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.94,.97,.97,1); k=N('ShaderNodeBsdfGlossy'); k.inputs['Roughness'].default_value=.01; f=N('ShaderNodeFresnel'); f.inputs[0].default_value=1.45; ge=N('ShaderNodeNewGeometry'); L.new(toan('MULTIPLY',f.outputs[0],toan('SUBTRACT',1,ge.outputs['Backfacing'])),x.inputs[0]); L.new(t.outputs[0],x.inputs[1]); L.new(k.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0]); return m
    ra=None
    if anh:
        im=N('ShaderNodeTexImage'); im.image=tex(anh); im.interpolation='Cubic'
        if n in('tranh','manhinh'): uv=N('ShaderNodeUVMap'); uv.uv_map='T'; L.new(uv.outputs[0],im.inputs[0])
        else:   # trải vân theo trục mặt, giống xem3d.js
            geo=N('ShaderNodeNewGeometry'); P=N('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'],P.inputs[0]); Q=N('ShaderNodeSeparateXYZ'); L.new(geo.outputs['True Normal'],Q.inputs[0]); X,Y,Z=P.outputs; am=[toan('ABSOLUTE',o) for o in Q.outputs]; Yn=toan('MULTIPLY',Y,-1)
            lz=toan('GREATER_THAN',am[2],.7); lx=toan('GREATER_THAN',am[0],.7071); dg=n in('tu','tun','cuac','lam')
            def chon(k,a,c): return toan('ADD',toan('MULTIPLY',a,k),toan('MULTIPLY',c,toan('SUBTRACT',1,k)))
            du=chon(lx,Yn,X); u_,w_=(Z,du) if dg else (du,Z); u_,w_=chon(lz,X,u_),chon(lz,Yn,w_); C=N('ShaderNodeCombineXYZ'); L.new(toan('DIVIDE',u_,ti),C.inputs[0]); L.new(toan('DIVIDE',w_,ti),C.inputs[1]); L.new(C.outputs[0],im.inputs[0])
        x=N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(im.outputs[0],x.inputs[6]); x.inputs[7].default_value=mau; ra=x.outputs[2]; L.new(ra,b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value=mau
    if n=='manhinh': L.new(ra,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1; m['sang']=n; b.inputs['Roughness'].default_value=.12; return m
    if px_>=.3: b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.03 if n=='guong' else .22
    elif px_: b.inputs['Roughness'].default_value={'san':.3,'gach':.14,'gachw':.12,'tuongw':.13,'da':.12,'su':.06,'den':.08}.get(n,.34); 
    else: b.inputs['Roughness'].default_value=.9 if n not in('la','la2') else .45
    if n=='su': b.inputs['Coat Weight'].default_value=.6
    if n in VAI: b.inputs['Sheen Weight'].default_value=.35; b.inputs['Sheen Roughness'].default_value=.5
    if n in('rem','la','la2','kho','denlen'): b.inputs['Subsurface Weight'].default_value=.0
    # gồ ghề bề mặt
    if n in VAI or n in('tuong','tran','san','tu','tun','sang','lam','cuac'):
        u=N('ShaderNodeBump'); ns=None
        if anh and n not in('tuong',): u.inputs['Strength'].default_value=.55 if n in VAI else .12; u.inputs['Distance'].default_value=.004 if n in VAI else .001; L.new(im.outputs[0],u.inputs['Height'])
        else: ns=N('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=160; ns.inputs['Detail'].default_value=3; ge=N('ShaderNodeNewGeometry'); L.new(ge.outputs['Position'],ns.inputs['Vector']); u.inputs['Strength'].default_value=.05; u.inputs['Distance'].default_value=.002; L.new(ns.outputs[0],u.inputs['Height'])
        L.new(u.outputs[0],b.inputs['Normal'])
        if n in('sofa','sofa2','chan','goi','vai'):   # nhăn nhẹ
            n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=9; n2.inputs['Detail'].default_value=4; ge=N('ShaderNodeNewGeometry'); L.new(ge.outputs['Position'],n2.inputs['Vector']); u2=N('ShaderNodeBump'); u2.inputs['Strength'].default_value=.35; u2.inputs['Distance'].default_value=.03; L.new(n2.outputs[0],u2.inputs['Height']); L.new(u.outputs[0],u2.inputs['Normal']); L.new(u2.outputs[0],b.inputs['Normal'])
    return m

def tren(g):
    """Ảnh mặt bằng nhìn từ trên: thay vật liệu chi tiết, thêm ánh đèn ngủ, cắt mọi thứ cao hơn 2,36 m."""
    M,V,phong,CO=[g[k] for k in 'M V phong CO'.split()]; sc=bpy.context.scene; D3=os.path.join(M.ROOT,'matbang','3d'); kho={}; B=bang(M); W={}
    def tex(n):
        if n not in kho: kho[n]=bpy.data.images.load(os.path.join(D3,'tex',n+'.webp'))
        return kho[n]
    B['nap']=('#26282c','',1,0,0); B['tuong']=('#f3f0ea','',1,0,0)
    for ob in CO.objects:
        if ob.type not in('MESH','CURVE') or not ob.data.materials: continue
        n=ob.data.materials[0].name.split('.')[0]
        if n not in W: W[n]=vat_lieu(g,n,B.get(n,('#e5e0d8','',1,0,0)),tex)
        ob.data.materials[0]=W[n]
    if 'denlen' in W: W['denlen'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.2
    for x,y,z in g['DENNGU']: l=bpy.data.lights.new('n','POINT'); l.energy=5; l.color=(1,.72,.42); l.shadow_soft_size=.08; o=bpy.data.objects.new('n',l); o.location=(x,y,z+.32); CO.objects.link(o)
    sc.world.node_tree.nodes['Background'].inputs[1].default_value=1.05
    c=sc.camera.data; c.clip_start=g['Dc']-2.362; c.clip_end=80

def chup(g):
    M,ID,V,san,phong,HT,CO=[g[k] for k in 'M ID V san phong HT CO'.split()]; sc=bpy.context.scene; D3=os.path.join(M.ROOT,'matbang','3d'); kho={}; t0=time.time()
    def tex(n):
        if n not in kho: kho[n]=bpy.data.images.load(os.path.join(D3,'tex',n+'.webp'))
        return kho[n]
    V['tran']=g['mat']('tran','#f4f2ee',.9); g['dun'](san,HT,HT+.02,'tran'); B=bang(M); W={}
    # tường trong WC ốp gạch: lớp mỏng 2 mm sát tường
    from shapely.ops import unary_union
    V['tuongw']=g['mat']('tuongw','#ffffff',.2); lo=unary_union([q.buffer(.006,join_style=2) for q in g['lo']]) if g['lo'] else None
    for k,P in phong.items():
        if k[0]=='W': v=P.difference(P.buffer(-.002,join_style=2)); g['dun'](v.difference(lo) if lo is not None else v,0,HT,'tuongw'); g['dun'](v.intersection(lo),2.06,HT,'tuongw') if lo is not None else None
    for ob in CO.objects:
        if ob.type not in('MESH','CURVE') or not ob.data.materials: continue
        n=ob.data.materials[0].name.split('.')[0]
        if n not in W: W[n]=vat_lieu(g,n,B.get(n,('#e5e0d8','',1,0,0)),tex)
        ob.data.materials[0]=W[n]
    su,nen,den=xuat_web.dat_den(g)
    for ob in CO.objects:
        if ob.type=='LIGHT': ob.visible_camera=False; ob.visible_glossy=ob.data.type!='AREA' or ob.data.shape!='RECTANGLE'
    z=gzip.decompress(open(os.path.join(D3,ID+'.bin'),'rb').read()); n=struct.unpack('<I',z[:4])[0]; dau=json.loads(z[4:4+n])
    r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.samples=int(os.environ.get('MAU_','12')); c.use_adaptive_sampling=True; c.adaptive_threshold=.025; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=3; c.transparent_max_bounces=10; c.sample_clamp_indirect=3; c.caustics_reflective=False; c.caustics_refractive=False
    R=int(os.environ.get('RONG_','1500')); r.resolution_x=R; r.resolution_y=R; r.film_transparent=True; c.film_transparent_glass=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.use_persistent_data=True
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
    cd=bpy.data.cameras.new('m'); co=bpy.data.objects.new('m',cd); CO.objects.link(co); sc.camera=co; cd.sensor_fit='HORIZONTAL'; cd.sensor_width=36; cd.lens=18/TN; cd.clip_end=60
    from PIL import Image
    for ph in dau['r']:
        if ph[0][0] in 'SHTG' or ph[7]<=1.2: continue
        for i,q in enumerate(ph[8]):
            x,y,h,w,s,che=q; dx,dy=math.cos(h),math.sin(h); LU=max(.05,LUI-max(0,che-.14)); co.location=(x-dx*LU,y-dy*LU,CAO_); co.rotation_euler=Vector((dx,dy,0)).to_track_quat('-Z','Y').to_euler(); cd.clip_start=LU+max(.14,che)
            if i and ph[0][0]=='W': continue
            for buoi in os.environ.get('BUOI','nt'):
                ten='%s-%d-%s'%(ph[0],i,buoi)
                if os.environ.get('CHI') and ten not in os.environ['CHI'].split(','): continue
                ra=os.path.join(D3,'%s-%s.webp'%(ID,ten)); 
                if os.environ.get('TIEP') and os.path.exists(ra): continue
                ng=buoi=='n'; xuat_web.dat_buoi(su,nen,den,ng); sc.view_settings.exposure=.75 if ng else .6
                for m in W.values():
                    if 'sang' in m: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value={'led':(3.2,6),'denlen':(.3,2.6),'manhinh':(.8,1.1)}[m['sang']][0 if ng else 1]
                tam='/tmp/anh_%s_%s.png'%(ID,ten); r.filepath=tam; bpy.ops.render.render(write_still=True); Image.open(tam).save(ra,quality=89,method=6,alpha_quality=80); print('ẢNH',ten,round(time.time()-t0),'s',os.path.getsize(ra)//1024,'KB',flush=True)
