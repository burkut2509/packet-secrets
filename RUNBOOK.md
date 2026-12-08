# Daily run (3 Shorts per day)

1. `bash pipeline/setup.sh`
2. Read `topics.json`. Take the first 3 backlog items (skip any already in `done`).
   A title must never promise something the video doesn't do; if it names a length ("in 30 seconds"), it must match the rendered duration.
   Optionally check demand with vidIQ keyword research and pick the clearest, searchable title (≤ 60 chars, no clickbait that the video doesn't deliver).
3. For each, write `episodes/<YYYY-MM-DD>-0N/spec.json` following `pipeline/SPEC.md`:
   25-45 s, 5-8 scenes, hook first, `cta` last, technically correct facts only, varied scene types (not the same template every time).
4. `python3 pipeline/render.py --preview ...` and LOOK at `preview.png`: no overlapping text, nothing cut off. Fix and re-check.
5. Render the videos, move the topics from `backlog` to `done`, commit and push to `main`.
6. Check each raw URL returns HTTP 200 and `video/mp4`-ish content.
7. Buffer (organization "My organization", YouTube channel "Packet Secrets"): `create_post` per video with
   `schedulingType: automatic`, `mode: customScheduled`, `dueAt` at 15:00, 19:00 and 23:00 Europe/Belgrade on the day of the run,
   `metadata.youtube = {type: short, title, categoryId: "28", madeForKids: false, privacy: public}`,
   `text` = description, `assets = [{video: {url: <raw url>}}]`.
   Free plan allows 10 scheduled posts at once: never queue more than 9.
8. If anything fails, do not publish half-broken videos; report what failed.
