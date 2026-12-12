"""A manifest of what must be in a place, so a save cannot quietly drop someone's work.

Pass 122: Boofy's save at BETA version 251 wrote over the travel doors. This tool
takes a full picture of a place before a save and compares it after, and it checks
one shared list of paths that must be present before anyone saves.

Usage:
  python3 tools/place_manifest.py snap <session> <out.json>
  python3 tools/place_manifest.py check <session> [--manifest manifests/SHARED.json]
  python3 tools/place_manifest.py diff <before.json> <after.json>

<session> is a Studio session id from the bridge, full or the first 8 characters.
check exits 1 when a listed path is missing or the truth check reports drift,
so it can stop a save.
diff exits 1 when the after picture lost anything the before picture had.
"""
from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, 'scripts'))
from playtest.bridge import call  # noqa: E402
from playtest.studio_mcp_capture import result_text  # noqa: E402
from truth_check import compare as truth_compare, report as truth_report  # noqa: E402

DEFAULT_MANIFEST = os.path.join(HERE, 'manifests', 'SHARED.json')

# The bridge cuts a long answer, so the walk is read in pages. One page is 800 instances.
WALK = r'''
local function rel(inst)
  local parts = {}
  local cur = inst
  while cur and cur ~= game do
    table.insert(parts, 1, cur.Name)
    cur = cur.Parent
  end
  return table.concat(parts, "/")
end
local all = {}
local function walk(inst)
  for _, d in ipairs(inst:GetChildren()) do
    local bytes = -1
    if d:IsA("BaseScript") or d:IsA("ModuleScript") then
      local ok, src = pcall(function() return #d.Source end)
      bytes = ok and src or -1
    end
    table.insert(all, string.format("%s\t%s\t%d\t%d", rel(d), d.ClassName, #d:GetChildren(), bytes))
    walk(d)
  end
end
walk(game)
local slice = {}
for i = __FROM__ + 1, math.min(#all, __FROM__ + __COUNT__) do
  table.insert(slice, all[i])
end
return tostring(#all) .. "\n" .. table.concat(slice, "\n")
'''
PAGE = 800


def studios() -> list[dict]:
    raw = result_text(call('list_roblox_studios', timeout=60))
    try:
        return json.loads(raw).get('studios', [])
    except ValueError:
        raise SystemExit('the bridge did not answer with a session list: ' + raw[:200])


def resolve_session(prefix: str) -> str:
    opened = studios()
    hits = [s for s in opened if str(s.get('id', '')).startswith(prefix)]
    if len(hits) == 1:
        return hits[0]['id']
    if not hits:
        raise SystemExit('no open Studio session starts with ' + prefix + '; open ones: '
                         + ', '.join(str(s.get('id', ''))[:8] for s in opened))
    raise SystemExit(prefix + ' matches more than one session: '
                     + ', '.join(str(s.get('id', ''))[:8] for s in hits))


def luau(session: str, code: str, timeout: int = 180) -> str:
    return result_text(call('execute_luau', datamodel_type='Edit', code=code,
                            studio_id=session, timeout=timeout))


def snapshot(session: str) -> dict:
    sid = resolve_session(session)
    entries: dict = {}
    total, seen = None, 0
    while total is None or seen < total:
        code = WALK.replace('__FROM__', str(seen)).replace('__COUNT__', str(PAGE))
        raw = luau(sid, code)
        head, _, body = raw.partition('\n')
        total = int(head.strip())
        rows = [line for line in body.splitlines() if line.strip()]
        if not rows:
            break
        for line in rows:
            path, cls, children, bytes_ = line.split('\t')
            row = {'class': cls, 'children': int(children),
                   'source_bytes': None if int(bytes_) < 0 else int(bytes_)}
            if path in entries:  # two parts can share a path; the snapshot keeps one row and counts them
                entries[path]['count'] += 1
            else:
                row['count'] = 1
                entries[path] = row
            seen += 1
    place = luau(sid, 'return tostring(game.PlaceId)').strip()
    return {'place_id': place, 'session': sid, 'count': sum(e['count'] for e in entries.values()),
            'paths': len(entries), 'instances': entries}


def matches(entries: dict, pattern: str) -> list[str]:
    """A plain path must be there. `*` matches the rest of one name, `**` skips any number of folders."""
    if '*' not in pattern:
        return [pattern] if pattern in entries else []
    parts = pattern.split('/')
    regex = ''
    for i, part in enumerate(parts):
        if part == '**':
            regex += '(?:[^/]+/)*'
            continue
        regex += re.escape(part[:-1]) + '[^/]*' if part.endswith('*') else re.escape(part)
        if i < len(parts) - 1:
            regex += '/'
    hit = re.compile('^' + regex + '$')
    return [p for p in entries if hit.match(p)]


def wanted(manifest_path: str) -> list[str]:
    data = json.load(open(manifest_path, encoding='utf-8'))
    paths: list[str] = []
    for key in ('ours', 'boofy'):
        paths.extend(data.get(key, []))
    return paths


def cmd_snap(args: list[str]) -> int:
    if len(args) != 2:
        raise SystemExit('usage: place_manifest.py snap <session> <out.json>')
    data = snapshot(args[0])
    out = args[1]
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    json.dump(data, open(out, 'w', encoding='utf-8'), indent=1)
    scripts = sum(1 for e in data['instances'].values() if e['source_bytes'] is not None)
    print('snap: place %s, %d instances on %d paths, %d scripts with a byte count -> %s'
          % (data['place_id'], data['count'], data['paths'], scripts, out))
    return 0


def cmd_check(args: list[str]) -> int:
    if not args:
        raise SystemExit('usage: place_manifest.py check <session> [--manifest file]')
    manifest = DEFAULT_MANIFEST
    if '--manifest' in args:
        i = args.index('--manifest')
        manifest = args[i + 1]
        args = args[:i] + args[i + 2:]
    data = snapshot(args[0])
    entries = data['instances']
    missing, present = [], []
    for pattern in wanted(manifest):
        if matches(entries, pattern):
            present.append(pattern)
        else:
            missing.append(pattern)
    print('check: place %s, session %s' % (data['place_id'], data['session'][:8]))
    print('check: %d of %d paths present' % (len(present), len(present) + len(missing)))
    if missing:
        print('check: MISSING')
        for path in missing:
            print('  - ' + path)
        return 1
    truth = truth_compare(manifest, None)
    truth_report(truth)
    if not truth['ok']:
        print('check: the gate refuses the save: the place has names the repo does not')
        for name in truth['drift']:
            print('  - ' + name)
        return 1
    print('check: every listed path is in the place and the truth check passes; a save may go ahead')
    return 0


def cmd_diff(args: list[str]) -> int:
    if len(args) != 2:
        raise SystemExit('usage: place_manifest.py diff <before.json> <after.json>')
    before = json.load(open(args[0], encoding='utf-8'))
    after = json.load(open(args[1], encoding='utf-8'))
    a = before.get('instances', {})
    b = after.get('instances', {})
    lost = [p for p in a if p not in b]
    changed = [p for p in a if p in b
               and a[p].get('source_bytes') != b[p].get('source_bytes')]
    added = [p for p in b if p not in a]
    print('diff: before place %s (%d), after place %s (%d)'
          % (before.get('place_id'), len(a), after.get('place_id'), len(b)))
    print('diff: lost %d, added %d, script bytes changed %d' % (len(lost), len(added), len(changed)))
    for path in lost:
        print('  lost  ' + path)
    for path in changed:
        print('  bytes %s: %s -> %s' % (path, a[path].get('source_bytes'), b[path].get('source_bytes')))
    return 1 if lost else 0


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    cmd, args = argv[0], argv[1:]
    if cmd == 'snap':
        return cmd_snap(args)
    if cmd == 'check':
        return cmd_check(args)
    if cmd == 'diff':
        return cmd_diff(args)
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
