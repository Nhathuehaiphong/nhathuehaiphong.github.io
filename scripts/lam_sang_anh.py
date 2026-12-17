#!/usr/bin/env python3
"""Làm sáng ảnh căn hộ theo KIỂU A "sáng tự nhiên" (quy tắc từ 17/12/2026).

- Chạy tự động trên GitHub mỗi khi có ảnh mới trong img/: ảnh nào chưa xử lý thì làm sáng,
  ảnh đã xử lý (ghi trong img/.da-lam-sang.json) thì bỏ qua, nên không bị làm sáng 2 lần.
- Chạy tay cho ảnh lẻ:  python3 scripts/lam_sang_anh.py anh1.jpg anh2.jpg --out thu_muc_ra
- Ảnh có người, bóng người hoặc người phản chiếu: KHÔNG đưa lên web (phải bỏ hẳn trước khi đẩy ảnh).

Kiểu A: cân trắng nhẹ (bớt ám vàng/xanh), nâng sáng về mức tự nhiên, giữ vùng sáng không cháy,
tăng nhẹ tương phản, độ bão hòa và độ nét. Không đổi tông màu ấm/lạnh mạnh như kiểu B.
"""
import sys, os, json, hashlib, glob
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, 'img')
MAN = os.path.join(IMG, '.da-lam-sang.json')
TARGET = 158.0      # độ sáng trung bình mong muốn (0-255)
MAXSIDE = 1200      # cạnh dài tối đa khi lưu cho web

def sha(p): return hashlib.sha1(open(p, 'rb').read()).hexdigest()

def kieu_a(im):
    im = ImageOps.exif_transpose(im).convert('RGB')
    if max(im.size) > MAXSIDE:
        im.thumbnail((MAXSIDE, MAXSIDE), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255.0
    # 1) cân trắng nhẹ (gray-world 50%), giới hạn để không đổi màu nội thất
    m = a.reshape(-1, 3).mean(0) + 1e-6
    g = (m.mean() / m) ** 0.5
    g = np.clip(g, 0.88, 1.15)
    a = np.clip(a * g, 0, 1)
    # 2) nâng sáng bằng gamma để độ sáng trung bình về mức TARGET (chỉ làm tối rất nhẹ nếu ảnh quá sáng)
    luma = (a @ np.array([0.299, 0.587, 0.114], np.float32))
    cur = float(np.clip(luma.mean(), 0.05, 0.95))
    gamma = np.log(TARGET / 255.0) / np.log(cur)
    gamma = float(np.clip(gamma, 0.55, 1.12))
    a = a ** gamma
    # 3) nâng vùng tối một chút, giữ vùng sáng (đường cong nhẹ)
    a = a + 0.06 * a * (1 - a) ** 2
    out = Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))
    out = ImageEnhance.Contrast(out).enhance(1.05)
    out = ImageEnhance.Color(out).enhance(1.06)
    out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=3))
    return out

def save(im, path):
    im.save(path, 'JPEG', quality=86, optimize=False, progressive=True)

def auto():
    try: man = json.load(open(MAN, encoding='utf-8'))
    except Exception: man = {}
    n = 0
    for p in sorted(glob.glob(os.path.join(IMG, '*'))):
        name = os.path.basename(p)
        if name.startswith('.') or not name.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')): continue
        if man.get(name) == sha(p): continue
        out = kieu_a(Image.open(p))
        if not name.lower().endswith(('.jpg', '.jpeg')):
            os.remove(p); name = os.path.splitext(name)[0] + '.jpg'; p = os.path.join(IMG, name)
        save(out, p); man[name] = sha(p); n += 1
    for k in [k for k in man if not os.path.exists(os.path.join(IMG, k))]: man.pop(k)
    json.dump(man, open(MAN, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    print('Đã làm sáng', n, 'ảnh mới (kiểu A)')

def mark_all():  # ghi nhận ảnh hiện có là đã xử lý (dùng 1 lần khi bật quy tắc)
    man = {os.path.basename(p): sha(p) for p in glob.glob(os.path.join(IMG, '*')) if not os.path.basename(p).startswith('.')}
    json.dump(man, open(MAN, 'w', encoding='utf-8'), indent=0, sort_keys=True); print('Ghi nhận', len(man), 'ảnh')

if __name__ == '__main__':
    args = sys.argv[1:]
    if not args: auto()
    elif args == ['--mark-all']: mark_all()
    else:
        outdir = None
        if '--out' in args: i = args.index('--out'); outdir = args[i + 1]; args = args[:i] + args[i + 2:]
        for f in args:
            d = outdir or os.path.dirname(f); os.makedirs(d, exist_ok=True)
            o = os.path.join(d, os.path.splitext(os.path.basename(f))[0] + '.jpg')
            save(kieu_a(Image.open(f)), o); print(o)
