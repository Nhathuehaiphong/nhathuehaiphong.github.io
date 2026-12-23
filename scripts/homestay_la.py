#!/usr/bin/env python3
"""Đọc lịch bên LA (file .xlsx) và cập nhật giờ kín trong homestay/data.json (chỉ mục "la").
Dùng:  python3 -I scripts/homestay_la.py lich.xlsx homestay/data.json
Mỗi sheet là 1 tháng ("Dec 2026"), hàng 3 là tên căn, cột A là ngày. KHÔNG ghi tên khách.
Ô có màu hoặc có chữ = có khách. "14-17h" = thuê theo giờ. Ô đỏ "out 15h" = ở đêm đó, trả 15h hôm sau.
Ô xanh lam "14h out" = khách đêm trước trả muộn trong ngày. "in 9h" = nhận từ 9h."""
import openpyxl,re,json,sys,hashlib,datetime as D
SRC,DST=sys.argv[1:3];NOW=D.datetime.now(D.timezone(D.timedelta(hours=7)));T0=D.datetime(NOW.year,NOW.month,NOW.day)-D.timedelta(days=1)
key=lambda s:hashlib.sha1(s.encode()).hexdigest()[:8]
SO={'e4b5a2b0': 'LA-01', '80cc9fea': 'LA-02', '29da9bc3': 'LA-03', 'f3751173': 'LA-04', '21a42ee2': 'LA-05', 'be98fef8': 'LA-06', 'ce1d3643': 'LA-07', '355017e3': 'LA-08', '65f40c35': 'LA-09', '57b99bb4': 'LA-10', '05460b2a': 'LA-11', '2dfb5779': 'LA-12', '06cc57f4': 'LA-13', '71c91abb': 'LA-14', 'c0236377': 'LA-15', 'df7ab41a': 'LA-16', '90f91999': 'LA-17', '00d47e0b': 'LA-18'}
M={m:i+1 for i,m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
wb=openpyxl.load_workbook(SRC);iv={};last=-1;moi=set()
def gio(s):
    m=re.match(r'(\d{1,2})(?:h(\d\d))?',s);return int(m[1]),bool(m[2] and int(m[2]))
for w in wb:
    m=re.match(r'^\s*([A-Za-z]{3})[a-z]*\s+(20\d\d)\s*$',w.title)
    if not m or m[1].lower() not in M:continue
    y,mo=int(m[2]),M[m[1].lower()]
    if D.datetime(y,mo,28)+D.timedelta(days=4)<T0:continue
    cot={}
    for c in range(3,40):
        v=str(w.cell(3,c).value or '')
        if v.upper().startswith('APARTMENT'):break
        a=re.match(r'(\d{3,4}[AB]?)\s',v)
        if a:
            if key(a[1]) in SO:cot[c]=SO[key(a[1])]
            else:moi.add(v)
    assert len(cot)>=10,'Sheet đổi cách trình bày: '+w.title
    dem=0
    for r in range(4,36):
        d=w.cell(r,1).value
        if not isinstance(d,(int,float)):continue
        try:k=(D.datetime(y,mo,int(d))-T0).days
        except ValueError:continue
        dem+=1;last=max(last,k)
        if k<-1:continue
        for c,so in cot.items():
            x=w.cell(r,c);f=x.fill.fgColor;col=(f.rgb[2:] if f.type=='rgb' else 'theme') if x.fill.fill_type else ''
            t=re.sub(r'\s+',' ',str(x.value or '')).strip().lower();b=iv.setdefault(so,[])
            if col in('','FFFFFF') and not t:continue
            rg=re.search(r'(\d{1,2}(?:h\d\d)?)\s*h?\s*-\s*(\d{1,2}(?:h\d\d)?)\s*h?',t)
            ou=re.search(r'(\d{1,2}(?:h\d\d)?)h?\s*(?:sáng\s*)?out|out\s*(\d{1,2}(?:h\d\d)?)',t);ii=re.search(r'in\s*(\d{1,2}(?:h\d\d)?)',t)
            if rg:
                s,_=gio(rg[1]);e,p=gio(rg[2]);e+=p
                if e<=s:e+=24
                b.append([k*24+s,k*24+e]);continue
            o=None
            if ou:o,p=gio(ou[1] or ou[2]);o+=p
            if o is not None and col=='00FFFF':b.append([k*24,k*24+o]);continue
            b.append([k*24+(gio(ii[1])[0] if ii else 14),(k+1)*24+max(12,o or 12)])
    assert dem>=28,'Thiếu ngày: '+w.title
assert last>=0
d=json.load(open(DST,encoding='utf-8'));B=next(x for x in d['ben'] if x['id']=='la')
for u in B['can']:
    m=[]
    for s,e in sorted(iv[u['so']]):
        s=max(0,s)
        if e<=0:continue
        if m and s-m[-1][1]<3:  # hở dưới 3 tiếng giữa hai khách thì coi như kín, không đủ thời gian cho thuê
            m[-1][1]=max(m[-1][1],e);continue
        if m and s<=m[-1][1]:m[-1][1]=max(m[-1][1],e)
        else:m.append([s,e])
    u['b']=m
B.update(t0=T0.strftime('%Y-%m-%d'),last=last,cap=NOW.strftime('%Y-%m-%dT%H:%M:00+07:00'))
json.dump(d,open(DST,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('LA:',len(B['can']),'căn, lịch tới',(T0+D.timedelta(days=last)).strftime('%d/%m/%Y'),'| cột chưa có trên web:',moi or 'không')
