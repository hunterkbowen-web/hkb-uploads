// Farthing 3D style test. One of four looks, picked by STYLE. Built from smooth 3D shapes, not the house paper parts.
import {T,PI,cl,lp} from 'engine/eng.js';
import {scene,gl} from 'engine/core.js';
import * as X from 'engine/fx.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
const {tw}=X;
const STYLE='storybook';
const BR='#8e5c38',BR2='#6a4028',CR='#f1e2c4',DK='#1e1410',BK='#e8a43a',BL='#ec8f86',LG='#d9903e';
const SKIN='#c98d62',HAIR='#3a2418',ROBE='#efe6d2',MANT='#9c3f34',SASH='#8a5a34';
const SKY={clay:['#f0a878','#fde2c2',0xfbd7b5],toy:['#6fbde8','#e6f4f4',0xd8ecf0],plush:['#e8894e','#ffe0a0',0xffd8a0],storybook:['#93aed4','#f6ddb2',0xeed8bc]}[STYLE];
const LAND={clay:['#c9a06a','#9fae6a','#8a9a5c'],toy:['#e9cf92','#7cc06a','#5fa65a'],plush:['#d8b27a','#a3a862','#8b9452'],storybook:['#e2c48e','#a9bd7e','#93a86e']}[STYLE];

// ---------------------------------------------------------------- materials
let GRAD=null,BUMP=null,ENV=null;
function gradMap(){if(GRAD)return GRAD;const d=new Uint8Array([70,70,70,255,160,160,160,255,235,235,235,255]);GRAD=new T.DataTexture(d,3,1);GRAD.minFilter=GRAD.magFilter=T.NearestFilter;GRAD.needsUpdate=true;return GRAD}
function bump(){if(BUMP)return BUMP;const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');const im=g.createImageData(256,256);for(let i=0;i<256*256;i++){const v=128+((Math.sin(i*12.9898)*43758.5)%1)*60;im.data[i*4]=im.data[i*4+1]=im.data[i*4+2]=v;im.data[i*4+3]=255}g.putImageData(im,0,0);g.filter='blur(1.2px)';g.drawImage(c,0,0);BUMP=new T.CanvasTexture(c);BUMP.wrapS=BUMP.wrapT=T.RepeatWrapping;BUMP.repeat.set(3,3);return BUMP}
function env(){if(ENV)return ENV;const p=new T.PMREMGenerator(gl);ENV=p.fromScene(new RoomEnvironment(),.04).texture;return ENV}
const lighter=(c,k)=>new T.Color(c).lerp(new T.Color('#ffffff'),k);
function M(c,o={}){
  if(o.basic)return new T.MeshBasicMaterial({color:c,transparent:!!o.op,opacity:o.op??1});
  const side=o.two?T.DoubleSide:T.FrontSide,op=o.op!==undefined?{transparent:true,opacity:o.op}:{};
  if(o.eye){if(STYLE=='storybook')return new T.MeshToonMaterial({color:c,gradientMap:gradMap()});return new T.MeshPhysicalMaterial({color:c,roughness:.12,clearcoat:1,clearcoatRoughness:.05})}
  if(STYLE=='clay')return new T.MeshStandardMaterial({color:c,roughness:.93,metalness:0,bumpMap:bump(),bumpScale:o.flat?0:1.2,side,...op});
  if(STYLE=='toy')return new T.MeshPhysicalMaterial({color:c,roughness:o.cloth?.55:.3,clearcoat:o.cloth?.2:1,clearcoatRoughness:.08,side,...op});
  if(STYLE=='plush')return new T.MeshPhysicalMaterial({color:c,roughness:.78,sheen:1,sheenRoughness:.42,sheenColor:lighter(c,.55),side,...op});
  return new T.MeshToonMaterial({color:c,gradientMap:gradMap(),side,...op})}
const LINE=new T.MeshBasicMaterial({color:'#2a1a14',side:T.BackSide});
// clay gets small thumb-pressed lumps; the noise comes from position, so sphere seams stay closed
function lumpy(geo,a){if(STYLE!='clay'||!a)return geo;const p=geo.attributes.position,n=geo.attributes.normal,v=new T.Vector3();for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);const k=Math.sin(v.x*37+v.y*11)*Math.sin(v.y*29-v.z*17)*Math.sin(v.z*23+v.x*13);const d=a*k;p.setXYZ(i,v.x+n.getX(i)*d,v.y+n.getY(i)*d,v.z+n.getZ(i)*d)}geo.computeVertexNormals();return geo}
function mesh(par,geo,c,o={}){const m=new T.Mesh(geo,o.mat||M(c,o));m.castShadow=!o.noshadow;m.receiveShadow=true;if(o.p)m.position.set(...o.p);if(o.s)m.scale.set(...o.s);if(o.r)m.rotation.set(...o.r);par.add(m);
  if(STYLE=='storybook'&&!o.noline){const l=new T.Mesh(geo,LINE);l.scale.setScalar(o.lw||1.055);l.castShadow=false;m.add(l)}return m}
const G=(par,x=0,y=0,z=0)=>{const g=new T.Group();g.position.set(x,y,z);par.add(g);return g};
const ball=(par,r,c,p,s=[1,1,1],o={})=>mesh(par,lumpy(new T.SphereGeometry(r,56,40),o.lump??r*.035),c,{p,s,...o});
const cap=(par,r,len,c,p,rot=[0,0,0],o={})=>mesh(par,lumpy(new T.CapsuleGeometry(r,len,10,24),o.lump??r*.03),c,{p,r:rot,...o});
const cone=(par,r,h,c,p,rot=[0,0,0],s=[1,1,1],o={})=>mesh(par,new T.ConeGeometry(r,h,32),c,{p,r:rot,s,...o});

// ---------------------------------------------------------------- FARTHING (about .95 tall, feet at y=0, facing +z)
export function farthing(){
  const g=new T.Group(),F={g};
  F.legs=[-1,1].map(d=>{const l=G(g,d*.11,0,.02);cap(l,.018,.16,LG,[0,.1,0],[0,0,0],{noline:1});[-.5,0,.5].forEach(a=>cap(l,.014,.06,LG,[Math.sin(a)*.04,.012,Math.cos(a)*.04],[PI/2,a,0],{noline:1}));return l});
  const b=F.b=G(g,0,.48,0);
  ball(b,.42,BR,[0,0,0],[1,.98,.92]);
  ball(b,.3,CR,[0,-.07,.24],[1,1.05,.55],{lw:1.03});
  F.tail=G(b,0,-.12,-.36);cone(F.tail,.13,.32,BR2,[0,0,-.12],[-PI/2-.5,0,0],[1,1,.38]);
  F.w=[-1,1].map(d=>{const w=G(b,d*.39,.02,-.02);ball(w,.2,BR2,[0,-.08,0],[.42,1.1,.82]);w.rotation.z=d*.22;return w});
  const h=F.h=G(b,0,.06,0);
  F.e=[-1,1].map(d=>{const e=G(h,d*.145,.1,.345);e.rotation.y=d*.32;ball(e,.078,DK,[0,0,0],[1,1.15,.55],{eye:1,lump:0,noline:1});ball(e,.024,'#ffffff',[.026,.036,.04],[1,1,1],{basic:1,noshadow:1,noline:1});return e});
  F.br=[-1,1].map(d=>{const q=G(h,d*.15,.245,.36);cap(q,.017,.08,BR2,[0,0,0],[0,0,PI/2],{noline:1});return q});
  [-1,1].forEach(d=>ball(h,.055,BL,[d*.25,-.02,.33],[1,.6,.3],{op:.85,noline:1,lump:0,noshadow:1}));
  F.bk=G(h,0,-.02,.4);cone(F.bk,.06,.14,BK,[0,0,.02],[PI/2+.45,0,0]);
  F.lb=G(h,0,-.045,.385);cone(F.lb,.045,.09,'#c8862c',[0,-.02,.02],[PI/2+.95,0,0],[1,1,1],{noline:1});
  F.f=G(b,0,.4,-.02);[[-.35,.1],[0,.14],[.35,.09]].forEach(([a,l])=>cone(F.f,.035,l,BR2,[Math.sin(a)*.05,l/2,0],[0,0,-a]));
  return F}
// p: talk, worry 0..1, calm 0..1, look [x,y], hop
function fpose(F,t,p){const seed=F.seed||0;F.b.position.y=.48+.012*Math.sin(t*2.6+seed)+(p.hop||0);F.b.rotation.z=.03*Math.sin(t*1.3+seed);
  const lk=p.look||[0,0];F.h.rotation.y=lk[0]*.25;F.h.rotation.x=-lk[1]*.12;F.b.rotation.y=lk[0]*.12;
  const bl=((t+seed*3)%3.7)<.13?.12:1;F.e.forEach(e=>e.scale.y=bl);
  const w=p.worry||0,hp=p.happy||0;F.br.forEach((q,i)=>{const d=i?1:-1;q.rotation.z=-d*(.42*w-.22*hp);q.position.y=.245+.02*w});
  F.lb.rotation.x=p.talk?.32*Math.max(0,Math.sin(t*14+seed)):0;
  F.w.forEach((w_,i)=>{const d=i?1:-1;w_.rotation.z=d*(.22+(p.flap?.5*Math.max(0,Math.sin(t*16)):0)+.05*Math.sin(t*2+i))});
  F.f.rotation.z=.12*Math.sin(t*3);F.f.rotation.x=-.5*(p.calm||0);F.f.scale.y=1-.35*(p.calm||0)}

// the worry list: a long paper strip lying on the ground, curled up at the end, numbered lines
function listTex(){const c=document.createElement('canvas');c.width=128;c.height=512;const g=c.getContext('2d');g.fillStyle='#f6eedb';g.fillRect(0,0,128,512);g.fillStyle='#3a2a20';g.font='bold 26px serif';g.fillText('WORRIES',10,34);g.lineWidth=3;g.strokeStyle='#5a4636';g.font='18px serif';
  for(let i=0;i<11;i++){const y=70+i*40;g.fillText(String(37+i)+'.',8,y);g.beginPath();g.moveTo(42,y-6);for(let x=42;x<118;x+=6)g.lineTo(x,y-6+Math.sin(x*.5+i)*3);g.stroke()}const x=new T.CanvasTexture(c);x.colorSpace=T.SRGBColorSpace;return x}
function list(par){const geo=new T.PlaneGeometry(.28,1.1,1,60),p=geo.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i)+.55;let yy=0,zz=0;if(y<.8){zz=y;yy=.004}else{const a=(y-.8)/.07;zz=.8+Math.sin(a)*.07;yy=.004+(1-Math.cos(a))*.07}p.setXYZ(i,p.getX(i),yy,-zz)}geo.computeVertexNormals();
  const m=STYLE=='storybook'?new T.MeshToonMaterial({map:listTex(),gradientMap:gradMap(),side:T.DoubleSide}):new T.MeshStandardMaterial({map:listTex(),roughness:.9,side:T.DoubleSide});const k=new T.Mesh(geo,m);k.castShadow=k.receiveShadow=true;par.add(k);return k}

// ---------------------------------------------------------------- JESUS (about 1.85 tall, calm, warm, no halo)
function lathe(par,pts,c,o={}){return mesh(par,new T.LatheGeometry(pts.map(([r,y])=>new T.Vector2(r,y)),64,o.phi0||0,o.phiL||PI*2),c,o)}
export function jesus(){
  const g=new T.Group(),J={g};
  lathe(g,[[0,0],[.3,0],[.31,.05],[.27,.5],[.22,.9],[.2,1.15],[.225,1.3],[.235,1.38],[.2,1.45],[.08,1.5],[0,1.5]],ROBE,{cloth:1});
  lathe(g,[[.285,.32],[.27,.55],[.235,.9],[.215,1.15],[.24,1.3],[.25,1.38],[.215,1.46],[.1,1.51]],MANT,{two:1,phi0:PI*.55,phiL:PI*1.25,cloth:1});
  mesh(g,new T.TorusGeometry(.222,.022,12,48),SASH,{p:[0,.92,0],r:[PI/2,0,0]});
  [-1,1].forEach(d=>ball(g,.055,'#6a4a30',[d*.1,.03,.22],[1,.5,1.6],{noline:1}));
  cap(g,.05,.06,SKIN,[0,1.52,0],[0,0,0],{noline:1});
  const H=J.h=G(g,0,1.67,0);
  ball(H,.14,SKIN,[0,0,0],[.95,1.08,.95]);
  mesh(H,new T.SphereGeometry(.152,48,32,0,PI*2,0,1.05),HAIR,{p:[0,.012,-.004],s:[.97,1.07,.98]});
  mesh(H,new T.SphereGeometry(.152,48,32,PI*.95,PI*1.1,0,2.7),HAIR,{p:[0,.005,-.01],s:[.98,1.08,1]});
  ball(H,.12,HAIR,[0,-.15,-.075],[1.35,1.45,.55]);
  mesh(H,new T.SphereGeometry(.146,48,32,PI*.08,PI*.84,1.78,1.05),HAIR,{p:[0,.0,0],s:[.96,1.1,.98]});
  cap(H,.014,.07,HAIR,[0,-.05,.142],[0,0,PI/2],{noline:1});
  J.m=ball(H,.02,'#3a1a14',[0,-.078,.14],[1.3,.6,.5],{noline:1,lump:0});
  ball(H,.02,'#b57a50',[0,-.012,.138],[1,1,1],{noline:1});
  J.e=[-1,1].map(d=>{const e=G(H,d*.05,.02,.122);ball(e,.02,DK,[0,0,0],[1,1.25,.55],{eye:1,lump:0,noline:1});ball(e,.007,'#ffffff',[.007,.009,.01],[1,1,1],{basic:1,noshadow:1,noline:1});return e});
  [-1,1].forEach(d=>cap(H,.009,.035,HAIR,[d*.052,.062,.128],[0,0,PI/2-d*.12],{noline:1}));
  // left arm rests, right arm offers toward the sparrow
  const L=G(g,-.24,1.36,0);cap(L,.055,.42,ROBE,[0,-.25,.02],[.12,0,.08],{cloth:1});ball(L,.048,SKIN,[-.02,-.52,.07]);
  J.ra=G(g,.24,1.36,0);cap(J.ra,.055,.42,ROBE,[0,-.25,0],[0,0,0],{cloth:1});ball(J.ra,.05,SKIN,[0,-.5,0],[1,.9,1.2]);
  return J}
function jpose(J,t,p){J.g.position.y=.004*Math.sin(t*1.9);const talk=p.talk&&Math.sin(t*9.5)>-.2;J.m.scale.set(1.3,talk?.6+.9*Math.abs(Math.sin(t*9.5)):.35,.5);
  const bl=(t%4.1)<.12?.1:1;J.e.forEach(e=>e.scale.y=bl);J.h.rotation.y=(p.look??.35)+.03*Math.sin(t*.7);J.h.rotation.x=.12+.02*Math.sin(t*1.1);J.h.rotation.z=-.05;
  const u=p.reach??0;J.ra.rotation.x=lp(0,-1.15,u);J.ra.rotation.z=lp(.08,-.35,u)+.03*Math.sin(t*1.4)}

// ---------------------------------------------------------------- the place: a soft hillside at golden hour
function world(){const s=scene({top:SKY[0],bot:SKY[1],hc:0xfff0dc,hg:0xb8906a,sc:0xffd9a8,si:2.6,hi:1.3,sun:[-5,8,7],sh:5,sr:7,fog:[SKY[2],9,30]});
  if(STYLE!='storybook'){gl.toneMapping=T.ACESFilmicToneMapping;gl.toneMappingExposure=STYLE=='toy'?1.05:1.15;s.environment=env();s.environmentIntensity=STYLE=='toy'?.75:.45;s.hemi.intensity=STYLE=='clay'?1.1:.9;s.sun.intensity=STYLE=='plush'?3.2:2.8}
  else{gl.toneMapping=T.NoToneMapping;s.hemi.intensity=1.6;s.sun.intensity=2.4}
  if(STYLE=='plush'||STYLE=='toy'){const k=new T.DirectionalLight(STYLE=='plush'?0xffc888:0xffffff,STYLE=='plush'?2.4:1.4);k.position.set(4,4,-6);s.add(k)}
  // ground with gentle rolls
  const gg=new T.PlaneGeometry(40,40,120,120),gp=gg.attributes.position;for(let i=0;i<gp.count;i++){const x=gp.getX(i),y=gp.getY(i),r=Math.hypot(x,y);gp.setZ(i,r<3?0:(r-3)*.06*(1+Math.sin(x*.6)*Math.cos(y*.5)))}gg.computeVertexNormals();
  const gr=mesh(s,gg,LAND[0],{r:[-PI/2,0,0],noline:1,noshadow:1,flat:1});gr.castShadow=false;
  // distant hills
  [[-7,-14,6,LAND[1]],[3,-16,7,LAND[2]],[11,-13,5,LAND[1]],[-15,-11,5,LAND[2]]].forEach(([x,z,r,c])=>ball(s,r,c,[x,-r*.55,z],[1.4,1,1],{noline:1,noshadow:1,lump:r*.01}));
  // olive tree
  const tr=G(s,1.9,0,-1.6);cap(tr,.09,1.1,'#7a5a3e',[0,.6,0],[0,0,.12]);cap(tr,.06,.6,'#7a5a3e',[.2,1.2,0],[0,0,-.6]);
  [[0,1.75,0,.55],[.5,1.6,.1,.45],[-.4,1.55,.15,.42],[.15,2.1,-.1,.4],[-.15,1.5,-.3,.4]].forEach(([x,y,z,r])=>ball(tr,r,'#8ea06a',[x,y,z],[1.15,.8,1]));
  // stones and little tufts
  [[-1.6,-.9,.35],[-2.3,.2,.25],[2.6,.7,.22],[-.9,-2.2,.3]].forEach(([x,z,r])=>mesh(s,lumpy(new T.DodecahedronGeometry(r,2),r*.06),'#b9a68a',{p:[x,r*.35,z],s:[1.3,.7,1]}));
  for(let i=0;i<14;i++){const a=i*2.4,r=1.2+(i%5)*.5;cone(s,.04,.18,'#8aa45c',[Math.cos(a)*r,.08,Math.sin(a)*r-.4],[0,0,(i%3-1)*.2],[1,1,1],{noline:1})}
  s.dust=[];const dm=new T.MeshBasicMaterial({color:'#fff0c8',transparent:true,opacity:.6});for(let i=0;i<18;i++){const d=new T.Mesh(new T.SphereGeometry(.012,8,6),dm);d.userData.k=i;s.add(d);s.dust.push(d)}
  s.bg=t=>s.dust.forEach(d=>{const i=d.userData.k,q=(t*.08+X.rnd(i,1))%1;d.position.set((X.rnd(i,2)-.5)*3,.3+2.6*q,(X.rnd(i,3)-.2)*1.5)});return s}

export const recipes={
  // Farthing alone by his list, worried, talking
  s3solo:{b:(o,c)=>{const s=world();s.F=farthing();s.F.g.position.set(0,0,.4);s.F.g.rotation.y=.25;s.add(s.F.g);s.L=G(s,-.5,0,.9);s.L.rotation.y=.5;list(s.L);return s},
    d:(s,t,o,c)=>{s.bg(t);const hp=o.hop!==undefined?c.T(o.hop):null,hv=hp!==null?Math.max(0,.08*Math.sin(cl((t-hp)/.35)*PI)):0;
      fpose(s.F,t,{talk:true,worry:1,look:[.35,-.15],hop:hv});X.push(t,c.a,c.e+.4,[.3,.95,3.1],[.2,.85,2.55],[-.05,.55,.5],[-.05,.58,.5]);X.hand(t,.4)}},
  // Jesus and Farthing on a rock, Jesus speaks and offers his hand
  s3two:{b:(o,c)=>{const s=world();s.J=jesus();s.J.g.position.set(-.45,0,0);s.J.g.rotation.y=.35;s.add(s.J.g);
      s.R=mesh(s,lumpy(new T.DodecahedronGeometry(.5,3),.03),'#a8957a',{p:[.5,.42,.35],s:[.95,.85,.8]});
      s.F=farthing();s.F.g.position.set(.52,.82,.42);s.F.g.rotation.y=-.55;s.F.g.scale.setScalar(.62);s.add(s.F.g);s.L=G(s,.15,.0,.9);s.L.rotation.y=.2;list(s.L);return s},
    d:(s,t,o,c)=>{s.bg(t);const ca=o.calm!==undefined?tw(t,c.T(o.calm),.7,'io'):0;
      jpose(s.J,t,{talk:o.speak=='j',reach:tw(t,c.a+.3,1.2,'io'),look:.45});
      fpose(s.F,t,{talk:o.speak=='f',worry:1-ca,calm:ca,happy:ca,look:[-.7,.35]});
      if(o.frame=='bird')X.push(t,c.a,c.e+.4,[.75,1.35,2.1],[.7,1.3,1.75],[.5,1.15,.42],[.5,1.16,.42]);
      else X.push(t,c.a,c.e+.4,[.2,1.55,4.6],[.1,1.5,4.0],[.0,1.2,0],[.0,1.22,0]);X.hand(t,.4)}}};
