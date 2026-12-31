import {T,PI,V,grp,part,el,rc,seed,rr,R,cl,lp,kf,pose,box,ground,ridge,mass,M,person} from './eng.js';
import {Q,scene,DAY,GOLD,DAWN,NIGHT,add as add_,look,shake,lab,shot,cam} from './core.js';
import * as J from './jcast.js';import * as X from './fx.js';import * as Y from './y1.js';import {jesus} from './xcast.js';
const {tw,rnd}=X;
export const add=(s,K,x,y,z)=>{add_(s,K,x,y,z);if(K.eyes)K.blink=2**70;return K};
export const P=(k,p,t)=>k.hands?J.poseA(k,p,t):pose(k,p,t);
export const pt=(s,x,y,z,c,i,d=9,k=1.3)=>{const l=new T.PointLight(c,i,d,k);l.position.set(x,y,z);s.add(l);return l};
