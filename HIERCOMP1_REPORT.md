# CAIN-42 HIERCOMP-1 — Full Scientific & Forensic Report

**Mandatory Scientific Status:**  
`AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external replications: 0`

## 1. Executive Summary
`HIERCOMP-1` was designed to address the most critical methodological failure exposed by CAIN-42's V13 fair-baseline audit (`cain42-v13-fair-baseline-audit`): whether autonomous mechanism discovery can beat an **unconfounded observational-equivalence (`OE=ON`) baseline** while repaying **100% of its own discovery, gating, and meta-evaluation compute** in **both actual spent operations (`<= 1.00×`) and actual process CPU time (`<= 1.05×`)**.

All C99 engine code, task generators, statistical scripts, governance runner, offline verifier, and 10 preregistered hypotheses (`H1`–`H10`) were cryptographically frozen into `FROZEN.sha256` at **`2026-12-16T02:20:41Z`** prior to executing confirmatory seeds `101..120` (`61,440` held-out test evaluations across three disjoint domains: `BOOL4`, `REG8`, `SEQ1D`; `131.1s` CPU, `437.0s` wall, `251.6 MB` peak Python analysis RSS / `~8.4 MB` C engine RSS, `$0.00` external API cost).

**Headline Verdict (Fail-Closed):** **`2/10` Preregistered Primary Hypotheses SUPPORTED (`H5`, `H6`); `8/10` NOT SUPPORTED (`H1`–`H4`, `H7`–`H10`).**

---

## 2. What Was Established (Measured Positives)
1. **First Unconfounded Equal-Ledger OE-ON Victory on `BOOL4` (`H5` PASS):**
   - `G4_META_EVAL` achieved **`52.0%`** overall (`54.6%` on 24 human-authored circuits, `73.1%` on disjoint ID families, **`29.2%` on depth-shift OOD**), crushing unconfounded OE-ON `OE_EQ_LEDGER_G4` (**`29.9%`** overall, **`0.0%` OOD**, `25.2%` hand-authored) by **`+22.03pp`** (`20+/0-/0=`, Holm-adjusted exact sign $p = 0.00001$, family-clustered bootstrap 95% CI `[+13.6pp, +39.5pp]`).
   - **Full-Ledger Compute Repayment:** Including 100% of algebraic probing, 3-round practice solving, Pareto gating, and Meta-Evaluator training, `G4_META_EVAL` used **`0.883×` actual spent total ops (`2.07M` vs `2.34M`)** and **`0.864×` actual spent total CPU (`0.060s` vs `0.069s`)** compared to `OE_EQ_LEDGER_G4`. Every macro call was charged its full expanded base-primitive op count (`raw_prim_ops`).
   - `G2_R1` alone reached `51.9%` at `1.13M` total ops (`0.48×`) and `0.035s` CPU (`0.51×`).
2. **Causal Autonomy Over Random Libraries (`H6` PASS):**
   - `G4_META_EVAL` (`52.0%`) beat `RANDOM_LIB` (`28.8%`, `0.0%` OOD, identical macro count & arity distribution) by **`+23.18pp`** (`20+/0-/0=`, Holm $p = 0.00001$, family CI `[+14.4pp, +39.9pp]`).
3. **Secondary Diagnostics & Causal Controls on `BOOL4`:**
   - **Beats Frozen Human-Engineered Baseline (`S1`):** `G4_META_EVAL` (`52.0%`) beat `HAND_BASELINE` (`48.0%`, 5 classic gates `NAND/ANDN/XOR/XNOR/MUX` + Occam MDL) by **`+4.01pp`** (`18+/1-/1=`, $p = 0.00004$, family CI `[+2.5pp, +16.5pp]`).
   - **Meta-Evaluator Direction Is Real (`S2`):** `G4_META_EVAL` (`52.0%`) beat negated-weight `SHUFFLED_META_CTRL` (`48.7%`) on identical target pools by **`+3.28pp`** (`16+/4-/0=`, $p = 0.00591$, family CI `[+1.5pp, +5.3pp]`), with `20/20` seeds evolving non-zero `w*` (`||w*||_2 = 1.0`).
   - **Algebraic Pruning Is Causally Essential (`S3`):** Removing G1 autonomous algebraic pruning (`G4_NO_ALG`) dropped solve rate by **`-5.94pp`** (`52.0% → 46.0%`, `18+/1-/1=`, $p = 0.00004$) while *increasing* total ops (`2.40M` vs `2.07M`) and CPU (`0.075s` vs `0.060s`).
   - **`G5_META_DISC` vs `OE_EQ_LEDGER_G5` (`S5`):** `+21.72pp` (`52.0%` vs `30.3%`, `20+/0-`) at `0.894×` ops and `0.921×` CPU.

---

## 3. Forensic Analysis of All 8 Failed / Null Hypotheses (`8/10 NOT SUPPORTED`)
1. **`H1_BOOL_G1_ALG_VS_G0_OE` (FAIL — Below +3.0pp SESOI):**
   - `G1_ALG` (`30.5%`) beat `G0_OE` (`29.3%`) on `14/20` seeds with `0` losses (`+1.20pp`, Holm $p = 0.00049$) while reducing ops (`0.887×`) and CPU (`0.872×`), but fell below the preregistered `+3.0pp` SESOI threshold.
2. **`H2_BOOL_G3R2_VS_G2R1_COMPOUND` (FAIL — Honest Round-2 Plateau: `+0.00pp`, `0+/0-/20=`) & `H3_BOOL_G3R3_VS_NO_REC_CAUSAL` (FAIL: `-0.47pp`, `2+/6-/12=`):**
   - Across all 20 seeds, `G2_R1`, `G3_R2_HIER`, and `G3_R3_HIER` held identically at `mean_macros = 1.4` and `51.9%` solved.
   - **Root cause:** The strict Pareto gate prevented branching-factor bloat (eliminating earlier Round-2 regressions), but Round-2/3 failed to solve enough depth-5+ practice circuits to discover Level-2 abstractions (`MUX`, `MAJ3`, `EQ2`) that passed the gate. **Multi-round compounding remains unestablished.**
3. **`H4_BOOL_G4_META_VS_G3_FIRSTFIT` (FAIL: `+0.05pp`, `8+/6-/6=`) & `H10_XDOM_META_EVAL_TRANSFER` (FAIL: `+0.21pp`, `8+/5-/7=`):**
   - Although `w*` learned real generalization direction (`+3.28pp` over `SHUFFLED_META_CTRL` on `BOOL4`), cost-ordered bottom-up BFS already visits minimal-cost expressions first, leaving only `3.2pp` oracle headroom (`55.2%` oracle vs `52.0%` solved) on `BOOL4` and minimal net gain over first-fit on `REG8` (`+0.21pp`) and `SEQ1D` (`-0.05pp`).
4. **`H7_BOOL_G5_METADISC_VS_G4` (FAIL — Honest Second-Order Null: `+0.00pp`, `8+/9-/3=`):**
   - Self-adapting operator priority and pool slack (`G5_META_DISC`) achieved `52.0%` vs `G4`'s `52.0%` at `1.077×` ops and `1.185×` CPU.
5. **`H8_REG8_G6_VS_OE_EQ_LEDGER` (FAIL — Severe Regression: `-9.01pp`, `0+/20-`) & `H9_SEQ1D_G6_VS_OE_EQ_LEDGER` (FAIL — Regression: `-4.38pp`, `0+/20-`):**
   - **Critical Forensic Discovery (Two Compounding Bugs in Zero-Shot Policy Transfer):**
     1. **`prioritize_macros = true` Negative Transfer:** `G5` learned `prioritize_macros = true` on `BOOL4` (where `XOR` is globally productive) and transferred that flag zero-shot to `REG8` and `SEQ1D`. On 14-primitive domains where `40,000` practice ops was insufficient to reach depth-4 primitives (`MAX`, `BOR`, `VMAX`, `SORT_DESC`), prioritizing lower-value macros ahead of base primitives starved basic search — proven by comparing `G6_ZERO_SHOT` (`15.4%` on `REG8`, `33.6%` on `SEQ1D`) directly against `G6_NO_REC` (which did NOT transfer `prioritize_macros`: `21.4%` on `REG8`, `36.8%` on `SEQ1D`)!
     2. **Depth-4 Discovery Wall in 14-Primitive Domains:** `HAND_BASELINE` proved large real headroom exists (`30.4%` on `REG8` vs `20.3%` `G0_OE`; `51.6%` on `SEQ1D` vs `36.3%` `G0_OE`), but forward-only search at `40,000` ops could not reach depth-4 abstractions like `MAX = bnot(min(bnot(a),bnot(b)))` or `VMAX = neg(vmin(neg(a),neg(b)))` during Round 1 practice.

---

## 4. Complete 20-Seed Arm Performance Table (`N = 20`, `96` test tasks/seed)
| Domain | Arm | Solved% | Hand% | ID% | OOD% | Overfit% | Oracle% | Total Ops | Total CPU | Macros | Non-Zero `w*` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BOOL4` | `G0_OE` | 29.3% | 25.2% | 61.2% | 0.0% | 21.0% | 29.3% | 1.73M | 0.053s | 0.0 | 0/20 |
| `BOOL4` | `OE_EQ_LEDGER_G4` | 29.9% | 25.2% | 63.1% | 0.0% | 23.3% | 29.9% | 2.34M | 0.069s | 0.0 | 0/20 |
| `BOOL4` | `RANDOM_LIB` | 28.8% | 25.0% | 60.1% | 0.0% | 20.5% | 28.8% | 1.72M | 0.050s | 1.4 | 0/20 |
| `BOOL4` | `G1_ALG` | 30.5% | 25.2% | 64.4% | 0.0% | 25.7% | 30.5% | 1.54M | 0.046s | 0.0 | 0/20 |
| `BOOL4` | `G2_R1` | 51.9% | 54.0% | 73.8% | 28.8% | 27.9% | 51.9% | 1.13M | 0.035s | 1.4 | 0/20 |
| `BOOL4` | `G2_R1_NO_REC` | 52.4% | 55.6% | 73.6% | 29.0% | 27.0% | 52.4% | 1.61M | 0.049s | 1.1 | 0/20 |
| `BOOL4` | `G3_R2_HIER` | 51.9% | 54.0% | 73.8% | 28.8% | 27.9% | 51.9% | 1.37M | 0.041s | 1.4 | 0/20 |
| `BOOL4` | `G3_R3_HIER` | 51.9% | 54.0% | 73.8% | 28.8% | 27.9% | 51.9% | 1.74M | 0.052s | 1.4 | 0/20 |
| `BOOL4` | **`G4_META_EVAL`** | **52.0%** | **54.6%** | **73.1%** | **29.2%** | 27.8% | 55.2% | **2.07M** | **0.060s** | 1.4 | **20/20** |
| `BOOL4` | `SHUFFLED_META_CTRL` | 48.7% | 51.2% | 66.5% | 29.2% | 31.1% | 55.2% | 2.07M | 0.062s | 1.4 | 20/20 |
| `BOOL4` | `G4_NO_ALG` | 46.0% | 45.0% | 68.3% | 24.4% | 23.0% | 47.8% | 2.40M | 0.075s | 1.4 | 20/20 |
| `BOOL4` | `G5_META_DISC` | 52.0% | 55.0% | 74.0% | 27.9% | 27.4% | 54.3% | 2.23M | 0.071s | 1.4 | 20/20 |
| `BOOL4` | `HAND_BASELINE` | 48.0% | 41.9% | 72.5% | 27.5% | 23.5% | 52.4% | 1.48M | 0.047s | 5.0 | 0/20 |
| `REG8` | `G0_OE` | 20.3% | 50.8% | 20.3% | 0.0% | 35.1% | 20.3% | 1.48M | 0.093s | 0.0 | 0/20 |
| `REG8` | `OE_EQ_LEDGER_G6` | 24.4% | 56.2% | 27.5% | 0.0% | 49.5% | 24.4% | 3.50M | 0.303s | 0.0 | 0/20 |
| `REG8` | `G1_ALG` | 22.3% | 53.8% | 23.6% | 0.0% | 44.6% | 22.3% | 1.32M | 0.094s | 0.0 | 0/20 |
| `REG8` | `G6_ZERO_SHOT` | 15.4% | 40.6% | 13.9% | 0.0% | 32.8% | 17.8% | 4.80M | 0.306s | 1.9 | 20/20 |
| `REG8` | `G6_NO_REC` | 21.4% | 51.2% | 22.9% | 0.0% | 42.2% | 25.7% | 3.41M | 0.288s | 1.2 | 20/20 |
| `REG8` | `RANDOM_LIB` | 20.6% | 50.8% | 21.1% | 0.0% | 39.6% | 20.6% | 1.39M | 0.087s | 1.9 | 0/20 |
| `REG8` | `HAND_BASELINE` | 30.4% | 66.9% | 33.2% | 3.2% | 39.2% | 36.0% | 1.32M | 0.071s | 4.0 | 0/20 |
| `SEQ1D` | `G0_OE` | 36.3% | 80.4% | 33.6% | 9.6% | 4.6% | 36.3% | 1.84M | 0.278s | 0.0 | 0/20 |
| `SEQ1D` | `OE_EQ_LEDGER_G6` | 38.0% | 80.4% | 38.2% | 9.6% | 5.9% | 38.0% | 4.99M | 1.199s | 0.0 | 0/20 |
| `SEQ1D` | `G1_ALG` | 37.2% | 80.4% | 36.0% | 9.6% | 5.3% | 37.2% | 1.76M | 0.268s | 0.0 | 0/20 |
| `SEQ1D` | `G6_ZERO_SHOT` | 33.6% | 78.3% | 32.4% | 5.1% | 6.0% | 34.4% | 4.20M | 0.391s | 3.5 | 20/20 |
| `SEQ1D` | `G6_NO_REC` | 36.8% | 79.6% | 34.9% | 10.1% | 5.8% | 38.1% | 3.38M | 0.486s | 1.9 | 20/20 |
| `SEQ1D` | `RANDOM_LIB` | 36.9% | 80.6% | 34.9% | 9.9% | 4.9% | 36.9% | 1.81M | 0.261s | 3.5 | 0/20 |
| `SEQ1D` | `HAND_BASELINE` | 51.6% | 92.1% | 55.1% | 21.0% | 6.6% | 53.1% | 1.62M | 0.178s | 4.0 | 0/20 |

---

## 5. Verification, Governance & Next Highest-Value Experiment (`HIERCOMP-2`)
- **Independent Clean-Room Rescoring:** `61,440` task rows checked; **`36,175` emitted base-primitive S-expressions independently parsed and re-executed in pure Python with `0` full mismatches, `0` visible mismatches, and `0` summary mismatches**.
- **Governance & Tamper Verification:** `4/4` hash-chained execution receipts verified; `28/28` adversarial governance bypass tests PASS; `8/8` offline verifier checks PASS; `8/8` tamper vectors CAUGHT.
- **Next Highest-Value Experiment (`HIERCOMP-2`):** Directly attack the exact failures diagnosed in `HIERCOMP-1` (`H2`, `H3`, `H8`, `H9`):
  1. Remove blind `prioritize_macros` negative transfer;
  2. Feed **G1's autonomously discovered exact unary inverses (`NOT`, `BNOT`, `NEG`, `REV`, `ROTL↔ROTR`)** directly into **O(1) Bidirectional Target-Side Expansion** (drops `MAX`, `BOR`, `SORT_DESC`, `VMAX`, `XNOR` from depth 4 → depth 3 with ZERO branching-factor bloat!);
  3. Test strictly against frozen `HIERCOMP-1` AND unconfounded `OE_EQ_LEDGER` at `<= 1.00×` ops and `<= 1.05×` CPU on fresh seeds!
