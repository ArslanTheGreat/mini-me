"""Run every cookbook page, print the table, stamp the numbers into the files, write the doc.

    bash scripts/blender/run_blender.sh --background --gpu-backend vulkan \
        --python scripts/blender/cookbook/run_all.py

Each page builds the same 10k-face mesh twice, once by the fast route and once by the slow one,
and the seconds are written back into that page's docstring. `docs/blender-cookbook.md` is then
generated from the same docstrings, so the document cannot drift from the code.
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, HERE)

import bpy  # noqa: E402

DOC = os.path.join(ROOT, "docs", "blender-cookbook.md")
JSON_OUT = os.path.join(ROOT, "docs", "blender-cookbook.json")

MEASURED = re.compile(r"Measured on a 10k-face mesh: fast [0-9.]+ s, slow [0-9.]+ s\.")


def pages():
    return sorted(name for name in os.listdir(HERE) if re.match(r"^\d\d_.*\.py$", name))


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def stamp(path, record):
    text = open(path, encoding="utf-8").read()
    line = ("Measured on a 10k-face mesh: fast %.3f s, slow %.3f s." %
            (record["fast_s"], record["slow_s"]))
    if MEASURED.search(text):
        text = MEASURED.sub(line, text)
    else:
        text = text.replace("fast {FAST} s, slow {SLOW} s", line)
        text = text.replace("Measured on a 10k-face mesh: fast {FAST} s, slow {SLOW} s.", line)
    open(path, "w", encoding="utf-8").write(text)


def docstring(text):
    match = re.search(r'^\s*"""(.*?)"""', text, re.S)
    return match.group(1).strip() if match else ""


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    records = []
    for name in pages():
        path = os.path.join(HERE, name)
        try:
            module = load(path)
            record = module.demo()
        except Exception as exc:  # one page must not stop the other twenty-one
            import traceback
            traceback.print_exc()
            print(f"[cook] {name} FAILED: {exc}", flush=True)
            records.append({"key": name[:-3], "title": "FAILED " + name, "tris": 0,
                            "fast_s": 0.0, "slow_s": 0.0, "ratio": 0.0, "file": name})
            continue
        record["file"] = name
        record["title"] = getattr(module, "TITLE", record["key"])
        stamp(path, record)
        records.append(record)

    print("\n| technique | tris | fast s | slow s | times faster |")
    print("|---|---|---|---|---|")
    for r in records:
        print(f"| {r['title']} | {r['tris']} | {r['fast_s']:.3f} | {r['slow_s']:.3f} | {r['ratio']}x |")

    with open(JSON_OUT, "w", encoding="utf-8") as handle:
        json.dump(records, handle, indent=2)
        handle.write("\n")

    lines = ["# The Blender cookbook", "",
             "Every page below is a runnable file in `scripts/blender/cookbook/`. Each one builds the",
             "same mesh of about 10,000 faces twice: once by the route we now use, and once by the",
             "route we avoid, and reports both times. The numbers are from the run that wrote this",
             "file, on the build machine, with Blender 4.5 LTS in background mode.", "",
             "Run them all:", "", "```bash",
             "bash scripts/blender/run_blender.sh --background --gpu-backend vulkan \\",
             "  --python scripts/blender/cookbook/run_all.py", "```", "",
             "| technique | triangles | fast route | slow route | slow / fast |",
             "|---|---|---|---|---|"]
    for r in records:
        lines.append(f"| {r['title']} | {r['tris']:,} | {r['fast_s']:.3f} s | {r['slow_s']:.3f} s | {r['ratio']}x |")
    for name in pages():
        text = open(os.path.join(HERE, name), encoding="utf-8").read()
        body = docstring(text)
        title = body.split("\n", 1)[0].strip().rstrip(".")
        lines += ["", f"## {title}", "", "`scripts/blender/cookbook/" + name + "`", "", body, ""]
    os.makedirs(os.path.dirname(DOC), exist_ok=True)
    with open(DOC, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines).rstrip() + "\n")
    print(f"[cook] wrote {DOC} and {JSON_OUT}")
    return records


if __name__ == "__main__":
    main()
