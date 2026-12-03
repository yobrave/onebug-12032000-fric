import json
import os
from pathlib import Path

CAP = 1000
rice = (Path(__file__).parent / "entry.txt").read_text(encoding="utf-8").strip()

def main():
    if not (1 <= len(rice) <= CAP):
        raise SystemExit("cap check failed")
    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    outdir.mkdir(parents=True, exist_ok=True)
    with open(outdir / "entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(rice + "\n")
    print(json.dumps({"chars": len(rice), "cap": CAP, "done": True}))

main()
