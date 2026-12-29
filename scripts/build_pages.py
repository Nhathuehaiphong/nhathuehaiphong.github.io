#!/usr/bin/env python3
"""Tạo trang riêng cho từng căn (can/<mã>/index.html) và ảnh xem trước (og/<mã>.jpg)
để khi dán link vào Zalo/Facebook hiện ảnh căn, mã căn và giá.
Chạy lại mỗi khi data.json hoặc ảnh thay đổi:  python3 scripts/build_pages.py
Cần Pillow và phông Montserrat (scripts/Montserrat.ttf)."""
import json, os, re, sys, shutil, unicodedata, html, hashlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://nhathuehaiphong.github.io'
FONT = os.path.join(ROOT, 'scripts', 'Montserrat.ttf')
NAMES = {}  # tên dự án đầy đủ, đọc từ index.html (const NAMES={...})

def load_names():
    s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    m = re.search(r"const NAMES=\{(.*?)\};", s, re.S)
    if m:
        for k, v in re.findall(r"['\"]?([\w\- ]+)['\"]?\s*:\s*['\"]([^'\"]+)['\"]", m.group(1)):
            NAMES[k.strip()] = v

def pname(p): return NAMES.get(p, p)

def hidden_projects():  # dự án tạm ẩn, đọc từ index.html (const AN_DU_AN=[...]) để hai nơi luôn khớp
    s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    m = re.search(r"const AN_DU_AN=\[(.*?)\];", s, re.S)
    return set(re.findall(r"['\"]([^'\"]+)['\"]", m.group(1))) if m else set()

def min_price():  # giá tối thiểu (triệu) để lên web, đọc từ index.html (const GIA_TOI_THIEU=...)
    s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    m = re.search(r"const GIA_TOI_THIEU=([0-9.]+);", s)
    return float(m.group(1)) if m else 0

def slugtxt(t):
    t = unicodedata.normalize('NFD', str(t))
    t = ''.join(ch for ch in t if unicodedata.category(ch) != 'Mn').replace('đ', 'd').replace('Đ', 'd').lower()
    return re.sub(r'^-|-$', '', re.sub(r'[^a-z0-9]+', '-', t))

def fnv(t):
    h = 2166136261
    for ch in t:
        h ^= ord(ch); h = (h * 16777619) & 0xffffffff
    n, out, dig = h, '', '0123456789abcdefghijklmnopqrstuvwxyz'
    while True:
        n, r = divmod(n, 36); out = dig[r] + out
        if n == 0: return out

def slug(u):  # khớp với hàm slug() trong index.html, không lộ mã căn
    return slugtxt(u.get('p', '')) + '-' + fnv(str(u.get('p', '')) + '|' + str(u.get('c', '')))

def tower(u):
    c, P = str(u.get('c', '')), str(u.get('p', '')).upper()
    if 'HHCM' in P:
        if re.search('tulip', c, re.I): return 'Tulip'
        if re.search('cml|camellia', c, re.I): return 'Camellia'
        if re.search('lotus', c, re.I): return 'Lotus'
    m = re.search(r'CT\d', c, re.I)
    if m: return m.group(0).upper()
    return ''

def disp(u):  # "Tầng 25 · Camellia" thay cho mã căn đầy đủ
    c, P = str(u.get('c', '')).strip(), str(u.get('p', '')).upper()
    if re.match(r'^(WF|VM|VC|VI)-\d+', c, re.I): return c
    if 'LAKE' in P:
        m = re.match(r'^([A-Z])(\d{2})(\d{2})$', c, re.I)
        return 'Tầng %d · Tháp %s' % (int(m.group(2)), m.group(1).upper()) if m else 'Căn hộ'
    m = re.match(r'^(\d{1,2}[A-Z]?)(\d{2})(?!\d)', c, re.I)
    tw = tower(u)
    tg = re.match(r'^Tầng\s*(\d{1,2})(?!\d)', c, re.I)
    if tg: return 'Tầng ' + tg.group(1) + (' · ' + tw if tw else '')
    if m:
        f = m.group(1).lstrip('0').upper()
        if f and not f[0].isalpha(): return 'Tầng ' + f + (' · ' + tw if tw else '')
    return tw or u.get('pn') or 'Căn hộ'

def price(g):
    if g is None: return 'Giá: liên hệ'
    return ('%g' % g) + ' triệu/tháng'

def specs(u):
    a = [u.get('pn') or '']
    if u.get('dt'): a.append(('%g' % u['dt']) + ' m²')
    if u.get('wc'): a.append('%s WC' % u['wc'])
    if u.get('h'): a.append('Hướng ' + u['h'])
    if u.get('bdn'): a.append('Đã bao điện nước')
    if u.get('phi') and u.get('g') is not None:
        q, i = u['phi'].get('q'), u['phi'].get('i')
        if u['phi'].get('n'): a.append('Miễn phí quản lý %s năm từ ngày bàn giao' % u['phi']['n'] + (', đã bao internet' if i else ''))
        else: a.append('Đã bao phí quản lý, internet' if q and i else 'Đã bao phí quản lý' if q else 'Đã bao internet, chưa bao phí quản lý' if i else 'Chưa bao phí')
    return ' · '.join(x for x in a if x)

def font(size, weight='Bold'):
    f = ImageFont.truetype(FONT, size)
    try: f.set_variation_by_name(weight)
    except Exception: pass
    return f

GOLD, INK, MUTE, BG = (184, 134, 11), (17, 17, 17), (102, 102, 102), (250, 248, 243)

def fit(draw, text, maxw, size, weight='Bold', minsize=28):
    while size > minsize:
        f = font(size, weight)
        if draw.textlength(text, font=f) <= maxw: return f
        size -= 2
    return font(minsize, weight)

def og_image(u, out):
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    photos = [os.path.join(ROOT, x) for x in (u.get('im') or []) if os.path.exists(os.path.join(ROOT, x))]
    x0 = 64
    if photos:
        ph = ImageOps.fit(Image.open(photos[0]).convert('RGB'), (600, H), Image.LANCZOS)
        im.paste(ph, (600, 0))
        if len(photos) > 1:
            d.rectangle([600 + 600 - 150, H - 64, 1200 - 24, H - 24], fill=(17, 17, 17))
            d.text((1200 - 87, H - 44), '%d ảnh' % len(photos), font=font(24), fill=(255, 255, 255), anchor='mm')
        maxw = 600 - x0 - 40
    else:
        maxw = W - 2 * x0
    d.rectangle([x0, 64, x0 + 22, 86], fill=GOLD)
    d.text((x0 + 36, 75), 'HẢI PHÒNG LIVING', font=font(26), fill=INK, anchor='lm')
    d.line([x0, 120, x0 + maxw, 120], fill=INK, width=4)
    d.text((x0, 150), pname(u.get('p', '')), font=fit(d, pname(u.get('p', '')), maxw, 34, 'SemiBold'), fill=MUTE)
    code = disp(u)
    d.text((x0, 200), code, font=fit(d, code, maxw, 92 if photos else 110, 'ExtraBold', 44), fill=INK)
    pr = price(u.get('g'))
    d.text((x0, 345), pr, font=fit(d, pr, maxw, 56, 'ExtraBold'), fill=GOLD)
    sp = specs(u)
    if sp: d.text((x0, 430), sp, font=fit(d, sp, maxw, 30, 'Medium', 20), fill=INK)
    st = 'Đang trống – xem nhà ngay' if u.get('s') == 'Trống' else 'Sắp trống – đặt lịch xem sớm'
    d.rectangle([x0, 520, x0 + 14, 534], fill=GOLD)
    d.text((x0 + 28, 527), st, font=font(26, 'SemiBold'), fill=INK, anchor='lm')
    im.save(out, 'JPEG', quality=82, optimize=True, progressive=True)

PAGE = '''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hải Phòng Living – Căn hộ cho thuê">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">
<script>location.replace('/#{slug}')</script>
<style>body{{margin:0;font:17px/1.5 system-ui,sans-serif;background:#faf8f3;color:#111;display:grid;place-items:center;min-height:100vh}}a{{color:#b8860b;font-weight:700}}img{{max-width:min(92vw,600px);display:block;margin:0 auto 16px}}</style>
</head><body><main><img src="{img}" alt="{title}"><p style="text-align:center"><a href="/#{slug}">Xem ảnh và thông tin căn {code}</a></p></main></body></html>
'''

def proj_image(p, us, out):
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    photos = [os.path.join(ROOT, u['im'][0]) for u in us if u.get('im') and os.path.exists(os.path.join(ROOT, u['im'][0]))][:2]
    x0, maxw = 64, W - 128
    if photos:
        maxw = 600 - x0 - 40
        if len(photos) == 1:
            im.paste(ImageOps.fit(Image.open(photos[0]).convert('RGB'), (600, H), Image.LANCZOS), (600, 0))
        else:
            for k, ph in enumerate(photos):
                im.paste(ImageOps.fit(Image.open(ph).convert('RGB'), (600, H // 2 - 2), Image.LANCZOS), (600, k * (H // 2 + 2)))
    d.rectangle([x0, 64, x0 + 22, 86], fill=GOLD)
    d.text((x0 + 36, 75), 'HẢI PHÒNG LIVING', font=font(26), fill=INK, anchor='lm')
    d.line([x0, 120, x0 + maxw, 120], fill=INK, width=4)
    d.text((x0, 150), 'Căn hộ cho thuê tại', font=font(34, 'SemiBold'), fill=MUTE)
    nm = pname(p)
    d.text((x0, 200), nm, font=fit(d, nm, maxw, 84, 'ExtraBold', 40), fill=INK)
    free = sum(1 for u in us if u.get('s') == 'Trống')
    gs = [u['g'] for u in us if u.get('g') is not None]
    line1 = '%d căn đang trống' % free if free else '%d căn sắp trống' % len(us)
    d.text((x0, 330), line1, font=fit(d, line1, maxw, 52, 'ExtraBold'), fill=GOLD)
    if gs:
        line2 = 'Giá từ ' + ('%g' % min(gs)) + ' triệu/tháng'
        d.text((x0, 410), line2, font=fit(d, line2, maxw, 36, 'SemiBold', 22), fill=INK)
    pns = sorted({u.get('pn') for u in us if u.get('pn')})
    if pns:
        l3 = ' · '.join(pns)
        d.text((x0, 470), l3, font=fit(d, l3, maxw, 28, 'Medium', 18), fill=INK)
    d.rectangle([x0, 540, x0 + 14, 554], fill=GOLD)
    d.text((x0 + 28, 547), 'Bấm để xem ảnh từng căn', font=font(26, 'SemiBold'), fill=INK, anchor='lm')
    im.save(out, 'JPEG', quality=82, optimize=True, progressive=True)

PPAGE = PAGE.replace("Xem ảnh và thông tin căn {code}", "Xem các căn tại {code}")

def build_projects(units, old, new):
    shutil.rmtree(os.path.join(ROOT, 'du-an'), ignore_errors=True); os.makedirs(os.path.join(ROOT, 'du-an'))
    groups = {}
    for u in units: groups.setdefault(u.get('p', ''), []).append(u)
    e = lambda x: html.escape(str(x), quote=True)
    for p, us in groups.items():
        if not p: continue
        sp = slugtxt(p); key = 'du-an-' + sp
        free = sum(1 for u in us if u.get('s') == 'Trống')
        gs = [u['g'] for u in us if u.get('g') is not None]
        h = hashlib.sha1(json.dumps([[u.get(k) for k in ('c', 'g', 's', 'pn')] + (u.get('im') or [])[:1] for u in us], ensure_ascii=False).encode()).hexdigest()
        new[key] = h
        out = os.path.join(ROOT, 'og', key + '.jpg')
        if old.get(key) != h or not os.path.exists(out): proj_image(p, us, out)
        title = 'Căn hộ cho thuê %s · %s' % (pname(p), ('%d căn đang trống' % free) if free else ('%d căn sắp trống' % len(us)))
        desc = ' · '.join(x for x in [('Giá từ ' + ('%g' % min(gs)) + ' triệu/tháng') if gs else '', ', '.join(sorted({u.get('pn') for u in us if u.get('pn')})), 'Bấm để xem ảnh từng căn'] if x)
        os.makedirs(os.path.join(ROOT, 'du-an', sp), exist_ok=True)
        open(os.path.join(ROOT, 'du-an', sp, 'index.html'), 'w', encoding='utf-8').write(PPAGE.format(
            title=e(title), desc=e(desc), img=e('%s/og/%s.jpg?v=%s' % (SITE, key, h[:8])),
            url=e('%s/du-an/%s/' % (SITE, sp)), slug=e(key), code=e(pname(p))))
    return len(groups)

def main():
    load_names()
    data = json.load(open(os.path.join(ROOT, 'data.json'), encoding='utf-8'))
    units = [u for u in data.get('units', []) if u.get('p') not in hidden_projects()
             and not (u.get('g') is not None and u['g'] < min_price())
             and u.get('s') != 'Full']  # căn Full chỉ hiện trên trang chủ (dòng đỏ "ĐÃ CHO THUÊ"), không tạo trang riêng
    # Chỉ vẽ lại ảnh của căn có thông tin hoặc ảnh thay đổi (ghi dấu trong og/manifest.json),
    # để chạy lại nhiều lần không tạo ra thay đổi thừa.
    os.makedirs(os.path.join(ROOT, 'og'), exist_ok=True)
    mpath = os.path.join(ROOT, 'og', 'manifest.json')
    try: old = json.load(open(mpath, encoding='utf-8'))
    except Exception: old = {}
    new = {}
    shutil.rmtree(os.path.join(ROOT, 'can'), ignore_errors=True); os.makedirs(os.path.join(ROOT, 'can'))
    seen = set()
    for u in units:
        short = slug(u)
        if short in seen: continue
        seen.add(short)
        h = hashlib.sha1()
        h.update(json.dumps([u.get(k) for k in ('p', 'c', 'g', 's', 'pn', 'dt', 'wc', 'h')] + ([1] if u.get('bdn') else []) + ([u['phi']] if u.get('phi') else []), ensure_ascii=False).encode())
        for x in (u.get('im') or [])[:1]:
            fp = os.path.join(ROOT, x)
            if os.path.exists(fp): h.update(open(fp, 'rb').read())
        h.update(str(len(u.get('im') or [])).encode()); sig = h.hexdigest()
        new[short] = sig
        out = os.path.join(ROOT, 'og', short + '.jpg')
        if old.get(short) != sig or not os.path.exists(out):
            og_image(u, out)
        title = '%s · %s · %s' % (pname(u.get('p', '')), disp(u), price(u.get('g')))
        desc = ' · '.join(x for x in [specs(u), 'Đang trống' if u.get('s') == 'Trống' else 'Sắp trống', 'Bấm để xem ảnh và thông tin căn'] if x)
        os.makedirs(os.path.join(ROOT, 'can', short), exist_ok=True)
        e = lambda x: html.escape(str(x), quote=True)
        open(os.path.join(ROOT, 'can', short, 'index.html'), 'w', encoding='utf-8').write(PAGE.format(
            title=e(title), desc=e(desc), img=e('%s/og/%s.jpg?v=%s' % (SITE, short, e(u.get('t', '')))),
            url=e('%s/can/%s/' % (SITE, short)), slug=e('can-' + short), code=e(disp(u))))
    np_ = build_projects(units, old, new)
    # ảnh xem trước cho trang chủ
    cover = {'p': '', 'c': 'Căn hộ cho thuê', 'g': None, 's': 'Trống'}
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([64, 64, 86, 86], fill=GOLD); d.text((100, 75), 'HẢI PHÒNG LIVING', font=font(28), fill=INK, anchor='lm')
    d.line([64, 120, 1136, 120], fill=INK, width=4)
    d.text((64, 170), 'Căn hộ cho thuê', font=font(96, 'ExtraBold'), fill=INK)
    d.text((64, 300), 'Hải Phòng', font=font(96, 'ExtraBold'), fill=GOLD)
    free = sum(1 for u in units if u.get('s') == 'Trống')
    d.text((64, 470), '%d căn đang trống · %d dự án · cập nhật mỗi ngày' % (free, len({u.get('p') for u in units})), font=font(34, 'SemiBold'), fill=INK)
    key = 'trang-chu:%d:%d' % (free, len({u.get('p') for u in units}))
    new['__trang-chu'] = key
    if old.get('__trang-chu') != key or not os.path.exists(os.path.join(ROOT, 'og', 'trang-chu.jpg')):
        im.save(os.path.join(ROOT, 'og', 'trang-chu.jpg'), 'JPEG', quality=82, optimize=True, progressive=True)
    for f in os.listdir(os.path.join(ROOT, 'og')):  # xóa ảnh của căn đã gỡ khỏi web
        if f.endswith('.jpg') and f != 'trang-chu.jpg' and f[:-4] not in new:
            os.remove(os.path.join(ROOT, 'og', f))
    json.dump(new, open(mpath, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    print('Đã tạo', len(seen), 'trang căn,', np_, 'trang dự án')

if __name__ == '__main__': main()
