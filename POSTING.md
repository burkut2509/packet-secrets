# Posting times & titles (all channels) — Kutay delegated both to the daily runs

## CURRENT RULE (2026-12-29, Kutay) — READ FIRST, overrides every Buffer rule below
Shorts are now scheduled directly in YouTube Studio, 3 per channel per day (never more), from `studio/queue.json`
(`done` = YouTube video ID; empty = still to upload). The calendar is already full:
Packet Secrets 30 Dec -> 13 Jan, nba1o1 30 Dec -> 17 Jan, Just One Tiny Fix 30 Dec -> 13 Jan.
- Do NOT create scheduled Buffer posts for Shorts: they would be a 4th post that day. Do not publish old Buffer drafts:
  almost all of them are already scheduled in Studio (double upload).
- Until 2027-01-08 Short production is paused (Kutay: usage goes to long videos). Night studio: skip the ahead-buffer step (no new
  Shorts); spend the run on improving longform/engine scenes (scenes.js, music.py), tested on a finished v2 episode with `prev`.
- A new Short: render, QA and commit it as usual, then list it under "New Shorts for Studio" below. The Studio session
  uploads it after the current calendar ends.
- Daily runs: Buffer now looks empty, so do NOT take the target day from Buffer. Target date = the first date after the
  channel's newest existing episode folder. NEVER overwrite an existing episode folder: many are still waiting for upload.
- Studio session: fetch video files from commit 75949b3bfb90d579c9cb56f834530fa43e53d351 (pinned), only queue.json from the newest commit.
- Times (TR): packet 20:30, 23:00, 01:30 - jotf 16:00, 20:15, 01:15 - nba 13:00, 18:30, 22:30.
- Before choosing a topic, check the titles in studio/queue.json as well: they are all used.

### New Shorts for Studio
(format: `- <channel> · <episode id> · <title> · <path to mp4 in repo>`)

## Posting windows (Europe/Belgrade time). Pick ONE random minute inside each window, different every day.
Keep ≥ 3 h between a channel's posts; never reuse yesterday's exact minutes.

| Channel | Audience | Window 1 | Window 2 | Window 3 |
|---|---|---|---|---|
| Packet Secrets | US/global tech (ET = Belgrade − 6 h) | — (dropped 2026-12-15, Kutay) | 18:10–19:50 (ET lunch) | 22:10–23:50 (ET after work) |
| Just One Tiny Fix | US office workers | 13:00–14:20 (ET commute) | 17:40–19:00 (ET lunch break) | 23:00–00:40 (ET after work) |
| nba1o1 | Turkey (TR = Belgrade + 2 h) | 10:20–11:40 (TR lunch) | 16:00–17:30 (TR after school/work) | 19:20–20:50 (TR evening, before games) |

If a window is already in the past when the run finishes, use the next window (same day or next free day).
Every 7 days look at the channel's post metrics in Buffer (get_aggregated_post_metrics / list_posts with includeMetrics)
and shift the windows ±1 h toward the slots that got the most views; note the change at the bottom of this file.

## Titles (Shorts)
- ≤ 50 characters, main keyword in the first 3 words, written for search AND curiosity
  (e.g. "Why Your Wi-Fi Is Slow (It's Not Your ISP)", "Hücumda 3 Saniye Kuralı Neden Var?").
- Patterns that work: "Why/How … ", "… Explained in N Seconds" (only if true), "You've Been Doing X Wrong", "The Real Reason …", a number.
- Never promise what the video doesn't deliver, no ALL CAPS, max 1 emoji, no fake urgency.
- Use the 1 allowed vidIQ call per run to check demand for the day's best topic keyword (keyword_research, mode research);
  prefer the higher-volume phrasing in the title.
- The first 1.5 seconds of the video must show the payoff/question (the hook). The title and the hook must match.

## Decision 2026-12-15 (Kutay, weekly review)
- Packet Secrets posts ONLY in the evening/night windows (W2 18:10–19:50, W3 22:10–23:50 Belgrade). Week 1: ~15:00
  posts got 37–152 views, ~23:00 posts 310–510. Make 3 Shorts, schedule the best 2 in W2 + W3, save the 3rd as a
  reserve draft. Do not use the old W1 even when a slot is free.

## Change log
**Night studio:** a separate night task keeps each channel 1–2 days ahead and works through /IMPROVEMENTS.md.

## Buffer posting cap — MUST follow (added 2026-12-10 after two failed posts)
Buffer (free plan) refuses a YouTube post if the channel already has 3 posts in the previous 24 hours (rolling, not
per calendar day). Error: "The daily posting limit for this channel has been reached!". Failed posts are NOT retried.
Rule for every new post: list the channel's sent + scheduled posts; the new dueAt must be at least 24 h 15 min after
the channel's post that is 2 places earlier (was 3 until 2026-12-13, see update below) (use its sentAt if sent, else its dueAt; 24 h 10 min for Packet Secrets and
nba1o1), and every later scheduled post
must still satisfy the same rule. Pick the random minute inside the window but never earlier than that limit; if the
limit falls after the window end, use limit + a few minutes anyway (slots may drift later — the daily review watches
the drift and reports if a slot leaves its window by more than 60 min).
Reserve videos (made but failed on the cap; kept as Buffer drafts): nba 2026-12-10-01 "24 Saniye Kuralı",
packet 2026-12-10-01 "Router vs Modem". Use one when a nightly run for that channel fails, instead of leaving a gap.

### Channel priority under the cap (Kutay, 2026-12-10)
- Packet Secrets and nba1o1 must NEVER have a gap: always 3 posts per day. Let their slots drift later (≈10 min/day)
  instead of skipping; their windows may stretch by up to +2 h 30 min. Never use a "2-video reset day" on them.
- Just One Tiny Fix absorbs all gaps: when its slots drift > 60 min past a window, give JOTF a 2-video day to reset.
- nba1o1 weekly review video (Monday 22:00 TR): it counts toward the cap. On that day the nba1o1 daily task schedules
  only 2 Shorts and the weekly video is the 3rd post (still 3 posts that day — no gap). Use the reserve video only
  if a nightly run fails.
- If Packet/nba drift would exceed +2 h 30 min, report it to Kutay in the daily review (a paid Buffer plan or a
  one-time reset is then needed).

### Update 2026-12-11
On 11 Dec the morning post of every channel failed with the cap error although each channel had only 2 posts in the
previous 24 h — the free-plan cap now behaves like 2 posts per rolling 24 h (Buffer's docs say "Free plan: 2 posts
per day"). Keep producing and scheduling 3 per day anyway (a refused post costs nothing), but the daily review must
move every refused post to Buffer drafts (reserve) and list it in its report. Reserve list grows in Buffer drafts.
When Kutay moves Buffer to a paid plan, publish reserves into free slots and delete this update.

### Update 2026-12-13 (Packet daily run)
Buffer now refuses at scheduling time: "You have already scheduled the maximum number of posts YouTube allows in a
day (2)". A 3rd post for the same calendar day cannot even be created — save it as a Buffer draft (reserve) instead.
Found on 13 Dec: the 2026-12-13 Packet videos (made 12-12) had never been put into Buffer; this run scheduled
MAC (14:47) + DHCP (20:09) for 12-13, saved DDoS 12-13-03 as a reserve draft, then made the 12-14 Shorts.
Until Kutay upgrades Buffer or decides on 2 Shorts/day, each day's 3rd Short becomes a reserve draft.

### Update 2026-12-13 (Just One Tiny Fix daily run)
The JOTF 2026-12-13 Shorts had been saved only as Buffer drafts (never scheduled). This run scheduled 12-13-01
"Forgot the Attachment" at 12-13 19:33 and 12-13-02 "The Printer Knows" at 12-14 00:51 (both after the 2-per-24 h
limit from the 12-12 posts), and kept 12-13-03 "Fell Asleep in a Meeting" as a reserve draft. The 2026-12-14 JOTF
Shorts (01 Performance Review, 02 Per My Last Email, 03 Birthday Card) are made and saved as Buffer DRAFTS with their
planned times (01 → 12-14 19:49, 02 → 12-15 01:07; 03 reserve): the org's free plan holds at most 10 scheduled posts
and the nba1o1 run still needs its 2 slots tonight. The next JOTF run must schedule the 12-14 drafts first (once the
12-13 posts have been sent) instead of making new 12-14 episodes. JOTF slots now run ~20-50 min past windows 2 and 3;
window 1 (13:00-14:20) is unreachable under 2 posts / 24 h until a reset day.

### Update 2026-12-13 (nba1o1 daily run)
nba1o1 2026-12-14: 01 "Mehmet Okur" scheduled 11:59 and 02 "Takım Faulü" 17:52 (both just after the 24 h 10 min limit
from the 12-13 posts at 11:47 / 17:38, i.e. +19 and +22 min past windows 1-2). 03 "Draft Lotarisi" saved as a reserve
draft. 12-14 is Monday: the weekly review video (20:00 Belgrade) would be a 3rd YouTube post that day, which Buffer
now refuses (max 2/day) and the org is at its 10 scheduled-post cap. The weekly task must swap it with 02 (move 02 to
drafts) or move to Tuesday; Kutay to decide.

### Update 2026-12-13 (daily review) — the cap rule above is now "2 places earlier"
Both 12-13 morning posts failed again (Packet 12-13-01 MAC 14:47, nba1o1 12-13-01 Lakers 11:47: "daily posting limit
reached") because they were scheduled with the old "3 places earlier" formula: each channel already had 2 sends in the
previous 24 h. Rule from now on, for every channel: a new post's dueAt must be ≥ 24 h 10 min (JOTF 24 h 15 min) after the
channel's SENT-or-scheduled post that is **2** places earlier (ignore posts with status error/draft). Check every
later scheduled post against the same rule. A daily run that cannot meet it in a window uses the next window.

### Update 2026-12-15 (Packet daily run, Mon 12-14 01:15)
- Weekly window review (Buffer metrics 12-08..12-13, avg views): W1 ~15:00 = 428 (n=2), W2 ~19:00 = 229 (n=5),
  W3 ~23:00 = 359 (n=5). Older posts have had more days to collect views and topic mix dominates; no clear window
  effect -> Packet windows UNCHANGED. Re-check next Monday.
- 2026-12-15: 01 "IPv4 vs IPv6" 15:44 (limit 15:32 from 12-14 15:22) and 02 "Quantum Computer vs Encryption" 20:37
  (limit 20:33 from 12-14 20:23; +47 min past window 2). 03 "Data Centers" saved as reserve draft (max 2/day).

### Update 2026-12-14 (Just One Tiny Fix daily run, Mon 02:25)
- Scheduled the 12-14 drafts: 01 "Performance Review" 12-14 19:49 and 02 "Per My Last Email" 12-15 01:07 (both meet
  the 24 h 15 min rule from the 12-13 sends at 19:33 / 00:51). 12-14-03 "Birthday Card" stays a reserve draft.
- Made the 2026-12-15 Shorts and saved them as Buffer DRAFTS with planned times (org cap: 8/10 scheduled after this run,
  and nba1o1 still needs 2 slots tonight): 01 "Out of Office... and Nobody Is Covering" -> 12-15 20:11,
  02 "We're a Family Here Backfired on My Boss" -> 12-16 01:26; 03 "Coffee Machine Fixed, Productivity Got Worse" =
  reserve. The next JOTF run must schedule these 2 drafts first (after the 12-14 posts are sent), not remake 12-15.
- Weekly JOTF window review (Buffer metrics 12-09..12-13, avg views): W1 ~13:45 = 1079 (n=2), W2 ~18:40 = 831 (n=5),
  W3 ~00:00 = 717 (n=4, excluding the 12-14 00:51 post that was only 30 min old). Spread is driven by topic, not
  slot; W1 looks best but is unreachable under 2 posts / 24 h. Windows UNCHANGED.
- Drift: JOTF window-2 slot is now 20:11 (+71 min past 19:00) and window-3 slot 01:26 (+46 min past 00:40). Window 2 is
  over the 60-min threshold -> a JOTF reset day (skip one slot) is due; the daily review should decide when.

### Update 2026-12-14 (nba1o1 daily run, Mon 04:30)
- 2026-12-15: 01 "Michael Jordan: 6 Finalde 6 Final MVP" 16:34 (window 2) and 02 "8 Saniye Kuralı: Sayaç Ne Zaman
  Sıfırlanır?" 19:46 (window 3). Window 1 was unreachable (limit 12:09 from 12-14 11:59), so per the "use the next
  window" rule both slots moved one window later instead of drifting past window ends; this also clears the nba drift.
  Next run: 01 ≥ 12-16 16:44, 02 ≥ 12-16 19:56 (both still inside windows 2-3). 03 "Play-In Nedir?" = reserve draft.
- Weekly nba window review (Buffer views, posts 12-09..12-13): W1 ~11:13 = 1066 (n=1), W2 ~16:40-17:40 = 999 (n=5,
  incl. 513 for a 40 s Short), W3 ~20:00-20:46 = 1167 (n=4). Length/topic explain most of the spread; no clear window
  effect -> nba windows UNCHANGED. With 2 posts/day, windows 2+3 are now the working slots. Re-check next Monday.
- No weekly review video was scheduled for Mon 12-14 (nba had 2 posts that day already).

### Update 2026-12-15 (Packet daily run, Tue 12-15 01:13)
- Target day 2026-12-16 (12-15 already had 2 Packet posts). Window 1 unreachable (limit 15:54 from 12-15 15:44 > 15:50),
  so per "use the next window" both slots moved one window later (clears the Packet drift, like nba on 12-14):
  01 "Switch vs Router: Which One Moves Your Packet?" 18:52 (W2; limit 15:54) and
  03 "Man in the Middle Attack: What Can It See?" 22:38 (W3; limit 20:47 from 12-15 20:37).
  02 "What Is a CDN? Why Netflix Loads So Fast" = reserve draft (max 2/day). Next run: ≥ 12-17 19:02 and ≥ 22:48.
- Not Monday: no weekly window review.

### Update 2026-12-15 (Just One Tiny Fix daily run, Tue 12-15 02:25)
- Scheduled the 12-15 drafts as planned: 01 "Out of Office... and Nobody Is Covering" 12-15 20:11 and 02 "We're a Family
  Here Backfired on My Boss" 12-16 01:26 (limits 20:04 / 01:22 from the 12-14 sends). 12-15-03 "Coffee Machine" stays a reserve draft.
- Made the 2026-12-16 Shorts. JOTF reset (drift was +71 min on W2): W2 of 12-16 is unreachable (limit 20:26), so per
  "use the next window" both slots move one window later and land back inside windows:
  01 "Wi-Fi Dropped Right When My Boss Said "Raise"" -> 12-16 23:37 (W3; limit 20:26 from 12-15 20:11),
  03 "Who Keeps Eating My Lunch? (Office Fridge Cam)" -> 12-17 13:52 (W1; limit 12-17 01:41 from 12-16 01:26).
  02 "7:30 AM Meeting Invite, No Agenda (We Panicked)" = reserve draft (max 2 per calendar day).
  01 and 03 are saved as Buffer DRAFTS with these planned times (org cap: 8/10 scheduled after this run, and nba1o1
  still needs 2 slots tonight). The next JOTF run must schedule them first (after the 12-15 posts are sent).
  Next JOTF limits after that: >= 12-17 23:52 and >= 12-18 14:07.
- Not Monday: no weekly window review.

### Update 2026-12-15 (nba1o1 daily run, Tue 12-15 04:15)
- 2026-12-16: 01 "Hücum Faulü mü, Savunma Faulü mü? Farkı Bu Yay" 17:07 (W2; limit 16:44 from 12-15 16:34) and
  03 "Bill Russell: 13 Sezonda 11 Şampiyonluk" 20:14 (W3; limit 19:56 from 12-15 19:46).
  02 "NBA Maaş Tavanı Nedir?" = reserve draft (max 2/day). Next run: ≥ 12-17 17:17 and ≥ 20:24 (both still in windows).
- Org is at 10/10 scheduled posts until the first 12-15 post goes out (15:44).
- Buffer create_post now takes video assets by id: call upload_asset with the raw URL first, then attach {video: {id}}.
- Not Monday: no weekly window review.


### Observation 2026-12-15 (daily review): the cap now looks like 1 post per rolling 24 h
Log entry only: windows, the cap rule and Buffer posts were NOT changed. Three posts failed today with "daily posting limit
reached" although each channel had only 1 send in the previous 24 h (the 2-per-24 h rule was met):
Packet 12-15-01 IPv4 vs IPv6 (15:44), nba1o1 12-15-01 Jordan (16:34), JOTF 12-15-01 Out of Office (20:11).
nba1o1 12-15-02 (19:46) was sent; that channel had 0 sends in the previous 24 h. Last time 2 in 24 h worked: JOTF 12-15 01:07.
If this holds, the earlier slot of each day fails and the later one goes out; on 12-16 that would hit nba1o1 17:07 and
Packet 18:52. The three failed posts are still in Buffer with status error, videos are fine. Kutay to decide: paid plan or 1 a day.

### Update 2026-12-16 (Packet daily run, Wed 12-16 01:22): Buffer now says max 1 YouTube post per day
- Target day 2026-12-17. 02 "Two-Factor Authentication: Why SMS Is Weakest" scheduled 19:14 (W2; 24 h 22 min after 12-16 18:52).
- 01 "Router Reset vs Restart: Why Rebooting Works" was planned for 23:06 (W3), but Buffer refused it at scheduling time:
  "You have already scheduled the maximum number of posts YouTube allows in a day (1)". Saved as a Buffer draft instead.
  This confirms the 2026-12-15 observation (1 post per day, it was 2 until 12-14).
- 03 "Traceroute Explained: Every Stop to a Website" = reserve draft, as planned.
- The 12-16 posts (18:52 and 22:38) were scheduled before this limit and were NOT changed; the 22:38 one will probably be refused.
- Windows, the cap rule and the number of Shorts per day were NOT changed: Kutay to decide (paid plan, or 1 Short a day
  fed from the reserve drafts). Next run: >= 12-18 19:24 under the 24 h 10 min margin.
- Not Monday: no weekly window review.

### Update 2026-12-16 (Just One Tiny Fix daily run, Wed 12-16 02:24)
- 12-16 drafts: 03 "Who Keeps Eating My Lunch?" scheduled 12-17 13:52 as planned. 01 "Wi-Fi Dropped..." was refused for
  12-16 23:37 ("maximum number of posts YouTube allows in a day (1)"; the channel already posted 12-16 01:26), so it stays
  a draft (reserve). No further JOTF post on 12-16.
- Target day 2026-12-18 (first day without a post): 01 "The Office Plant Everyone Secretly Replaced" scheduled 14:13
  (W1; 24 h 21 min after 12-17 13:52). 02 "We Both Said "On It"" and 03 "Paperless Office Memo" = reserve drafts (max 1/day).
- JOTF now has 10 reserve drafts in Buffer (incl. 12-15-01, which failed on the cap).
- Next JOTF run: >= 12-19 14:28 under the 24 h 15 min margin (8 min past W1) or W2.
- Windows, the cap rule and Shorts per day NOT changed: Kutay to decide. Not Monday: no weekly window review.

### Update 2026-12-16 (nba1o1 daily run, Wed 12-16 04:16)
- Target day 2026-12-17: 01 "Basketbol Topu Neden Turuncu? 1958'de Değişti" scheduled 20:33 (W3; 24 h 19 min after 12-16 20:14).
- 02 "Hakeem Olajuwon: Futbol Kalecisinden MVP'ye" was planned for 17:24 (W2); Buffer refused it at scheduling time
  ("maximum number of posts YouTube allows in a day (1)"), so it is a reserve draft. 03 "NBA'de Uzatma Kaç Dakika?" = reserve draft.
- nba1o1 now has 11 reserve drafts in Buffer (incl. 12-15-01 Jordan, which failed on the cap).
- The 12-16 posts (17:07 and 20:14) were scheduled before this limit and were NOT changed; one of them will probably be refused.
- Next run: >= 12-18 20:43 under the 24 h 10 min margin (still inside W3).
- Windows, the cap rule and Shorts per day NOT changed: Kutay to decide. Not Monday: no weekly window review.

### Update 2026-12-16 (night studio, Wed 12-16 04:50): extra day for Just One Tiny Fix
- Scheduled posts before this run: Packet 3, nba1o1 3, JOTF 2 -> extra day for JOTF, target day 2026-12-19.
- 01 "The Phishing Training Email Looked Like Phishing" scheduled 12-19 18:07 (W2; W1 unreachable, limit 14:28 from
  12-18 14:13). 02 "Boss Is Typing... (40 Minutes Later)" and 03 "A 5-Minute Change That Took 6 Weeks" = reserve drafts
  (max 1 post/day). JOTF now has 12 reserve drafts; org is at 9/10 scheduled posts.
- Next JOTF run: target 12-20, >= 18:22 under the 24 h 15 min margin (still inside W2).

### Observation 2026-12-16 (daily review)
Log entry only: windows, the cap rule and Buffer posts were NOT changed. As predicted, the earlier slot of both channels was refused
("daily posting limit reached"): nba1o1 12-16-01 Hücum/Savunma Faulü (17:07) and Packet 12-16-01 Switch vs Router (18:52).
Both stay in Buffer with status error; the video files are fine. Reserve now: 34 drafts (Packet 11, nba1o1 11, JOTF 12) + these 2.
Every channel posts 1 per day while 3 are made. From 12-17 on each channel has at most 1 scheduled post per day.

### Update 2026-12-17 (Packet daily run, Thu 12-17 01:13)
- Target day 2026-12-18. 01 "Wi-Fi Connected but No Internet? Check This" scheduled 19:37 (W2; 24 h 23 min after 12-17 19:14).
  vidIQ: "wifi connected but no internet" ~56k searches/month, so it got the one available slot.
- 02 "Why Video Calls Lag on Fast Internet" was planned for 22:53 (W3); Buffer refused it at scheduling time ("maximum number
  of posts YouTube allows in a day (1)"), so it is a reserve draft. 03 "Change DNS to 1.1.1.1: What Really Changes" = reserve draft.
- 03's end card teases "Can the Wi-Fi owner see your history?" (next in the backlog): make that one before publishing 03.
- Next run: >= 12-19 19:47 under the 24 h 10 min margin (end of W2).
- Windows, the cap rule and Shorts per day NOT changed: Kutay to decide. Not Monday: no weekly window review.

### Update 2026-12-17 (Just One Tiny Fix daily run, Thu 12-17 02:24)
- Target day 2026-12-20 (12-17, 12-18 and 12-19 already have a JOTF post). 03 "Let's Circle Back" scheduled 18:52
  (W2; 24 h 45 min after 12-19 18:07).
- 01 "Badge Denied: I'm a Visitor at My Own Job" was planned for 23:21 (W3); Buffer refused it at scheduling time ("maximum
  number of posts YouTube allows in a day (1)"), so it is a reserve draft. 02 "I Closed 40 Tabs by Accident" = reserve draft.
- JOTF now has 14 reserve drafts in Buffer. Next JOTF run: >= 12-21 19:07 under the 24 h 15 min margin (7 min past W2) or W3.
- Windows, the cap rule and Shorts per day NOT changed: Kutay to decide. Not Monday: no weekly window review.


### Update 2026-12-17 (nba1o1 daily run, Thu 12-17 04:15)
- Target day 2026-12-18: 01 "Kobe 81 Sayı Attı, Takımı 18 Sayı Gerideydi" scheduled 20:46 (W3; 24 h 13 min after 12-17 20:33).
  vidIQ: "kobe 81" ~53k searches/month, 18% from Turkey, so it got the one available slot.
- 02 "Pota Neden 3,05 Metre? Sebebi Bir Balkon" was planned for 16:38 (W2); Buffer refused it at scheduling time ("maximum
  number of posts YouTube allows in a day (1)"), so it is a reserve draft. 03 "Teknik Faul Nedir?" = reserve draft.
- Next run: >= 12-19 20:56 under the 24 h 10 min margin (6 min past W3).
- Windows, the cap rule and Shorts per day NOT changed: Kutay to decide. Not Monday: no weekly window review.

### Update 2026-12-17 (night studio, Thu 12-17 05:10): extra day for Packet Secrets
- Scheduled posts before this run: Packet 2, nba1o1 2, JOTF 4 -> extra day for Packet (tie with nba; weakest channel), target day 2026-12-19.
- 01 "Can the Wi-Fi Owner See Your Browsing History?" scheduled 12-19 19:49 (W2; 24 h 12 min after 12-18 19:37).
  02 "Hotel Wi-Fi Login Page Not Showing? Do This" and 03 "Port Forwarding: Who Can Reach Your Camera?" = reserve drafts
  (max 1 post/day). Org is at 9/10 scheduled posts.
- vidIQ: "can wifi owner see my history" and its variants all < 750 searches/month; chosen for the topic, not for search volume.
- Draft 12-18-03 (Change DNS) ends with "Coming up: can the Wi-Fi owner see your history?". That Short is now public on 12-19:
  change that end card and re-render before publishing the draft later.
- Next Packet run: target 12-20, >= 19:59 under the 24 h 10 min margin (9 min past W2) or W3.
- Windows, the cap rule and Shorts per day NOT changed: Kutay to decide.

### Observation 2026-12-17 (daily review)
Log entry only: windows, the cap rule and Buffer posts were NOT changed. Packet 12-17-02 (Two-Factor Authentication, 19:14) was refused
("daily posting limit reached"): the last Packet post went out on 12-16 at 22:38, only 20 h 36 min earlier. So the limit counts a
rolling 24 h, not the calendar day, and Packet has no new Short on 12-17. The post stays in Buffer with status error; the video file is fine.
It was a leftover of the old two-a-day plan. All posts now scheduled (12-17 20:33 to 12-20 18:52) are more than 24 h after the
previous post of the same channel.
When planning, count the 24 h margin from the LATEST post scheduled the day before, even if that one looks likely to be refused.

### Update 2026-12-18 (Packet daily run, Fri 12-18 01:13)
- Target day 2026-12-20 (12-18 and 12-19 already have a Packet post). W2 unreachable (limit 19:59 from 12-19 19:49, W2 ends 19:50),
  so per "use the next window" the slot moves to W3: 01 "Subnet Mask Explained: What 255.255.255.0 Means" 22:41 (W3).
- 02 "WPA2 vs WPA3: Can Your Wi-Fi Password Be Cracked?" and 03 "ARP Explained: How Your Phone Finds Your Router" = reserve
  drafts (max 1 post/day). Picked subnet mask for the slot: home-device framing and a classic search keyword; WPA is a threat topic.
- vidIQ: no credits left (call refused, nothing charged), so no keyword check this run.
- No "From the field" case fitted today's three topics (unused cases are controller/AAA/SNMP/TLS); next run should use one.
- Next Packet run: target 12-21, >= 22:51 under the 24 h 10 min margin (inside W3).
- Windows, the cap rule and Shorts per day NOT changed: Kutay to decide. Not Monday: no weekly window review.

### Update 2026-12-18 (Just One Tiny Fix daily run, Fri 12-18 02:24)
- Target day 2026-12-21 (12-18, 12-19 and 12-20 already have a JOTF post). W2 unreachable (limit 19:07 from 12-20 18:52, W2 ends 19:00),
  so per "use the next window" the slot moves to W3: 02 "AI Meeting Notes Wrote Down What We Muttered" 23:26 (W3).
- 01 "My Temporary Fix Just Turned 5 Years Old" and 03 "One Quick Favor Took My Whole Week" = reserve drafts (max 1 post/day).
  JOTF now has 16 reserve drafts in Buffer.
- vidIQ: no credits left (call refused, nothing charged), so no keyword check this run.
- Next JOTF run: target 12-22, >= 23:41 under the 24 h 15 min margin (inside W3).
- Windows, the cap rule and Shorts per day NOT changed: Kutay to decide. Not Monday: no weekly window review.

### Update 2026-12-18 (nba1o1 daily run, Fri 12-18 03:37)
- Target day 2026-12-19 (12-18 already has the Kobe post at 20:46). 01 "Shai Gilgeous-Alexander: Tek Sezonda 4 Zirve" scheduled
  12-19 20:58 (W3 ends 20:50; limit 20:56 = 24 h 10 min after 12-18 20:46, so +8 min past W3).
- 02 "Savunmada 3 Saniye: Kimseyi Tutmazsan Teknik" and 03 "Üçlük Çizgisi NBA'ye Neden 1979'da Geldi?" = reserve drafts
  (max 1 post/day; W1/W2 of 12-19 are inside 24 h of the 12-18 post). nba1o1 03's end card teases "Clear path faul" (next Kural in backlog).
- Picked SGA for the slot: Oyuncu format performs best (RUNBOOK 12-15) and he is a current star.
- vidIQ: no credits left (call refused, nothing charged), so no keyword check this run.
- Risk for Daily review: the weekly analysis video went out on nba1o1 at 12-18 01:33 (posted directly on YouTube, Buffer
  shows it as sent "via network"). If Buffer counts it toward the rolling 24 h cap, the Kobe post at 12-18 20:46 (19 h later)
  may be refused. Not changed by this run.
- Next run: target 12-20, >= 21:08 under the 24 h 10 min margin (18 min past W3).
- Windows, the cap rule and Shorts per day NOT changed: Kutay to decide. Not Monday: no weekly window review.

### Update 2026-12-18 (night studio, Fri 12-18 05:45): extra day for nba1o1 — saved as DRAFTS (org cap)
- Scheduled posts before this run: JOTF 4, Packet 3, nba1o1 2 -> extra day for nba1o1, target day 2026-12-20 (first day without an nba post).
- Org already had 9/10 scheduled posts ("never queue more than 9"), so all three are Buffer DRAFTS, not scheduled:
  01 "Giannis: Sokakta Gözlük Sattı, Finalde 50 Attı" -> planned 12-20 21:13 (W3 ends 20:50; limit 21:08 = 24 h 10 min after 12-19 20:58;
  W1/W2 of 12-20 are inside 24 h of the 12-19 post). The draft already carries this dueAt.
  02 "Smaç Neden 9 Sezon Yasaktı? Lew Alcindor Kuralı" and 03 "Clear Path Faul: Neden 2 Atış Artı Top?" = reserve drafts (max 1 post/day).
- The next nba1o1 daily run (12-19 03:36) must schedule draft 01 for 12-20 21:13 FIRST (the 12-18 posts will have gone out by then,
  freeing org slots) and then target 12-21 (>= 21:23 under the 24 h 10 min margin).
- vidIQ: not used (no credits left in earlier runs). Windows, the cap rule and Shorts per day NOT changed.

### Update 2026-12-19 (Packet daily run, Sat 12-19 01:13)
- Target day 2026-12-21 (12-19 and 12-20 already have a Packet post). W2 unreachable (limit 22:51 = 24 h 10 min after 12-20 22:41),
  so the slot is W3: 01 "DNS Server Not Responding? What It Really Means" 23:14.
- 02 "Ethernet vs Wi-Fi for Gaming: It's Not Speed" and 03 "Router Login Says Not Secure? Here's Why" = reserve drafts (max 1 post/day).
  03 uses field case gui-tls-error (told generally, marked used). Picked from the practical backlog items, skipping BGP/API/VLAN
  (RUNBOOK topic weighting: at least 2 of 3 practical).
- vidIQ: the one call was refused (0 credits; the daily credits were unclaimed, but claiming would have been a 2nd call). No keyword check.
- Next Packet run: target 12-22, >= 23:24 under the 24 h 10 min margin (inside W3).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-19 (Just One Tiny Fix daily run, Sat 12-19 02:24)
- Target day 2026-12-22 (12-19, 12-20 and 12-21 already have a JOTF post). W1/W2 of 12-22 are inside 24 h of 12-21 23:26, so the slot is W3:
  03 "Reply-All Storm? I Ended It in 6 Words" 23:53 (limit 23:41 = 24 h 15 min after 12-21 23:26).
- 01 "Emergency Meeting About Too Many Meetings" and 02 "My Calendar Booked Me a Lunch With Myself" = reserve drafts (max 1 post/day).
  Gave the slot to the reply-all Short: the last 6 episodes had several meeting-set sketches. JOTF now has 18 reserve drafts in Buffer.
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Org: 8/10 scheduled posts after this run. Next JOTF run: target 12-23, >= 12-24 00:08 under the 24 h 15 min margin (inside W3, which ends 00:40).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-19 (nba1o1 daily run, Sat 12-19 03:36)
- The night studio asked this run to schedule draft 2026-12-20-01 "Giannis" for 12-20 21:13 first. Auto mode blocked editing
  that existing draft, so it stays a reserve draft (not changed). Per the daily task, the target day is the first day with no
  SCHEDULED nba post = 2026-12-20.
- New Shorts (made in nba/episodes/2026-12-21-0x, because the 2026-12-20-0x ids were taken): 01 "Bam Adebayo 83 Sayı Attı:
  Kobe'nin 81'ini Geçti" scheduled 12-20 21:14 (W3 ends 20:50; limit 21:08 = 24 h 10 min after 12-19 20:58; W1/W2 inside 24 h).
  02 "Lakers Adı Neden Lakers? Cevap Minnesota'da" and 03 "Koç İtirazı: NBA'de Hakem Kararı Nasıl Bozulur?" = reserve drafts
  (max 1 post/day; org now 9/10 scheduled).
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Next run: target 12-21, >= 21:24 under the 24 h 10 min margin (34 min past W3). 12-21 is Monday (weekly video day): check it.
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-20 (Packet daily run, Sun 12-20 01:13)
- Target day 2026-12-22 (12-20 22:41 and 12-21 23:14 already scheduled). W2 unreachable (limit 23:24 = 24 h 10 min after 12-21 23:14),
  so the slot is W3: 02 "Phone Using Mobile Data on Wi-Fi? Here's Why" 23:37.
- 01 "What Happens When You Type a URL? 4 Steps" and 03 "Guest Wi-Fi Network: Can Guests See Your Devices?" = reserve drafts (max 1 post/day).
  Gave the slot to 02: the viewer's own phone framing (RUNBOOK topic weighting). Picked three practical backlog items, skipping BGP/API/VLAN again.
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Org: 7/10 scheduled posts after this run. Next Packet run: target 12-23, >= 23:47 under the 24 h 10 min margin (inside W3, which ends 23:50).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-20 (Just One Tiny Fix daily run, Sun 12-20 02:24)
- Target day 2026-12-23 (12-20 18:52, 12-21 23:26 and 12-22 23:53 already scheduled). W1/W2 of 12-23 are inside 24 h of 12-22 23:53, so the slot is
  W3 (23:00-00:40): 01 "Pizza Party Instead of a Raise? I Countered" 12-24 00:23 (limit 00:08 = 24 h 15 min after 12-22 23:53).
- 02 "Password on a Sticky Note? It Was a Trap" and 03 "Code Review Nitpick: 1 Comment, 312 Replies" = reserve drafts (max 1 post/day).
  Gave the slot to the pizza-party Short: the most widely relatable premise for US office workers. JOTF now has 20 reserve drafts in Buffer.
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Org: 8/10 scheduled posts after this run. Next JOTF run: target 12-24, >= 12-25 00:38 under the 24 h 15 min margin (2 min before W3 ends);
  the run after that falls past W3, so a JOTF reset (skip to the next day's W1 or W2) will be due soon.
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-20 (nba1o1 daily run, Sun 12-20 03:36)
- Target day 2026-12-21 (12-20 already has the Bam Adebayo post at 21:14). New Shorts in nba/episodes/2026-12-22-0x (the 2026-12-21-0x ids were taken).
- 01 "Allen Iverson: 1,83 Boyla 4 Kez Sayı Kralı" scheduled 12-21 21:33 (W3 ends 20:50; limit 21:24 = 24 h 10 min after 12-20 21:14;
  W1/W2 inside 24 h). Drift is now +43 min past W3.
- 02 "Warriors 73-9: En İyi Sezon Neden Kupasız Bitti?" and 03 "Knicks Adı Nereden Geliyor? Sahte Bir Yazardan" = reserve drafts (max 1 post/day).
  Gave the slot to Iverson: Oyuncu format performs best. 02's end card teases the Westbrook/Jokić triple-double Short (next Rekor in backlog).
- Risk: 12-21 is Monday (weekly video day, 20:00 Belgrade). If the weekly task schedules the weekly video at 20:00, it and the Iverson post
  fall in the same 24 h and one of them will be refused (max 1/day). Not changed by this run.
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Org: 9/10 scheduled posts after this run. Next run: target 12-22, >= 21:43 under the 24 h 10 min margin (53 min past W3).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-21 (Packet daily run, Mon 12-21 01:13)
- Target day 2026-12-23 (12-21 23:14 and 12-22 23:37 already scheduled). W2 unreachable (limit 23:47 = 24 h 10 min after 12-22 23:37),
  so the slot is W3: 01 "IP Address Conflict? Two Devices, One Address" 23:48.
- 02 "Why Your Wi-Fi Drops When the Microwave Is On" and 03 "SSH Explained: What Typing Yes Really Trusts" = reserve drafts (max 1 post/day).
  Gave the slot to 01: a home-network error message people search for, with a real lab (arping -D + ARP table flip). Skipped BGP/API/VLAN again (topic weighting).
- vidIQ: not called (0 credits in the last 4 runs). No "From the field" case: only enterprise cases are left (controller/AAA/OIDs, at most 1 a week).
- Weekly Packet window review (Buffer views, posts 12-11..12-20): W2 ~19:37-20:37 = 462, 343, 284, 190, 146, 139 (12-19 19:49: 16 after ~1 day);
  W3 ~22:38-23:41 = 382, 313, 147 (12-20 22:41: 0, metrics lag). Topic and post age explain the spread; no clear window effect -> windows UNCHANGED.
- Org: 7/10 scheduled after this run. Next Packet run: target 12-24, >= 12-24 23:58 under the 24 h 10 min margin (8 min past W3).
- Windows, the cap rule and Shorts per day NOT changed.

### Update 2026-12-21 (Just One Tiny Fix daily run, Mon 12-21 02:24)
- Target day 2026-12-24 (12-21 23:26, 12-22 23:53 and 12-24 00:23 [the 12-23 slot] already scheduled). W1/W2 of 12-24 are inside 24 h of 12-24 00:23,
  so the slot is W3: 01 "Holiday Party Is Optional? Saying Yes Was Worse" 12-25 00:39 (limit 00:38 = 24 h 15 min after 12-24 00:23; W3 ends 00:40).
  Gave the slot to the holiday-party Short: it goes out Dec 24, 18:39 ET.
- 02 "No Bad Ideas in Brainstorms? Except Mine" and 03 "Monday 9 AM vs Friday 4:58 PM Energy" = reserve drafts (max 1 post/day). JOTF now has 22 reserve drafts.
- The backlog premise "laptop restarts before the demo" (and the thermostat one) had already been posted on 12-12; a first 02 was rendered on it and
  replaced before scheduling. Both duplicates are removed from office/topics.json.
- vidIQ: not called (0 credits in the last runs).
- Weekly JOTF window review (Buffer views, sent posts 12-09..12-20): W1 ~13:37-14:13 = 1292, 1271, 1082, 888; W2 ~18:23-19:49 = 1369, 1195, 1103, 1084,
  376, 237, and the two newest 86 (12-19 18:11) and 82 (12-20 18:52); W3 ~23:41-01:26 = 1263, 1254, 1219, 1214, 1194, 549, 7. Topic and post age explain the
  spread; no clear window effect -> windows UNCHANGED. Note for the daily review: the 12-19 and 12-20 posts sit at ~85 views after 1-2 days, against
  ~1,100-1,300 for the earlier posts; worth watching (metrics lag, or reach dropped).
- Org: 8/10 scheduled after this run. Next JOTF run: target 12-25; the limit 12-26 00:54 falls past W3 (ends 00:40), so a JOTF reset is due:
  use W1 or W2 of 12-26 instead of drifting further.
- Windows, the cap rule and Shorts per day NOT changed.

### Update 2026-12-21 (nba1o1 daily run, Mon 12-21 03:36)
- Target day 2026-12-22 (12-21 21:33 Iverson already scheduled). New Shorts in nba/episodes/2026-12-23-0x (the 2026-12-22-0x ids were taken).
- 02 "Jordan Neden 23 Giydi? Bir Gece de 12 Giydi" scheduled 12-22 21:47 (W3 ends 20:50; limit 21:43 = 24 h 10 min after 12-21 21:33;
  W1/W2 inside 24 h). Drift is now +57 min past W3. Gave the slot to Jordan: "Neden?" format + the most-searched name of the three.
- 01 "Dirk Nowitzki: 21 Sezon Tek Takım, 1 Rövanş" and 03 "Flagrant Faul 1 ve 2: Fark Ne? Biri Oyundan Atar" = reserve drafts (max 1 post/day).
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Weekly nba1o1 window review (Buffer views, sent posts 12-11..12-20): W1 ~12:00 = 1053 (n=1); W2 ~17:00-18:00 = 1292, 1096, 1034, 528;
  W3 ~19:46-21:14 = 1288, 1240, 1057, 1006, 989, 981, then 355 (12-19, ~1 day) and 0 (12-20, metrics lag). Topic and post age explain the
  spread; no clear window effect -> windows UNCHANGED. Note for the daily review: the W3 slot keeps drifting (+57 min); a reset to W2 of a
  later day would need a 2-post gap, which Kutay ruled out for nba — still his call.
- Org: 9/10 scheduled after this run. Next run: target 12-23, >= 21:57 under the 24 h 10 min margin (67 min past W3).
- Windows, the cap rule and Shorts per day NOT changed.

### Update 2026-12-21 (night studio, Mon 12-21 ~05:35): extra day for nba1o1 — saved as DRAFTS (org cap)
- Scheduled posts before this run: JOTF 4, Packet 3, nba1o1 2 -> extra day for nba1o1, target day 2026-12-23 (first day without an nba post).
  New Shorts in nba/episodes/2026-12-24-0x (ids follow the daily runs' +1 pattern).
- Org already had 9/10 scheduled posts ("never queue more than 9"), so all three are Buffer DRAFTS, not scheduled:
  02 "Magic Johnson: 20 Yaşında Finalde Pivot Oynadı" -> draft carries dueAt 12-23 21:59 (limit 21:57 = 24 h 10 min after 12-22 21:47; W3 ends 20:50, drift +69 min).
  01 "Dennis Rodman: Lisede 1,68'di, 7 Kez Ribaund Kralı" and 03 "Klay Thompson: 27 Dakikada 14 Üçlük Rekoru" = reserve drafts (max 1 post/day).
- The next nba1o1 daily run (12-22 03:36) should schedule draft 02 (Magic) for 12-23 >= 21:57 instead of making a new 12-23 day, then target 12-24.
  If editing/scheduling the draft is blocked again (as on 12-19), it stays a reserve and the daily run makes its own 12-23 Short.
- vidIQ: not called. Windows, the cap rule and Shorts per day NOT changed.

### Update 2026-12-22 (Packet daily run, Tue 12-22 01:13)
- Target day 2026-12-24 (12-22 23:37 and 12-23 23:48 already scheduled). W2 unreachable (limit 12-24 23:58 = 24 h 10 min after 12-23 23:48, past W3's end 23:50),
  so the slot is limit + 1 min: 03 "Speed Test Fast but Downloads Slow? Here's Why" 12-24 23:59 (+9 min past W3).
- 01 "169.254 IP Address? Why You Have No Internet" and 02 "Private Wi-Fi Address: Your Phone's Random MAC" = reserve drafts (max 1 post/day).
  Gave the slot to the speed-test Short: widest home-internet audience. 01 is also a laptop error message like 12-23-01 (IP conflict), so not back to back.
- Buffer refuses "<" or ">" in a YouTube description ("Invalid post"): write menu paths as "Settings, Wi-Fi, ..." not "Settings > Wi-Fi".
- netem is not available in the run's kernel (tc: "qdisc kind is unknown"); tbf works. Labs needing delay/loss must be told, not shown.
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check. No "From the field" case (only enterprise ones left).
- Org: 7/10 scheduled after this run. Next Packet run: target 12-25; the limit 12-26 00:09 falls on the next calendar day, past W3 -> Packet slot drift
  needs a decision (move to W2 of a later day = one gap day, which Kutay ruled out; or keep drifting past midnight).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-22 (Just One Tiny Fix daily run, Tue 12-22 02:24)
- Target day 2026-12-25 (W3 slots of 12-22, 12-23 and 12-24 already scheduled: 12-22 23:53, 12-24 00:23, 12-25 00:39). The 24 h 15 min limit
  from 12-25 00:39 is 12-26 00:54, past W3's end (00:40), so per the cap rule the slot is limit + 4 min:
  01 "Secret Santa: I Drew My Boss (Got Him a Duck)" 12-26 00:58 (+18 min past W3; goes out Dec 25, 18:58 ET).
  Gave the slot to the Secret Santa Short: seasonal, and Dev wins (the last 6 mostly ended with Dev losing).
- 02 "New Ticket System: File a Ticket to Log In" and 03 "Use It or Lose It Vacation Days (I Lost It)" = reserve drafts (max 1 post/day). JOTF now has 24 reserve drafts.
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Org: 8/10 scheduled after this run. Next JOTF run: target 12-26, limit 12-27 01:13 (+33 min past W3). JOTF drift is still under the 60-min
  reset threshold; the run after next (~+48 min, then +63) will need the reset (skip to W1/W2 of a later day).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-22 (nba1o1 daily run, Tue 12-22 03:36)
- Target day 2026-12-23 (first day without a SCHEDULED nba post; 12-22 21:47 Jordan is the only one). New Shorts in nba/episodes/2026-12-25-0x (12-23/12-24 ids taken).
- 01 "Kareem Abdul-Jabbar: Jordan'dan Fazla MVP Onda" scheduled 12-23 22:01 (limit 21:57 = 24 h 10 min after 12-22 21:47; W3 ends 20:50, drift +71 min,
  past the 60-min mark — Kutay ruled out a gap day for nba, so it keeps drifting; still inside the +2 h 30 min stretch). Gave the slot to Kareem: Oyuncu format
  (best performer), and 12-22 is a Neden? Short, so no two of the same format in a row.
- 02 "Hack-a-Shaq: NBA Bu Faulü Neden Değiştirdi?" and 03 "Grizzlies 152-79: NBA Tarihinin En Büyük Farkı" = reserve drafts (max 1 post/day).
- The night studio's Magic draft (12-24-02, planned 12-23 21:59) was NOT scheduled: the stored daily prompt takes the first day without a scheduled post and
  makes 3 new Shorts for it, so Kareem took 12-23. Magic stays a reserve draft.
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Org: 9/10 scheduled after this run. Next nba run: target 12-24, >= 22:11 (24 h 10 min after 12-23 22:01).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-23 (Packet daily run, Wed 12-23 01:13)
- Target day 2026-12-25 (12-23 23:48 and 12-24 23:59 already scheduled). W2/W3 of 12-25 are inside 24 h 10 min of 12-24 23:59 (limit 12-26 00:09),
  so per the cap rule the slot is limit + 4 min: 02 "Smart Plug Only Works on 2.4 GHz? Here's Why" 12-26 00:13 (+23 min past W3; Dec 25, 18:13 ET).
- 01 "DNS_PROBE_FINISHED_NXDOMAIN? What It Means" and 03 "BGP Explained: How Facebook Vanished for 6 Hours" = reserve drafts (max 1 post/day).
  Gave the slot to the smart plug Short: a device people own (topic weighting); the two newest "settings/error" posts are under watch (views check 12-22).
  03 finally takes BGP from the top of the backlog, told through the 2021 Facebook outage; API and VLAN still skipped (abstract).
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check. No "From the field" case (only enterprise ones left).
- Org: 7/10 scheduled after this run. Next Packet run: target 12-26, limit 12-27 00:23 (+33 min past W3, on the next calendar day). The slot keeps drifting
  ~10 min/day past midnight; it stays inside the +2 h 30 min stretch until ~01:20 (about a week). A reset (one gap day) is Kutay's call.
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-24 (Packet daily run, Thu 12-24 01:13)
- Target day 2026-12-26 (12-24 23:59 and 12-26 00:13 [the 12-25 slot] already scheduled; no calendar slot on 12-25 can meet the 24 h 10 min rule
  from 12-24 23:59 without pushing 12-26 00:13 inside 24 h). Limit 12-27 00:23 = 24 h 10 min after 12-26 00:13, past W3, so the slot is limit + 4 min:
  01 "SOS Only on iPhone? What It Really Means" 12-27 00:27 (+37 min past W3; Dec 26, 18:27 ET).
- 02 "Wi-Fi Slow in One Room? It's Not Your Plan" and 03 "Smart Devices on Their Own Network? Here's Why" = reserve drafts (max 1 post/day).
  Gave the slot to the SOS Short: the viewer's own phone, a status-bar message people search for. Topics: the next 3 practical backlog items,
  skipping API/VLAN/HTTP3 (abstract) and "Weak Security" (2nd threat topic on one day; 03 is the day's one threat topic).
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check. No "From the field" case (only enterprise ones left).
- Org: 7/10 scheduled after this run. Next Packet run: target 12-27, limit 12-28 00:37 (+47 min past W3, next calendar day); drift continues ~10-14 min/day.
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-25 (Packet daily run, Fri 12-25 01:13)
- Target day 2026-12-27 (12-24 23:59 sent; 12-26 00:13 [the 12-25 slot] and 12-27 00:27 [the 12-26 slot] scheduled; no slot on 12-25 can meet the
  24 h 10 min rule). Limit 12-28 00:37 = 24 h 10 min after 12-27 00:27, past W3, so the slot is limit + 5 min:
  01 "How Wi-Fi on a Plane Works (and Why It's Slow)" 12-28 00:42 (+52 min past W3; Dec 27, 18:42 ET).
- 02 "Weak Security on iPhone Wi-Fi? What It Means" and 03 "Router Lights: Which One Means No Internet?" = reserve drafts (max 1 post/day).
  Gave the slot to plane Wi-Fi: holiday return-travel weekend, and "how X carries the internet" (undersea cables 634) is a proven shape.
  Topics: skipped API/VLAN/HTTP3 (abstract), "Connected, secured" (too close to 12-18-01) and Zoom unstable (12-18-02); 3 new practical topics added.
- vidIQ: not called (0 credits in every recent run). No "From the field" case (only enterprise ones left).
- Org: 7/10 scheduled after this run. Next Packet run: target 12-28, limit 12-29 00:52 (+62 min past W3, next calendar day); drift continues.
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-26 (Packet daily run, Sat 12-26 01:13)
- Target day 2026-12-28 (12-26 00:13 [the 12-25 slot] sent; 12-27 00:27 [12-26 slot] and 12-28 00:42 [12-27 slot] scheduled; no calendar slot on 12-26/12-27 can
  meet the 24 h 10 min rule). Limit 12-29 00:52 = 24 h 10 min after 12-28 00:42, past W3, so the slot is limit + 5 min:
  01 "Hotspot Slow on Your Laptop? Here's Why" 12-29 00:57 (+67 min past W3; Dec 28, 18:57 ET).
- 02 "Your Connection Is Not Private: What It Means" and 03 "New Router? Keep Your Wi-Fi Name and Password" = reserve drafts (max 1 post/day).
  Gave the slot to the hotspot Short: phone + laptop (topic weighting), holiday-travel week, real lab (TTL 64 vs 63 through a forwarding phone).
  Topics: skipped API/VLAN/HTTP3 (abstract), "Connected, secured" and NCSI (too close to 12-18-01); 3 new practical topics added (WPS, Wi-Fi QR code, 5G UC icon).
- Lab note: iproute2 is not installed in the run's image; `apt-get install -y iproute2` works and network namespaces are allowed (used for the hotspot lab).
- vidIQ: not called (0 credits in every recent run). No "From the field" case (only enterprise ones left).
- Org: 7/10 scheduled after this run. Next Packet run: target 12-29, limit 12-30 01:07 (+77 min past W3); drift continues and passes the +60 min mark
  for Packet; still inside the +2 h 30 min stretch. Slot vs views evidence is for the Monday 12-28 weekly review (Kutay's call).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-27 (Packet daily run, Sun 12-27 01:13)
- Target day 2026-12-29 (12-27 00:27 [the 12-26 slot] sent; 12-28 00:42 [12-27 slot] and 12-29 00:57 [12-28 slot] scheduled; no slot on 12-27/12-28 meets the
  24 h 10 min rule). Limit 12-30 01:07 = 24 h 10 min after 12-29 00:57, past W3, so the slot is limit + 4 min:
  01 "Phone Location Without GPS? Your Wi-Fi Did It" 12-30 01:11 (+81 min past W3; Dec 29, 19:11 ET).
- 02 "Wi-Fi QR Code: Your Password Is Inside" and 03 "WPS Button on Your Router: Why I Turn It Off" = reserve drafts (max 1 post/day).
  Gave the slot to the location Short: the viewer's own phone, a curiosity question, and not a threat topic (03 is the day's one threat topic).
  Topics: skipped API/VLAN/HTTP3 (abstract), "Connected, secured"/NCSI (close to 12-18-01), Zoom (12-18-02), smart TV (WPA3-only overlaps 12-28-03),
  Forget network (close to 12-28-03), Bluetooth (third 2.4 GHz topic in a week). 3 new practical topics added (Smart Connect, dBm, Airplane mode).
- vidIQ: the one call (keyword_research "tv wont connect to wifi") was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Lab note: `apt-get update` is needed before `apt-get install qrencode zbar-tools` in the run's image.
- Org: 7/10 scheduled after this run. Next Packet run: target 12-30, limit 12-31 01:21 (+91 min past W3). The slot is ~1 h 20 min past W3 and the 12-25
  daily review points at the late slot for the view drop: for the Monday 12-28 weekly review (Kutay's call).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-28 (Packet daily run, Mon 12-28 01:13): slot back inside W2, no gap day
- Packet posts by Belgrade calendar day: 12-28 00:42 (sent), 12-29 00:57, 12-30 01:11 (scheduled). First calendar day with no Packet post: 2026-12-31.
  The 24 h 10 min limit (12-31 01:21) is far before W2 of 12-31, so the post goes INSIDE the window: 01 "Wi-Fi Signal Strength in dBm: Why It's Negative"
  12-31 18:41 (W2 18:10-19:50; 12:41 ET). Every calendar day still has a Packet post (12-30 01:11, 12-31 18:41), so this resets the drift without a gap day.
  Next Packet run: target 01-01, limit 01-01 18:51 (inside W2); drift starts again from W2 (~10 min/day).
- 02 "5G UC Meaning: Why Your Phone Icon Keeps Changing" and 03 "Airplane Mode: What It Really Turns Off" = reserve drafts (max 1 post/day).
  Gave the slot to dBm: "the number on your screen looks wrong" topics pull the most (bits vs bytes 252). 03's teaser points at 01 (already made).
  Topics: the three newest practical backlog items (5G UC, dBm, Airplane mode); skipped API/VLAN/HTTP3 (abstract) and the items that overlap recent Shorts. 2 new topics added.
- Weekly Packet window review (Buffer views, refreshed 12-27 04:16): W2 posts 12-09..12-19 (19:05-20:37) = 311, 482, 139, 343, 465, 288, 147, 233, 238 (avg ~294);
  W3 posts 12-09..12-24 (22:38-23:59) = 635, 533, 313, 385, 147, 56, 94, 41, 125, 252 (avg ~258); past-midnight drift posts 12-26 00:13 = 33, 12-27 00:27 = 16 (young).
  No clear W2-vs-W3 gap inside the windows; the weak posts are the late-W3/after-midnight drift ones (also newer, fewer days to collect views). Windows UNCHANGED;
  the drift fix above is the change. Re-check next Monday: if the 12-31+ W2 posts beat the 12-21..12-30 ones, keep Packet in W2.
- vidIQ: the one call (keyword_research "wifi signal strength dbm") was refused (0 credits; claiming the daily credits would have been a 2nd call).
- Org: 8/10 scheduled after this run. Cap rule and Shorts per day NOT changed.

### Update 2026-12-29 (Packet daily run, Tue 12-29 01:13): BUFFER NOW REFUSES ALL NEW YOUTUBE SCHEDULING ("max ... in a day (0)")
- The 12-29 00:57 post (12-28-01 "Hotspot Slow on Your Laptop? Here's Why") FAILED at send time: "This post would go over this channel's daily posting limit",
  although it was 24 h 15 min after the 12-28 00:42 post (the same gap worked on 12-26/12-27/12-28). So 12-29 has NO Packet post (first gap day).
  It was not retried here: any 12-29 slot is inside 24 h of the scheduled 12-30 01:11 post. Kutay's call (move 12-30 01:11 into 12-30 W2 and re-use the hotspot video, or accept the gap).
- Target day 2027-01-01 (12-30 01:11 and 12-31 18:41 scheduled; no 12-29 slot meets the 24 h 10 min rule). Planned slot 01-01 19:23 (W2; 24 h 42 min after 12-31 18:41,
  wider margin than 24 h 10 min because 24 h 15 min just failed). create_post was REFUSED: "You have already scheduled the maximum number of posts YouTube allows in a day (0)".
  The limit dropped from 2 (12-13 message) to 0. So all three are Buffer DRAFTS: 01 "Wi-Fi Extender Slow? Why It Can Halve Your Speed" (draft 6b32fe89, carries dueAt 01-01 19:23),
  02 "Smart Connect on Your Router: What It Really Does" (draft 6b32fe7f13) and 03 "Bluetooth Earbuds Cutting Out? Check Your Pocket" (draft 6b32fe7f5a) = reserve.
  The 12-30 01:11 and 12-31 18:41 posts may fail the same way at send time: watch them. Needs Kutay: check the Buffer plan / YouTube connection.
- Topics: extender, Smart Connect, Bluetooth (all practical; no threat topic). Skipped "Limit IP Address Tracking": Apple does not document what trackers see instead, so it could not be told exactly.
  5 new practical topics added. New renderer icons `earbuds`, `person`. Lab: iproute2/iperf3 via apt; tc has no matchall/prio/tbf here, use clsact + u32 + htb (+ ifb works).
- vidIQ: not called. Not Monday: no weekly window review. Windows, the cap rule and Shorts per day NOT changed.

### Update 2026-12-23 (Just One Tiny Fix daily run, Wed 12-23 02:24)
- Target day 2026-12-26 (W3 slots of 12-23, 12-24 and 12-25 already scheduled: 12-24 00:23, 12-25 00:39, 12-26 00:58). The 24 h 15 min limit from
  12-26 00:58 is 12-27 01:13, past W3's end (00:40), so per the cap rule the slot is limit + 4 min:
  01 "Out-of-Office Loop: 4,812 Emails by Monday" 12-27 01:17 (+37 min past W3; goes out Dec 26, 19:17 ET).
  Gave the slot to the out-of-office Short: Dec 26 is the peak out-of-office day for US office workers, and Dev wins.
- 02 "Quick Survey: 2 Minutes, 87 Questions" and 03 "My Stapler Keeps Disappearing (Found the Thief)" = reserve drafts (max 1 post/day). JOTF now has 26 reserve drafts.
- vidIQ: not called (0 credits in the last runs). Org: 8/10 scheduled after this run.
- Next JOTF run: target 12-27, limit 12-28 01:32 (+52 min past W3); the run after that crosses the 60-min reset threshold (skip to W1/W2 of a later day).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-24 (Just One Tiny Fix daily run, Thu 12-24 02:24)
- Target day 2026-12-27 (W3 slots of 12-24, 12-25 and 12-26 already scheduled: 12-25 00:39, 12-26 00:58, 12-27 01:17; the 12-24 00:23 post was already sent).
  The 24 h 15 min limit from 12-27 01:17 is 12-28 01:32, past W3's end (00:40), so the slot is limit + 5 min:
  02 "Said I Quit Sugar at Stand-Up. HR Heard I Quit" 12-28 01:37 (+57 min past W3; goes out Dec 27, 19:37 ET).
  Gave the slot to the quit-sugar Short: New Year's resolution week, and the broadest office premise of the three.
- 01 "Commit Said Minor Fix. 4,000 Files Changed" and 03 "Every Ticket Urgent? I Marked Mine Not Urgent" = reserve drafts (max 1 post/day). JOTF now has 28 reserve drafts.
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- faster-whisper: `transcribe(path)` fails with the installed PyAV ("unexpected keyword argument 'metadata_errors'"); decode with ffmpeg to 16 kHz float and pass the array.
- Org: 8/10 scheduled after this run. Next JOTF run: target 12-28, limit 12-29 01:52 (+72 min past W3) -> crosses the 60-min threshold: the JOTF reset is due
  (per "Channel priority under the cap": skip to W1/W2 of 12-29, i.e. 12-28 gets no JOTF post).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-26 (Just One Tiny Fix daily run, Sat 12-26 02:24)
- JOTF posts in Buffer before this run: 12-26 00:58 (sent), 12-27 01:17, 12-28 01:37, 12-29 13:41 (scheduled). First calendar day with no JOTF post: 2026-12-30.
  01 "Password Expired: The New Rules Got Ridiculous" scheduled 12-30 14:09 (W1 13:00-14:20; limit 13:56 = 24 h 15 min after 12-29 13:41). Drift 0.
  Gave the slot to the password Short: the most searchable, universal office pain of the three, and Dev loses (12-29 EOD ends with Dev winning).
- 02 "Coworker Microwaves Fish Every Day. I Fought Back" and 03 "New Office Chair Needs a 40-Page Certification" = reserve drafts (max 1 post/day). JOTF now has 32 reserve drafts.
- Premise-family check (last 14 titles): no thief, survey/meeting, reply-all or out-of-office premise used.
- vidIQ: not called (0 credits in recent runs). Org: 8/10 scheduled after this run.
- Next JOTF run: target 12-31, limit 12-31 14:24 (+4 min past W1) -> use W2 (17:40-19:00) of 12-31.
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-27 (Just One Tiny Fix daily run, Sun 12-27 02:24)
- JOTF posts in Buffer before this run: 12-27 01:17 (sent), 12-28 01:37, 12-29 13:41, 12-30 14:09 (scheduled). First calendar day with no JOTF post: 2026-12-31.
  01 "Use It or Lose It PTO: 14 Days Left on Dec 31" scheduled 12-31 18:17 (W2 17:40-19:00; W1 unreachable: limit 14:24 = 24 h 15 min after 12-30 14:09). Drift 0.
  Gave the slot to the PTO Short: it goes out on Dec 31 itself (use-it-or-lose-it deadline day), pay/perks premise, and the boss wins (12-30 ends with Dev losing to a username, 12-29 with Dev winning).
- 02 "Office Kettle Sign-Up Sheet: Next Slot Is June" and 03 "Boss on Speakerphone in the Quiet Zone" = reserve drafts (max 1 post/day). JOTF now has 34 reserve drafts.
- Premise-family check (last 14 titles): no thief, survey/meeting, reply-all or out-of-office premise used. All 3 are non-tech (perks / office rules / bosses).
- vidIQ: the one call (keyword_research "use it or lose it pto") was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- faster-whisper was not installed in this image: installed it (pip) before the watch loop.
- Org: 8/10 scheduled after this run. Next JOTF run: target 01-01, limit 01-01 18:32 (inside W2).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-28 (Just One Tiny Fix daily run, Mon 12-28 02:24)
- JOTF posts in Buffer before this run: 12-28 01:37 (sent), 12-29 13:41, 12-30 14:09, 12-31 18:17 (scheduled). First calendar day with no JOTF post: 2027-01-01.
  01 "New Year's Resolution: Daily One-on-Ones" scheduled 01-01 18:44 (W2 17:40-19:00; limit 18:32 = 24 h 15 min after 12-31 18:17). Drift 0.
  Gave the slot to the resolution Short: it goes out on New Year's Day, boss/meetings premise, and Dev wins (12-31 ends with the boss winning).
- 02 "Second Monitor Approved... It's 6 Inches Wide" and 03 "Hot Desking: Someone Always Beats Me to My Desk" = reserve drafts (max 1 post/day). JOTF now has 36 reserve drafts.
- Premise-family check (last 14 titles): no thief, survey/meeting overload, reply-all or out-of-office premise used. All 3 are non-tech (meetings/bosses, perks, office rules).
- vidIQ: the one call (keyword_research "new year's resolution") was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- faster-whisper was not installed again: installed it; its PyAV decoder failed (metadata_errors), so audio was decoded with ffmpeg and passed as an array.
- Weekly JOTF window review (Buffer views, sent posts 12-09..12-27): W1 ~13:52-14:13 = 1294, 1086, 888 (avg ~1090, n=3); W2 ~18:11-19:49 = 1369, 1195, 1103,
  1089, 891, 378, 237, 106 (avg ~800, n=8); W3 ~23:26-01:37 = 1265, 1255, 1220, 1214, 1195, 1125, 980, 550, 544, 245, 215, 187, 7 (avg ~770, n=13, the 12-26/12-27
  posts are only 1-2 days old). The spread inside each window (106-1369) is driven by the premise (IT/tech low, pay/perks high), not the hour; W1 looks best but n=3.
  No clear window effect -> windows NOT changed. Re-check next Monday when the 12-29/12-30 W1 posts have a week of views.
- Org: 8/10 scheduled after this run. Next JOTF run: target 01-02, limit 01-02 18:59 (24 h 15 min after 01-01 18:44; inside W2, ends 19:00).
- The cap rule and Shorts per day NOT changed.

### Update 2026-12-29 (Just One Tiny Fix daily run, Tue 12-29 02:24): BUFFER REFUSED THE JOTF SLOT TOO ("max ... in a day (0)")
- JOTF posts in Buffer before this run: 12-29 13:41, 12-30 14:09, 12-31 18:17, 01-01 18:44 (scheduled). First calendar day with no JOTF post: 2027-01-02.
  Planned slot: 01 "Payday on a Holiday: Early Pay Came a Day Late" 01-02 23:27 (W3 23:00-00:40; 28 h 43 min after 01-01 18:44, wider than 24 h 15 min
  because the Packet 24 h 15 min post failed at send time on 12-29). create_post was REFUSED: "You have already scheduled the maximum number of posts
  YouTube allows in a day (0)" (same as the Packet run at 01:13). Saved as a Buffer DRAFT carrying dueAt 01-02 23:27 (draft 6b330dea7cf4).
  Gave the slot to the payday Short: pay premise (best performer), goes out right after the Jan 1 holiday, coworker wins (01-01 ends with Dev winning).
- 02 "Office Step Challenge: I Won. Big Mistake" (draft 6b330dea58dd) and 03 "Office Fridge Clean-Out: No Label, It Goes" (draft 6b330deb5a6a) = reserve drafts.
  JOTF now has 38 reserve drafts (+ the payday draft).
- The 4 already-scheduled JOTF posts (12-29 13:41 ... 01-01 18:44) may fail at send time like Packet 12-29 00:57: watch them. Needs Kutay: check the Buffer plan /
  YouTube connection; once Buffer accepts YouTube posts again, schedule draft 6b330dea7cf4 (payday) for 01-02 W2/W3.
- Premise-family check (last 14 titles): no thief, survey/meeting overload, reply-all or out-of-office premise. All 3 non-tech (pay, perks/wellness, office rules).
  4 new premises added to office/topics.json (15 in the backlog).
- vidIQ: the one call (keyword_research "payday holiday") was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- faster-whisper was not installed again: installed it (pip); audio decoded with ffmpeg and passed as an array.
- Org: 7/10 scheduled (unchanged). Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-23 (nba1o1 daily run, Wed 12-23 03:37)
- Target day 2026-12-24 (12-23 22:01 Kareem is the only scheduled nba post). New Shorts in nba/episodes/2026-12-26-0x (12-24/12-25 ids taken).
- 01 "NBA Noel Rekoru: 60 Sayı Attı, Maçı Kaybetti" scheduled 12-24 22:14 (limit 22:11 = 24 h 10 min after 12-23 22:01; W3 ends 20:50, drift +84 min,
  still inside the +2 h 30 min stretch). Goes out Dec 25 00:14 TR, the start of Christmas Day (5 NBA games); Rekor format, after Kareem (Oyuncu).
- 02 "Dikembe Mutombo: Doktor Olacaktı, Blok Kralı Oldu" and 03 "Celtics Parkesi Neden Kare Kare? Cevap Hurda Tahta" = reserve drafts (max 1 post/day).
- Backlog skips: Wembanyama (height), 12-min quarters and 6-foul (no WHY source), Westbrook (live total), Goaltending-Neden (within 7 days of smaç yasağı),
  Duncan (too close to the Dirk "tek takım" Short). Christmas record and Celtics parquet are new topics.
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Org: 9/10 scheduled after this run. Next nba run: target 12-25, >= 22:24 (24 h 10 min after 12-24 22:14).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-23 (night studio, Wed 12-23 ~05:35): extra day for nba1o1 — saved as DRAFTS (org cap)
- Scheduled posts before this run: JOTF 4, Packet 3, nba1o1 2 -> extra day for nba1o1, target day 2026-12-25 (first day without an nba post).
  New Shorts in nba/episodes/2026-12-27-0x. Org had 9/10 scheduled posts ("never queue more than 9"), so all three are Buffer DRAFTS:
  02 "Larry Bird: 3 Yıl Üst Üste MVP, 3 Kez Üçlük Kralı" -> draft carries dueAt 12-25 22:26 (limit 22:24 = 24 h 10 min after 12-24 22:14).
  01 "Vince Carter: NBA'de 4 On Yılda Oynayan Tek İsim" and 03 "İlk Basketbol Maçı Neden 9'a 9 Oynandı?" = reserve drafts (no dueAt).
- First Shorts with the new `question` cards (A/B/C answers) instead of the empty "SIRA SENDE" frame.
- As on 12-21/12-22, the nba daily run (12-24 03:36) will probably make its own 12-25 day; if it fails, schedule draft 02 (Bird) instead.
  While the org sits at 9/10 every night, the night studio's extra days can only become reserves — Kutay's call (paid plan, or let the daily
  run schedule an existing draft instead of making a new day).
- vidIQ: not called. Windows, the cap rule and Shorts per day NOT changed.

### Update 2026-12-24 (nba1o1 daily run, Thu 12-24 03:37)
- Target day 2026-12-25 (12-24 22:14 Noel rekoru is the only scheduled nba post). New Shorts in nba/episodes/2026-12-28-0x (12-25..12-27 ids taken).
- 01 "Steph Curry: Minnesota Onu Bir Gecede 2 Kez Geçti" scheduled 12-25 22:28 (limit 22:24 = 24 h 10 min after 12-24 22:14; W3 ends 20:50, drift +98 min,
  still inside the +2 h 30 min stretch). Gave the slot to Curry: Oyuncu format (best performer) and the biggest name of the three.
- 02 "NBA Finalleri Neden 29 Yıl 2-3-2 Oynandı?" and 03 "Hava Atışı Kuralı: İki Oyuncu Topu Tutarsa?" = reserve drafts (max 1 post/day).
- The night studio's Bird draft (12-27-02, planned 12-25 22:26) was NOT scheduled (same as 12-22/12-23): it stays a reserve draft.
- vidIQ: the one call was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Backlog skips: Duncan, Goaltending-Neden, Ben Wallace, Pistons 186-184 (7-day spacing); Wembanyama/12-min/6-foul/Westbrook (unchanged reasons). 4 new topics added.
- Org: 9/10 scheduled after this run. Next nba run: target 12-26, >= 22:38 (24 h 10 min after 12-25 22:28).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-24 (night studio, Thu 12-24 ~05:55): extra day for nba1o1 — saved as DRAFTS (org cap)
- Scheduled posts before this run: JOTF 4, Packet 3, nba1o1 2 -> extra day for nba1o1, target day 2026-12-26 (first day without an nba post).
  New Shorts in nba/episodes/2026-12-29-0x. Org had 9/10 scheduled posts ("never queue more than 9"), so all three are Buffer DRAFTS:
  01 "Manu Ginóbili: 57. Sıradan Şöhretler Müzesi'ne" -> draft carries dueAt 12-26 22:39 (limit 22:38 = 24 h 10 min after 12-25 22:28).
  02 "Basketbol Topu Neden Turuncu? Önce Kahverengiydi" and 03 "Geri Saha Kuralı: Top Orta Çizgiden Geri Dönerse?" = reserve drafts (no dueAt).
- As on 12-22..12-24, the nba daily run will probably make its own 12-26 day; the night studio's extra days stay reserves while the org sits at 9/10.
- Same run: nba 12-26-01 (scheduled 12-24 22:14) re-rendered to the same path with the fixed cta caption ("BİR NBA HİKÂYESİ"), 28.6 s (was 29.3); Buffer post untouched.
- vidIQ: not called. Windows, the cap rule and Shorts per day NOT changed.

### Update 2026-12-25 (Just One Tiny Fix daily run, Fri 12-25 02:24)
- JOTF posts in Buffer before this run: 12-25 00:39 (sent), 12-26 00:58, 12-27 01:17, 12-28 01:37 (scheduled). First calendar day with no JOTF post: 2026-12-29.
  The JOTF reset is done here, as planned on 12-24: 12-28's W3 slot gets no post, and the slot moves back to W1.
  01 "Reply by EOD... Sent at 11:58 PM" scheduled 12-29 13:41 (W1 13:00-14:20; 36 h after 12-28 01:37, so well clear of the 24 h 15 min limit). Drift is back to 0.
  Gave the slot to the EOD Short: the most relatable premise for US office workers, and Dev wins (the last two scheduled ended with Dev losing).
- 02 "Dark Mode: Boss Thought My Screen Was Off" and 03 "My Laptop Fan Sounds Like a Jet Engine" = reserve drafts (max 1 post/day). JOTF now has 30 reserve drafts.
- vidIQ: the one call (keyword_research "reply by eod") was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Org: 8/10 scheduled after this run. Next JOTF run: target 12-30, W1 or W2 of 12-30 (limit 12-30 13:56 = 24 h 15 min after 12-29 13:41).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-25 (nba1o1 daily run, Fri 12-25 03:36)
- Target day 2026-12-26 (12-25 22:28 Curry is the only scheduled nba post). New Shorts in nba/episodes/2026-12-30-0x (12-26..12-29 ids taken).
- 02 "NBA All-Star Maçı Neden Her Yıl Değişiyor?" scheduled 12-26 22:43 (limit 22:38 = 24 h 10 min after 12-25 22:28; W3 ends 20:50, drift +113 min,
  still inside the +2 h 30 min stretch). Gave the slot to the Neden? Short: Curry (Oyuncu) goes out the day before, so Ben Wallace would be 2 Oyuncu in a row,
  and the 2027 format (Phoenix, same USA-World) was announced 12-15, so the topic is current.
- 01 "NBA'in En Çok Sayılı Maçı: 186-184, 3 Uzatma" and 03 "Ben Wallace: Draft Edilmedi, 4 Kez En İyi Savunmacı" = reserve drafts (max 1 post/day).
- The night studio's Ginóbili draft (12-29-01, planned 12-26 22:39) was NOT scheduled: it stays a reserve draft.
- vidIQ: the one call (keyword_research "all star maçı", TR) was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Drift warning: the nba slot moves ~10-15 min later every day; at this pace it passes the +2 h 30 min limit (23:20) in about 3-4 days. Kutay to decide (paid plan or a reset).
- Org: 9/10 scheduled after this run. Next nba run: target 12-27, >= 22:53 (24 h 10 min after 12-26 22:43).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-25 (night studio, Fri 12-25 ~05:30): extra day for nba1o1 — saved as DRAFTS (org cap)
- Scheduled posts before this run: JOTF 4, Packet 3, nba1o1 2 (org 9/10) -> extra day for nba1o1, target day 2026-12-27 (first day without an nba post).
  New Shorts in nba/episodes/2026-12-31-0x (12-27..12-30 ids taken). Org at 9/10 ("never queue more than 9"), so all three are Buffer DRAFTS:
  01 "Yao Ming: Üniversite Oynamadan Draftın 1 Numarası" -> draft carries dueAt 12-27 22:56 (limit 22:53 = 24 h 10 min after 12-26 22:43).
  02 "Triple-Double Ortalaması: 55 Sezon Kimse Yapamadı" and 03 "NBA Logosundaki Adam Kim? Lig Yıllarca Söylemedi" = reserve drafts (no dueAt).
- Topic picking used the new nba/check_dupes.py: it rejected Jokić "41. sıra" (posted 12-10) and goaltending (12-12-01) before any spec was written.
- Same run: the duplicate draft nba 12-29-02 (orange ball) text now starts "DUPLICATE - do not use"; it stays a draft. Never schedule it.
- As on 12-22..12-24, the nba daily run (12-26 03:36) will probably make its own 12-27 day; the night studio's days stay reserves while the org sits at 9/10.
- vidIQ: not called. Windows, the cap rule and Shorts per day NOT changed.

### Update 2026-12-26 (nba1o1 daily run, Sat 12-26 03:36)
- Target day 2026-12-27 (12-26 22:43 All-Star is the only scheduled nba post). New Shorts in nba/episodes/2027-01-01-0x (12-27..12-31 ids taken).
- 01 "Steve Nash: 50-40-90'a 4 Kez Giren Tek Oyuncu" scheduled 12-27 22:57 (limit 22:53 = 24 h 10 min after 12-26 22:43; W3 ends 20:50, drift +127 min,
  still inside the +2 h 30 min stretch). Gave the slot to Nash: Oyuncu format, biggest name, and 12-26 is a Neden? Short (no two Neden? in a row).
- 02 "NBA'de Neden 3 Hakem Var? Sebebi Kavgalar" and 03 "NBA Blok Rekoru: Tek Maçta 17, 53 Yıldır Duruyor" = reserve drafts (max 1 post/day).
- The night studio's Yao Ming draft (12-31-01, planned 12-27 22:56) was NOT scheduled: it stays a reserve draft.
- vidIQ: the one call (keyword_research "steve nash", TR) was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Drift warning (repeat): at ~10-15 min/day the nba slot passes the +2 h 30 min limit (23:20) in about 2 days (12-28/12-29). Kutay to decide (paid plan or a reset).
- Org: 9/10 scheduled after this run. Next nba run: target 12-28, >= 12-28 23:07 (24 h 10 min after 12-27 22:57).
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-27 (nba1o1 daily run, Sun 12-27 03:36)
- Target day 2026-12-28 (12-27 22:57 Nash is the only scheduled nba post). New Shorts in nba/episodes/2027-01-02-0x (12-28..01-01 ids taken).
- 03 "Serbest Atışı Neden Faul Yiyen Oyuncu Atar?" scheduled 12-28 23:14 (limit 23:07 = 24 h 10 min after 12-27 22:57; W3 ends 20:50, drift +144 min,
  still inside the +2 h 30 min stretch). Gave the slot to the Neden? Short: Nash (Oyuncu) goes out the day before (no two formats in a row).
- 01 "A.C. Green: 1.192 Maç Üst Üste, Dişi Kırılsa Bile" and 02 "Tim Duncan: Yüzücü Olacaktı, Kasırga Havuzu Yıktı" = reserve drafts (max 1 post/day).
- vidIQ: the one call (keyword_research "tim duncan", TR) was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- DRIFT LIMIT REACHED: the next nba slot (>= 12-29 23:24) passes the +2 h 30 min stretch (23:20). Kutay to decide (paid plan, or a one-time reset day).
- Monday 12-28: the weekly review video (20:00) would fall inside 24 h of the 12-27 22:57 post and Buffer allows 1 post/day: it cannot be added without moving 03.
- Org: 9/10 scheduled after this run. Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.

### Update 2026-12-28 (nba1o1 daily run, Mon 12-28 03:36)
- Target day 2026-12-29 (12-28 23:14 serbest atış is the only scheduled nba post). New Shorts in nba/episodes/2027-01-03-0x (12-29..01-02 ids taken).
- 01 "Luka Dončić: Hawks Onu Takas Etti, Ona 73 Attı" scheduled 12-29 23:27 (limit 23:24 = 24 h 10 min after 12-28 23:14; W3 ends 20:50, drift +157 min).
  DRIFT LIMIT EXCEEDED by 7 min (+2 h 30 min stretch ends 23:20). Scheduled anyway (no gap, per Kutay's no-gap rule); reported to Kutay: a paid plan or a one-time reset day is needed.
  Gave the slot to Luka: Oyuncu format after the 12-28 Neden? Short, biggest current name of the three.
- 02 "Muggsy Bogues: 1,60 Boyla NBA'de 14 Sezon" and 03 "Boyalı Alan Neden Bu Kadar Geniş? 2 Pivot Yüzünden" = reserve drafts (max 1 post/day).
- Renderer: new `court.paint` (animated paint width in feet), `court.nothree` (pre-1979 court) and `hoop.personFt`/`personColors`/`skin` (figure at a real height).
- vidIQ: the one call (keyword_research "luka doncic", TR) was refused (0 credits; claiming the daily credits would have been a 2nd call). No keyword check.
- Weekly nba1o1 window review (Buffer views, sent posts 12-09..12-26): W1 ~11:13-11:59 = 1108, 1090 (n=2); W2 ~16:38-17:52 = 1186, 1152, 534, 1293, 1046, 1099
  (avg ~1050, n=6); W3 inside the window 19:46-20:58 = 1152, 1070, 1244, 1292, 992, 998, 1066, 1026, 448 (avg ~1030, n=9); drifted slots 21:14-22:43
  (23:14-00:43 TR) = 694, 136, 907, 785, 854, 768, 667 (avg ~690, n=7, all 2+ days old). The three windows perform about the same -> windows NOT changed.
  The posts after midnight TR get ~1/3 fewer views than in-window posts: more evidence for a reset back into W2/W3 (Kutay's call).
- No weekly review video was added for Mon 12-28 (no slot: 12-28 23:14 is inside 24 h of 12-27 22:57).
- Org: 9/10 scheduled after this run. Next nba run: target 12-30, >= 12-30 23:37 (24 h 10 min after 12-29 23:27).
- The cap rule and Shorts per day NOT changed.

### Update 2026-12-28 (night studio, Mon 12-28 ~05:20): extra day for nba1o1 — saved as DRAFTS (org cap)
- Scheduled posts before this run: JOTF 4, Packet 3, nba1o1 2 (org 9/10) -> extra day for nba1o1, target day 2026-12-30 (first day without an nba post).
  New Shorts in nba/episodes/2027-01-04-0x (12-30..01-03 ids taken). Org at 9/10 ("never queue more than 9"), so all three are Buffer DRAFTS:
  03 "2 Dakika 43 Saniyede 6 Faul: Rodman Planı" (Rekor) -> draft 6b31e3c2 carries dueAt 12-30 23:41 (limit 23:37 = 24 h 10 min after 12-29 23:27;
  drift +171 min, past the +2 h 30 min stretch like 12-29). Picked for the slot: 12-29 is an Oyuncu Short (Luka), so not Wade; Rekor adds format variety.
  01 "Dwyane Wade: 0-2 Gerideydi, Finaller MVP'si Oldu" (draft 6b31e3c3ff) and 02 "Pota Arkasındaki Panya Neden Var? Seyirci Yüzünden" (draft 6b31e3c3463) = reserve drafts (no dueAt).
- check_dupes: Lakers 33-game streak idea rejected (already 2026-12-13-01). check_audio WER 0.09 / 0.12 / 0.13, all exit 0.
- vidIQ: not called. Windows, the cap rule and Shorts per day NOT changed.

### Update 2026-12-29 (nba1o1 daily run, Tue 12-29 03:36): BUFFER REFUSED THE NBA SLOT TOO ("max ... in a day (0)")
- nba posts in Buffer before this run: 12-29 23:27 Luka (scheduled, the only one). The 12-28 23:14 serbest atış post FAILED at send time ("would go over this
  channel's daily posting limit"), like Packet 12-28/29. Target day 2026-12-30. New Shorts in nba/episodes/2027-01-05-0x (12-30..01-04 ids taken).
- Planned slot: 02 "Rüya Takım Neden 1992'de Kuruldu? ABD Hayır Demişti" 12-30 23:44 (limit 23:37 = 24 h 10 min after 12-29 23:27; drift +174 min).
  create_post was REFUSED: "You have already scheduled the maximum number of posts YouTube allows in a day (0)" (same as Packet 01:13 and JOTF 02:24).
  Saved as a Buffer DRAFT carrying dueAt 12-30 23:44 (draft 6b3325af5a6a). Gave the slot to the Neden? Short: 12-29 is Luka (Oyuncu).
- 01 "Dražen Petrović: 112 Sayı Attı, NBA 60. Sıradan Aldı" (draft 6b3325bd2e0f) and 03 "John Stockton: 15.806 Asist, Kimse Yaklaşamıyor" (draft 6b3325be7cf4) = reserve drafts.
- check_audio WER 0.08 / 0.06 / 0.06 (01 failed once at 0.15, rephrased). Lengths 38.1 / 33.7 / 35.3 s. Raw URLs 200.
- vidIQ: the one call (keyword_research "rüya takım", TR) was refused (0 credits). No keyword check.
- Needs Kutay: Buffer now refuses every YouTube post on all 3 channels (limit 0) and scheduled posts fail at send time: check the Buffer plan / YouTube
  connection. The 12-29 23:27 Luka post may fail too. Once Buffer accepts YouTube posts again, schedule draft 6b3325af5a6a (Rüya Takım) first.
- Windows, the cap rule and Shorts per day NOT changed. Not Monday: no weekly window review.
