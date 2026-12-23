"""Builds docs/bolliedelayxt/<version>/manual.html with Paulo's builder (SrMouraSilva/plugins-lv2 212147e, tools/manual).

usage: python build_manual.py <path to tools/manual> <repo root>   (Python 3.12: the builder needs it)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])
import build_manual_html as b

repo = Path(sys.argv[2])
docs = repo / "docs" / "bolliedelayxt"
config = json.loads((docs / "manual.json").read_text())
version = config["version"].lstrip("v")
page = b.render((docs / "manual.md").read_text(encoding="utf-8"), docs, config, "bolliedelayxt")
out = docs / version / "manual.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page, encoding="utf-8")
# The bundle's copy, opened by "See documentation" (modgui:documentation <modgui/manual.html> in lv2ttl/modgui.ttl.in)
(repo / "modgui" / "manual.html").write_text(page, encoding="utf-8")
print(f"{out} and modgui/manual.html: {len(page) // 1024} KB")
