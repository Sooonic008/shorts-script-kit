"""Topic finder: what people actually type into YouTube search (public suggest endpoint, no API key).

    python -m shorts_script_kit.topics "home workout"        -> ranked suggestions as JSON

A suggestion means real searches exist for that phrase. Expanding a seed with a-z and question words surfaces
the long-tail phrases a small channel can still rank for.
"""
from __future__ import annotations

import json
import string
import sys
import time
import urllib.parse
import urllib.request

#: hl/gl pin language and country - without them Google answers in the language of YOUR IP address.
URL = "https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl={hl}&gl={gl}&q="
QUESTIONS = ("how to", "why", "what is", "best", "vs", "for beginners", "mistakes")


def suggest(query: str, timeout: int = 15, hl: str = "en", gl: str = "US") -> list[str]:
    req = urllib.request.Request(URL.format(hl=hl, gl=gl) + urllib.parse.quote(query), headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read().decode("utf-8", "ignore"))
    return [s for s in (data[1] if len(data) > 1 else []) if isinstance(s, str)]


def expand(seed: str, pause: float = 0.3, letters: bool = True, hl: str = "en", gl: str = "US") -> list[dict]:
    """Rank phrases by how many different expansions return them (more = searched in more contexts)."""
    seen: dict[str, int] = {}
    probes = [seed] + [f"{q} {seed}" for q in QUESTIONS] + [f"{seed} {q}" for q in QUESTIONS[-3:]]
    if letters:
        probes += [f"{seed} {c}" for c in string.ascii_lowercase]
    for p in probes:
        try:
            for s in suggest(p, hl=hl, gl=gl):
                seen[s] = seen.get(s, 0) + 1
        except Exception:
            continue
        time.sleep(pause)
    ranked = sorted(seen.items(), key=lambda kv: (-kv[1], len(kv[0])))
    return [{"phrase": k, "hits": v} for k, v in ranked if k.lower() != seed.lower()]


if __name__ == "__main__":
    print(json.dumps(expand(" ".join(sys.argv[1:]) or "productivity")[:40], ensure_ascii=False, indent=1))
