--!nonstrict
-- StarterPlayerScripts/BetaClient/HGFootIK
-- Retired in R6 rebuild audit round 2 (2026-12-16). The old diagnostic wrote Left Hip / Right Hip
-- Motor6D C0 and C1 directly when HG_RigIK or HG_FootIK was true. That is a limb C0 writer on the
-- player path and violates the R6 rebuild rule; no creator for those flags exists in src. It now
-- does no per-frame work and writes no joint. FootIK.luau is the only R6 IKControl path (unwired).
print("[HG] foot IK retired: no hip C0/C1 writer and no frame loop")
return "HGFootIK retired"
