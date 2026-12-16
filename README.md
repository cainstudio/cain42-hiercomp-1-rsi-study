# CAIN-42 HIERCOMP-1: Unconfounded Equal-Ledger Hierarchical Compositional RSI & Cross-Domain Failure Audit

**Mandatory Scientific Status:**  
`AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification of this repository: open`

## Headline Result (20 Fresh Confirmatory Seeds `101..120`, `61,440` Held-Out Evaluations)
- **Preregistered Primary Hypotheses:** **`2/10` SUPPORTED (`H5`, `H6`); `8/10` NOT SUPPORTED (`H1`–`H4`, `H7`–`H10`)** under strict fail-closed Holm-Bonferroni (`p < 0.05`), family-clustered bootstrap 95% CI `> 0`, SESOI, and full-ledger compute caps.
- **Key Positive (`H5`, `H6` PASS — Directly Addressing V13 Audit's Equal-Total-Ops Failure):** On `BOOL4` (4-variable Boolean circuits, 12 visible / 4 hidden rows, strict family/target disjointness), autonomous discovery + Pareto gating + evolved Meta-Evaluator (`G4_META_EVAL`) solved **`52.0%`** (`29.2%` depth-shift OOD, `54.6%` hand-authored) vs **`29.9%`** (`0.0%` OOD) for an **unconfounded OE-ON equal-ledger baseline (`OE_EQ_LEDGER_G4`)** — a **`+22.03pp`** gain (`20+/0-/0=`, Holm `p = 0.00001`, family CI `[+13.6pp, +39.5pp]`) while spending **`0.883×` total full-ledger ops** (`2.07M` vs `2.34M`) and **`0.864×` total full-ledger CPU** (`0.060s` vs `0.069s`). It also beat `RANDOM_LIB` (`+23.18pp`, `20+/0-`) and frozen human-engineered `HAND_BASELINE` (`+4.01pp`, `18+/1-/1=`, `p = 0.00004`).
- **Key Honest Failures & Regressions (`H2`, `H3`, `H7`, `H8`, `H9`, `H10` NOT SUPPORTED):**
  - **Round-2/3 compounding plateau (`H2` `+0.00pp`, `H3` `-0.47pp`)** and **second-order policy null (`H7` `+0.00pp`)**: multi-round compounding and self-improving discovery policy remain unestablished here.
  - **Zero-shot transfer regression on 14-primitive domains (`H8` `REG8`: `-9.01pp`, `0+/20-`; `H9` `SEQ1D`: `-4.38pp`, `0+/20-`)**: forensically traced to (a) negative transfer of `prioritize_macros = true` from `BOOL4` starving base primitives, and (b) a depth-4 forward-search wall blocking autonomous discovery of `MAX`/`BOR`/`SORT_DESC`/`VMAX` (where `HAND_BASELINE` reaches `30.4%` and `51.6%`).
  - **Meta-Evaluator (`H4` `+0.05pp`, `H10` `+0.21pp`)**: beat negated control (`+3.28pp`, `16+/4-`, `p = 0.0059`), but did not beat cost-ordered first-fit by the preregistered SESOI.

## Verify Offline (Zero CAIN Infrastructure Required)
```bash
python3 -I -B verifier/verify_hiercomp_offline.py
```
Full clean-room C99 compilation & bit-exact 20-seed reproduction:
```bash
./rerun.sh
```

## Key Artifacts
- [PREREGISTRATION.md](PREREGISTRATION.md) — Formal hypotheses & fail-closed criteria (frozen at `2026-12-16T02:20:41Z`)
- [HIERCOMP1_REPORT.md](HIERCOMP1_REPORT.md) — Complete scientific report, arm tables, and failure forensics
- [REPLICATION_GUIDE.md](REPLICATION_GUIDE.md) — Epistemic tiers and standalone reproduction instructions
- [BACKLOG_NEXT_CYCLES.md](BACKLOG_NEXT_CYCLES.md) — Prioritized Cycle-2 (`HIERCOMP-2`) research plan
- [engine/hiercomp.c](engine/hiercomp.c) — Zero-dependency C99 3-domain synthesis & discovery engine
- [verifier/clean_rescore.py](verifier/clean_rescore.py) — Independent Python S-expression re-executor (`36,175/36,175` programs, `0` mismatches)
- [verifier/verify_hiercomp_offline.py](verifier/verify_hiercomp_offline.py) — 8-check offline verifier + 8-vector tamper suite
- [FROZEN.sha256](FROZEN.sha256) & [MANIFEST.sha256](MANIFEST.sha256) — Cryptographic integrity manifests

## External verification of CAIN-42
[Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) signed a paid offline review of 100 public repositories (165 checks, 8 December 2026). [Darla Brown](https://zenodo.org/records/25246277) signed a reproduction of the frozen KSR-81R engine (15 December 2026; raw output not public yet). Neither covered this repository.
