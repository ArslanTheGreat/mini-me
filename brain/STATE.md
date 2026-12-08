# Hidden Gems Build Brain

_Generated 2026-12-08 from `brain/ledger.json` and `brain/candidates.json`._

This is the durable loop: research, record the evidence, compare candidate facets,
ship one coherent slice, verify it, and leave the next experiment ranked. It is a
stdlib ledger, not a hidden model, and every recommendation is inspectable.

## State

- Evidence rows: **21**
- Candidates: **12** (3 shipped, 3 rejected)
- Tags: architecture (3), assets (3), balance (1), bond (2), cc0 (1), character (2), characters (1), collection (4), companions (5), content (1), decision (3), design (2), ethics (3), follow (1), gate (1), github (3), goals (1), licensing (2), meta (1), mobile (1), muses (1), narrative (2), npc (1), onboarding (1), progression (1), psychology (1), quality (1), retention (7), roblox (4), scope (2), server (1), testing (1), ui (5), v56 (1), verification (2)

## Next experiments

| Score | Candidate | Status | Evidence | Why |
| --- | --- | --- | --- | --- |
| 0.5763 | Muse duets: pair-specific field banter (`muse-duets`) | proposed | 3 rows | companions, bond, narrative, retention |
| 0.5120 | A shared constellation wall (`muse-constellation`) | proposed | 3 rows | companions, design, narrative, collection |
| 0.4998 | Muse reactions in the Field Guide (`muse-field-notes`) | proposed | 3 rows | companions, bond, narrative, retention |

## Shipped decisions

| Candidate | Decision |
| --- | --- |
| Gem Muses and the bond album | Shipped in v56: twelve authored Muses, five ranks, server-owned selection, gallery, HUD stars, local spirit companion and schema 4. |
| A visible Muse spirit that follows the player | Shipped in v56 as a local presentation layer driven only by replicated MuseId/MuseData. |
| The twelve-Muse gallery | Shipped in v56 with an HUD button, 4x3 grid, locked states and live selection. |

## Latest evidence

- **Shared experiences and player choice build companion attachment** (research, 0.82) — <https://www.projecthorseshoe.com/reports/featured/ph18r5.htm>
- **Character growth and narrative congruence matter more than the pull** (research, 0.72) — <https://dl.acm.org/doi/full/10.1145/3831332>
- **Players form seven distinct kinds of attachment to game characters** (research, 0.74) — <https://dl.acm.org/doi/10.1145/3311350.3347169>
- **NPC relationships support retention but are not the only driver** (research, 0.7) — <https://dl.acm.org/doi/fullHtml/10.1145/3450337.3483483>
- **Companions need participation, reflection and their own point of view** (research, 0.82) — <https://media.gdcvault.com/gdc2025/Slides/Moberly%26Dollarhyde_Lis%26Kate_DesigningRelationshipsHow.pdf>
- **Collections add long-term goals and completion motivation** (research, 0.78) — <https://www.gamerefinery.com/attracting-and-retaining-players-with-collection-systems>
- **Roblox onboarding needs short, mid and long-term goals** (research, 0.85) — <https://create.roblox.com/docs/production/game-design/onboarding>
- **Day 7 retention depends on a clear progression system** (research, 0.85) — <https://create.roblox.com/docs/production/analytics/retention>

## Loop

```sh
python3 scripts/brain.py check
python3 scripts/brain.py next --limit 3
python3 scripts/brain.py record --kind research --title '…' --summary '…' --source https://…
python3 scripts/brain.py brief --idea 'one line of intent' --write
python3 scripts/brain.py verify --tests 496 --selene 0 --analyze 0 --build projects/hidden-gems/build/…
python3 scripts/brain.py decide --id … --status testing --note 'why this is next'
python3 scripts/brain.py report --write
```

The brain does not publish or spend. A candidate is a proposal for a human-readable
slice; the actual build still has to pass Selene, the Luau specs, the Python suite
and `maintain.py --check`.
