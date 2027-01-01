// artifacts.js: simple paper versions of the real objects, so a film about a thing can show that thing.
// Each one is about 1 unit tall and centred, like the other props. Use them as "prop" in reveal, slam and talk, or big in the "artifact" recipe.
import {T,PI,grp,part,el,rc,seed,box,rr,R} from './eng.js';
const INK='#4a3426';
// one scratched or painted line between two points (hundredths of a unit)
const ln=(g,x1,y1,x2,y2,w=1.6,c=INK,z=.06)=>{const a=Math.atan2(y2-y1,x2-x1),nx=-Math.sin(a)*w/2,ny=Math.cos(a)*w/2,f=v=>v.toFixed(2);return part(g,`M${f(x1+nx)} ${f(y1+ny)}L${f(x2+nx)} ${f(y2+ny)}L${f(x2-nx)} ${f(y2-ny)}L${f(x1-nx)} ${f(y1-ny)}Z`,c,z,{t:.006,b:0,ns:1,edge:0,g:0})};
const poly=(g,P,w,c,z)=>{for(let i=1;i<P.length;i++)ln(g,P[i-1][0],P[i-1][1],P[i][0],P[i][1],w,c,z)};
// stroke letters on a 10 x 14 grid, enough for short Greek and old Hebrew style lines
const GL={A:[[[0,14],[5,0],[10,14]],[[2,9],[8,9]]],L:[[[0,14],[5,0],[10,14]]],E:[[[9,0],[0,0],[0,14],[9,14]],[[0,7],[7,7]]],X:[[[0,0],[10,0]],[[2,7],[8,7]],[[0,14],[10,14]]],M:[[[0,14],[1,0],[5,8],[9,0],[10,14]]],N:[[[0,14],[0,0],[10,14],[10,0]]],O:[[[5,0],[10,5],[10,9],[5,14],[0,9],[0,5],[5,0]]],S:[[[9,1],[3,0],[0,5],[0,9],[3,14],[9,13]]],B:[[[0,14],[0,0],[7,2],[7,5],[0,7],[9,9],[8,13],[0,14]]],T:[[[0,0],[10,0]],[[5,0],[5,14]]],Q:[[[5,0],[10,5],[10,9],[5,14],[0,9],[0,5],[5,0]],[[2,7],[8,7]]],D:[[[0,14],[5,0],[10,14],[0,14]]],K:[[[0,0],[0,14]],[[9,0],[0,7],[9,14]]],I:[[[5,0],[5,14]]],V:[[[0,0],[5,14],[10,0]]],Y:[[[0,0],[5,6],[10,0]],[[5,6],[5,14]]],c:[[[10,2],[7,0],[3,0],[0,4],[0,10],[3,14],[7,14],[10,12]]],h:[[[0,0],[0,14]],[[10,0],[10,14]],[[0,7],[10,7]]],r:[[[0,14],[0,0],[7,0],[10,3],[7,7],[0,7]],[[5,7],[10,14]]],s:[[[10,2],[7,0],[3,0],[0,3],[3,6],[7,8],[10,11],[7,14],[3,14],[0,12]]],d:[[[0,0],[0,14],[6,14],[10,10],[10,4],[6,0],[0,0]]],u:[[[0,0],[0,11],[3,14],[7,14],[10,11],[10,0]]]};
const word=(g,tx,x,y,k=.6,w=1.5,c=INK,z=.06)=>{[...tx].forEach((ch,i)=>{(GL[ch]||[]).forEach(p=>poly(g,p.map(([a,b])=>[x+(a+i*13)*k,y+b*k]),w,c,z))})};
// rows of little marks that read as writing from a distance
const marks=(g,x0,x1,y0,y1,step,c,z,w=1.5,h=5)=>{for(let y=y0;y<=y1;y+=step)for(let x=x0+rr(0,3);x<x1-3;x+=rr(4.5,7.5)){const k=rr(0,1);if(k<.35)ln(g,x,y,x+rr(-1,1),y+h,w,c,z);else if(k<.7)ln(g,x,y+h*.2,x+4,y+h*rr(.1,.9),w,c,z);else{ln(g,x,y,x+3,y+h,w,c,z);ln(g,x+3,y,x+.5,y+h*.6,w,c,z)}}};
const slab=(g,W,H,c,o={})=>{let d=`M${-W} ${-H}`;const E=(x0,y0,x1,y1,n)=>{for(let i=1;i<=n;i++){const u=i/n;d+=`L${(x0+(x1-x0)*u+rr(-1,1)*(o.j??2.5)).toFixed(1)} ${(y0+(y1-y0)*u+rr(-1,1)*(o.j??2.5)).toFixed(1)}`}};E(-W,-H,W,-H,7);E(W,-H,W,H,8);E(W,H,-W,H,7);E(-W,H,-W,-H,8);return part(g,d+'Z',c,-.04,{t:o.t??.09,b:.012,g:.25,seg:2})};
const rosette=(g,x,y,r,c,z)=>{part(g,el(x,y,r,r)+el(x,y,r-1.8,r-1.8),c,z,{t:.01,b:0,ns:1});for(let i=0;i<6;i++){const a=i*PI/3,q=r-3;ln(g,x,y,x+Math.cos(a)*q,y+Math.sin(a)*q,3,c,z)}part(g,el(x,y,2.6,2.6),c,z,{t:.014,b:0,ns:1})};
export const ART={
 // the Alexamenos graffito: a scratched cross, a man with a donkey's head, a worshipper with a raised hand
 graffito:g=>{const L=(a,b,c,d,w=1.6,k=INK,z=.088)=>ln(g,a,b,c,d,w,k,z),PL=(P,w)=>poly(g,P,w,INK,.088),WD=(x,a,b,k)=>word(g,x,a,b,k,1.5,INK,.088);seed(12);slab(g,50,58,'#d8c6a4',{t:.1,j:3.5});
  for(let i=0;i<9;i++)L(rr(-44,44),rr(-52,52),rr(-44,44),rr(-52,52),.5,'#bda888',.082);
  L(14,-44,14,12,2);L(-8,-27,36,-27,2);                                   // the cross
  PL([[2,8],[26,8]],1.8);                                                  // foot rest
  PL([[7,-24],[7,-8],[9,8]],1.9);PL([[21,-24],[21,-8],[19,8]],1.9);L(7,-9,21,-9,1.6);L(7,-24,21,-24,1.7); // body
  L(7,-23,-6,-28,1.9);L(21,-23,34,-28,1.9);                              // arms along the bar
  PL([[11,-25],[10,-33],[1,-31],[-1,-35],[8,-42],[16,-41],[18,-33],[17,-25]],1.9);L(11,-42,8,-52,1.9);L(15,-42,17,-53,1.9);part(g,el(8,-38,1.3,1.3),INK,.088,{t:.006,b:0,ns:1}); // donkey head, ears
  part(g,el(-30,-20,5.5,6)+el(-30,-20,3.7,4.2),INK,.088,{t:.006,b:0,ns:1});      // the worshipper
  PL([[-35,-13],[-37,4],[-23,4],[-25,-13],[-35,-13]],1.9);L(-34,4,-35,18,1.9);L(-26,4,-25,18,1.9);L(-25,-12,-15,-24,1.9);L(-35,-12,-42,-4,1.9);
  WD('ALE',-42,22,.55);WD('XAMENOS',-16,20,.55);WD('SEBETE',-34,33,.6);WD('QEON',-10,45,.62)},
 // a stone bone box with a lid and two carved rosettes
 ossuary:g=>{const c='#d9cbb0',k='#8f7f66';box(g,1.08,.56,.5,c,0,-.12,0);box(g,1.16,.09,.58,'#c9b999',0,.2,0);part(g,'M-58 -22L-50 -34H50L58 -22Z','#d2c3a4',-.29,{t:.58,b:.01});
  part(g,rc(-50,-12,100,46,2)+rc(-47,-9,94,40,2),k,.255,{t:.008,b:0,ns:1});rosette(g,-26,11,14,k,.258);rosette(g,26,11,14,k,.258);for(const y of[-4,4,12,20,27])ln(g,-3,y,3,y-4,1.6,k,.262)},
 // a tall clay scroll jar with its bowl-shaped lid
 jar:g=>{const c='#c08a5a';part(g,'M-20 52Q-30 46 -31 20V-26Q-31 -38 -20 -42H20Q31 -38 31 -26V20Q30 46 20 52Z',c,-.1,{t:.24,b:.03,g:.3});part(g,'M-24 -42Q-26 -52 -10 -56H10Q26 -52 24 -42Z','#a8744a',-.11,{t:.27,b:.02});part(g,rc(-5,-62,10,8,3),'#a8744a',0,{t:.08});for(const y of[-24,-10,4,18,32])part(g,rc(-30,y,60,1.6),'#a06c42',.18,{t:.004,b:0,ns:1})},
 // a black stone monument, broken at the top, full of writing
 stele:g=>{seed(31);part(g,'M-38 60V-34L-26 -52L-10 -48L2 -60L18 -50L34 -54L39 -30V60Z','#4a4a52',-.08,{t:.18,b:.015,g:.3,seg:2});marks(g,-32,33,-26,46,10,'#d8d4c8',.13,1.5,5.5)},
 // a pale stone plaque with four carved lines
 plaque:g=>{seed(33);slab(g,50,46,'#ddd0b6',{t:.12,j:1.6});part(g,rc(-45,-41,90,82,1)+rc(-43,-39,86,78,1),'#a8987c',.108,{t:.004,b:0,ns:1});marks(g,-37,38,-30,24,17,'#6a5844',.11,2.1,9)},
 // a broken piece of pot with a few scratched letters
 sherd:g=>{seed(35);part(g,'M-46 -14L-30 -34L-4 -30L18 -38L44 -20L38 6L46 20L14 34L-8 26L-34 32Z','#b87850',-.05,{t:.1,b:.015,g:.3,seg:2});part(g,'M-46 -14L-30 -34L-4 -30L18 -38L44 -20L43 -15L18 -32L-4 -24L-30 -28L-45 -9Z','#a0623e',.06,{t:.006,b:0,ns:1});word(g,'KLVT',-34,-8,.85,2.2,'#4a2a1a',.07);word(g,'VLT',12,2,.72,2.1,'#4a2a1a',.07)},
 // a little lump of clay stamped with a seal
 seal:g=>{seed(36);part(g,'M-42 4Q-46 -28 -14 -38Q22 -46 40 -18Q50 14 24 34Q-10 48 -34 30Q-41 22 -42 4Z','#8a5a40',-.06,{t:.16,b:.03,g:.35});part(g,el(0,-2,30,26)+el(0,-2,27.5,23.5),'#5a3424',.125,{t:.006,b:0,ns:1});ln(g,-25,-7,25,-7,1.5,'#5a3424',.125);ln(g,-26,4,26,4,1.5,'#5a3424',.125);word(g,'YSOV',-17,-5,.58,1.7,'#5a3424',.125);word(g,'NBV',-13,7,.62,1.7,'#5a3424',.125);poly(g,[[-10,-12],[0,-20],[10,-12]],1.7,'#5a3424',.125)},
 // a thin old ring with an oval face
 ring:g=>{part(g,el(0,14,34,34)+el(0,14,26,26),'#a87a3a',-.05,{t:.12,b:.02,g:.3});part(g,el(0,-24,23,15),'#c0924a',.02,{t:.1,b:.02});part(g,'M-5 -18L-4 -28Q0 -33 4 -28L5 -18Z','#5a3a1a',.135,{t:.006,b:0,ns:1});marks(g,-19,-7,-27,-27,9,'#5a3a1a',.135,1.4,5);marks(g,8,20,-27,-27,9,'#5a3a1a',.135,1.4,5)},
 // a big old book page with two columns of writing and a note at the bottom
 leaf:g=>{seed(38);slab(g,44,56,'#ead9b4',{t:.04,j:1.2});marks(g,-37,-4,-46,30,7.5,'#6a4a30',.012,1.1,4);marks(g,5,38,-46,30,7.5,'#6a4a30',.012,1.1,4);ln(g,-37,40,10,40,.8,'#a83a2a',.012);marks(g,-37,20,44,44,6,'#a83a2a',.012,.9,3)},
 // an old silver coin: a head in profile with letters around the edge
 coin:g=>{seed(40);part(g,'M-44 2Q-45 -30 -18 -43Q14 -50 34 -32Q49 -12 44 14Q34 42 2 45Q-34 42 -44 2Z','#c4c2bc',-.05,{t:.11,b:.02,g:.25});part(g,'M-10 30Q-14 20 -8 14Q-16 12 -15 4L-20 1L-14 -8Q-14 -24 2 -27Q20 -27 21 -8Q21 4 14 12Q14 22 20 30Z','#9a978f',.085,{t:.03,b:.006});ln(g,-13,-13,20,-16,3,'#6e6b64',.13);part(g,el(-8,-6,1.8,1.5),'#5a5750',.13,{t:.004,b:0,ns:1});for(let i=0;i<22;i++){const a=i/22*PI*2-1.9,x=Math.cos(a)*36,y=Math.sin(a)*36;if(y>30)continue;ln(g,x-Math.cos(a)*2.6,y-Math.sin(a)*2.6,x+Math.cos(a)*2.6,y+Math.sin(a)*2.6,1.7,'#6e6b64',.085);if(i%3)ln(g,x,y,x+Math.cos(a+1.6)*3,y+Math.sin(a+1.6)*3,1.5,'#6e6b64',.085)}},
 // a small clay tablet covered in wedge writing
 tablet:g=>{seed(41);part(g,'M-36 -44Q0 -50 36 -44Q42 0 36 44Q0 50 -36 44Q-42 0 -36 -44Z','#b08a62',-.07,{t:.15,b:.03,g:.3});for(let y=-35;y<=34;y+=10){ln(g,-34,y+8,34,y+8,.6,'#8a6644',.118);for(let x=-31;x<30;x+=rr(5.5,8)){part(g,`M${x.toFixed(1)} ${y}L${(x+4).toFixed(1)} ${y}L${(x+2).toFixed(1)} ${y+2.6}Z`,'#5e4228',.118,{t:.004,b:0,ns:1});R()<.6?ln(g,x+2,y,x+2,y+6.5,1,'#5e4228',.118):ln(g,x+2,y+1,x+6,y+4,1,'#5e4228',.118)}}},
 // a rolled-up strip of thin silver with a few letters showing
 foil:g=>{seed(42);slab(g,52,20,'#c8c8c4',{t:.03,j:1.6});marks(g,-46,46,-14,10,8,'#6a6a66',.02,1,4);part(g,rc(44,-22,13,44,5),'#a8a8a4',-.02,{t:.12,b:.02});part(g,rc(-57,-22,13,44,5),'#a8a8a4',-.02,{t:.12,b:.02})},
 // a carved ivory panel: a lotus flower between two buds, with flecks of gold
 ivory:g=>{seed(43);const k='#a8895c',z=.115;slab(g,40,50,'#f2e8d0',{t:.13,j:1.3});part(g,rc(-35,-45,70,90,1)+rc(-32,-42,64,84,1),k,z,{t:.006,b:0,ns:1});
  part(g,'M-4 34Q-2 10 -3 2H3Q2 10 4 34Z',k,z,{t:.012,b:0,ns:1});part(g,'M0 -36Q9 -18 0 4Q-9 -18 0 -36Z','#d8b050',z+.012,{t:.02,b:.004});
  for(const q of[-1,1]){part(g,`M0 4Q${q*6} -14 ${q*16} -28Q${q*18} -8 0 4Z`,k,z,{t:.018,b:.004});part(g,`M0 5Q${q*14} -6 ${q*28} -14Q${q*22} 6 0 5Z`,'#c9a874',z,{t:.014,b:.004});poly(g,[[0,26],[q*12,20],[q*20,10]],2.2,k,z);part(g,el(q*21,6,4.5,7),'#d8b050',z,{t:.018,b:.004});part(g,`M0 34Q${q*14} 34 ${q*24} 26Q${q*16} 40 0 38Z`,k,z,{t:.012,b:0,ns:1})}},
 // the Last Supper wall: a long table, thirteen people, three windows, and the doorway cut through the bottom
 supper:g=>{seed(44);const z=.07,P=(d,c,e=0,t=.012)=>part(g,d,c,z+e,{t,b:0,ns:1});slab(g,78,42,'#b09a78',{t:.1,j:1});P(rc(-74,-38,148,76,1),'#8a7a62');P('M-74 -38L-34 -26V8H-74ZM74 -38L34 -26V8H74Z','#6e604c',.006);
  for(const[x,w,h]of[[-16,10,15],[0,13,18],[16,10,15]])P(rc(x-w/2,-8-h,w,h,1),'#a8c4d4',.008);
  const col=['#7a4a3a','#4a6a7a','#8a7a3a','#5a7a4a','#a8603a','#3a4a6a'];for(let i=0;i<12;i++){const j=i<6?i-6:i-5,x=j*10.4+(j<0?-3:3)+((i%3)-1)*1.2,y=-3+((i*7)%3)*1.3;P(`M${x-6} 10Q${x-6} ${y} ${x} ${y}Q${x+6} ${y} ${x+6} 10Z`,col[i%6],.012);P(el(x,y-4,3.6,4.3),i%2?'#c89a72':'#b88862',.02)}
  P('M-10 10Q-9 -5 0 -5Q9 -5 10 10Z','#b03a2e',.016);P('M1 -5Q9 -5 10 10H3Z','#3a5a8a',.022);P('M-5 -6Q-6 -15 0 -15Q6 -15 5 -6Z','#5a3a22',.018);P(el(0,-9.5,3.7,4.5),'#c89a72',.026);
  P(rc(-72,10,144,8,1),'#efe6d2',.03,.02);P(rc(-70,18,5,16,0)+rc(65,18,5,16,0)+rc(-34,18,4,16,0)+rc(30,18,4,16,0),'#5a4630',.02);for(let x=-64;x<66;x+=9)P(el(x,13,2.4,1.1),'#b8905a',.052);
  for(let i=0;i<13;i++){const x=(i-6)*10.6;if(Math.abs(x)>12)P(el(x-2,35,2.6,1.3)+el(x+2,35,2.6,1.3),'#b88862',.02)}
  P('M-11 42V25Q-11 19 0 19Q11 19 11 25V42Z','#2a2018',.055,.02)},
 // a big bedsheet banner hung from a pole, with the four words the people on Musa Dagh sewed on it
 banner:g=>{seed(45);part(g,rc(-82,-46,164,5,2),'#6a4a30',-.03,{t:.05,b:.01});part(g,'M-76 -43H76L74 -10L77 20L74 42Q50 36 30 42Q4 47 -22 41Q-50 36 -74 42L-77 12L-74 -14Z','#f0e8d6',-.02,{t:.03,b:.006,g:.2,seg:2});for(const x of[-66,-33,0,33,66])part(g,rc(x-2,-48,4,9,1),'#8a6a48',.02,{t:.03,b:0});
  word(g,'chrIsTIANs',-61,-32,.94,3.4,'#22201e',.02);word(g,'IN dIsTrEss',-57,-8,.82,3.2,'#22201e',.02);word(g,'rEscuE',-36,17,.96,3.8,'#a02a22',.02)},
 // the Magdala stone: a carved stone block with a seven-branched menorah between two jars, and arches above
 menorah:g=>{seed(46);const k='#6e5e48',z=.118;slab(g,48,42,'#c8b896',{t:.2,j:1.4});part(g,rc(-43,-37,86,74,1)+rc(-40,-34,80,68,1),k,z,{t:.006,b:0,ns:1});
  for(const x of[-27,-9,9,27])part(g,`M${x-8} -20V-26Q${x} -35 ${x+8} -26V-20Z`,k,z,{t:.01,b:0,ns:1});
  ln(g,0,-18,0,22,2.4,k,z);for(const r of[6,12,18]){const P=[];for(let i=0;i<=10;i++){const a=PI*i/10;P.push([-Math.cos(a)*r,-18+2+Math.sin(a)*r*.9])}poly(g,P,2.2,k,z);for(const q of[-1,1])part(g,el(q*r,-19,1.8,2.6),'#8a5a2a',z,{t:.008,b:0,ns:1})}
  part(g,el(0,-19,1.8,2.6),'#8a5a2a',z,{t:.008,b:0,ns:1});part(g,'M-10 30L-3 22H3L10 30Z',k,z,{t:.012,b:0,ns:1});
  for(const q of[-1,1])part(g,`M${q*24} 30Q${q*18} 22 ${q*20} 12Q${q*24} 8 ${q*28} 12Q${q*30} 22 ${q*24} 30Z`,k,z,{t:.012,b:0,ns:1})},
 // the Galilee boat: an old wooden fishing boat's hull, planks and ribs showing
 boat:g=>{seed(47);const w='#7a5232',d='#4e321e';part(g,'M-62 -6Q-58 24 -30 30H30Q58 24 64 -10L52 -4Q40 14 0 16Q-40 14 -52 -2Z',w,-.06,{t:.3,b:.03,g:.3});
  for(const y of[2,9,16])part(g,`M-55 ${y-6}Q-40 ${y+10} 0 ${y+11}Q40 ${y+10} 56 ${y-8}`.replace(/Q/g,'Q')+`L56 ${y-6.6}Q40 ${y+11.4} 0 ${y+12.4}Q-40 ${y+11.4} -55 ${y-4.6}Z`,d,.26,{t:.004,b:0,ns:1});
  for(const x of[-40,-24,-8,8,24,40])ln(g,x,-2+Math.abs(x)*.05,x*.96,22-Math.abs(x)*.12,2.6,d,.27);
  part(g,'M-62 -6L-66 -14L-58 -8ZM64 -10L70 -20L58 -8Z',w,-.06,{t:.3,b:.02})},
 // the devil page of the Codex Gigas: a huge old page, two towers at the sides, and a green, horned, crouching figure drawn flat like a painting
 devil:g=>{seed(48);const k='#6a4a30';slab(g,44,58,'#e8d4ac',{t:.04,j:1.2});for(const q of[-1,1]){part(g,`M${q*40} 52V-20L${q*33} -30L${q*26} -20V52Z`,'#a8823a',.012,{t:.004,b:0,ns:1});part(g,`M${q*37} -14h${q*-7}v8h${q*7}Z`,'#5a3a20',.016,{t:.004,b:0,ns:1})}
  const G='#4a7a3a',D='#2e4a24',R='#b0302a';part(g,'M-14 44Q-20 20 -12 6Q-4 0 0 0Q4 0 12 6Q20 20 14 44L8 44L4 24L-4 24L-8 44Z',G,.02,{t:.02,b:.004});
  part(g,'M-15 6Q-30 0 -34 18L-30 20Q-26 10 -14 14ZM15 6Q30 0 34 18L30 20Q26 10 14 14Z',G,.018,{t:.016,b:.004});for(const q of[-1,1])for(const i of[0,1,2])ln(g,q*(30+i*2),19,q*(33+i*2.5),25,1.3,'#e8e0c8',.024);
  part(g,'M-16 -10Q-18 -34 0 -36Q18 -34 16 -10Q12 2 0 4Q-12 2 -16 -10Z',G,.03,{t:.02,b:.004});for(const q of[-1,1]){part(g,`M${q*10} -32Q${q*20} -48 ${q*12} -54Q${q*16} -44 ${q*5} -34Z`,'#d8c8a0',.034,{t:.012,b:0});part(g,`M${q*3} -20L${q*11} -23L${q*9} -17Z`,R,.036,{t:.008,b:0,ns:1})}
  part(g,'M-7 -6Q0 -1 7 -6Q4 -3 0 -2Q-4 -3 -7 -6Z',R,.036,{t:.008,b:0,ns:1});for(const x of[-4,4])ln(g,x,-5,x*.8,-1,1,'#f0ece0',.038);part(g,'M-10 -18Q0 -14 10 -18',D,.036,{t:.004,b:0,ns:1})},
 // the fish sign scratched on a stone: two crossing curves, and the Greek letters under it
 fish:g=>{seed(49);slab(g,48,34,'#cbbd9e',{t:.16,j:1.8});const P=[],Q=[];for(let i=0;i<=16;i++){const u=i/16,x=-34+62*u;P.push([x,-6-14*Math.sin(Math.PI*u)+((u>.8)?(u-.8)*60:0)]);Q.push([x,-6+14*Math.sin(Math.PI*u)-((u>.8)?(u-.8)*60:0)])}poly(g,P,3,'#5a4a36',.168);poly(g,Q,3,'#5a4a36',.168);part(g,el(-12,-9,2,2),'#5a4a36',.168,{t:.004,b:0,ns:1});word(g,'IXQYS',-30,14,.9,2.4,'#5a4a36',.168)},
 // a round rolling stone in front of a tomb cut into rock
 stone:g=>{seed(50);part(g,'M-58 50V-20Q-50 -52 0 -56Q50 -52 58 -20V50Z','#a8947a',-.1,{t:.2,b:.02,g:.35,seg:2});part(g,'M-20 50V2Q-20 -14 0 -14Q20 -14 20 2V50Z','#2a2018',-.02,{t:.02,b:0,ns:1});part(g,rc(-58,44,116,8,1),'#8a7a62',.02,{t:.12,b:.01});
  part(g,el(24,10,34,34),'#c4b294',.06,{t:.22,b:.03,g:.35});part(g,el(24,10,27,27),'#b8a688',.2,{t:.01,b:0,ns:1});part(g,el(24,10,6,6),'#9a8a6e',.21,{t:.01,b:0,ns:1})}
};
