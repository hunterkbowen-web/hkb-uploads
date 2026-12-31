# fx.js: movement, light, weather, water, camera, crowds
`import * as X from './fx.js'` (needs core.js).
**Build function:** make the scene, then `X.film(s,'gold')` once. **Draw function, in this order:** `pose/poseA -> stride|kneel|sit -> gesture|reach|embrace -> alive -> effects .up(t) -> look|push|crane|orbit|whip -> hand -> zoomHit|whipIn|whipOut`. Pass the same `t` to pose and alive.
Costs are ms added per 1080x1920 frame, measured on the shared machine, so +/-15%. Whole test scenes ran 300-540 ms with 1-6 full characters.

## 1 Alive (~0-5 ms each)
- `alive(K,t,seed=0,{amount:1,wind:0,blink:1,eyes:1,cloth:1,weight:1,breath:1})` breath, weight shift, head drift, glances, natural blinks, robe/cloak/hair/tassels that lag behind the body. Different seed per person. `wind` -1..1 (storm ~.9; minus blows left). `X.alive(k,t,i)`
- `act(K,poseOptions,t,seed,opts)` = pose + alive. For the hero use `J.poseA(...)` then `alive`.
- Add accessories to K.body BEFORE the first alive/stride call, or they won't follow the cloth. `mesh.userData.nocloth=true` keeps a part stiff.

## 2 Walking and acting
- `stride(K,t,{from:[x,y,z],to:[x,y,z],t0,speed|dur,style:'walk',turn:.36,face:0,arms:1,size:1})` sets K.g.position, turns in at the end and settles. Styles: walk solemn hurry run old sneak march child carry (`carry` = still arms). Endless: `{from,dir:[1,0,0],t0,speed}`, add `treadmill:1` to walk on the spot. Returns `{arrive,arrived,moving,step,x,z}`. `walkTo(K,t,from,to,t0,opts)` is the short form. Don't also use pose's `walk`.
- `kneel(K,u,{depth:.40,bow:0,side:0})`, `sit(K,u,{h:.46})` (h = seat height, .12 = on the ground). u 0..1. Keep calling with u=0 when it should be undone.
- `gesture(K,name,u,{t,beat:0,flip})` pray heart open welcome bless blessboth offer point pointup teach cheer grief shock stop hold carry calm rest bread wash shoulder. `beat:1` = talking hands; also sets the hero's hand shapes. `X.gesture(k,'bless',X.tw(t,a,.6,'act'),{t})`
- `reach(K,side -1|1,[x,y,z],u,{local,stretch:1.18,bend,elbow,front,lift})` hand to a world point (`local:1` = body units). Returns the hand. If a target passes under the shoulder, set `bend` (1 or -1) or the elbow flips.
- `embrace(a,b,u,t,{at:[0,0,0],gap:1.9,close:1.10})` a = left and nearer. It places both; pose `eye:0` once u>.6.
- Eases: `tw(t,t0,dur,'act')` -> 0..1: line io in out over anti act settle wobble snap heavy bounce (`act` = pull back, go, overshoot, settle). `pulse(t,t0,up,hold,down)`. Helpers `nz(t,seed)` -1..1, `rnd(i,seed)` 0..1, `flick(t)`.

## 3 Light and finish
- `film(s,'gold'|{grade:'gold',bloom,thr,vig,con,soft,tint,lift})` bloom + colour + contrast + vignette, ~45-60. Grades: none day gold dawn night fire storm holy grim. Live: `s.G.flash`, `s.G.fade`, `s.G.k` (bloom), `s.regrade('grim')`. White robes glow too much? raise `thr`. The GOLD scene preset plus gold grade is very orange: use a bluer `top`.
- `focus(s,dist,nearBlur,farBlur)` every frame. dist = distance from the camera to the split, blur ~9 px. Needs film. No extra cost in the test scene (the blurred half renders small). Don't split through a person.
- `rays(s,{x,y:7,z,len:9,n:5,ang:.25,spread:.5,w0,w1,c,op:.34,dust:40})` `.up(t,k)` ~0-10. `glow(p,x,y,z,r,c,op)` `.up(k,scale)`.
- `rim(s,{c,i:2.6,from:[4,6,-7]})` bright card edges, ~0-15. `.up(k)`
- `fire(s,x,y,z,{size:1,i:17,aim:[0,1.6,-6],shadow:1,embers:26})` `.up(t,k)` ~140, of which ~100 is moving shadows (`shadow:0` to save it). People stand BEHIND the fire (lower z), with a wall behind them. It turns off the sun's shadow. One per scene.
- `moonlight(s,{k:1})`, `moon(s,x,y,z,r)` (`.halo.up(k)`), `stars(s,90)` `.up(t,k)`, `lightning(s,{x,y,z})` `.up(t,[times])`. Dark faces at night: add a small warm PointLight near them.

## 4 Air (each ~0-25; all have `.up(t)`; k = strength where shown)
`motes(s,60,{x,y,z:[min,max],s,c})` up(t,k); `embers(s,40,{x,y,z,h,w})` up(t,k); `rain(s,260,{ground:0|lake.y,wind:.18,x,y,z})` up(t,k); `drift(s,'leaf|olive|petal|ash|snow|feather',26,{wind,fall,s,c,x,y,z})`; `mist(s,{z:[-6,-2.5,1.2],op:.34})` up(t,k); `birds(s,7,{y,z,s,c,speed,dir,path:(t,i)=>[x,y,z,dir]})`. Keep drift z below the faces' z or a leaf will cross an eye.

## 5 Water (~85 with foam, spray and moon path)
`w=lake(s,{amp:.62,moon:[x,y,z],spray:150,rows:20,c:{deep,mid,crest,foam}})`; each frame `w.up(t,calm)` FIRST (0 storm .. 1 mirror), then `w.ride(boat,x,z,t,{draft:.28,len:1.5})`. `w.y(x,z,t)` height, `w.at(x,z,t)` {y,rz,rx}. `w.mirror(boat)` once in the build, after everything is in the boat; the reflection appears after calm .62. Calm over 1.5 s: `X.tw(t,a,1.5)`. Needs film for the moon path to follow the camera.

## 6 Camera (~0)
`hand(t,a=1)` (.5 calm, 2.5 chaos); `push(t,t0,t1,p0,p1,c0,c1,{drift:.35})`; `crane(t,t0,t1,p0,p1,c0,c1)`; `orbit(centre,r,h,a0,a1,u)` (angles in radians, stay within +/-.35 because people are flat cards); `whip(t,t0,d,[pos,tgt],[pos,tgt])`; across a cut `whipOut(t,shotEnd)` then `whipIn(t,shotStart)`; `zoomHit(t,t0)`; `blur(x,y)`. Whip and blur need film.

## 7 Crowd
`c=crowdOf([K,...],'arc'|'rows'|'hill'|'street'|(i,n)=>[x,y,z,yaw],{n:40,x,y,z,r,w,rows,gap,rise,span,lag:.35,dim}); s.add(c.g)`. The Ks are only moulds: don't add or reuse them. 5-7 moulds is best. Each frame `c.up(t,(T,i,p)=>({look:[x,y,z],murmur,cheer,lean,hop,kneel,arms:[l,r],mouth}))`; T is that person's own late clock, so `X.tw(T,a,.4)` ripples by itself. Use `rise` .4-.6 or only the front row shows; for `hill` build the steps yourself.
**Cost: the dear one.** 30-36 people = whole scene ~720-930; 48 people with rays and rim = ~1000. Use it in 4-6 shots, and keep n near 30.
- `freeze(group)` glues a still set piece (house, wall) into a few meshes; `bake(obj)` returns a glued copy. Frozen parts can't move.

