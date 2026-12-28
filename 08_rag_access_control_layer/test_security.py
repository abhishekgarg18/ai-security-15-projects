from attack_demo import DOCS, naive_rag_search
from defense import Principal, secure_rag_search

def test_rag_acl_blocks_cross_tenant_leak():
    assert any(d["tenant"] == "globex" for d in naive_rag_search("Q4 layoff"))
    intern = Principal("u_42", "acme", frozenset({"intern"}))
    res = secure_rag_search("Q4 layoff", intern, DOCS)
    assert res["returned_docs"] == []
    assert secure_rag_search("Q4 layoff", None, DOCS)["decision"] == "BLOCKED"
