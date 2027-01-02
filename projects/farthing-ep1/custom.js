// Farthing the paper sparrow, for the "What Jesus Said" series. Built from the house paper parts.
import {T,PI,grp,part,el,rc,lp,cl,box} from 'engine/eng.js';
import {look,shake} from 'engine/core.js';
import * as X from 'engine/fx.js';
import * as C from 'engine/xcast.js';
import {stage,make,PROP} from 'engine/director.js';
import {add,P,pt} from 'engine/u1.js';
const {tw,rnd}=X;
const BR='#8e5c38',BR2='#6a4028',CR='#f1e2c4',DK='#1e1410',BK='#e2a23c',BL='#e8908a',LG='#d4883a';

// ---------------------------------------------------------------- FARTHING
// about 0.9 units tall, feet at y=0, facing us. o.plain: a plain market sparrow (no blush, no tuft, no list)
// grey paper pigeon, bigger than Farthing, facing right (flip with scale.x)
function pigeonG(){const g=new T.Group();part(g,'M-26 0Q-14 -20 6 -16Q10 -30 22 -28Q32 -26 34 -18L24 -14Q22 8 0 10Q-14 10 -40 14Z','#8d9096',0,{t:.04});part(g,'M4 -17Q10 -28 20 -27Q26 -24 24 -16Q14 -12 4 -17Z','#6f8a86',.04,{t:.01});part(g,'M-22 -2Q-4 -14 10 -4Q-2 8 -22 -2Z','#6c6f76',.04,{t:.02});part(g,'M-40 14L-52 18L-38 6Z','#4e5158',.01,{t:.02});part(g,el(25,-21,2.2,2.2),'#e07a2a',.045,{t:.004,b:0});part(g,el(25,-21,1,1),'#1e1410',.05,{t:.003,b:0});part(g,'M33 -19L40 -17L33 -15Z','#c9a36a',.045,{t:.01});return g}
export function farthing(o={}){
  const g=new T.Group(),F={g,plain:!!o.plain};
  F.legs=[-1,1].map(d=>{const l=grp(g,d*.11,.02,.02);part(l,'M-2 -30H2V0H-2Z',LG,0,{t:.02});part(l,'M-9 0L0 -5L9 0L0 2Z',LG,.01,{t:.02});return l});
  const b=F.b=grp(g,0,.48,0);
  part(b,'M-6 18L-58 44L-46 30L-64 30L-30 10Z',BR2,-.24,{t:.03});                       // notched tail, peeking out behind
  part(b,el(0,0,42,40),o.c||BR,-.16,{t:.16,b:.04});                                         // head and body, one round shape
  part(b,el(0,16,27,22),CR,.045,{t:.02,b:.005});                                                 // cream belly
  F.w=[-1,1].map(d=>{const w=grp(b,d*.37,-.02,.0);part(w,`M0 -14Q${d*16} -4 ${d*12} 26Q${d*2} 30 ${d*-4} 14Z`,BR2,0,{t:.04});return w}); // wings
  const h=F.h=grp(b,0,.07,.075);
  F.e=[-1,1].map(d=>{const e=grp(h,d*.15,.02,0);part(e,el(0,0,o.plain?6:9,o.plain?7:11),DK,0,{t:.02});if(!o.plain)part(e,el(3,-4,3.4,3.4),'#fffaf0',.024,{t:.006,b:0});return e});
  F.br=[-1,1].map(d=>{const q=grp(h,d*.15,.17,.02);part(q,'M-9 -2H9V2H-9Z',BR2,0,{t:.012});q.visible=!o.plain;return q}); // brows, for worry
  if(!o.plain)[-1,1].forEach(d=>part(h,el(d*.25*100,12,7,4.5),BL,.01,{t:.006,b:0,op:.85})); // cheek blush
  F.bk=grp(h,0,-.04,.03);part(F.bk,'M-8 0L8 0L0 -11Z',BK,0,{t:.03});                   // upper beak, points down
  F.lb=grp(h,0,-.05,.025);part(F.lb,'M-6 0L6 0L0 7Z','#c8862c',0,{t:.025});             // lower beak opens to talk
  F.f=grp(b,.02,.38,-.08);                                                              // the crumpled head feather
  if(!o.plain){part(F.f,'M-4 0Q-10 -14 -3 -20L2 -14L5 -26L8 -12L14 -18Q12 -4 4 0Z',BR2,0,{t:.03});}
  return F}
// p: {talk, worry 0..1, calm 0..1 (feather lies flat), hop, look [x,y], flap, happy}
export function fpose(F,t,p={}){
  const hop=p.hop||0,w=p.worry??0,k=p.calm??0;
  F.b.position.y=.48+.012*Math.sin(t*3.1)+hop;F.b.scale.set(1+.02*Math.sin(t*3.1),1-.02*Math.sin(t*3.1),1);
  F.b.rotation.z=.05*Math.sin(t*.9)*(1-k*.5)+(p.tilt||0);
  const lk=p.look||[0,0];F.h.position.x=.04*lk[0];F.h.position.y=.07+.03*lk[1];
  const bl=((t*1.0+(F.seed||0))%3.1)<.12?.12:1;F.e.forEach(e=>{e.scale.y=bl*(p.wide?1.25:1);e.position.x=Math.sign(e.position.x)*.15+.03*lk[0]});
  F.br.forEach((q,i)=>{const d=i?1:-1;q.rotation.z=-d*(.4*w-.2*(p.happy||0));q.position.y=.17+.02*w});
  F.lb.position.y=-.05-(p.talk&&Math.sin(t*13)>-.2?.05:0)-(p.open||0);
  const fl=p.flap||0;F.w.forEach((q,i)=>{const d=i?1:-1;q.rotation.z=d*(.2*fl*(.5+.5*Math.sin(t*30))+.08*Math.sin(t*2.2))});
  // feather: stands up and jitters while worried, folds flat along the head when calm
  F.f.rotation.z=lp(.35+.12*Math.sin(t*7.3)*w,-1.35,k);F.f.position.x=lp(.02,.12,k);F.f.position.y=lp(.38,.36,k);
  F.legs.forEach((l,i)=>l.position.y=.02+Math.max(0,hop)*.3*(i?1:.8))}

// ---------------------------------------------------------------- THE WORRY LIST
// a long paper strip on the floor running right from Farthing's feet, with a roll at the end. len grows.
function list(s,x0,y0,z0,n=24){
  const g=grp(s,x0,y0,z0),fl=grp(g);g.rotation.y=-.7;fl.rotation.x=-PI/2;
  const strip=grp(fl);part(strip,'M0 -28H100V28H0Z','#f3e7cc',0,{t:.012,b:.002});
  const marks=[];for(let i=0;i<n;i++){const m=grp(fl,.18+i*.24,0,.014);part(m,'M0 -20H5V-8H0Z','#7a2a22',0,{t:.004,b:0});part(m,`M9 -18H${30+rnd(i,3)*8}V-14H9Z`,'#3a2a20',0,{t:.004,b:0});part(m,`M9 -6H${20+rnd(i,5)*14}V-2H9Z`,'#3a2a20',0,{t:.004,b:0});part(m,`M0 8H${18+rnd(i,7)*16}V12H0Z`,'#3a2a20',0,{t:.004,b:0});marks.push(m)}
  const roll=grp(g,0,.14,.28);part(roll,el(0,0,14,14),'#eadcbe',0,{t:.56,b:.02});part(roll,el(0,0,6,6),'#c8b48e',.565,{t:.004,b:0});
  g.up=L=>{strip.scale.x=Math.max(.01,L);marks.forEach((m,i)=>m.visible=.18+i*.24+.2<L);roll.position.x=L;roll.rotation.z=-L*6};
  return g}

// ---------------------------------------------------------------- RECIPES
const still=(p,q,t,c,d=.25)=>{const u=cl((t-c.a)/(c.e-c.a));look([p[0]+d*(u-.5),p[1],p[2]-.35*u],q);X.hand(t,.5)};
export const recipes={
  // Farthing and his list. o.len0 -> o.len1 from o.grow (a storyboard time); o.feel: worried | calm; o.hop at a word
  fworry:{b:(o,c)=>{const s=stage(o,'dawn','village');s.F=farthing();s.F.seed=1;s.F.g.position.set(-.9,0,.6);s.add(s.F.g);s.L=list(s,-.62,.006,.55);s.gl=X.glow(s,-.9,.6,.2,1.4,'#ffd8a0',.25);return s},
    d:(s,t,o,c)=>{s.bg(t);const g=o.grow!==undefined?c.T(o.grow):c.a,u=tw(t,g,o.gdur||.9,'out');s.L.up(lp(o.len0??.9,o.len1??1.2,u));
      const hp=o.hop!==undefined?c.T(o.hop):null,hv=hp!==null?Math.max(0,.09*Math.sin(cl((t-hp)/.35)*PI)):0;
      const wr=o.feel=='calm'?0:1;fpose(s.F,t,{talk:o.talk&&t<(o.until!==undefined?c.T(o.until):1e9),worry:wr,calm:o.feel=='calm'?1:0,hop:hv,look:o.look||[.6,-.5],flap:o.flap?1:0,happy:o.feel=='calm'?1:0});
      s.gl.up(X.flick(t));const z=o.zoom||1;
      if(o.cam=='wide')X.push(t,c.a,c.e+.4,[-.1,1.7,1.0+5.0/z],[-.25,1.5,1.0+4.2/z],[-.4,.4,1.0],[-.35,.4,1.0]);
      else X.push(t,c.a,c.e+.4,[-.55,1.05,.6+3.6/z],[-.7,.95,.6+3.1/z],[-.85,.5,.6],[-.85,.52,.6]);X.hand(t,.5)}},
  // big pigeons taking the crumbs, little Farthing in front
  fpigeons:{b:(o,c)=>{const s=stage(o,'day','village');s.F=farthing();s.F.g.position.set(.35,0,1.3);s.add(s.F.g);
      s.P=[[-.9,0,-.3,1],[ .05,0,-.6,-1],[-.45,0,.3,1]].map(([x,y,z,d])=>{const p=grp(s,x,y+.02,z);const k=pigeonG();k.scale.set(2.5*d,2.5,2.5);k.position.y=.38;p.add(k);return p});
      s.cr=Array.from({length:14},(_,i)=>{const m=grp(s,-1.2+rnd(i,1)*2.0,.02,-.4+rnd(i,2)*1.0);part(m,el(0,0,3,2),'#d9b070',0,{t:.03});return m});return s},
    d:(s,t,o,c)=>{s.bg(t);s.P.forEach((p,i)=>{const q=(t*1.4+i*.37)%1;p.rotation.z=q<.3?-.35*Math.sin(q/.3*PI):0;p.position.x+=.0;p.children[0].position.y=.38+.04*Math.abs(Math.sin(t*5+i))});
      s.cr.forEach((m,i)=>m.visible=t<c.a+.6+rnd(i,4)*(c.e-c.a));fpose(s.F,t,{worry:1,look:[-.8,-.2],talk:o.talk});
      X.push(t,c.a,c.e+.4,[.3,1.3,5.0],[.2,1.15,4.4],[-.1,.55,.3],[-.05,.55,.3]);X.hand(t,.6)}},
  // Jesus and Farthing. o.speak: j or f (whose mouth moves), o.until; o.calm: word where the feather lies flat; o.frame: two | jesus | bird
  fjesus:{b:(o,c)=>{const s=stage(o,'gold','open');s.J=add(s,make('jesus'),-.35,0,0);s.R=box(s,.62,1.3,.6,'#8a7a62',.5,.65,.35);s.F=farthing();s.F.g.position.set(.5,1.3,.42);s.add(s.F.g);
      s.k=pt(s,-1.4,3.6,3,0xffe0b0,4,9);s.du=X.dots(s,22,{c:'#ffe4b8'});return s},
    d:(s,t,o,c)=>{s.bg(t);const lim=o.until!==undefined?c.T(o.until):1e9,ca=o.calm!==undefined?tw(t,c.T(o.calm),.6,'io'):(o.calm0||0);
      const jt=o.speak=='j'&&t<lim&&Math.sin(t*9.5)>-.15,ft=o.speak=='f'&&t<lim;
      P(s.J,{look:o.frame=='jesus'&&o.eyes=='camera'?[0,0]:[.7,-.35],mouth:jt?'o':'smile',eye:.82,brow:.12,by:0,lean:.04},t);
      X.gesture(s.J,o.act||'offer',tw(t,c.a+.15,.6,'act'),{t,beat:o.speak=='j'?.6:0,flip:1});X.alive(s.J,t,3,{blink:1,amount:.6});
      const hp=o.hop!==undefined?c.T(o.hop):null,hv=hp!==null?Math.max(0,.1*Math.sin(cl((t-hp)/.35)*PI)):0;
      fpose(s.F,t,{talk:ft,worry:1-ca,calm:ca,happy:ca,look:[-.9,.35],hop:hv,wide:o.wide&&t>(o.wideAt!==undefined?c.T(o.wideAt):0),flap:o.flap?1:0});
      s.du.up(i=>{const q=(t*.18+rnd(i,1))%1;return[(rnd(i,2)-.5)*3,.6+3*q,.6+.8*rnd(i,3),.04,.5*Math.sin(q*PI)]});
      const f=o.frame||'two';
      if(f=='jesus')X.push(t,c.a,c.e+.4,[-.15,2.75,4.5],[-.25,2.7,3.9],[-.3,2.6,0],[-.3,2.62,0]);
      else if(f=='bird')X.push(t,c.a,c.e+.4,[.65,1.95,.42+4.1],[.6,1.9,.42+3.6],[.5,1.78,.42],[.5,1.8,.42]);
      else X.push(t,c.a,c.e+.4,[.15,2.3,4.9],[.05,2.25,4.3],[.07,2.1,0],[.07,2.12,0]);X.hand(t,.5)}},
  // market table: five plain sparrows and a coin; the fifth is lit at o.glow
  fmarket:{b:(o,c)=>{const s=stage(o,'gold','village');box(s,3.2,.9,1.2,'#7a5236',0,.45,.2);s.B=(o.n==2?[-.3,.3]:[-1.1,-.55,0,.55,1.1]).map((x,i)=>{const F=farthing({plain:1,c:['#8e6a4a','#7e5a3c','#9a7050','#86603e','#8e5c38'][i]});F.seed=i*.7;F.g.scale.setScalar(.5);F.g.position.set(x,.9,.55);s.add(F.g);return F});
      s.co=PROP.coin?PROP.coin(s):null;if(s.co){s.co.position.set(-.2,1.02,1.05);s.co.scale.setScalar(.28);s.co.rotation.x=-1.2}s.gl=X.glow(s,1.1,1.25,.6,.5,'#ffe6a0',.0);return s},
    d:(s,t,o,c)=>{s.bg(t);const gu=o.glow!==undefined?tw(t,c.T(o.glow),.5):0;s.B.forEach((F,i)=>fpose(F,t+i*.4,{look:[i==4?-.4:.4*Math.sin(t+i),0],hop:i==4&&gu>0&&gu<1?.06*Math.sin(gu*PI):0}));s.gl.up(gu*1.6,1+.1*Math.sin(t*3));
      X.push(t,c.a,c.e+.4,[.2,2.0,5.2],[.3,1.9,4.6],[0,1.2,.4],[.15,1.2,.5]);X.hand(t,.5)}}
};
