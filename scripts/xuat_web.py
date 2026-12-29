"""Xuất mô hình đi vào xem được: matbang/3d/<loại>.bin (nén) + ảnh ánh sáng ngày/tối.  Chạy: WEB=1 python3 scripts/dung_3d.py <loại>
Ánh sáng tính sẵn bằng Cycles: tường, sàn, trần dùng ảnh ánh sáng; đồ đạc lưu ánh sáng theo từng đỉnh. Trang xem: xem3d.html (nguồn scripts/xem3d.js)."""
import bpy, math, os, json, struct, gzip, time
import numpy as np
from shapely.geometry import box, Point, LineString
from shapely.ops import unary_union
KC=int(os.environ.get('KC','1024')); MAU=int(os.environ.get('MAU','18'))
KHUNG_=('tuong','tuongw','san','gach','ban','tran')

def khu_nhieu(A,ten):
    """Khử nhiễu ảnh ánh sáng bằng nút Denoise có sẵn trong Blender; vùng trống được lấp bằng điểm gần nhất trước."""
    from scipy import ndimage as nd
    n=A.shape[0]; co=A[:,:,3]>.5; A=A[:,:,:3]
    # bỏ một điểm ở mép mỗi mảng (hay lọt vào trong tường nên đen), mảng quá mảnh thì giữ
    trong=nd.binary_erosion(co,np.ones((3,3))); lb,sl=nd.label(co,np.ones((3,3))); du_=np.bincount(lb[trong],minlength=sl+1)>0; giu=trong|(co&~du_[lb])
    A=np.minimum(A,8).astype(np.float32); m0=giu.astype(np.float32); lbg=lb*giu
    def mo_(X,w,sg): return np.dstack([nd.gaussian_filter(X[:,:,q]*w,sg) for q in range(3)])/np.maximum(nd.gaussian_filter(w,sg),1e-6)[:,:,None]
    # dải hẹp: làm mịn riêng trong từng mảng, vì bộ khử nhiễu không đủ chỗ để đoán
    hep=nd.maximum(nd.distance_transform_edt(giu),lbg,np.arange(sl+1))<26
    for l,vung in enumerate(nd.find_objects(lbg),1):
        if vung is None or not hep[l]: continue
        o=tuple(slice(max(0,v.start-1),v.stop+1) for v in vung); w=(lbg[o]==l).astype(np.float32); M_=mo_(A[o],w,4.5); A[o]=np.where(w[:,:,None]>0,M_,A[o])
    # vùng trống: lấp bằng màu đã làm mịn quanh đó, không để lộ sọc
    F=np.where(giu[:,:,None],A,0); co_=giu.copy()
    for sg in (2,4,9,20,60):
        w=nd.gaussian_filter(m0,sg); X=mo_(A,m0,sg); t=(~co_)&(w>.02); F[t]=X[t]; co_|=t
    A=F
    im=bpy.data.images.new('dn',n,n,float_buffer=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(np.dstack([A,np.ones((n,n),np.float32)]).astype(np.float32).ravel()); im.update()
    sc=bpy.data.scenes.new('dn'); ng=bpy.data.node_groups.new('dn','CompositorNodeTree'); ng.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    a=ng.nodes.new('CompositorNodeImage'); a.image=im; d=ng.nodes.new('CompositorNodeDenoise'); d.inputs['HDR'].default_value=True; o=ng.nodes.new('NodeGroupOutput'); ng.links.new(a.outputs[0],d.inputs[0]); ng.links.new(d.outputs[0],o.inputs[0])
    sc.compositing_node_group=ng; sc.render.use_compositing=True; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=1; r.resolution_x=r.resolution_y=n; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='32'; r.filepath='/tmp/dn_%s.exr'%ten
    c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera=c
    bpy.ops.render.render(write_still=True,scene=sc.name); q=bpy.data.images.load(r.filepath); q.colorspace_settings.name='Non-Color'; B=np.empty(n*n*4,np.float32); q.pixels.foreach_get(B); return B.reshape(n,n,4)[:,:,:3]

def luu_anh(A,ID,buoi,OUT):
    from PIL import Image
    A=khu_nhieu(A.reshape(KC,KC,4),ID)[::-1]; B=np.clip(A/4,0,1)**(1/2.2)*255; B=np.clip(B+np.random.default_rng(1).uniform(-.5,.5,B.shape),0,255).astype(np.uint8)
    Image.fromarray(B).save(os.path.join(OUT,'%s-%s.webp'%(ID,buoi)),quality=93,method=6)

def lam_min(me,v):
    """Đỉnh nằm lọt trong khối khác bị đen: lấy theo đỉnh lân cận, rồi làm mịn nhẹ."""
    e=np.empty(len(me.edges)*2,np.int32); me.edges.foreach_get('vertices',e); e=e.reshape(-1,2); a=np.r_[e[:,0],e[:,1]]; b=np.r_[e[:,1],e[:,0]]; n=len(v); v=np.minimum(v,6).copy()
    for lan in range(6):
        t=np.zeros((n,3)); w=np.zeros(n); l=v.sum(1)+1e-4; k=l[b]; np.add.at(t,a,v[b]*k[:,None]); np.add.at(w,a,k); tb=t/np.maximum(w,1e-9)[:,None]; lb=tb.sum(1)
        toi=(w>0)&(l<lb*.45); v[toi]=tb[toi]*.8
        if lan>3: v[w>0]=v[w>0]*.65+tb[w>0]*.35
    return v

def dat_den(g):
    """Trời, nắng, đèn trong nhà, cổng sáng ở cửa sổ. Dùng chung cho tính sáng và chụp ảnh."""
    items,bx,khoi,CO=[g[k] for k in 'items bx khoi CO'.split()]; sc=bpy.context.scene
    wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nen=wd.node_tree.nodes['Background']
    hv=np.zeros(2)
    for k,a,d in items:
        if k in('wi','gl'):
            b=bx(a); c=b.centroid; ng=(b.bounds[2]-b.bounds[0])>(b.bounds[3]-b.bounds[1])
            for sg in(1,-1):
                q=(c.x,c.y+sg*.5) if ng else (c.x+sg*.5,c.y)
                if not khoi.contains(Point(q)): hv+=np.array([q[0]-c.x,q[1]-c.y])*b.area
    az=math.atan2(hv[1],hv[0])+.55 if abs(hv).sum()>0 else .8
    su=bpy.data.lights.new('s','SUN'); su.angle=math.radians(2.5); su.color=(1,.9,.76); so=bpy.data.objects.new('s',su); el=math.radians(27)
    from mathutils import Vector
    so.rotation_euler=Vector((-math.cos(az)*math.cos(el),-math.sin(az)*math.cos(el),-math.sin(el))).to_track_quat('-Z','Y').to_euler(); CO.objects.link(so)
    den=[]
    for loai,vt,co_,hg,toi_,ngay_,xoay in g['DEN']:
        l=bpy.data.lights.new('d',{'POINT':'POINT','SPOT':'SPOT'}.get(loai,'AREA')); ob=bpy.data.objects.new('d',l); ob.location=vt; CO.objects.link(ob)
        if loai=='RECT':
            from mathutils import Matrix
            l.shape='RECTANGLE'; l.size,l.size_y=co_; z=-Vector(hg).normalized(); x=Vector((math.cos(xoay),math.sin(xoay),0)); y=z.cross(x).normalized(); ob.matrix_world=Matrix.Translation(vt)@Matrix((x,y,z)).transposed().to_4x4()
        elif loai=='DISK': l.shape='DISK'; l.size=co_
        else: l.shadow_soft_size=co_
        if loai=='SPOT': l.spot_size=math.radians(105); l.spot_blend=.8
        he=3.5 if loai in('POINT','SPOT') else 1; den.append((l,toi_*he,ngay_*he))
    # cổng sáng ở cửa sổ, lô gia: trời chiếu vào ít nhiễu hơn
    for q,h in [(bx(a),None) for k,a,d in items if k=='wi']+g['LG']+[(q,None) for q in g['cheo']]:
        x0,y0,x1,y1=q.bounds; ng=(x1-x0)>(y1-y0)
        for sg in (1,-1):
            v=(0,sg) if ng else (sg,0); m_=((x0+x1)/2+v[0]*.35,(y0+y1)/2+v[1]*.35)
            if khoi.contains(Point(m_)): continue
            l=bpy.data.lights.new('p','AREA'); l.shape='RECTANGLE'; l.size=max(x1-x0,y1-y0); l.size_y=2.4; l.cycles.is_portal=True; ob=bpy.data.objects.new('p',l); ob.location=((x0+x1)/2+v[0]*.16,(y0+y1)/2+v[1]*.16,1.4); ob.rotation_euler=Vector((-v[0],-v[1],0)).to_track_quat('-Z','Y').to_euler(); CO.objects.link(ob); break
    return su,nen,den

def dat_buoi(su,nen,den,ng):
    nen.inputs[0].default_value=(.82,.9,1,1) if ng else (.10,.14,.27,1); nen.inputs[1].default_value=6 if ng else .35
    su.energy=16 if ng else 0
    for l,toi_,ngay_ in den: l.energy=ngay_*2 if ng else toi_; l.color=(1,.95,.88) if ng else (1,.78,.52)

def xuat(g):
    M,ID,items,san,tuong,khoi,phong,mo,bx,px,py,CO,V,W,HT=[g[k] for k in 'M ID items san tuong khoi phong mo bx px py CO V W HT'.split()]
    sc=bpy.context.scene; t0=time.time()
    V['tran']=g['mat']('tran','#f4f2ee',.9)
    g['dun'](san,HT,HT+.02,'tran')
    # ---- gộp theo vật liệu
    dg=bpy.context.evaluated_depsgraph_get(); nhom={}
    for ob in list(CO.objects):
        if ob.type not in('MESH','CURVE'): continue
        me=bpy.data.meshes.new_from_object(ob.evaluated_get(dg),depsgraph=dg); me.transform(ob.matrix_world)
        n=ob.data.materials[0].name; nhom.setdefault(n,[]).append(me)
    for ob in list(CO.objects): bpy.data.objects.remove(ob)
    import bmesh
    OB={}
    ngoai=khoi.buffer(-.02); V['tuongn']=V['tuongw']=V['tuong']; nhom['tuongn']=nhom['tuongw']=nhom['tuong']   # tuongw: tường WC ốp gạch; tuongn: mặt ngoài nhà và đỉnh tường, không cần ảnh ánh sáng
    for n,ms in nhom.items():
        bm=bmesh.new()
        for me in ms: bm.from_mesh(me)
        if n in('tuong','tuongn','tuongw'):
            WC=[p.buffer(.05) for k,p in phong.items() if k[0]=='W']
            def la_wc(f): c=f.calc_center_median(); q_=Point(c.x+f.normal.x*.03,c.y+f.normal.y*.03); return abs(f.normal.z)<.5 and any(p.contains(q_) for p in WC)
            def la_ngoai(f): c=f.calc_center_median(); return f.normal.z>.5 or not ngoai.contains(Point(c.x+f.normal.x*.03,c.y+f.normal.y*.03))
            bmesh.ops.delete(bm,geom=[f for f in bm.faces if (n!='tuongn' if la_ngoai(f) else n!=('tuongw' if la_wc(f) else 'tuong'))],context='FACES')
        if n in KHUNG_:
            if n=='tran': bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.z>-.5],context='FACES')
            elif n not in('tuong','tuongw'): bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.z<.5],context='FACES')
            else: bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.z<-.5 and f.calc_center_median().z<.01],context='FACES')
            bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005)
        elif n not in('la','la2','kinh','kho'):
            for _ in range(4):   # chia nhỏ mặt lớn để bóng đổ mềm trên tủ, giường
                e=[x for x in bm.edges if x.calc_length()>.38]
                if not e: break
                bmesh.ops.subdivide_edges(bm,edges=e,cuts=1,use_grid_fill=True)
        bmesh.ops.triangulate(bm,faces=bm.faces)
        me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); ob=bpy.data.objects.new(n,me); CO.objects.link(ob)
        for m_ in list(me.materials): pass
        me.materials.clear(); me.materials.append(V[n]); OB[n]=ob
    if 'kinh' in OB: OB['kinh'].hide_render=True
    K=[OB[n] for n in KHUNG_ if n in OB]; D=[o for n,o in OB.items() if n not in KHUNG_ and n!='kinh']
    def chon(obs):
        bpy.ops.object.select_all(action='DESELECT')
        for o in obs: o.select_set(True)
        bpy.context.view_layer.objects.active=obs[0]
    for o in K:
        while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
        o.data.uv_layers.new(name='L')
    chon(K); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.0035,area_weight=0,scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
    # vật liệu phẳng khi tính sáng (nhanh hơn nhiều so với vân gỗ tính toán)
    TB={'san':'#a08564','gach':'#d8d4cd','ban':'#b9b4ab','dawc':'#d5d1c9','tu':'#7f593d','tun':'#7f593d','sang':'#bf9670','da':'#eceae5','cuac':'#68462f'}
    for n,o in OB.items():
        q=bpy.data.materials.new('b_'+n); q.use_nodes=True; nt=q.node_tree; nt.nodes.clear(); d_=nt.nodes.new('ShaderNodeBsdfDiffuse'); ou=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(d_.outputs[0],ou.inputs[0])
        cu=V[n].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value; d_.inputs[0].default_value=g['rgb'](TB[n]) if n in TB else tuple(cu); o.data.materials.clear(); o.data.materials.append(q)
    su,nen,den=dat_den(g)
    c=sc.cycles; sc.render.engine='CYCLES'; c.samples=MAU; c.max_bounces=4; c.diffuse_bounces=4; c.sample_clamp_indirect=3; c.use_adaptive_sampling=False; c.use_denoising=True; c.caustics_reflective=False; c.caustics_refractive=False
    bk=sc.render.bake; bk.use_pass_direct=True; bk.use_pass_indirect=True; bk.use_pass_color=False; bk.margin=0; bk.use_selected_to_active=False
    OUT=os.path.join(M.ROOT,'matbang','3d'); os.makedirs(OUT,exist_ok=True)
    from PIL import Image
    mau={}
    for buoi in ('ngay','toi'):
        ng=buoi=='ngay'; c.samples=MAU
        dat_buoi(su,nen,den,ng)
        if os.environ.get('LAI') and os.path.exists('/tmp/lm_%s_%s.npy'%(ID,buoi)): luu_anh(np.load('/tmp/lm_%s_%s.npy'%(ID,buoi)),ID,buoi,OUT); continue
        im=bpy.data.images.new(buoi,KC,KC,alpha=True,float_buffer=True); im.generated_color=(0,0,0,0); im.colorspace_settings.name='Non-Color'
        for o in K:
            nt=o.data.materials[0].node_tree; q=nt.nodes.get('BK') or nt.nodes.new('ShaderNodeTexImage'); q.name='BK'; q.image=im; nt.nodes.active=q
        chon(K); bk.target='IMAGE_TEXTURES'; bpy.ops.object.bake(type='DIFFUSE')
        A=np.empty(KC*KC*4,np.float32); im.pixels.foreach_get(A); np.save('/tmp/lm_%s_%s.npy'%(ID,buoi),A); luu_anh(A,ID,buoi,OUT); print('  sáng',buoi,round(time.time()-t0),'s',flush=True)
        for o in D:
            if 'c_'+buoi not in o.data.color_attributes: o.data.color_attributes.new('c_'+buoi,'FLOAT_COLOR','POINT')
            o.data.color_attributes.active_color=o.data.color_attributes['c_'+buoi]
        c.samples=MAU*3
        chon(D); bk.target='VERTEX_COLORS'; bpy.ops.object.bake(type='DIFFUSE')
        for o in D:
            v=np.empty(len(o.data.vertices)*4,np.float32); o.data.color_attributes['c_'+buoi].data.foreach_get('color',v); mau[o.name,buoi]=lam_min(o.data,np.minimum(v.reshape(-1,4)[:,:3],6 if ng else 1.5))
        print('  đồ đạc',buoi,round(time.time()-t0),'s',flush=True)
    if os.environ.get('LAI'): return   # LAI=1: chỉ khử nhiễu và lưu lại ảnh ánh sáng đã tính
    # ---- ghi tệp
    dau={'m':[],'h':HT}; du=b''
    P=3000.0   # đơn vị 1/3000 m
    def them(b):
        nonlocal du
        p=len(du); du+=b; du+=b'\0'*(-len(du)%4); return p
    for n,o in OB.items():
        me=o.data; nv=len(me.vertices); co=np.empty(nv*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
        tr=np.empty(len(me.polygons)*3,np.int32); me.polygons.foreach_get('vertices',tr)
        if n in KHUNG_:
            uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers['L'].data.foreach_get('uv',uv); uv=uv.reshape(-1,2)
            fn=np.empty(len(me.polygons)*3,np.float32); me.polygons.foreach_get('normal',fn); fn=np.repeat(fn.reshape(-1,3),3,0)
            r=np.concatenate([np.round(co[tr]*P),np.round(fn*127),np.round(uv*65535)],1).astype(np.int64); u,ix=np.unique(r,axis=0,return_inverse=True); ix=ix.ravel()
            e={'n':n,'v':len(u),'p':them(u[:,:3].astype('<i2').tobytes()),'k':them(u[:,3:6].astype('i1').tobytes()),'u':them(u[:,6:8].astype('<u2').tobytes())}
        else:
            no=np.empty(nv*3,np.float32); me.vertices.foreach_get('normal',no); ix=tr
            if n in('tranh','manhinh'):
                uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); co=co[tr]; no=no.reshape(-1,3)[tr].ravel(); nv=len(co); ix=np.arange(nv)
                for b in('ngay','toi'): mau[n,b]=mau[n,b][tr]
            e={'n':n,'v':nv,'p':them(np.round(co*P).astype('<i2').tobytes()),'k':them(np.round(no.reshape(-1,3)*127).astype('i1').tobytes())}
            if n in('tranh','manhinh'): e['x']=them((uv*65535).round().astype('<u2').tobytes())
            if n!='kinh':
                for b in('ngay','toi'): e['a' if b=='ngay' else 't']=them((np.clip(mau[n,b]/4,0,1)**(1/2.2)*255).round().astype('u1').tobytes())
        e['c']=len(ix); e['w']=4 if e['v']>65535 else 2; e['i']=them(ix.astype('<u4' if e['w']==4 else '<u2').tobytes()); dau['m'].append(e)
    dau.update(di(g)); h=json.dumps(dau,ensure_ascii=False,separators=(',',':')).encode(); h+=b' '*(-len(h)%4)
    z=gzip.compress(struct.pack('<I',len(h))+h+du,9,mtime=0); open(os.path.join(OUT,ID+'.bin'),'wb').write(z)
    print('XONG',ID,'đỉnh',sum(e['v'] for e in dau['m']),'tam giác',sum(e['c'] for e in dau['m'])//3,'KB',len(z)//1024,round(time.time()-t0),'s',flush=True)

def goc_rong(g,T_,X,Y,san,items,bx,tuong):
    """Góc quay rộng kiểu ảnh nhà: nhìn thẳng theo trục, máy lùi ra sau bức tường gần. Trả tối đa 2 góc [x,y điểm trên tường gần, hướng, bề ngang, chiều sâu]."""
    from shapely.geometry import Polygon
    idx=np.argwhere(T_); cx,cy=X[0,idx[:,1]].mean(),Y[idx[:,0],0].mean(); i=np.argmin((X[0,idx[:,1]]-cx)**2+(Y[idx[:,0],0]-cy)**2); cx,cy=float(X[0,idx[i,1]]),float(Y[idx[i,0],0])
    vach=g['tuong']
    # khu mở (khách, bếp...): không đo quá phần của phòng đó
    bx0,bx1,by0,by1=X[0,idx[:,1]].min()-.65,X[0,idx[:,1]].max()+.65,Y[idx[:,0],0].min()-.65,Y[idx[:,0],0].max()+.65
    def tia(x,y,dx,dy):
        l=LineString([(x,y),(x+dx*12,y+dy*12)]).intersection(vach); v=Point(x,y).distance(l) if not l.is_empty else 3; return max(.1,min(v,(bx1-x)*dx+(by1-y)*dy if dx+dy>0 else (bx0-x)*dx+(by0-y)*dy))
    E={0:tia(cx,cy,1,0),1:tia(cx,cy,0,1),2:tia(cx,cy,-1,0),3:tia(cx,cy,0,-1)}
    # ô chữ nhật quanh tâm phòng: đo bề ngang ở nhiều điểm để không vướng góc khuất
    def rong(h):
        dx,dy=[(1,0),(0,1),(-1,0),(0,-1)][h]; sau=E[(h+2)%4]; truoc=E[h]; t=np.linspace(-sau*.6,truoc*.8,7)
        tr=sorted(tia(cx+dx*v,cy+dy*v,-dy,dx) for v in t); ph=sorted(tia(cx+dx*v,cy+dy*v,dy,-dx) for v in t); return tr[3],ph[3],sau,truoc
    DI={'wi':3,'gl':3,'bed':3,'tv':2.4,'sofa':2.6,'kit':2.6,'tb':1.6,'bs':1.6,'sh':1.4,'wc':1.2,'wd':1,'cab':.7,'st':.8,'pl':.3,'ct':.5}; kq=[]
    for h in range(4):
        dx,dy=[(1,0),(0,1),(-1,0),(0,-1)][h]; tr,ph,sau,truoc=rong(h); w,s=tr+ph,sau+truoc; diem=0; che=0
        for k,a,d in items:
            if k not in DI or k in('ct','pl') : continue
            b=bx(a).bounds; U=[(X_-cx)*dx+(Y_-cy)*dy+sau for X_ in b[::2] for Y_ in b[1::2]]; L_=[-(X_-cx)*dy+(Y_-cy)*dx for X_ in b[::2] for Y_ in b[1::2]]   # món đồ kê sát tường gần: tủ cao thì tránh góc này, đồ thấp thì ẩn đi
            if min(U)<.25 and max(U)>(-.45 if k in('wi','gl') else .12) and max(L_)>-ph and min(L_)<tr and k!='tb':
                if k in('wi','gl'): che=max(che,.42)
                elif k in('wd','kit','ke','sh','st'): diem-=4
                elif k=='bed': diem-=1.5
                elif k!='tv': che=max(che,min(1.15,max(U)+.18))
                else: che=max(che,min(.7,max(U)+.15))
            c=bx(a).centroid; u=(c.x-cx)*dx+(c.y-cy)*dy; v=-(c.x-cx)*dy+(c.y-cy)*dx
            if -ph-.35<v<tr+.35 and -sau-.2<u<truoc+.35: diem+=(2.4 if k=='bed' and d and {'u':1,'d':3,'l':2,'r':0}[d]==h else 0)+DI[k]*(.15+.85*max(0,min(1,(u+sau)/s)))*(1.25 if d and k in('bed','sofa') and u>0 else 1)
        lech=(tr-ph)/2; x,y=cx-dx*sau-dy*lech,cy-dy*sau+dx*lech; kq.append((diem+.35*min(s,6)/max(w,1),[round(x,2),round(y,2),round(h*math.pi/2,4),round(w,2),round(s,2),round(che,2)]))
    kq.sort(key=lambda z:-z[0]); return [kq[0][1]]+([kq[1][1]] if kq[1][0]>kq[0][0]*.6 else [])

def sua_dau(g):
    """DAU=1: chỉ tính lại vùng đi và góc quay trong phần đầu tệp .bin, không dựng lại ánh sáng."""
    p=os.path.join(g['M'].ROOT,'matbang','3d',g['ID']+'.bin'); z=gzip.decompress(open(p,'rb').read()); n=struct.unpack('<I',z[:4])[0]; d=json.loads(z[4:4+n]); d.update(di(g)); h=json.dumps(d,ensure_ascii=False,separators=(',',':')).encode(); h+=b' '*(-len(h)%4)
    open(p,'wb').write(gzip.compress(struct.pack('<I',len(h))+h+z[4+n:],9,mtime=0)); print([(r[0],[q[5] for q in r[8]]) for r in d['r']])

def di(g):
    """Vùng đi được (lưới 8 cm), điểm đứng ngắm đẹp nhất và hướng nhìn của từng phòng."""
    M,ID,items,san,phong,mo,bx,px,py,W,m=[g[k] for k in 'M ID items san phong mo bx px py W m'.split()]
    vat=[]
    for k,a,d in items:
        if k in('do','wi','gl','wl','wx','rug','sh'): continue
        if k=='pl': vat.append(Point(px(a[0]),py(a[1])).buffer(.12))
        elif k=='ct': vat.append(Point(px(a[0]),py(a[1])).buffer(a[2]*m))
        else: vat.append(bx(a).buffer(.16 if k=='tb' else 0))
    vat+=g['VATCAN']
    vach=unary_union([bx(a) for k,a,d in items if k=='wl'] or [Point(999,999).buffer(.01)])
    cua=[]
    for k,a,d in items:
        if k=='do':
            b=bx(a); x0,y0,x1,y1=b.bounds; cua.append(box(x0+.03,(y0+y1)/2-W-.35,x1-.03,(y0+y1)/2+W+.35) if x1-x0>y1-y0 else box((x0+x1)/2-W-.35,y0+.03,(x0+x1)/2+W+.35,y1-.03))
    thoang=san.difference(vach)
    R=.17
    dd=unary_union([thoang.buffer(-R)]+[c.intersection(san.union(bx_)).buffer(-R*.8) for c,bx_ in [(c,c) for c in cua+g['MOLUA']]]).difference(unary_union(vat).buffer(R) if vat else Point(999,999)).difference(unary_union(g['CANH']).buffer(.05) if g['CANH'] else Point(999,999))
    x0,y0,x1,y1=san.bounds; q=.08; nx,ny=int((x1-x0)/q)+1,int((y1-y0)/q)+1
    from shapely import contains_xy
    X,Y=np.meshgrid(x0+(np.arange(nx)+.5)*q,y0+(np.arange(ny)+.5)*q); G=contains_xy(dd,X,Y)
    from scipy import ndimage as nd
    lb,n=nd.label(G,np.ones((3,3))); chinh=1+int(np.argmax([(lb==i+1).sum() for i in range(n)]))
    # phòng: khu mở gồm nhiều nhãn (khách, bếp, sảnh), lấy theo nhãn trong bản vẽ
    vung=dict(phong); r=[]; tuong_=g['tuong'].difference(g['cat']) if g['cat'] is not None else g['tuong']
    khoi_v=[bx(a).bounds for k,a,d in items if k in('wd',)]
    can=thoang.difference(unary_union(g['CANH']) if g['CANH'] else Point(999,999)).difference(unary_union([box(*b) for b in khoi_v]) if khoi_v else Point(999,999))
    nh=[(k,px(x),py(y)) for k,x,y in M.T[ID]['nhan']]   # nhãn trong khu mở (khách, bếp, sảnh...)
    gan=np.argmin([np.hypot(X-x,Y-y) for _,x,y in nh],0) if nh else None
    ds=[(k,p,None) for k,p in vung.items()]+([(k,mo,(i,x,y)) for i,(k,x,y) in enumerate(nh)] if nh else [('O',mo,None)])
    for k,p,o in ds:
        T_=contains_xy(p,X,Y)&G
        if o:
            q_=T_&(gan==o[0]); T_=q_ if q_.any() else T_
        ok=T_&(lb==chinh); lien=bool(ok.any()); T_=ok if lien else T_
        if not T_.any(): continue
        dt=float(p.area) if not o else float((contains_xy(p,X,Y)&(gan==o[0])).sum()*q*q)
        idx=np.argwhere(T_); idx=idx[::max(1,len(idx)//160)]; tot=None; bd=can.intersection(p.buffer(.02)).buffer(.001)
        bd=max(bd.geoms,key=lambda z:z.area) if hasattr(bd,'geoms') else bd; vien=bd.boundary
        do_=[bx(a).centroid for j,a,_ in items if j in({'W':('wc','bs','sh'),'B':('kit',),'L':('tv','sofa'),'O':('tv','sofa'),'K':('tv','sofa'),'P':('tv','bed')}.get(k[0],())) and p.buffer(.1).contains(bx(a).centroid)]   # WC, bếp: đứng xa nhìn về thiết bị
        tx,ty=(sum(c.x for c in do_)/len(do_),sum(c.y for c in do_)/len(do_)) if do_ else (0,0)
        for j,i in idx:
            x,y=X[j,i],Y[j,i]; dai=[]
            for t in range(36):
                an=t*math.pi/18; f=LineString([(x,y),(x+15*math.cos(an),y+15*math.sin(an))]).intersection(vien); dai.append(min(7,Point(x,y).distance(f)) if not f.is_empty else 0)
            dai=np.array(dai); w=np.array([(lambda v:np.minimum(v,6).mean()*min(1,v.min()/.9))(dai[[(t+z)%36 for z in range(-4,5)]]) for t in range(36)]); t=int(w.argmax()); d_=w[t]
            if do_:
                an=math.atan2(ty-y,tx-x); t=round(an/math.pi*18)%36; d_=min(math.hypot(tx-x,ty-y),2.6 if k[0] in 'WB' else 4.2)*min(1,dai[[(t+z)%36 for z in range(-2,3)]].min()/.9)+.25*min(w[t],2)
            if tot is None or d_>tot[0]: tot=(float(d_),round(float(x),2),round(float(y),2),round(t*math.pi/18,3))
        c=Point(o[1],o[2]) if o else p.representative_point(); r.append([k,tot[1],tot[2],tot[3],round(c.x,2),round(c.y,2),int(lien),round(dt,1),goc_rong(g,T_,X,Y,san,items,bx,tuong_)])
    bits=np.packbits(G.ravel()).tobytes().hex()
    b=san.bounds
    return {'r':r,'g':[round(x0,3),round(y0,3),q,nx,ny,bits],'b':[round(v,2) for v in b]}
