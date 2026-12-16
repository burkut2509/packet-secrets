# Just One Tiny Fix — episode spec (`office/episodes/<id>/spec.json`)

A Short is a list of **beats** (4-7 beats, 12-25 s total). Each beat:

| field | meaning |
|---|---|
| `set` | `desk` (Dev at his desk; one visitor may stand at the right), `talk` (two characters standing), `meeting` (up to 3 behind a table, whiteboard) |
| `cast` | `{"dev": {"pose","expr"}, "boss": {...}, "coworker": {...}}` |
| `pose` | idle, talk, typing, arms_up, facepalm, shrug, point, phone, sleep |
| `expr` | neutral, happy, sad, angry, shocked, tired |
| `lines` | `[{"who": "dev|boss|coworker|narrator", "text": "..."}]` spoken in order (each character has its own fixed voice) |
| `caption` | `{"words": [...], "hl": index}` big top text, one word on a yellow highlight. Keep ≤ 5 words |
| `clock` | `"09:58"` or `["16:55", "23:48"]` (time-lapse during the beat); `day` label optional |
| `sky` | day, sunset, night, day>night, day>sunset, night>day (window on desk/talk sets) |
| `coffee` | number of cups or `[from, to]` |
| `laptop` | `{"mode": "code"}` / `{"mode": "text", "text": "TESTS\nPASSED", "color": "green|red|dark|blue"}` / `{"mode": "progress", "text": "DEPLOYING"}` |
| `board` | whiteboard lines on the meeting set (first line red) |
| `mess` | Dev's hair messiness 0-1 or `[from, to]` |
| `plant` | `"alive"` / `"dead"`: potted plant on the floor between the two characters (`talk` set only) |
| `sfx` | any of typing, ding, alarm, whoosh, phone, pop, sad |
| `flash` | true = red alarm border |
| `dur` | minimum seconds (beats grow to fit their lines) |

`youtube`: `{"title", "description", "categoryId": "23"}` (23 = Comedy).

## Writing rules
- Original characters only: Dev (glasses, DEV badge), the Boss (bald, grey sides, dark suit), the Coworker (ponytail, OPS badge). Never imitate another channel's characters, catchphrases or formats.
- One clear, relatable office/tech-work situation per Short; setup → escalation → punchline in the last beat. No punching down, no real companies or people, nothing offensive.
- Dialogue short and natural; the caption carries the joke even with sound off.
- Vary sets, poses and structure between videos (see RUNBOOK).
