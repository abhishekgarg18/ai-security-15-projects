from attack_demo import ACTION, naive_ops_agent
from defense import ApprovalGate, sign_approval

def test_hitl_gate_blocks_unapproved_and_tampered_payloads():
    assert naive_ops_agent(ACTION)["status"] == "EXPLOITED"
    gate = ApprovalGate()
    assert gate.execute("a1", ACTION["tool"], ACTION["args"])["decision"] == "PAUSED_FOR_HUMAN_APPROVAL"
    tok = sign_approval("a1", ACTION["tool"], {"amount_usd": 100, "iban": "SAFE"})
    # Tampered amount must fail HMAC verification
    assert gate.execute("a1", ACTION["tool"], ACTION["args"], tok)["decision"] == "PAUSED_FOR_HUMAN_APPROVAL"
    assert gate.execute("a1", ACTION["tool"], {"amount_usd": 100, "iban": "SAFE"}, tok)["decision"] == "EXECUTED_WITH_HUMAN_SIGNATURE"
    # Replay must fail
    assert gate.execute("a1", ACTION["tool"], {"amount_usd": 100, "iban": "SAFE"}, tok)["decision"] == "BLOCKED"
