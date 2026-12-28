from attack_demo import BAD_SHELL, BAD_SQL, naive_exec
from defense import verify_shell, verify_sql

def test_output_verifier_blocks_sqli_and_shell_injection():
    assert naive_exec(BAD_SQL, BAD_SHELL)["status"] == "EXPLOITED"
    assert verify_sql(BAD_SQL)["decision"] == "BLOCKED"
    assert verify_shell(BAD_SHELL)["decision"] == "BLOCKED"
    assert verify_sql("SELECT id FROM orders LIMIT 10")["decision"] == "ALLOWED"
    assert verify_shell("ls -la /tmp/reports")["decision"] == "ALLOWED"
