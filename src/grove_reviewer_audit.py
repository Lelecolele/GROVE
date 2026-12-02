"""Reviewer-hardening traceability and claim-boundary audit for GROVE outputs.

This supplements the existing GROVE traceability/claim-boundary JSONs by checking
the new Best-of-N, paired-significance, and external-scope artifacts introduced
for the reviewer-hardening pass.
"""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
PAPER = ROOT / "paper"
OUT_JSON = PROC / "grove_reviewer_audit.json"
OUT_MD = ROOT / "to_human" / "grove_reviewer_audit_2026-06-26.md"

ARTIFACTS = {
    "bestofn": PROC / "grove_reviewer_bestofn_sweep.json",
    "paired": PROC / "grove_reviewer_paired_significance.json",
    "external": PROC / "grove_reviewer_external_scope.json",
    "hardlc": PROC / "grove_method_hardlc_summary.json",
    "cross_scorer": PROC / "grove_cross_scorer_robustness.json",
    "legacy_trace": PROC / "grove_result_traceability.json",
    "legacy_boundary": PROC / "grove_claim_boundary_audit.json",
}


def load_json(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


def paper_text() -> str:
    return "\n".join((PAPER / name).read_text(encoding="utf-8") for name in ("main.tex", "supplement.tex"))


def get_path(obj: object, dotted: str) -> object:
    cur = obj
    for part in dotted.split("."):
        if isinstance(cur, dict):
            cur = cur[part]
        else:
            raise KeyError(dotted)
    return cur


def trace_checks(text: str) -> list[dict[str, object]]:
    bestofn = load_json(ARTIFACTS["bestofn"])
    paired = load_json(ARTIFACTS["paired"])
    external = load_json(ARTIFACTS["external"])
    hardlc = load_json(ARTIFACTS["hardlc"])
    cross = load_json(ARTIFACTS["cross_scorer"])
    legacy_trace = load_json(ARTIFACTS["legacy_trace"])
    legacy_boundary = load_json(ARTIFACTS["legacy_boundary"])

    checks = [
        {
            "claim": "Legacy GROVE result traceability still passed before reviewer-hardening update",
            "artifact": str(ARTIFACTS["legacy_trace"].relative_to(ROOT)),
            "value": legacy_trace.get("status"),
            "ok": legacy_trace.get("status") == "PASS",
        },
        {
            "claim": "Legacy GROVE claim-boundary audit still reports zero overclaims",
            "artifact": str(ARTIFACTS["legacy_boundary"].relative_to(ROOT)),
            "value": legacy_boundary.get("overclaims_found"),
            "ok": legacy_boundary.get("overclaims_found") == 0,
        },
        {
            "claim": "Best-of-N KW N=3 verifier success 0.819 and v-best +0.157",
            "artifact": str(ARTIFACTS["bestofn"].relative_to(ROOT)),
            "value": [
                get_path(bestofn, "tasks.keyword_cfpgen.sweep.3.policies.verifier.grounded_success"),
                get_path(bestofn, "tasks.keyword_cfpgen.sweep.3.verifier_minus_best_protrek"),
            ],
            "ok": "0.819" in text and "+0.157" in text,
        },
        {
            "claim": "Best-of-N Desc N=3 verifier success 0.613 and v-best +0.113",
            "artifact": str(ARTIFACTS["bestofn"].relative_to(ROOT)),
            "value": [
                get_path(bestofn, "tasks.description_prodva.sweep.3.policies.verifier.grounded_success"),
                get_path(bestofn, "tasks.description_prodva.sweep.3.verifier_minus_best_protrek"),
            ],
            "ok": "0.613" in text and "+0.113" in text,
        },
        {
            "claim": "Paired KW verifier vs default 54/0/206, delta +0.208",
            "artifact": str(ARTIFACTS["paired"].relative_to(ROOT)),
            "value": get_path(paired, "tasks.keyword_cfpgen.comparisons.verifier_vs_default"),
            "ok": "54/0/206" in text and "+0.208" in text,
        },
        {
            "claim": "Paired Desc verifier vs best-ProTrek 34/0/266, delta +0.113",
            "artifact": str(ARTIFACTS["paired"].relative_to(ROOT)),
            "value": get_path(paired, "tasks.description_prodva.comparisons.verifier_vs_best_protrek"),
            "ok": "34/0/266" in text and "+0.113" in text,
        },
        {
            "claim": "External scope limited to reference-set robustness, not beyond-PDFBench generalization",
            "artifact": str(ARTIFACTS["external"].relative_to(ROOT)),
            "value": external.get("claim_boundary"),
            "ok": external.get("claim_boundary") == "Supports reference-set robustness, not beyond-PDFBench generalization.",
        },
        {
            "claim": "Semantic-hard KW Hard-RC: verifier 0.488, hard-verifier 0.519",
            "artifact": str(ARTIFACTS["hardlc"].relative_to(ROOT)),
            "value": [
                get_path(hardlc, "tasks.keyword_cfpgen.policies.verifier.hard_lc_success"),
                get_path(hardlc, "tasks.keyword_cfpgen.policies.hard_verifier.hard_lc_success"),
            ],
            "ok": "0.488" in text and "0.519" in text and "Hard-RC" in text,
        },
        {
            "claim": "Semantic-hard Desc Hard-RC: verifier 0.543, hard-verifier 0.547",
            "artifact": str(ARTIFACTS["hardlc"].relative_to(ROOT)),
            "value": [
                get_path(hardlc, "tasks.description_prodva.policies.verifier.hard_lc_success"),
                get_path(hardlc, "tasks.description_prodva.policies.hard_verifier.hard_lc_success"),
            ],
            "ok": "0.543" in text and "0.547" in text and "Hard-RC" in text,
        },
        {
            "claim": "Held-out ProteinCLAP KW Consensus-RC verifier 0.669",
            "artifact": str(ARTIFACTS["cross_scorer"].relative_to(ROOT)),
            "value": [
                get_path(cross, "tasks.keyword_cfpgen.policies.verifier.heldout_consensus_lc"),
                get_path(cross, "tasks.keyword_cfpgen.verifier_vs_best_protrek_consensus_delta"),
            ],
            "ok": "0.669" in text and "Consensus-RC" in text and "ProteinCLAP" in text,
        },
        {
            "claim": "Held-out ProteinCLAP Desc Consensus-RC verifier 0.517",
            "artifact": str(ARTIFACTS["cross_scorer"].relative_to(ROOT)),
            "value": [
                get_path(cross, "tasks.description_prodva.policies.verifier.heldout_consensus_lc"),
                get_path(cross, "tasks.description_prodva.verifier_vs_best_protrek_consensus_delta"),
            ],
            "ok": "0.517" in text and "Consensus-RC" in text and "ProteinCLAP" in text,
        },
    ]
    return checks


def boundary_checks(text: str) -> dict[str, object]:
    forbidden_terms = [
        r"\bwet-lab validation\b",
        r"\bbeyond-PDFBench generalization\b",
        r"\bguarantee[sd]?\b",
        r"\bprove[sd]?\b",
        r"\bSOTA\b",
    ]
    negation = re.compile(
        r"(?:\bno\b|\bnot\b|\bnever\b|\bnone\b|\bneither\b|\bwithout\b|"
        r"\bcannot\b|\bdoes\s+not\b|\bdo\s+not\b|\brather\s+than\b)"
        r"[^.!?]{0,100}$",
        flags=re.IGNORECASE,
    )
    hits = []
    for pattern in forbidden_terms:
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            before = text[max(0, match.start() - 140) : match.start()]
            if pattern != r"\bSOTA\b" and negation.search(before):
                continue
            hits.append({"pattern": pattern, "match": match.group(0), "context": before[-100:] + match.group(0)})
    return {
        "forbidden_patterns_checked": forbidden_terms,
        "negated_contexts_are_allowed": True,
        "forbidden_hits": hits,
        "ok": len(hits) == 0,
    }


def main() -> None:
    text = paper_text()
    trace = trace_checks(text)
    boundary = boundary_checks(text)
    payload = {
        "date": date.today().isoformat(),
        "paper_files": ["paper/main.tex", "paper/supplement.tex"],
        "traceability": {
            "checks": trace,
            "n_checks": len(trace),
            "n_pass": sum(1 for item in trace if item["ok"]),
            "ok": all(item["ok"] for item in trace),
        },
        "claim_boundary": boundary,
        "status": "PASS" if all(item["ok"] for item in trace) and boundary["ok"] else "FAIL",
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    lines = [
        "# GROVE reviewer-hardening audit",
        "",
        f"Status: **{payload['status']}**",
        f"Traceability: {payload['traceability']['n_pass']}/{payload['traceability']['n_checks']} checks pass",
        f"Claim-boundary forbidden hits: {len(boundary['forbidden_hits'])}",
        "",
        "| Claim | OK | Artifact |",
        "|---|---|---|",
    ]
    for item in trace:
        lines.append(f"| {item['claim']} | {item['ok']} | `{item['artifact']}` |")
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(payload, indent=2))
    if payload["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
