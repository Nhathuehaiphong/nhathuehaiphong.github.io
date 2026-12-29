"""Chi tiết trang trí chỉ dùng cho mô hình đi vào xem (WEB=1): trần giật cấp + LED, lam gỗ sau tivi, tranh, gương, đèn thả, phụ kiện bếp...
Hàm lam(g) nhận biến của dung_3d.py; đèn thật ghi vào g['DEN'] = (loại, vị trí, cỡ, hướng, công suất tối, công suất ngày)."""
import math, re, random
from shapely.geometry import box, Point, Polygon, LineString
from shapely.ops import unary_union

def lam(g):
    hop,tru,cay,goi,dun,khung,canh,tuong,san,phong,mo,cat,V,mat,go,W,HT,CAO,px,py,bx,ten,cb,items=[g[k] for k in 'hop tru cay goi dun khung canh_tuong tuong san phong mo cat V mat go W HT CAO px py bx ten cb items'.split()]
    rd=random.Random(7); DEN=g['DEN']; VC=g['VATCAN']
    import do_web, bpy
    TD=[]   # chỗ tường đã có đồ trang trí
    def ghi(f,u,v0,v1): q=f(u-.06,u+.2,v0,v1); TD.append(box(min(q[0],q[2]),min(q[1],q[3]),max(q[0],q[2]),max(q[1],q[3])))
    ZT=HT-.15 if not g['TREN'] else 2.32   # mặt dưới trần giật cấp
    CUA=unary_union([bx(a).buffer(.02) for k,a,d in items if k=='do']+([cb] if cb else []))
    HO=unary_union([bx(a) for k,a,d in items if k in('do','wi','gl')]+g['cheo']+([cb] if cb else [])).buffer(.02)
    vat=unary_union([bx(b) for j,b,_ in items if j not in('do','wi','gl','wl','wx','pl','ct','rug')]+[Point(px(b[0]),py(b[1])).buffer(b[2]*g['m']) for j,b,_ in items if j=='ct']+g['CANH'])
    # ---- len chân tường
    for P in [mo]+[p for k,p in phong.items() if k[0] in 'NS']: dun(P.difference(P.buffer(-.013,join_style=2)).difference(HO.buffer(.05)),0,.09,'cua')
    if not g['TREN']:
        # ---- trần giật cấp, LED hắt, đèn âm trần
        for k,P in [('O',mo)]+[(k,p) for k,p in phong.items() if k[0]=='N']:
            for q in (P.geoms if hasattr(P,'geoms') else [P]):
                tr=q.buffer(-.42,join_style=2).buffer(-.35,join_style=2).buffer(.35,join_style=2); tr=[t for t in (tr.geoms if hasattr(tr,'geoms') else [tr]) if t.area>1.2]
                U=unary_union(tr) if tr else Polygon()
                dun(q.difference(U.buffer(.06,join_style=2)),ZT,HT+.01,'tuong'); dun(U.buffer(.061,join_style=2).difference(U),ZT,ZT+.03,'tuong') if tr else None
                for t in tr:
                    dun(t.buffer(.05,join_style=2).difference(t.buffer(.025,join_style=2)),ZT+.032,ZT+.045,'led')
                    c=list(t.simplify(.02).exterior.coords)
                    for a,b in zip(c,c[1:]):
                        L=math.dist(a,b)
                        if L<.5: continue
                        n=((b[1]-a[1])/L,-(b[0]-a[0])/L); mid=((a[0]+b[0])/2,(a[1]+b[1])/2)
                        if t.contains(Point(mid[0]+n[0]*.1,mid[1]+n[1]*.1)): n=(-n[0],-n[1])   # n hướng ra ngoài khoảng trần
                        DEN.append(('RECT',(mid[0]+n[0]*.03,mid[1]+n[1]*.03,ZT+.05),(L*.96,.03),(-n[0]*.55,-n[1]*.55,.85),4.2*L,2.6*L,math.atan2(b[1]-a[1],b[0]-a[0])))
                vong=q.buffer(-.21,join_style=2)
                for v in (vong.geoms if hasattr(vong,'geoms') else [vong]):
                    if v.is_empty: continue
                    R=v.exterior; n=max(2,round(R.length/1.5)); da=[]
                    for i in range(n):
                        p=R.interpolate((i+.5)/n,True)
                        if U.buffer(.12).contains(p) or any(p.distance(z)<.8 for z in da): continue
                        da.append(p); tru(p.x,p.y,ZT-.006,ZT+.002,.05,'kim',bo=0); tru(p.x,p.y,ZT-.008,ZT-.004,.036,'led',bo=0); DEN.append(('SPOT',(p.x,p.y,ZT-.02),.03,(0,0,-1),13,5.5,0))
        for k,P in phong.items():
            if k[0] in 'WGS':
                c=P.representative_point(); tru(c.x,c.y,HT-.035,HT-.002,.14,'led',bo=0); tru(c.x,c.y,HT-.03,HT,.15,'cua',bo=0); DEN.append(('DISK',(c.x,c.y,HT-.05),.28,(0,0,-1),{'W':20,'G':10,'S':14}[k[0]]*min(1.3,max(.6,P.area/4)),{'W':15,'G':0,'S':10}[k[0]],0))
    def mat_tuong(f,R,v=None):
        """Khoảng từ lưng đồ tới mặt tường (âm = lùi ra sau); None nếu sau lưng không có tường."""
        for i in range(0,30):
            u=.02-i*.01; q=f(u-.001,u,(R/2 if v is None else v)-.001,(R/2 if v is None else v)+.001)
            if tuong.contains(Point((q[0]+q[2])/2,(q[1]+q[3])/2)): return u
    def trong_lo(q): return box(min(q[0],q[2]),min(q[1],q[3]),max(q[0],q[2]),max(q[1],q[3])).intersects(HO)
    def tuong_dac(f,u,v0,v1):
        """Dải tường sau lưng món đồ có đặc, không vướng cửa."""
        q=f(u-.06,u-.03,v0,v1); b=box(min(q[0],q[2]),min(q[1],q[3]),max(q[0],q[2]),max(q[1],q[3])); return tuong.buffer(.005).contains(b) and not b.intersects(HO)
    def tam(f,u,v0,v1,z0,z1,o_,mt):
        """Tấm phẳng có ảnh: o_ là ô trong tệp tex/tranh.webp (lưới 4 cột x 2 hàng; ô 6 = hai ô ngang)."""
        if g['TREN'] and o_!=6: return
        P=[f(u,u,v,v)[:2]+(z,) for v,z in ((v0,z0),(v1,z0),(v1,z1),(v0,z1))]; c,h=o_%4,o_//4; w=2 if o_==6 else 1; e=.004; U=[(c/4+e,1-(h+1)/2+e),((c+w)/4-e,1-(h+1)/2+e),((c+w)/4-e,1-h/2-e),(c/4+e,1-h/2-e)]
        me=bpy.data.meshes.new('tr'); me.from_pydata(P,[],[(0,1,2,3)]); me.update(); n=me.polygons[0].normal; q0,q1=f(0,0,0,0),f(1,1,0,0); ra=(q1[0]-q0[0],q1[1]-q0[1])
        if n.x*ra[0]+n.y*ra[1]<0: me=bpy.data.meshes.new('tr'); me.from_pydata(P,[],[(3,2,1,0)]); me.update(); U=[U[2],U[3],U[0],U[1]]
        l=me.uv_layers.new(name='T')
        for i in range(4): l.data[i].uv=U[i]
        g['obj'](me,'tr',mt)
    def tranh(f,u,v0,v1,z0,z1,kieu):
        ghi(f,u,v0,v1)
        for q in ((v0,v0+.018,z0,z1),(v1-.018,v1,z0,z1),(v0,v1,z0,z0+.018),(v0,v1,z1-.018,z1)): hop(*f(u,u+.035,q[0],q[1]),q[2],q[3],'tu',.002)
        hop(*f(u,u+.018,v0+.01,v1-.01),z0+.01,z1-.01,'to4',.001); m_=.02; tam(f,u+.0195,v0+m_,v1-m_,z0+m_,z1-m_,kieu%6,'tranh')
    so=0
    for k,a,d in items:
        if k in('do','wi','gl','wl','wx','pl','ct','rug'): continue
        x0,x1=px(a[0]),px(a[2]); y0,y1=py(a[3]),py(a[1]); w,h=x1-x0,y1-y0; ng=w>h; so+=1
        if k=='bed':
            f,D,R=khung(a,d); u=mat_tuong(f,R)
            if u is None: continue
            v0,v1=-.55,R+.55
            while v1-v0>R and not tuong_dac(f,u,v0,v1): v0+=.05; v1-=.05
            if v1-v0>R*.9 and tuong_dac(f,u,v0,v1):   # ốp đầu giường: nệm ô dọc + nẹp đồng, tranh phía trên
                n=max(4,round((v1-v0)/.24)); L=(v1-v0)/n
                for i in range(n): 
                    for z0,z1 in ((.1,.52),(.526,.98),(1.03,1.45)): hop(*f(u,u+.045,v0+i*L+.003,v0+(i+1)*L-.003),z0,z1,'nap2',.018,3)
                hop(*f(u,u+.05,v0,v1),1.452,1.468,'dong',.002); ghi(f,u,v0,v1)
                if R>1.2: tranh(f,u,R/2-.62,R/2-.04,1.62,2.26,so*2); tranh(f,u,R/2+.04,R/2+.62,1.62,2.26,so*2+1)
                else: tranh(f,u,R/2-.35,R/2+.35,1.62,2.2,1)
        elif k=='sofa':
            f,D,R=khung(a,d); u=mat_tuong(f,R)
            if u is not None and tuong_dac(f,u,R/2-.75,R/2+.75): tranh(f,u,R/2-.75,R/2-.05,1.2,2.05,so); tranh(f,u,R/2+.05,R/2+.75,1.2,2.05,so+1)
            for v in (R+.24,-.24):   # đèn cây
                q=f(.22,.24,v-.01,v+.01); p=Point((q[0]+q[2])/2,(q[1]+q[3])/2)
                if san.buffer(-.16).contains(p) and not vat.intersects(p.buffer(.17)) and not HO.intersects(p.buffer(.55)) and not any(j=='pl' and p.distance(Point(px(b[0]),py(b[1])))<.45 for j,b,_ in items):
                    tru(p.x,p.y,0,.025,.14,'dong'); tru(p.x,p.y,.02,1.5,.011,'dong',bo=0); tru(p.x,p.y,1.42,1.72,.19,'denlen',.14); DEN.append(('POINT',(p.x,p.y,1.35),.12,None,16,0,0)); VC.append(p.buffer(.15)); break
        elif k=='tv':
            c=canh(x0,y0,x1,y1); f,D,R=khung(a,c); u=mat_tuong(f,R)
            if u is None: continue
            v0,v1=-.35,R+.35
            while v1-v0>.9 and not tuong_dac(f,u,v0,v1):
                if not tuong_dac(f,u,v0,v0+.05): v0+=.05
                elif not tuong_dac(f,u,v1-.05,v1): v1-=.05
                else: v0+=.05; v1-=.05
            if v1-v0>=.9 and tuong_dac(f,u,v0,v1):   # lam gỗ đứng, khe tối, LED hai mép
                ghi(f,u,v0-.05,v1+.05); hop(*f(u,u+.008,v0,v1),.0,ZT,'nen',.001); n=round((v1-v0)/.062); L=(v1-v0)/n
                for i in range(n): hop(*f(u+.006,u+.028,v0+i*L+.009,v0+(i+1)*L-.009),.0,ZT,'lam',.003)
                for v,s in ((v0,-1),(v1,1)):
                    hop(*f(u,u+.012,v+(-.014 if s<0 else .002),v+(-.002 if s<0 else .014)),.09,ZT,'led',.001); q=f(u+.05,u+.06,v+s*.04-.005,v+s*.04+.005); DEN.append(('POINT',((q[0]+q[2])/2,(q[1]+q[3])/2,1.5),.25,None,3.5,0,0))
            n=max(2,round(R/.5))   # khe cánh kệ tivi
            for i in range(1,n): hop(*f(D-.002,D+.003,R*i/n-.003,R*i/n+.003),.19,.49,'nen',.0005)
            LV=min(R*.8,1.35); tam(f,.0545,R/2-LV/2+.02,R/2+LV/2-.02,.585,1.275,6,'manhinh') if u is not None else None
            hop(*f(D*.35,D*.35+.09,R/2-.42,R/2+.42),.5,.56,'den',.012); p=f(D*.5,D*.5,R*.12,R*.12); do_web.binh(g,p[0],p[1],.5,.26,.07,'to5',6)
            q=f(.1,.2,R*.8,R*.8+.2); hop(*q,.5,.525,'to2',.003); hop(q[0]+.01,q[1]+.01,q[2]-.02,q[3]-.01,.525,.548,'to4',.003); q=f(.12,.121,R*.93,R*.93+.001); tru(q[0],q[1],.5,.72,.045,'to1',.028)
        elif k=='wd':
            c=canh(x0,y0,x1,y1); f,D,R=khung(a,c); n=max(2,round(R/.55)); L=R/n
            for i in range(n): v=(i+1)*L-.035 if i%2==0 else i*L+.035; hop(*f(D+.02,D+.036,v-.006,v+.006),.85,1.25,'dong',.002)
            hop(*f(0,D,0,R),2.215,2.36,'trang',.004)
        elif k=='cab':
            c=canh(x0,y0,x1,y1); f,D,R=khung(a,c); u=mat_tuong(f,R); n=max(1,round(R/.45))
            for i in range(n):
                for z in (.27,.52): hop(*f(D-.002,D+.003,R*i/n+.01,R*(i+1)/n-.01),z-.002,z+.002,'nen',.0005)
                for z in (.16,.4,.64): hop(*f(D,D+.016,R*(i+.5)/n-.05,R*(i+.5)/n+.05),z-.005,z+.005,'dong',.002)
            p=f(D*.5,D*.5,R*.8,R*.8); do_web.sach(g,p[0],p[1],.765,3,ng); p=f(D*.45,D*.45,R*.18,R*.18); tru(p[0],p[1],.76,.785,.07,'dong'); tru(p[0],p[1],.78,1.02,.01,'dong',bo=0); tru(p[0],p[1],1.0,1.2,.13,'denlen',.09); DEN.append(('POINT',(p[0],p[1],1.0),.09,None,2.6,0,0))
            if u is not None and R>.6 and tuong_dac(f,u,R/2-.3,R/2+.3):   # gương tròn trên tủ
                ghi(f,u,R/2-.3,R/2+.3)
                q=f(u,u+.02,R/2-.3,R/2+.3); hop(*f(u,u+.018,R/2-.3,R/2+.3),1.05,1.85,'dong',.004); hop(*f(u+.016,u+.022,R/2-.285,R/2+.285),1.065,1.835,'guong',.001)
        elif k=='tb':
            cx,cy=(x0+x1)/2,(y0+y1)/2; L=max(w,h); n=3 if L>1.15 else 2 if L>.85 else 1
            for i in range(n):
                t=(i-(n-1)/2)*min(.42,L/n); x,y=(cx+t,cy) if ng else (cx,cy+t); z=1.62+(.12 if i%2 else 0); tru(x,y,z+.18,HT,.004,'den',bo=0); tru(x,y,z,z+.18,.11,'dong',.035); tru(x,y,z-.012,z+.03,.045,'led',bo=0); DEN.append(('POINT',(x,y,z-.06),.06,None,7,0,0))
        elif k=='kit':
            dd={'u':'d','d':'u','l':'r','r':'l'}[d]; f,D,R=khung(a,dd); u=mat_tuong(f,R)
            n=max(1,round(R/.5))
            for i in range(n+1):
                v=min(max(R*i/n,.004),R-.004); hop(*f(D-.034,D-.026,v-.003,v+.003),.09,.8,'nen',.0005)
            for i in range(n): hop(*f(D-.03,D-.014,R*(i+.5)/n-.08,R*(i+.5)/n+.08),.74,.752,'dong',.002)
            if D>=.45 and R>=.85:
                hop(*f(0,.012,0,R),.86,1.5,'da',.001); hop(*f(.3,.315,.02,R-.02),1.488,1.5,'led',.001)
                q=f(.2,.21,R/2-.01,R/2+.01); DEN.append(('POINT',((q[0]+q[2])/2,(q[1]+q[3])/2,1.42),.15,None,8,2,0))
                for i in range(n+1): v=min(max(R*i/n,.004),R-.004); hop(*f(.338,.344,v-.003,v+.003),1.5,2.25,'nen',.0005)
                hop(*f(0,.36,0,R),2.25,2.36,'tu' if ng else 'tun',.003)
                hv=R*.64; hop(*f(D-.032,D-.022,hv+.02,min(R,hv+.58)),.12,.7,'den',.004); hop(*f(D-.022,D-.005,hv+.06,min(R,hv+.58)-.04),.62,.632,'kim',.002); hop(*f(.02,.46,hv,min(R,hv+.6)),1.44,1.5,'kim',.004)
                p=f(.2,.2,R*.9,R*.9); q=f(.1,.36,R*.9-.12,R*.9+.1)
                if R>1.8: hop(*q,.86,1.17,'den',.02); hop(*f(.36,.372,R*.9-.09,R*.9+.07),1.05,1.13,'kim',.004); tru(*f(.42,.42,R*.9-.01,R*.9-.01)[:2],.86,.93,.035,'su',.04)   # máy pha cà phê
                q=f(.035,.055,R*.5-.02,R*.5+.2); hop(*q,.86,1.2,'sang',.008); q=f(.06,.078,R*.5+.08,R*.5+.27); hop(*q,.86,1.1,'tu',.008)   # thớt dựng
                p=f(.24,.24,R*.42,R*.42); tru(p[0],p[1],.862,.91,.07,'to4',.12)
                for i in range(5): an=i*1.256; tru(p[0]+.05*math.cos(an),p[1]+.05*math.sin(an),.885,.945,.034,('to1','to5','to3')[i%3],.03,bo=.01)
                for i in range(3): q=f(.08,.081,R*.06+i*.09,R*.06+i*.09+.001); tru(q[0],q[1],.86,.86+(.2,.15,.24)[i],.032,('to5','chau','to1')[i],.026)
        elif k=='bs':
            f,D,R=khung(a,d); u=mat_tuong(f,R)
            if u is not None and tuong_dac(f,u,.04,R-.04):
                hop(*f(u,u+.015,.03,R-.03),1.08,1.92,'led',.002); hop(*f(u+.012,u+.03,.045,R-.045),1.095,1.905,'guong',.001); q=f(u+.12,u+.13,R/2-.01,R/2+.01); DEN.append(('POINT',((q[0]+q[2])/2,(q[1]+q[3])/2,1.5),.3,None,6,3,0))
            q=f(D-.018,D+.0,R*.1,R*.9); hop(*f(D,D+.014,R*.35,R*.65),.7,.712,'dong',.002)
            for i,(m_,z) in enumerate((('to3',.14),('chau',.1))): q=f(.09,.091,R*.88-i*.08,R*.88-i*.08+.001); tru(q[0],q[1],.83,.83+z,.024,m_,.02)
        elif k=='sh':
            cx,cy=(x0+x1)/2,(y0+y1)/2; best=min(((Point(cx,cy).distance(tuong.intersection(LineString([(cx,cy),(cx+dx*2,cy+dy*2)]))) if tuong.intersects(LineString([(cx,cy),(cx+dx*2,cy+dy*2)])) else 9),dx,dy) for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)))
            r_,dx,dy=best
            if r_<2: X,Y=cx+dx*(r_-.05),cy+dy*(r_-.05); tru(X,Y,1.0,2.03,.011,'kim',bo=0); hop(min(X,cx)-.009,min(Y,cy)-.009,max(X,cx)+.009,max(Y,cy)+.009,2.02,2.038,'kim',.003); hop(X-.09 if dx==0 else X-.03,Y-.09 if dy==0 else Y-.03,X+.09 if dx==0 else X+.03,Y+.09 if dy==0 else Y+.03,1.0,1.05,'kim',.008)
    # ---- khăn treo, giấy, thảm chùi chân
    for k,a,d in items:
        if k not in("bs","wc"): continue
        x0,x1=px(a[0]),px(a[2]); y0,y1=py(a[3]),py(a[1])
        if k=='bs':
            f,D,R=khung(a,d); q=f(D+.06,D+.5,R*.12,R*.88); b=box(min(q[0],q[2]),min(q[1],q[3]),max(q[0],q[2]),max(q[1],q[3])); 
            if san.contains(b) and not b.intersects(vat): do_web.nem(g,q,.0,.022,'tham',.01,0)
            p=f(D*.5,D*.5,R*.16,R*.16)
            for i in range(2): do_web.nem(g,f(D*.3,D*.3+.17,R*.05+.0,R*.05+.13),.832+i*.045,.875+i*.045,'khan',.02,.006,n=3)
        if k=='wc':
            f,D,R=khung(a,d); u=mat_tuong(f,R)
            if u is not None and tuong_dac(f,u,R/2-.3,R/2+.3):
                hop(*f(u,u+.14,R/2-.3,R/2+.3),1.3,1.33,'tu',.004); p=f(u+.07,u+.07,R/2-.18,R/2-.18); do_web.binh(g,p[0],p[1],1.33,.17,.05,'to5',4)
                for i in range(3): do_web.nem(g,f(u+.01,u+.13,R/2+.02,R/2+.24),1.33+i*.05,1.378+i*.05,('khan','to4','khan')[i],.02,.004,n=3)
    # ---- phào chỉ trên mảng tường trống
    cao=unary_union([bx(b).buffer(.04) for j,b,_ in items if j in('wd','kit','ke','st')]+TD+[HO.buffer(.09)]+[c.buffer(.03) for c in g['CANH']]+[bx(b).buffer(.68).difference(bx(b).buffer(-.001)) for j,b,_ in items if j in('wi','gl')])
    for P in [mo]+[p for k,p in phong.items() if k[0]=='N']:
        for q in (P.geoms if hasattr(P,'geoms') else [P]):
            c=list(q.simplify(.01).exterior.coords)
            for a_,b_ in zip(c,c[1:]):
                L=math.dist(a_,b_)
                if L<.7: continue
                t=((b_[0]-a_[0])/L,(b_[1]-a_[1])/L); n=(-t[1],t[0])
                if not q.contains(Point((a_[0]+b_[0])/2+n[0]*.05,(a_[1]+b_[1])/2+n[1]*.05)): n=(-n[0],-n[1])
                def o4(s0,s1,e0,e1): xs=[a_[0]+t[0]*s+n[0]*e for s in(s0,s1) for e in(e0,e1)]; ys=[a_[1]+t[1]*s+n[1]*e for s in(s0,s1) for e in(e0,e1)]; return min(xs),min(ys),max(xs),max(ys)
                if min(abs(t[0]),abs(t[1]))>.01: continue
                N_=int(L/.05); tr=[not box(*o4(i*.05,(i+1)*.05,.005,.1)).intersects(cao) and tuong.buffer(.01).contains(box(*o4(i*.05,(i+1)*.05,-.04,-.02))) for i in range(N_)]; i=0
                while i<N_:
                    if not tr[i]: i+=1; continue
                    j=i
                    while j<N_ and tr[j]: j+=1
                    s0,s1=i*.05+.1,j*.05-.1; i=j
                    if s1-s0<.42: continue
                    m_=max(1,round((s1-s0)/.95)); W_=(s1-s0+.1)/m_
                    for v in range(m_):
                        p0=s0+v*W_; p1=p0+W_-.1
                        for z0,z1 in ((.22,.78),(.88,ZT-.14)):
                            for q_ in ((p0,p0+.02,z0,z1),(p1-.02,p1,z0,z1),(p0,p1,z0,z0+.02),(p0,p1,z1-.02,z1)): hop(*o4(q_[0],q_[1],-.002,.013),q_[2],q_[3],'phao',.003)
    # ---- đèn ngủ, tay nắm cửa
    for x,y,z in g['DENNGU']: DEN.append(('POINT',(x,y,z+.3),.09,None,2.6,0,0))
    for c in g['CANH']:
        x0,y0,x1,y1=c.bounds; ngx=x1-x0>y1-y0; # tay nắm ở đầu xa bản lề
        xa=max(((x0,y0),(x1,y1)),key=lambda p:Point(p).distance(CUA)); 
        for s in (-1,1):
            if ngx: X=xa[0]+(.07 if xa[0]==x0 else -.07); Y=(y0+y1)/2+s*.045; hop(X-.012,min(Y,(y0+y1)/2),X+.012,max(Y,(y0+y1)/2),.98,1.004,'dong',.002); hop(X-.012,Y-.008,X+(.12 if xa[0]==x0 else -.12),Y+.008,.98,1.004,'dong',.003)
            else: Y=xa[1]+(.07 if xa[1]==y0 else -.07); X=(x0+x1)/2+s*.045; hop(min(X,(x0+x1)/2),Y-.012,max(X,(x0+x1)/2),Y+.012,.98,1.004,'dong',.002); hop(X-.008,Y-.012,X+.008,Y+(.12 if xa[1]==y0 else -.12),.98,1.004,'dong',.003)
        # nẹp chìm trên cánh
        for z0,z1 in ((.2,.9),(1.1,1.85)):
            for s in (-1,1):
                if ngx: Y=(y0 if s<0 else y1); hop(x0+.12,Y-.003,x1-.12,Y+.003,z0,z1,'to4',.002)
                else: X=(x0 if s<0 else x1); hop(X-.003,y0+.12,X+.003,y1-.12,z0,z1,'to4',.002)
    if cb:
        x0,y0,x1,y1=cb.bounds
        for s in(-1,1):
            if x1-x0>y1-y0: hop(x1-.16,(y0+y1)/2+s*.03,x1-.13,(y0+y1)/2+s*.075,.8,1.3,'dong',.004)
            else: hop((x0+x1)/2+s*.03,y1-.16,(x0+x1)/2+s*.075,y1-.13,.8,1.3,'dong',.004)
