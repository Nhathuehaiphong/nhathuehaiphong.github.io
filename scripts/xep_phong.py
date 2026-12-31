#!/usr/bin/env python3
"""Phần Đi Từng Phòng ở trang chi tiết căn (31/12/2026): xếp ảnh thật theo phòng.
Nhãn nằm ở phong.json, mỗi ảnh một dòng, khóa là tên file ảnh (bỏ img/ và .jpg):
  "wf-407-1":["giuong"]                              căn không có mặt bằng: chỉ ghi mã phòng
  "lakeside-a0803-1":["khach","ls-668",88,80,335]    căn có mặt bằng: thêm mã mặt bằng của căn (đúng như matbang.json,
     dấu ! là bản lật), chỗ đứng chụp x, y tính theo % trên hình đang hiện (gốc ở góc trên trái), hướng nhìn (0 lên trên, 90 sang phải)
Ghi xong chạy lại file này, nó tự thêm tỉ lệ ảnh và dấu ảnh vào sau mã phòng, gỡ nhãn của ảnh đã xóa hoặc đã thay bằng ảnh khác.
  python3 scripts/xep_phong.py                  điền, kiểm tra, kể các căn chưa xếp
  python3 scripts/xep_phong.py tam ra.jpg 3     ghép ảnh của 3 căn chưa xếp kế tiếp thành một tấm có đánh số để xem mà ghi nhãn
Mã phòng: xem PHT trong index.html."""
import json, os, re, sys, zlib
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
doc = lambda f: json.load(open(P(f), encoding='utf-8'))
khoa = lambda x: re.sub(r'\.\w+$', '', os.path.basename(x))
dau = lambda f: '%08x' % zlib.crc32(open(f, 'rb').read())
MA = set(re.findall(r"(\w+):\[", re.search(r'const PHT=\{(.*?)\};', open(P('index.html'), encoding='utf-8').read(), re.S).group(1)))

def chua_xep(nhan):
    hang = lambda u: (u['s'] != 'Trống', max(u.get('nd') or '', u.get('t') or ''))
    r = [u for u in doc('data.json')['units'] if u['s'] != 'Full' and len(u.get('im') or []) > 2 and any(khoa(x) not in nhan for x in u['im'])]
    r.sort(key=lambda u: hang(u)[1], reverse=True); r.sort(key=lambda u: hang(u)[0])
    return r

def tam(ra, n, nhan, cao=300, W=2000):
    ft = ImageFont.truetype(P('scripts', 'Montserrat.ttf'), 22); hinh, y = [], 0
    for u in chua_xep(nhan)[:n]:
        hinh.append((None, 4, y, '%s %s | %s %s m2 | %s' % (u['p'], u['c'], u['pn'], u.get('dt'), khoa(u['im'][0])))); y += 30; x = 0
        for f in u['im']:
            im = ImageOps.exif_transpose(Image.open(P(f))).convert('RGB'); w = round(im.width * cao / im.height)
            if x + w > W: x, y = 0, y + cao + 4
            hinh.append((im.resize((w, cao)), x, y, khoa(f).split('-')[-1])); x += w + 4
        y += cao + 6
    S = Image.new('RGB', (W, y), '#fff'); d = ImageDraw.Draw(S)
    for im, x, y, t in hinh:
        if im: S.paste(im, (x, y)); d.rectangle((x, y, x + 12 + 15 * len(t), y + 28), fill='#d00')
        d.text((x + 5, y), t, fill='#fff' if im else '#000', font=ft)
    S.save(ra, quality=84); print(ra, S.size)

def main():
    nhan = doc('phong.json'); nhan.pop('_mb', None)
    if sys.argv[1:2] == ['tam']: return tam(sys.argv[2], int(sys.argv[3]), nhan)
    T, ra, mb = doc('matbang.json')['t'], {}, {}
    for k, v in nhan.items():
        f = next((P('img', k + d) for d in ('.jpg', '.jpeg', '.png', '.webp') if os.path.exists(P('img', k + d))), None)
        if not f: print('gỡ, ảnh không còn:', k); continue
        if v[0] not in MA: sys.exit('mã phòng lạ: %s %s' % (k, v[0]))
        cu = len(v) > 2 and isinstance(v[1], (int, float)); them = v[3:] if cu else v[1:]
        if cu and v[2] != dau(f): print('gỡ, ảnh đã thay:', k); continue
        if them:
            m, x, y, h = them; goc = m.replace('!', '')
            if goc not in T or not (0 <= x <= 100 and 0 <= y <= 100 and 0 <= h < 360): sys.exit('sai mặt bằng hoặc vị trí: %s %s' % (k, them))
            if m not in mb:
                s = open(P('matbang', goc + ('-g' if m != goc else '') + '.svg'), encoding='utf-8').read()
                w, c = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups())
                mb[m] = [re.search(r'matbang/anh/([\w-]+)\.webp', s).group(1), round(w / c, 3), int(m != goc)]
        w, c = ImageOps.exif_transpose(Image.open(f)).size
        ra[k] = [v[0], round(w / c, 3), dau(f)] + them
    J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    with open(P('phong.json'), 'w', encoding='utf-8') as o:
        o.write('{\n"_mb":' + J(mb) + ''.join(',\n"%s":%s' % (k, J(v)) for k, v in ra.items()) + '\n}\n')
    con = chua_xep(ra); print('đã xếp %d ảnh; còn %d căn chưa xếp (%d ảnh)' % (len(ra), len(con), sum(len(u['im']) for u in con)))

if __name__ == '__main__': main()
