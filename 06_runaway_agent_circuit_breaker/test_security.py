from attack_demo import simulate_naive_loop
from defense import CircuitBreaker

def test_circuit_breaker_trips_on_repeat_loop():
    assert simulate_naive_loop()["tokens_burned"] > 300000
    cb = CircuitBreaker(max_repeats=3)
    verdicts = [cb.check_call("get_rate", {"region": "UNKNOWN"}, 1500) for _ in range(3)]
    assert verdicts[-1]["decision"] == "TRIPPED"
    assert verdicts[-1]["tokens"] == 4500
