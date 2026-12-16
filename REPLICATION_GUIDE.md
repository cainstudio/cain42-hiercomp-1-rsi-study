# CAIN-42 HIERCOMP-1 — Independent Replication Guide

**Mandatory Scientific Status:**  
`AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external replications: 0`

This replication package requires **ZERO CAIN-42 infrastructure**, zero external datasets, zero API keys, and zero third-party Python packages. It requires only:
- A C99 compiler (`gcc` or `clang`) with standard math library (`-lm`)
- Python 3.8+ (standard library only)

---

## 1. Epistemic Distinction (Four Separate Standards)
We strictly separate four verification tiers and never conflate them:
1. **Internal Verification (Completed here):** Running `verify_hiercomp_offline.py` and `rerun.sh` on this repository's artifacts by the originating CAIN-42 team. Proves internal mathematical consistency, bit-exact determinism, and tamper sensitivity — **NOT** independent replication.
2. **External Attestation (0 for HIERCOMP-1):** Cryptographic timestamping or third-party hash witnessing of sealed archives. Proves immutability and pre-registration order — **NOT** scientific replication.
3. **Independent Reproduction (0 for HIERCOMP-1):** An unaffiliated researcher running `./rerun.sh` and `python3 -I -B verifier/verify_hiercomp_offline.py` on independent hardware and confirming bit-exact agreement with sealed raw logs.
4. **Independent Scientific Replication (0 for HIERCOMP-1):** An unaffiliated research group implementing the underlying algorithms independently from `PREREGISTRATION.md` (without copying `engine/hiercomp.c`), testing on fresh task families/domains, and evaluating whether the claimed effects replicate.

---

## 2. Quickstart: Offline Verification (~15 seconds, no compilation needed)
```bash
git clone https://github.com/cainstudio/cain42-hiercomp-1-rsi-study.git
cd cain42-hiercomp-1-rsi-study
python3 -I -B verifier/verify_hiercomp_offline.py
```
This verifies:
- `V1`: Pre-registration freeze hashes (`FROZEN.sha256`)
- `V2`: Full publication archive hashes (`MANIFEST.sha256`)
- `V3`: 100% independent Python clean-room re-execution of every emitted S-expression across `BOOL4`, `REG8`, and `SEQ1D`
- `V4`: Exact recomputation of all 10 preregistered hypotheses (`math.comb` exact sign tests, Holm-Bonferroni correction, family-clustered bootstrap CIs, full-ledger op & CPU ratios)
- `V5`: Seed completeness (`20/20`) and non-degenerate Meta-Evaluator weight vectors (`||w*||_2 > 0`)
- `V6`: SHA-256 hash-chained governance receipts (`governor/receipts.jsonl`)
- `V7`: 28/28 adversarial governance bypass suite
- `V8`: 8/8 synthetic tamper detection suite

---

## 3. Full Clean-Room Re-Execution from C Source (~2–5 minutes, <16 MB RAM)
```bash
./rerun.sh
```
This compiles `engine/hiercomp.c` from scratch with `gcc -O3 -Wall -Wextra -Werror`, executes all `20` confirmatory seeds (`101..120`, `59,520` held-out evaluations across `BOOL4`, `REG8`, and `SEQ1D`), runs independent Python S-expression rescoring, recomputes exact statistics, and verifies bit-exact agreement on every solve count, overfit count, op count, and discovered library count against `raw/confirmatory_summary.jsonl`.

---

## 4. What Remains Unverified Outside CAIN-42
- Independent execution on third-party hardware (`0` independent reproductions).
- Independent re-implementation on outsider-authored benchmarks (`0` independent scientific replications).
- Security review of `governor/gov_runner.py` (this is a research-workspace default-deny runner, not the production MCPGate).
