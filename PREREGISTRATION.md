# CAIN-42 HIERCOMP-1 — Formal Preregistration

**Mandatory Scientific Status:**  
`AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external replications: 0`

**Freeze Protocol:** Written and SHA-256 frozen in `FROZEN.sha256` BEFORE executing any confirmatory seed (`101..120`). Only development seeds `1..3` were used to debug engine memory safety, JSON formatting, and search headroom.

---

## 1. Scientific Questions & Targeted Historical Bottlenecks
HIERCOMP-1 directly addresses five verified failures/limitations from CAIN-42's historical record (V6–V13, DISCOP-1/2, ASCENT-1, LINEAGE-1/2/3):
1. **Confounded Baselines (V13 Audit Finding):** Observational Equivalence (`OE`) deduplication is enabled (`OE=ON`) on **100% of arms**, including `G0_OE` and every equal-compute ledger baseline (`OE_EQ_LEDGER_G4`, `OE_EQ_LEDGER_G5`, `OE_EQ_LEDGER_G6`).
2. **CPU & Op Overhead Under Full-Ledger Accounting (V10 & V13 H1):** Implemented in portable deterministic C99 (`gcc -O3`), charging every macro execution by its **full expanded base-primitive op count (`raw_prim_ops`)** and tracking both exact ops and `CLOCK_PROCESS_CPUTIME_ID` across **all** discovery, probing, gating, meta-evaluation, and test phases.
3. **Round-2/3 Branching Bloat & Non-Compounding (LINEAGE-2, V7/V8, ASCENT-1, V13 H6):** Contrasts 1-round discovery (`G2_R1`), non-recursive flat practice (`G2_R1_NO_REC`), and 2–3 round Pareto-gated hierarchical discovery (`G3_R2_HIER`, `G3_R3_HIER`) using multi-cut structural anti-unification + automatic G1 algebraic law re-probing on newly invented macros.
4. **Evaluator Collapse Under Partial Supervision (V13 H10):** Replaces OE target collapse with a **Non-Collapsing Bounded Target Pool** + autonomously evolved 8-feature domain-agnostic Meta-Evaluator `w*` trained on self-generated practice holdouts, tested against naive first-fit (`G3_R3_HIER`, `G6_NO_META_EVAL`) and negated-weight control (`SHUFFLED_META_CTRL`).
5. **Cross-Domain Zero-Shot Transfer (`G6`) to Structurally Unfamiliar Domains:** Freezes `(w*, theta*)` learned ONLY on `BOOL4` (4-variable Boolean circuits, 12 visible / 4 hidden rows) and transfers them ZERO-SHOT (no retraining of `w*` or `theta*`) into two completely disjoint domains sharing zero types or primitives:
   - **`REG8`**: 8-bit modular register & bitwise bytecode synthesis (3 visible / 13 hidden I/O pairs).
   - **`SEQ1D`**: 1D 4-element integer sequence algebra (2 visible / 10 hidden sequence pairs).

---

## 2. Experimental Design (Confirmatory Study)
- **Confirmatory Seeds:** `101..120` (`N = 20` independent fresh seeds, never run prior to freeze).
- **Budgets:** `--prac-budget 40000 --test-budget 30000` (all arms; `OE_EQ_LEDGER_*` receives expanded per-task budget targeting $\ge 1.00\times$ actual spent full-ledger ops of the learned arm).
- **Strict Practice/Test Disjointness:**
  - `36` practice tasks per seed per domain (`EVEN` structural families only).
  - `96` held-out test tasks per seed per domain: `24 HAND` (human-authored canonical specs) + `36 ID` (`ODD` families, Tier 1–2) + `36 OOD` (`ODD` families, Tier 3 compositional depth shift).
  - Hard zero-overlap invariant: every practice task's full output vector is verified to be strictly disjoint from all `96` test tasks.
- **Total Confirmatory Held-Out Evaluations:**
  - `BOOL4`: `13 arms × 96 tasks × 20 seeds = 24,960`
  - `REG8`: `9 arms × 96 tasks × 20 seeds = 17,280`
  - `SEQ1D`: `9 arms × 96 tasks × 20 seeds = 17,280`
  - **Total = `59,520` held-out test evaluations** (every emitted S-expression independently re-executed in pure Python by `verifier/clean_rescore.py`).

---

## 3. Ten Preregistered Primary Hypotheses & Fail-Closed Acceptance Rules
A primary hypothesis is **SUPPORTED** if and only if **ALL** of the following hold simultaneously:
1. `mean_diff >= SESOI` (smallest effect size of interest),
2. Holm-Bonferroni corrected exact one-sided seed sign-test `p_seed_holm < 0.05` (exact integer `math.comb`),
3. Task-family-clustered bootstrap 95% CI lower bound `> 0.0` (10,000 deterministic resamples over independent task families), AND
4. Full-ledger compute caps satisfied where specified (`ops_ratio <= require_ops_cap` AND `cpu_ratio <= require_cpu_cap`).

Any failure of any single criterion yields **NOT SUPPORTED** (fail-closed, zero post-hoc exceptions).

| ID | Domain | Contrast (`A` vs `B`) | SESOI | Full-Ledger Caps (`ops`, `cpu`) | Honest Pre-Run Prediction |
|---|---|---|---:|---|---|
| `H1_BOOL_G1_ALG_VS_G0_OE` | `BOOL4` | `G1_ALG` vs `G0_OE` | `+3.0pp` | `<=1.00x`, `<=1.00x` | Uncertain (algebraic pruning saves ops/CPU strongly, accuracy gain may be < +3pp) |
| `H2_BOOL_G3R2_VS_G2R1_COMPOUND` | `BOOL4` | `G3_R2_HIER` vs `G2_R1` | `+4.0pp` | none | Uncertain (depends on R2 unlocking Level-2 abstractions beyond R1) |
| `H3_BOOL_G3R3_VS_NO_REC_CAUSAL` | `BOOL4` | `G3_R3_HIER` vs `G2_R1_NO_REC` | `+5.0pp` | none | Challenging (strong causal bar; flat 36-task pass is a tough competitor) |
| `H4_BOOL_G4_META_VS_G3_FIRSTFIT` | `BOOL4` | `G4_META_EVAL` vs `G3_R3_HIER` | `+4.0pp` | none | Uncertain (depends on pool diversity; `G4 vs SHUFFLED` expected positive) |
| `H5_BOOL_G4_VS_OE_EQ_LEDGER` | `BOOL4` | `G4_META_EVAL` vs `OE_EQ_LEDGER_G4` | `+5.0pp` | `<=1.00x`, `<=1.05x` | **Expected PASS** (strong autonomous abstraction + OOD leap at <=1x full compute) |
| `H6_BOOL_G4_VS_RANDOM_LIB` | `BOOL4` | `G4_META_EVAL` vs `RANDOM_LIB` | `+5.0pp` | none | **Expected PASS** (autonomous selection beats random macros of identical arity) |
| `H7_BOOL_G5_METADISC_VS_G4` | `BOOL4` | `G5_META_DISC` vs `G4_META_EVAL` | `+3.0pp` | none | **Expected HARD / LIKELY NULL** (second-order policy adaptation is hard to beat G4) |
| `H8_REG8_G6_VS_OE_EQ_LEDGER` | `REG8` | `G6_ZERO_SHOT` vs `OE_EQ_LEDGER_G6` | `+5.0pp` | `<=1.00x`, `<=1.05x` | **Uncertain** (depends on R1 discovering MAX/BOR/MUL3 & beating full-ledger OE) |
| `H9_SEQ1D_G6_VS_OE_EQ_LEDGER` | `SEQ1D` | `G6_ZERO_SHOT` vs `OE_EQ_LEDGER_G6` | `+5.0pp` | `<=1.00x`, `<=1.05x` | **Uncertain** (depends on depth-3 cut discovering SORT_DESC/VMAX/VABSDIFF) |
| `H10_XDOM_META_EVAL_TRANSFER` | `REG8` | `G6_ZERO_SHOT` vs `G6_NO_META_EVAL` | `+3.0pp` | none | **Uncertain** (zero-shot `w*` transfer across disjoint semantics is a strict test) |

---

## 4. Secondary Controls, Ablations & Integrity Checks
We additionally log and report without cherry-picking:
- Frozen human-engineered baseline (`HAND_BASELINE`) in all 3 domains.
- Causal direction control (`SHUFFLED_META_CTRL`: negated `w*` on identical candidate pools).
- Algebraic pruning ablation (`G4_NO_ALG`).
- Non-recursive flat practice control (`G2_R1_NO_REC` in `BOOL4`, `G6_NO_REC` in `REG8` and `SEQ1D`).
- `G5_META_DISC` vs `OE_EQ_LEDGER_G5`.
- `SEQ1D` meta-evaluator transfer (`G6_ZERO_SHOT` vs `G6_NO_META_EVAL`).
- 100% independent Python clean-room S-expression rescoring, 28/28 adversarial governance checks, 8/8 offline verifier checks, and 8/8 tamper detection vectors.
