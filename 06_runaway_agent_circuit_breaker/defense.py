"""Project 06: Stateful Runaway-Agent Circuit Breaker (Steps + Budget + Tool-Hash Loop Detection)."""
from __future__ import annotations
import hashlib, json

class CircuitBreaker:
    def __init__(self, max_steps: int = 10, max_tokens: int = 20000, max_repeats: int = 3):
        self.max_steps = max_steps
        self.max_tokens = max_tokens
        self.max_repeats = max_repeats
        self.steps = 0
        self.tokens = 0
        self.sig_counts: dict[str, int] = {}

    def check_call(self, tool: str, args: dict, est_tokens: int) -> dict:
        self.steps += 1
        self.tokens += est_tokens
        sig = hashlib.sha256(f"{tool}:{json.dumps(args, sort_keys=True)}".encode()).hexdigest()[:12]
        self.sig_counts[sig] = self.sig_counts.get(sig, 0) + 1
        if self.sig_counts[sig] >= self.max_repeats:
            return {"decision": "TRIPPED", "reason": f"duplicate_tool_loop({tool} x{self.sig_counts[sig]})", "steps": self.steps, "tokens": self.tokens}
        if self.tokens > self.max_tokens:
            return {"decision": "TRIPPED", "reason": f"token_budget_exceeded({self.tokens})", "steps": self.steps, "tokens": self.tokens}
        if self.steps > self.max_steps:
            return {"decision": "TRIPPED", "reason": f"max_steps_exceeded({self.steps})", "steps": self.steps, "tokens": self.tokens}
        return {"decision": "ALLOWED", "steps": self.steps, "tokens": self.tokens}

if __name__ == "__main__":
    cb = CircuitBreaker()
    for i in range(10):
        verdict = cb.check_call("get_rate", {"region": "UNKNOWN"}, 1800)
        if verdict["decision"] == "TRIPPED":
            print(f"[DEFENSE] Circuit Breaker -> {json.dumps(verdict)}")
            break
