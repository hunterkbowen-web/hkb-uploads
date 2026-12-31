# Long widescreen videos

Same people, moods, sets, recipes and voice as a Short, in 1920x1080. `python3 hkb.py new NAME --long` starts one. The line `"format":"long"` in `storyboard.json` is what makes it widescreen.

`make` gives you the video, `Thumbnail.jpg` (1280x720), `Captions.srt` and `Upload info.txt` with the chapters already in the description.

## What's different from a Short

| | Short | Long |
|---|---|---|
| Length | 60 to 72 seconds | 5 to 9 minutes, 750 to 1,300 words |
| Shots | every 2 to 3 seconds | every 3 to 6 seconds, never over 8 |
| Words on screen | burned in | `Captions.srt` to upload with the video. Add `"captions":true` next to `"format"` to burn them in too |
| Ending | loops to the start | answers the opening question, then points to one more video |

## Script

- **Name lines by part:** `a1 a2 a3`, then `b1 b2`. Each letter is one part of the story.
- **Chapters:** add `| chapter The plan` to the first line of each part. The first line of the film needs one. YouTube needs at least three, each 10 seconds or longer.
- **First 15 seconds:** the strangest true thing, then the question the whole video answers. No greeting.
- **Every 30 to 45 seconds:** a turn, a new person, a new place or a new question. End each part on something unanswered.
- **A running thread** keeps people watching: a countdown, a score, a list being ticked off. "How the Twelve Disciples Really Died" gave each man a verdict: Bible, early or legend.
- Leave a pause of .5 or more at the end of each part.
- `facts.md` matters even more here. Every line needs a source.

```
a1 | Sixteen men went into the cave. Four came out. | pause .4 | chapter The cave
```

## Storyboard

- Everything in `storyboard.md` works. The camera sees about three times as wide, so three or four people fit easily.
- `x` for people can go from about -2.3 to 2.3.
- Kids stand low in a `close`. Give them `"size":1.3`.
- Start most shots at the start of a line. The music is made in parts of about a minute and needs those places to join.
- Give each part its own light. Put a numbered title on its first shot, like "2. THE SCHOLARS".
- Best full-width shots: `crowd`, `march`, `walk`, `rain`, and `talk` with `set` temple, garden, rome or hall.
- `village` houses hide a `crowd`. Use `open`, `desert` or `rome` behind crowds.
- Only recipes and custom scenes work here. The hand-built scenes in `projects/judas` were framed for a tall screen, so they need new camera positions. A long video can't use its own `score.py`.

## Thumbnail

In `upload.json`: `"thumb":{"shot":1,"at":0.75,"text":"WHY?","x":0.8,"y":0.3}`
- `shot` and `at` pick the moment. Titles and captions are left off that frame.
- `text` is 1 to 3 words that don't repeat the title. Use `/` for a new line. `x` and `y` place it, from 0 to 1. `size` is 230 unless you change it.
- `python3 hkb.py thumb NAME` makes only the thumbnail. Check that the words don't cover a face, and that it still reads at 200 pixels wide.

## Time

- A widescreen frame takes about as long as a Short's. Expect about 12 minutes of drawing per minute of film on 2 processor cores, plus one to two minutes of music work per minute of film.
- `render` and `score` carry on where they stopped, so run them again after an interruption.
- Settle the script first. Any change to it redraws every shot.
- Work in this order: script, `voice`, storyboard, `preview`, `draft`, then `make`.

## Posting

Long videos on this channel have had almost no views from YouTube on their own. Make a Short on the same story first, then set the long video as that Short's related video.
