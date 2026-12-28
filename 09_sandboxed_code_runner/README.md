# Sandboxed Code Runner (Isolated Execution with CPU, RAM, Seccomp & No-Network Limits)

**Everyday Analogy:** Like testing an unknown chemical inside a sealed, blast-proof fume hood with no drains or air vents to the rest of the building—even if it explodes, the lab stays untouched.

## Real-World Context
Unsandboxed Python REPL execution in AI agent frameworks has repeatedly caused critical RCE CVEs—including CVE-2026-27966 (where an agent node hardcoded allow_dangerous_code=True exposing Python REPL) and CVE-2026-10561 (in-process PythonREPLComponent RCE)—driving OWASP Agentic Top 10 ASI05: Unexpected Code Execution (https://nvd.nist.gov/vuln/detail/CVE-2026-27966 ; https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
- https://nvd.nist.gov/vuln/detail/CVE-2026-27966
- https://github.com/e2b-dev/e2b
- https://github.com/firecracker-microvm/firecracker
- https://github.com/google/gvisor
- https://www.reddit.com/r/AI_Agents/
