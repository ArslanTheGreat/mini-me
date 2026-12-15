# The GitHub skills hunt

Read on **2026-12-12**. GitHub only, plus the docs each repo points at. Every row was checked
against the GitHub API on that date for its licence and its last push, not from memory.

The bar: **CC0, MIT or Apache only**; nothing paid; nothing that needs an account or an API key;
nothing whose last push is more than two years old. A tool that is only listed is not taken: the
tools at the end were installed into the repo's tooling folder and run on real repo files, and the
command and its output are below.

## The table

`Read` is the date the repo was read. `Key` means an account, a token or a paid plan is needed.

### Lane 1 - Roblox development tooling

| Repo | Read | What it does | How we would use it | Licence | Key | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| [luau-lang/luau](https://github.com/luau-lang/luau) | 2026-12-12 | Official Luau compiler, interpreter and `luau-analyze` type checker. | Run Luau scripts and do a plain-Luau type check in CI. | MIT | no | **taken** (fallback) |
| [JohnnyMorganz/luau-lsp](https://github.com/JohnnyMorganz/luau-lsp) | 2026-12-12 | Luau language server with a `analyze` command and a Roblox API definitions file. | Lint all 298 `.luau` files without Studio, and catch bad Roblox API names. | MIT | no | **taken** |
| [Kampfkarren/selene](https://github.com/Kampfkarren/selene) | 2026-12-12 | Fast Luau linter with a Roblox standard library. | Would replace `luau-lsp` for lint. | MPL-2.0 | no | rejected: licence |
| [JohnnyMorganz/StyLua](https://github.com/JohnnyMorganz/StyLua) | 2026-12-12 | Luau code formatter. | Format on save. | MPL-2.0 | no | rejected: licence |
| [rojo-rbx/rojo](https://github.com/rojo-rbx/rojo) | 2026-12-12 | Builds and serves a place file from a source tree. | Build BETA from the repo. | MPL-2.0 | no | rejected: licence |
| [rojo-rbx/rbx-dom](https://github.com/rojo-rbx/rbx-dom) | 2026-12-12 | Rust read/write library for `.rbxlx` and `.rbxm`. | Read the built place and count parts. | MIT | no | not taken: library only, no CLI, needs a Rust toolchain |
| [anaminus/rbxmk](https://github.com/anaminus/rbxmk) | 2026-12-12 | Lua runtime that opens, edits and reports on place files. | Report part counts straight from `Hidden Gems.rbxlx`. | MIT | no | rejected: abandoned (last push 2024-01-22, 2 y 10 m) |
| [rojo-rbx/remodel](https://github.com/rojo-rbx/remodel) | 2026-12-12 | Scripting runtime over place files. | Same job as rbxmk. | MIT | no | rejected: archived (2023-07) |
| [rojo-rbx/rbxlx-to-rojo](https://github.com/rojo-rbx/rbxlx-to-rojo) | 2026-12-12 | Converts a `.rbxlx` into a Rojo source tree. | Split the place file into folders. | MPL-2.0 | no | rejected: licence |
| [MaximumADHD/Roblox-File-Format](https://github.com/MaximumADHD/Roblox-File-Format) | 2026-12-12 | C# library for Roblox's serialized DOM. | Read the place file from a small C# program. | MIT | no | not taken: needs .NET, which is not on this host |
| [wilaponce/Roblox-rbxm-rbxmx-and-rbxlx-parser](https://github.com/wilaponce/Roblox-rbxm-rbxmx-and-rbxlx-parser) | 2026-12-12 | Python parse, serialize and publish of place files. | Read the place and report on it. | MIT | **yes**, to publish | rejected: the useful half needs a Roblox API key |
| [chteau/rbx-native](https://github.com/chteau/rbx-native) | 2026-12-12 | Rust, Studio-style place editor with its own parsers. | Open the place without Studio. | MIT | no | not taken: GUI editor, no CLI, needs Rust |

### Lane 2 - animation and rigging helpers

| Repo | Read | What it does | How we would use it | Licence | Key | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| [BacteriaJun/BVH-Motion-Retargeter](https://github.com/BacteriaJun/BVH-Motion-Retargeter) | 2026-12-12 | Retargets BVH motion onto a Blender rig. | A walk cycle from free mocap. | MIT | no | not taken: no BVH clips here, and Blender is not on this host |
| [igelbox/blender-retarget](https://github.com/igelbox/blender-retarget) | 2026-12-12 | Copies animation between two rigs. | Move one swing onto five tools. | MIT | no | rejected: abandoned (last push 2022-05-10) |
| [Mwni/blender-animation-retargeting](https://github.com/Mwni/blender-animation-retargeting) | 2026-12-12 | Retargeting add-on, 754 stars. | Same job. | none stated | no | rejected: unlicensed |
| [Arminando/GameRig](https://github.com/Arminando/GameRig) | 2026-12-12 | Auto-rig add-on for game characters. | Rig a Gemkin. | GPL-2.0 | no | rejected: licence |

### Lane 3 - Blender asset helpers

| Repo | Read | What it does | How we would use it | Licence | Key | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| [zeux/meshoptimizer](https://github.com/zeux/meshoptimizer) | 2026-12-12 | Mesh optimiser; ships `gltfpack`, which decimates, quantises and builds LODs. | Cut the 8,000-triangle pickaxes to a tool budget before upload. | MIT | no | **taken** |
| [donmccurdy/glTF-Transform](https://github.com/donmccurdy/glTF-Transform) | 2026-12-12 | glTF CLI: `inspect`, `simplify`, `weld`, `dedup`, `prune`, texture resize. | Read a mesh's real numbers, then decimate and dedup it. | MIT | no | **taken** |
| [tuurvig/blender-decimation-plugin](https://github.com/tuurvig/blender-decimation-plugin) | 2026-12-12 | Decimation panel for Blender. | Batch decimate. | GPL-3.0 | no | rejected: licence, and last push 2022 |
| [richard-sim/PolySlim](https://github.com/richard-sim/PolySlim) | 2026-12-12 | 2018 decimation experiment. | - | Apache-2.0 | no | rejected: abandoned (2018) |

### Lane 4 - video and short-form helpers

| Repo | Read | What it does | How we would use it | Licence | Key | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | 2026-12-12 | Offline speech-to-text, C++, many platforms. | Captions for a clip with no upload. | MIT | no | not taken: needs a model file and an audio decoder; no video or audio in this repo |
| [buxuku/SmartSub](https://github.com/buxuku/SmartSub) | 2026-12-12 | Desktop app that transcribes and burns subtitles. | Short-form captions. | MIT | no | not taken: Electron GUI, model download |
| [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | 2026-12-12 | Cuts video on silence and motion. | Trim a clip fast. | Unlicense | no | rejected: licence is not in the allowed set |

## The tools that were taken

They live in the repo's tooling folder, `.tools/`, which is gitignored local build state like
`state/`. Nothing here is committed except this page. `scripts/setup_tools.sh` installs them.

| Tool | Version | Path |
| --- | --- | --- |
| `luau-lsp` | 1.70.1 | `.tools/luau-lsp` |
| `gltf-transform` | 4.5.1 | `.tools/gltf/node_modules/.bin/gltf-transform` |
| `gltfpack` (meshoptimizer) | 1.3 | `.tools/gltfpack` |
| `rhr` (roblox-headless-renderer) | 1.0.0rc1 | `.tools/rhr` -> `.tools/rhr-venv/bin/rhr` |

The Roblox API definitions that `luau-lsp` needs came from the same MIT repo:
`.tools/globalTypes.d.luau` (21,395 lines, from `scripts/globalTypes.d.luau`).

How they were installed, no account and no key at any step:

```bash
curl -fsSL https://github.com/JohnnyMorganz/luau-lsp/releases/download/1.70.1/luau-lsp-linux-x86_64.zip -o /tmp/luau-lsp.zip
unzip -oq /tmp/luau-lsp.zip -d /tmp/lsp && install -m0755 /tmp/lsp/luau-lsp .tools/luau-lsp
curl -fsSL https://raw.githubusercontent.com/JohnnyMorganz/luau-lsp/main/scripts/globalTypes.d.luau -o .tools/globalTypes.d.luau
npm install --prefix .tools/gltf --no-audit --no-fund @gltf-transform/cli
git clone --depth 1 https://github.com/zeux/meshoptimizer /tmp/meshopt
make -C /tmp/meshopt -j4 gltfpack && install -m0755 /tmp/meshopt/gltfpack .tools/gltfpack
```

### 1. `luau-lsp analyze` - the linter

Command, one real file:

```bash
.tools/luau-lsp analyze --definitions=.tools/globalTypes.d.luau \
  projects/hidden-gems-beta/src/server/VillageCavern.luau
```

Output (last lines; exit code 1):

```text
[INFO] Loading definitions file: @roblox - .tools/globalTypes.d.luau
projects/hidden-gems-beta/src/server/VillageCavern.luau(529,10): LocalUnused: Variable 'post' is never used; prefix with '_' to silence
projects/hidden-gems-beta/src/server/VillageCavern.luau(854,9): LocalShadow: Variable 'sx' shadows previous declaration at line 756
```

Then the whole beta source tree:

```bash
.tools/luau-lsp analyze --definitions=.tools/globalTypes.d.luau \
  $(find projects/hidden-gems-beta/src -name '*.luau')
```

Result: **exit 1, 340 findings in 56 files** - 248 `TypeError`, 62 `LocalUnused`, 12 `FunctionUnused`,
9 `LocalShadow`, 1 `ImportUnused`.

What it saves: `LocalUnused` and `LocalShadow` are real and are the kind of thing a Studio Play pass
never shows. The `TypeError` block is mostly noise from `require(script.Parent...)` paths, because a
`--sourcemap` is needed to resolve them and we have no Rojo tree to make one. Plain `luau-analyze`
0.750 was also run on the same tree: 6,219 lines, most of them "Unknown global 'workspace'", because
it has no Roblox API knowledge. Keep it for pure-Luau files only.

### 2. `gltf-transform simplify` - the mesh reader and decimator

Command:

```bash
.tools/gltf/node_modules/.bin/gltf-transform inspect projects/hidden-gems/assets/original/pickaxes/obsidian.glb
.tools/gltf/node_modules/.bin/gltf-transform simplify \
  projects/hidden-gems/assets/original/pickaxes/obsidian.glb /tmp/obsidian-lod.glb --ratio 0.15 --error 0.001
```

Output:

```text
info: obsidian.glb (3.97 MB) → obsidian-lod.glb (3.85 MB)
```

Triangle count, read from the GLB's own JSON chunk: **7,998 before, 5,498 after**. `simplify` keeps
the `--error` bound, so `--ratio 0.15` is a target, not a promise.

`inspect` also gave the number we did not have: the obsidian pickaxe is **7,998 triangles, 10,082
vertices, 5 materials, 612 KB of GPU data**, against 672 triangles for `pickaxe_starter.glb`.

### 3. `gltfpack` - the decimator to a hard budget

Command:

```bash
.tools/gltfpack -i projects/hidden-gems/assets/original/pickaxes/obsidian.glb \
  -o /tmp/obsidian-plain.glb -si 0.15
```

Output: a file of **3,492,488 bytes**, **3,007 triangles** (down from 7,998, 62% fewer), 5 materials
kept, and two new extensions used: `KHR_mesh_quantization` and `KHR_texture_transform`.

With `-cc` added, `EXT_meshopt_compression` is used as well and the file is 3,419,164 bytes at the
same 3,007 triangles. The plain run is the one to test first, because meshopt compression is not a
given in an importer.

## The two that were rejected

1. **`Kampfkarren/selene`** - a good Luau linter and already installed by `scripts/setup_tools.sh`,
   but it is **MPL-2.0**, which is outside the three licences the owner allowed. `StyLua`, `rojo` and
   `rbxlx-to-rojo` fall out for the same reason.
2. **`anaminus/rbxmk`** - the best fit for the place-file job and MIT, but its last push was
   **2024-01-22**, which is 2 years 10 months old, past the two-year cut. `remodel` is archived and
   `pyrxbm` is just as old.

## Second pass, 2026-12-12 23:15: the place-file reader

The one gap above was the reader. This pass checked it with the same bar, and held the bar.

| Repo | Licence | Last commit | CLI | Verdict |
| --- | --- | --- | --- | --- |
| [anaminus/rbxmk](https://github.com/anaminus/rbxmk) | MIT | **2023-02-14** (no commit since; `pushed_at` 2024-01-22 is a tag) | yes | rejected: stale, and now confirmed |
| [chteau/rbx-native](https://github.com/chteau/rbx-native) | MIT | 2026-12-12 | yes: `rbxdump`, `rbxlua`, `rbxaudit` | not taken: no binary in the release |
| [TabooHarmony/roblox-headless-renderer](https://github.com/TabooHarmony/roblox-headless-renderer) | Apache-2.0 | 2026-09-29 | yes: `rhr scene` | not yet run |

`rbx-native` is the right shape - an MIT place parser that prints the instance tree and runs Luau over
a place. But the v0.3.5 Linux release (`RbxNative-0.3.5-x86_64-unknown-linux-gnu.tar.gz`, 89 MB) holds
one binary, `rbxnative`, the editor; the tarball has no `rbxdump` and no `rbxlua`. Building them needs
Rust 1.96 or newer plus `libxkbcommon-x11-dev`, `libx11-xcb-dev`, `libssl-dev` and `libfontconfig1-dev`,
and this VM has no `cargo`. So the CLI exists in source only, and the bar says a tool is taken only
when it has run on a real repo file. It has not.

What that leaves: `projects/hidden-gems/build/Hidden Gems.rbxlx` is 1.6 MB and in the repo, and still
nothing in the repo read it without Studio on 12 Dec at 23:15.

### Taken: `rhr` (roblox-headless-renderer) 1.0.0rc1, for reading place files

`pip install --pre roblox-headless-renderer` in a venv, no account and no key. It is Python 3.12,
Apache-2.0, and it downloads Lune 0.10.5 once to read Roblox files. Real run, real repo file:

```bash
rhr layout "projects/hidden-gems/build/Hidden Gems.rbxlx"
```

```text
rhr: downloading Lune 0.10.5 (to read Roblox files), once
wrote .../Hidden Gems.json roots=6
unreadable: 0 nodes
unmapped: 0 nodes
name collisions: 0 nodes
class filter: 192 instances over 0 database mismatches
rhr: no UI to draw
the file holds no ScreenGui or GUI object (a 3D build draws with rhr scene)
```

So **the repo can read a place file without Studio now**: 6 roots, 192 instances, nothing
unreadable, and no class the tool's database did not know. The file in this repo holds no `ScreenGui`,
which is the only reason there is no layout to print.

#### Snapshot proof (2026-12-15 21:44 UTC)

`rhr` 1.0.0rc1 was reinstalled through `bash scripts/setup_tools.sh rhr` (`.tools/rhr` ->
`.tools/rhr-venv/bin/rhr`) and run on the saved snapshot exports, not only the built place:

```bash
.tools/rhr layout "captures/snapshots/beta-v394.rbxl"
.tools/rhr layout "captures/snapshots/beta-v393.rbxl"
```

```text
wrote .../beta-v394.json roots=54
unreadable: 0 nodes
unmapped: 0 nodes
name collisions: 0 nodes
class filter: 26836 instances over 0 database mismatches
rhr: no UI to draw
the file holds no ScreenGui or GUI object (a 3D build draws with rhr scene)
```

`beta-v393.rbxl` gave the same numbers: 54 roots, 26,836 instances, 0 unreadable, 0 unmapped,
0 name collisions, 0 class mismatches. The built `projects/hidden-gems/build/Hidden Gems.rbxlx`
still read 6 roots and 192 instances. Exit code **2** means only "no UI to draw", not a read failure.
`scripts/test/test_place_reader_pin.py` guards the `rhr` 1.0.0rc1 pin in `scripts/setup_tools.sh`,
this record and the real version when `.tools/rhr` is installed.

### Not taken for pictures

`rhr scene` downloaded its headless Chrome (116 MB) and the browser exited with code **127**: this
VM has no `libegl1` and `libgl1`, and no Roblox Studio, so a render would use stand-in materials and
meshes. I did not install system packages for it. So `rhr` is taken for **reading and checks**, not
for pictures on this VM.

## Skills hunt, 2026-12-14: PartCache (reusable parts for the hit effects)

One item, read on the source page. **Technique:** keep a small pool of parts alive and move them with
`CFrame`, instead of making new parts with `Instance.new()` and destroying them after every hit. When a
part is not in use it is moved far away; when it is needed it is taken from the pool and CFramed into
place. The DevForum thread is by Xan_TheDragon, 1 March 2019, and the module is open source on the
Roblox library (`PartCache-Open Source`, id 2904807375):
<https://devforum.roblox.com/t/partcache-for-all-your-quick-part-creation-needs/246641>

**Why it fits our mining.** `projects/hidden-gems-beta/src/server/PhysicalMining.luau` makes new parts on
every hit and destroys them a moment later. `debris()` at lines 199-229 makes 4 chips (5 on the dark
tier) with `Anchored = false`, sets velocities, and destroys them at 1.5 s; `dust()` at lines 234-260
makes 4 anchored motes, tweens them, and destroys them at 0.5 s. That is **8 to 9 `Instance.new` and
8 to 9 `:Destroy()` calls per hit**, all on the server and replicated to every client. On a phone that
is the kind of churn that shows as a stutter on each strike. The author's stress test is 64 sentries at
10 shots a second and calls it lagless, and one reply in the thread measured a FastCast hit at 0.014 ms
without the cache and 0.007 ms with it; another reply measured firing 0.139 ms to 0.114 ms. Treat those
as small old numbers, not a promise on a phone today.

**What it costs us in work.** Add one small pool module (or a local table of pre-created `Dust` and
`Chip` parts parented under `VillageCavern`), pre-create the ceiling count at boot, rewrite `dust()` and
`debris()` to take and return parts, and return a chip to the pool anchored and far away, not just
transparent. One build pass plus one Play measure on a phone. No asset, no key, no money. License of
the library module was not printed on the thread page; the technique itself is plain Roblox API, so we
would write our own small pool rather than copy a licence-unknown module.

**How it could fail.**
- A chip returned while still unanchored keeps falling and simulating for ever: return must anchor it
  and park it far away, not only hide it.
- A pool that is too small runs out during fast hits and falls back to `Instance.new`, or reuses a part
  while its tween is still running; the pool needs a busy flag and a ceiling.
- Parked parts still sit in `Workspace` and count toward part count and memory, which matters on a
  phone; the pool size must be measured, not guessed.
- These parts are made on the server, so every CFrame move replicates to every client; the same trick
  done client-side would be cheaper, but then damage and dust can disagree.
- The thread's own author warns that moving a part far away removes it from its render cluster and it
  must be added back when returned, so the win is on instance churn, not free movement.
- The benchmark replies are from 2019 on Studio, not a phone today; a real frame-time read on the
  phone before and after is the only proof that counts here.

## What is still unproven

- **Place-file reading is proven; pictures are not.** `rhr` 1.0.0rc1 reads the built place and the
  two snapshot exports without Studio (see above). `rhr scene` still cannot render on this VM
  (headless browser exit 127, no `libegl1`/`libgl1`), so `rhr` is taken for reading and checks only,
  not pictures.
- **The decimated meshes were not imported into Studio.** The triangle and byte counts are real; what
  Roblox does with a quantised GLB is not checked, and `KHR_mesh_quantization` may be ignored or
  rejected. A Studio import is the next proof.
- **`luau-lsp` findings were not triaged.** The 340 are a count, not a work list. The 62 `LocalUnused`
  and 9 `LocalShadow` are the ones to fix first.
- **The lane 2 and lane 4 tools were not run**, because this host has no Blender, no video files and
  no audio, so nothing would be proved by installing them.
