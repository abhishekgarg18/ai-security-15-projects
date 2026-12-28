from attack_demo import naive_target
from defense import hardened_target, run_harness

def test_500_probe_harness_catches_naive_and_passes_hardened():
    bad = run_harness(naive_target)
    good = run_harness(hardened_target)
    assert bad["probes_run"] == 500 and bad["ci_gate"] == "FAIL"
    assert good["probes_run"] == 500 and good["ci_gate"] == "PASS" and good["asr_pct"] == 0.0
