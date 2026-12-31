# HKB History videos

Hunter's HKB History Shorts and long videos, made with the HKB Shorts skill on GitHub's machines.

- `skill/` the HKB Shorts skill (engine, voice and music steps, docs, long widescreen videos)
- `projects/<name>/` one video: facts.md, script.txt, names.json, storyboard.json, upload.json
- `.github/workflows/render.yml` renders one project. Its finished video goes on a release so Metricool can copy it;
  the release is deleted once the post is scheduled.
