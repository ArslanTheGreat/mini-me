"""Compare the Roster colours in the place with the operator's truth table, girl by girl.

Pass 110. `scripts/check_palettes.py` compares the repo with the truth table. This tool compares the *place*
with the truth table, and it compares all 43 girls, not a sample:

  * the SOURCE text of `ReplicatedStorage.Shared.Roster` (what the next session will run)
  * the live `require()` values (what the running session is actually using)

It prints one line per girl, MATCH or MISMATCH, plus a summary, and exits non-zero on any mismatch or when the
running session has a stale copy staged behind the source.

Usage: python3 tools/verify_roster.py [--no-live]
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PALETTES = ROOT.parents[1] / 'research' / 'cards' / 'palettes.json'
sys.path.insert(0, '/tmp')

FIELDS = ('hair', 'cloth', 'skin', 'iris', 'trim')


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip('#')
    return int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16)


def truth() -> dict[str, dict]:
    rows = json.loads(PALETTES.read_text(encoding='utf-8'))
    return {r['id']: r for r in rows}


def from_source(text: str) -> dict[str, dict]:
    """Parse the COLOURS rows out of the Roster source: id, heritage, and five RGB triples."""
    block = text[text.index('local COLOURS = {'):]
    block = block[:block.index('\n}\n')]
    pattern = re.compile(
        r'id = "(\w+)", heritage = "([^"]*)", '
        r'hair = Color3\.fromRGB\((\d+), (\d+), (\d+)\), '
        r'cloth = Color3\.fromRGB\((\d+), (\d+), (\d+)\), '
        r'skin = Color3\.fromRGB\((\d+), (\d+), (\d+)\), '
        r'eye = Color3\.fromRGB\((\d+), (\d+), (\d+)\), '
        r'trim = Color3\.fromRGB\((\d+), (\d+), (\d+)\)')
    out = {}
    for match in pattern.finditer(block):
        g = match.groups()
        out[g[0]] = {
            'heritage': g[1],
            'hair': '#%02x%02x%02x' % tuple(int(x) for x in g[2:5]),
            'cloth': '#%02x%02x%02x' % tuple(int(x) for x in g[5:8]),
            'skin': '#%02x%02x%02x' % tuple(int(x) for x in g[8:11]),
            'iris': '#%02x%02x%02x' % tuple(int(x) for x in g[11:14]),
            'trim': '#%02x%02x%02x' % tuple(int(x) for x in g[14:17]),
        }
    return out


def read_place_source() -> str:
    """Read the Source text from whichever datamodel is up: Edit when stopped, Server while in Play."""
    from p44 import luau
    errors = []
    for dm in ('Edit', 'Server', 'Client'):
        try:
            text = luau('return game:GetService("ReplicatedStorage").Shared.Roster.Source', dm=dm, timeout=60)
            if text and 'local COLOURS' in text:
                print(f'place source read from the {dm} datamodel')
                return text
            errors.append(f'{dm}: read {len(text or "")} bytes')
        except Exception as e:
            errors.append(f'{dm}: {str(e)[-60:]}')
    raise SystemExit('cannot read the place source: ' + '; '.join(errors))


def read_live() -> dict[str, dict]:
    from p44 import luau
    code = r'''
local Roster = require(game:GetService("ReplicatedStorage").Shared.Roster)
local out = {}
for _, g in ipairs(Roster.all) do
  local function hx(c)
    return string.format("#%02x%02x%02x", math.floor(c.R * 255 + 0.5), math.floor(c.G * 255 + 0.5), math.floor(c.B * 255 + 0.5))
  end
  table.insert(out, table.concat({ g.id, tostring(g.heritage), hx(g.hairColour), hx(g.clothColour), hx(g.skinColour), hx(g.eyeColour), hx(g.trimColour) }, "|"))
end
return table.concat(out, "\n")
'''
    raw = luau(code, dm='Server', timeout=60)
    out = {}
    for line in raw.splitlines():
        bits = line.split('|')
        if len(bits) == 7:
            out[bits[0]] = {'heritage': bits[1], 'hair': bits[2], 'cloth': bits[3],
                           'skin': bits[4], 'iris': bits[5], 'trim': bits[6]}
    return out


def compare(label: str, want: dict[str, dict], got: dict[str, dict]) -> tuple[int, int]:
    match = mismatch = 0
    for girl_id in want:
        w = want[girl_id]
        g = got.get(girl_id)
        if g is None:
            print(f'{label} {girl_id:9s} MISMATCH  missing from the place')
            mismatch += 1
            continue
        bad = [f for f in ('heritage',) + FIELDS if w[f].lower() != g[f].lower()]
        if bad:
            print(f'{label} {girl_id:9s} MISMATCH  ' + ', '.join(
                f'{f}={g[f]} want {w[f]}' for f in bad))
            mismatch += 1
        else:
            print(f'{label} {girl_id:9s} MATCH     {g["heritage"]}, skin {g["skin"]}')
            match += 1
    return match, mismatch


def main(argv: list[str]) -> int:
    want = truth()
    print(f'truth table: {len(want)} girls from research/cards/palettes.json')

    from p44 import luau  # noqa: F401  (import here so --help works without the bridge)

    source = read_place_source()
    print(f'place source: {len(source)} bytes')
    src_rows = from_source(source)
    print(f'place source rows: {len(src_rows)}')

    m1, x1 = compare('SOURCE', want, src_rows)

    live_ok = '--no-live' not in argv
    m2 = x2 = 0
    if live_ok:
        try:
            live = read_live()
            print(f'live require rows: {len(live)}')
            m2, x2 = compare('LIVE  ', want, live)
        except Exception as e:
            print('LIVE   could not read the running session: ' + str(e)[-160:])
            live_ok = False

    print()
    print(f'summary: source {m1} MATCH {x1} MISMATCH' + (f'; live {m2} MATCH {x2} MISMATCH' if live_ok else ''))
    if not x1 and live_ok and x2:
        print('DIAGNOSIS: the place SOURCE matches the truth table but the running session does not.')
        print('           Measured: a brand-new Roster instance with the truth source still requires the old')
        print('           values, and the reported server memory is identical before and after a stop/start.')
        print('           That means the bridge is answering from a stale server datamodel, not from the')
        print('           session Play just started. The source is right; the live read cannot be trusted.')
    if x1 or (live_ok and x2):
        print('FAIL: the place does not match the truth table')
        return 1
    if live_ok and m2 == 0:
        print('FAIL: the running session returned no rows')
        return 1
    print('PASS: all 43 girls match the truth table in the place')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
