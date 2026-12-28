s=open('index.html').read();css=open('scripts/giao-dien-moi/moi.css').read()
def r(a,b,n=1):
  global s
  assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
r('<div class="dal">${d.lon','<div class="dal vuot">${d.lon')
r('<div class="daa dav">${vp','<div class="daa dav vuot">${vp')
r(".filter(g=>g[0]===c).map(([,x,y])=>`<li>",".filter(g=>g[0]===c).map(([,x,y],i)=>`<li${i?' data-an':''}>")
r('</section>`).join(\'\')}</div>\n<iframe class="dabd"','</section>`).join(\'\')}</div>${d.gan.length>nh.length?`<button type="button" class="dax" data-c="${DAX[L][1]}">${DAX[L][0](d.gan.length)}</button>`:\'\'}\n<iframe class="dabd"')
r("`<details${o2||(o1&&!co)?' open':''}>","`<details class=\"gon\"${o2||(o1&&!co)?' open':''}>")
r("function daH(p,o1,o2){","const DAX=[[n=>`Xem tất cả ${n} địa điểm`,'Thu gọn'],[n=>`Show all ${n} places`,'Show less'],[n=>`全${n}か所を見る`,'閉じる'],[n=>`${n}곳 모두 보기`,'접기'],[n=>`查看全部${n}个地点`,'收起']];\ndocument.addEventListener('click',e=>{const b=e.target.closest('.dax');if(!b)return;const k=b.closest('details'),t=b.textContent;k.classList.toggle('gon');b.textContent=b.dataset.c;b.dataset.c=t;if(k.classList.contains('gon'))k.querySelector('.dak').scrollIntoView({block:'center'})});\nfunction daH(p,o1,o2){")
i=s.rindex('</body>');s=s[:i]+'<style id="moi">\n'+css+'</style>\n'+s[i:]
r('<head>','<head><meta name="robots" content="noindex">')
open('xem-thu.html','w').write(s)
