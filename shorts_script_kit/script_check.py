"""Script checks that run BEFORE any rendering - a short that fails here would fail on the feed.

A script is a dict:
    {"hook": "spoken first line", "hook_text": "big on-screen text", "sentences": [...], "cta": "last line"}

The rules come from measuring short-form videos that hold viewers: a short hook, one idea per sentence,
spoken rhythm (varied sentence length), no hype claims that platforms and viewers punish.
"""
from __future__ import annotations

import re
import statistics

HOOK_WORDS = (4, 12)          # spoken hook length in words
HOOK_TEXT_WORDS = (2, 8)      # on-screen hook text
MAX_SENTENCE_WORDS = 22
MIN_SENTENCES = 3
MAX_SECONDS = 58.0            # YouTube Shorts / Reels safe limit
WORDS_PER_SECOND = 2.6        # typical TTS pace incl. pauses - used for the estimate only

#: Claims that get videos flagged or make viewers leave: income promises, guarantees, fake urgency.
HYPE = re.compile(
    r"\b(guarantee[ds]?|get rich|passive income|make \$?\d[\d,.]*k?\s*(a|per)\s*(day|week|month)|"
    r"\d+%\s*(profit|return)|risk[- ]free|secret (trick|hack)|nobody tells you|100% (proven|working))\b", re.I)


def words(text: str) -> list[str]:
    return re.findall(r"[^\W_]+(?:'[^\W_]+)?", str(text or ""))


def estimate_seconds(script: dict) -> float:
    n = sum(len(words(s)) for s in [script.get("hook", ""), *script.get("sentences", []), script.get("cta", "")])
    return round(n / WORDS_PER_SECOND, 1)


def rhythm(sentences: list[str]) -> float:
    """Coefficient of variation of sentence length. Monotone, same-length sentences sound robotic (< 0.35)."""
    lengths = [len(words(s)) for s in sentences if words(s)]
    if len(lengths) < 2:
        return 0.0
    return round(statistics.pstdev(lengths) / max(1e-9, statistics.mean(lengths)), 2)


def problems(script: dict) -> list[str]:
    """Empty list = script is ready. Every entry is a concrete fix instruction."""
    out: list[str] = []
    hook, hook_text = script.get("hook", ""), script.get("hook_text", "")
    sentences, cta = script.get("sentences") or [], script.get("cta", "")
    n = len(words(hook))
    if not HOOK_WORDS[0] <= n <= HOOK_WORDS[1]:
        out.append(f"hook has {n} words - use {HOOK_WORDS[0]}-{HOOK_WORDS[1]}")
    n = len(words(hook_text))
    if not HOOK_TEXT_WORDS[0] <= n <= HOOK_TEXT_WORDS[1]:
        out.append(f"hook_text has {n} words - use {HOOK_TEXT_WORDS[0]}-{HOOK_TEXT_WORDS[1]} (it is shown huge)")
    if len(sentences) < MIN_SENTENCES:
        out.append(f"only {len(sentences)} sentences - write at least {MIN_SENTENCES}")
    for i, s in enumerate(sentences, 1):
        if len(words(s)) > MAX_SENTENCE_WORDS:
            out.append(f"sentence {i} has {len(words(s))} words - split it (max {MAX_SENTENCE_WORDS})")
    if not words(cta):
        out.append("cta is empty - end with one clear next step")
    if len(sentences) >= 3 and rhythm(sentences) < 0.35:
        out.append(f"rhythm {rhythm(sentences)} - mix short and long sentences (target >= 0.35)")
    secs = estimate_seconds(script)
    if secs > MAX_SECONDS:
        out.append(f"about {secs}s spoken - cut to under {MAX_SECONDS}s")
    for part in [hook, hook_text, *sentences, cta]:
        m = HYPE.search(part or "")
        if m:
            out.append(f"remove hype claim '{m.group(0)}' - platforms and viewers punish it")
    return out
