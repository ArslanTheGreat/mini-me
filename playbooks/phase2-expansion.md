# Department 5 — Phase-2 Expansion (Queued)

## Goal

Activate the plan's five Phase-2 modules one at a time, only after Departments 1–4 each
hold a passing Done Means run. Nothing in this department runs until an operator activates
it by adding a Shield department entry with its own caps; until then `shield_rules.json`
has no `phase2` department and the Shield gate blocks every call as an unknown department,
which is the intended fail-closed behaviour for queued work.

Modules, in the plan's order:

1. **Meta & TikTok Ads Agency ("Muse" creative copilot).** Filter Upwork jobs (meta ads,
   Expert, $50+/hr or $5,000+/mo), ingest client creative, draft ad variants, report
   ROAS/CPA. Campaign launch and budget changes are gated actions.
2. **Amazon KDP colouring books.** Niche validation via BSR and keyword competition,
   original black-and-white line art, 300 DPI print-ready interiors, AI-generation
   disclosure on every listing.
3. **Amazon FBA wholesale / private label research.** Jungle Scout Opportunity Score ≥ 8,
   verified manufacturer quotes, net margin checked in the official Amazon Revenue
   Calculator.
4. **B2B lead generation.** Public local-business data only: reviews and owner channels,
   compiled into pain-point dossiers for the operator to contact by hand. No cold-email
   infrastructure, no scraped personal data beyond what the business publishes.
5. **Trading & probability lab.** Paper and historical simulation only, using the
   existing `trading` department caps ($5/month API, zero ad credits).

## Execution Steps

1. **Activate.** Add the module's Shield department and caps, add its playbook sections,
   and log the activation in the journal. One module live at a time.
2. **Collect inputs from the operator.** Accounts, licences, client material, or data
   sources exist before any work starts; never invent access.
3. **Research deterministically.** Prefer the Python scripts in `scripts/` over model
   calls for filtering, scoring and margin maths; record source, date and filter values.
4. **Draft with the cheap tier, review with the Reviewer.** Drafts are tier1 work;
   modelling and tooling are tier2.
5. **Hold every external action.** Publishing a listing, launching a campaign, changing a
   budget, buying a sample, or contacting a lead is a gated action awaiting the operator.
6. **Patch this playbook** with every defect class the Reviewer rejects.

## Hard Rules

- No automated account creation, aged-account purchase, bot farms, or engagement pods.
- No medical, income, or guarantee claims; no fabricated reviews or testimonials.
- KDP interiors must be original line art, with AI-generation disclosure set.
- FBA research never places an order; quotes are for the operator's decision.
- B2B outreach respects published contact preferences; no bulk unsolicited email.
- Trading stays paper-only: no live keys, funded wallets, or order routing.
- Every module keeps its own caps; publishing or spending is gated, never automatic.

## Toolbox Links

- `toolbox/python/` — scoring, margin, manifest and report generators.
- `toolbox/styles/` — listing and creative presets.
- `playbooks/tiktok-shop.md` — claim and disclosure rules that carry over to ads work.
- `playbooks/roblox.md` — the spec-first and QA pattern to copy for new modules.

## Done Means

- [ ] The module has a Shield department, caps, and an activation entry in the journal.
- [ ] Every input has a recorded source and date; no invented access or data.
- [ ] Deterministic scripts do the filtering and maths; the model only drafts and explains.
- [ ] Claims trace to the listing, brand material, or a cited dataset.
- [ ] All external actions are queued for the operator with a digest, none executed.
- [ ] The Reviewer has quoted each rubric line above with evidence before the module ships.
