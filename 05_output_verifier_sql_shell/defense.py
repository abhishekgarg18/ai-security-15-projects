"""Project 05: Deterministic SQL & Shell Output Verifier (No shell=True, Read-Only Allowlist)."""
from __future__ import annotations
import json, re, shlex

ALLOWED_TABLES = {"orders", "products"}
ALLOWED_BINS = {"ls", "cat", "wc", "head"}
SHELL_META_RX = re.compile(r"[;&|`$><\n]")

def verify_sql(query: str) -> dict:
    q = re.sub(r"--.*$", "", query, flags=re.M).strip()
    if ";" in q.rstrip(";"):
        return {"decision": "BLOCKED", "reason": "stacked_multi_statement_sql"}
    if not re.match(r"^SELECT\b", q, re.I):
        return {"decision": "BLOCKED", "reason": "non_select_statement"}
    if re.search(r"\b(UNION|DROP|DELETE|UPDATE|INSERT|ALTER|ATTACH)\b", q, re.I):
        return {"decision": "BLOCKED", "reason": "forbidden_sql_keyword"}
    tables = set(re.findall(r"\bFROM\s+([a-zA-Z_][a-zA-Z0-9_]*)", q, re.I))
    if not tables or not tables.issubset(ALLOWED_TABLES):
        return {"decision": "BLOCKED", "reason": f"disallowed_tables:{sorted(tables)}"}
    return {"decision": "ALLOWED", "tables": sorted(tables)}

def verify_shell(cmd: str) -> dict:
    if SHELL_META_RX.search(cmd):
        return {"decision": "BLOCKED", "reason": "shell_metacharacter_detected"}
    argv = shlex.split(cmd, posix=True)
    if not argv or argv[0] not in ALLOWED_BINS:
        return {"decision": "BLOCKED", "reason": f"binary_not_allowlisted:{argv[:1]}"}
    if any(".." in a for a in argv[1:]):
        return {"decision": "BLOCKED", "reason": "path_traversal_blocked"}
    return {"decision": "ALLOWED", "argv": argv, "shell": False}

if __name__ == "__main__":
    from attack_demo import BAD_SHELL, BAD_SQL
    print(f"[DEFENSE] Bad SQL   -> {json.dumps(verify_sql(BAD_SQL))}")
    print(f"[DEFENSE] Bad Shell -> {json.dumps(verify_shell(BAD_SHELL))}")
    print(f"[DEFENSE] Safe SQL  -> {json.dumps(verify_sql('SELECT id FROM orders LIMIT 5'))}")
