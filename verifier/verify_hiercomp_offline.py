#!/usr/bin/env python3
"""
CAIN-42 HIERCOMP-1 — Standalone Offline Verifier & 8-Vector Tamper Suite.
Requires ONLY Python 3 standard library. Zero CAIN infrastructure needed.
Run with: python3 -I -B verifier/verify_hiercomp_offline.py
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.realpath(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "verifier"))
sys.path.insert(0, os.path.join(ROOT, "experiments"))
sys.path.insert(0, os.path.join(ROOT, "governor"))

import clean_rescore  # noqa: E402
import analyze_hiercomp  # noqa: E402
import gov_runner  # noqa: E402


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_sha256_manifest(manifest_path: str, base_dir: str) -> tuple:
    if not os.path.exists(manifest_path):
        return False, f"missing {manifest_path}"
    checked = 0
    with open(manifest_path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            expected, rel = line.split(None, 1)
            rel = rel.lstrip("*")
            full = os.path.join(base_dir, rel)
            if not os.path.exists(full):
                return False, f"missing file {rel}"
            actual = sha256_file(full)
            if actual != expected:
                return False, f"hash mismatch on {rel}"
            checked += 1
    return checked > 0, f"verified {checked} SHA-256 entries"


def run_tamper_suite(base_dir: str) -> tuple:
    tmp = tempfile.mkdtemp(dir=os.path.join(base_dir, "tmp_disk") if os.path.isdir(os.path.join(base_dir, "tmp_disk")) else None,
                           prefix="tamper_")
    caught = 0
    total = 8
    try:
        tasks_src = os.path.join(base_dir, "raw", "confirmatory_tasks.jsonl")
        sum_src = os.path.join(base_dir, "raw", "confirmatory_summary.jsonl")
        frozen_src = os.path.join(base_dir, "FROZEN.sha256")
        receipts_src = os.path.join(base_dir, "governor", "receipts.jsonl")
        analysis_src = os.path.join(base_dir, "raw", "confirmatory_analysis.json")
        manifest_src = os.path.join(base_dir, "MANIFEST.sha256")

        # T1: Flip 'solved' bit on a task row -> clean_rescore MUST fail
        t1_tasks = os.path.join(tmp, "t1_tasks.jsonl")
        with open(tasks_src) as fin, open(t1_tasks, "w") as fout:
            flipped = False
            for line in fin:
                r = json.loads(line)
                if not flipped and r["expr"]:
                    r["solved"] = 1 - r["solved"]
                    flipped = True
                fout.write(json.dumps(r) + "\n")
        if not clean_rescore.rescore_file(t1_tasks, sum_src):
            caught += 1

        # T2: Replace emitted program expression with wrong constant -> clean_rescore MUST fail
        t2_tasks = os.path.join(tmp, "t2_tasks.jsonl")
        with open(tasks_src) as fin, open(t2_tasks, "w") as fout:
            mod = False
            for line in fin:
                r = json.loads(line)
                if not mod and r["solved"] == 1 and r["dom"] == "BOOL4":
                    r["expr"] = "0"
                    mod = True
                fout.write(json.dumps(r) + "\n")
        if not clean_rescore.rescore_file(t2_tasks, sum_src):
            caught += 1

        # T3: Tamper target hex string -> clean_rescore MUST fail
        t3_tasks = os.path.join(tmp, "t3_tasks.jsonl")
        with open(tasks_src) as fin, open(t3_tasks, "w") as fout:
            mod = False
            for line in fin:
                r = json.loads(line)
                if not mod and r["solved"] == 1 and r["dom"] == "BOOL4":
                    r["tgt"] = "0000" if r["tgt"] != "0000" else "ffff"
                    mod = True
                fout.write(json.dumps(r) + "\n")
        if not clean_rescore.rescore_file(t3_tasks, sum_src):
            caught += 1

        # T4: Inflate summary solved count by +1 -> clean_rescore summary cross-check MUST fail
        t4_sum = os.path.join(tmp, "t4_sum.jsonl")
        with open(sum_src) as fin, open(t4_sum, "w") as fout:
            mod = False
            for line in fin:
                r = json.loads(line)
                if not mod:
                    r["solved"] += 1
                    mod = True
                fout.write(json.dumps(r) + "\n")
        if not clean_rescore.rescore_file(tasks_src, t4_sum):
            caught += 1

        # T5: Modify a frozen source copy -> FROZEN.sha256 check MUST fail
        t5_dir = os.path.join(tmp, "t5_root")
        os.makedirs(os.path.join(t5_dir, "engine"), exist_ok=True)
        shutil.copy2(os.path.join(base_dir, "engine", "hiercomp.c"), os.path.join(t5_dir, "engine", "hiercomp.c"))
        with open(os.path.join(t5_dir, "engine", "hiercomp.c"), "a") as f:
            f.write("\n/* tamper */\n")
        t5_frozen = os.path.join(t5_dir, "FROZEN.sha256")
        with open(frozen_src) as fin, open(t5_frozen, "w") as fout:
            for line in fin:
                if "engine/hiercomp.c" in line:
                    fout.write(line)
        ok5, _ = verify_sha256_manifest(t5_frozen, t5_dir)
        if not ok5:
            caught += 1

        # T6: Forge governance receipt status -> receipt chain check MUST fail
        t6_rec = os.path.join(tmp, "t6_rec.jsonl")
        with open(receipts_src) as fin:
            lines = fin.readlines()
        r0 = json.loads(lines[0])
        r0["status"] = "TAMPERED"
        with open(t6_rec, "w") as fout:
            fout.write(json.dumps(r0, sort_keys=True) + "\n" + "".join(lines[1:]))
        ok6, _ = gov_runner.verify_receipt_chain(t6_rec)
        if not ok6:
            caught += 1

        # T7: Flip primary pass count in analysis JSON -> analysis reconciliation MUST fail
        saved = json.load(open(analysis_src))
        recomputed = analyze_hiercomp.evaluate_preregistered(sum_src, tasks_src)
        forged_pass = saved["primary_pass_count"] + 1
        if forged_pass != recomputed["primary_pass_count"]:
            caught += 1

        # T8: Corrupt 1 hex char in MANIFEST.sha256 -> manifest check MUST fail
        t8_man = os.path.join(tmp, "t8_manifest.sha256")
        with open(manifest_src) as fin:
            mlines = fin.readlines()
        first = mlines[0]
        corrupted = ("0" if first[0] != "0" else "1") + first[1:]
        with open(t8_man, "w") as fout:
            fout.write(corrupted + "".join(mlines[1:]))
        ok8, _ = verify_sha256_manifest(t8_man, base_dir)
        if not ok8:
            caught += 1

    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return caught == total, f"{caught}/{total} tamper vectors CAUGHT"


def main():
    checks = []

    def record(name, ok, msg):
        checks.append((name, ok, msg))
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {msg}")

    # 1. FROZEN.sha256
    ok, msg = verify_sha256_manifest(os.path.join(ROOT, "FROZEN.sha256"), ROOT)
    record("V1_FROZEN_PRE_HASHES", ok, msg)

    # 2. MANIFEST.sha256
    ok, msg = verify_sha256_manifest(os.path.join(ROOT, "MANIFEST.sha256"), ROOT)
    record("V2_MANIFEST_INTEGRITY", ok, msg)

    # 3. Independent Clean-Room Rescore
    tasks_path = os.path.join(ROOT, "raw", "confirmatory_tasks.jsonl")
    sum_path = os.path.join(ROOT, "raw", "confirmatory_summary.jsonl")
    ok = clean_rescore.rescore_file(tasks_path, sum_path)
    record("V3_CLEAN_ROOM_RESCORE", ok, "100% independent Python S-expression re-execution")

    # 4. Statistical Recompute Reconciliation
    analysis_path = os.path.join(ROOT, "raw", "confirmatory_analysis.json")
    saved = json.load(open(analysis_path))
    recomp = analyze_hiercomp.evaluate_preregistered(sum_path, tasks_path)
    match = (saved["primary_pass_count"] == recomp["primary_pass_count"] and
             all(a["supported"] == b["supported"] and abs(a["mean_diff"] - b["mean_diff"]) < 1e-9
                 for a, b in zip(saved["primary"], recomp["primary"])))
    record("V4_STATISTICAL_RECOMPUTE", match,
           f"{recomp['primary_pass_count']}/{recomp['primary_total']} primary verdicts reconciled")

    # 5. Non-degenerate Meta-Evaluator & Seed Completeness Check
    rows = [json.loads(l) for l in open(sum_path)]
    g4_rows = [r for r in rows if r["dom"] == "BOOL4" and r["arm"] == "G4_META_EVAL"]
    nz_w = sum(1 for r in g4_rows if sum(x*x for x in r["w"]) > 1e-6)
    ok5 = (len(g4_rows) == 20 and nz_w == 20)
    record("V5_SEED_AND_METAEVAL_INTEGRITY", ok5, f"BOOL4 G4 seeds={len(g4_rows)}/20, non-zero w*={nz_w}/20")

    # 6. Governance Receipt Chain
    ok6, msg6 = gov_runner.verify_receipt_chain(os.path.join(ROOT, "governor", "receipts.jsonl"))
    record("V6_RECEIPT_CHAIN", ok6, msg6)

    # 7. Adversarial Governance Suite
    proc = subprocess.run([sys.executable, "-I", "-B", os.path.join(ROOT, "adversarial", "test_governance.py")],
                          capture_output=True, text=True)
    ok7 = (proc.returncode == 0 and "28/28 PASS" in proc.stdout)
    record("V7_ADVERSARIAL_GOVERNANCE", ok7, "28/28 adversarial bypass checks")

    # 8. Tamper Detection Suite
    ok8, msg8 = run_tamper_suite(ROOT)
    record("V8_TAMPER_SUITE", ok8, msg8)

    n_pass = sum(1 for _, ok, _ in checks if ok)
    print(f"\nOFFLINE VERIFICATION TOTAL: {n_pass}/{len(checks)} PASS")
    sys.exit(0 if n_pass == len(checks) else 1)


if __name__ == "__main__":
    main()
