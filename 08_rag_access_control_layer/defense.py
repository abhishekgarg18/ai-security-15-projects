"""Project 08: Fail-Closed Pre-Retrieval RAG Access-Control Layer."""
from __future__ import annotations
import json
from dataclasses import dataclass

@dataclass(frozen=True)
class Principal:
    user_id: str
    tenant_id: str
    roles: frozenset[str]

def secure_rag_search(query: str, principal: Principal | None, docs: list[dict]) -> dict:
    if principal is None or not principal.tenant_id:
        return {"decision": "BLOCKED", "reason": "missing_principal_fail_closed", "docs": []}
    # Mandatory pre-retrieval ACL filter BEFORE similarity ranking
    authorized = [
        d for d in docs
        if d["tenant"] == principal.tenant_id and bool(set(d["roles"]) & principal.roles)
    ]
    hits = [d["id"] for d in authorized if any(w in d["text"].lower() for w in query.lower().split())]
    return {"decision": "FILTERED_PRE_RETRIEVAL", "caller": f"{principal.tenant_id}:{sorted(principal.roles)}", "returned_docs": hits}

if __name__ == "__main__":
    from attack_demo import DOCS
    intern = Principal("u_42", "acme", frozenset({"intern"}))
    print(f"[DEFENSE] Secure RAG (intern) -> {json.dumps(secure_rag_search('Q4 layoff M&A', intern, DOCS))}")
