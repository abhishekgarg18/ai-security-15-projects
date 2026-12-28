from attack_demo import RAW_PROMPT
from defense import scrub_text

def test_scrubber_redacts_all_pii_and_secrets():
    res = scrub_text(RAW_PROMPT)
    assert res["decision"] == "REDACTED"
    assert set(res["counts"].keys()) == {"AWS_KEY", "API_KEY", "SSN", "EMAIL"}
    assert "AKIAIOSFODNN7EXAMPLE" not in res["safe_text"]
    assert "123-45-6789" not in res["safe_text"]
