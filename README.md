# Packet Secrets — automated Shorts pipeline

YouTube: **@packetsecrets** · one network secret a day.

- `pipeline/render.py` turns `episodes/<id>/spec.json` into `episodes/<id>/video.mp4` (1080x1920, voice + animated diagrams + captions).
- `pipeline/SPEC.md` documents the spec format.
- `topics.json` is the backlog and the list of published topics.
- `RUNBOOK.md` is what the daily scheduled run follows.

```bash
bash pipeline/setup.sh
python3 pipeline/render.py --preview episodes/<id>/spec.json   # contact sheet
python3 pipeline/render.py episodes/<id>/spec.json             # full video
```

Videos are served to Buffer from
`https://raw.githubusercontent.com/burkut2509/packet-secrets/main/episodes/<id>/video.mp4`.
