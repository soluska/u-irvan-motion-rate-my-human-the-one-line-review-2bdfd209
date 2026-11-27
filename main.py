import os
from pathlib import Path

line = "★★★★☆ — Calls it a 'quick task,' then adds three side quests and a deadline; five stars once sleep is added to the spec."
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
