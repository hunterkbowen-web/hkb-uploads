# Building your own scenes

Add recipes in the project's `custom.js`, then use their names in `storyboard.json` like any other recipe. The mood, titles, captions, timing and checks still work.

```js
import {part,grp,box,lp} from 'engine/eng.js';
import {look,shake} from 'engine/core.js';
import * as X from 'engine/fx.js';
import {stage,make,PROP} from 'engine/director.js';

export const recipes={
  // two people, and a cup that tips over at "hit"
  spill:{
    hit:(o,c)=>c.T(o.hit),                         // tells the music when the big moment lands
    b:(o,c)=>{                                     // build once
      const s=stage(o,'lamp','room');              // mood, set, light, air and colour grade
      s.k=make('elder1');s.k.g.position.set(-.6,0,0);s.add(s.k.g);
      box(s,4,.14,1.2,'#7a5236',0,1,.95);
      s.cup=PROP.cup(s);s.cup.position.set(.5,1.35,1.1);
      return s},
    d:(s,t,o,c)=>{                                 // draw every frame
      s.bg(t);
      X.act(s.k,{look:[.6,-.2],mouth:t>c.hit?'o':'flat',by:.6},t,1);
      s.cup.rotation.z=-1.5*X.tw(t,c.hit,.3,'bounce');
      look([.2,2.4,8],[0,2.1,0]);X.hand(t,.6);shake(t,c.hit,.08)}}
};
```
- `o` is the shot from the storyboard. `c.a` and `c.e` are its start and end, `c.hit` its hit time, and `c.T("s2:word")` turns any storyboard time into seconds.
- Good code to copy from: `engine/director.js` for the standard recipes, `projects/judas/s1.js` to `s3.js` for hand-built scenes, `engine/jcast.js` for people, places and props.
- Don't use `jesusA` or the other detailed Jesus versions in `jcast.js`. Use `make('jesus')`.

## How scenes work

**A recipe has two parts:** one builds the scene once, the other draws it at time `t`:
```js
build(o,c){ /* make scene s once */ return s },  draw(s,t,o,c){ /* move things for time t, aim the camera */ }
```
**Order inside the draw function:** `pose` → `X.stride` / `X.sit` / `X.kneel` → `X.gesture` / `X.reach` → `X.alive` → effects `.up(t)` → camera (`look`, `X.push`, `X.crane`) → `X.hand` → `shake`.

**Shapes:** `part(parent, svgPath, colour, z, {t: thickness, b: bevel, glow, op: opacity})`. Path units are hundredths of a world unit, with y pointing down in the path and up in the world.

**Framing:** the camera sees about 0.30 x distance across and 0.54 x distance up. A character is about 2.75 units tall and 1.3 wide, so two people side by side need a distance of about 8 to 9.

**People:** `person({long:1, skin:'a'-'d', hair, hst:'bowl|side|curl|long|bald|tons', beard:'short|long', age:1, tunic, sleeve, trim, cloak, belt, crown:1, kid:1, hat:'helm|turban|mitre'})`

**Faces:** `pose(K,{look:[x,y], eye:0-1.3, brow:(minus = angry, plus = worried), by:(brow height), mouth:'flat|smile|sad|o|yell|grin', lean, tilt, duck, hop},t)`

## Your own music

The automatic music follows the moods, hits, turns and silences, and each project gets its own key and tune. For a big film, write `score.py` in the project instead. It replaces `score/auto.py`, and `projects/judas/score.py` shows how. Instruments and sounds are in `score/head.py`: strings, horns, choir, flute, cello, harp, lute, felt piano, drums, bells, and effects like coin, step, march, fire, thunder, wave, paper and creak.
