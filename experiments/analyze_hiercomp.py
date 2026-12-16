#!/usr/bin/env python3
"""
CAIN-42 HIERCOMP-1 — Exact Statistical Analysis & Preregistered Hypothesis Evaluator.
Pure Python 3 stdlib (zero external dependencies).
Implements:
  - Exact integer binomial sign test (math.comb, zero float-rounding bugs)
  - Exact family-level sign test over independent task families
  - Deterministic task-family-clustered bootstrap 95% CI (10,000 resamples)
  - Holm-Bonferroni FWER correction across all primary hypotheses
  - Strict full-ledger compute accounting (train+test ops AND train+test CPU)
"""
import json
import math
import random
import sys
from collections import defaultdict


def exact_sign_p_greater(wins: int, losses: int) -> float:
    """Exact one-sided binomial sign test P(X >= wins | n = wins + losses, p = 0.5)."""
    n = wins + losses
    if n == 0:
        return 1.0
    num = sum(math.comb(n, k) for k in range(wins, n + 1))
    return num / (1 << n)


def exact_sign_p_twosided(wins: int, losses: int) -> float:
    n = wins + losses
    if n == 0:
        return 1.0
    k = max(wins, losses)
    p1 = exact_sign_p_greater(k, n - k)
    return min(1.0, 2.0 * p1)


def bootstrap_ci(vals, n_boot: int = 10000, seed: int = 20261216):
    if not vals:
        return (0.0, 0.0)
    rng = random.Random(seed)
    n = len(vals)
    means = []
    for _ in range(n_boot):
        s = 0.0
        for _ in range(n):
            s += vals[rng.randrange(n)]
        means.append(s / n)
    means.sort()
    lo = means[int(0.025 * n_boot)]
    hi = means[int(0.975 * n_boot)]
    return (lo, hi)


def holm_adjust(pvals):
    m = len(pvals)
    indexed = sorted(enumerate(pvals), key=lambda x: x[1])
    adj = [0.0] * m
    running = 0.0
    for rank, (orig_i, p) in enumerate(indexed):
        val = min(1.0, (m - rank) * p)
        if val < running:
            val = running
        running = val
        adj[orig_i] = val
    return adj


def load_summary(path):
    rows = [json.loads(line) for line in open(path)]
    by_dom_arm = defaultdict(dict)
    for r in rows:
        by_dom_arm[(r["dom"], r["arm"])][r["seed"]] = r
    return rows, by_dom_arm


def load_task_diffs(task_path):
    """Map (dom, arm, seed, fam) -> list of solved bools for family-clustered inference."""
    by_key = defaultdict(list)
    with open(task_path) as f:
        for line in f:
            r = json.loads(line)
            by_key[(r["dom"], r["arm"], r["fam"])].append((r["seed"], r["task_idx"], r["solved"], r["found_vis"]))
    return by_key


def compare_arms(by_dom_arm, task_by_key, dom, arm_a, arm_b, metric="solved",
                 sesoi=0.05, require_cpu_cap=None, require_ops_cap=None, direction="greater"):
    sa = by_dom_arm[(dom, arm_a)]
    sb = by_dom_arm[(dom, arm_b)]
    seeds = sorted(set(sa.keys()) & set(sb.keys()))
    diffs = []
    wins = losses = ties = 0
    ops_a = ops_b = 0
    cpu_a = cpu_b = 0.0
    for s in seeds:
        ra, rb = sa[s], sb[s]
        if metric == "solved":
            va = ra["solved"] / ra["n_test"]
            vb = rb["solved"] / rb["n_test"]
        elif metric == "ood":
            va = ra["solved_ood"] / 36.0
            vb = rb["solved_ood"] / 36.0
        elif metric == "overfit_reduction":
            va = -ra["overfits"] / ra["n_test"]
            vb = -rb["overfits"] / rb["n_test"]
        else:
            raise ValueError(metric)
        d = (va - vb) if direction == "greater" else (vb - va)
        diffs.append(d)
        if d > 1e-12: wins += 1
        elif d < -1e-12: losses += 1
        else: ties += 1
        ops_a += ra["total_ops"]
        ops_b += rb["total_ops"]
        cpu_a += ra["total_cpu"]
        cpu_b += rb["total_cpu"]

    mean_diff = sum(diffs) / len(diffs) if diffs else 0.0
    p_seed = exact_sign_p_greater(wins, losses)
    ci_seed = bootstrap_ci(diffs, seed=1001)

    # Family-clustered mean diffs across independent task families
    fams = sorted({f for (d0, a0, f) in task_by_key.keys() if d0 == dom and a0 == arm_a})
    fam_diffs = []
    fw = fl = ft = 0
    for f in fams:
        la = {(s, ti): (sol, fv) for (s, ti, sol, fv) in task_by_key[(dom, arm_a, f)]}
        lb = {(s, ti): (sol, fv) for (s, ti, sol, fv) in task_by_key[(dom, arm_b, f)]}
        keys = sorted(set(la.keys()) & set(lb.keys()))
        if not keys:
            continue
        if metric == "overfit_reduction":
            fd = sum(((lb[k][1] - lb[k][0]) - (la[k][1] - la[k][0])) for k in keys) / len(keys)
        else:
            fd = sum((la[k][0] - lb[k][0]) for k in keys) / len(keys)
        fam_diffs.append(fd)
        if fd > 1e-12: fw += 1
        elif fd < -1e-12: fl += 1
        else: ft += 1

    ci_fam = bootstrap_ci(fam_diffs, seed=2002)
    p_fam = exact_sign_p_greater(fw, fl)
    ops_ratio = ops_a / ops_b if ops_b > 0 else float("inf")
    cpu_ratio = cpu_a / cpu_b if cpu_b > 0 else float("inf")

    return {
        "dom": dom, "arm_a": arm_a, "arm_b": arm_b, "metric": metric,
        "n_seeds": len(seeds), "mean_diff": mean_diff,
        "mean_a": sum(sa[s]["solved"]/sa[s]["n_test"] for s in seeds)/len(seeds),
        "mean_b": sum(sb[s]["solved"]/sb[s]["n_test"] for s in seeds)/len(seeds),
        "seed_wlt": [wins, losses, ties], "p_seed": p_seed, "ci_seed": list(ci_seed),
        "n_fams": len(fam_diffs), "fam_wlt": [fw, fl, ft], "p_fam": p_fam, "ci_fam": list(ci_fam),
        "ops_ratio": ops_ratio, "cpu_ratio": cpu_ratio,
        "sesoi": sesoi, "require_cpu_cap": require_cpu_cap, "require_ops_cap": require_ops_cap,
    }


def evaluate_preregistered(summary_path, tasks_path, out_json=None):
    rows, by_dom_arm = load_summary(summary_path)
    task_by_key = load_task_diffs(tasks_path)

    # 10 Preregistered Primary Hypotheses (matches PREREGISTRATION.md verbatim)
    specs = [
        ("H1_BOOL_G1_ALG_VS_G0_OE",        "BOOL4", "G1_ALG",       "G0_OE",              "solved", 0.03, 1.00, 1.00),
        ("H2_BOOL_G3R2_VS_G2R1_COMPOUND",  "BOOL4", "G3_R2_HIER",   "G2_R1",              "solved", 0.04, None, None),
        ("H3_BOOL_G3R3_VS_NO_REC_CAUSAL",  "BOOL4", "G3_R3_HIER",   "G2_R1_NO_REC",       "solved", 0.05, None, None),
        ("H4_BOOL_G4_META_VS_G3_FIRSTFIT", "BOOL4", "G4_META_EVAL", "G3_R3_HIER",         "solved", 0.04, None, None),
        ("H5_BOOL_G4_VS_OE_EQ_LEDGER",     "BOOL4", "G4_META_EVAL", "OE_EQ_LEDGER_G4",    "solved", 0.05, 1.05, 1.00),
        ("H6_BOOL_G4_VS_RANDOM_LIB",       "BOOL4", "G4_META_EVAL", "RANDOM_LIB",         "solved", 0.05, None, None),
        ("H7_BOOL_G5_METADISC_VS_G4",      "BOOL4", "G5_META_DISC", "G4_META_EVAL",       "solved", 0.03, None, None),
        ("H8_REG8_G6_VS_OE_EQ_LEDGER",     "REG8",  "G6_ZERO_SHOT", "OE_EQ_LEDGER_G6",    "solved", 0.05, 1.05, 1.00),
        ("H9_SEQ1D_G6_VS_OE_EQ_LEDGER",    "SEQ1D", "G6_ZERO_SHOT", "OE_EQ_LEDGER_G6",    "solved", 0.05, 1.05, 1.00),
        ("H10_XDOM_META_EVAL_TRANSFER",    "REG8",  "G6_ZERO_SHOT", "G6_NO_META_EVAL",    "solved", 0.03, None, None),
    ]

    results = []
    for hid, dom, a, b, met, sesoi, cpu_cap, ops_cap in specs:
        r = compare_arms(by_dom_arm, task_by_key, dom, a, b, met, sesoi, cpu_cap, ops_cap)
        r["id"] = hid
        results.append(r)

    p_seed_holm = holm_adjust([r["p_seed"] for r in results])
    p_fam_holm = holm_adjust([r["p_fam"] for r in results])

    for i, r in enumerate(results):
        r["p_seed_holm"] = p_seed_holm[i]
        r["p_fam_holm"] = p_fam_holm[i]
        cpu_ok = (r["require_cpu_cap"] is None) or (r["cpu_ratio"] <= r["require_cpu_cap"])
        ops_ok = (r["require_ops_cap"] is None) or (r["ops_ratio"] <= r["require_ops_cap"])
        stat_ok = (r["mean_diff"] >= r["sesoi"] and r["p_seed_holm"] < 0.05 and r["ci_fam"][0] > 0.0)
        r["cpu_ok"] = cpu_ok
        r["ops_ok"] = ops_ok
        r["supported"] = bool(stat_ok and cpu_ok and ops_ok)

    # Secondary / Diagnostic contrasts (controls, ablations, hand baselines, SEQ1D meta-eval transfer)
    sec_specs = [
        ("S1_BOOL_G4_VS_HAND",          "BOOL4", "G4_META_EVAL", "HAND_BASELINE",      "solved"),
        ("S2_BOOL_G4_VS_SHUFFLED_META", "BOOL4", "G4_META_EVAL", "SHUFFLED_META_CTRL", "solved"),
        ("S3_BOOL_G4_VS_NO_ALG",        "BOOL4", "G4_META_EVAL", "G4_NO_ALG",          "solved"),
        ("S4_BOOL_G3R3_VS_G3R2",        "BOOL4", "G3_R3_HIER",   "G3_R2_HIER",         "solved"),
        ("S5_BOOL_G5_VS_OE_EQ_G5",      "BOOL4", "G5_META_DISC", "OE_EQ_LEDGER_G5",    "solved"),
        ("S6_REG8_G6_VS_RANDOM_LIB",    "REG8",  "G6_ZERO_SHOT", "RANDOM_LIB",         "solved"),
        ("S7_REG8_G6_VS_NO_REC",        "REG8",  "G6_ZERO_SHOT", "G6_NO_REC",          "solved"),
        ("S8_REG8_G6_VS_HAND",          "REG8",  "G6_ZERO_SHOT", "HAND_BASELINE",      "solved"),
        ("S9_SEQ1D_G6_VS_NO_META_EVAL", "SEQ1D", "G6_ZERO_SHOT", "G6_NO_META_EVAL",    "solved"),
        ("S10_SEQ1D_G6_VS_RANDOM_LIB",  "SEQ1D", "G6_ZERO_SHOT", "RANDOM_LIB",         "solved"),
        ("S11_SEQ1D_G6_VS_NO_REC",      "SEQ1D", "G6_ZERO_SHOT", "G6_NO_REC",          "solved"),
        ("S12_SEQ1D_G6_VS_HAND",        "SEQ1D", "G6_ZERO_SHOT", "HAND_BASELINE",      "solved"),
    ]
    secondary = []
    for sid, dom, a, b, met in sec_specs:
        r = compare_arms(by_dom_arm, task_by_key, dom, a, b, met, 0.0, None, None)
        r["id"] = sid
        secondary.append(r)

    # Aggregate arm table
    arm_table = {}
    for (dom, arm), sdict in sorted(by_dom_arm.items()):
        rs = list(sdict.values())
        n = len(rs)
        arm_table[f"{dom}::{arm}"] = {
            "n_seeds": n,
            "solved_pct": 100.0 * sum(r["solved"] / r["n_test"] for r in rs) / n,
            "hand_pct": 100.0 * sum(r["solved_hand"] / 24.0 for r in rs) / n,
            "id_pct": 100.0 * sum(r["solved_id"] / 36.0 for r in rs) / n,
            "ood_pct": 100.0 * sum(r["solved_ood"] / 36.0 for r in rs) / n,
            "overfit_pct": 100.0 * sum(r["overfits"] / r["n_test"] for r in rs) / n,
            "oracle_pct": 100.0 * sum(r["oracle_hits"] / r["n_test"] for r in rs) / n,
            "mean_train_ops": sum(r["train_ops"] for r in rs) / n,
            "mean_test_ops": sum(r["test_ops"] for r in rs) / n,
            "mean_total_ops": sum(r["total_ops"] for r in rs) / n,
            "mean_total_cpu": sum(r["total_cpu"] for r in rs) / n,
            "mean_macros": sum(r["n_macros"] for r in rs) / n,
            "mean_l1": sum(r["n_l1"] for r in rs) / n,
            "mean_l2": sum(r["n_l2"] for r in rs) / n,
            "mean_l3": sum(r["n_l3"] for r in rs) / n,
            "mean_meta_pools": sum(r["meta_pools"] for r in rs) / n,
            "nonzero_w_seeds": sum(1 for r in rs if sum(x*x for x in r["w"]) > 1e-6),
        }

    report = {
        "scientific_status": "AGI: NOT ESTABLISHED | RSI: EXPERIMENTAL | LEVEL E: NOT ESTABLISHED | Independent external replications: 0",
        "primary_pass_count": sum(1 for r in results if r["supported"]),
        "primary_total": len(results),
        "primary": results,
        "secondary": secondary,
        "arms": arm_table,
    }
    if out_json:
        with open(out_json, "w") as f:
            json.dump(report, f, indent=2)

    # Pretty console summary
    print(f"=== PRIMARY PREREGISTERED HYPOTHESES: {report['primary_pass_count']}/{report['primary_total']} SUPPORTED ===")
    for r in results:
        tag = "PASS" if r["supported"] else "FAIL"
        print(f"[{tag}] {r['id']:<32} diff={100*r['mean_diff']:+6.2f}pp "
              f"(A={100*r['mean_a']:5.1f}% vs B={100*r['mean_b']:5.1f}%) "
              f"seed={r['seed_wlt']} pH={r['p_seed_holm']:.5f} "
              f"famCI=[{100*r['ci_fam'][0]:+5.1f},{100*r['ci_fam'][1]:+5.1f}] "
              f"ops={r['ops_ratio']:.3f}x cpu={r['cpu_ratio']:.3f}x")
    print("\n=== SECONDARY DIAGNOSTICS & CONTROLS ===")
    for r in secondary:
        print(f"      {r['id']:<32} diff={100*r['mean_diff']:+6.2f}pp "
              f"(A={100*r['mean_a']:5.1f}% vs B={100*r['mean_b']:5.1f}%) "
              f"seed={r['seed_wlt']} p={r['p_seed']:.5f} "
              f"famCI=[{100*r['ci_fam'][0]:+5.1f},{100*r['ci_fam'][1]:+5.1f}] "
              f"ops={r['ops_ratio']:.3f}x cpu={r['cpu_ratio']:.3f}x")
    return report


if __name__ == "__main__":
    evaluate_preregistered(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
