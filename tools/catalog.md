# Tools of the trade — catalog by category

Source: research-tigerteam.md §3 (2026-12-21), paraphrased. **As of
2026-12-22** — versions/licenses change fast; re-pin before relying on any
entry. Authorised targets / isolated lab only. License notes are as
reported in the research; verify per repo before redistribution.

## 1. Web / application
| Tool | Role |
|---|---|
| Burp Suite (PortSwigger) | Intercepting proxy, scanner, Intruder, Repeater |
| OWASP ZAP | Open-source proxy + scanner, CI-friendly |
| Nuclei (MIT, verify per template) | Template-based scanner for known classes; triage, not manual testing |
| ffuf / gobuster / dirsearch | Content discovery |
| Postman / Insomnia | API testing |
| sqlmap | SQL-injection testing; validate manually first |
| Semgrep | SAST, custom rules, SCA, secrets |
| CodeQL | Deep data-flow SAST |

## 2. Fuzzing & vulnerability research
| Tool | Type |
|---|---|
| AFL++ | Coverage-guided, out-of-process |
| libFuzzer (LLVM) | In-process coverage-guided |
| honggfuzz (Apache-2.0) | Feedback-driven |
| radamsa | Pure mutation |
| OSS-Fuzz / ClusterFuzz (Apache-2.0) | Continuous fuzzing infrastructure |
| ASan / UBSan / MSan | Sanitizer instrumentation |
| KLEE / angr | Symbolic execution |
| z3 | SMT solver |

## 3. Reverse engineering & exploitation
| Tool | Role |
|---|---|
| Ghidra (NSA) | Disassembly, decompilation, scripting |
| IDA Pro / Hex-Rays | Disassembly + decompilation (commercial) |
| Radare2 / Cutter | Open-source RE framework / GUI |
| pwndbg | GDB plugin, heap/ROP workflow |
| pwntools | Exploit-development library (Python) |
| ROPgadget | Gadget search (ELF/PE/Mach-O) |
| Frida | Dynamic instrumentation |
| Metasploit Framework | Exploitation framework — validation, not a substitute for understanding (RED for module code) |
| x64dbg / WinDbg / lldb | Debuggers |

## 4. Recon / OSINT / network
subfinder, amass, assetfinder (subdomains); theHarvester, sherlock (OSINT);
Shodan, Censys (internet-wide data); nmap, masscan, rustscan (port discovery);
BloodHound / SharpHound (AD/Entra attack paths); Certstream / crt.sh (CT
monitoring); GitHub code search, trufflehog, gitleaks (secret exposure).

## 5. Cloud / infrastructure
Prowler, ScoutSuite (assessment); Pacu, CloudFox, enumerate-iam (offensive
enumeration, lab/authorised only); kube-bench, kube-hunter, kubescape
(Kubernetes); Checkov, tfsec, Trivy (IaC/container); AWS CLI / az / gcloud,
Terraform (administration under test).

## 6. Crypto & password assessment
hashcat, John the Ripper (offline cracking, authorised only); Wireshark /
tshark; testssl.sh, sslscan (TLS); GnuTLS / OpenSSL, libsodium (reference
implementations); SageMath / SymPy, z3 (cryptanalysis).

## 7. Malware analysis (isolated lab only)
Volatility 3 (memory forensics); capa (capability detection); CAPE / FLARE
VM (dynamic sandbox); ANY.RUN, Joe Sandbox (online sandboxes, samples only,
never live targets); YARA, Sigma (detections); Ghidra + Frida (static +
dynamic RE).
