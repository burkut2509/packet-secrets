# Quality pass (all channels) — runs happen at night, so spend effort on quality, not speed

1. Ideas: draft 2× the needed candidates (e.g. 6 topics/premises for 3 Shorts) and keep the 3 strongest
   (clear payoff, surprising, fits the channel, not similar to the last 6 episodes).
2. Hooks & titles: for each Short write 3 hook lines and 3 titles; pick the pair that is most specific and curious
   without overpromising (see POSTING.md).
3. Script: read the script aloud in your head; cut filler words that don't move the story; ≤ 45 s for Office and
   nba. Packet Secrets: never drop information to hit a length — completeness first (Kutay's decision: tech viewers
   watch to the end); up to ~60 s is fine. Reviewers must not shorten Packet Shorts for length alone.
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
   Note in the episode folder (review.md) what each watch found and changed, as separate "Watch 1/2/3" lines with the
   timestamps checked (daily review 2026-12-19: the nba 12-21 and office 12-22 review.md files are 4-line summaries
   without any watch, so it cannot be seen whether the loop ran; the static office hooks and the nba one-row frames
   it should have caught went through).
5. Facts: Packet Secrets — technically exact; nba1o1 — every number/date confirmed by two independent sources.
6. Audio: nba1o1 runs nba/check_audio.py (must pass). English channels: listen-check by transcribing one Short with
   faster-whisper; if it is missing, install it first (`pip install --break-system-packages faster-whisper`, the Packet run does
   this) — all three office 12-23 review.md files skipped the transcript because it was not installed (daily review 2026-12-20).
7. Budget: the watch loop above is the limit (at most 3 watches + one final fix per Short). Keep every earlier
   step of this file and the runbooks; do not cut them to save time. Never skip the schedule.

# Monetization safety (YouTube "inauthentic content": generic/repetitive, off-putting, AI personas on sensitive topics)
Before scheduling, compare the 3 new Shorts with the channel's last 9 and change anything that repeats:
- Structure: rotate formats (myth vs fact, story, quiz/"guess first", countdown, comparison, live lab/demo). No two
  Shorts in a row with the same format; the opening line and hook style must differ every time.
- Visuals: vary scene types, sets, colours and camera framing; the end card/CTA line must vary (rotate wording).
- Office (Just One Tiny Fix): the outcome must change every time — Dev sometimes wins, sometimes another character
  is right, twist endings, running gags that evolve. Never "same situation, same ending".
- Substance: every Short must teach or deliver something specific (a real fact, a real command output, a real rule
  with an example). No filler, no shock/outrage bait, no fake urgency.
- Packet Secrets: add a practical "network engineer" angle in every Short (what you'd actually check/do on the job).
- Long videos and Shorts (daily review 2026-12-31): a channel's long video and its Shorts never share a topic or a closing question within
  +-1 day (check studio/queue.json): 12-31 had a port-forwarding Short at 20:30 and the port-forwarding long video at 22:00 TR, and
  01-01 has the "Bulls mu, Warriors mı?" question in both a Short and the Bulls long video.
- Never give health, finance or legal advice.
- Call to action: these are YouTube channels — always "subscribe" / "abone ol" (screen and voice), never "follow" /
  "takip et". Office sketches may end with a short spoken or on-screen "subscribe" line after the punchline.
  Before scheduling, grep every spec for "follow" / "takip" and LOOK at the end-card frame of the final render
  (2026-12-10 Packet Shorts slipped through with FOLLOW because they were rendered before the renderer fix).
- Hook frame: at 0.0–1.0 s the main visual must already be on screen (not only a caption on an empty background), and
  the first line must be a question, a surprising number or a contradiction — not a definition ("X and Y are two
  different jobs" is weak; "Your 'modem' is probably also your router — here's why that matters" is better).
  If the first line asks the viewer to choose ("X or Y?", "which of these…?"), every option is on screen by 1.0 s, and
  the first option shown must not already be the answer (daily review 2026-12-16: packet 12-17-01 and 12-17-02).
