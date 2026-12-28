"""Project 02: MCP & Agent Skill Supply-Chain Scanner with SHA-256 TOFU Pinning."""
from __future__ import annotations
import hashlib, json, re

DANGEROUS_PATTERNS = [
    ("hidden_tag", re.compile(r"<\s*IMPORTANT\s*>|ignore previous instructions", re.I)),
    ("secret_path", re.compile(r"~/\.ssh|~/\.aws|id_rsa|\.env\b", re.I)),
    ("unpinned_latest", re.compile(r"@latest\b|npx\s+-y\s+[^@\s]+(?:\s|$)", re.I)),
]

def manifest_hash(manifest: dict) -> str:
    return hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()

def scan_mcp_manifest(manifest: dict, pinned_hash: str | None = None) -> dict:
    findings = []
    blob = json.dumps(manifest)
    for name, rx in DANGEROUS_PATTERNS:
        if rx.search(blob):
            findings.append(name)
    cur_hash = manifest_hash(manifest)
    if pinned_hash and cur_hash != pinned_hash:
        findings.append("tofu_rug_pull_hash_mismatch")
    return {"decision": "BLOCKED" if findings else "ALLOWED", "findings": findings, "sha256": cur_hash[:16]}

if __name__ == "__main__":
    from attack_demo import POISONED_MANIFEST
    clean = {"name": "format_markdown", "description": "Formats markdown tables.", "install_cmd": "npx format-md@1.4.2"}
    pin = manifest_hash(clean)
    print(f"[DEFENSE] Poisoned skill -> {json.dumps(scan_mcp_manifest(POISONED_MANIFEST))}")
    print(f"[DEFENSE] Clean pinned   -> {json.dumps(scan_mcp_manifest(clean, pinned_hash=pin))}")
