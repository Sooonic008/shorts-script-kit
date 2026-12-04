"""No network, no model:  python -m pytest -q tests"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from shorts_script_kit import check, script_check  # noqa: E402

GOOD = json.loads((ROOT / "examples" / "script.example.json").read_text(encoding="utf-8"))


def test_example_script_passes():
    assert script_check.problems(GOOD) == []


def test_long_hook_is_flagged():
    bad = {**GOOD, "hook": "Here is a really long hook that goes on and on and nobody will ever watch it to the end"}
    assert any("hook has" in p for p in script_check.problems(bad))


def test_monotone_rhythm_is_flagged():
    flat = {**GOOD, "sentences": ["This one is five words.", "That one is five words.", "Here are five more words.",
                                  "And here five again now."]}
    assert any("rhythm" in p for p in script_check.problems(flat))


def test_income_promise_is_flagged():
    assert any("hype" in p for p in script_check.problems({**GOOD, "cta": "Make $500 a day with this, guaranteed."}))


def test_overlong_script_is_flagged():
    assert any("cut to under" in p for p in script_check.problems({**GOOD, "sentences": GOOD["sentences"] * 12}))


def test_cli_exit_codes(tmp_path, capsys):
    ok = tmp_path / "ok.json"
    ok.write_text(json.dumps({"script": GOOD}), encoding="utf-8")
    assert check.main([str(ok)]) == 0
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({**GOOD, "cta": ""}), encoding="utf-8")
    assert check.main([str(bad)]) == 1
    assert "cta is empty" in capsys.readouterr().out
