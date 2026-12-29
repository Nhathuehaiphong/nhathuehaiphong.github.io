// Trang xem 3D: xoay mô hình, đi vào trong, ngày/tối. Đóng gói: npx esbuild scripts/xem3d.js --bundle --minify --format=esm --outfile=matbang/3d/xem.js
import {WebGLRenderTarget,DataTexture,RGBAFormat,NearestFilter,WebGLRenderer,Scene,PerspectiveCamera,BufferGeometry,BufferAttribute,MeshBasicMaterial,Mesh,Group,TextureLoader,RepeatWrapping,SRGBColorSpace,LinearSRGBColorSpace,NoColorSpace,Vector2,Vector3,Color,Plane,BackSide,DoubleSide,FrontSide,ACESFilmicToneMapping,CubeCamera,WebGLCubeRenderTarget,HalfFloatType,LinearMipmapLinearFilter,MixOperation,SphereGeometry,ShaderMaterial,Raycaster,RingGeometry,CanvasTexture} from 'three';
import {gunzipSync} from 'three/examples/jsm/libs/fflate.module.js';
const $=i=>document.getElementById(i),Q=new URLSearchParams(location.search),K=(Q.get('k')||'').replace(/ /g,'+');
const TANG=K.split('+').map(x=>({id:x.replace('!',''),guong:x.includes('!')}));
const LG=['vi','en','ja','ko','zh'],lang=LG.includes(Q.get('l'))?Q.get('l'):'vi',L=LG.indexOf(lang);
const CH={
 N1:['Ngủ 1','Bed 1','寝室1','침실1','卧室1'],N2:['Ngủ 2','Bed 2','寝室2','침실2','卧室2'],N3:['Ngủ 3','Bed 3','寝室3','침실3','卧室3'],NP:['Ngủ nhỏ','Small bed','小部屋','작은방','小房间'],
 W:['WC','WC','WC','WC','WC'],G:['Lô gia','Loggia','ロッジア','로지아','阳台'],O:['Khách · Bếp','Living','LDK','거실','客厅'],L:['Khách','Living','リビング','거실','客厅'],B:['Bếp','Kitchen','キッチン','주방','厨房'],P:['Phòng ở','Studio','居室','원룸','居室'],S:['Sảnh','Foyer','玄関','현관','玄关'],H:['Hành lang','Hallway','廊下','복도','走廊'],K:['Sinh hoạt','Lounge','ファミリー','가족실','起居室'],T:['Cầu thang','Stairs','階段','계단','楼梯']};
const T=(...a)=>a[L]||a[0];
const TX={tc:T('Toàn cảnh','Overview','全体','전체','全景'),vao:T('Đi vào trong','Walk inside','中に入る','안으로','走进去'),tour:T('Tự tham quan','Auto tour','自動ツアー','자동 투어','自动参观'),dung:T('Dừng','Stop','停止','정지','停止'),toi:T('Buổi tối','Evening','夜','저녁','夜晚'),ngay:T('Ban ngày','Daytime','昼','낮','白天'),duoi:T('Tầng dưới','Lower floor','下階','아래층','下层'),tren:T('Tầng trên','Upper floor','上階','위층','上层'),
 m1:T('Kéo để xoay · chụm để phóng to','Drag to rotate · pinch to zoom','ドラッグで回転・ピンチで拡大','드래그 회전 · 확대','拖动旋转 · 双指缩放'),m2:T('Kéo để nhìn quanh · chạm sàn để bước tới · chụm để phóng to','Drag to look · tap the floor to walk','ドラッグで見回す・床をタップで移動','드래그로 둘러보기 · 바닥 탭 이동','拖动环视 · 点地面行走'),loi:T('Chưa tải được mô hình. Bạn thử tải lại trang nhé.','Could not load the model. Please reload.','読み込めませんでした。','불러오지 못했습니다.','加载失败，请刷新。')};
const MIN={}; // vật liệu: màu, ảnh vân, cỡ vân (m), độ phản chiếu
const VL={tuong:['#efebe4'],tuongw:['#ffffff','gachw',1.2,.05,1],tuongn:['#cfcbc3'],tran:['#f6f4f0'],san:['#fff','san',2,.085,1.6],gach:['#d9d6d0','gach',1.2,.08,1],ban:['#fff','ban',1.2],dawc:['#cfcac2','dawc',1,.05,2],nap:['#2b2c2f'],
 tu:['#fff','tu',1.4,.04,3],tun:['#fff','tu',1.4,.04,3],cuac:['#b08c70','tu',1.4,.05,3],sang:['#fff','sang',1.4,.04,3],da:['#fff','da',1.6,.07,1],trang:['#f4f3f0','',0,.05,3],su:['#fafafa','',0,.07,1],
 vai:['#f6f2ea','vai',.35],chan:['#e4dccd','vai',.4],chan2:['#8c8a74','len',.32],goi:['#fdfaf3','vai',.35],goi2:['#7f836f','len',.25],goi3:['#b67b52','len',.25],sofa:['#b9b0a2','vai',.28],sofa2:['#c9c1b4','vai',.28],ghe:['#a87750','vai',.22],tham:['#efe9dd','tham',1.1],tham2:['#a79f92','tham',.8],
 kim:['#c4c7ca','',0,.6,2],den:['#121316','',0,.05,.6],denm:['#2a2b2d'],khung:['#34383c','',0,.04,3],la:['#47703a'],la2:['#6f9450'],dat:['#3b2a1e'],chau:['#ebe6de','',0,.04,2],denlen:['#ffe6bd'],cua:['#f5f2ec','',0,.04,3],rem:['#c9bba6','vai',.5],nuoc:['#dfe8ea','',0,.3,0],
 led:['#ffd9a0'],dong:['#c79a5b','',0,.5,2.5],guong:['#e8eeee','',0,.9,0],lam:['#fff','tu',1.1,.04,3],nen:['#1f1b18'],nap2:['#a3978a','vai',.5],to1:['#c46f4a'],to2:['#2f4858'],to3:['#d9b382'],to4:['#efe8dc'],to5:['#6d7f6b'],khan:['#d8cfc2','vai',.3],may:['#a48c68','len',.12],kho:['#b0a27e'],phao:['#efebe4'],tranh:['#ffffff','tranh',0],manhinh:['#ffffff','tranh',0]};
let R;try{R=new WebGLRenderer({canvas:$('c'),antialias:true,powerPreference:'high-performance'})}catch(e){bao(TX.loi);throw e}
function bao(t){$('tai').hidden=false;$('tai').innerHTML='<p>'+t+'</p>'}
R.setPixelRatio(Math.min(devicePixelRatio||1,2));R.toneMapping=ACESFilmicToneMapping;R.localClippingEnabled=true;
const S=new Scene(),cam=new PerspectiveCamera(50,1,.04,200),cat=new Plane(new Vector3(0,-1,0),0),cat2=cat.clone();
const nen=new Mesh(new SphereGeometry(90,32,24),new ShaderMaterial({side:BackSide,depthWrite:false,uniforms:{t:{value:0},o:{value:1}},vertexShader:'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`varying vec3 p;uniform float t,o;float h(float n){return fract(sin(n*127.1)*43758.5);}
 void main(){float y=p.y,a=atan(p.z,p.x);vec3 n=mix(vec3(.80,.89,.96),vec3(.36,.60,.88),smoothstep(0.,.6,y)),d=mix(vec3(.16,.15,.26),vec3(.02,.03,.09),smoothstep(0.,.5,y));vec3 c=mix(n,d,t);
 for(int i=0;i<4;i++){float f=float(i),w=52.-f*7.,q=floor(a*w/6.2832*2.),k=h(q+f*31.),k2=h(q*3.1+f*7.),H=-.03-f*.045+k*k*k*(.13-f*.012);float u=fract(a*w/6.2832*2.);if(k2>.25&&u>.06&&u<.94-.2*k2&&y<H){vec3 b=mix(mix(vec3(.77,.83,.88),vec3(.55,.62,.68),f/3.)+(k2-.5)*.05,vec3(.09,.10,.17)-f*.014,t);b+=(u<.5?.018:-.018);float un=u*(5.+floor(k*5.)),vn=(H-y)*(130.-f*18.);float s=smoothstep(.2,.3,fract(un))*smoothstep(.85,.75,fract(un))*step(.35,fract(vn));float on=step(.62,h(floor(un)+floor(vn)*7.+q*13.+f*3.));b=mix(b,b*mix(.93,1.,t),s);b+=s*on*mix(vec3(0.),vec3(.8,.56,.27)*(.5+.5*k2),t)*step(.003,H-y);c=mix(b,c,mix(.45,.12,f/3.)*(1.-.5*t));}}
 if(y<-.16)c=mix(c,mix(vec3(.60,.67,.66),vec3(.035,.04,.07),t),smoothstep(-.16,-.36,y));
 vec3 s=mix(mix(vec3(.955,.945,.925),vec3(.86,.845,.82),smoothstep(.25,-.9,y)),mix(vec3(.10,.115,.16),vec3(.05,.058,.085),smoothstep(.25,-.9,y)),t);gl_FragColor=vec4(mix(c,s,o),1.);}`}));
nen.renderOrder=-9;S.add(nen);
const TL=new TextureLoader(),kho={};
const anh=(u,f)=>new Promise((ok,no)=>TL.load(u,t=>{f(t);ok(t)},undefined,no));
const van=n=>kho[n]||(kho[n]=anh('matbang/3d/tex/'+n+'.webp?v=4',t=>{t.wrapS=t.wrapT=RepeatWrapping;t.colorSpace=SRGBColorSpace;t.anisotropy=8}));
const crt=new WebGLCubeRenderTarget(256,{type:HalfFloatType,generateMipmaps:true,minFilter:LinearMipmapLinearFilter}),trong=new WebGLCubeRenderTarget(4),cc=new CubeCamera(.05,100,crt);
let buoi=0,che='tc',tg=0,hien=null; const DS=[];
const PS={v:.8};
function giai(b,o,n,kieu){return new kieu(b.buffer,b.byteOffset+o,n)}
async function tai({id,guong},stt){
 const [bf,a0,a1]=await Promise.all([fetch('matbang/3d/'+id+'.bin?v=3').then(r=>{if(!r.ok)throw r.status;return r.arrayBuffer()}),...['ngay','toi'].map(x=>anh(`matbang/3d/${id}-${x}.webp?v=3`,t=>{t.colorSpace=NoColorSpace;t.channel=1;t.flipY=false;t.anisotropy=4}))]);
 let z=gunzipSync(new Uint8Array(bf));if(z.byteOffset%4)z=z.slice();const n0=new DataView(z.buffer,z.byteOffset).getUint32(0,true),D=JSON.parse(new TextDecoder().decode(z.subarray(4,4+n0))),B=z.subarray(4+n0);
 D.id=id;const g=new Group(),F={D,g,lm:[a0,a1],mats:[],col:[],stt,guong,tran:null},gx=guong?-1:1;
 for(const e of D.m){
  const vl=VL[e.n]||['#fff'],s=vl[2]||1;let v=e.v,p=giai(B,e.p,v*3,Int16Array),k=giai(B,e.k,v*3,Int8Array),ix=giai(B,e.i,e.c,e.w==4?Uint32Array:Uint16Array),S0=e.a!==undefined&&giai(B,e.a,v*3,Uint8Array),S1=e.t!==undefined&&giai(B,e.t,v*3,Uint8Array),L1=e.u!==undefined&&giai(B,e.u,v*2,Uint16Array);
  if(['chan','vai','sofa','sofa2','nap2'].includes(e.n))[S0,S1]=[S0,S1].map(A=>{let C=Float32Array.from(A);for(let l=0;l<7;l++){const T_=new Float32Array(v*3),D_=new Float32Array(v);for(let i=0;i<ix.length;i+=3)for(let j=0;j<3;j++){const a=ix[i+j],b=ix[i+(j+1)%3];D_[a]++;D_[b]++;for(let c=0;c<3;c++){T_[a*3+c]+=C[b*3+c];T_[b*3+c]+=C[a*3+c]}}for(let i=0;i<v;i++)if(D_[i])for(let c=0;c<3;c++)C[i*3+c]=.4*C[i*3+c]+.6*T_[i*3+c]/D_[i]}return Uint8Array.from(C)});
  if(guong){ix=ix.slice();for(let i=0;i<ix.length;i+=3){const t=ix[i];ix[i]=ix[i+1];ix[i+1]=t}}
  // trục trải vân chọn theo từng mặt; đỉnh dùng chung cho hai trục thì tách đôi
  const X1=e.x!==undefined&&giai(B,e.x,v*2,Uint16Array);let truc=null;if(vl[1]&&!X1){const mp=new Map(),go=[],J=new Uint32Array(ix.length);truc=[];for(let i=0;i<ix.length;i+=3){const[a,b,c]=[ix[i]*3,ix[i+1]*3,ix[i+2]*3],e1=[0,1,2].map(j=>p[b+j]-p[a+j]),e2=[0,1,2].map(j=>p[c+j]-p[a+j]),n=[Math.abs(e1[1]*e2[2]-e1[2]*e2[1]),Math.abs(e1[2]*e2[0]-e1[0]*e2[2]),Math.abs(e1[0]*e2[1]-e1[1]*e2[0])],t=n[2]>=n[0]&&n[2]>=n[1]?2:n[0]>n[1]?0:1;
   for(let j=0;j<3;j++){const q=ix[i+j]*3+t;let m=mp.get(q);if(m===undefined){m=go.length;mp.set(q,m);go.push(ix[i+j]);truc.push(t)}J[i+j]=m}}
   const lay=(A,n)=>{if(!A)return A;const R=new A.constructor(go.length*n);for(let i=0;i<go.length;i++)for(let j=0;j<n;j++)R[i*n+j]=A[go[i]*n+j];return R};p=lay(p,3);k=lay(k,3);S0=lay(S0,3);S1=lay(S1,3);L1=lay(L1,2);ix=J;v=go.length}
  const P=new Float32Array(v*3),N=new Int8Array(v*3),U=new Float32Array(v*2);
  for(let i=0;i<v;i++){const x=p[i*3]/3000*gx,y=p[i*3+2]/3000,zz=-p[i*3+1]/3000;P[i*3]=x;P[i*3+1]=y;P[i*3+2]=zz;N[i*3]=k[i*3]*gx;N[i*3+1]=k[i*3+2];N[i*3+2]=-k[i*3+1];
   if(truc){const t=truc[i],dg=e.n[0]=='t'&&e.n!='tham'&&e.n!='tham2'||e.n=='cuac';let u=t==2?x:t==0?zz:x,w=t==2?zz:y;if(dg&&t!=2)[u,w]=[w,u];U[i*2]=u/s;U[i*2+1]=w/s}}
  const G=new BufferGeometry();G.setAttribute('position',new BufferAttribute(P,3));G.setAttribute('normal',new BufferAttribute(N,3,true));if(X1)for(let i=0;i<v;i++){U[i*2]=X1[i*2]/65535;U[i*2+1]=X1[i*2+1]/65535}if(vl[1])G.setAttribute('uv',new BufferAttribute(U,2));G.setIndex(new BufferAttribute(ix,1));
  const kinh=e.n=='kinh',m=new MeshBasicMaterial({color:kinh?'#cfe3ea':vl[0],side:['la','la2','rem','chan','chan2','vai','kho','tranh','manhinh'].includes(e.n)?DoubleSide:FrontSide});
  if(kinh){m.transparent=true;m.opacity=.09;m.depthWrite=false;m.envMap=crt.texture;m.combine=MixOperation;m.reflectivity=.07;m.side=DoubleSide}
  if(vl[1])m.map=await van(vl[1]);
  if(e.u!==undefined){const q=L1,u1=new Float32Array(v*2);for(let i=0;i<v;i++){u1[i*2]=q[i*2]/65535;u1[i*2+1]=1-q[i*2+1]/65535}G.setAttribute('uv1',new BufferAttribute(u1,2));if(!G.attributes.uv)G.setAttribute('uv',new BufferAttribute(new Float32Array(v*2),2))}
  else if(!kinh){G.setAttribute('s0',new BufferAttribute(S0,3,true));G.setAttribute('s1',new BufferAttribute(S1,3,true))}
  // ánh sáng tính sẵn: trộn ngày và tối
  const lm=e.u!==undefined,ph_=!['guong_'].includes(e.n),sang=e.n=='denlen'?'sg=vec3(mix(.95,2.6,uT));':e.n=='manhinh'?'sg=vec3(mix(.8,1.15,uT));':e.n=='led'?'sg=vec3(mix(1.5,4.2,uT));':'',px_=!kinh&&vl[3];
  if(kinh)F.kinh=m;
  if(!kinh)m.onBeforeCompile=h=>{Object.assign(h.uniforms,{aN:AN,aT:AT,aD:AD,aP:AP,aF:AF,aG:AG,aM:AM,aZ:AZ});h.uniforms.uT=UT;h.uniforms.uP=UP;h.uniforms.l0={value:a0};h.uniforms.l1={value:a1};
   if(px_){h.uniforms.eC=EC;h.uniforms.eP=EP;h.uniforms.eA=EA;h.uniforms.eB=EB;h.uniforms.eK={value:new Vector2(vl[3],vl[4]||0)}}
   h.vertexShader='varying vec3 wP;\n'+(px_?'varying vec3 wN;\n':'')+(lm?'attribute vec2 uv1;varying vec2 vL;\n':'attribute vec3 s0,s1;varying vec3 vA,vB;\n')+h.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n'+(lm?'vL=uv1;':'vA=s0;vB=s1;')+'wP=(modelMatrix*vec4(position,1.)).xyz;'+(px_?'wN=normal;':''));
   h.fragmentShader='uniform sampler2D aN,aT,aD;uniform vec3 aP,aF;uniform float aG,aM,aZ;varying vec3 wP;\n'+(px_?'uniform samplerCube eC;uniform vec3 eP,eA,eB;uniform vec2 eK;varying vec3 wN;\n':'')+'uniform float uT;uniform vec2 uP;'+(lm?'uniform sampler2D l0,l1;varying vec2 vL;\n':'varying vec3 vA,vB;\n')+h.fragmentShader.replace('vec3 outgoingLight = reflectedLight.indirectDiffuse;',`vec3 a_=${lm?'texture2D(l0,vL).rgb':'vA'},b_=${lm?'texture2D(l1,vL).rgb':'vB'};a_=pow(a_,vec3(2.2))*4.;b_=pow(b_,vec3(2.2))*4.;vec3 sg=mix(a_*uP.x/(1.+a_*.3),b_*uP.y/(1.+b_*.15),uT);${sang}
   vec3 outgoingLight=diffuseColor.rgb*sg*mix(1.,mix(.72,.8,uT),aM);${px_?`{vec3 V=normalize(wP-cameraPosition),n=normalize(${['kim','dong','su','chau'].includes(e.n)?'wN':'cross(dFdx(wP),dFdy(wP))'});if(dot(V,n)>0.)n=-n;vec3 r=reflect(V,n),q1=(eB-wP)/r,q2=(eA-wP)/r,mx=max(q1,q2);float d=min(min(mx.x,mx.y),mx.z);vec3 h=wP+r*max(d,0.)-eP;float f=eK.x+(1.-eK.x)*pow(1.-max(dot(-V,n),0.),5.)*${vl[3]>.3?'1.':'.55'};vec3 c=min(textureLod(eC,vec3(-h.x,h.y,h.z),eK.y).rgb,vec3(4.));outgoingLight=mix(outgoingLight,${['kim','dong'].includes(e.n)?'c*diffuseColor.rgb':'c'},f);}`:''}`).replace('#include <colorspace_fragment>',`#include <colorspace_fragment>
   if(aM>.002){vec3 rl=wP-aP;float d=dot(rl,aF);if(d>aZ+.05){vec3 ph=vec3(-aF.z,0.,aF.x);vec2 q=vec2(dot(rl,ph)/(d*1.3),rl.y/(d*1.3));vec2 vi=smoothstep(vec2(1.),vec2(.93),abs(q));if(vi.x*vi.y>0.){vec2 w=q*.5+.5;float s=texture2D(aD,w).r,ro=min(distance(cameraPosition,aP)*.006,.009);if(ro>.0012){vec4 n=vec4(texture2D(aD,w+vec2(ro,0.)).r,texture2D(aD,w-vec2(ro,0.)).r,texture2D(aD,w+vec2(0.,ro)).r,texture2D(aD,w-vec2(0.,ro)).r);n=mix(n,vec4(99.),step(n,vec4(.01)));float m=min(min(n.x,n.y),min(n.z,n.w));if(m<d-.35)s=min(s,m);}float lk=max(fwidth(d)*1.5,.012*d);float k=vi.x*vi.y*(s<.01?0.:1.-smoothstep(.02+lk,.05+lk*2.,d-s));vec2 wa=vec2(aG>.5?1.-w.x:w.x,w.y);vec4 A=mix(texture2D(aN,wa),texture2D(aT,wa),uT);k*=smoothstep(.6,.95,A.a)*aM;gl_FragColor.rgb=mix(gl_FragColor.rgb,A.rgb,k);}}}`)};
  m.customProgramCacheKey=()=>(lm?'L':'V')+sang+(px_?'P'+(vl[3]>.3)+['kim','dong'].includes(e.n):'');
  m.clippingPlanes=[e.n.startsWith('tuong')?cat:cat2];const me=new Mesh(G,m);me.name=e.n;g.add(me);F.mats.push(m);if(e.n=='tran')F.tran=me;
  if(e.n.startsWith('tuong')){const n=new Mesh(G,new MeshBasicMaterial({color:'#3a3d42',side:BackSide,clippingPlanes:[cat]}));n.name='mat';g.add(n);F.mat=(F.mat||[]).concat(n)}
 }
 const[gx0,gy0,q,nx,ny,hx]=D.g,o=new Uint8Array(nx*ny);for(let i=0;i<nx*ny;i++)o[i]=parseInt(hx.substr((i>>3)*2,2),16)>>(7-i%8)&1;
 F.di=(x,z)=>{const i=Math.floor((x*gx-gx0)/q),j=Math.floor((-z-gy0)/q);return i>=0&&j>=0&&i<nx&&j<ny&&o[j*nx+i]?j*nx+i:-1};
 F.tam=k=>new Vector3((gx0+(k%nx+.5)*q)*gx,0,-(gy0+((k/nx|0)+.5)*q));
 F.gan=(x,z)=>{let b=-1,bd=1e9;for(let k=0;k<o.length;k++)if(o[k]){const c=F.tam(k),d=(c.x-x)**2+(c.z-z)**2;if(d<bd){bd=d;b=k}}return b};
 const kc=new Float32Array(nx*ny);for(let k=0;k<o.length;k++)if(o[k]){let r=1;for(;r<5;r++){let v=0;for(const[a,b]of[[r,0],[-r,0],[0,r],[0,-r]]){if(!o[k+a+b*nx]){v=1;break}}if(v)break}kc[k]=r}
 F.duong=(A,Bk)=>{const n=o.length,d=new Float32Array(n).fill(1e9),tr=new Int32Array(n).fill(-1),xong=new Uint8Array(n);d[A]=0;const xo=[[]];xo[0].push(A);
  for(let b=0;b<xo.length;b++)for(let t=0;xo[b]&&t<xo[b].length;t++){const k=xo[b][t];if(xong[k])continue;xong[k]=1;if(k==Bk)b=1e9;const x=k%nx;for(let j=-1;j<2;j++)for(let i=-1;i<2;i++){const m=k+i+j*nx;if(!i&&!j||x+i<0||x+i>=nx||!o[m]||i&&j&&(!o[k+i]||!o[k+j*nx]))continue;const c=d[k]+(i&&j?1.414:1)*(1+1.6/kc[m]);if(c<d[m]-1e-4){d[m]=c;tr[m]=k;const s=Math.floor(c*2);(xo[s]||(xo[s]=[])).push(m)}}if(b>1e8)break}
  if(tr[Bk]<0)return null;let r=[],k=Bk;while(k>=0){r.unshift(F.tam(k));k=tr[k]}
  const s=[r[0]];let i=0;while(i<r.length-1){let j=Math.min(r.length-1,i+40);for(;j>i+1;j--){const a=r[i],b=r[j],m=Math.ceil(a.distanceTo(b)/.05);let ok=1;for(let t=1;t<m&&ok;t++){const h=F.di(a.x+(b.x-a.x)*t/m,a.z+(b.z-a.z)*t/m);if(h<0||kc[h]<Math.min(2,kc[A]))ok=0}if(ok)break}s.push(r[j]);i=j}return s};
 const dem={};D.r.forEach(r=>dem[r[0][0]]=(dem[r[0][0]]||0)+1);
 F.ph=D.r.map(r=>({k:r[0],p:new Vector3(r[1]*gx,0,-r[2]),y:guong?Math.PI-r[3]:r[3],c:new Vector3(r[4]*gx,0,-r[5]),dt:r[7],rong:(r[8]||[]).map((q,i)=>({k:r[0]+'-'+i,x:q[0]*gx,z:-q[1],y:guong?Math.PI-q[2]:q[2],w:q[3],s:q[4],c:q[5]||0})),ten:(CH[r[0]]||CH[r[0][0]]||['?'])[L]+(/^[WG]/.test(r[0])&&dem[r[0][0]]>1?' '+r[0][1]:'')})).filter(r=>r.dt>1.2);
 return F}
const EC={value:null},EP={value:new Vector3()},EA={value:new Vector3()},EB={value:new Vector3()};EC.value=trong.texture;
// ảnh chụp sẵn phủ lên mô hình (scripts/chup_anh.py): chiếu từ đúng chỗ máy ảnh, che khuất xét bằng bản đồ độ sâu
const rong1=new DataTexture(new Uint8Array(4),1,1);rong1.needsUpdate=true;
const AN={value:rong1},AT={value:rong1},AD={value:rong1},AP={value:new Vector3()},AF={value:new Vector3(1,0,0)},AG={value:0},AM={value:0},AZ={value:1.24};
const dRT=new WebGLRenderTarget(1800,1800,{type:HalfFloatType,format:RGBAFormat,minFilter:NearestFilter,magFilter:NearestFilter}),dCam=new PerspectiveCamera(2*Math.atan(1.3)*180/Math.PI,1,1,60),dMat=new ShaderMaterial({side:DoubleSide,vertexShader:'varying float d;void main(){vec4 p=modelViewMatrix*vec4(position,1.);d=-p.z;gl_Position=projectionMatrix*p;}',fragmentShader:'varying float d;void main(){gl_FragColor=vec4(d,0.,0.,1.);}'});
let DSA=null,anhNay='',amDich=0;const khoAnh={};
fetch('matbang/3d/anh.json?v=4').then(r=>r.ok?r.json():{}).then(d=>{DSA=d;if(rong)phuAnh(rong.q)}).catch(()=>{DSA={}});
const taiAnh=u=>khoAnh[u]||(khoAnh[u]=anh('matbang/3d/'+u+'.webp?v=4',t=>{t.colorSpace=NoColorSpace;t.generateMipmaps=true;t.anisotropy=4}).catch(()=>null));
const maAnh=(q,b)=>{const id=F.D.id+'-'+q.k+'-'+b;return DSA&&(DSA[F.D.id]||[]).includes(q.k+'-'+b)?id:''};
async function phuAnh(q){const n=maAnh(q,'n'),t=maAnh(q,'t');anhNay=tg?t:n;AM.value=0;amDich=0;if(!anhNay)return;const toi_=anhNay,[a,b]=await Promise.all([tg?null:taiAnh(n),tg?taiAnh(t):null]);if(anhNay!=toi_||!(a||b))return;
 AN.value=a||b;AT.value=b||a;AP.value.set(q.x-Math.cos(q.y)*LU(q),1.32,q.z+Math.sin(q.y)*LU(q));AF.value.set(Math.cos(q.y),0,-Math.sin(q.y));AG.value=F.guong?1:0;AZ.value=LU(q)+Math.max(.14,q.c);
 dCam.position.copy(AP.value);dCam.near=AZ.value;dCam.updateProjectionMatrix();dCam.lookAt(vv.copy(AP.value).add(AF.value));
 const an=[];F.g.children.forEach(m=>{an.push([m,m.visible]);m.visible=!(m.name=='kinh'||m.name=='mat')});const c1=cat.constant,c2=cat2.constant,ne=nen.visible,vo=vong.visible;cat.constant=cat2.constant=50;nen.visible=vong.visible=false;S.overrideMaterial=dMat;AD.value=rong1;R.setRenderTarget(dRT);R.setClearColor(0,0);R.clear();R.render(S,dCam);R.setRenderTarget(null);S.overrideMaterial=null;nen.visible=ne;vong.visible=vo;an.forEach(([m,v])=>m.visible=v);cat.constant=c1;cat2.constant=c2;AD.value=dRT.texture;amDich=1;
 // tải sẵn ảnh buổi còn lại và góc kế tiếp
 const con=tg?n:t;if(con)taiAnh(con).then(x=>{if(anhNay==toi_&&x)(tg?AN:AT).value=x});if(tour&&tour.ds[tour.i]){const[r_,so]=tour.ds[tour.i],m=r_.rong[so]&&maAnh(r_.rong[so],tg?'t':'n');if(m)taiAnh(m)}}
const UT={value:0},UP={value:new Vector2(1.75,1.35)};
// ---- giao diện
let F=null,H=2.6;const cx=(a,b,t)=>a+(b-a)*t,em=t=>t<.5?4*t*t*t:1-(-2*t+2)**3/2;
let rong=null,zm=1;const O={a:.7,e:.95,r:10,x:0,z:0,da:0},I={p:new Vector3(),yaw:0,pit:-.08,y:1.55};let ph=null,di=null,tour=null,lac=0;
const nhan=$('nhan');
function lamNut(){const h=[];F.ph.slice().sort((a,b)=>'LOKPBNWGSHT'.indexOf(a.k[0])-'LOKPBNWGSHT'.indexOf(b.k[0])).forEach(r=>{h.push(r)});F.thu=h;$('phong').innerHTML=h.map((r,i)=>`<button data-i="${i}">${r.ten}</button>`).join('');
 nhan.innerHTML=h.filter(r=>!'SHT'.includes(r.k[0])).map(r=>`<button data-i="${h.indexOf(r)}">${r.ten}</button>`).join('')}
function vua(){const b=F.D.b,w=b[2]-b[0],h=b[3]-b[1],asp=cam.aspect,f=Math.tan(25*Math.PI/180),d=Math.hypot(w,h);return Math.max(d*.56/(f*Math.min(1,asp)),d*.62/f)*1.0}
function che_(m){che=m;document.body.dataset.che=m;$('goiy').textContent=m=='tc'?TX.m1:TX.m2;$('goiy').classList.remove('an');clearTimeout(che_.t);che_.t=setTimeout(()=>$('goiy').classList.add('an'),5200)}
function doiTang(i){if(F)F.g.visible=false;F=DS[i];F.g.visible=true;hien=i;H=F.D.h;lamNut();document.querySelectorAll('#tang button').forEach((b,j)=>b.classList.toggle('on',i==j));chieu()}
let canChieu=false;function chieu(){canChieu=true}
function veChieu(){canChieu=false;const r=F.thu[0],o=cat.constant,v=nen.material.uniforms.o.value,an=F.mat.map(m=>m.visible);cat.constant=50;nen.material.uniforms.o.value=0;F.tran.visible=true;cat2.constant=50;const am0=AM.value;AM.value=0;const p=che=='tr'?I.p:r.p;cc.position.set(p.x,1.3,p.z);const env=[];F.g.children.forEach(m=>{if(m.material.envMap){env.push([m,m.material.reflectivity]);m.material.reflectivity=0;m.material.envMap=trong.texture}});EC.value=trong.texture;S.add(cc);const tm=R.toneMapping;cc.update(R,S);R.toneMapping=tm;EC.value=crt.texture;AM.value=am0;hop_(cc.position);env.forEach(([m,f])=>{m.material.reflectivity=f;m.material.envMap=crt.texture});cat.constant=o;nen.material.uniforms.o.value=v}
// hộp phòng quanh điểm chụp phản chiếu: dò tường bằng tia ngang
function hop_(p){const w=F.g.children.filter(m=>m.name.startsWith('tuong')&&m.name!='tuongn'||m.name=='tran'),d=(x,y,z)=>{rc.set(p,vv.set(x,y,z));rc.far=12;const h=rc.intersectObjects(w,false)[0];rc.far=Infinity;return h?h.distance:6};EP.value.copy(p);EA.value.set(p.x-d(-1,0,0),0,p.z-d(0,0,-1));EB.value.set(p.x+d(1,0,0),H,p.z+d(0,0,1))}
const TC=()=>{const c=new Vector3(O.x+Math.cos(O.a)*Math.sin(O.e)*O.r,Math.cos(O.e)*O.r,O.z+Math.sin(O.a)*Math.sin(O.e)*O.r);return{p:c,t:new Vector3(O.x,.5,O.z),f:50}};
// góc rộng: máy lùi ra sau bức tường gần, mặt cắt gần của máy ẩn bức tường đó
const LU=q=>Math.max(.05,.85-Math.max(0,q.c-.14));
const RG=(q,t=0,k=0,oy=0,op=0)=>{const asp=cam.aspect,hf=asp<1?.5:Math.min(.76,Math.atan(Math.tan(.66)*asp)),vf=Math.min(.86,Math.atan(Math.tan(hf)/asp)),lui=LU(q),vao=.32*k,quay=Math.min(.42,Math.max(asp<1?.1:.05,Math.atan(q.w*.5/(lui+q.s*.62))-Math.atan(Math.tan(vf)*asp)*.86))*t,y=q.y-quay+oy,dx=Math.cos(q.y),dz=-Math.sin(q.y),d=vao-lui,ng=.07*t,ye=1.32,x=q.x+dx*d-dz*ng,z=q.z+dz*d+dx*ng;
 return{p:new Vector3(x,ye,z),t:new Vector3(x+Math.cos(y)*3,ye-(asp<1?.15:.1)+3*Math.tan(op),z-Math.sin(y)*3),f:vf*114.6,n:Math.max(.04,(lui-vao+Math.max(.14,q.c))*Math.cos(Math.min(1.2,Math.abs(quay-oy)+Math.atan(Math.tan(vf)*asp)*.0))-.02)}};
const TR=()=>({p:new Vector3(I.p.x,I.y,I.p.z),t:new Vector3(I.p.x+Math.cos(I.yaw)*Math.cos(I.pit),I.y+Math.sin(I.pit),I.p.z-Math.sin(I.yaw)*Math.cos(I.pit)),f:(cam.aspect<1?90:64)*zm});
function bay(m,ms=1700){const a=m=='tr'?TC():rong?RG(rong.q,rong.t,rong.k,rong.oy,rong.op):TR(),b=m=='tr'?(rong?RG(rong.q,rong.t,rong.k,rong.oy,rong.op):TR()):TC();if(m!='tr')rong=null;ph={a,b,t0:performance.now(),ms,m};if(m=='tr')che_('tr');else{che_('tc')}}
function dung(){tour=null;document.body.classList.remove('tour')}
function toi(r,so=0){const i=F.thu.indexOf(r);document.querySelectorAll('#phong button').forEach((b,j)=>b.classList.toggle('on',i==j));
 di=null;zm=1;I.p.copy(r.p);const q=r.rong[so];if(q){I.yaw=q.y;I.pit=-.04}else{I.yaw=r.y;I.pit=pt(r)}
 const dat=()=>{rong=q?{q,t:0,k:0,t0:performance.now()}:null;if(q)phuAnh(q);else{anhNay='';amDich=0}};
 if(che!='tr'){dat();bay('tr');chieu();return}
 $('mo').classList.add('on');setTimeout(()=>{dat();chieu();setTimeout(()=>$('mo').classList.remove('on'),40)},240)}
// rời góc rộng: máy trượt vào đứng trong phòng, từ đó nhìn quanh và đi lại
function vaoTrong(){if(!rong)return;const a=RG(rong.q,rong.t,rong.k,rong.oy,rong.op),q=rong.q,m=F.tam(F.gan(q.x+Math.cos(q.y)*Math.min(1.1,q.s*.3),q.z-Math.sin(q.y)*Math.min(1.1,q.s*.3)));const oy=rong.oy||0;rong=null;I.p.copy(m);I.yaw=q.y+oy;I.pit=-.05;ph={a,song:1,t0:performance.now(),ms:650,m:'tr'}}
const pt=r=>r.k[0]=='W'?-.32:-.1;
function di_(p,yaw,pp=-.1){const A=F.gan(I.p.x,I.p.z),B=F.gan(p.x,p.z),d=F.duong(A,B);
 if(!d){di=null;$('mo').classList.add('on');setTimeout(()=>{I.p.copy(p);if(yaw!=null)I.yaw=yaw;I.pit=pp;chieu();$('mo').classList.remove('on')},260);return}
 d[0]=I.p.clone();let l=[0];for(let i=1;i<d.length;i++)l.push(l[i-1]+d[i].distanceTo(d[i-1]));di={d,l,s:0,yaw,pp,xoay:yaw!=null}}
const gocgan=(a,b)=>{let d=(b-a)%(2*Math.PI);if(d>Math.PI)d-=2*Math.PI;if(d<-Math.PI)d+=2*Math.PI;return d};
function diem(d,s){const L_=d.l,n=L_.length;if(s>=L_[n-1])return d.d[n-1].clone();let i=1;while(L_[i]<s)i++;return d.d[i-1].clone().lerp(d.d[i],(s-L_[i-1])/(L_[i]-L_[i-1]||1))}
const dsTour=()=>F.thu.filter(r=>!'SHT'.includes(r.k[0])).flatMap(r=>r.rong.length>1&&!'WG'.includes(r.k[0])?[[r,0],[r,1]]:[[r,0]]);
function buocTour(){if(!tour)return;if(tour.i>=tour.ds.length){if(DS[hien+1]&&!tour.len){$('mo').classList.add('on');const T0=tour;T0.cho=-9;setTimeout(()=>{if(tour!=T0){$('mo').classList.remove('on');return}rong=null;doiTang(hien+1);tour={ds:dsTour(),i:0,cho:0,len:1};buocTour()},260);return}dung();setTimeout(()=>bay('tc'),300);return}const[r,so]=tour.ds[tour.i++];toi(r,so);tour.cho=0}
$('vao').onclick=()=>{dung();if(che=='tr'){di=null;bay('tc')}else toi(F.thu[0])};
$('tham').onclick=()=>{if(tour){dung();di=null;return}tour={ds:dsTour(),i:0,cho:0,len:hien>0};document.body.classList.add('tour');buocTour()};
$('ngay').onclick=()=>{tg=tg?0:1;document.body.classList.toggle('toi',!!tg);$('ngay').lastChild.textContent=tg?TX.ngay:TX.toi;if(rong)phuAnh(rong.q);else if(AN.value===AT.value)amDich=0;setTimeout(chieu,900)};
$('phong').onclick=nhan.onclick=e=>{const b=e.target.closest('button');if(b){dung();toi(F.thu[+b.dataset.i])}};
if(Q.get('nhung'))document.body.classList.add('nhung');
$('dong').onclick=()=>{if(parent!=window)parent.postMessage('dong3d','*');else if(history.length>1)history.back();else location.href='./'};
// ---- chuột, chạm, phím
const cv=$('c'),tay=new Map();let kc0=0,xa=0,t0=0,vt=[0,0];const rc=new Raycaster(),vong=new Mesh(new RingGeometry(.13,.17,40),new MeshBasicMaterial({color:'#fff',transparent:true,opacity:0,depthTest:false}));vong.rotation.x=-Math.PI/2;S.add(vong);
cv.addEventListener('pointerdown',e=>{cv.setPointerCapture(e.pointerId);tay.set(e.pointerId,[e.clientX,e.clientY]);xa=0;t0=performance.now();vt=[0,0];lac=1;if(tour)dung();if(tay.size==2){const[a,b]=[...tay.values()];kc0=Math.hypot(a[0]-b[0],a[1]-b[1])}});
cv.addEventListener('pointermove',e=>{const o=tay.get(e.pointerId);if(!o)return;const dx=e.clientX-o[0],dy=e.clientY-o[1];tay.set(e.pointerId,[e.clientX,e.clientY]);xa+=Math.hypot(dx,dy);
 if(tay.size==2){const[a,b]=[...tay.values()],k=Math.hypot(a[0]-b[0],a[1]-b[1]);if(che=='tc'){O.r=Math.min(O.max*1.5,Math.max(3,O.r*kc0/k));const s=O.r*.0006;O.x-=(-Math.sin(O.a)*-dx+Math.cos(O.a)*dy)*s*-1*-1;O.z-=(Math.cos(O.a)*-dx+Math.sin(O.a)*dy)*s}else if(!rong)zm=Math.min(1.12,Math.max(.45,zm*kc0/k));kc0=k;return}
 xoay(dx,dy);vt=[dx,dy]});
function xoay(dx,dy){if(che=='tc'){O.a+=dx*.006;O.e=Math.min(1.35,Math.max(.06,O.e-dy*.005))}else{if(rong){const k=cam.fov/innerHeight*Math.PI/180*1.1;rong.oy=(rong.oy||0)+dx*k;rong.op=Math.max(-.32,Math.min(.4,(rong.op||0)+dy*k));if(Math.abs(rong.oy)>(cam.aspect<1?.62:.42))vaoTrong();return}const k=cam.fov/innerHeight*Math.PI/180*1.25;I.yaw+=dx*k;I.pit=Math.min(1.1,Math.max(-1.1,I.pit+dy*k));if(di)di.xoay=false,di.tay=true}}
const het=e=>{if(!tay.delete(e.pointerId))return;if(xa<9&&performance.now()-t0<400&&!tay.size)cham(e)};cv.addEventListener('pointerup',het);cv.addEventListener('pointercancel',e=>tay.delete(e.pointerId));
function cham(e){if(rong&&che=='tr'){vaoTrong();setTimeout(()=>cham(e),700);return}rc.setFromCamera(new Vector2(e.clientX/innerWidth*2-1,1-e.clientY/innerHeight*2),cam);const y=rc.ray;if(y.direction.y>-.02){if(che=='tr'){const p=I.p.clone();for(let t=0;t<1.4;t+=.05){const q=p.clone().add(new Vector3(y.direction.x,0,y.direction.z).normalize().multiplyScalar(t));if(F.di(q.x,q.z)>=0)I.q=q;else break}if(I.q)di_(I.q,null)}return}
 const t=-y.origin.y/y.direction.y;let p=y.origin.clone().addScaledVector(y.direction,t);
 if(che=='tc'){let b=null,bd=2.2;for(const r of F.thu){const d=Math.min(r.c.distanceTo(p),r.p.distanceTo(p));if(d<bd){bd=d;b=r}}if(b)toi(b);return}
 const h=rc.intersectObjects(F.g.children.filter(m=>m.name=='tuong'||m.name=='tuongw'||m.name=='cua'),false)[0];if(h&&h.distance<t-.1)p=h.point.clone().addScaledVector(y.direction,-.4);
 const m=F.tam(F.gan(p.x,p.z));vong.position.set(m.x,.03,m.z);vong.material.opacity=.95;di_(m,null)}
cv.addEventListener('wheel',e=>{e.preventDefault();lac=1;if(che=='tc')O.r=Math.min(O.max*1.5,Math.max(3,O.r*(1+e.deltaY*.001)));else{if(rong)vaoTrong();buoc(-e.deltaY*.0022)}},{passive:false});
function buoc(s,n=0){const x=Math.cos(I.yaw+n)*s,z=-Math.sin(I.yaw+n)*s;if(F.di(I.p.x+x,I.p.z+z)>=0||F.di(I.p.x,I.p.z)<0&&0){I.p.x+=x;I.p.z+=z}else if(F.di(I.p.x+x,I.p.z)>=0)I.p.x+=x;else if(F.di(I.p.x,I.p.z+z)>=0)I.p.z+=z}
const phim={};addEventListener('keydown',e=>{phim[e.key.toLowerCase()]=1;if(e.key=='Escape')$('dong').click()});addEventListener('keyup',e=>delete phim[e.key.toLowerCase()]);
function co(){R.setSize(innerWidth,innerHeight,false);cam.aspect=innerWidth/innerHeight;if(F){const c=O.max;O.max=vua();O.r=c?O.r*O.max/c:O.max}}addEventListener('resize',co);
// ---- vòng vẽ
let tr=0,mo=0,khoi=0;const vv=new Vector3();
function ve(t){requestAnimationFrame(ve);const dt=Math.min(.05,(t-tr)/1000||0);tr=t;if(!F)return;
 if(!khoi)khoi=t;const k0=Q.has('nhanh')?1:Math.min(1,(t-khoi)/1700);
 UT.value+=(tg-UT.value)*Math.min(1,dt*4);if(Math.abs(tg-UT.value)<.003)UT.value=tg;nen.material.uniforms.t.value=UT.value;
 if(che=='tr'&&!ph){let vx=0,n=0;if(phim.w||phim.arrowup)vx=1;if(phim.s||phim.arrowdown)vx=-1;if(vx||phim.a||phim.d)rong&&vaoTrong();if(vx){di=null;buoc(vx*dt*1.7)}if(phim.a)buoc(dt*1.4,Math.PI/2);if(phim.d)buoc(dt*1.4,-Math.PI/2);if(phim.arrowleft)I.yaw+=dt*1.5;if(phim.arrowright)I.yaw-=dt*1.5;
  if(di){const n=di.l[di.l.length-1];di.v=Math.min(1.5,(di.v||0)+dt*2.4);const con=n-di.s,v=Math.min(di.v,.25+con*1.8);di.s=Math.min(n,di.s+v*dt);I.p.copy(diem(di,di.s));
   if(!di.tay){const f=diem(di,Math.min(n,di.s+.7)),nh=con<1.1&&di.yaw!=null||n<.05?di.yaw:Math.hypot(f.x-I.p.x,f.z-I.p.z)>.12?Math.atan2(-(f.z-I.p.z),f.x-I.p.x):null;if(nh!=null&&(di.yaw!=null||n>1)){const g=gocgan(I.yaw,nh);I.yaw+=g*Math.min(1,dt*2.6)}I.pit+=((con<1.1?di.pp:-.1)-I.pit)*Math.min(1,dt*2)}
   if(di.s>=n-.004&&(di.tay||di.yaw==null||Math.abs(gocgan(I.yaw,di.yaw))<.03)){di=null;chieu()}}
  else if(tour){tour.cho+=dt;if(tour.cho>5.2)buocTour()}
  if(rong&&!rong.giu){const z=Math.max(0,Math.min(1,(t-rong.t0)/(tour?5600:9000))),e=z*z*(3-2*z);rong.k=e*(tour?1:.55);rong.t=tour?(tour.i%2?1:-1)*(e*2-1):.35*Math.sin((t-rong.t0)/4200)}
  if(!tay.size&&Math.abs(vt[0])+Math.abs(vt[1])>.4){xoay(vt[0]*.8,vt[1]*.8);vt[0]*=.88;vt[1]*=.88}}
 else if(che=='tc'&&!ph){if(!lac&&!Q.has('nhanh'))O.a+=dt*.16;if(!tay.size&&Math.abs(vt[0])>.3){xoay(vt[0]*.8,vt[1]*.5);vt[0]*=.9;vt[1]*=.9}}
 let c=che=='tc'?TC():rong?RG(rong.q,rong.t,rong.k,rong.oy,rong.op):TR(),w=che=='tr'?1:0;
 if(ph){const q=Math.min(1,(t-ph.t0)/ph.ms),e=em(q);if(ph.song)ph.b=TR();else if(rong&&ph.m=='tr'){rong.t0=t;ph.b=RG(rong.q,rong.t,rong.k,rong.oy,rong.op)}c={p:ph.a.p.clone().lerp(ph.b.p,e),t:ph.a.t.clone().lerp(ph.b.t,e),f:cx(ph.a.f,ph.b.f,e),n:cx(ph.a.n||.04,ph.b.n||.04,ph.m=='tr'&&!ph.song?e*e*e:e)};w=ph.song?1:ph.m=='tr'?e:1-e;if(q>=1)ph=null}
 cam.position.copy(c.p);cam.up.set(0,1,0);cam.lookAt(c.t);if(Math.abs(cam.fov-c.f)>.01){cam.fov=c.f}cam.near=c.n||.04;cam.updateProjectionMatrix();nen.position.copy(cam.position);nen.material.uniforms.o.value=1-Math.min(1,Math.max(0,(w-.55)/.3));
 {const xa=che=='tc'||rong?0:Math.hypot(I.p.x-AP.value.x,I.p.z-AP.value.z),d_=che=='tc'&&!ph?0:amDich*(1-Math.min(1,Math.max(0,(xa-1.7)/1.1)))*(w>.5?1:0);AM.value+=(d_-AM.value)*Math.min(1,dt*5);if(F.kinh)F.kinh.opacity=.09*(1-.75*AM.value)}
 const dai=che=='tc'&&!ph?1:1-w;cat.constant=w>.85?H+1:k0<1?.02+em(k0)*(1.75):cx(H+.05,1.77,Math.min(1,dai*1.4));
 cat2.constant=k0<1?cat.constant*1.35:cx(5,2.4,dai);F.tran.visible=w>.8;F.mat.forEach(m=>m.visible=w<.85);PS.v=1;vong.material.opacity*=.965;
 R.toneMappingExposure=cx(cx(1.,.93,w),1.,UT.value);
 if(canChieu&&!ph&&k0>=1)veChieu();R.render(S,cam);
 const mo_=che=='tc'&&!ph&&k0>=1;nhan.style.opacity=mo_?1:0;nhan.style.pointerEvents=mo_?'':'none';if(mo_)for(const b of nhan.children){const r=F.thu[+b.dataset.i];vv.set(r.c.x,.3,r.c.z).project(cam);b.style.transform=`translate(${(vv.x+1)/2*innerWidth}px,${(1-vv.y)/2*innerHeight}px) translate(-50%,-50%)`}
}
async function chay(){co();$('vao').title=TX.vao;document.querySelector('#vao .a').textContent=TX.vao;document.querySelector('#vao .b').textContent=TX.tc;document.querySelector('#tham .a').textContent=TX.tour;document.querySelector('#tham .b').textContent=TX.dung;$('ngay').lastChild.textContent=TX.toi;if(Q.get('t'))$('ten').textContent=Q.get('t').slice(0,60);
 try{const f=await tai(TANG[0],0);DS[0]=f;S.add(f.g);doiTang(0);O.max=vua();O.r=O.max;if(cam.aspect<1){O.a=Math.PI/2+.5}che_('tc');$('tai').hidden=true;requestAnimationFrame(ve);
  if(TANG.length>1){for(let i=1;i<TANG.length;i++){DS[i]=await tai(TANG[i],i);DS[i].g.visible=false;S.add(DS[i].g)}$('tang').innerHTML=[TX.duoi,TX.tren].map((x,i)=>`<button class="${i?'':'on'}">${x}</button>`).join('');$('tang').onclick=e=>{const i=[...$('tang').children].indexOf(e.target);if(i<0||i==hien)return;dung();di=null;if(che=='tr'){$('mo').classList.add('on');setTimeout(()=>{doiTang(i);const r=F.thu[0];I.p.copy(r.p);I.yaw=r.y;$('mo').classList.remove('on')},260)}else{doiTang(i);khoi=0;O.r=O.max=vua()}}}
  window.X3={rong:(i,k,t,z)=>{const r=F.thu[i];ph=null;che_('tr');I.p.copy(r.p);rong={q:r.rong[k],t,k:z,giu:1};phuAnh(r.rong[k]);chieu()},nr:()=>F.thu.map(r=>r.rong),O,I,toi:i=>toi(F.thu[i]),ds:()=>F.thu.map(r=>r.k),xong:()=>!di&&!ph,sang:v=>{if(tg!=v&&rong)setTimeout(()=>phuAnh(rong.q),0);tg=v;document.body.classList.toggle('toi',!!v);UT.value=v;chieu()},lm:()=>R.info.render,F:()=>F}
 }catch(e){console.error(e);bao(TX.loi)}}
chay();
