#!/usr/bin/env python3
"""Run the Luau parse audit and the Luau module audit together (Pass 114, TEST ONLY).

One command runs both audits and ends with exactly one final OK or FAIL line:
    python3 scripts/luau_audits.py

Exit code is 0 only when both audits pass (OK); any parse or module fault exits 1 (FAIL).
The individual audits still write their own capture logs; this wrapper also writes a
combined log to captures/pickaxe-feel-pass114/luau-audits.log.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LOG = ROOT / "captures" / "pickaxe-feel-pass114" / "luau-audits.log"


def run(command: list[str]) -> tuple[int, list[str]]:
    proc = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
    output = (proc.stdout + proc.stderr).splitlines()
    return proc.returncode, output


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the Luau parse audit and module audit.")
    parser.add_argument("--log", default=str(DEFAULT_LOG), help="combined capture log path")
    parser.add_argument("--parse-log", default=None, help="optional parse audit log path")
    parser.add_argument("--module-log", default=None, help="optional module audit log path")
    args = parser.parse_args()

    parse_cmd = [sys.executable, "scripts/test/luau_parse_audit.py"]
    module_cmd = [sys.executable, "scripts/test/luau_module_audit.py"]
    if args.parse_log:
        parse_cmd += ["--log", args.parse_log]
    if args.module_log:
        module_cmd += ["--log", args.module_log]

    lines = ["# Combined Luau audits: parse audit then module audit (Pass 114, TEST ONLY)"]
    parse_code, parse_out = run(parse_cmd)
    lines.append("## parse audit (scripts/test/luau_parse_audit.py)")
    lines.extend(parse_out)
    module_code, module_out = run(module_cmd)
    lines.append("## module audit (scripts/test/luau_module_audit.py)")
    lines.extend(module_out)
    unused_count = None
    for line in module_out:
        match = re.search(r"\bunused=(\d+)\b", line)
        if match:
            unused_count = int(match.group(1))
    if unused_count is None:
        warning = "UNUSED WARNING: count unavailable; see docs/UNUSED-MODULES.md (warning only, not a failure)"
    else:
        warning = "UNUSED WARNING: %d modules nothing requires; see docs/UNUSED-MODULES.md (warning only, not a failure)" % unused_count
    lines.append(warning)
    ok = parse_code == 0 and module_code == 0
    final = "LUAU AUDITS OK" if ok else "LUAU AUDITS FAIL"
    lines.append(final)

    log_path = Path(args.log)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:-1]))
    print("log: %s" % log_path)
    # The last line the command prints must be the single OK or FAIL line.
    print(final)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
