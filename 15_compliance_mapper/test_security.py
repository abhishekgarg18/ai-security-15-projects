from attack_demo import UNSAFE_MANIFEST
from defense import evaluate_compliance

def test_compliance_mapper_blocks_non_compliant_high_risk_agent():
    bad = evaluate_compliance(UNSAFE_MANIFEST)
    assert bad["decision"] == "NON_COMPLIANT_BLOCK_DEPLOY" and bad["coverage_pct"] == 0.0
    safe = {**UNSAFE_MANIFEST, "human_in_the_loop": True, "tamper_evident_logging": True, "pii_redaction": True, "wildcard_tools": False}
    good = evaluate_compliance(safe)
    assert good["decision"] == "COMPLIANT" and good["coverage_pct"] == 100.0
