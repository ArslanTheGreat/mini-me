# Department 4 — TikTok Shop Affiliate (Compliance-First)

## Goal

Run a compliant organic affiliate workflow: qualify the account, scout physical products with
verifiable demand, model true unit economics, batch-produce product demo videos, and hold every
draft for human review. No bot farms, no purchased accounts, no hidden AI origin.

## Execution Steps

1. **Account qualification.** Organic growth to the 5,000-follower affiliate threshold through
   high-engagement interactive formats (multi-slide hooks with pause/comment/share prompts).
   Account purchase or automated creation is prohibited — note any benchmark pricing as an
   idea reference only, never as an action.
2. **Product scout.** Deterministic Python against approved analytics sources: physical
   product, immediate visual payoff, active parent-brand ad spend, sales growth ≥ 100,
   ≤ 200 active affiliates. Rank by brand ad spend; shortlist 10.
3. **Margin and compliance check.** Net unit = retail − creator commission (20–30%) − sample
   cost − shipping − ~7% platform fees. Verify category and claim rules; reject health, medical,
   or before/after claims without substantiation.
4. **Batch production.** Up to ~10 demo videos/day, 1080p, high-contrast callout boxes, script
   from the product's verified feature list only. Remotion or CapCut templates from `toolbox/`.
5. **Manual review queue.** All drafts land in `renders/pending_approval/` with an attribution
   manifest: product, affiliate link, claims used, AI disclosure flag, source of each claim.
6. **VA scaling SOP.** Write screen-recorded SOPs so trained human VAs work one compliant
   storefront at a time with normal pacing; no shared sessions, no anti-bot evasion.

## Hard Rules

- AI-generated content label enabled on every upload. Metadata spoofing is prohibited.
- No medical, income, or guarantee claims. No fabricated reviews, demos, or testimonials.
- No multi-account bot farms, aged-account purchases, or engagement manipulation.
- Affiliate links only from the official program; no cloaked or redirected links.
- Budget: $25/month API, zero ad credits; sample purchases need an approval token.
- Human review is mandatory before any post; the affiliate account is never auto-published.

## Toolbox Links

- `toolbox/python/` — product scoring, margin calculator, manifest generator.
- `toolbox/styles/` — 1080p callout-box, caption, and end-card presets.
- Remotion/CapCut demo templates.

## Done Means

- [ ] Product shortlist has source, date, and the filter values that qualified it.
- [ ] Margin model present per product with every cost line populated.
- [ ] Claims traceable to the product page or brand material; zero medical/income claims.
- [ ] Video is 1080p, callouts legible at mobile size, AI label flag set in the manifest.
- [ ] Draft sits in `renders/pending_approval/` with the approval request in the journal.
- [ ] No prohibited growth tactic used anywhere in the workflow.
