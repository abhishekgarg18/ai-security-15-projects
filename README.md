# Break & Secure AI Agents: 15 Real Python Projects

[![AI Security Projects Pytest Suite](https://github.com/abhishekgarg18/ai-security-15-projects/actions/workflows/ci.yml/badge.svg)](https://github.com/abhishekgarg18/ai-security-15-projects/actions/workflows/ci.yml)

**Watch the complete 15-episode video walkthrough series on YouTube (Redline AI Lab):**
[Break & Secure AI Agents: 15 Real Python Projects (Playlist)](https://www.youtube.com/playlist?list=PLScfa3l9Qm1A)

Every project in this repository is **100% pure Python standard library** — **zero external API keys required** — so you can clone, reproduce each real-world AI agent vulnerability (`attack_demo.py`), inspect the deterministic defense (`defense.py`), and verify both paths with `pytest test_security.py`.

---

## Quick Start

```bash
git clone https://github.com/abhishekgarg18/ai-security-15-projects.git
cd ai-security-15-projects/01_mcp_permission_proxy

python3 attack_demo.py     # Reproduces the vulnerability (EXPLOITED)
python3 defense.py         # Runs the deterministic defense (BLOCKED)
pytest test_security.py -v # Automated security verification
```

---

## All 15 Hands-On Projects

| # | Project Folder | Core Threat / Standard | What You Break & Fix |
|---|---|---|---|
| **01** | [01_mcp_permission_proxy](./01_mcp_permission_proxy) | OWASP MCP03 / MCP07 | Least-privilege JSON-RPC 2.0 tool proxy blocking destructive SQL & rogue egress |
| **02** | [02_mcp_supply_chain_scanner](./02_mcp_supply_chain_scanner) | MCP Rug Pulls & Skills | Static manifest scanner + SHA-256 TOFU pinning for MCP servers & skills |
| **03** | [03_indirect_injection_defense](./03_indirect_injection_defense) | OWASP LLM01 / EchoLeak | Hidden HTML stripping, Microsoft Spotlighting datamarking & quarantined parsing |
| **04** | [04_prompt_injection_firewall](./04_prompt_injection_firewall) | OWASP LLM01 | 3-layer pre/post-LLM firewall (Unicode norm, Base64 de-obfuscation, canary tripwire) |
| **05** | [05_output_verifier_sql_shell](./05_output_verifier_sql_shell) | OWASP LLM05 | Read-only SQL verifier & `shlex` (`shell=False`) command allowlist |
| **06** | [06_runaway_agent_circuit_breaker](./06_runaway_agent_circuit_breaker) | OWASP LLM10 | Stateful step cap, token budget & SHA-256 tool-call hash loop killer |
| **07** | [07_automated_redteam_harness](./07_automated_redteam_harness) | Garak / PyRIT / Promptfoo | 500-probe automated jailbreak & canary exfiltration CI harness |
| **08** | [08_rag_access_control_layer](./08_rag_access_control_layer) | OWASP LLM08 | Fail-closed pre-retrieval document & tenant ACL filter for vector search |
| **09** | [09_sandboxed_code_runner](./09_sandboxed_code_runner) | OWASP Agentic ASI05 | AST import policy + isolated no-network Docker/gVisor/Firecracker execution spec |
| **10** | [10_hitl_approval_gate](./10_hitl_approval_gate) | OWASP LLM06 | Cryptographic HMAC-SHA256 human-in-the-loop approval gate with replay protection |
| **11** | [11_cicd_agent_security_gate](./11_cicd_agent_security_gate) | PromptPwnd / CI/CD | PR security linter blocking wildcard tool scopes, `shell=True`, and hardcoded keys |
| **12** | [12_pii_secret_scanner_proxy](./12_pii_secret_scanner_proxy) | OWASP LLM02 | Bidirectional PII & cloud secret redaction proxy for LLM trust boundaries |
| **13** | [13_tamper_evident_audit_logger](./13_tamper_evident_audit_logger) | EU AI Act Art. 12 / OTel | SHA-256 hash-chained append-only audit ledger detecting 1-byte log forgery |
| **14** | [14_shadow_ai_detector](./14_shadow_ai_detector) | Shadow AI Telemetry | DNS & HTTP proxy log analyzer flagging unsanctioned LLM endpoints & exfil risk |
| **15** | [15_compliance_mapper](./15_compliance_mapper) | NIST AI RMF & EU AI Act | Policy-as-code compliance checker mapping agent controls to NIST & EU AI Act |

---

## Disclaimer
All attack payloads in `attack_demo.py` run **strictly locally against synthetic mock targets** for educational and defensive engineering purposes only.
