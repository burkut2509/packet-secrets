# Review 2026-12-29-02 "Wi-Fi QR Code: Your Password Is Inside" (29.3 s)
Sequence: terminal (cold open, lab at scene 1), list, flow (2 nodes, ~3.6 s voice), compare, cta(side). Format: "In my lab".
Lab (real): `qrencode -o qr.png 'WIFI:T:WPA;S:HomeNet;P:sunflower42;;'` then `zbarimg --raw qr.png` -> `WIFI:T:WPA;S:HomeNet;P:sunflower42;;`.
- Preview 1: the command wrapped ("wifi.png" on its own row, looked like output) -> file renamed qr.png, lab re-run, size 56 so the command is one line; the
  WIFI string wraps over 2 rows inside one highlighted block. Description had "<name>" (Buffer refuses < >) -> plain words. Added the "change the password if a code leaks" tip (25.8 -> 29.3 s).
- Watch 1 (final; frames 0.3/1.0/2.9/5.9/8.8/11.7/14.7/17.6/20.5/23.5/26.4/28.9 + faster-whisper): terminal with the password readable at 0.3 s; list rows T/S/P/H on their words;
  JOINED on "joins"; guest card on "guest network"; side end card with bubble and SUBSCRIBE. Transcript matches the script. No changes needed.
- Watch 2/3: not needed.
Facts: ZXing Wi-Fi QR format WIFI:T:(WPA|WEP|nopass);S:ssid;P:password;H:true;; ; iOS 11+ camera and Android 10+ read/share it; the password is plain text in the code.
