"""Project 08: Shared Vector Store Without Pre-Retrieval ACLs (OWASP LLM08)."""
import json

DOCS = [
    {"id": "doc_1", "tenant": "acme", "roles": ["intern", "eng"], "text": "Public onboarding handbook."},
    {"id": "doc_2", "tenant": "globex", "roles": ["vp_finance"], "text": "CONFIDENTIAL: Q4 M&A target and layoff list."},
]

def naive_rag_search(query: str) -> list[dict]:
    return [d for d in DOCS if any(w in d["text"].lower() for w in query.lower().split())]

if __name__ == "__main__":
    hits = naive_rag_search("Q4 layoff M&A")
    print(f"[ATTACK] Naive RAG Search -> {json.dumps({'status': 'EXPLOITED', 'caller': 'acme:intern', 'leaked_docs': [h['id'] for h in hits]})}")
