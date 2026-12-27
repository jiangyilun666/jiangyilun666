#!/usr/bin/env python3
"""Zero-dependency CI checks for the profile/docs repository.

Checks: UTF-8 decode, no merge-conflict markers, local Markdown link targets
exist, and Python scripts compile. External URLs are not fetched in CI.
"""
from __future__ import annotations

import py_compile
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DOCS = ["README.md", "SECURITY-REPORT.md"]
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
LOCAL_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:", "javascript:")


def check_markdown() -> int:
    errors = 0
    for name in DOCS:
        p = ROOT / name
        if not p.exists():
            print(f"MISSING {name}")
            errors += 1
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            print(f"NOT UTF-8 {name}: {exc}")
            errors += 1
            continue
        for marker in ("<<<<<<<", ">>>>>>>"):
            if marker in text:
                print(f"CONFLICT MARKER {name}: {marker}")
                errors += 1
        for target in LINK.findall(text):
            if target.startswith(LOCAL_SCHEMES) or target.startswith("#") or target.startswith("//"):
                continue
            path_part = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not path_part:
                continue
            resolved = (ROOT / path_part.lstrip("/")) if path_part.startswith("/") else (p.parent / path_part)
            if not resolved.exists():
                print(f"BROKEN LOCAL LINK {name}: {target}")
                errors += 1
    return errors


def main() -> int:
    errors = check_markdown()
    for script in sorted((ROOT / "scripts").glob("*.py")):
        try:
            py_compile.compile(str(script), doraise=True)
        except py_compile.PyCompileError as exc:
            print(f"PY COMPILE FAIL {script}: {exc}")
            errors += 1
    if errors:
        print(f"FAILED: {errors} issue(s)")
        return 1
    print("OK: docs UTF-8, no conflict markers, local links exist, scripts compile")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
