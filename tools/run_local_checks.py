#!/usr/bin/env python3
# check-one-function-per-file: allow-multiple
"""Run the pull-request checks of Morrison-Lab/gha locally, before a push.

pds#553, pds#485: CI runs gha's diff-scoped checks on every pull request,
and pds had no way to run them before pushing.

This script runs, from a clone of gha, against a base ref (``origin/main``
by default):

1. gha's ``content-checks`` bundle, with this repository's
   ``.github/content-checks.yml``, as ``content-checks.yml`` does in CI;
2. every other workflow in ``.github/workflows/`` whose job calls a gha
   ``check-*`` reusable workflow, with the environment its composite action
   would get: the action's input defaults, then the caller's ``with:``
   values, with ``base-ref`` set to the base ref.

For ``check-term-links`` it loads the terms of the sites the reusable
workflow would clone. A caller's ``terms-from`` names them; left empty, the
reusable workflow's own default for this repository applies (mds for pds).
Each site is read from a clone beside this checkout (``../mds``), or from
``--terms-dirs``.

A check that needs CI context (lychee, a network fetch of DOIs, rendered
pages, secrets) is skipped and named. A ``${{ }}`` expression in a ``with:``
value is read as it would be on a pull request: ``github.event_name ==
'workflow_dispatch'`` is false, and any other expression is empty.

Usage, from the repository root::

    python3 tools/run_local_checks.py [--gha ../gha] [--base origin/main]
        [--only NAME ...] [--terms-dirs "DIR DIR"]

Commit first: the diff-scoped checks read committed changes, and skip
untracked files. The exit status is 1 when any check fails or prints a
warning annotation, since the annotation gate fails a pull request on one.
"""

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

# Checks that need CI context, so a local run cannot stand in for CI.
CI_ONLY = {
    "check-links": "needs lychee and the network",
    "check-bibliography-dois": "fetches every DOI over the network",
    "check-equation-renders": "needs the rendered site",
    "check-pdf-margins": "needs the rendered PDF handouts",
    "check-dependency-graph": "needs the rendered site",
    "check-secrets": "runs a secret scanner on CI",
    "check-junk-files": "checks the files of the pull request event",
    "check-caller-permissions": "checks workflow permissions on CI",
    "check-orphaned-submodules": "reads the submodule state on CI",
}

# The default terms-from sites of gha's check-term-links.yml, by repository
# (its "Fetch prerequisite sites for their terms" step).
DEFAULT_TERMS_FROM = {
    "pds": ["mds"],
    "sds": ["mds", "pds"],
    "ids": ["mds", "pds"],
    "itds": ["mds", "pds"],
}

CALLER_RE = re.compile(r"Morrison-Lab/gha/\.github/workflows/(check-[\w-]+)\.yml@")
INPUT_RE = re.compile(r"\$\{\{\s*inputs\.([\w-]+)\s*\}\}")


def expression_value(value):
    """Read a caller's `with:` value as it would be on a pull request."""
    if isinstance(value, bool):
        return "true" if value else "false"
    text = str(value)
    if "${{" not in text:
        return text
    if "workflow_dispatch" in text:
        return "false"
    return ""


def caller_checks(workflows_dir):
    """Yield (check name, `with:` mapping) for each gha check-* caller."""
    for path in sorted(Path(workflows_dir).glob("*.y*ml")):
        doc = yaml.safe_load(path.read_text()) or {}
        for job in (doc.get("jobs") or {}).values():
            match = CALLER_RE.match(job.get("uses") or "")
            if match:
                yield match.group(1), job.get("with") or {}


def check_inputs(action, with_values, base_ref):
    """Merge an action's input defaults with a caller's `with:` values."""
    declared = action.get("inputs") or {}
    inputs = {
        name: expression_value((spec or {}).get("default", ""))
        for name, spec in declared.items()
    }
    for name, value in with_values.items():
        inputs[name] = expression_value(value)
    if "base-ref" in inputs:
        inputs["base-ref"] = base_ref
    return inputs


def terms_dirs(with_values, repo_root, override):
    """Return the terms directories check-term-links would load."""
    if override is not None:
        return override
    sites = str(with_values.get("terms-from") or "").split()
    if sites == ["none"]:
        return ""
    if not sites:
        sites = DEFAULT_TERMS_FROM.get(Path(repo_root).resolve().name, [])
    names = [site.split("/")[-1] for site in sites]
    dirs = [str(Path(repo_root).resolve().parent / name) for name in names]
    missing = [d for d in dirs if not Path(d).is_dir()]
    if missing:
        sys.exit(f"check-term-links needs clones of {', '.join(missing)}; "
                 "clone them, or pass --terms-dirs")
    return " ".join(dirs)


def step_env(step, inputs):
    """Build a composite step's environment from the resolved inputs."""
    env = {}
    for name, value in (step.get("env") or {}).items():
        text = str(value)
        match = INPUT_RE.fullmatch(text.strip())
        if match:
            env[name] = inputs.get(match.group(1), "")
        elif "${{" not in text:
            env[name] = text
    return env


def script_steps(action):
    """Return the action's steps that run its own Python or R script."""
    steps = action.get("runs", {}).get("steps", [])
    return [
        step for step in steps
        if "GITHUB_ACTION_PATH" in step.get("run", "")
        and re.search(r"\b(python3|Rscript)\b", step.get("run", ""))
    ]


def run_step(step, env, repo_root):
    """Run one composite step; return (flagged, output)."""
    proc = subprocess.run(
        ["bash", "-c", step["run"]],
        cwd=repo_root, env=env, capture_output=True, text=True,
    )
    output = (proc.stdout + proc.stderr).strip()
    flagged = proc.returncode != 0 or "::warning" in output or "::error" in output
    return flagged, output


def run_caller(name, with_values, args):
    """Run one caller's check; return (status, output)."""
    action_path = Path(args.gha) / name / "action.yml"
    if not action_path.exists():
        return "NO ACTION", f"{action_path} does not exist"
    action = yaml.safe_load(action_path.read_text())
    inputs = check_inputs(action, with_values, args.base)
    if name == "check-term-links":
        inputs["terms-dirs"] = terms_dirs(with_values, ".", args.terms_dirs)
    steps = script_steps(action)
    if not steps:
        return "NOT RUN", "the action has no script step this runner can run"
    outputs = []
    flagged = False
    for step in steps:
        env = dict(os.environ)
        env.update(step_env(step, inputs))
        env["GITHUB_ACTION_PATH"] = str(action_path.parent.resolve())
        env["GITHUB_WORKSPACE"] = str(Path(".").resolve())
        step_flagged, output = run_step(step, env, ".")
        flagged = flagged or step_flagged
        outputs.append(output)
    return ("FAIL" if flagged else "ok"), "\n".join(outputs)


def run_bundle(args):
    """Run gha's content-checks bundle; return (status, output)."""
    script = Path(args.gha) / "content-checks" / "run-content-checks.py"
    command = [sys.executable, str(script), "--base-ref", args.base]
    config = Path(".github/content-checks.yml")
    if config.exists():
        command += ["--config", str(config)]
    proc = subprocess.run(command, capture_output=True, text=True)
    output = (proc.stdout + proc.stderr).strip()
    flagged = proc.returncode != 0 or "::warning" in output or "::error" in output
    # The bundle prints a group per check; keep only its findings.
    findings = [
        line for line in output.splitlines()
        if line.startswith(("::error", "::warning")) or "| FAIL |" in line
    ]
    return ("FAIL" if flagged else "ok"), "\n".join(findings) or output


def parse_args(argv):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--gha", default="../gha", help="a clone of Morrison-Lab/gha")
    parser.add_argument("--base", default="origin/main", help="the ref to diff against")
    parser.add_argument("--only", nargs="*", default=[], help="run only these checks")
    parser.add_argument("--terms-dirs", default=None,
                        help="space-separated terms directories for check-term-links")
    return parser.parse_args(argv)


def selected(name, only):
    return not only or name in only


def main(argv=None):
    args = parse_args(argv)
    if not Path(args.gha, "content-checks").is_dir():
        sys.exit(f"{args.gha} is not a clone of Morrison-Lab/gha; pass --gha")
    results = []
    if selected("content-checks", args.only):
        results.append(("content-checks",) + run_bundle(args))
    for name, with_values in caller_checks(".github/workflows"):
        if not selected(name, args.only):
            continue
        if name in CI_ONLY:
            results.append((name, "SKIPPED", CI_ONLY[name]))
            continue
        results.append((name,) + run_caller(name, with_values, args))
    if args.only and not results:
        sys.exit(f"no check matches --only {' '.join(args.only)}")
    lines, code = report(results)
    print("\n".join(lines))
    return code


def report(results):
    """Return the report lines and the exit code; a failure is named last."""
    lines = []
    for name, status, output in results:
        if status not in ("ok", "SKIPPED"):
            lines += [f"=== {name}: {status}", output]
    for name, status, reason in results:
        if status == "SKIPPED":
            lines.append(f"skipped {name}: {reason}; CI runs it")
    passed = [name for name, status, _ in results if status == "ok"]
    lines.append(f"ok ({len(passed)}): {', '.join(passed)}")
    failed = [name for name, status, _ in results if status not in ("ok", "SKIPPED")]
    if failed:
        lines.append(f"FAILED ({len(failed)}): {', '.join(failed)}")
    return lines, 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
