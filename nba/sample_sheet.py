"""Sample sheet for Kutay's approval: original team badges + back-view player silhouettes.
Usage: python3 nba/sample_sheet.py  ->  nba/samples/badges_players.png
Not used in any episode until approved (see nba/SPEC.md content rules)."""
import importlib.util, sys
from pathlib import Path
here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("nbarender", here / "render.py"); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
from PIL import Image, ImageDraw

TEAMS = [("LAL", (85, 37, 130), (253, 185, 39)), ("BOS", (0, 122, 51), (240, 240, 240)), ("GSW", (29, 66, 138), (255, 199, 44)),
         ("HOU", (206, 17, 65), (196, 206, 211)), ("CHI", (206, 17, 65), (24, 24, 24)), ("NYK", (0, 107, 182), (245, 132, 38))]
PLAYERS = [("James", 23, (85, 37, 130), (253, 185, 39), "dark"), ("Curry", 30, (29, 66, 138), (255, 199, 44), "medium"),
           ("Şengün", 28, (206, 17, 65), (240, 240, 240), "light")]

W, H = 1080, 1920
im = Image.new("RGB", (W, H), R.BG); d = ImageDraw.Draw(im)
R.background(d, 0)
R.ctext(d, (W / 2, 90), "ONAY İÇİN ÖRNEK", R.font("Inter-Black.otf", 64), R.COLORS["orange"])
R.ctext(d, (W / 2, 160), "Özgün rozetler + arkadan oyuncu siluetleri", R.font("Inter-SemiBold.otf", 36), R.DIM)
for i, (ab, c1, c2) in enumerate(TEAMS):
    cx = 200 + (i % 3) * 340; cy = 360 + (i // 3) * 330
    R.team_badge(d, cx, cy, 130, ab, c1, c2, ink=(255, 255, 255) if ab != "BOS" else (255, 255, 255))
for i, (n, num, c1, c2, skin) in enumerate(PLAYERS):
    R.player_back(d, 200 + i * 340, 1060, 0.85, n, num, c1, c2, skin=skin)
R.ctext(d, (W / 2, 1830), "Logo, fotoğraf, gerçek forma yok · nba/SPEC.md'ye göre onay gerekli", R.font("Inter-SemiBold.otf", 30), R.DIM)
out = here / "samples" / "badges_players.png"; out.parent.mkdir(exist_ok=True); im.save(out); print(out)
