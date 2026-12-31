# Story, facts and posting

## Script

- 60 to 72 seconds, about 165 to 185 words. Short spoken sentences. Every line earns its place.
- **h1, the hook:** the strangest true thing in the story, said plainly. No greeting, no scene-setting.
- **h2, the second hook, at 4 to 7 seconds:** a twist or a new question. This is where most people leave.
- Then a turn every 7 to 10 seconds: "but", a number, a reveal, a question.
- Save the best fact for the last third. One near-silent moment before it.
- The last line leads back into the first, so the video loops.

Hooks that work:
- "An ancient book claims that..." then "But the Bible tells a darker story."
- A person's fate first, then how it happened.
- A number that sounds wrong but is true.
- Something everyone believes that isn't in the source.

`script.txt` looks like this. Commas and full stops make the voice pause.
```
h1 | An ancient book claims that Jesus asked Judas to betray him. | pause .25 | speed .95
```

## Facts

- Look things up. Don't write from memory. Use the source itself, a museum, a university or a good encyclopedia, and note it in `facts.md`.
- Say who says it: "Matthew says", "Josephus writes", "most scholars think", "legend has it".
- If historians disagree, say so in a few words.
- Never blame a people or a faith for what a few individuals did. In stories about Jesus's trial and death, name the people involved, not "the Jews".
- No gore. Suggest it.

## Upload info (`upload.json`)

- `title`: under 60 characters if you can. The surprising claim, true to the video.
- `description`: two or three short paragraphs, what's certain and what isn't, then "Narration is AI-generated." and three hashtags starting with #shorts.
- `tags`: 10 to 12, separated by commas.
- `pinned`: a real question people want to answer.
- `when`: like "Fri Jan 8, 9:00 AM Eastern".
- `related`: usually a long video on the same subject.

## The channel

HKB History, @hkbhistory, run by Hunter. Animated history and Bible Shorts. Bible stories have drawn the most views so far. One Short a day is plenty. A second only makes sense if it's strong and on a different subject.

**The series "Around the Cross":** one day, told through the people who were there. One episode a week on Fridays from January 1, 2027, then a long video joining them all before Easter (March 28, 2027).
1. Judas: the kiss in the garden (made)
2. Caiaphas: the night hearing
3. Peter: three denials before dawn
4. Pilate: his wife's warning about her dream
5. Barabbas: the prisoner who walked free
6. Simon of Cyrene: pulled from the crowd to carry the cross
7. The centurion: what he said when Jesus died
8. Mary Magdalene: she stayed, then found the tomb

## Hunter's own voice

To use his recording, put one file per line in the project's `own` folder, named by line: `own/h1.wav`, `own/h2.wav` and so on. The toolkit times the captions and pictures to it. Lines without a file use the AI voice.
