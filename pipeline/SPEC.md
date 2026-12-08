# Episode spec format (`episodes/<id>/spec.json`)

```json
{
  "id": "2026-12-08-01",
  "youtube": {
    "title": "How the Internet Works (in 40 Seconds)",
    "description": "2-4 sentences, then hashtags like #networking #shorts",
    "categoryId": "28"
  },
  "voice": "am_michael", "speed": 1.08,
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
| `compare` | `left` / `right`: {`head`,`lines`[≤4],`color`,`icon`}; `vs` (bool) |
| `list` | `items`: up to 5 strings or {`text`,`color`} |
| `cta` | end card; say "Follow for one network secret every day." |

Node: `{"icon": "...", "label": "...", "color": "..."}`. Icons: laptop, phone, server, router, ap (Wi-Fi), cloud,
hacker, lock, switch, cable. Colors: cyan, orange, green, pink, yellow, white, dim.

Rules of thumb: 25-45 s total, 5-8 scenes, the first scene is a hook that names the payoff, the last scene is `cta`.
Keep each `say` to 1-2 short sentences. Facts must be technically correct.
