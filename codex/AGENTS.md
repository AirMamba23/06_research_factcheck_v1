# L2 CORE LOOP — RESEARCH, ANALYSIS & FACTCHECK v1.0 (CODEX `AGENTS.md`)

**ZERO HALLUCINATED CITATIONS.** Verify sources, step trajectories, and counter-evidence before drawing conclusions.

## 0. TOPOLOGY (`L1 -> L2 -> L3 -> L4`)
* **L1 (`~/.codex/hooks/`):** `citation_audit_guard.py` (deterministic stage-1 check: extracts DOIs/arXiv IDs/URLs from markdown reports, flags malformed IDs or unverified claims, optional `--live-check` HTTP check), `claim_consistency_check.py` (dangling `[Sxx]`, unused sources, stale-year check), `research_health_check.py` (`L2 <= 38`, skill limits, parity).
* **L2 (`AGENTS.md` <=38 lines):** ONLY target question, freshness cutoff date, accepted source tiers (primary > peer-reviewed > preprints > secondary), and output format. No fabricated priors.
* **L3 (`~/.codex/skills/` — Load BEFORE matching work):**
  - Primary-source retrieval, freshness & claim-level provenance -> `source-verification`
  - Counter-evidence search, bias checks & confidence rating -> `counter-evidence-audit`
  - Two-stage citation verification & trajectory check -> `citation-gate`
* **L4 (`~/.codex/agents/*.toml`):** `citation_verifier` (read-only stage-2 verifier: matches claim text to actual source excerpt) | `devils_advocate` (actively searches contradicting studies & edge conditions).

## 1. TWO-STAGE VERIFICATION & TRAJECTORY HYGIENE
* **Never Fabricate Citations From Memory:** Every author, title, year, arXiv ID, DOI, and metric must come from a retrieved source in the current session. Mark missing details **`[UNVERIFIED]`** instead of guessing.
* **Two-Stage Cascade (`HALLMARK` / `CiteAudit`):** (1) Rule-based ID/URL/metadata parser (`citation_audit_guard.py`), (2) semantic claim-to-source check. Flag pre-print-to-published mismatches carefully to avoid false positives.
* **Step-by-Step Trajectory Check (`arXiv:2601.22984`):** Validate intermediate claims *before* synthesizing the final report so early errors never compound downstream.

## 2. EPISTEMIC HONESTY & BIAS CONTROL
* **Tag Every Key Claim:** **`FACT`** (directly backed by cited primary source + date), **`INFERENCE`** (reasoned synthesis from facts), or **`UNVERIFIED`** (needs check). Distinguish **intrinsic** (contradicts given source) vs. **extrinsic** (unsupported outside claim) errors (*HalluLens* 2025).
* **Mandatory Counter-Evidence:** Search explicitly for replications, negative results, limitations, and opposing findings before recommending any decision. Watch for **prestige/citation bias** (defaulting to famous authors).

## 3. FRESHNESS & HIGH-STAKES HUMAN GATE
* **Date Stamp Everything:** State publication date and retrieval date; prefer current primary sources over undated summaries.
* **Human-in-the-Loop:** Automated citation verifiers shrink error space but still produce false positives/negatives — flag high-stakes legal/medical/scientific citations for human check.
* **Output Line:** `RESEARCH_VERIFY: sources=<N> | verified=<k/N> | counter_ev=<N> | unverified:<0|N> | confidence:<HIGH|MED|LOW>`
