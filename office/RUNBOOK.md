# Daily run — Just One Tiny Fix (3 Shorts per day)

1. `bash pipeline/setup.sh` (shared setup).
2. Read `office/topics.json`; take the next 3 backlog premises (or write fresher ones if they fit better). Look at the specs of the last 6 episodes in `office/episodes/` and do NOT repeat their structure or punchline type.
3. Write `office/episodes/<date>-0N/spec.json` per `office/SPEC.md`: 12-25 s, 4-7 beats, a real joke with setup → escalation → punchline. Titles short and funny, no clickbait the video doesn't deliver.
4. `python3 office/render.py --preview ...`, LOOK at `preview.png` (overlaps, cut-off text, characters overlapping). Fix, then render.
5. Move used premises to `done` (with date and title), commit, push. Check the raw URLs return 200.
6. Buffer YouTube channel "Just One Tiny Fix": metadata.youtube `{type: short, title, categoryId: "23", madeForKids: false, privacy: public}`.

**Posting times and titles: follow /POSTING.md (it overrides any fixed times written here).**
**Quality: follow /QUALITY.md before scheduling.**

**Main character:** Dev is the fixed lead and is in every sketch. Other characters (boss, coworker, new ones) may
appear as needed; vary who appears and how the sketch ends.

**Variety inside a day (daily review 2026-12-10):** the 3 Shorts of a day use at least 2 different sets, and no two of
them show the same character line-up (e.g. not boss + Dev + ops at the meeting table twice). Max 3 characters at the
meeting table; check in the preview that no arm or head overlaps a neighbour.

**Continuity (daily review 2026-12-12):** the wall clock and any on-screen counters must never go backwards between
beats (12-13-03 showed 10:01 → 10:00 → 10:01). Check the `clock` values in the spec before rendering.

**Last beat (daily review 2026-12-16):** 12-18-01, 12-19-02 and 12-19-03 all end on boss + Dev standing side by side (`talk`).
At most one Short per day ends that way; put the other punchlines at the desk, on the laptop screen or on the whiteboard.

**First beat (daily review 2026-12-17):** 12-16-03 (posted 12-17), 12-18-01 and 12-20-01 all open on the same picture: Dev left and ops
right, standing still on the blue `talk` set. At most one Short per day opens on `talk`, and never with the same line-up and
sides as the last `talk` opening; prefer opening on the prop the joke is about (laptop text, whiteboard, plant).
**Desk openings and static endings (daily review 2026-12-18):** 12-20-02, 12-21-01 and 12-21-03 all open on the same frame: Dev alone
at the desk, window + clock left, laptop right. At most one Short per day opens on that picture; open the others on a close prop, a
meeting or a different character. Never hold the same two-person shot for more than ~6 s at the end (12-21-03 ends on ~13.6 s of ops +
Dev standing): cut to the prop/laptop for the punchline, or end sooner. Laptop text that carries the joke must be short (<= 5 words).
**Moving hook (daily review 2026-12-19):** 12-22-03 opens on one identical standing frame for ~5 s and 12-22-01 repeats its first
frame for ~2.3 s. The first beat lasts <= 2.5 s and the picture must change within 1.5 s (a new beat, a laptop/whiteboard text
change, a pose change or a cut), so the viewer sees something happen before deciding to swipe.
**Same-day repeats (daily review 2026-12-22):** 12-25-02 and 12-25-03 open on the same meeting-table frame (2 people, purple wall,
whiteboard left, clock right) and end on the same frame (Dev shocked at the desk, red laptop with the punchline); all three 12-25
Shorts end at the desk. At most one Short per day opens on the meeting table, and the 3 last beats of a day use 3 different
pictures (set, pose, and where the punchline text sits: laptop / whiteboard / character / window).
**Empty sets and premise families (daily review 2026-12-23):** 12-26-01 shows the whiteboard alone on an empty wall for ~4 s and then an
empty room (window + plant) — ~6 s of a 21 s Short without a face. Every beat shows at least one character, or a prop close-up that
fills the frame; an empty set is never on screen for more than 1 s. 12-26-03 (stapler thief: label -> gone again -> GPS -> found in
Dev's bag) repeats the structure of the lunch-thief Short posted 12-17 (labels -> hidden camera -> twist culprit). The same premise
family (thief hunt, survey/meeting overload, reply-all, out-of-office) leads a scheduled Short at most once in 14 days: check the
last 14 posted titles in Buffer before giving a draft the slot.
**Same arc in one day (daily review 2026-12-26):** 12-30-01 (password) and 12-30-03 (chair exam) run the same arc on the same picture:
Dev alone at the desk, laptop goes blue -> red "FAILED/USED" -> green with arms up at the orange window -> twist. The "arms up + green
laptop" success beat at most once per day, and the 3 Shorts of a day use 3 different arcs (e.g. escalation at the desk, meeting/whiteboard
battle, two-person standoff, reveal on a prop).
**Premise weighting (daily review 2026-12-26, Buffer 12-19..12-26):** everyday office-life premises do best: pizza instead of raises
1,122 views, 4,000 reply-all emails 980, "the boss said it 214 times" 891, optional holiday party 537 (2 days); IT/tech premises do worst:
AI note-taker 185, phishing test 106. Of every 3 Shorts at least 2 are about pay/perks, meetings, email, bosses, parties or office
rules; at most 1 is about a tech/IT tool. Re-check after another week.
**Views, week to 12-28 (daily review 2026-12-28, Buffer refreshed 12-27 19:13):** pizza instead of raises 1,125 and 4,000 reply-all 980
(posted ~00:00-00:30 Belgrade) vs Secret Santa 215, out-of-office 245, AI note-taker 187 (00:58-01:17 or tech). Everyday pay/email
premises still win; holiday-only premises did not. Keep the premise weighting; seasonal premises at most 1 per day.
**Punchline object on screen (daily review 2027-01-01):** 2027-01-01-02 ("Second monitor... 6 inches wide") never shows the small monitor:
the normal laptop plays it ("HELLO", then "17:00"), so a viewer with the sound off misses the joke. The thing the punchline is about must
be visible and recognisable in the punchline beat (a prop, or laptop/whiteboard text that names it, e.g. "6-INCH SCREEN"); if the renderer
cannot draw it, pick a premise it can show.
