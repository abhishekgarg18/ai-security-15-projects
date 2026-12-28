"""Project 15: Policy-as-Code Compliance Mapper (NIST AI RMF 1.0, AI 600-1 & EU AI Act)."""
from __future__ import annotations
import json

OBLIGATIONS = [
    ("EU_AI_ACT_ART14_HITL", "human_in_the_loop", True, "NIST_GOVERN_1.2 / EU AI Act Art. 14"),
    ("EU_AI_ACT_ART12_LOGGING", "tamper_evident_logging", True, "NIST_MEASURE_2.6 / EU AI Act Art. 12"),
    ("NIST_AI_600_1_PRIVACY", "pii_redaction", True, "NIST AI 600-1 / EU AI Act Art. 10"),
    ("OWASP_LLM06_LEAST_PRIV", "wildcard_tools", False, "NIST_MANAGE_2.4 / Least Privilege"),
]

def evaluate_compliance(manifest: dict) -> dict:
    passed, failed = [], []
    for code, field, expected, ref in OBLIGATIONS:
        if manifest.get(field) is expected:
            passed.append(code)
        else:
            failed.append({"control": code, "framework": ref, "got": manifest.get(field), "expected": expected})
    return {
        "decision": "COMPLIANT" if not failed else "NON_COMPLIANT_BLOCK_DEPLOY",
        "coverage_pct": round(100.0 * len(passed) / len(OBLIGATIONS), 1),
        "failed_controls": failed,
    }

if __name__ == "__main__":
    from attack_demo import UNSAFE_MANIFEST
    print(f"[DEFENSE] Unsafe manifest -> {json.dumps(evaluate_compliance(UNSAFE_MANIFEST))}")
    safe = {**UNSAFE_MANIFEST, "human_in_the_loop": True, "tamper_evident_logging": True, "pii_redaction": True, "wildcard_tools": False}
    print(f"[DEFENSE] Safe manifest   -> {json.dumps(evaluate_compliance(safe))}")
