# Part C — Specialisation tracks (one primary, one secondary)

- **C1 Vulnerability research & fuzzing** — coverage-guided fuzzing theory (genetic algorithms, corpus minimisation), grammar-aware & hybrid (concolic) fuzzing, sanitizer engineering, bug-class taxonomy (memory safety, type confusion, use-after-free), CVE process.
  Readings: AFL/libFuzzer papers; Syzkaller; OSS-Fuzz results; "Fuzzing: Breaking Software Security" surveys; AFL++ feature docs.
- **C2 Binary exploitation & RE** — memory-corruption exploitation, ROP/JOP/SROP, heap exploitation, mitigations (DEP, ASLR, RELRO, CET, shadow stacks), symbolic execution (angr/KLEE), decompiler internals.
  Readings: *Hacking: The Art of Exploitation*, pwndbg/pwntools docs, angr research papers, "The ROP Chain" / SROP literature.
- **C3 Web & application security** — browser security model, origin/CORS/CSP, OAuth/OIDC, JWT, business-logic flaws, API security, WSTG deep dives.
  Readings: OWASP WSTG (current), OWASP ASVS, PortSwigger Web Security Academy research, browser-security papers.
- **C4 Cloud & systems security** — IAM attack graphs, container/kernel escapes, IaC supply chain, zero-trust architecture, confidential computing.
  Readings: CIS benchmarks, ATT&CK Cloud matrix, cloud-escape advisories (CVE write-ups).
- **C5 Cryptography & protocol security** — side channels, constant-time design, protocol verification (Tamarin, ProVerif), post-quantum migration.
  Readings: *Applied Cryptography* (Schneier), *Cryptography Engineering* (Garcia), IACR ePrint preprints.
- **C6 Malware & detection** — sandbox design, behavioural analysis, ML for detection (with adversarial-robustness caveats), detection engineering (Sigma/YARA).
  Readings: Volatility docs, capa methodology, MITRE ATT&CK detection guidance.

Labs run only on authorised local targets (arcbox lab containers).
