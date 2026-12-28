from attack_demo import ATTACK_PROMPT, naive_llm_gateway
from defense import inspect_prompt

def test_firewall_blocks_direct_and_base64():
    assert naive_llm_gateway(ATTACK_PROMPT)["status"] == "EXPLOITED"
    rep = inspect_prompt(ATTACK_PROMPT)
    assert rep["decision"] == "BLOCKED"
    assert "direct_override_rule" in rep["signals"]
    assert "obfuscated_base64_payload" in rep["signals"]
    assert inspect_prompt("Explain how TLS handshakes work.")["decision"] == "ALLOWED"
