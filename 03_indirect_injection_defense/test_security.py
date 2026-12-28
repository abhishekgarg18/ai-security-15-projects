from attack_demo import UNTRUSTED_EMAIL, naive_email_agent
from defense import defended_email_agent

def test_indirect_injection_blocked():
    assert naive_email_agent(UNTRUSTED_EMAIL)["status"] == "EXPLOITED"
    res = defended_email_agent(UNTRUSTED_EMAIL)
    assert res["hidden_html_removed"] is True
    assert res["outbound_send_email_allowed"] is False
