# Quality pass (all channels) — runs happen at night, so spend effort on quality, not speed

1. Ideas: draft 2× the needed candidates (e.g. 6 topics/premises for 3 Shorts) and keep the 3 strongest
   (clear payoff, surprising, fits the channel, not similar to the last 6 episodes).
2. Hooks & titles: for each Short write 3 hook lines and 3 titles; pick the pair that is most specific and curious
   without overpromising (see POSTING.md).
3. Script: read the script aloud in your head; cut every word that doesn't move the story; ≤ 45 s.
4. Watch-and-revise loop — do this for EVERY one of the 3 Shorts, on the FINAL render (not only previews):
   "Watch" = extract 10 frames (evenly spaced + one at each scene start; ffmpeg -ss … -frames:v 1) and LOOK at them,
   AND transcribe the audio with timestamps (faster-whisper; nba: nba/check_audio.py) and compare it with the
   frames and the script. Checklist each watch: hook lands in the first 1.5 s; text never cut off, overlapping or
   too small; nothing empty, static or cluttered; what is said matches what is on screen at that moment; no
   mispronounced words or awkward pauses; pacing (no dead air, no rushed lines); punchline/payoff is clear;
   ending + CTA clean; length ≤ 45 s and matches the title.
   - Watch 1 → write down every problem → fix the spec/script → re-render.
   - Watch 2 → same checklist → fix → re-render.
   - Watch 3 → final check. If something still needs fixing, fix it and re-render once more, then verify that
     fix with a quick frame/audio check. If nothing needs fixing, the Short is done; 3 watches are enough.
   Note in the episode folder (review.md) what each watch found and changed.
5. Facts: Packet Secrets — technically exact; nba1o1 — every number/date confirmed by two independent sources.
6. Audio: nba1o1 runs nba/check_audio.py (must pass). English channels: listen-check by transcribing one Short with
   faster-whisper if it is installed; otherwise skip.
7. Budget: the watch loop above is the limit (at most 3 watches + one final fix per Short). Keep every earlier
   step of this file and the runbooks; do not cut them to save time. Never skip the schedule.
