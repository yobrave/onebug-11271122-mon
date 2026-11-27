import json
import os
from pathlib import Path

root = Path(__file__).resolve().parent
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
out.mkdir(parents=True, exist_ok=True)
review = (root / "entry.txt").read_text(encoding="utf-8")
slot = out / "entry.txt"
with open(slot, "w", encoding="utf-8", newline="") as fh:
    fh.write(review)
# gate check: stdout must carry a stamp
print(json.dumps({"len": len(review), "slot": str(slot), "stamp": os.urandom(4).hex()}))
