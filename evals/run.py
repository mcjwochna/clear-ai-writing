#!/usr/bin/env python3
"""Run the skill on evals/cases.json with the Claude Code CLI and grade the replies.

Usage: run.py [--model MODEL] [--out DIR] [CASE_ID ...]
Each case runs in a temporary project that contains only this skill.
The checks cover form. Read the replies in DIR to judge the meaning.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINTER = ROOT / "scripts" / "ste-lint.py"
NOTES = ("Kept as-is:", "Ambiguous:", "Conflict:", "Not linted:", "Mode:")


def prose(reply):
    # A diff table quotes the bad original on purpose, so the linter must not see it.
    lines = [l for l in reply.splitlines() if not l.lstrip("> ").startswith(("|", "```") + NOTES)]
    return "\n".join(lines).strip()


def grade(case, reply):
    text = prose(reply)
    failed = [f"missing /{p}/" for p in case["must"] if not re.search(p, reply, re.M)]
    failed += [f"contains /{p}/" for p in case["must_not"] if re.search(p, text, re.I)]
    if re.search(r"^Not linted:|(could not|couldn't) run the linter", reply, re.M):
        failed.append("the skill did not run its linter")
    if not reply.splitlines()[-1:] or not reply.splitlines()[-1].lstrip("> ").startswith("Mode:"):
        failed.append("the Mode: line is not last")
    if case.get("one_paragraph") and "\n" in text:
        failed.append("more than one paragraph")
    lint = subprocess.run([sys.executable, "-I", str(LINTER)], input=text,
                          capture_output=True, text=True, encoding="utf-8")
    if lint.returncode:
        failed.append("linter: " + (lint.stdout + lint.stderr).strip())
    return failed


def run_case(case, model, project):
    result = subprocess.run(
        [shutil.which("claude"), "-p", "--model", model, "--setting-sources", "project",
         "--strict-mcp-config", "--allowedTools", "Skill,Read,Bash(python:*),Bash(python3:*)"],
        input=case["prompt"], cwd=project, capture_output=True, text=True, encoding="utf-8", timeout=180)
    if result.returncode:
        return result.stdout, [f"claude failed: {(result.stderr or result.stdout).strip()[:300]}"]
    return result.stdout.strip(), grade(case, result.stdout.strip())


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("cases", nargs="*")
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if not shutil.which("claude"):
        sys.exit("The Claude Code CLI ('claude') is not on PATH.")
    cases = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
    if unknown := set(args.cases) - {c["id"] for c in cases}:
        sys.exit(f"Unknown case: {', '.join(sorted(unknown))}")
    cases = [c for c in cases if not args.cases or c["id"] in args.cases]
    out = args.out or Path(tempfile.mkdtemp(prefix="clear-ai-writing-replies-"))
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as project:
        shutil.copytree(ROOT, Path(project) / ".claude/skills/clear-ai-writing",
                        ignore=shutil.ignore_patterns("evals", ".git", "__pycache__"))
        with ThreadPoolExecutor(8) as pool:
            results = list(pool.map(lambda c: run_case(c, args.model, project), cases))
    for case, (reply, failed) in zip(cases, results):
        (out / f"{case['id']}.md").write_text(reply, encoding="utf-8")
        print("PASS" if not failed else "FAIL", case["id"])
        for reason in failed:
            print("    ", reason)
    passed = sum(not failed for _, failed in results)
    print(f"{passed}/{len(cases)} cases passed. Replies: {out}")
    sys.exit(passed != len(cases))


if __name__ == "__main__":
    main()
