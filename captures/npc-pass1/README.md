> **v794 fresh start (2026-12-17):** these captions describe the superseded pre-restore pass 1 (`b12bcfc7`). The current v794 pass 1 has 0 Play frames and its audit/checklist is `docs/NPC-AUDIT-PASS1.md` (fix commit `28ffe30f`).

# NPC pass 1 proof folder (TEST ONLY, 0 Play frames)

Status: **TEST ONLY** (pass 1 commit `b12bcfc7`). No Studio Play was run for NPC pass 1 because Studio Play was owned by
the other chat ("Review Local File With Repo") and `SAVE-LOCK.md` (read only, never edited)
was held by PARTNER (Buffy) for Lost Meridian map audit round 6. No save, no publish, no
lighting pass.

Frames owed when Studio is free; save them in this folder (never post them in chat):

- `01-spawn-plaza.png` - 9 R6 people, no name/health over heads, no boards, no welded parts,
  flat classic clothing.
- `02-folk-spacing.png` - clear spacing >= 10 studs, faces path/landmark, clear lanes.
- `03-talk-open.png` - prompt `Talk` / `Villager`; name revealed only in the opened box.
- `04-talk-reopen.png` - manual close, next E reopens fresh; quick second press closes.
- `05-idle-turn.png` - R6 C0 idle sway, head/body turn to player, walker gait; no freezes.
- `06-tall-girls-hidden.png` - Deep Well girls no invisible prompt; stock R6 if debug shown.
- `07-quest-prompt.png` - Guidance prompts read `Villager`, accept still works.
- `08-shop-hud.png` - HUD SHOP/FieldBag buy path works; Marlow talk gives lines only.

Exact steps and expected Output prints are in `docs/NPC-AUDIT.md` section "Studio Play checklist
owed". Do not move `docs/PROOF-LEDGER.md` rows from `TEST ONLY` until real frames exist in this
folder.
