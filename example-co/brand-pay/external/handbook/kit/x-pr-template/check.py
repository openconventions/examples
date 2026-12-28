#!/usr/bin/env python3
"""The own check x-pr-template of Example Co (rule AGT-3): .github/pull_request_template.md of a
repository with code exists and keeps the heading of the option pr_section, under which it asks
whether a change follows the rules it touches or lists its deviation in repository.toml. It looks at
the heading only, not at the question below it.

    python3 check.py <repository> [--options <JSON object>]

Prints one findings object and exits with 0, 1 or 2 (spec/tooling.md of common); reads only. AGT-3
is a SHOULD rule, so its findings are warnings (spec/kit.md of handbook-base): a MUST rule would
get errors.
"""

import json
import sys
from pathlib import Path

ID = "x-pr-template"
TEMPLATE = ".github/pull_request_template.md"


def result(target, findings, ok=True):
    print(json.dumps({"tool": ID, "version": "0.0.0", "command": "check", "target": target, "ok": ok,
                      "findings": findings}, indent=2, ensure_ascii=False))


def usage(target, message):
    """A wrong command line: one error and exit code 2."""
    result(target, [{"level": "error", "where": "command line", "message": message,
                     "hint": "Run python3 check.py <repository> [--options <JSON object>]."}], ok=False)
    return 2


def main(argv):
    args = argv[1:]
    if len(args) not in (1, 3) or (len(args) == 3 and args[1] != "--options"):
        return usage(" ".join(args[:1]), "expects <repository> [--options <JSON object>]")
    if not Path(args[0]).is_dir():
        return usage(args[0], "expects the folder of a repository")
    try:
        options = json.loads(args[2]) if len(args) == 3 else {}
    except ValueError:
        return usage(args[0], "--options is no JSON object")
    if not isinstance(options, dict) or not isinstance(options.get("pr_section", ""), str):
        return usage(args[0], "--options is no JSON object with a text pr_section")
    section = options.get("pr_section", "## Handbook")
    template, findings = Path(args[0]) / TEMPLATE, []
    if not template.is_file():
        findings.append({"level": "warning", "where": TEMPLATE, "message": "is missing",
                         "hint": "Run handbook.py apply, which copies the template of x-pr-checklist."})
    elif section not in template.read_text(encoding="utf-8").splitlines():
        findings.append({"level": "warning", "where": TEMPLATE, "message": f"has no heading '{section}'",
                         "hint": f"Put the section '{section}' of x-pr-checklist back into {TEMPLATE}."})
    result(args[0], findings)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
