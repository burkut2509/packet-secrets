# Episode spec format (`episodes/<id>/spec.json`)

```json
{
  "id": "2026-12-08-01",
  "youtube": {
    "title": "How the Internet Works (in 40 Seconds)",
    "description": "2-4 sentences, then hashtags like #networking #shorts",
    "categoryId": "28"
  },
  "voice": "packet", "speed": 1.08,
  "highlight": ["dns", "tcp", "tls"],
  "scenes": [ ... ]
}
```

Every scene has `say` (what the voice reads; spell things phonetically if needed, e.g. "Sin. Sin-ack.")
and optional `show` (on-screen caption text if it should differ from `say`, e.g. "SYN. SYN-ACK.")
and optional `chip` (small label at the top, e.g. "STEP 1 · DNS").

Scene types (timing values `at`, `lockAt`, `from`, `to` are fractions 0-1 of the scene's spoken length):

| type | fields |
|---|---|
| `title` / `big` | `big` (huge text), `sub` (appears after ~1s), `icon` (optional), `color`, `subColor` |
| `flow` | `left`, `right` nodes; `wire`: dashed/solid/green/red/none; `packets`: [{`label`,`dir`:right/left,`at`,`color`,`travel`(s)}]; `result`: {`text`,`at`,`color`}; `lockAt` (lock closes) |
| `chain` | `nodes` (2-5, vertical path); `packet`: {`label`,`from`,`to`,`color`}; node `note` = small grey text |
| `journey` | packet travels hop by hop over a snaking cable that fills the frame. `nodes` (3-6; every stop is visible at t=0, dim, and lights up on arrival; `note` = short line under the label, max ~18 characters, ignored with 6 stops); `packet`: {`label` (≤ 10 characters, or `labels`: one per hop, e.g. for NAT), `from`,`to`,`color`, `stop`: index of the stop that drops it (red X), `back`: true = also travels back with `backLabel`/`backColor`}; `reveal`: true = notes appear on arrival. Time `to` so the packet reaches a stop when the voice names it. At most one `journey` per Short, at a different position in each Short of a day |
| `compare` | `left` / `right`: {`head`,`lines`[≤4],`color`,`icon`}; `vs` (bool); `delays`: [left, right] start as a fraction of the scene (default [0, 0.45]; left is on at once). A card not on yet shows as a dim outline with its head. In scene 1 both cards are fully on by ~0.5 s. |
| `list` | `items`: up to 5 strings or {`text`,`color`}; `delays`: per-row start (fraction of the scene). Rows not spoken yet show as dim numbered outlines; in scene 1 all rows are on by ~0.5 s. |
| `terminal` | REAL tool output: `lab`: one of ["dns",name,ip] / ["tls"] / ["syn"] / ["ip",addr] / ["subnet",cidr] (runs pipeline/lab.py at render time), or `lines` for text you produced by actually running a command; `highlightLines` (substrings), `title`, `typeUntil` (0-1; 0 = all lines shown at once), `caption`, `size` (optional mono font px, e.g. 80 for a 2-3 line cold-open hook that must be readable on a phone; default = biggest 72→46 px that fits without wrapping), `focus` (true = show only the `$`/`>>>` command lines and the highlighted lines — crop long real output to the 2-3 lines that matter) |
| `cta` | end card with the mascot + signature chime; say a "subscribe" line, e.g. "Subscribe for one network secret every day." (vary the wording; always "subscribe", never "follow"). `layout`: `classic` (mascot + button), `side` (button on top, big pointing mascot; optional `bubble`: one short line), `teaser` (`next`: topic of an upcoming Short, required), `recap` (`recap`: 1-3 short lines that the Short really taught, required). **The 3 Shorts of a day use 3 different layouts**, and never the one of the previous Short (the renderer warns: change it) |

Node: `{"icon": "...", "label": "...", "color": "..."}`. Icons: laptop, phone, server, router, ap (Wi-Fi), cloud,
hacker, lock, switch, cable, camera, earbuds, person. Colors: cyan, orange, green, pink, yellow, white, dim.

Rules of thumb: 25-45 s total, 5-8 scenes, the first scene is a hook that names the payoff, the last scene is `cta`.
Keep each `say` to 1-2 short sentences. Facts must be technically correct.

## Channel identity (do not change without asking Kutay)
- Voice: always `"voice": "packet"` (a fixed blend defined in render.py, not a single stock voice).
- Mascot "Packy" (the packet with eyes) appears automatically top-left and in the end card; set `noMascot: true` on a scene only if it collides with something.
- Never fake tool output. Terminal scenes show only real output from `lab.py` or commands actually run; narrate it as "in my lab", never as a capture of a real public site.
- No third-party logos, screenshots, footage or photos.
