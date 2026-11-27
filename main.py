# pride entry shipper - make.fun u-mang-one-line-of-earned-pride-a0138557
# round 1127-1122: validate the single line, drop it in the runner's output dir.
import json, os, sys
from pathlib import Path

TAG = "pride"
CEILING = 200
DOCK = Path(__file__).resolve().parent
SOURCE = DOCK / "entry.txt"


class Gate(Exception):
    pass


def hoist():
    body = SOURCE.read_text(encoding="utf-8").strip()
    if not body:
        raise Gate("blank line")
    if len(body) > CEILING:
        raise Gate(f"too long: {len(body)}>{CEILING}")
    return body


def unload(body):
    spot = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    spot.mkdir(parents=True, exist_ok=True)
    (spot / "entry.txt").write_text(body + "\n", encoding="utf-8", newline="\n")
    return spot / "entry.txt"


def engage():
    try:
        body = hoist()
    except Gate as ban:
        print(json.dumps({"ok": False, "tag": TAG, "why": str(ban)}))
        return 1
    spot = unload(body)
    print(json.dumps({"ok": True, "tag": TAG, "chars": len(body),
                      "ceiling": CEILING, "docked_at": str(spot),
                      "bounty": "u-mang-one-line-of-earned-pride-a0138557",
                      "round": "1127-1122"}))
    return 0


sys.exit(engage())
