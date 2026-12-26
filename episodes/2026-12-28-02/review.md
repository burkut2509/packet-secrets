# Review 2026-12-28-02 "Your Connection Is Not Private: What It Means" (39.0 s)
Sequence: title, terminal (lab at scene 2), chain, list, flow, title (MY RULE, the day's one job card), cta(recap). Format: "3 checks" explainer. The day's one threat topic.
Lab (real): certlab.py (this folder) makes a lab CA and an expired shop.lab cert; `openssl s_server` serves it on 443, shop.lab -> 127.0.0.1, CURL_CA_BUNDLE = lab CA;
`curl https://shop.lab` -> "curl: (60) SSL certificate problem: certificate has expired". (Same setup with a cert for other.lab: "no alternative certificate subject name matches", valid cert: HTTP 200.)
- Preview 1: the cold-open terminal wrapped the curl error into 5 rows at hook size (unreadable clue) -> open on a big "Not private?" title, lab moved to scene 2 at size 50.
- Watch 1 (final; frames 0.3/1.0/3.9/7.8/11.7/15.6/19.5/23.4/27.3/31.2/35.1/38.2 + faster-whisper): hook at 0.3 s; curl error lands on "certificate has expired" (~6 s);
  chain packet reaches each check on its word; 5 list rows on their words; recap end card. Whisper dropped the cta line, audio there (mean -16 dB in the last 2.5 s). No changes.
- Watch 2/3: not needed.
Facts: browsers check name (SAN), validity dates and the chain to a trusted root; a wrong device clock makes a valid cert look not-yet-valid/expired;
captive portals intercept HTTPS before login. Advice: finish the login page, check the clock, don't click Proceed where you log in.
