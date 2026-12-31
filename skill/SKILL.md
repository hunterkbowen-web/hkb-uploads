---
name: hkb-shorts
description: Make a finished YouTube Short or long widescreen video (or change one) for Hunter's channel HKB History, in its 3D cut-paper style. Use for any HKB History video, Short, long video, storyboard, hook, script, preview, render or upload info.
---

# HKB Shorts and long videos

Turns a script and a shot list into a finished video, either a vertical Short (1080x1920) or a long widescreen video (1920x1080), with narration, captions, music, sound effects and an upload note. Everything runs through one file, `hkb.py`. Copy this folder to a place you can write to before you start, because projects are saved inside it (or set `HKB_PROJECTS` to another folder).

## Steps for a new video

1. **Set up once per machine:** `python3 hkb.py setup`. It needs Python 3.10+, Node 18+ and ffmpeg. It downloads a 350 MB voice.
2. **Start:** `python3 hkb.py new caiaphas`
3. **Research, then fill in `facts.md`.** Every claim in the script needs a source there. Read `docs/story.md` first.
4. **Write `script.txt`.** Read it back against `docs/story.md`. If Hunter is there, show him the script before going on.
5. **Record:** `python3 hkb.py voice caiaphas`. It prints how each name will be said. Check every one, and fix wrong ones in `names.json`.
6. **Write `storyboard.json`.** Read `docs/storyboard.md` and look at `docs/cast.jpg`.
7. **Look:** `python3 hkb.py preview caiaphas --at .1,.5,.9`, then open `preview.jpg` and look at every shot. Fix and repeat. Use `--shots 3,7` to look at only some.
8. **Fill in `upload.json`.**
9. **Finish:** `python3 hkb.py make caiaphas`. It checks, scores, renders and joins. Open `finished/Whole film.jpg` and look before sending.
10. **Send Hunter** the video, the text of `Upload info.txt`, and one line on anything you weren't sure of. Don't upload or publish for him unless he says so.

**For a long widescreen video,** read `docs/long.md` first. Start it with `python3 hkb.py new osage-full --long`. The steps are the same.

## Save time

- `render` only draws shots that changed, and carries on where it stopped. Run it again if it gets cut off.
- Get the look right in `preview`, which takes seconds. Render once.
- `draft` makes a rough video with sound, to judge pacing. It takes about 40% as long as a full render.
- A change to `script.txt` moves every shot, so it redraws everything. Settle the script before rendering.
- Rendering takes about 15 to 20 minutes for a 70-second film on 2 processor cores. More cores are faster. On a computer with a graphics card, try `HKB_GPU=1`.
- If a command may be stopped after a few minutes, run `render` in the background and check on it.

## Rules that never change

- **Characters** are always the simple paper people from `person()`. Never detailed or realistic faces, Jesus included. Hunter finds them creepy.
- **Hook:** a shocking image already moving on the first frame, a 1 to 3 word title, and a hit within half a second. A second hook at 4 to 7 seconds.
- **Something new every 2 to 3 seconds.** Never the same recipe and mood twice in a row.
- **Honest:** say who says what. Respectful on faith, never preachy, never sugar-coated.
- **Names:** check how each one is said. "Pilate" sounds like "pilot", but captions say "Pilate".
- **`MUST FIX` lines** from `check` get fixed. `look at` lines get a real look.

## When the recipes aren't enough

A great film mixes ready-made recipes with a few scenes built just for it. Add your own in the project's `custom.js`: see `docs/custom-scenes.md`. `projects/judas` is a finished 31-shot film with every scene hand-built. It sets the quality bar, so look at `python3 hkb.py preview judas --width 180` before your first film.

## Files

| File | What it is |
|---|---|
| `docs/story.md` | Hooks, script rules, facts, upload info, the channel and its series |
| `docs/storyboard.md` | Every recipe, person, mood, set, prop and option |
| `docs/cast.jpg` | Pictures of all the ready-made people |
| `docs/long.md` | Long widescreen videos: structure, chapters, thumbnail, render time |
| `docs/style.md` | Colours, light, type and movement |
| `docs/custom-scenes.md` | Building your own scenes, people and music |
| `docs/effects.md` | Full reference for movement, light, weather, camera and crowds |
| `projects/demo` | A small made-up story that uses most recipes |
| `projects/demo-long` | The long format in a short made-up story |
| `projects/alexamenos` | A finished 28-shot film made only with recipes. Good to copy from |
| `projects/judas` | The reference film |
