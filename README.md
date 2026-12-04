# Shorts Script Kit (free Claude Code skill)

Find a Shorts topic people actually search for, then check the script before you record anything.

```
python -m shorts_script_kit.topics "home workout"
python -m shorts_script_kit.check examples/script.example.json
```

Plain Python 3.9+, standard library only. No API key, no account, no model download.

## What it checks

The checker rejects a script and tells you what to change when:

* the spoken hook is shorter than 4 or longer than 12 words
* the on-screen hook text is longer than 8 words
* a sentence runs over 22 words
* all sentences have about the same length (spoken by an AI voice, that sounds robotic)
* the spoken length is estimated over 58 seconds
* it contains income promises, "guaranteed", "secret trick" and similar lines that platforms and viewers punish

The topic finder reads YouTube's public search suggestions for your seed plus question words and a-z, and ranks
phrases by how often they come back. Set `hl` and `gl` for other languages and countries.

## Use it with Claude Code

Copy this folder to `~/.claude/skills/shorts-script-kit/`. Then ask Claude "find me a Shorts topic about home
workouts and write the script". The skill makes Claude pick the topic from real searches and rewrite the script
until the checker passes.

## Tests

```
python -m pytest -q tests
```

## The full video

This kit ends at a checked script. **Faceless Shorts Autopilot** turns the same script into the finished vertical
video on your own computer: local AI voice, word-by-word captions, one picture per line, a sound on every cut and
-14 LUFS loudness. Demo, rendered by the tool and not edited afterwards:
https://www.youtube.com/shorts/Izv1LPne49E

Full version (paid): https://gltools.gumroad.com/l/uxggc?utm_source=github&utm_medium=readme&utm_campaign=shorts-autopilot

## License

MIT
