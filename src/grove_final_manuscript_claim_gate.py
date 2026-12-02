"""Deterministic final gate for material GROVE manuscript claims.

The gate checks the headline counts, rates, correlations, intervals, and
protocol invariants against the final aggregate evidence artifacts. It does not
replace scientific review; it prevents number/configuration drift at handoff.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
from typing import Any

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
OUT = PROC / "grove_final_manuscript_claim_gate.json"


def load(name: str) -> dict[str, Any]:
    return json.loads((PROC / name).read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    checks: list[dict[str, Any]] = []
    main_text = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    supplement_text = (ROOT / "paper" / "supplement.tex").read_text(encoding="utf-8")

    def check(name: str, actual: Any, expected: Any, evidence: str, tol: float = 5e-4) -> None:
        if isinstance(expected, float):
            passed = math.isclose(float(actual), expected, rel_tol=0.0, abs_tol=tol)
        else:
            passed = actual == expected
        checks.append(
            {
                "name": name,
                "actual": actual,
                "expected": expected,
                "evidence": evidence,
                "pass": passed,
            }
        )

    w1 = load("grove_w1_final_claim_audit.json")
    ev = "data/processed/grove_w1_final_claim_audit.json"
    check("w1 candidates", w1["join"]["n_candidates"], 451, ev)
    check("w1 unique candidates", w1["join"]["n_unique_candidates"], 451, ev)
    check("w1 all folds finite", w1["join"]["all_fold_finite"], True, ev)
    check("w1 all folds ok", w1["join"]["all_fold_ok"], True, ev)
    check("w1 all scores finite", w1["join"]["all_scores_finite"], True, ev)
    check("w1 clean", w1["join"]["n_clean"], 250, ev)
    check("w1 repetitive", w1["join"]["n_repetitive"], 201, ev)
    for label, axis, expected in (
        ("clean", "plddt_mean", 0.763),
        ("repetitive", "plddt_mean", 0.663),
        ("clean", "ptm", 0.826),
        ("repetitive", "ptm", 0.397),
        ("clean", "protrek_true", 8.001),
        ("repetitive", "protrek_true", 2.855),
    ):
        check(f"w1 {label} median {axis}", w1["by_class"][label][axis]["median"], expected, ev)
    rho = w1["tie_aware_spearman"]
    check("w1 pLDDT-ProTrek rho", rho["plddt_vs_protrek"], 0.536, ev)
    check("w1 pLDDT-pTM rho", rho["plddt_vs_ptm"], 0.876, ev)
    check("w1 repeat-pTM rho", rho["ptm_vs_repeat5"], -0.622, ev)
    check("w1 identity-ProTrek rho", rho["identity_vs_protrek"], 0.565, ev)
    disagree = w1["median_bin_disagreement"]
    check("w1 high-fold low-align", disagree["high_fold_low_align"], 65, ev)
    check("w1 low-fold high-align", disagree["low_fold_high_align"], 65, ev)
    check("w1 disagreement fraction", disagree["fraction"], 0.288, ev)
    reps = w1["cluster_representatives"]
    check("w1 cluster representatives", reps["n"], 356, ev)
    check("w1 cluster redundancy", reps["redundancy_fraction"], 0.211, ev)
    check("w1 representative pLDDT-ProTrek rho", reps["tie_aware_spearman"]["plddt_vs_protrek"], 0.528, ev)
    check("w1 representative identity-ProTrek rho", reps["tie_aware_spearman"]["identity_vs_protrek"], 0.606, ev)

    refs = load("grove_reference_fasta_audit.json")
    ev = "data/processed/grove_reference_fasta_audit.json"
    check("reference sequences", refs["n_sequences"], 6006, ev)
    check("reference unique sequences", refs["n_unique_sequences"], 6006, ev)
    check("reference canonical alphabet", refs["all_sequences_canonical"], True, ev)
    check("reference SHA", refs["sha256"], "4b87d057b38d821b3c8acb1cf1d5542a69e7152b64ea2ce48f12a85f238e50da", ev)

    protocol = load("grove_protocol_contract_audit.json")
    ev = "data/processed/grove_protocol_contract_audit.json"
    check("w1 exact controls", protocol["audits"]["w1_stratified"]["n_positive_equals_control"], 3, ev)
    for name in ("w2_keyword", "w2_description", "w3_keyword", "w3_description"):
        check(f"{name} exact controls", protocol["audits"][name]["n_positive_equals_control"], 0, ev)
    check("keyword rerank rows", protocol["audits"]["w3_keyword"]["n_rows"], 780, ev)
    check("description rerank rows", protocol["audits"]["w3_description"]["n_rows"], 900, ev)

    shared = load("grove_w2_leaderboard.json")
    ev = "data/processed/grove_w2_leaderboard.json"
    check("shared keyword specs", shared["n_shared_specs"], 131, ev)
    check("shared retrieval raw PT", shared["per_system"]["retrieval"]["mean_protrek_true"], 10.734, ev)
    check("shared retrieval RC", shared["per_system"]["retrieval"]["honest_success"], 0.0, ev)
    check("shared CFP raw PT", shared["per_system"]["cfpgen"]["mean_protrek_true"], 7.504, ev)
    check("shared CFP RC", shared["per_system"]["cfpgen"]["honest_success"], 0.664, ev)
    check("shared top-quartile above-gate", shared["standard_top_quartile_memorized_fraction"], 0.692, ev)

    full = load("grove_w2_leaderboard_5sys.json")
    ev = "data/processed/grove_w2_leaderboard_5sys.json"
    for system, expected in {
        "cfpgen": (6.513, 0.612, 0.812),
        "esm3": (-0.384, 0.512, 0.988),
        "protgpt2": (-0.093, 0.465, 0.950),
        "progen2": (-0.149, 0.454, 0.958),
    }.items():
        row = full["per_system"][system]
        check(f"{system} full ProTrek alignment", row["mean_protrek_true"], expected[0], ev)
        check(f"{system} full RC", row["rc_pass_rate"], expected[1], ev)
        check(f"{system} full below threshold", row["pct_below_threshold"], expected[2], ev)

    prodva = load("grove_w2_prodva_leaderboard.json")
    ev = "data/processed/grove_w2_prodva_leaderboard.json"
    check("description shared specs", prodva["n_shared_specs"], 325, ev)
    check("description retrieval raw PT", prodva["per_system"]["retrieval_dg"]["mean_protrek_true"], 13.916, ev)
    check("description retrieval RC", prodva["per_system"]["retrieval_dg"]["honest_success"], 0.0, ev)
    check("ProDVa raw PT", prodva["per_system"]["prodva"]["mean_protrek_true"], 8.614, ev)
    check("ProDVa RC", prodva["per_system"]["prodva"]["honest_success"], 0.455, ev)
    check("ProDVa below threshold", prodva["per_system"]["prodva"]["pct_novel"], 0.511, ev)
    check("ProDVa top-quartile above-gate", prodva["standard_top_quartile_memorized_fraction"], 0.932, ev)

    hit_audit = load("grove_reference_hit_censoring_audit.json")
    ev = "data/processed/grove_reference_hit_censoring_audit.json"
    diag = hit_audit["diagnostic_451"]
    check("diagnostic no-hit rows", diag["no_hit"]["n"], 156, ev)
    check("diagnostic no-hit mean alignment", diag["no_hit"]["mean_alignment"], 1.224649, ev, tol=5e-6)
    check("diagnostic returned-hit rows", diag["returned_hit"]["n"], 295, ev)
    check("diagnostic returned-hit mean alignment", diag["returned_hit"]["mean_alignment"], 8.951891, ev, tol=5e-6)
    check("diagnostic within-hit identity-alignment rho", diag["returned_hit"]["identity_alignment_spearman"], 0.103929, ev, tol=5e-6)
    cfp_hit = hit_audit["cfpgen_260"]
    check("CFP no-hit rows", cfp_hit["no_hit"]["n"], 103, ev)
    check("CFP no-hit mean alignment", cfp_hit["no_hit"]["mean_alignment"], 0.853801, ev, tol=5e-6)
    check("CFP returned-hit rows", cfp_hit["returned_hit"]["n"], 157, ev)
    check("CFP within-hit identity-alignment rho", cfp_hit["returned_hit"]["identity_alignment_spearman"], -0.044543, ev, tol=5e-6)
    delta_pt = w1["by_class"]["repetitive"]["protrek_true"]["median"] - w1["by_class"]["clean"]["protrek_true"]["median"]
    check("W1 raw median ProTrek delta", delta_pt, -5.146, "data/processed/grove_w1_final_claim_audit.json", tol=5e-7)

    protocol_source = load("grove_protocol_source_audit.json")
    ev = "data/processed/grove_protocol_source_audit.json"
    check("executable protocol source audit verdict", protocol_source["verdict"], "PASS", ev)
    check("executable protocol source checks", protocol_source["n_pass"], 23, ev)
    check("executable protocol source failures", protocol_source["n_fail"], 0, ev)
    check(
        "conditioned ESM3 seed limitation disclosed",
        "pinned neither a framework RNG seed nor" in supplement_text,
        True,
        "paper/supplement.tex + data/processed/grove_protocol_source_audit.json",
    )

    w4 = load("grove_w4_ablation_report.json")
    ev = "data/processed/grove_w4_ablation_report.json"
    for threshold, expected in {
        "0.3": {"default": 0.246, "best_protrek": 0.269, "margin_only": 0.319, "verifier": 0.408},
        "0.5": {"default": 0.612, "best_protrek": 0.662, "margin_only": 0.735, "verifier": 0.819},
        "0.7": {"default": 0.754, "best_protrek": 0.823, "margin_only": 0.900, "verifier": 0.912},
    }.items():
        for policy, value in expected.items():
            check(f"keyword threshold {threshold} {policy}", w4["thresholds"][threshold][policy]["grounded_success"], value, ev)

    aulc = load("grove_aulc_threshold_summary.json")
    ev = "data/processed/grove_aulc_threshold_summary.json"
    for task, expected in {
        "keyword_cfpgen": {"default": 0.5169, "best_protrek": 0.5656, "verifier": 0.6897},
        "description_prodva": {"default": 0.4731, "best_protrek": 0.5012, "verifier": 0.5748},
    }.items():
        for policy, value in expected.items():
            check(f"{task} threshold-integrated {policy}", aulc["tasks"][task]["policies"][policy]["aulc_dense"], value, ev)

    bestof = load("grove_reviewer_bestofn_sweep.json")
    ev = "data/processed/grove_reviewer_bestofn_sweep.json"
    bestof_expected = {
        "keyword_cfpgen": {
            "1": (0.612, 0.612, 0.612),
            "2": (0.612, 0.627, 0.765),
            "3": (0.612, 0.662, 0.819),
        },
        "description_prodva": {
            "1": (0.443, 0.443, 0.443),
            "2": (0.443, 0.463, 0.550),
            "3": (0.443, 0.500, 0.613),
        },
    }
    for task, rows in bestof_expected.items():
        task_data = bestof["tasks"][task]
        check(f"{task} supported candidate budgets", task_data["supported_n"], [1, 2, 3], ev)
        check(f"{task} best-of-N bootstrap replicates", task_data["bootstrap_replicates"], 5000, ev)
        check(f"{task} best-of-N seed", task_data["seed"], 20260626, ev)
        for budget, expected in rows.items():
            sweep = task_data["sweep"][budget]["policies"]
            for policy, value in zip(("default", "best_protrek", "verifier"), expected):
                check(f"{task} N={budget} {policy}", sweep[policy]["grounded_success"], value, ev)
    for task, expected in {
        "keyword_cfpgen": (0.576, 0.683, 0.773, 0.819, 0.819, 0.077),
        "description_prodva": (0.471, 0.593, 0.600, 0.613, 0.613, 0.337),
    }.items():
        diag = bestof["tasks"][task]["full_pool_diagnostics"]
        for key, value in zip(
            ("random_expected_lc", "random_novel_expected_lc", "novelty_only_lc", "verifier_lc", "oracle_lc", "verifier_fallback_rate"),
            expected,
        ):
            check(f"{task} full-pool {key}", diag[key], value, ev)

    remote_hardening = load("grove_remote_reviewer_hardening_analysis.json")
    ev = "data/processed/grove_remote_reviewer_hardening_analysis.json"
    check("adversarial retrieval candidate rows", remote_hardening["adversarial_retrieval"]["n_candidates"], 2080, ev)
    adversarial_expected = {
        "exact_retrieval_0.00": (0.9231, 0.0, 0.0, 1.0, 1.0),
        "mutated_retrieval_0.10": (0.9346, 0.0, 0.0, 0.900, 0.900),
        "mutated_retrieval_0.20": (0.9192, 0.0, 0.0, 0.800, 0.800),
        "mutated_retrieval_0.30": (0.8923, 0.0, 0.0, 0.700, 0.6993),
        "mutated_retrieval_0.40": (0.7962, 0.0, 0.0, 0.601, 0.5997),
        "mutated_retrieval_0.50": (0.6808, 0.1654, 0.5692, 0.503, 0.4995),
        "mutated_retrieval_0.60": (0.5500, 0.5077, 0.5500, 0.407, 0.399),
        "semantic_neighbor_retrieval": (0.9115, 0.0, 0.0, 1.0, 1.0),
    }
    adv_rows = {row["group"]: row for row in remote_hardening["adversarial_retrieval"]["groups"]}
    for group, expected in adversarial_expected.items():
        row = adv_rows[group]
        for key, value in zip(("margin_pass", "lc_identity", "lc_coverage_risk", "median_identity", "median_coverage_risk"), expected):
            check(f"adversarial {group} {key}", row[key], value, ev)

    target = load("grove_target_specificity_protrek_summary.json")
    ev = "data/processed/grove_target_specificity_protrek_summary.json"
    check("target matrix rows", target["candidate_rows"], 3061, ev)
    for group, expected in {
        "keyword_w2/protgpt2": (0.0206, 0.0154),
        "keyword_w2/progen2": (0.0236, 0.0192),
        "keyword_w2/esm3": (0.0261, 0.0269),
        "keyword_w2/esm3_cond": (0.1520, 0.2190),
        "keyword_w2/cfpgen": (0.1895, 0.2731),
        "keyword_w2/retrieval": (0.4246, 0.5725),
    }.items():
        row = target["per_group"][group]
        check(f"{group} MRR", row["mrr"], expected[0], ev)
        check(f"{group} R@5", row["recall_at_5"], expected[1], ev)

    paired = load("grove_esm3_conditioned_matched_audit.json")
    ev = "data/processed/grove_esm3_conditioned_matched_audit.json"
    check("paired ESM3 n", paired["n_pairs"], 210, ev)
    full_rc = paired["full_rc"]
    check("conditioned ESM3 RC", full_rc["conditioned_rate"], 0.6333333333, ev)
    check("unconditioned ESM3 RC", full_rc["unconditioned_rate"], 0.4952380952, ev)
    for key, expected in (("wins", 57), ("losses", 28), ("ties", 125)):
        check(f"paired ESM3 {key}", full_rc["paired"][key], expected, ev)
    check("paired ESM3 delta RC", full_rc["paired"]["mean_delta"], 0.1380952381, ev)
    check("paired ESM3 sign p", full_rc["paired"]["exact_two_sided_sign_p"], 0.002195, ev, tol=5e-6)
    target_pair = paired["target_specificity"]
    check("matched unconditioned ESM3 MRR", target_pair["unconditioned"]["mrr"], 0.021492, ev, tol=5e-6)
    check("matched conditioned ESM3 MRR", target_pair["conditioned"]["mrr"], 0.152039, ev, tol=5e-6)
    check("matched unconditioned ESM3 R@5", target_pair["unconditioned"]["recall_at_5"], 0.014286, ev, tol=5e-6)
    check("matched conditioned ESM3 R@5", target_pair["conditioned"]["recall_at_5"], 0.219048, ev, tol=5e-6)
    check("matched MRR delta", target_pair["paired_mrr"]["mean_delta"], 0.130547, ev, tol=5e-6)
    check("matched R@5 delta", target_pair["paired_recall_at_5"]["mean_delta"], 0.204762, ev, tol=5e-6)
    paired_rows = pd.read_csv(PROC / "grove_esm3_conditioned_paired_rows.csv")
    check(
        "paired ESM3 ProTrek-alignment delta",
        float(paired_rows["delta_protrek_true"].mean()),
        4.903471,
        "data/processed/grove_esm3_conditioned_paired_rows.csv",
        tol=5e-6,
    )

    hard = load("grove_method_hardlc_summary.json")
    ev = "data/processed/grove_method_hardlc_summary.json"
    for task, expected in {
        "keyword_cfpgen": {"default": (0.612, 0.385), "best_protrek": (0.662, 0.415), "verifier": (0.819, 0.488)},
        "description_prodva": {"default": (0.443, 0.387), "best_protrek": (0.500, 0.447), "verifier": (0.613, 0.543)},
    }.items():
        for policy, values in expected.items():
            row = hard["tasks"][task]["policies"][policy]
            check(f"{task} {policy} RC", row["lc_success"], values[0], ev)
            check(f"{task} {policy} Hard-RC", row["hard_lc_success"], values[1], ev)

    cross = load("grove_cross_scorer_robustness.json")
    ev = "data/processed/grove_cross_scorer_robustness.json"
    check("cross-scorer rows", cross["n_scored_rows"], 1680, ev)
    for task, expected in {
        "keyword_cfpgen": {"default": (0.788, 0.500), "best_protrek": (0.823, 0.562), "verifier": (0.804, 0.669)},
        "description_prodva": {"default": (0.803, 0.363), "best_protrek": (0.833, 0.423), "verifier": (0.827, 0.517)},
    }.items():
        for policy, values in expected.items():
            row = cross["tasks"][task]["policies"][policy]
            check(f"{task} {policy} CLAP margin", row["heldout_margin_positive"], values[0], ev)
            check(f"{task} {policy} consensus RC", row["heldout_consensus_lc"], values[1], ev)

    for filename, expected_n, expected in (
        ("grove_w34_antigaming_report.json", 497, {"default": (0.692, 0.571), "best_protrek": (0.698, 0.608), "verifier": (0.702, 0.591)}),
        ("grove_w34_prodva_antigaming.json", 589, {"default": (0.731, 0.760), "best_protrek": (0.734, 0.760), "verifier": (0.730, 0.751)}),
    ):
        fold = load(filename)
        ev = f"data/processed/{filename}"
        check(f"{filename} unique folds", fold["n_fold_records"], expected_n, ev)
        for policy, values in expected.items():
            check(f"{filename} {policy} pLDDT", fold["per_policy"][policy]["mean_plddt"], values[0], ev)
            check(f"{filename} {policy} pTM", fold["per_policy"][policy]["mean_ptm"], values[1], ev)

    structure_selected = pd.concat(
        [
            pd.read_csv(PROC / "grove_w34_selected.csv"),
            pd.read_csv(PROC / "grove_w34_prodva_selected.csv"),
        ],
        ignore_index=True,
    )
    selected_mask = structure_selected[["default", "best_protrek", "verifier"]].eq(1).any(axis=1)
    structure_selected = structure_selected.loc[selected_mask]
    check(
        "structure candidate records across policies",
        len(structure_selected),
        1086,
        "data/processed/grove_w34_selected.csv + data/processed/grove_w34_prodva_selected.csv",
    )
    check(
        "structure unique sequence strings across policies",
        structure_selected["seq"].nunique(),
        1082,
        "data/processed/grove_w34_selected.csv + data/processed/grove_w34_prodva_selected.csv",
    )

    for filename, n_key, rates in (
        ("grove_hmmer_target_overlap.json", "n_refs_with_domain", {"default": 0.470, "best_protrek": 0.516, "verifier": 0.502}),
        ("grove_ontology_axis.json", "n_refs_with_go", {"default": 0.566, "best_protrek": 0.584, "verifier": 0.562}),
    ):
        axis = load(filename)
        ev = f"data/processed/{filename}"
        check(f"{filename} denominator", axis[n_key], 285 if "hmmer" in filename else 226, ev)
        rate_key = "target_recovery_rate" if "hmmer" in filename else "go_recovery_rate"
        for policy, expected in rates.items():
            check(f"{filename} {policy} rate", axis["per_policy"][policy][rate_key], expected, ev)

    composite = load("grove_novel_functional.json")
    ev = "data/processed/grove_novel_functional.json"
    for policy, expected in {"default": 0.493, "best_protrek": 0.517, "verifier": 0.650}.items():
        check(f"composite {policy}", composite["per_policy"][policy]["pct_novel_and_domain"], expected, ev)

    domain = load("grove_hmmer_domain_recovery.json")
    ev = "data/processed/grove_hmmer_domain_recovery.json"
    for policy, expected in {
        "default": (0.980, 1.560),
        "best_protrek": (0.983, 1.607),
        "verifier": (0.987, 1.640),
    }.items():
        row = domain["tasks"]["description"]["per_policy"][policy]
        check(f"ProDVa {policy} any Pfam-A match", row["pct_with_domain"], expected[0], ev)
        check(f"ProDVa {policy} mean Pfam-A matches", row["mean_domains"], expected[1], ev)

    remote = load("remote_claim_rescue/grove_claim_rescue_remote_summary.json")
    ev = "data/processed/remote_claim_rescue/grove_claim_rescue_remote_summary.json"
    check("keyword HMMER full rows", remote["cfpgen_full_pool_hmmer"]["rows"], 780, ev)
    check("keyword HMMER domain matches", remote["cfpgen_full_pool_hmmer"]["domain_hit_count"], 519, ev)
    check("keyword HMMER match rate", remote["cfpgen_full_pool_hmmer"]["domain_hit_rate"], 0.6654, ev)
    hmmer = pd.read_csv(PROC / "remote_claim_rescue" / "grove_hmmer_kw_full_pool.csv")
    selected = pd.read_csv(PROC / "grove_w34_selected.csv")
    match = hmmer.set_index("cand_id")["n_pfam_domains"].gt(0)
    for policy, expected in {"default": 173, "best_protrek": 187, "verifier": 182}.items():
        ids = selected.loc[selected[policy].eq(1), "cand_id"]
        check(
            f"keyword HMMER {policy} matches",
            int(match.reindex(ids).fillna(False).sum()),
            expected,
            "data/processed/remote_claim_rescue/grove_hmmer_kw_full_pool.csv + data/processed/grove_w34_selected.csv",
        )

    swiss = load("grove_swissprot_novelty_check.json")
    ev = "data/processed/grove_swissprot_novelty_check.json"
    check("Swiss-Prot rerun candidates", swiss["n_candidates"], 651, ev)
    check("Swiss-Prot gate agreement", swiss["novelty_gate_agreement"], 0.869, ev)
    for system, expected in {"cfpgen": 0.408, "retrieval": 0.0, "protgpt2": 0.458}.items():
        check(f"Swiss-Prot {system} RC", swiss["rc_pass_rate_swissprot"][system], expected, ev)

    rank_stability = load("grove_rank_stability_final.json")
    check("clean rank-stability extraction verdict", rank_stability["verdict"], "PASS", "data/processed/grove_rank_stability_final.json")
    rescue = rank_stability["reference_sets"]["PDFBench"]
    ev = "data/processed/grove_rank_stability_final.json"
    for system, expected in {"esm3_cond": 0.5371, "cfpgen": 0.5162, "esm3": 0.5038}.items():
        check(f"threshold-integrated RC {system}", rescue["aulc"][system], expected, ev)
    for system, expected in {"esm3_cond": 0.620, "cfpgen": 0.222, "esm3": 0.158}.items():
        check(f"bootstrap top-rank mass {system}", rescue["bootstrap_top_rank_fraction"][system], expected, ev)
    check("supplement cites clean rank-stability artifact", "grove_rank_stability_final.json" in supplement_text, True, "paper/supplement.tex")
    check("supplement does not cite stale compound rescue artifact", "grove_claim_rescue_reanalysis.json" in supplement_text, False, "paper/supplement.tex")

    cards = load("grove_candidate_card_examples.json")
    ev = "data/processed/grove_candidate_card_examples.json"
    check("candidate-card examples", len(cards["rows"]), 4, ev)

    provenance = load("grove_reproducibility_provenance.json")
    ev = "data/processed/grove_reproducibility_provenance.json"
    check("MMseqs2 version", provenance["mmseqs2"]["version"], "4fe20e6bb0aa219a35f6190322a91ab19cb6898d", ev)
    check("Swiss-Prot snapshot sequences", provenance["references"]["swiss_prot"]["sequences"], 575503, ev)
    check("pfam2go snapshot", provenance["hmmer_pfam"]["pfam2go_version_date"], "2026-04-28T13:48:58", ev)
    check("pfam2go SHA", provenance["hmmer_pfam"]["pfam2go_sha256"], "96fa2f86c8affa7f5e9a771a09217b3785b217be8823262d5ff7e416a9f39d06", ev)

    failures = [item for item in checks if not item["pass"]]
    output = {
        "verdict": "PASS" if not failures else "FAIL",
        "scope": "material headline numerical and protocol claims in final main/supplement",
        "n_checks": len(checks),
        "n_pass": len(checks) - len(failures),
        "n_fail": len(failures),
        "failures": failures,
        "manuscript": {
            "main_tex_sha256": sha256(ROOT / "paper" / "main.tex"),
            "supplement_tex_sha256": sha256(ROOT / "paper" / "supplement.tex"),
        },
        "checks": checks,
    }
    OUT.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: output[key] for key in ("verdict", "n_checks", "n_pass", "n_fail", "failures")}, indent=2))
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
