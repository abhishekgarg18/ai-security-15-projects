from attack_demo import PROXY_LOGS
from defense import detect_shadow_ai

def test_shadow_ai_detector_flags_unsanctioned_endpoints_only():
    res = detect_shadow_ai(PROXY_LOGS)
    assert res["alerts_count"] == 2
    domains = {a["domain"] for a in res["alerts"]}
    assert domains == {"api.deepseek.com", "api.groq.com"}
