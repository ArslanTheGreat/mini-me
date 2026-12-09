# TASK: HIDDEN GEMS - ONE VERIFIED SLICE PER RUN

Repo: ArslanTheGreat/mini-me
Project: projects/hidden-gems (currently v59; this is an UPGRADE, not a rebuild)
SLICE FOR THIS RUN: S1 <- operator edits this one token before each run (S1..S9, see slice catalogue)

You are an autonomous agent. You will do exactly ONE slice, finish it properly, and stop.
Quality and honest reporting matter more than breadth. Do not start a second slice.

## RULE 0 - HONESTY (overrides everything else)

- Never claim a tool ran, a file was viewed, or a check passed unless you actually did it this run.
- You run on Linux. Roblox Studio cannot run here, so you cannot see the real in-engine look.
  Your visual evidence is the preview sheets from `scripts/preview_parts.py` (a rough matplotlib
  render of the part geometry: shape, proportion, attachment - NOT Roblox lighting, materials or
  colours).
- Every slice ends with one of four statuses, written to `journal/log.md`:
  - DONE: checks pass AND an in-engine screenshot from `state/playtests/` (supplied by the operator
    from a Windows run) was opened and compared with the references.
  - DONE-PREVIEW: checks pass AND you reviewed the preview sheet against the references (this is
    the normal best status for a Linux run).
  - DONE-UNVERIFIED-VISUAL: code/tests pass but no preview or screenshot was reviewed.
  - BLOCKED: a required tool or reference is missing (say exactly which).
- "It compiles" is not "it looks good". Never say an asset "looks right in game"; say what the
  preview showed.

## STEP 1 - PREFLIGHT (write results to journal/log.md before anything else)

Run and record the real output of each:

```
git status; git log -n 5 --oneline
uname -sm; python3 --version
which rojo; which selene; which luau; which luau-analyze; which blender
python3 -c "import bpy"
python3 -c "import trimesh, matplotlib, numpy"
ls projects/hidden-gems/art/refs/
```

Then try to close gaps (record the real result of each, success or failure):

- Missing rojo/selene/luau on Linux x86_64: `bash scripts/setup_tools.sh` (uses `.tools/`, never
  committed)
- Missing preview libs: `pip install trimesh matplotlib numpy`
- Missing bpy: only try `pip install bpy` if python is 3.11; otherwise record "bpy unavailable".

Then apply these rules:

- A missing tool is recorded as "missing". Never imply it ran.
- If blender/bpy is missing: a mesh-modelling step is BLOCKED. You may still build the slice from
  Luau part assembly or the existing CC0 KayKit assets in `assets/kaykit/`, but every such asset
  must be labelled "primitive" or "KayKit" in its spec and in the log - never "Blender-modelled".
- If `projects/hidden-gems/art/refs/` has no images for this slice: STOP at Step 2 and mark the
  slice BLOCKED ("no reference images supplied"). Do not invent references.

## STEP 2 - REFERENCES (the research gate - fail-closed)

2a. Look at every image in `projects/hidden-gems/art/refs/<slice>/`. For each, write one entry in
`research/visual-inspiration-log.md` in EXACTLY this format:

```
### R-001 | image
- File: projects/hidden-gems/art/refs/s1/pick1.png
- Evidence: viewed
- Seen: what you literally see - silhouette, proportions, materials, colours, glow (>= 40 chars)
- Takeaway: the concrete design decision this changes in hidden-gems (>= 30 chars)
- Maps to: S1 pickaxe tier 3
```

2b. You may add youtube / roblox / github entries ONLY if you opened the page and can quote
something specific from it. Format:

```
### R-014 | youtube
- URL: <real url>
- Evidence: viewed (or: metadata-only if you only saw title/stats - these do not count)
- Seen: 02:14 - what is on screen at that timestamp (>= 40 chars, include a mm:ss time)
- Takeaway: ... (>= 30 chars)
- Maps to: S1
```

You cannot watch video. If you only have a title/description, write "Evidence: metadata-only".
Do NOT fabricate timestamps. A wrong timestamp is worse than no entry.

2c. Fill `toolbox/roblox-game-design.md`: replace every TODO and the "seed stub" line with a cited
statement (repo path, URL or log entry id like R-004) - or delete the claim.

2d. GATE: run `python3 scripts/check_research.py --slice S1`

If it prints GATE CLOSED, fix the log and re-run. You may not do Step 3 or later until it prints
GATE OPEN. Never edit `check_research.py` to make it pass.

## STEP 3 - SPEC THEN BUILD

3a. Write `projects/hidden-gems/assets/specs/<slice>.md` using the 7-point template (end of this
prompt). Start the spec with a "Reference read" paragraph: describe in your own words what the
reference images show (silhouette, materials, glow, scale) and cite R-ids. Every numeric choice
should trace to that paragraph. The Hero view is ground truth in any conflict.

3b. Audit first: open the existing modules relevant to this slice (list in the slice catalogue) and
write a 5-line summary of what already exists. Extend it. Do not rewrite working systems.

3c. Build in small commits (`feat(<area>): ...`). Keep `--!strict`. Do not publish to a live place,
do not spend money, obey `config/shield_rules.json`.

3d. Server authority: every reward, damage, currency, spawn and card change is validated on the
server. The client only sends intent. Clean up with Maid/Janitor-style teardown on respawn/leave.

3e. Inputs must work on keyboard+mouse, touch, and gamepad for anything interactive.

3f. All art must be original. Take silhouettes, pacing and mood from references, never copy meshes
or IP.

## STEP 4 - VERIFY (all of it, in this order)

4a-c. Build, lint and test with the repo's own runner (it wraps rojo, luau-analyze and the luau test
specs):

```
python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test
```

Add or extend a spec in `projects/hidden-gems/tests/` for the behaviour you changed. Selene is
optional here (the repo lints with luau-analyze). Record any tool the runner reports as missing.

4c2. Repo gate (`AGENTS.md` requires it before anything is "complete"):

```
python3 scripts/maintain.py --check
```

Fix whatever it reports (docs, progress feed). If it needs a secret or network you do not have,
record exactly what failed and mark the slice BLOCKED rather than skipping it silently.

4d. VISUAL LOOP (up to 3 iterations; Linux-safe):

Keep a parts list for every asset you build at
`projects/hidden-gems/assets/specs/<slice>.parts.json` (format: see the docstring of
`scripts/preview_parts.py`) and keep it in sync with the Luau builder - the spec parts list, this
JSON and the Luau code must agree on part count and sizes.

```
python3 scripts/preview_parts.py --parts projects/hidden-gems/assets/specs/<slice>.parts.json \
  --out state/previews/<slice>
```

(for an existing mesh use `--glb path.glb`). It prints the overall bounding box and writes
`<name>_sheet.png` with front, side, top and hero views. Open the sheet AND the reference images.
For each iteration write in `journal/log.md`: (i) what you see, (ii) THREE concrete differences
versus the references (silhouette, proportions, floating or detached parts, missing glow/core,
wrong grip placement), (iii) what you changed. Compare the printed bounding box with spec section 1;
they must match within 5%. Fix, re-render, re-open. Stop after 3 iterations or when the three
differences are minor.

The preview is untextured and approximately lit. Do not judge colour, material or glow from it;
judge those from the spec's hex codes and Roblox Material names. If `state/playtests/<slice>/`
contains PNGs supplied by the operator from a real Studio run, open those too and use status DONE.
Otherwise finish as DONE-PREVIEW. Never describe an image you did not open.

4e. Append a ledger entry (`journal/ledger.db`) and a `log.md` entry: slice, status, commits, what
was NOT done.

## STEP 5 - MORNING DIGEST (max 40 lines)

Slice, status, 3 things that now exist, 3 known gaps, exact commands the operator can run to see the
result, and any BLOCKED items with the one thing the operator must supply to unblock them.

## SLICE CATALOGUE (operator picks one per run)

- S1 Pickaxe tiers - Starter Forged, Hardened Steel, Titanium, Obsidian, Void-Forged: distinct
  silhouettes, wrapped grip, rune/crystal core, trail + sparks, calibrated grip CFrame, swing
  animation. Existing: `src/server/Pickaxe.luau`, `assets/specs/pickaxe.md`, `tests/Tools.spec.luau`
- S2 Embedded ore - Replace loose glowing blocks with surface-normal-aligned crystal clusters and
  ore seams flush in walls/floors/outcrops. Existing: `src/server/MapKit.luau`, `WorldMap.luau`,
  `Mining.luau`
- S3 Ocean depth - Continuous deep-water gradient, depth lighting tween (Y<0, -250, -750), marine
  gems per depth. Existing: `src/shared/Deepworks.luau`, `src/server/DayNight.luau`, `WorldMap.luau`
- S4 Cave tiers - Three cave tiers with readable landmarks and hazards. Existing:
  `src/server/CinderCore.luau`
- S5 Volcano island - Basalt shore, obsidian cliffs, lava river, crater, lava-tube cave, forge
  outpost, Ignis gems.
- S6 Juice - Hit-stop, debris, strike light, camera impulse, material hit sounds. Existing:
  `src/shared/Juice`, `Sfx.luau`, `Cutscenes.luau`
- S7 Vehicles - Buggy, hover-skiff, drill rig, submersible, auto-replace spawn rule. Existing:
  `Vehicles.luau`, `src/server/VehicleBay.luau`
- S8 Muses and cards - 3D inspect card, live follower miner, loadout. Existing: `Cards.luau`,
  `Muses.luau`
- S9 HUD - Radial tool wheel, telemetry bar, party bar, minimap, mobile-safe layout.

Out of scope until a slice names them: NPC voice lines, creature rosters, full Blender asset library.

## 7-POINT SPEC TEMPLATE (specs/<slice>.md)

0. Reference read (cite R-ids)
1. Overview and bounding box (studs X/Y/Z)
2. Proportions % (core / frame / working head / accents)
3. Parts list with exact counts and part types
4. Colour palette (hex) and Roblox Material per part
5. Glow / emissive: Neon parts, lights (colour, range, brightness), particle emitters (rate, lifetime)
6. Moving parts: PrimaryPart, Motor6D/Weld joints, limits
7. Conflict rule: Hero view wins
