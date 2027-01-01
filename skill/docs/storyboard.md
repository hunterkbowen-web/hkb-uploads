# The storyboard

`storyboard.json` is a list of shots. Each one picks a **recipe** (what happens), a **mood** (light and colour), a **set** (where) and a **cast** (who).

```json
{"shots":[
 {"recipe":"slam","prop":"bag","cast":["judas",{"who":"elder0","feel":"sly"}],"title":"30 SILVER"},
 {"at":"h2","recipe":"close","mood":"night","cast":[{"who":"judas","feel":"calm","turn":"h2:betray","to":"scared"}]}
]}
```

For a long widescreen video, add `"format":"long"` at the top and read `long.md`.

## Times

`at` is when the shot starts. The first shot starts at 0. A time can be:
- `"s2"`: when line s2 starts
- `"s2:silver"`: when the word "silver" is said in line s2 (small letters, no punctuation)
- `"s2:he:2"`: the second "he" in that line
- `"s2:silver+0.3"` or `"s2-0.1"`: a bit later or earlier
- a number: seconds from the start of the film for `at`, or from the start of the shot for `turn`, `hit` and title times

## Recipes

| Recipe | What happens | Extra options |
|---|---|---|
| `slam` | Something crashes onto a table and coins burst out. Best first shot | `prop`, `hit`, `burst:false` for no coins |
| `throw` | Someone hurls a bag of silver at the camera | `hit` |
| `rain` | Things fall on someone and pile up | `thing`: coin, paper, question, star |
| `reveal` | A lid slides off and something glowing rises | `prop`, `hit` |
| `shadow` | A dark, moody shot of someone. With `loom: true`, a dark shape with burning eyes grows behind them: only for a villain or a real threat, never behind a hero, a holy figure or one side of a fair debate | `turn`, `eyes`, `loom` |
| `count` | Coins land one by one while the title counts up | `count`, `label` |
| `question` | Question marks circle a confused person | |
| `crowd` | A big crowd behind one person | `crowdDo`: murmur, cheer, shock. `turn`, `n` |
| `march` | Torches come at us through the dark | cast is optional |
| `walk` | A group walks towards us | `speed`, `style`: walk, solemn, hurry, march, sneak. `crowd:false` |
| `leave` | One person walks out of a lit door, which shuts at `turn` | `turn` |
| `page` | A giant scroll behind someone, blank unless `blank:false` | |
| `talk` | 1 to 4 people talk and react | `prop` puts it on a table |
| `close` | One big face. The quiet, important moments | |

## People

`cast` is a list. Each entry is a name, or an object with more detail. See `cast.jpg` for pictures.

Names: `jesus judas disciple0-7 elder0-2 guard0-2 soldier0-1 man0-4 woman0-2 kid0-2 modern0-3 king queen mary joseph shepherd0-2 magdalene pilate fisher0-1 monk scholar knight bishop`. Name and look are separate, so `elder1` can play Caiaphas. Keep one look per person through a film and a series.

| Option | What it does |
|---|---|
| `feel` | calm, happy, joy, shocked, angry, furious, sad, scared, sly, proud, worried, asleep |
| `turn` + `to` | at that moment the feeling changes. This is the best tool you have |
| `talk: true` | mouth moves. `until` stops it |
| `act` | pray heart open welcome bless offer point pointup teach cheer grief shock stop hold calm rest |
| `actTo` | the gesture after `turn` |
| `look` | left, right, up, down, camera. Without it, people look at each other |
| `x`, `z`, `size` | place by hand. x from -1.5 to 1.5, and lower z is further back |

Make a new person by describing them: `{"who":{"skin":"c","hair":"#2a1c18","hst":"curl","beard":"short","tunic":"#8a3a3a","trim":"#e8b53a","cloak":"#2a2a4a"}}`. Skin a to f (e and f are deep brown), hair style bowl, side, curl, long, bald or tons, beard short or long, plus `crown:1`, `kid:1`, `age:1`, `hat` helm, turban or mitre.

## Moods

day, gold, dawn, night, lamp (indoor, warm), fire (dramatic, orange), grim (dark violet), blood (red menace), modern (cool, present day), storm (rain).
The mood also picks the music, so choose it for how the moment should feel.

## Sets

open (hills and olive trees), desert, village, temple, garden, city (Jerusalem), rome, room, hall (columns and torches), lab (shelves), cave, plain. `slam`, `reveal`, `throw`, `leave` and `march` have their own default.

## Props

bag codex papyrus scroll chest sword bread cup lamp book dove portrait crown star

## Titles

`"title":"ONE OF YOU"` shows for the whole shot. Or use an object: `{"text":"A FRIEND?","at":"s4:friend","sub":"john 13","size":120,"white":true}`. Use white for Bible references, gold for everything else. Keep to 1 to 3 words.

## Other options

- `cam`: push (default), pull, crane, orbit, still. `zoom` 1.2 is closer. `shaky:true` for panic. `whip:true` whips into the shot
- `silence:true`: music drops to a heartbeat. Use it once, on the most important moment
- `ground`, `air` (motes, embers, birds, stars, mist, rain), `seed`: small changes of look

## Make it good

- 25 to 31 shots for a 70-second film. Change recipe and mood often, and let light tell the story: warm for friendship, dark for betrayal, dawn for regret.
- Put a `turn` on a key word in most `talk` and `close` shots.
- Shots 2 to 3.5 seconds long. Start a new shot on the word that matters, not only at a new line.
- End on something that leads back to the first shot.
