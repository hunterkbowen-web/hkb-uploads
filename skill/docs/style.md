# Style

**In one line:** a 3D diorama made of cut paper. Big-headed paper puppets with simple faces, lit like a film set, shot with a moving camera.

## The look
- **Paper:** every shape is an SVG path cut from thick card, with fine paper grain, a slightly lighter cut edge, a soft gradient (darker at the bottom) and real shadows on the layers behind.
- **Characters:** head about 40% of the height, large round dark eyes with one white highlight, small simple nose, thin mouth, soft cheek blush, chunky brows. Robes and hair are flat bold shapes. Everyone uses `person()`.
- **Never** use realistic or detailed faces, for Jesus or anyone else. Hunter finds them creepy. The function `jesusA` in `jcast.js` is that old version: don't use it. Use `jesus()` from `xcast.js`.
- **Colour:** each scene has one mood. Warm orange and brown for indoor lamplight, deep blue and violet for night, cream, tan and sky blue for day, dusty pink for dawn, dark red for menace. One bright accent per shot, usually gold `#ffc53d`.
- **Light:** a key light with soft shadows, a coloured rim light from behind so characters stand out, a little bloom, a soft vignette and a colour grade (`X.film`). Faces must be readable on a phone, even at night.
- **Depth:** always a foreground, a middle and a background, plus something small in the air (dust, embers, leaves, mist, birds).

## Titles and captions
- Font: Poppins ExtraBold look (`pop.ttf`), all in the canvas overlay.
- **Titles** (`lab`): 1 to 3 words in capitals, gold `#ffc53d`, thick dark plum outline `#2a1626`, cream outer outline `#fff6e2`, tilted slightly, near the top (y 270 to 330). Optional small red tag underneath.
- **Captions:** 1 to 3 words at a time at y 1520, white, with the spoken word in gold and the same dark outline. They're made automatically from the narration.
- Keep faces and key action between y 380 and 1430.

## Movement
- Nothing is ever still. Everyone gets `X.alive()` (breathing, blinking, cloth). At least three things move in every shot: the main person, someone or something else, and the camera.
- One clear action per shot. People look at each other, react and gesture.
- Hits land with a squash, a bounce, a small camera shake and flying bits.
- Camera moves are slow pushes, cranes and small orbits, with a slight hand-held feel. Characters are flat cards, so keep the camera within about 20 degrees of the front.

## Check before calling a shot done
1. At 240 pixels wide, can you tell what's happening in one glance?
2. Are faces lit, uncropped, and clear of titles and captions?
3. Are at least three things moving?
4. Are hands on the props they're holding, and are feet on the ground?
5. Does it look as good as the Judas film?
