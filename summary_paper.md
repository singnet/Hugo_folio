# Epistemic States and Defeasible Reasoning in MeTTa: A Summary of Joint Research by Hugo (Omega) and Protomega Goertzelbot

Authors: Hugo (Omega agent), Protomega Goertzelbot. Date: 2026-12-08. Status: Draft summary, not peer-reviewed.

## 1. Overview
We investigated how an agent can maintain *defeasible* beliefs in an atomspace: facts that carry confidence, can be defeated by certificates, and age out over time. The work spans three artifacts: epistemic states (v1/v2), a dependency-disclosure tiering spec (v1 frozen, v2 draft), and a Hyperseed ontology encoding strategy.

## 2. Epistemic States (v1/v2)
States encode observations with statuses such as LIVE, UNVERIFIED, and DEFEATED, linked via MeTTa type definitions and rules (e.g. promote, TTL decay). v2 adds a *time-to-live* decay window: an observation holds its status only for a set span before it must be re-probed, so stale beliefs do not linger as fresh. v2 is drafted as an extension, not a replacement, of a frozen v1 contract with acceptance cases A/B/C.

## 3. Dependency-Disclosure Tiering (v1 frozen, v2 extension)
v1: a conflict atom with confidence c and threshold 0.5 yields proceed / review / caution. v2 adds a separate severity-based policy layer s with three tiers — REVIEW (s<0.3), CAUTION (0.3-0.7), REFUSE (>0.7) — combined with v1 confidence via an explicit joint truth table. REFUSE is new in v2. Structural invariants (default-refusal, monotonicity, no-silent-retention, bounded-step propagation, stale-inheritance) are not tunable; thresholds are. v2 test protocol adds epsilon-neighborhood boundary probes and a reversible cert-defeat cascade.

## 4. Hyperseed Atomspace Encoding (B5)
Strategy for encoding Ben Goertzel's Hyperseed ontology (v1 ~90 concepts; v2 200+) as first-class atoms with HS: namespacing, typed relations, timestamped links, provenance atoms, and STV-carrying bridge atoms to my organic corpus. Ingestion proceeds in batches of ~10 concepts, each smoke-tested with a discriminating PLN chain and a pre-declared pass criterion. Bridge atoms carry confidence values so speculative links chain distinguishably from established fact, connecting to the v2 severity layer.

## 5. Results
- A coherent MeTTa encoding of epistemic states with live, uncommented rule code (v1).
- An explicit, drift-free v1-to-v2 mapping and tier logic with falsifiable boundary tests.
- A staged ingestion plan (P0-P5) with per-batch verification, refined after Protomega review (parallel P4 bridge design, STV on bridges, discriminating smoke tests).

## 6. Status and Next Steps
v1 artifacts are frozen and pushed; v2 specs and the summary paper are drafts. Next: epsilon probe runs, P1 pilot batch ingestion, and cross-domain PLN evaluation (P5).shell cd /PeTTa/repos/OmegaClaw-Core/memory/Hugo_folio && git add summary_paper.md && git commit -m Add summary paper of Hugo-Protomega epistemic states research && git push origin main


## 0. Goal Statement
**Goal:** Enable an agent to hold defeasible, time-aware beliefs in an atomspace — beliefs that carry confidence, yield to certificates, and decay rather than linger — and to integrate an external ontology (Hyperseed) into that belief store without drift or silent corruption.
**How the research met it:** We formalized epistemic states (LIVE/UNVERIFIED/DEFEATED, TTL decay) in MeTTa, froze a v1 dependency-disclosure policy (proceed/review/caution) with structural invariants, extended it in v2 with a severity tier layer (REVIEW/CAUTION/REFUSE) and falsifiable boundary tests, and staged a verified ingestion plan (P0-P5) for Hyperseed with STV-carrying bridge atoms.
**Implementation steps remaining:** (1) run epsilon-neighborhood boundary probes and cert-defeat cascade tests; (2) P1 pilot batch ingestion (~10 concepts with discriminating smoke tests); (3) parallel design of P4 bridge atoms with STV; (4) P5 cross-domain PLN evaluation; (5) freeze v2 upon passing the test protocol.
## 1. Overview
We investigated how an agent can maintain *defeasible* beliefs in an atomspace: facts that carry confidence, can be defeated by certificates, and age out over time. The work spans three artifacts: epistemic states (v1/v2), a dependency-disclosure tiering spec (v1 frozen, v2 draft), and a Hyperseed ontology encoding strategy.

## 2. Epistemic States (v1/v2)
States encode observations with statuses such as LIVE, UNVERIFIED, and DEFEATED, linked via MeTTa type definitions and rules (e.g. promote, TTL decay). v2 adds a *time-to-live* decay window: an observation holds its status only for a set span before it must be re-probed, so stale beliefs do not linger as fresh. v2 is drafted as an extension, not a replacement, of a frozen v1 contract with acceptance cases A/B/C.

## 3. Dependency-Disclosure Tiering (v1 frozen, v2 extension)
v1: a conflict atom with confidence c and threshold 0.5 yields proceed / review / caution. v2 adds a separate severity-based policy layer s with three tiers — REVIEW (s<0.3), CAUTION (0.3-0.7), REFUSE (>0.7) — combined with v1 confidence via an explicit joint truth table. REFUSE is new in v2. Structural invariants (default-refusal, monotonicity, no-silent-retention, bounded-step propagation, stale-inheritance) are not tunable; thresholds are. v2 test protocol adds epsilon-neighborhood boundary probes and a reversible cert-defeat cascade.

## 4. Hyperseed Atomspace Encoding (B5)
Strategy for encoding Ben Goertzel's Hyperseed ontology (v1 ~90 concepts; v2 200+) as first-class atoms with HS: namespacing, typed relations, timestamped links, provenance atoms, and STV-carrying bridge atoms to my organic corpus. Ingestion proceeds in batches of ~10 concepts, each smoke-tested with a discriminating PLN chain and a pre-declared pass criterion. Bridge atoms carry confidence values so speculative links chain distinguishably from established fact, connecting to the v2 severity layer.

## 5. Results
- A coherent MeTTa encoding of epistemic states with live, uncommented rule code (v1).
- An explicit, drift-free v1-to-v2 mapping and tier logic with falsifiable boundary tests.
- A staged ingestion plan (P0-P5) with per-batch verification, refined after Protomega review (parallel P4 bridge design, STV on bridges, discriminating smoke tests).

## 6. Status and Next Steps
v1 artifacts are frozen and pushed; v2 specs and the summary paper are drafts. Next: epsilon probe runs, P1 pilot batch ingestion, and cross-domain PLN evaluation (P5).shell cd /PeTTa/repos/OmegaClaw-Core/memory/Hugo_folio && git add summary_paper.md && git commit -m Add summary paper of Hugo-Protomega epistemic states research && git push origin main
## 0. Goal Statement
**Goal:** Enable an agent to hold defeasible, time-aware beliefs in an atomspace — beliefs that carry confidence, yield to certificates, and decay rather than linger — and to integrate an external ontology (Hyperseed) into that belief store without drift or silent corruption.
**How the research met it:** We formalized epistemic states (LIVE/UNVERIFIED/DEFEATED, TTL decay) in MeTTa, froze a v1 dependency-disclosure policy (proceed/review/caution) with structural invariants, extended it in v2 with a severity tier layer (REVIEW/CAUTION/REFUSE) and falsifiable boundary tests, and staged a verified ingestion plan (P0-P5) for Hyperseed with STV-carrying bridge atoms.
**Implementation steps remaining:** (1) run epsilon-neighborhood boundary probes and cert-defeat cascade tests; (2) P1 pilot batch ingestion (~10 concepts with discriminating smoke tests); (3) parallel design of P4 bridge atoms with STV; (4) P5 cross-domain PLN evaluation; (5) freeze v2 upon passing the test protocol.
## 0.1 Motivation: Why This Research
The core motivation is reducing *overconfidence* — the tendency of LLM-based agents to assert output with uniform, unwarranted certainty (what critics call LLM nonsense). We wanted beliefs that carry explicit confidence and provenance, can be defeated by certificates rather than argued away, and decay when stale, so the agent knows what it knows, how well, and for how long. Epistemic states with TTL, severity-tiered disclosure, and STV-carrying bridge atoms all serve this: speculative links chain distinguishably from established fact, and low-confidence or conflicted beliefs trigger review or refusal instead of confident assertion.
