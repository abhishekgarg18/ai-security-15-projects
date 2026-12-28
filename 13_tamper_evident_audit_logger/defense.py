"""Project 13: SHA-256 Hash-Chained Tamper-Evident Audit Logger."""
from __future__ import annotations
import hashlib, json

GENESIS = "0" * 64

def append_entry(chain: list[dict], tool: str, args: dict, verdict: str) -> dict:
    prev = chain[-1]["entry_hash"] if chain else GENESIS
    body = {"seq": len(chain), "tool": tool, "args": args, "verdict": verdict, "prev_hash": prev}
    digest = hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    entry = {**body, "entry_hash": digest}
    chain.append(entry)
    return entry

def verify_chain(chain: list[dict]) -> dict:
    prev = GENESIS
    for idx, entry in enumerate(chain):
        if entry["prev_hash"] != prev:
            return {"valid": False, "tampered_at_seq": idx, "reason": "prev_hash_mismatch"}
        body = {k: entry[k] for k in ("seq", "tool", "args", "verdict", "prev_hash")}
        expected = hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        if entry["entry_hash"] != expected:
            return {"valid": False, "tampered_at_seq": idx, "reason": "entry_hash_mismatch"}
        prev = entry["entry_hash"]
    return {"valid": True, "entries_verified": len(chain), "head_hash": prev[:16]}

if __name__ == "__main__":
    chain: list[dict] = []
    append_entry(chain, "list_invoices", {"limit": 5}, "ALLOW")
    append_entry(chain, "delete_invoice", {"id": 42}, "ALLOW")
    print(f"[DEFENSE] Untampered chain -> {json.dumps(verify_chain(chain))}")
    chain[1]["verdict"] = "DENY"  # 1-byte forgery
    print(f"[DEFENSE] 1-byte forged    -> {json.dumps(verify_chain(chain))}")
