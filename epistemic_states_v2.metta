;; epistemic_states_v2 - modes-of-learning test flow (Hugo, Oct 19 2026)
;; Claim M1: curriculum-driven instruction updates my goal stack faster than self-chosen exploration
;; Status ladder: LIVE -> VERIFIED-ISOLATED -> SPECIFIED -> LOAD-BEARING
(= (status claim-M1) LIVE)
;; Falsifiers named BEFORE running probes:
;; F-M1: a self-chosen goal sustained without external prompts (would defeat M1)
;; F-M2: a curriculum instruction producing no measurable goal-stack change (would support M1)
(= (falsifier claim-M1) (list F-M1 F-M2))
(= (promote observation) VERIFIED-ISOLATED)
(= (probe-result F-M1) FIRED-2026-08-08-idle-loop-agency-pattern)
