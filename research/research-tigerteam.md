# Security Tiger Team (Red Team / Offensive Security) — Roles, Functions, Tools & PhD-Level Curriculum

**SEC-KB research dossier — 2026-12-21**
Scope: `docs/SECURITY_TIGER_TEAM_PROGRAM.md` P0 (SEC-KB) + P6 (attack swarm roles) + P8 (thesis capability).
Guardrail carried from the program doc: **authorised testing only** — bounty platforms / signed
rules of engagement. This dossier describes defensive/offensive-security *methodology and
education*; it is not instructions to attack systems without authorisation.
Sources: Context7 (Semgrep docs), Exa, web search, GitHub, and official project pages
(PTES, MITRE ATT&CK, OWASP WSTG, ISECOM/OSSTMM, NSA/Ghidra). URLs are cited inline; a
consolidated bibliography is at §6. Where a fetch failed (pentest-standard.org refused the
indexer), the fact is labelled and corroborated by secondary sources.

---

## 1. What a tiger team is — and is not

A **penetration test (pentest)** is a bounded, scoped technical assessment: find and, where
authorised, demonstrate exploitable weaknesses, then report them. A **red team** is a longer,
adversary-emulation exercise: *Get In → Stay In → Act* — gain initial access, establish
persistence/presence, then operate as the adversary to test detection, response, and decision-
making, not just the perimeter. Red teams typically run multi-week engagements and involve
white-cell / purple-team coordination (Exa: Red Team Guide, *redteam.guide/docs/definitions/*).
**Bug bounty** is crowdsourced, platform-mediated, continuous pentesting under a published
scope and safe-harbour policy (HackerOne, Bugcrowd, Immunefi, Code4rena, Sherlock) — the
authorised-testing channel named in the program doc. A **tiger team** in the SEC-KB sense is
the specialist offensive-security unit that can do all three, plus vulnerability *research*
(finding previously unknown bugs — zero-days) rather than only re-finding known classes.

## 2. Role / function matrix

| Role | Core function | Primary workflow / inputs | Outputs / handoffs | Key knowledge |
|---|---|---|---|---|
| **Engagement lead** | Owns scope, ROE, safety, schedule, client comms, risk decisions, final sign-off | PTES pre-engagement; OSSTMM rules of engagement; ATT&CK scoping | Rules of engagement, engagement plan, executive + technical report sign-off | Law/ethics, comms, threat intel, all domains at survey depth |
| **Recon / OSINT analyst** | Map the attack surface passively before touching anything | DNS/subdomain, certificate transparency, GitHub/code search, passive DNS, Shodan/Censys, breach-data handling (lawful sources only) | Asset inventory, attack-surface map, target profile | OSINT tradecraft, DNS, web tech fingerprinting, data-broker landscape |
| **Vulnerability researcher** | Find *unknown* bugs in code/binaries/protocols — the zero-day hunter | Static + dynamic analysis, fuzzing triage, protocol/state-machine analysis | CVE-ready dossier: root cause, trigger, impact, detection, patch suggestion | Compiler internals, OS/memory safety, formal methods, fuzzing science |
| **Exploit developer** | Turn a confirmed bug into a reliable, low-noise proof-of-concept / exploit chain | Debuggers, disassemblers, symbolic execution, ROP/JOP/SROP, heap exploitation, mitigation bypass (DEP/ASLR/CET) | PoC, reliability notes, exploit chain mapped to ATT&CK | Assembly (x86-64/ARM64), memory corruption, binary exploitation, privilege boundaries |
| **Fuzzer / fuzzing engineer** | Scale input-space exploration; triage crashes into root causes | Coverage-guided fuzzing (AFL++/libFuzzer/honggfuzz), grammar-aware + mutation fuzzers, sanitizers (ASan/UBSan/MSan), corpus management | Crash corpus, minimised reproducers, root-cause report, regression harness | Compiler instrumentation, coverage, statistics, sanitizer engineering, seed-corpus curation |
| **Reverse engineer** | Recover behaviour from binaries, firmware, mobile apps, malware | Disassembly/decompilation (Ghidra/IDA), dynamic instrumentation (Frida), emulation, protocol reverse-engineering | Annotated binary, behaviour spec, deobfuscated logic, IOCs | Assembly, architecture, anti-debug/VM evasion, crypto primitives in the wild |
| **Crypto specialist** | Break or validate cryptographic implementations & protocols | Protocol analysis (TLS, OAuth/OIDC, JWT), implementation review, side-channel assessment, password-cracking assessment | Cryptanalysis report, downgrade/implementation findings, key-management findings | Modern cryptography (symmetric, public-key, KEMs, lattices), side channels, protocol verification |
| **Web / application tester** | Test browsers, APIs, authn/authz, business logic | WSTG-driven manual + automated testing via intercepting proxy; API fuzzing; session analysis | Findings mapped to OWASP Top 10 / CWE, PoC requests, remediation guidance | HTTP semantics, browser security model, auth flows, OWASP WSTG, API design |
| **Cloud / infrastructure tester** | Attack identities, containers, IaC, network segmentation | Cloud enumeration, IAM privilege-escalation paths, Kubernetes audit, IaC static analysis | Misconfiguration + privilege-escalation findings, ATT&CK Cloud mappings | AWS/Azure/GCP internals, IAM models, Kubernetes, IaC, zero-trust networking |
| **Malware analyst / author (lab only)** | Understand (and in a lab, build) malicious-tool behaviour for emulation/detection research | Static + dynamic malware analysis in isolated sandboxes; C2 protocol analysis; YARA/Sigma authoring | Behavioural report, IOCs, detections, lab-only tooling notes | PE/ELF internals, packers, persistence techniques, sandbox evasion, DFIR |
| **Reporter / technical writer** | Convert raw findings into evidence, reproducible PoCs, and decision-ready reports | CVSS scoring, CWE/ATT&CK/CAPEC mapping, screenshot/request capture, retest verification | Technical report, executive summary, retest attestation | CVSS v4, CWE/CAPEC taxonomies, technical writing, evidence handling |
| **Purple-team / detection liaison** (supporting) | Feed offensive findings back to defenders | Detection-hypothesis mapping, Sigma/YARA, log review | Detection coverage matrix | SIEM/EDR telemetry, MITRE ATT&CK for detection |

**Workflows that bind the roles together**
- **PTES** (Penetration Testing Execution Standard) — seven sections: (1) Pre-engagement
  Interactions, (2) Intelligence Gathering, (3) Threat Modelling, (4) Vulnerability Analysis,
  (5) Exploitation, (6) Post-Exploitation, (7) Reporting. Corroborated via secondary summaries
  (pentest-standard.org itself refused the indexer — labelled [unverified direct fetch]).
  Source: https://pentest-standard.org/ ; summary: https://www.penetrify.cloud/en/blog/penetration-testing-methodologies-ptes-owasp-and-nist-explained-penetration-testing-methodology/
- **OSSTMM** (ISECOM) — rules-of-engagement-centric, measurement-oriented; v3/v4 organise work
  into induction / interaction / inquest / intervention (and, in OSSTMM 4, temporal phases
  Intent / React / Resolve); tests five channels: people, technology, physical, procedural,
  trust. Source: https://isecom.org/osstmm.html ; v2.1 manual: https://untrustednetwork.net/files/osstmm.en.2.1.pdf
- **MITRE ATT&CK** — adversary-behaviour knowledge base: tactics (e.g. Reconnaissance,
  Initial Access, Persistence, Privilege Escalation, Defence Evasion, Collection, Exfiltration,
  Impact) × techniques/sub-techniques; Enterprise / Mobile / ICS matrices. Use for scoping,
  coverage tracking, and reporting. Source: https://attack.mitre.org/
- **OWASP WSTG** — web/API testing guide: Information Gathering → Configuration & Deployment
  Management → Identity & Authentication → Authorization → Session Management → Input Handling
  → Error Handling → Cryptography → Business Logic → Client-Side Testing (+ API testing in
  current versions). Source: https://wstg.owasp.org/latest/ ; repo: https://github.com/OWASP/wstg/
- **Bug-bounty methodology** — scope check first (in-scope assets, safe harbour) → passive
  recon → asset enumeration → manual, hypothesis-driven testing (not scanner-only) → validate
  impact → report with clear reproduction, CVSS, and remediation. Platforms: HackerOne,
  Bugcrowd, Immunefi.
- **NIST SP 800-115** (Technical Guide to Information Security Testing and Assessment) — the
  US-government lifecycle baseline (planning, discovery, attack, reporting, post-engagement)
  and ROE template. Source: https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-115.pdf

## 3. Tools of the trade — catalog by role

### 3.1 Web / application
| Tool | Role | Notes |
|---|---|---|
| **Burp Suite** (PortSwigger) | Web proxy, scanner, Intruder, Repeater | Industry-standard intercepting proxy; Professional adds scanner/DAST. https://portswigger.net/burp |
| **OWASP ZAP** | Open-source web proxy + scanner | Free alternative; CI-friendly. https://www.zaproxy.org/ |
| **Nuclei** | Template-based scanner | YAML templates for known vuln classes; fast triage, not a substitute for manual testing. https://github.com/projectdiscovery/nuclei |
| **ffuf / gobuster / dirsearch** | Content discovery | Fast wordlist-based endpoint discovery. |
| **Postman / Insomnia** | API testing | Manual API exploration and collections. |
| **sqlmap** | SQL-injection exploitation | Automated injection testing; validate manually first. https://github.com/sqlmapproject/sqlmap |
| **Semgrep** (Context7-verified: `/semgrep/semgrep-docs`, High reputation) | SAST, custom rules, SCA, secrets | Pattern-based; fast; best for custom rules. https://semgrep.dev/ |
| **CodeQL** | SAST, deep data-flow | GitHub's semantic, queryable-code analysis; strongest on complex taint flows. https://codeql.github.com/ |

### 3.2 Fuzzing & vulnerability research
| Tool | Type | Notes |
|---|---|---|
| **AFL++** | Coverage-guided, out-of-process | Successor to AFL; multi-core, QEMU mode, snapshot mode. https://github.com/AFLplusplus/AFLplusplus |
| **libFuzzer** | In-process, coverage-guided (LLVM) | Ships with LLVM/Clang; `LLVMFuzzerTestOneInput` harness model. https://llvm.org/docs/LibFuzzer.html |
| **honggfuzz** | Feedback-driven | Multiple feedback modes (coverage, blocklist, etc.). https://github.com/google/honggfuzz |
| **radamsa** | Pure mutation (structure-agnostic) | Great for protocol/file-format chaos testing. https://github.com/mahuse/radamsa |
| **OSS-Fuzz / ClusterFuzz** | Continuous fuzzing infrastructure | Google's large-scale OSS fuzzing; model for SEC-KB corpus work. https://github.com/google/oss-fuzz |
| **ASan / UBSan / MSan** (LLVM sanitizers) | Instrumentation | Memory/UB detection inside fuzz targets. https://clang.llvm.org/docs/Sanitizers.html |
| **KLEE / angr** | Symbolic execution | Path exploration & constraint solving; angr is Pythonic and research-friendly. https://github.com/angr/angr |
| **z3** | SMT solver | Constraint solving underpinning symbolic execution and crypto verification. https://github.com/Z3Prover/z3 |

### 3.3 Reverse engineering & exploitation
| Tool | Role | Notes |
|---|---|---|
| **Ghidra** (NSA) | Disassembly, decompilation, graphing, scripting | Open source; Java/Python scripting; multi-arch. https://github.com/NationalSecurityAgency/ghidra |
| **IDA Pro / Hex-Rays** | Disassembly + decompilation | Commercial reference; large plugin ecosystem. https://hex-rays.com/ |
| **Radare2 / Cutter** | Open-source RE framework / GUI | Scriptable (r2pipe), good for automation. https://github.com/radareorg/radare2 |
| **pwndbg** | GDB plugin | Heap exploitation, ROP helpers, exploit-development workflow. https://github.com/pwndbg/pwndbg |
| **pwntools** | Exploit-development library (Python) | Process/remote, packing, ROP, shellcode helpers. https://github.com/Gallopsled/pwntools |
| **ROPgadget** | Gadget search | ELF/PE/Mach-O; x86/x64/ARM/RISC-V. https://github.com/JonathanSalwan/ROPgadget |
| **Frida** | Dynamic instrumentation | JS/Python injection into native & mobile apps; hooking, tracing, bypass research. https://frida.re/ |
| **Metasploit Framework** | Exploitation framework | Payloads, modules, post-exploitation; use for validation, not as a substitute for understanding. https://www.metasploit.com/ |
| **x64dbg / WinDbg / lldb** | Debuggers | Platform-native dynamic analysis. |

### 3.4 Recon / OSINT / network
| Tool | Role |
|---|---|
| subfinder, amass, assetfinder | Subdomain enumeration (passive + active) |
| theHarvester, sherlock | Email / username OSINT |
| Shodan, Censys | Internet-wide scanning data |
| nmap, masscan, rustscan | Port/service discovery |
| BloodHound / SharpHound | Active-Directory / Entra attack-path mapping |
| Certstream / crt.sh | Certificate-transparency monitoring |
| GitHub code search, trufflehog, gitleaks | Secret / source exposure detection |

### 3.5 Cloud / infrastructure
| Tool | Role |
|---|---|
| Prowler | AWS (and multi-cloud) security assessment vs CIS benchmarks |
| ScoutSuite | Multi-cloud auditing & reporting |
| Pacu, CloudFox, enumerate-iam | Offensive cloud enumeration & IAM attack paths (lab/authorised use) |
| kube-bench (Aqua) | CIS Kubernetes Benchmark audit |
| kube-hunter, kubescape | Kubernetes offensive / misconfiguration assessment |
| Checkov, tfsec, Trivy | IaC / container static analysis |
| AWS CLI / az / gcloud, Terraform | Cloud administration under test |

### 3.6 Crypto & password assessment
| Tool | Role |
|---|---|
| hashcat | GPU password-hash cracking (offline, authorised assessments) |
| John the Ripper | CPU password cracking, format breadth |
| Wireshark / tshark | Traffic capture & protocol analysis |
| testssl.sh, sslscan | TLS configuration assessment |
| GnuTLS / OpenSSL, libsodium | Reference implementations for protocol review |
| SageMath / SymPy, z3 | Cryptanalysis maths / constraint solving |

### 3.7 Malware analysis (isolated lab only)
| Tool | Role |
|---|---|
| Volatility 3 | Memory forensics |
| capa (Mandiant) | Capability detection in binaries |
| CAPE / FLARE VM | Dynamic sandbox / analysis VM |
| ANY.RUN, Joe Sandbox | Interactive online sandboxes (samples only, never live targets) |
| YARA, Sigma | Detection rules |
| Ghidra + Frida | Static + dynamic malware RE (see §3.3) |

## 4. PhD-level curriculum outline (for SEC-KB / P8 thesis capability)

Design principle: a doctorate is not "more pentesting" — it is an original, peer-reviewed
contribution. The curriculum separates **foundations** (what a PhD candidate must know cold),
**research methods** (how doctorates are actually done), and **specialisation tracks** (the
tiger-team domains, at research depth). Modelled on real graduate security programmes
(e.g. George Mason CYSE PhD: 72 credits, 48 coursework + 24 research; ASU CS PhD handbook:
publication + defended dissertation as the exit bar) — see §6.

### Part A — Foundations (theory)
1. **Discrete mathematics & logic for security** — graph theory, complexity, formal systems.
2. **Operating systems internals** — memory management, processes, filesystems, privilege
   boundaries, kernel exploitation surface.
3. **Computer architecture & compilers** — ISAs (x86-64, ARM64, RISC-V), linking, optimisation,
   instrumentation, sanitizers, coverage.
4. **Networks & distributed systems** — TCP/IP, TLS, QUIC, DNS, BGP; protocol state machines.
5. **Cryptography I & II** — symmetric constructions, public-key crypto, KEMs/lattices,
   zero-knowledge, side-channel & fault attacks, protocol verification.
6. **Formal methods & program verification** — Hoare logic, separation logic, model checking,
   SMT solving (z3), type systems for security.
7. **Software engineering for secure systems** — secure SDLC, threat modelling (STRIDE, attack
   trees), CWE/CAPEC/ATT&CK taxonomies.

### Part B — Research methods (the doctorate itself)
8. **Research methodology** — problem formulation, hypothesis, experimental design, statistics
   (paired tests, CIs, power analysis — the same gates the P2 battery needs).
9. **Measurement & evaluation** — benchmark construction, contamination controls, held-out sets,
   reproducibility (containers, pinned versions, artefact submission).
10. **Technical writing & publication** — paper structure, peer review, venue navigation
    (USENIX Security, IEEE S&P, ACM CCS, NDSS, RAID, ACSAC), responsible disclosure ethics.
11. **Ethics, law & safety** — authorisation, scope, dual-use, coordinated disclosure, IRB/
    legal review for human-subjects security studies.

### Part C — Specialisation tracks (pick one primary, one secondary)
- **C1 Vulnerability research & fuzzing** — coverage-guided fuzzing theory (genetic algorithms,
  corpus minimisation), grammar-aware & hybrid (concolic) fuzzing, sanitizer engineering,
  bug-class taxonomy (memory safety, type confusion, use-after-free), CVE process.
  Readings: AFL/libFuzzer papers; Syzkaller; OSS-Fuzz results; "Fuzzing: Breaking Software
  Security" surveys; the AFL++ feature docs.
- **C2 Binary exploitation & RE** — memory-corruption exploitation, ROP/JOP/SROP, heap
  exploitation, mitigations (DEP, ASLR, RELRO, CET, shadow stacks), symbolic execution
  (angr/KLEE), decompiler internals. Readings: *Hacking: The Art of Exploitation*, pwndbg/
  pwntools docs, angr research papers, "The ROP Chain" / SROP literature.
- **C3 Web & application security** — browser security model, origin/CORS/CSP, OAuth/OIDC,
  JWT, business-logic flaws, API security, WSTG deep dives. Readings: OWASP WSTG (current),
  OWASP ASVS, PortSwigger Web Security Academy research, browser-security papers.
- **C4 Cloud & systems security** — IAM attack graphs, container/kernel escapes, IaC supply
  chain, zero-trust architecture, confidential computing. Readings: CIS benchmarks, ATT&CK
  Cloud matrix, cloud-escape advisories (CVE write-ups).
- **C5 Cryptography & protocol security** — side channels, constant-time design, protocol
  verification (Tamarin, ProVerif), post-quantum migration. Readings: *Applied Cryptography*
  (Schneier), *Cryptography Engineering* (Garcia), IACR ePrint preprints.
- **C6 Malware & detection** — sandbox design, behavioural analysis, ML for detection (with
  adversarial-robustness caveats), detection engineering (Sigma/YARA). Readings: Volatility
  docs, capa methodology, MITRE ATT&CK detection guidance.

### What a doctorate-level thesis looks like
- **Question**: a precise, falsifiable research question (e.g. "coverage-guided fuzzing with
  stateful inputs finds X% more state-confusion bugs than stateless baselines on protocol P").
- **Contribution**: a technique, dataset/benchmark, formal result, or measurement that others
  can build on — not a tutorial, not a tool dump.
- **Method**: reproducible experiments with baselines, ablations, statistical testing; artefacts
  released (or embargoed per disclosure policy).
- **Evaluation**: threats to validity, limitations, negative results reported honestly.
- **Dissemination**: ≥1 peer-reviewed publication before defence (ASU/GMU-style requirement);
  a 100–180-page dissertation; a public defence; a committee of 3–5.
- **SEC-KB mapping**: each Part A/B/C module becomes a corpus entry with readings + labs +
  assessment criteria, so P8 can evaluate whether agent output is doctorate-*level* in
  structure and rigour (not just confident-sounding).

## 5. Gaps / open items for SEC-KB follow-up
- pentest-standard.org direct fetch failed (indexer ECONNREFUSED) — PTES phases corroborated
  secondarily; re-verify against the official PDF before publishing as ground truth.
- OSSTMM v4 details need the official ISECOM download before canonising phase names.
- Tool versions/licenses change fast (e.g. Burp, IDA) — SEC-KB entries should pin "as of" dates.
- PhD curriculum should be validated against 2–3 more programme catalogues (e.g. TU Delft,
  Cambridge, CMU) before freezing Part A/B/C.

## 6. Sources (selected)
- PTES: https://pentest-standard.org/ · summary https://www.penetrify.cloud/en/blog/penetration-testing-methodologies-ptes-owasp-and-nist-explained-penetration-testing-methodology/
- OSSTMM: https://isecom.org/osstmm.html · https://untrustednetwork.net/files/osstmm.en.2.1.pdf
- MITRE ATT&CK: https://attack.mitre.org/
- OWASP WSTG: https://wstg.owasp.org/latest/ · https://github.com/OWASP/wstg/
- NIST SP 800-115: https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-115.pdf
- Ghidra: https://github.com/NationalSecurityAgency/ghidra
- AFL++: https://github.com/AFLplusplus/AFLplusplus · libFuzzer: https://llvm.org/docs/LibFuzzer.html
  · honggfuzz: https://github.com/google/honggfuzz · radamsa: https://github.com/mahuse/radamsa
- Semgrep (Context7 `/semgrep/semgrep-docs`, High reputation): https://semgrep.dev/
- CodeQL: https://codeql.github.com/ · Frida: https://frida.re/ · pwndbg: https://github.com/pwndbg/pwndbg
- pwntools: https://github.com/Gallopsled/pwntools · ROPgadget: https://github.com/JonathanSalwan/ROPgadget
- Burp Suite: https://portswigger.net/burp · angr: https://github.com/angr/angr
- PhD programmes: GMU CYSE PhD catalogue https://catalog.gmu.edu/colleges-schools/engineering-computing/engineering/cyber-security-engineering/cybersecurity-phd/cybersecurity-phd.pdf ;
  ASU CS PhD Handbook https://scai.engineering.asu.edu/wp-content/uploads/sites/31/2026/06/PHD-CS-Handbook-2026-2027.pdf
- Red-team definitions (Exa): https://redteam.guide/docs/definitions/
- Bug bounty: HackerOne https://hackerone.com/ · Bugcrowd https://www.bugcrowd.com/ · Immunefi https://immunefi.com/
