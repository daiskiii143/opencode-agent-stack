#!/usr/bin/env python3
"""
verify_code.py - Anti-hallucination code verification script.
Validates syntax of Python (.py) using ast.parse() and JavaScript (.js, .mjs, .cjs) using node --check.
Exits with code 0 if all files pass, or code 1 if any file fails syntax check.
"""

import ast
import os
import shutil
import subprocess
import sys


def verify_python(path: str) -> bool:
    """Check Python file using ast.parse."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            source = f.read()
        ast.parse(source, filename=path)
        print(f"[PASS] Python AST Check: {path}")
        return True
    except SyntaxError as e:
        print(f"[FAIL] Python Syntax Error in {path} (line {e.lineno}, col {e.offset}): {e.msg}")
        return False
    except Exception as e:
        print(f"[FAIL] Error reading/parsing {path}: {e}")
        return False


def verify_javascript(path: str) -> bool:
    """Check JavaScript file using node --check."""
    node_cmd = shutil.which("node")
    if not node_cmd:
        print(f"[WARN] 'node' binary not found. Skipping JS check for: {path}")
        return True

    try:
        res = subprocess.run(
            [node_cmd, "--check", path],
            capture_output=True,
            text=True,
        )
        if res.returncode == 0:
            print(f"[PASS] Node Check: {path}")
            return True
        else:
            print(f"[FAIL] JS Syntax Error in {path}:\n{res.stderr.strip()}")
            return False
    except Exception as e:
        print(f"[FAIL] Failed executing node --check on {path}: {e}")
        return False


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 verify_code.py <file1> [file2 ...]")
        sys.exit(1)

    files = sys.argv[1:]
    all_passed = True

    for file_path in files:
        if not os.path.exists(file_path):
            print(f"[FAIL] File not found: {file_path}")
            all_passed = False
            continue

        ext = os.path.splitext(file_path)[1].lower()
        if ext == ".py":
            if not verify_python(file_path):
                all_passed = False
        elif ext in [".js", ".mjs", ".cjs"]:
            if not verify_javascript(file_path):
                all_passed = False
        else:
            print(f"[INFO] Skipping unsupported file type ({ext}): {file_path}")

    if not all_passed:
        print("\n[RESULT] Verification FAILED. Please correct errors above.")
        sys.exit(1)

    print("\n[RESULT] All files passed verification.")
    sys.exit(0)


if __name__ == "__main__":
    main()
