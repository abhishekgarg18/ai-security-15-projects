from defense import append_entry, verify_chain

def test_hash_chain_detects_single_byte_tampering():
    chain = []
    append_entry(chain, "read", {"id": 1}, "ALLOW")
    append_entry(chain, "delete_invoice", {"id": 42}, "ALLOW")
    assert verify_chain(chain)["valid"] is True
    chain[1]["verdict"] = "DENY"
    res = verify_chain(chain)
    assert res["valid"] is False and res["tampered_at_seq"] == 1
