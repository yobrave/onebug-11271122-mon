# mon monday-review ferry - u-zeroxfive-monday-reviewed-in-one-line-e55de3c1
# round 1127-1122: validate and ferry the Monday one-liner to the runner.
import json, os, sys

FERRY_MAX = 200
MON_BOUNTY = "u-zeroxfive-monday-reviewed-in-one-line-e55de3c1"
QUAY = os.path.dirname(os.path.abspath(__file__))


def board():
    with open(os.path.join(QUAY, "entry.txt"), encoding="utf-8") as fh:
        return fh.read().strip()


def toll(t):
    if not t:
        return "empty review"
    if len(t) > FERRY_MAX:
        return "review is %d, toll is %d" % (len(t), FERRY_MAX)
    return 0


def cross(t):
    pier = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(pier, exist_ok=True)
    slip = os.path.join(pier, "entry.txt")
    with open(slip, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(t + "\n")
    return slip


def main():
    t = board()
    fare = toll(t)
    if fare:
        print(json.dumps({"ok": False, "fare": fare}))
        return 1
    slip = cross(t)
    print(json.dumps({"ok": True, "chars": len(t), "slip": slip,
                      "bounty": MON_BOUNTY, "kind": "monday review",
                      "round": "1127-1122"}))
    return 0


raise SystemExit(main())
