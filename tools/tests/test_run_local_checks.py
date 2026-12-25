#!/usr/bin/env python3
"""Self-test for run_local_checks.py.

Pins how a caller's ``with:`` values become a check's inputs, which terms
directories check-term-links gets, which composite steps the runner runs,
and how the report ends,
since a wrong mapping would pass a check locally that CI then fails
(pds#485: a runner that ignored the default ``terms-from`` passed
check-term-links, and CI failed it on three terms).

Run it directly with ``python3`` (from the repository root, giving its path). Needs no pytest.
"""

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from run_local_checks import (  # noqa: E402
    check_inputs,
    expression_value,
    report,
    script_steps,
    step_env,
    terms_dirs,
)


def test_expression_value():
    assert expression_value(True) == "true"
    assert expression_value(False) == "false"
    assert expression_value("_extensions/**") == "_extensions/**"
    assert expression_value("${{ github.event_name == 'workflow_dispatch' }}") == "false"
    assert expression_value("${{ secrets.TOKEN }}") == ""


def test_check_inputs():
    action = {"inputs": {
        "base-ref": {"default": ""},
        "globs": {"default": "*.qmd"},
        "fail": {"default": "true"},
    }}
    inputs = check_inputs(action, {"globs": "*.qmd *.md", "fail": False}, "origin/main")
    assert inputs == {"base-ref": "origin/main", "globs": "*.qmd *.md", "fail": "false"}
    # A check with no base-ref input does not get one.
    assert "base-ref" not in check_inputs({"inputs": {}}, {}, "origin/main")


def test_terms_dirs():
    with tempfile.TemporaryDirectory() as root:
        repo = Path(root) / "pds"
        repo.mkdir()
        (Path(root) / "mds").mkdir()
        (Path(root) / "sds").mkdir()
        # The reusable workflow's default for pds is mds.
        assert terms_dirs({}, repo, None) == str(Path(root).resolve() / "mds")
        # A caller's terms-from replaces the default.
        named = terms_dirs({"terms-from": "Morrison-Lab/sds"}, repo, None)
        assert named == str(Path(root).resolve() / "sds")
        assert terms_dirs({"terms-from": "none"}, repo, None) == ""
        assert terms_dirs({}, repo, "/x /y") == "/x /y"
        # A missing clone stops the run rather than loading no terms.
        try:
            terms_dirs({"terms-from": "Morrison-Lab/lds"}, repo, None)
        except SystemExit:
            pass
        else:
            raise AssertionError("a missing terms clone did not stop the run")


def test_step_env_and_script_steps():
    step = {
        "run": 'python3 "$GITHUB_ACTION_PATH/check.py"',
        "env": {
            "CX_BASE_REF": "${{ inputs.base-ref }}",
            "CX_FIXED": "1",
            "CX_OTHER": "${{ github.token }}",
        },
    }
    action = {"runs": {"steps": [
        {"uses": "actions/setup-python@v5"},
        {"run": "pip install -r requirements.txt"},
        step,
    ]}}
    assert script_steps(action) == [step]
    env = step_env(step, {"base-ref": "origin/main"})
    assert env == {"CX_BASE_REF": "origin/main", "CX_FIXED": "1"}


def test_report():
    results = [
        ("check-a", "ok", ""),
        ("check-b", "FAIL", "::warning::x"),
        ("check-c", "SKIPPED", "needs lychee"),
    ]
    lines, code = report(results)
    assert code == 1
    # A failing run ends by naming its failures, not with the ok line.
    assert lines[-1] == "FAILED (1): check-b"
    assert "ok (1): check-a" in lines
    assert "skipped check-c: needs lychee; CI runs it" in lines
    lines, code = report([("check-a", "ok", "")])
    assert code == 0
    assert lines == ["ok (1): check-a"]


def main():
    tests = [value for name, value in globals().items() if name.startswith("test_")]
    for test in tests:
        test()
    print(f"ok: {len(tests)} tests")


if __name__ == "__main__":
    main()
