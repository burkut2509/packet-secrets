# Daily run (3 Shorts per day)

1. `bash pipeline/setup.sh`
2. Read `topics.json`. Take the first 3 backlog items (skip any already in `done`).
   A title must never promise something the video doesn't do; if it names a length ("in 30 seconds"), it must match the rendered duration.
   Optionally check demand with vidIQ keyword research (at most 1 vidIQ call per run: credits are limited, 150/month shared by 3 channels) and pick the clearest, searchable title (≤ 60 chars, no clickbait that the video doesn't deliver).
3. For each, write `episodes/<YYYY-MM-DD>-0N/spec.json` following `pipeline/SPEC.md`:
   25-45 s, 5-8 scenes, hook first, `cta` last, technically correct facts only.
   Variety rules (YouTube penalises template-looking channels):
   - The 3 Shorts of a day use 3 different formats, e.g. "Explained" (step by step), "Myth vs Fact" (compare/list), "What happens when..." (flow/chain), "In my lab" (terminal-led), "3 things" (list).
   - Each Short includes at least one `terminal` scene when the topic allows real lab output (DNS, TLS, TCP/SYN, IP, subnet).
   - Do not reuse the same scene-type sequence as any of the previous 6 Shorts (check their spec.json).
   - Vary the skeleton, not only the scene types (daily review 2026-12-11): all three 12-12 Shorts ran
     hook → diagram → "IN MY LAB" terminal → "ENGINEER TIP" card → cta. Per day, at most one Short may end with a
     separate engineer-tip card; in the others put the job angle elsewhere (open cold on the terminal output, weave
     the tip into the lab scene, or end on a quiz/"what would you check?" question).
4. `python3 pipeline/render.py --preview ...` and LOOK at `preview.png`: no overlapping text, nothing cut off. Fix and re-check.
5. Render the videos, move the topics from `backlog` to `done`, commit and push to `main`.
6. Check each raw URL returns HTTP 200 and `video/mp4`-ish content.
7. Buffer (organization "My organization", YouTube channel "Packet Secrets"): `create_post` per video with
   `schedulingType: automatic`, `mode: customScheduled`, `dueAt` at 15:00, 19:00 and 23:00 Europe/Belgrade on the day of the run,
   `metadata.youtube = {type: short, title, categoryId: "28", madeForKids: false, privacy: public}`,
   `text` = description, `assets = [{video: {url: <raw url>}}]`.
   Free plan allows 10 scheduled posts at once: never queue more than 9.
8. If anything fails, do not publish half-broken videos; report what failed.

**Posting times and titles: follow /POSTING.md (it overrides any fixed times written here).**
**Quality: follow /QUALITY.md before scheduling.**
**From the field:** about every second day, one of the 3 Shorts uses an unused case from /field_cases.json (format "From the field: …"), following its rules, and marks it used.
**Titles (daily review 2026-12-10, Buffer data 12-08…12-10):** concrete question/benefit titles ("Public vs Private IP
Address Explained" 608 views, "How Undersea Cables Carry the Internet" 589) beat "… in 30/40 Seconds" titles (65 and 145
views). Prefer a concrete topic + curiosity; use "in N seconds" at most once a week.
**Hook readability (daily review 2026-12-12):** if a Short opens cold on a `terminal`, keep it to the 2–3 lines that
carry the hook and make sure the clue is readable on a phone in the 0.3 s frame (12-13-01 opened on "02:fc:…" at ~20 px —
nobody can "spot the clue" at that size). Otherwise open on a big compare/title visual and show the terminal later.
**Lab scene position (daily review 2026-12-13):** all three 12-14 Shorts ran hook → diagram/compare → "IN MY LAB"
terminal at scene 3-4. Per day, put the lab output in a different place in each Short (cold open with a big readable
clue, middle, or as the payoff/reveal near the end) — do not use the same position twice in one day.
**Skeleton repeats (daily review 2026-12-14):** 12-15-02 ran title → compare → terminal → flow → … like 12-14-02, the lab
scene sat in the middle of both 12-15-02 and 12-15-03 (the "different position per Short" rule above was missed), and all
three 12-15 Shorts used a `list` as the last scene before `cta`. Before rendering, list the scene-type sequences of the
day's 3 Shorts next to the previous 6 and check: no sequence shares its first 3 types with any of them, `terminal` is
scene 3 in at most one Short per day, and the scene right before `cta` is a different type in each of the day's Shorts.
**Compare scene (daily review 2026-12-15):** the 12-16 Shorts followed the lab-position and last-scene rules (good), but all
three had a two-card `compare` as scene 4. Use `compare` in at most 2 of the day's 3 Shorts, never at the same position.
**Topics (daily review 2026-12-15, Buffer views 12-08..12-14):** things people own or picture did best (public vs private IP
720, undersea cables 634, ping 510, VPN 476, DHCP on your phone 422); abstract or generic ones did worst (DNS in 30 seconds 87,
cloud storage 138). Phrase the hook around the viewer's own phone, Wi-Fi or home even for protocol topics.

**Topic weighting (Kutay, 2026-12-15 weekly review):** practical, viewer-side topics win clearly — "your phone / your
home Wi-Fi / what happens when you…" (IP address 720, undersea cables 634, ping 510, VPN 476 views) vs abstract ones
(phishing links 37, DNS 87, cloud 138). At least 2 of every 3 Shorts must be practical, framed from the viewer's own
device or home network; frame any abstract topic through a situation the viewer recognizes ("why your video call
stutters" rather than "TCP vs UDP"). When picking from topics.json, pick practical ones first; add new practical topics.

**End card (night studio 2026-12-16):** set `cta.layout` in every spec; the 3 Shorts of a day use 3 different layouts (classic /
side / teaser / recap, see pipeline/SPEC.md). If the renderer prints "WARNING: end card", change the layout and re-render.
Use `teaser` only for a topic that is already made or next in the backlog, and never promise a date.

**Opening scene (daily review 2026-12-16):** until the renderer can show everything at once (PRIORITY in /IMPROVEMENTS.md), do
not open a Short on `compare` or `list`: the 2nd card came at ~3.3 s in 12-17-01 and the 3rd row at ~3.8 s in 12-17-02. Open
on `terminal`, `chain` or `title`. The 12-17 order rules (lab position, last scene before `cta`) were followed well: keep them.
**Threat topics (daily review 2026-12-16, Buffer views):** attack/security-scare topics are the weakest so far (phishing links 48,
quantum vs encryption 90 after one day), while home-network topics bring views and likes (public vs private IP 730, DHCP 452 with
3.3% engagement, one public IP for the whole home 372 with 3.5%). Small sample: at most 1 threat topic per day, told as "what
happens on your phone / Wi-Fi". Check 12-17-02 (2FA) and 12-16-03 (man in the middle) after ~3 days and adjust this rule.
**List scene (daily review 2026-12-17):** all six 12-18 and 12-19 Shorts contain a numbered `list`. Use `list` in at most 2 of the
day's 3 Shorts; show the steps of the third on a `journey`, `chain` or `terminal`. The opening, lab-position and end-card rules were
followed well on both days: keep them.
**Wrapped commands (daily review 2026-12-17):** until the renderer colours them correctly (/IMPROVEMENTS.md), keep every on-screen
command short enough for one line; 12-19-02 opens on a command whose second half looks like the reply.
**Labels and job cards (daily review 2026-12-18):** "IN MY LAB" is the chip of the lab scene in 14 of the last 18 Shorts and a
`title` chip "ON THE JOB" appeared 5 times in 6 days (twice on 12-20), always icon + 2 lines while the voice talks for 6-8 s.
Vary the chip wording (e.g. "TRY IT", "WHAT I SAW", "REAL OUTPUT", "YOUR TURN") and use a `title` job card at most once per day.
When the job tip describes something that happens step by step (a wrong mask, a duplicate IP), show it on `journey`, `flow` or
`terminal` instead, and keep any `title` scene to <= 4 s of voice.
**From the field (daily review 2026-12-18, Buffer views):** the enterprise-only case (SNMPv2c→v3, 12-16) got 91 views after 2 days
while home topics get 280-460. Use a field case only when it can be told through something the viewer has at home or on the phone;
the enterprise-only cases (controller, AAA, SNMP) at most once a week, not every second day.
**Two-node flow (daily review 2026-12-19):** a `flow` with only 2 nodes fills only the middle of the band; 12-21-01 held one for
~12 s and 12-21-03 for ~11 s. Keep a 2-node `flow` to <= 5 s of voice; when the voice explains more, split the beat (`journey`,
`terminal` or `list` on the next words) until the renderer has flow steps (/IMPROVEMENTS.md).
**Cold-open terminal (daily review 2026-12-20):** 12-22-02 opened on a 9-row terminal with both runs already visible and held the same
frame for ~14 s. A cold-open terminal shows only the hook lines (<= 4 rows) and lasts <= 6 s; reveal the second run on its words as a
new scene or cut to the next visual. Buffer (12-13..12-19): engagement is the best of the 3 channels (1.8-3.3%), views still low
(DHCP 462, 5G vs Wi-Fi 284, Wi-Fi bars 190, quantum 146, SNMPv3 147): keep the practical-topic weighting.
**Hold time (daily review 2026-12-21):** 12-23-01 held its opening `chain` unchanged for ~10 s and its terminal for ~12 s, 12-23-02 its
"2.45 GHz" `title` hook for ~8 s (19-20 spoken words on one static picture). Until the renderer has a push-in (/IMPROVEMENTS.md),
keep the first scene to <= 12 spoken words (~5 s) and no scene's picture unchanged for more than ~8 s: split long voice over two
scenes or reveal terminal lines on their words. Completeness rule unchanged: split, do not cut information.
**End-card promises (daily review 2026-12-22):** 2 of every 3 Shorts become reserve drafts that go out days or weeks later, so the
`cta.say`/bubble must never say "tomorrow" or name a day (12-24-02: "Subscribe for a new network secret tomorrow."). Say "next",
"more", or tease the topic only.
**Views check (daily review 2026-12-22, Buffer):** subnet mask (12-20 22:41) 33 views after ~2 days and DNS not responding (12-21
23:14) 22 after ~1 day, against 147-234 for the 12-15..12-19 posts. Metrics lag up to a day; if both stay < 100 on 12-24, the next
weekly review should compare topic (both are "settings/error" topics) and the late W3 slot (+0-9 min past 23:50) before changing anything.
**Views check, update (daily review 2026-12-23, Buffer):** subnet mask 45 views after 3 days and DNS not responding 57 after 2 days;
mobile data on Wi-Fi 8 after ~1 day. Packet views have fallen from 147-233 (12-16..12-19) to < 60, while the slot drifted from ~19:00
to 23:37-00:14. Both topics and slot changed at once, so no topic rule change yet: the next weekly review should decide on the slot.
**Views by slot (daily review 2026-12-25, Buffer 12-14..12-24):** the last two posts in the old ~18:40 slot got 217 (Wi-Fi owner, 12-19
18:49) and 233 (Wi-Fi bars, 12-18 18:37); every post since the slot drifted to 22:14-23:59 got 32-87 (subnet 51, DNS 85, mobile data 32,
IP conflict 87), while the topics stayed practical and viewer-side. JOTF and nba kept 400-1,100 in the same days. Evidence now points at the
late slot rather than the topics: for the Monday 12-28 weekly review (Kutay's call, posting windows are not changed here). Packet metrics in
Buffer were last refreshed 12-24 18:57, so judge 12-24/12-25 posts only after they update.
**Views by slot, counter-example (daily review 2026-12-27, Buffer refreshed 12-27 04:16):** the best Packet post of the week went out
at 23:59 Belgrade (12-24, speed test Mbps vs MB/s: 252 views, 1 comment), while IP conflict (23:48) has 125, mobile data 41, smart plug
33 (2 days). So the late slot is not the whole story: "the number on your screen looks wrong" topics (bits vs bytes, 255.255.255.0)
seem to pull more. For the 12-28 weekly review: compare slot and topic type together before moving the window.
**Title openings (daily review 2026-12-27):** 5 of the last 12 Shorts open on a `title` (12-26-01, 12-27-01, 12-28-01, 12-28-02,
12-29-01), and these are the emptiest hook frames (a ~150 px icon + one line, ~2/3 of the frame empty at 0.3 s). Open on `title` in at
most one Short per day; when you do, the first line must name a number or the viewer's own device and the scene lasts <= 4 s.
**Views, week to 12-28 (daily review 2026-12-28, Buffer refreshed 12-28 09:29):** 7 posts, 665 views in all; speed test Mbps vs MB/s
280 (1 comment) and IP conflict 126 lead, while smart plug 48, mobile data on Wi-Fi 41 and SOS 67 trail. The "a number on your screen
looks wrong / what does this icon mean" family keeps winning: at least 1 of every 3 Shorts is such a topic (the 12-31 day — dBm, 5G icon,
airplane mode — is the model). Do not judge plane Wi-Fi (12-27, 6 views after ~10 h) before 12-30.
**Simulated labs (daily review 2026-12-29):** 2027-01-01-01 shows "189 / 94.8 Mbits/sec" for an extender with the caption "real output · my lab",
but the lab is network namespaces with one 200 Mbit/s htb standing in for a Wi-Fi radio (its review.md says so; the description half-says it).
The output is real, the extender is not. When a lab models radio or hardware with netns/tc/a script, the terminal caption says what it is
("simulated in my lab", "my lab model", "calculated") and the voice/description must not imply a real device was measured. Keep
"real output · my lab" for real tools on real interfaces (dig, curl, iperf3 over a real link, ip, tcpdump).
**Views, week to 12-30 (daily review 2026-12-30, Buffer refreshed 12-29 15:11):** speed test Mbps vs MB/s 317 (1 comment) and IP conflict
130 lead again; SOS 89, smart plug 49, plane Wi-Fi 11 after 3 days (the weakest Packet post so far: a travel situation most viewers are not
in right now). Keep the "number on your screen looks wrong" family and the viewer's own home/phone; avoid travel-only situations. Natural
test: since 12-30 Studio posts Packet at 20:30 / 23:00 / 01:30 TR (18:30 / 21:00 / 23:30 Belgrade), so the first slot is back in the old
~18:40 window that did 217-233 views. Compare the 20:30 posts with the 01:30 ones after ~3 days before changing any topic rule.
**Calculated is not "real output" (daily review 2027-01-01):** 2027-01-01-02 (band.py: channel -> MHz table) and 2027-01-01-03 (hop.py: "79
channels ... 1600 hops/s ... 21 of 79") print numbers a script computes from the standard, under the caption "real output · my lab"; so did
12-23-02 (channel math). The numbers are right, but per the simulated-labs rule above such a terminal's caption says "calculated" or
"my lab script" — "real output" only for real tools measuring a real link or system.
**Views, Studio era (daily review 2027-01-01, Buffer packet metrics 01-01 03:45):** after ~1-1.5 days the Studio-posted Packet Shorts have
4-20 views (dBm 18, GPS-off 20, ARP 20, Wi-Fi cracking 11, hotel login 8) and the long videos 1-5, while the Buffer-era posts reached 50-300
within a few days; nba in the same days keeps 200-980 (serbest atış 902). Three Packet Shorts a day plus a long video now share the audience
of one. For the weekly review (Kutay's call): compare per-post views after 3 days of 12-30..01-01 with 12-20..12-27 before changing topics.
