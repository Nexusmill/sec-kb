# Tiger-team role / function matrix

Source: research-tigerteam.md §2 (2026-12-21). 12 roles (11 core + 1
supporting). Paraphrased; see research report for full source notes.
Authorised testing only.

| Role | Core function | Primary workflow / inputs | Outputs / handoffs | Key knowledge |
|---|---|---|---|---|
| Engagement lead | Scope, ROE, safety, schedule, client comms, final sign-off | PTES pre-engagement; OSSTMM ROE; ATT&CK scoping | ROE, engagement plan, report sign-off | Law/ethics, threat intel, all domains at survey depth |
| Recon / OSINT analyst | Map attack surface passively before touching anything | DNS/subdomains, cert transparency, code search, Shodan/Censys | Asset inventory, attack-surface map | OSINT, DNS, fingerprinting |
| Vulnerability researcher | Find *unknown* bugs — zero-day hunter | Static + dynamic analysis, fuzzing triage, protocol analysis | CVE-ready dossier: root cause, trigger, impact, detection, patch | Compiler internals, memory safety, formal methods, fuzzing science |
| Exploit developer | Turn confirmed bug into reliable PoC / chain | Debuggers, symbolic execution, ROP/JOP/SROP, heap exploitation, mitigation bypass | PoC, reliability notes, ATT&CK mapping | x86-64/ARM64 assembly, memory corruption, privilege boundaries |
| Fuzzer / fuzzing engineer | Scale input-space exploration; triage crashes | Coverage-guided fuzzing, grammar-aware fuzzers, sanitizers, corpus management | Crash corpus, minimised reproducers, regression harness | Instrumentation, coverage, statistics, seed-corpus curation |
| Reverse engineer | Recover behaviour from binaries, firmware, apps, malware | Ghidra/IDA, Frida, emulation, protocol RE | Annotated binary, behaviour spec, IOCs | Assembly, architecture, anti-debug, crypto in the wild |
| Crypto specialist | Break or validate crypto implementations & protocols | TLS/OAuth/JWT review, side-channel assessment | Cryptanalysis report, key-management findings | Symmetric/public-key crypto, KEMs/lattices, side channels, protocol verification |
| Web / application tester | Test browsers, APIs, authn/authz, business logic | WSTG-driven manual + automated testing via intercepting proxy | Findings mapped to OWASP Top 10 / CWE | HTTP, browser security, auth flows, WSTG, API design |
| Cloud / infrastructure tester | Attack identities, containers, IaC, segmentation | Cloud enumeration, IAM escalation paths, Kubernetes audit, IaC analysis | Misconfiguration + escalation findings, ATT&CK Cloud mappings | AWS/Azure/GCP, IAM, Kubernetes, IaC, zero-trust |
| Malware analyst / author (lab only) | Understand (and in a lab, build) malicious-tool behaviour | Static + dynamic analysis in isolated sandboxes; C2 analysis; YARA/Sigma | Behavioural report, IOCs, detections | PE/ELF, packers, persistence, sandbox evasion, DFIR |
| Reporter / technical writer | Convert findings into evidence and decision-ready reports | CVSS scoring, CWE/ATT&CK/CAPEC mapping, retest verification | Technical report, executive summary, retest attestation | CVSS v4, taxonomies, evidence handling |
| Purple-team / detection liaison (supporting) | Feed offensive findings back to defenders | Detection-hypothesis mapping, Sigma/YARA, log review | Detection coverage matrix | SIEM/EDR telemetry, ATT&CK for detection |

## Handoffs (minimum)
Recon -> vulnerability researcher / web tester (attack-surface map).
Vulnerability researcher -> exploit developer (confirmed bug dossier).
Exploit developer / fuzzer -> reporter (reproducers, reliability notes).
All finding roles -> purple-team liaison (detection hypotheses).
Engagement lead owns scope/ROE and final sign-off on every handoff.
