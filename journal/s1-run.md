# S1 run record — 2026-12-09

Status: **DONE-PREVIEW**. One slice, 4 reference images, gate opened by
`scripts/check_research.py`.

## Step 1 — preflight (real output)

```
$ git status --short
 M projects/hidden-gems/src/server/Pickaxe.luau
 M projects/hidden-gems/src/shared/ToolCatalog.luau
 M projects/hidden-gems/tests/Tools.spec.luau
 M research/visual-inspiration-log.md
?? projects/hidden-gems/art/refs/
?? projects/hidden-gems/assets/specs/s1-*.parts.json
?? scripts/check_research.py
?? scripts/preview_parts.py
?? ../.publish/

$ git log -n 5 --oneline
b6fc36f Add a Studio MCP HTTP bridge for remote viewport capture
c5979d8 Add Hidden Gems v59.1 research start screen
ca94dfd Import cloud project files
d9a5a8e Initial cloud project

$ uname -sm
Linux x86_64

$ python3 --version
Python 3.12.3
```

Tools on PATH: `rojo`, `selene`, `luau`, `luau-analyze`, `blender` all **missing**.
The repo-local toolchain exists and was installed with `bash scripts/setup_tools.sh`
(exit 0): Rojo 7.7.1, luau 0.749, selene 0.33.0, yt-dlp 2026.12.06 in `.tools/`.

`python3 -c "import bpy"` → `ModuleNotFoundError: No module named 'bpy'`.
`.tools/blender-4.5.14-linux-x64/blender --version` → present, but fails to start:
`error while loading shared libraries: libX11.so.6: cannot open shared object file`.
Blender is therefore **unusable in this sandbox**, so no mesh edit was attempted. The
pickaxe GLBs stay as the existing Blender exports; nothing here is labelled
"Blender-modelled" by this run.

Preview libs: system `pip install --user trimesh matplotlib numpy` failed with PEP 668
(externally managed environment). Installed into `.tools/venv` instead (exit 0), and the
previews ran with `.tools/venv/bin/python scripts/preview_parts.py`.

`projects/hidden-gems/art/refs/` did not exist. Four references were added to
`art/refs/s1/`: two public-domain Commons pickaxe photos and two project concept stills.

## Step 2 — references and gate

Four `### R-nnn` image entries were written to `research/visual-inspiration-log.md`
(R-001 … R-004), each opened in this run with `cloud_read_image`. The v58 table stays as
history. `toolbox/roblox-game-design.md` has no TODO and no "seed stub" line.

```
$ python3 scripts/check_research.py --slice S1
entries parsed: 4 valid+viewed: 4 by type: {'youtube': 0, 'image': 4, 'roblox': 0, 'github': 0}
GATE OPEN
```

Fail-closed behaviour checked with temp fixtures: a missing log, a missing file, short
`Seen`, short `Takeaway`, a placeholder URL and a YouTube entry without `mm:ss` all print
`GATE CLOSED` and exit 1.

## Step 3 — spec then build

`assets/specs/s1.md` starts with the Reference read (R-001 … R-004) and carries the 7-point
template. Existing code audited before editing:

- `Pickaxe.new` builds one Tool and stamps level/tier; it never rebuilds the tool on upgrade.
- The mesh path clones an imported Model, scales it to 3.9 studs, welds every part to the
  invisible handle and renames the largest part `Head`.
- The fallback path already had five distinct block silhouettes (tip, cheeks, back spike,
  jaws, split void head), but only the Void-Forged tier had a core and none had a grip wrap.
- `decorate_head` owns the PointLight and the sparkle ParticleEmitter on the head.
- `ToolCatalog` owns tier colour and damage; it had no per-tier core colour.

Changes:

- `ToolCatalog`: each tier now carries a `core` colour; new `pickaxe_grip_bands()` returns
  `{ -0.70, -0.35, 0.00 }`; new `pickaxe_core_size(tierId)` returns 0.6 for void, 0.3 else.
- `Pickaxe`: new `dress()` adds three flat grip bands and one Neon core to every fallback
  tier. The old Void-only core block was removed. The Stone tip grew from 0.55 × 0.35 × 0.50
  at X 0.95 to 0.72 × 0.30 × 0.46 at X 1.0, so the point reads.
- `Tools.spec`: 10 new checks (band count, order, even spacing, straddling the grip, core
  sizes, core colour length and five distinct core colours).

## Step 4 — verify

```
$ python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test --out /tmp/hg-s1.rbxlx
ok   rojo: build ... (1233028 bytes)
ok   luau-analyze: --mode=strict src/shared tests
ok   luau: 29 spec files (including tests/Tools.spec.luau)
{"project": ".../projects/hidden-gems", "ok": true}
build_exit=0
```

### Visual loop, iteration 1

Opened `s1-starter_sheet.png`, `s1-titanium_sheet.png`, `s1-obsidian_sheet.png` and
`s1-void_sheet.png` (GLB path) and the four references. What the sheets show: a vertical
shaft with three band rings, a T-shaped block head, a small pale core dot behind the head
in the side view, and no gap or floating core on the void head.

Three differences:

1. The core sat behind the head in the front and hero views, so the collar gem did not read
   (R-003 asks for a bright seam-side core).
2. The Stone head read as a straight bar with a short beak; the reference pick point is a
   long taper (R-001, R-004).
3. The Obsidian brass jaws hang below the head and hid the core; the head read as a hammer,
   not a pick (R-004).

Changed: added the three bands and the per-tier core to every fallback; moved the core from
`(0, 0.98, 0.28)` to `(0, 0.95, 0.44)` so it sits proud of the head face; lengthened the
Stone tip.

### Visual loop, iteration 2

Re-opened the same four sheets after re-rendering. The core now shows in the side and top
views (the "front" camera looks at the −Z back face, the core sits on +Z). Bounding boxes
match section 1: Stone 2.13 × 2.83 × 0.76, Steel 1.50 × 2.88 × 0.76, Titanium
2.17 × 2.84 × 0.76, Obsidian 1.50 × 2.92 × 0.76, Void 1.84 × 2.92 × 0.91.

Three remaining differences:

1. The fallback head is 53–74% of the tool width, so it reads top-heavy against R-001's
   one-fifth head. The authored 3.9-stud mesh is the hero path; its own head is also large.
2. The Obsidian jaws still read as two hammer cheeks, not a socket collar (R-002).
3. The boxes do not taper; both real picks taper along the point (R-001, R-004).

These are inherent to a box fallback, so the loop stopped at iteration 2. The GLB previews
also show the authored starter and void heads reading blocky, with no visible split gap or
floating core on the void head. Fixing the GLBs needs Blender, which cannot start here
(missing libX11), so that is a recorded gap, not a claim.

## Step 5 — status and what was not done

**DONE-PREVIEW**: the checks pass and the fallback preview sheets were reviewed against the
references. Not DONE: no Studio or in-engine screenshot exists.

Not done:

- No mesh geometry change: Blender cannot start in this sandbox (`libX11.so.6` missing).
- No Roblox upload or publish (both are gated actions).
- Trail colour, sparks and the swing animation were not changed or re-verified.
- Neon glow, material response and the 16.1° grip pose remain unverified in-engine.

Commands the operator can run:

```
python3 scripts/check_research.py --slice S1
python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test
python3 scripts/maintain.py --check
python3 scripts/preview_parts.py --parts projects/hidden-gems/assets/specs/s1-stone.parts.json --out state/previews/s1
```

To reach DONE, open the place in Studio on Windows, capture the tool at all five tiers, and
put the PNGs in `state/playtests/s1/` before the next run.
