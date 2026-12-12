"""Print the live Roster row for girl 1 beside row 1 of the truth table, field by field.

Diagnostic only. `tools/verify_roster.py` says `live 0 MATCH / 43 MISMATCH` while the place source matches the
truth table, so the fault is inside the row the running module hands out, not in the sync. This tool prints the
two rows side by side so the difference is visible in one glance:

    field      live       json       verdict
    heritage   Mixed      White, pale  MISMATCH

It reads by `id`, not by position, so a different order in `Roster.all` cannot look like a colour fault. It
needs the bridge but NOT Play: it tries the Edit datamodel first, then Server, then Client. When the bridge does
not answer it prints the reason and still prints the truth row from disk.

Usage: python3 tools/roster_row.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PALETTES = ROOT.parents[1] / 'research' / 'cards' / 'palettes.json'

FIELDS = ('heritage', 'hair', 'cloth', 'skin', 'iris', 'trim')

LUAU = r'''
local ok, R = pcall(function()
	return require(game:GetService("ReplicatedStorage").Shared.Roster)
end)
if not ok then
	return "ERR|" .. tostring(R)
end
local function hx(c)
	if typeof(c) ~= "Color3" then
		return "n/a"
	end
	return string.format("#%02x%02x%02x",
		math.floor(c.R * 255 + 0.5), math.floor(c.G * 255 + 0.5), math.floor(c.B * 255 + 0.5))
end
local lines = { "COUNT|" .. tostring(#R.all) }
local wanted = "__ID__"
for i, g in ipairs(R.all) do
	local keep = i <= 2 or tostring(g.id) == wanted
	if keep then
		table.insert(lines, table.concat({
			"ROW", tostring(i), tostring(g.id), tostring(g.heritage),
			hx(g.hairColour), hx(g.clothColour), hx(g.skinColour), hx(g.eyeColour), hx(g.trimColour),
		}, "|"))
	end
end
local okC, colours = pcall(function()
	return R.COLOURS and tostring(#R.COLOURS) or "no Roster.COLOURS"
end)
table.insert(lines, "COLOURS|" .. tostring(okC and colours or "unreadable"))
return table.concat(lines, "\n")
'''


def truth_row() -> dict:
    rows = json.loads(PALETTES.read_text(encoding='utf-8'))
    return rows[0]


def read_place(girl_id: str) -> tuple[str, list[list[str]], str]:
    """Return (datamodel used, ROW/COUNT lines, note). Raises SystemExit with a clear line on failure."""
    try:
        sys.path.insert(0, '/tmp')
        from p44 import luau  # noqa: F401
    except Exception as e:  # the bridge helper itself is missing
        raise SystemExit('cannot import the bridge helper (/tmp/p44.py): ' + str(e)[-160:])

    code = LUAU.replace('__ID__', girl_id)
    reasons = []
    for dm in ('Edit', 'Server', 'Client'):
        try:
            text = luau(code, dm=dm, timeout=60)
        except Exception as e:
            reasons.append(f'{dm}: {str(e)[-70:]}')
            continue
        if not text:
            reasons.append(f'{dm}: empty answer')
            continue
        rows = [line.split('|') for line in text.splitlines() if line.startswith('ROW')]
        notes = [line for line in text.splitlines() if line.startswith('COLOURS')]
        if not rows:
            reasons.append(f'{dm}: no row came back ({text.splitlines()[0][:60] if text else "empty"})')
            continue
        return dm, rows, (notes[0] if notes else '')
    raise SystemExit(
        'the bridge did not answer in Edit, Server or Client, so this is a repo-only read of the truth table.\n'
        '  ' + '\n  '.join(reasons))


def main() -> int:
    want = truth_row()
    girl_id = str(want['id'])
    print(f'truth row 1 from research/cards/palettes.json: id {girl_id} ({want.get("name", "")})')

    try:
        dm, rows, note = read_place(girl_id)
    except SystemExit as e:
        print(e)
        print()
        print(f'{"field":10s} {"live":12s} {"json":12s} verdict')
        for field in FIELDS:
            print(f'{field:10s} {"(no place)":12s} {str(want.get(field)):12s} UNKNOWN')
        return 2

    print(f'live read from the {dm} datamodel; {note}')
    first = rows[0]
    print(f'Roster.all[1] is id {first[2]}, at index {first[1]}')
    picked = None
    for row in rows:
        if row[2] == girl_id:
            picked = row
            break
    if picked is None:
        print(f'FAIL: the place has no row with id {girl_id}; it printed {len(rows)} row(s) and none matched')
        return 1
    live = {
        'heritage': picked[3], 'hair': picked[4], 'cloth': picked[5],
        'skin': picked[6], 'iris': picked[7], 'trim': picked[8],
    }

    print()
    print(f'{"field":10s} {"live":12s} {"json":12s} verdict')
    print('-' * 46)
    bad = 0
    for field in FIELDS:
        lv, jv = live.get(field, 'n/a'), str(want.get(field))
        verdict = 'MATCH' if lv.lower() == jv.lower() else 'MISMATCH'
        if verdict == 'MISMATCH':
            bad += 1
        print(f'{field:10s} {lv:12s} {jv:12s} {verdict}')
    print()
    if bad:
        print(f'{bad} of {len(FIELDS)} field(s) differ: the running row is not the truth row, so the colour is'
              ' built from another table or from old bytecode, not from the source we pushed.')
        return 1
    print('all fields match: the live row is the truth row')
    return 0


if __name__ == '__main__':
    sys.exit(main())
