// The twelve disciples: one fixed look per man, shared by the Short and the long film
import {T,PI,grp,part,el,rc,person,SK} from './eng.js';
export * from './rcast.js';
const L={
 peter:{s:1.08,skin:'c',hair:'#b9b2a4',hst:'curl',beard:'short',bc:'#c8c2b4',age:1,tunic:'#3f6796',trim:'#e0cda4',cloak:'#d8a23a',belt:'#6a4a30'},
 james:{s:1.06,skin:'c',hair:'#2a1c18',hst:'long',beard:'short',tunic:'#a8443a',trim:'#e8d0a0',cloak:'#6a2a2a',belt:'#4a3024'},
 john:{s:.98,skin:'b',hair:'#a4632e',hst:'long',beard:0,tunic:'#4f8a5c',trim:'#efe0b8',cloak:'#c8504a',belt:'#7a5236'},
 andrew:{s:1.04,skin:'b',hair:'#a4532a',hst:'side',beard:'long',bc:'#b4622e',tunic:'#2f7a78',trim:'#d8ccb0',cloak:'#8a6a3a',belt:'#4a3024'},
 philip:{s:1.0,skin:'d',hair:'#231917',hst:'curl',beard:'short',tunic:'#d8b45a',trim:'#7a4a2e',cloak:'#5a6a3a',belt:'#7a4a2e'},
 bart:{s:1.05,skin:'c',hair:'#1f1a1a',hst:'bowl',beard:'long',tunic:'#efe2c8',trim:'#a8443a',cloak:'#c87a3a',belt:'#a8443a'},
 matthew:{s:.99,skin:'b',hair:'#5a4030',hst:'side',beard:'short',tunic:'#6a4a8a',trim:'#e8b53a',cloak:'#3a3a5a',belt:'#e8b53a'},
 thomas:{s:1.02,skin:'c',hair:'#4a2e22',hst:'side',beard:'short',tunic:'#8a4a78',trim:'#e0cda4',cloak:'#4a6a7a',belt:'#4a3024'},
 jamesa:{s:.95,skin:'c',hair:'#6a4a34',hst:'bowl',beard:0,tunic:'#9aa05a',trim:'#e8dcc0',cloak:'#7a5a48',belt:'#4a3024'},
 jude:{s:1.03,skin:'d',hair:'#2a1e1a',hst:'long',beard:'long',tunic:'#c86a4a',trim:'#f0dca8',cloak:'#2f5a5a',belt:'#4a3024'},
 simon:{s:1.07,skin:'c',hair:'#171314',hst:'curl',beard:'long',tunic:'#5f7040',trim:'#d8c090',cloak:'#7a3a2a',belt:'#2e2420'},
 judas:{s:1.03,skin:'b',hair:'#6a2e1e',hst:'side',beard:'short',tunic:'#8a7a3a',trim:'#4a3a24',cloak:'#33302e',belt:'#2e2420'}};
export const NAMES=Object.keys(L);
export const disc=(n,o={})=>{const K=person({long:1,...L[n],...(o.nocloak?{cloak:0}:{}),...o});K.name=n;
 if(n=='simon')part(K.hf,'M-54 -62Q0 -92 54 -62L55 -74Q0 -106 -55 -74Z','#c8503c',.03,{t:.03});
 if(n=='matthew')part(K.hf,'M-50 -86Q-46 -122 0 -124Q46 -122 50 -86Q0 -104 -50 -86Z','#3a3a5a',.03,{t:.05});
 return K};
export const bag=(K,side=0)=>{const g=grp(K.arms[side].h,0,-.02,.1);part(g,'M-7 0Q-28 14 -22 38Q0 50 22 38Q28 14 7 0Z','#8a5f3a',0,{t:.14,b:.03});part(g,'M-13 -8L-7 2H7L13 -8Q0 -2 -13 -8Z','#a87848',.02,{t:.10});part(g,rc(-9,-1,18,5,2),'#d8c090',.09,{t:.03});return K.bag=g};
export const coin=(k=1)=>{const g=new T.Group();part(g,el(0,0,9*k),'#cfd4da',0,{t:.03,b:.006,glow:.12});part(g,el(0,0,5.5*k),'#aab0b8',.035,{t:.006,b:0,ns:1});return g};
export const older=(n,o={})=>disc(n,{hair:'#efeae0',beard:'long',bc:'#f4f0e8',age:1,...o});
