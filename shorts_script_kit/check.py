"""Check a script file from the command line.

    python -m shorts_script_kit.check examples/script.example.json

Exit code 0 = ready to record, 1 = fix the listed problems first.
"""
from __future__ import annotations

import json
import sys

from . import script_check


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__.strip())
        return 2
    with open(argv[0], encoding="utf-8") as f:
        data = json.load(f)
    script = data.get("script", data)
    found = script_check.problems(script)
    print(f"estimated length: {script_check.estimate_seconds(script)} s | rhythm: "
          f"{script_check.rhythm(script.get('sentences') or [])}")
    if not found:
        print("OK - script is ready.")
        return 0
    for p in found:
        print("-", p)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
