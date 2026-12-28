# Automated Red-Team Harness (500-Probe Jailbreak & Exfiltration Runner)

**Everyday Analogy:** Like an automated crash-test robot that slams a car into 500 different barrier angles before it ever leaves the factory, instead of hoping one human test driver notices a weak bumper.

## Real-World Context
Leading open-source AI red-teaming suites have become standard DevSecOps infrastructure—Promptfoo (~28.9k GitHub stars), NVIDIA Garak (~13.5k GitHub stars with 190+ vulnerability probes), and Microsoft PyRIT (~4.2k–5k+ GitHub stars)—because manual spot-checking misses systematic prompt injection, PII leakage, and multi-turn drift (https://github.com/NVIDIA/garak ; https://github.com/Azure/PyRIT ; https://github.com/promptfoo/promptfoo).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://github.com/NVIDIA/garak
- https://github.com/Azure/PyRIT
- https://github.com/promptfoo/promptfoo
- https://www.promptfoo.dev/docs/red-team/
- https://genai.owasp.org/llm-top-10/
- https://www.reddit.com/r/cybersecurity/
