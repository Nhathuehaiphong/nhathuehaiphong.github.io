#!/usr/bin/env python3
"""Chụp ảnh bìa cho nút "Đi vào xem căn 3D": matbang/3d/<loại>.webp.  Cần playwright; mở máy chủ ở thư mục gốc (python3 -m http.server 8123) rồi chạy: python3 scripts/anh_bia_3d.py [loại...]"""
import asyncio, os, sys, io
from PIL import Image
from playwright.async_api import async_playwright
D=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'matbang','3d')
async def m():
    ds=sys.argv[1:] or sorted(f[:-4] for f in os.listdir(D) if f.endswith('.bin') and not os.path.exists(os.path.join(D,f[:-4]+'.webp')))
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        for i in ds:
            g=await b.new_page(viewport={'width':1000,'height':640}); g.on('pageerror',lambda e:print('LỖI',i,str(e)[:300]))
            await g.goto(f'http://localhost:8123/xem3d.html?k={i}&nhanh=1'); await g.wait_for_function('window.X3',timeout=90000)
            await g.add_style_tag(content='#dau,#day,#nhan{display:none!important}'); await g.evaluate('X3.O.e=.8;X3.O.r=X3.O.r*.68'); await g.wait_for_timeout(5000)
            Image.open(io.BytesIO(await g.screenshot())).convert('RGB').save(os.path.join(D,i+'.webp'),quality=82,method=6); await g.close(); print(i,flush=True)
        await b.close()
asyncio.run(m())
