#!/usr/bin/env python3
"""Tra hướng ban công theo mặt bằng tầng (tra 24/12/2026).
Dùng: from huong_ban_cong import huong;  huong('HHCM','2406 Lotus') -> 'Bắc'
Trả về '' khi mã căn không đủ rõ (không đoán)."""
import re

def _m(**k):
    d = {}
    for h, s in k.items():
        for x in s.split(): d[x] = h.replace('_', ' ')
    return d
B = {
 # hoanghuy-commerce.vn/san-pham: hướng ghi sẵn trên mặt bằng tầng 4 và tầng 5-35
 'LOTUS': _m(Bắc='01 06 07 08 09', Đông='02 03 04 05 10', Nam='11 12 12A 14', Đông_Nam='15 16 17 18', Tây_Nam='19 23 24 25 26', Tây_Bắc='20 21 22'),
 'CML': _m(Tây='01', Nam='02 03 04 05 10', Tây_Nam='06 07 08 09', Đông='11 12 12A 14', Đông_Nam='15 16 17 18', Đông_Bắc='19', Tây_Bắc='20 21 22', Bắc='23 24 25 26'),
 'TULIP': _m(Đông_Nam='01 20 21 22', Bắc='02 03 04 05 10', Đông='06 07 08 09', Tây_Nam='11 12 12A 14 19', Tây_Bắc='15 16 17 18', Nam='23 24 25 26'),
 # sentosasky.com: mặt bằng + la bàn. Tầng 25-28 có vài căn đổi vị trí nên chỉ dùng các số trùng
 'SENTOSA': _m(Đông_Nam='01 02 03 04 10 11 12 12A', Tây_Nam='05 07 08 09 12B', Tây_Bắc='06 15 16 17 18 19 20 21', Đông_Bắc='22 23 24 25 26'),
 # chungcuminatohaiphong.com: mặt bằng tầng 5-26 + la bàn
 'CT1': _m(Đông_Bắc='01 02 03', Tây_Bắc='05 06 07 08 09 10 11 12A', Đông_Nam='14 15 16 17 18', Tây_Nam='19 20'),
 'CT2': _m(Đông_Nam='01 02 03', Tây_Nam='05 06 07 08 09 10 11 12A', Đông_Bắc='14 15 16 17 18', Tây_Bắc='19 20'),
 # lakesidegardenhaiphong.vn: mặt bằng tầng 4-18, 22-24 + la bàn (lấy theo lô gia phòng khách)
 'LA': _m(Tây_Nam='03 04 05 11', Đông_Bắc='06 07 08 09'),
 'LB': _m(Đông_Bắc='10', Tây_Nam='09', Đông_Nam='03 04 05', Tây_Bắc='06 07 08'),
 # duandatcang.com: mặt bằng tầng 18-37, hướng ghi trong bài (trên ĐB, dưới TN, trái TB, phải ĐN)
 'HHGR': _m(Đông_Bắc='05 06', Đông_Nam='09 10 11 12', Tây_Bắc='15 21 22 23 24 25', Tây_Nam='16 17'),
 # diamondcrownhaiphong.com/du-an không có la bàn; hướng suy từ tin bán theo diện tích căn
 'DOJI': _m(Đông_Bắc='22 23 24', Tây_Nam='08 09 10 11 27 28', Tây_Bắc='15 16 18 18A 20', Đông_Nam='31 32 33 34'),
}
def so_can(c):
    m = re.match(r'^(12A|12B|15A|22A|22B|08A|\d{1,2})(05A|08A|12A|12B|15A|18A|\d{2})(?![\dA-Z])', c)
    return m.groups() if m else (None, None)
def huong(p, c):
    P, C = str(p or '').upper(), str(c or '').upper().strip()
    if 'LAKE' in P:
        m = re.match(r'^([AB])(\d{1,2})[.]?(\d{2})$', C) or None
        if m: return B['L' + m[1]].get(m[3], '')
        m = re.match(r'^(\d{1,2})[.]?(\d{2})\s*([AB])$', C)
        return B['L' + m[3]].get(m[2], '') if m else ''
    f, n = so_can(C)
    if not n: return ''
    if P == 'HHCM':
        k = 'LOTUS' if 'LOTUS' in C else 'TULIP' if 'TULIP' in C else 'CML' if re.search('CML|CAMELLIA', C) else ''
        return B[k].get(n, '') if k else ''
    if P == 'MINATO':
        t = re.findall(r'CT\s?([12])', C)
        return B['CT' + t[0]].get(n, '') if len(t) == 1 else ''
    if P == 'SENTOSA':
        if ' - ' in C: return ''
        if f.isdigit() and int(f) >= 25 and n in ('02','05','06','12A','12B','15','16'): return ''
        return B[P].get(n, '')
    if P in ('HHGR', 'DOJI'): return B[P].get(n, '')
    return ''
