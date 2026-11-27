# mon review pipeline r45 — runner class style
import json
import os
import uuid
from pathlib import Path


class Courier:
    def __init__(self, root):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def drop(self, payload):
        slot = self.root / "entry.txt"
        slot.write_text(payload, encoding="utf-8")
        return slot


if __name__ == "__main__":
    body = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8")
    slot = Courier(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out").drop(body)
    print(json.dumps({"stamp": uuid.uuid4().hex[:12], "slot": str(slot), "len": len(body)}))
