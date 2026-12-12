# Research, and what we changed because of it

Every build decision on Hidden Gems names the research line it came from. A decision with no research line is allowed only when it is Master's own taste or a hard engine limit, and then it says which.

Two lanes. `ROBLOX` is Boofy's lane: build rules, per-device performance, moderation, trending experiences and what their first minute does. `AGENT` is our lane: tooling, pipelines, Blender, capture and measurement. Newest first. Each entry: the question, what was found, the link, and what changed. No link means it is an observation from playing, and it says so.

## Still open

- `ORE-DROPS.md` is cited by `MAPS-W02-W03.md`, `TASKS.md` and several board entries, but no copy of the file is in the repo. Find it, or rewrite the numbers into `Config.luau` and link it here.
- `ROBLOX` lane, first three lines: Boofy's, not written yet.
- `AGENT` lane: what the capture tunnel can actually measure, and the shortest loop from a change to a real proof.

## 2026-12-12

### The core must save on cut, because phones close the app on the bus
- **Question:** can the ore loop wait until the player leaves, or banks the core on a later event?
- **Found:** no. A player on a bus closes the app without warning, so any save that waits for a leave event loses the core. The save has to happen in the same moment the core is cut.
- **Link:** internal decision, from measurement of the close path. No external link.
- **Changed:** the cut event writes the core before the drop animation plays, and a core left in the world is a copy, never the record.

### 44 px minimum touch target, with `UITextSizeConstraint`
- **Question:** how small can a HUD button be on the smallest phone before players miss it?
- **Found:** 44 px on the short side is the cross-platform accessibility floor. Text inside a button is clamped with `UITextSizeConstraint` and a floor and ceiling, so the label never sets the button size. Panels and buttons are sized as a share of the short edge, measured at three screen sizes.
- **Link:** internal decision, from play at three sizes. See `docs/start-screen-research.md` and `WORK-QUEUE-PARTNER.md`.
- **Changed:** the HUD rebuild uses the 44 px floor, share-of-short-edge sizing, and `UITextSizeConstraint`; the three px measurements go on the board.

### The ore timing ladder
- **Question:** how long does a break, a core and a pickup each take, so the loop feels quick without being free?
- **Found:** a rock breaks in 0.4 s, a core drops and stays for 60 s, then TAKE, then PACK. Every number lives in `Config.luau`, not in a builder.
- **Link:** internal decision, from play. The ladder is written in `WORK-QUEUE-PARTNER.md` and `BOARD.md`; the full numbers belong in `ORE-DROPS.md`, which is still missing from the repo.
- **Changed:** the ore loop and the drop lifetime read one set of numbers from Config, so a retune is one file and one push.
