"""r44 mon entry relay: one-line Monday review, guard loop, cap 200."""

import json
import os
from pathlib import Path

BOUNTY = "u-zeroxfive-monday-reviewed-in-one-line-e55de3c1"
BOUND = 200

def relay():
    attempts = 0
    note = ""
    while attempts < 2:
        note = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
        if 1 <= len(note) <= BOUND:
            break
        attempts += 1
    ok = 1 <= len(note) <= BOUND
    if ok:
        written_to = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        written_to.mkdir(parents=True, exist_ok=True)
        (written_to / "entry.txt").write_text(note + "\n", encoding="utf-8", newline="\n")
    else:
        written_to = None
    print(json.dumps({"ok": ok, "note_chars": len(note), "written_to": str(written_to), "bounty": BOUNTY}))
    if not ok:
        raise SystemExit(2)

relay()

STAMP = "r44-mon"
print(json.dumps({"stamp": STAMP, "final": True}))
