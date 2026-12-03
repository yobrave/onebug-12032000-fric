import json
from pathlib import Path
import os

CAP = 1000
recipe_text = (Path(__file__).parent / "entry.txt").read_text(encoding="utf-8").strip()
parts = {"chars": len(recipe_text), "cap": CAP}
assert 1 <= parts["chars"] <= CAP, parts

outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
outdir.mkdir(parents=True, exist_ok=True)
with open(outdir / "entry.txt", "w", encoding="utf-8", newline="\n") as fh:
    fh.write(recipe_text + "\n")
print(json.dumps(parts))
