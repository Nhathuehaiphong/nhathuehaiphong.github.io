#!/usr/bin/env python3
"""Đọc lịch của bên MP (file .xlsx xuất từ Google Sheet) và cập nhật homestay/data.json.
Dùng:  python3 -I scripts/homestay_mp.py lich.xlsx homestay/data.json
Chỉ ghi khoảng giờ trống/kín. KHÔNG ghi tên khách, tên bên cho thuê, SĐT, hoa hồng hay mã căn đầy đủ.
Màu đỏ ở cột ngày = ngày lễ. Ô gộp = khách ở nhiều đêm. "15h out" = trả muộn. "13h-18h" = thuê theo giờ."""
import openpyxl,re,json,sys,hashlib,datetime as D
SRC,DST=sys.argv[1:3]  # chạy ngay sau khi tải lịch, vì giờ cập nhật lấy theo lúc chạy
NOW=D.datetime.now(D.timezone(D.timedelta(hours=7)))
wb=openpyxl.load_workbook(SRC);T0=D.datetime(NOW.year,NOW.month,NOW.day)
SHEETS=[w.title for w in wb if re.match(r'^\d{1,2}/?20\d\d$',w.title) and (int(re.sub(r'\D','',w.title)[-4:]),int(re.sub(r'\D','',w.title)[:-4]))>=(((T0-D.timedelta(days=1)).year),(T0-D.timedelta(days=1)).month)]
SHEETS.sort(key=lambda t:(re.sub(r'\D','',t)[-4:],int(re.sub(r'\D','',t)[:-4])))
assert SHEETS,'Không thấy sheet tháng nào'
key=lambda u:hashlib.sha1(u.encode()).hexdigest()[:8]

occ={};days={};typ={};odd=[]
def col(c):
    return c.fill.fgColor.rgb[2:] if c.fill.fill_type and c.fill.fgColor.type=='rgb' else ''
for n in SHEETS:
    w=wb[n];mg={}
    for m in w.merged_cells.ranges:
        for r in range(m.min_row,m.max_row+1):
            for c in range(m.min_col,m.max_col+1):mg[(r,c)]=(m.min_row,m.min_col)
    cur=None;hdr=[]
    for c in range(3,24):
        v=w.cell(17,c).value;cur=v or cur;u=w.cell(18,c).value
        if u and re.match(r'^\d',str(u)):
            u=re.sub(r'\s*\(\d+\)','',str(u)).strip();hdr.append((c,u));typ.setdefault(u,cur)
            if typ[u]!=cur:odd.append((n,u,typ[u],cur))
    assert len(hdr)>5,'Sheet đổi cách trình bày: '+n
    for r in range(19,51):
        d=w.cell(r,2).value
        if not isinstance(d,D.datetime):continue
        k=(d-T0).days
        if k<-1:continue
        days[k]=(d.strftime('%Y-%m-%d'),'le' if col(w.cell(r,2))=='EA9999' else '')
        for c,u in hdr:
            a=mg.get((r,c),(r,c));cell=w.cell(*a);t=re.sub(r'\s+',' ',str(cell.value or '')).strip();b=occ.setdefault(u,{})
            fill=col(cell);busy=[];night=False
            rg=[(int(x),int(y)) for x,y in re.findall(r'(\d{1,2})\s*[hr]?\d*\s*-\s*(\d{1,2})\s*[hr]',t)]
            out=[int(x) for x in re.findall(r'(\d{1,2})\s*h\d*\s*out',t)];inn=[int(x) for x in re.findall(r'(\d{1,2})\s*h\d*\s*in',t)]
            if (r,c)in mg and not rg: night=True
            elif t or fill not in('','FFFFFF'):
                rest=re.sub(r'\d{1,2}\s*h\d*\s*out\s*,?','',t).strip()
                night=bool(inn) or (not rg and bool(rest or (fill not in('','FFFFFF') and not t)))
            b[k]=dict(a=(n,)+a if (r,c)in mg else None,night=night,inn=inn[-1] if inn else 14,out=out[0] if out else None,rg=rg)
SO={'7806596a': 1, '5eccc1b4': 2, '25487a1b': 3, '21b5f2e9': 4, 'da678cb0': 5, '2e1b5949': 6, '369da4e9': 7, 'b567fbf0': 8, '6b8259c9': 9, '2fdf2cdb': 10, 'f6935abf': 11, '1316362c': 12, '3809ba30': 13, '3e347043': 14, '83571be6': 15, '751ac7ff': 16, '12bb8a70': 17, 'b4b980a5': 18, '9b3f06a7': 19}
last=max(days);out=[]
AREA={'10':44.9,'15':48.2,'12A':52.7,'12':52.7,'16':62,'17':61.7,'05':66.2,'07':64.9,'06':66.2,'19':65.2,'03':65,'23':63.9,'18':76.1,'20':76.1,'09':61.8,'01':44.9,'02':61.8,'04':64.9,'08':65,'11':64.2,'14':64.5,'21':70.1,'22':70.7,'24':52.7,'25':50.2,'26':64.2}
for u,b in occ.items():
    iv=[]
    for k in range(-1,last+1):
        x=b.get(k)
        if x is None: iv.append([k*24+12,k*24+36,'x']);continue
        if x['night']:
            y=b.get(k+1) or {};same=x['a'] and y.get('a')==x['a'];iv.append([k*24+x['inn'],(k+1)*24+(24 if same else y.get('out') or 12),''])
        for s,e in x['rg']:iv.append([k*24+s,k*24+e,''])
        if x['out'] and not(b.get(k-1)or{}).get('night'):iv.append([k*24,k*24+x['out'],''])
    iv.sort();m=[]
    for s,e,_ in iv:
        if e<=0:continue
        s=max(s,0)
        if m and s<=m[-1][1]:m[-1][1]=max(m[-1][1],e)
        else:m.append([s,e])
    code,tw=u.split();o=re.match(r'^(\d{1,2}[AB]?)(\d\d[AB]?)$',code) if code!='12A05' else re.match(r'(12A)(05)',code)
    if key(u) not in SO:print('CĂN MỚI chưa có số, bỏ qua:',u);continue
    fl,ap=o.groups();out.append(dict(so='MP-%02d'%SO[key(u)],f=fl,tw=tw,t=re.sub(r'\s*\(.*','',typ[u]),dt=AREA.get(ap),b=m))
out.sort(key=lambda x:x['so'])
d=json.load(open(DST,encoding='utf-8'));b=next(x for x in d['ben'] if x['id']=='mp')
old={c['so']:c for c in b.get('can',[])}
for c in out:
    for k in('im','qd','gia','them','duan','dd','dc','tn','gan','luu'):  # giữ ảnh, quy định riêng, giá riêng đã có của từng căn
        if k in old.get(c['so'],{}):c[k]=old[c['so']][k]
b.update(t0=T0.strftime('%Y-%m-%d'),last=last,cap=NOW.strftime('%Y-%m-%dT%H:%M:00+07:00'),le=[v[0] for v in days.values() if v[1]],can=out)
with open(DST,'w',encoding='utf-8') as fo:json.dump(d,fo,ensure_ascii=False,indent=None,separators=(',',':'))
print('MP:',len(out),'căn, lịch tới',list(days.values())[-1][0])
