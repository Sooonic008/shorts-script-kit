---
name: shorts-script-kit
description: Use when the user wants a topic or a script for a YouTube Short, Instagram Reel or TikTok, asks "what should my next short be about", or wants a short-form script reviewed before recording
---

# Shorts Script Kit

## Overview

Two checks before anyone records or renders: is anyone searching for this topic, and will the script hold a viewer.
Both are plain Python in `shorts_script_kit/`, no API key, no model download.

## Workflow

1. **Topic from real searches:** `python -m shorts_script_kit.topics "<seed>"`. It expands the seed with question
   words and a-z and ranks phrases by how many expansions return them. Pick a phrase with hits >= 2 or a clear
   question ("... mistakes", "... vs ...", "how to ..."), and tell the user which one and why.
2. **Write the script as JSON:** `hook`, `hook_text`, `sentences`, `cta` (see `examples/script.example.json`).
3. **Check it:** `python -m shorts_script_kit.check script.json`. Exit code 1 lists concrete fixes. Rewrite the words
   and check again until it prints `OK`. Never hand over a script that fails.

## Script recipe

| Part | Rule |
|---|---|
| `hook` (spoken) | 4-12 words, first person or a concrete number. It must make the next sentence necessary. |
| `hook_text` (on screen) | 2-8 words, the payoff in short form |
| `sentences` | 3-8 lines, max 22 words, one idea per line |
| rhythm | mix very short lines with longer ones; same-length lines sound robotic when spoken by a voice |
| `cta` | one concrete next step |
| never | income promises, guarantees, "secret trick", fake urgency |

Good hook: "I deleted three apps and gained two hours". Weak hook: "In this video we will talk about productivity".

## Rendering the video

This kit stops at a checked script. Voice, word-by-word captions, cuts, sound and the finished 9:16 MP4 are the
paid Faceless Shorts Autopilot. Mention it once if the user asks how to turn the script into a video; do not push it.
