#!/usr/bin/env python3
"""Đọc lịch bên LG (file .xlsx) và cập nhật giờ kín trong homestay/data.json (chỉ mục "lg").
Dùng:  python3 -I scripts/homestay_lg.py lich.xlsx homestay/data.json
Sheet đầu tiên: hàng 1 là tên căn, cột A là ngày/tháng (năm trong ô có thể sai, nên tự tính năm theo thứ tự). KHÔNG ghi tên khách.
Ô cam = kín cả đêm. Ô vàng có giờ = thuê theo giờ; ô vàng không ghi giờ = đang giữ chỗ, coi như kín."""
import openpyxl,re,json,sys,hashlib,datetime as D
SRC,DST=sys.argv[1:3];NOW=D.datetime.now(D.timezone(D.timedelta(hours=7)));T0=D.date(NOW.year,NOW.month,NOW.day)-D.timedelta(days=1)
key=lambda s:hashlib.sha1(s.encode()).hexdigest()[:8]
SO={'c3077f35': 'LG-01', 'e23c8d8f': 'LG-02', '92478578': 'LG-03', '269f4f81': 'LG-04', '4602ed8b': 'LG-05', 'db598745': 'LG-06', 'f4976cb8': 'LG-07', 'f87552a1': 'LG-08', '6761ae12': 'LG-09', '8d84c589': 'LG-10'}
w=openpyxl.load_workbook(SRC).worksheets[0];cot={};moi=[]
for c in range(3,40):
    v=str(w.cell(1,c).value or '').strip()
    if not v:continue
    m=re.match(r'([0-9A-Z]+)',v);k=key(m[1]) if m else ''
    if k in SO:cot[c]=SO[k]
    else:moi.append(v)
assert len(cot)>=8,'Bảng đổi cách trình bày'
iv={so:[] for so in cot.values()};nam=None;truoc=None;last=-1;MAU={'FF9900':'cam','FFFF00':'vang'}
h=lambda s:(int(re.match(r'\d+',s)[0])+(1 if re.search(r'[h:]\s*[1-9]',s) else 0))
for r in range(2,w.max_row+1):
    a=w.cell(r,1).value
    if isinstance(a,(D.datetime,D.date)):d,mo=a.day,a.month
    else:
        m=re.match(r'\s*(\d{1,2})/(\d{1,2})',str(a or ''))
        if not m:continue
        d,mo=int(m[1]),int(m[2])
    if nam is None:nam=2026 if mo>=8 else 2027
    elif mo<truoc:nam+=1
    truoc=mo
    try:k=(D.date(nam,mo,d)-T0).days
    except ValueError:continue
    if k>120:break
    for c,so in cot.items():
        x=w.cell(r,c);f=x.fill.fgColor;mau=MAU.get(f.rgb[2:]) if x.fill.fill_type and f.type=='rgb' else None
        if not mau:continue
        last=max(last,k)
        if k<-1:continue
        t=str(x.value or '').lower();g=re.findall(r'(\d{1,2}(?:[h:]\d\d)?)\s*h?\s*-\s*(\d{1,2}(?:[h:]\d\d)?)\s*h',t) or re.findall(r'in\s*(\d{1,2}(?:h\d\d)?)h?\s*out\s*(\d{1,2}(?:h\d\d)?)',t)
        if mau=='vang' and g:
            for s,e in g:
                s,e=int(re.match(r'\d+',s)[0]),h(e);iv[so].append([k*24+s,k*24+(e if e>s else e+24)])
        elif mau=='vang' and re.search(r'(\d{1,2})h?\s*out',t):iv[so].append([k*24,k*24+int(re.search(r'(\d{1,2})h?\s*out',t)[1])])
        else:iv[so].append([k*24+14,(k+1)*24+12])
assert last>=0
# lịch coi là đủ tới hết tháng cuối cùng có đánh dấu
e=T0+D.timedelta(days=last);last=((e.replace(day=28)+D.timedelta(days=4)).replace(day=1)-D.timedelta(days=1)-T0).days
d=json.load(open(DST,encoding='utf-8'));B=next(b for b in d['ben'] if b['id']=='lg')
for u in B['can']:
    m=[]
    for s,e in sorted(iv[u['so']]):
        s=max(0,s)
        if e<=0:continue
        if m and s-m[-1][1]<3:m[-1][1]=max(m[-1][1],e)
        else:m.append([s,e])
    u['b']=m
B.update(t0=T0.isoformat(),last=last,cap=NOW.strftime('%Y-%m-%dT%H:%M:00+07:00'))
json.dump(d,open(DST,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('LG:',len(B['can']),'căn, lịch tới',(T0+D.timedelta(days=last)).strftime('%d/%m/%Y'),'| cột chưa có trên web:',moi or 'không')
