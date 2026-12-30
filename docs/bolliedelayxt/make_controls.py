"""Draws the numbered pictures of "3. The controls" from the panel picture: one overview and a close-up per section, in
the style of the dm-TimeWarp manual. The panel is so full that each number sits next to its control, without arrows.

usage: uv run --with pillow python docs/bolliedelayxt/make_controls.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

IMAGES = Path(__file__).resolve().parent / "images"
RED = (200, 16, 46)
FONT = ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc", 24, index=0)
panel = Image.open(IMAGES / "bollie-delay-xt-panel.webp").convert("RGBA")
draw = ImageDraw.Draw(panel)

KNOBS = {1: (142, 99), 2: (300, 99), 3: (460, 99), 4: (620, 99), 7: (108, 321), 8: (268, 321), 9: (428, 321), 10: (588, 321),
         13: (1089, 321), 14: (1249, 321)}
SPOTS = {n: (x - 62, y - 57) for n, (x, y) in KNOBS.items()}
SPOTS |= {5: (721, 108), 6: (842, 110), 11: (716, 330), 12: (874, 330), 15: (50, 498), 16: (711, 498), 17: (50, 720), 18: (711, 720),
          19: (43, 965)}
for n, (x, y) in SPOTS.items():
    draw.rounded_rectangle((x - 18, y - 18, x + 18, y + 18), 5, fill="white", outline=RED, width=3)
    draw.text((x, y), str(n), font=FONT, fill=RED, anchor="mm")

for name, box in {"overview": None, "tempo": (22, 24, 1337, 240), "mix": (22, 246, 676, 462), "modulation": (683, 246, 1337, 462),
                  "filters": (22, 468, 1337, 906), "on-off": (22, 906, 300, 1030)}.items():
    out = IMAGES / f"bollie-delay-xt-controls-{name}.webp"
    image = panel.crop(box) if box else panel
    image.save(out, "WEBP", quality=88, method=6)
    print(out.name, image.size, out.stat().st_size // 1024, "KB")
