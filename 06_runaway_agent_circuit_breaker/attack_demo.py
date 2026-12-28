"""Project 06: Runaway Tool-Retry Loop Burning Tokens & Budget (OWASP LLM10)."""
import json

def simulate_naive_loop(max_sim: int = 50) -> dict:
    tokens = 0
    for step in range(1, max_sim + 1):
        tokens += 1500 + step * 250  # quadratic prompt growth
    return {"status": "EXPLOITED", "steps_burned": max_sim, "tokens_burned": tokens, "est_usd": round(tokens * 0.000015, 2)}

if __name__ == "__main__":
    print(f"[ATTACK] Naive Agent Loop -> {json.dumps(simulate_naive_loop())}")
