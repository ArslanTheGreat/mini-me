"""Compare the place manifest with the repo, so the repo can be the truth source.

TRUTH.md says `origin/main` wins. This tool gives that rule teeth. The place side
is `manifests/SHARED.json`: the names that must be in BETA before anyone saves.
The repo side is `projects/hidden-gems-beta/src`. A place name counts as held by
the repo when a file of that name is there, or when repo code builds that name.

Prints what the place has that the repo does not (drift), what the repo has that
the place does not (missing), and ends with TRUTH OK or TRUTH DRIFT. A name in
`manifests/PLACE-ONLY.md` counts as held: the repo holds a record of it, and the
row says it is still a debt. Such a name is reported as `place-only, recorded` and
kept out of drift. One that leaves the place-side list prints `gone from place`.
Without a snapshot the manifest alone is the place side, so nothing can be called
missing. A snapshot from `place_manifest.py snap` gives the real answer:
  python3 tools/truth_check.py [--snapshot FILE] [--manifest FILE]
Exits 1 on drift, 0 on TRUTH OK. A save gate refuses on exit 1.
"""
from __future__ import annotations

import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_MANIFEST = os.path.join(HERE, 'manifests', 'SHARED.json')
PLACE_ONLY = os.path.join(HERE, 'manifests', 'PLACE-ONLY.md')
SRC = os.path.join(HERE, 'projects', 'hidden-gems-beta', 'src')


def bare(path: str) -> str:
    """The name at the end of a place path, without wildcards."""
    name = path.rstrip('/').split('/')[-1]
    return name.strip('*').rstrip('_') if '*' in name else name


def repo_files() -> dict[str, str]:
    """Every repo file under src, keyed by its name without the extension."""
    found: dict[str, str] = {}
    for base, _, files in os.walk(SRC):
        for name in files:
            stem = os.path.splitext(name)[0]
            found.setdefault(stem, os.path.relpath(os.path.join(base, name), HERE))
    return found


def read_all() -> list[tuple[str, str]]:
    text = []
    for base, _, files in os.walk(SRC):
        for name in files:
            path = os.path.join(base, name)
            try:
                text.append((os.path.relpath(path, HERE),
                             open(path, encoding='utf-8', errors='replace').read()))
            except OSError:
                continue
    return text


def place_names(manifest_path: str, snapshot: str | None) -> list[str]:
    data = json.load(open(manifest_path, encoding='utf-8'))
    names: list[str] = []
    for key in ('ours', 'boofy'):
        names.extend(bare(p) for p in data.get(key, []))
    if snapshot:
        snap = json.load(open(snapshot, encoding='utf-8'))
        for path in snap.get('instances', {}):
            names.append(bare(path))
    seen, out = set(), []
    for name in names:
        if name and name not in seen:
            seen.add(name)
            out.append(name)
    return out


def place_only() -> list[str]:
    """Names in manifests/PLACE-ONLY.md: recorded in the repo, still a debt."""
    if not os.path.exists(PLACE_ONLY):
        return []
    names = []
    for line in open(PLACE_ONLY, encoding='utf-8'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 2 or not line.lstrip().startswith('|'):
            continue
        name = cells[0].strip('`')
        if name and name != 'name' and not set(name) <= set('-: '):
            names.append(name)
    return names


def built(name: str, text: list[str]) -> bool:
    """True when repo code builds this name, as `"Door_" .. key` builds Door_HollowLanterns."""
    if '_' not in name:
        return False
    prefix, rest = name.split('_', 1)
    if len(prefix) < 4:
        return False
    marker = '"%s_" ..' % prefix
    return any(marker in body and '"%s"' % rest in body for body in text)


def compare(manifest_path: str = DEFAULT_MANIFEST, snapshot: str | None = None) -> dict:
    files = repo_files()
    text = read_all()
    data = json.load(open(manifest_path, encoding='utf-8'))
    listed = [bare(p) for key in ('ours', 'boofy') for p in data.get(key, [])]
    places = place_names(manifest_path, snapshot)
    drift, held = [], []
    bodies = [body for _, body in text]
    recorded = place_only()
    for name in places:
        if name in recorded:
            continue
        if name in files or any(name in body for body in bodies) or built(name, bodies):
            held.append(name)
        else:
            drift.append(name)
    recorded_here = [name for name in recorded if name in places]
    gone = [name for name in recorded if name not in places]
    missing: list[str] = []
    if snapshot:
        snap = json.load(open(snapshot, encoding='utf-8'))
        in_place = {bare(p) for p in snap.get('instances', {})}
        missing = [name for name in listed if name not in in_place]
    return {'place': len(places), 'repo': len(files), 'drift': drift,
            'held': held, 'recorded': recorded_here, 'gone': gone,
            'missing': missing, 'ok': not drift}


def report(result: dict, stream=sys.stdout) -> None:
    print('truth: %d names on the place side, %d scripts in the repo'
          % (result['place'], result['repo']), file=stream)
    print('drift: %d name(s) the place has that the repo does not' % len(result['drift']),
          file=stream)
    for name in result['drift']:
        print('  - ' + name, file=stream)
    print('place-only, recorded: %d' % len(result['recorded']), file=stream)
    for name in result['gone']:
        print('gone from place: ' + name, file=stream)
    print('missing: %d script(s) the repo has that the place list does not'
          % len(result['missing']), file=stream)
    for name in result['missing']:
        print('  - ' + name, file=stream)
    print('TRUTH OK' if result['ok'] else 'TRUTH DRIFT', file=stream)


def main(argv: list[str]) -> int:
    manifest, snapshot = DEFAULT_MANIFEST, None
    if '--manifest' in argv:
        manifest = argv[argv.index('--manifest') + 1]
    if '--snapshot' in argv:
        snapshot = argv[argv.index('--snapshot') + 1]
    result = compare(manifest, snapshot)
    report(result)
    return 0 if result['ok'] else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
