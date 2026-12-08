# Quality pass (all channels) — runs happen at night, so spend effort on quality, not speed

1. Ideas: draft 2× the needed candidates (e.g. 6 topics/premises for 3 Shorts) and keep the 3 strongest
   (clear payoff, surprising, fits the channel, not similar to the last 6 episodes).
2. Hooks & titles: for each Short write 3 hook lines and 3 titles; pick the pair that is most specific and curious
   without overpromising (see POSTING.md).
3. Script: read the script aloud in your head; cut every word that doesn't move the story; ≤ 45 s.
4. Visual check: after rendering, extract 6 evenly spaced frames per video and LOOK at them (ffmpeg -ss … -frames:v 1).
   Fix any overlap, cut-off text, empty or cluttered frame, then re-render that Short.
5. Facts: Packet Secrets — technically exact; nba1o1 — every number/date confirmed by two independent sources.
6. Audio: nba1o1 runs nba/check_audio.py (must pass). English channels: listen-check by transcribing one Short with
   faster-whisper if it is installed; otherwise skip.
7. Budget: this pass may take longer, but stop polishing a Short after 2 re-renders; never skip the schedule.
