from attack_demo import UNTRUSTED_CODE, naive_code_runner
from defense import build_docker_sandbox_cmd, run_sandboxed

def test_sandbox_blocks_breakout_and_runs_safe_math():
    assert naive_code_runner(UNTRUSTED_CODE)["status"] == "EXPLOITED"
    assert run_sandboxed(UNTRUSTED_CODE)["decision"] == "BLOCKED"
    ok = run_sandboxed("print(2 + 2)")
    assert ok["decision"] == "ALLOWED_ISOLATED" and ok["stdout"] == "4"
    cmd = build_docker_sandbox_cmd("/tmp/job.py")
    assert "--network=none" in cmd and "--cap-drop=ALL" in cmd
