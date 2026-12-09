# Studio improvements backlog (night studio task picks the top open item)

Rules: one item per run; only original drawings/sounds or MIT/Apache/CC0 code; never change voices, licences or
POSTING rules; after a change, render every channel's test episode with --preview, LOOK at the frames, and push only
if nothing regressed. Mark the item done with the date and a one-line note.

## Open
- [ ] PRIORITY all: Shorts safe zone — captions sit at ~77% height, where YouTube's title/channel overlay covers them. Move captions up to ~62-68% and keep the bottom 22% free of important text; re-layout scenes so nothing collides
- [ ] PRIORITY packet + nba: visuals use too little of the frame (small diagrams, tiny 2nd-line text, lots of empty space). Scale diagrams/cards up ~1.3-1.5x, minimum on-screen text size ~42 px at 1080 wide
- [ ] PRIORITY office: bottom ~35% is empty floor — frame tighter (camera zoom on characters/desk) so faces and screen text are bigger on a phone
- [ ] packet: shorter target 25-35 s (current 35-41 s) and a terminal/lab or field-case moment in most Shorts, not just some
- [ ] office: 2 new sets (kitchen/coffee machine, elevator) so sketches don't all happen at the desk
- [ ] office: new poses (running, celebrating, hiding under desk) + matching expressions
- [ ] all: smoother scene transitions (slide/zoom) instead of hard cuts, kept inside each scene file
- [ ] packet: new scene type "packet journey" (packet moves hop-by-hop across a map of routers with labels)
- [ ] packet: subtle animated background (moving grid) so still frames never look static
- [ ] nba: new scene type "timeline" (years on a line with count-up) for record/history topics
- [ ] nba: Topik mascot reactions (surprised, thumbs-up) at key moments
- [ ] all: progress bar at top of the video (retention cue)
- [ ] all: original short background music beds generated in code (soft, ducked under voice), per-channel style
- [ ] office: Dev visual variety — shirt colours per episode, coffee mug, headphones

## Done
- [x] 2026-12-09 nba: sample sheet for Kutay — `team_badge()` + `player_back()` in nba/render.py (not used by any scene yet), `python3 nba/sample_sheet.py` → nba/samples/badges_players.png. Approved by Kutay 2026-12-09 (skin tone per real player added; team colours now allowed in nba/SPEC.md).
