"""Builds docs/bolliedelayxt/<version>/manual.html with Paulo's builder (SrMouraSilva/plugins-lv2 212147e, tools/manual).

usage: python build_manual.py <path to tools/manual> <repo root>   (Python 3.12: the builder needs it)
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])
import build_manual_html as b

repo = Path(sys.argv[2])
docs = repo / "docs" / "bolliedelayxt"
config = json.loads((docs / "manual.json").read_text())
version = config["version"].lstrip("v")
page = b.render((docs / "manual.md").read_text(encoding="utf-8"), docs, config, "bolliedelayxt")
# The panel picture is about 2x: the numbered pictures (make_controls.py) are shown at half their pixels
for alt, width in {"The whole panel": 681, "Tempo (": 657, "Delay and mix (": 327, "Modulation (": 327, "Filters (": 657, "On / off (": 139}.items():
    page, n = re.subn(r'<figure(?: style="[^"]*")?>(<img src="[^"]*" alt="' + re.escape(alt) + ")", rf'<figure style="max-width:{width}px">\1', page)
    assert n == 1, alt
out = docs / version / "manual.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page, encoding="utf-8")
# The bundle only gets a small page that opens the online manual ("See documentation", modgui:documentation in lv2ttl/modgui.ttl.in)
url = f"https://mod-audio.github.io/bolliedelayxt.lv2/bolliedelayxt/{version}/manual.html"
(repo / "modgui" / "manual.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Bollie Delay XT manual</title>
<meta http-equiv="refresh" content="0; url={url}">
</head>
<body>
<p>The manual is online: <a href="{url}">{url}</a></p>
</body>
</html>
""", encoding="utf-8")
print(f"{out}: {len(page) // 1024} KB; modgui/manual.html opens {url}")
