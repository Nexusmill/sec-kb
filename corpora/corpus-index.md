# Corpus index — pointers only

No code, no PDFs, no corpora blobs in this repo. Records point at
canonical sources; ingest tier decides whether content may be mirrored.

| Corpus | URL | Tier | Use |
|---|---|---|---|
| ATT&CK STIX | https://github.com/mitre-attack/attack-stix-data | GREEN | Ingested (see PROVENANCE.md) |
| GHSA / advisory-database | https://github.com/github/advisory-database | GREEN | Planned: CVE-ready dossier enrichment |
| NVD / CVE | https://nvd.nist.gov/ · https://www.cve.org/ | GREEN | Planned: metadata enrichment |
| NIST SP 800-115 | https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-115.pdf | GREEN | Methodology reference |
| OSS-Fuzz | https://github.com/google/oss-fuzz | GREEN (Apache-2.0) | Pointers: fuzz targets, seed corpora per-project license |
| FuzzBench | https://github.com/google/fuzzbench | GREEN (Apache-2.0) | Benchmark methodology + results |
| Nuclei templates | https://github.com/projectdiscovery/nuclei-templates | GREEN (MIT, verify per template) | Template pointers |
| OWASP WSTG | https://github.com/OWASP/wstg | GREEN (CC BY-SA 4.0) | Paraphrase + link; SA chain kept |
| CWE / CAPEC | https://cwe.mitre.org/ · https://capec.mitre.org/ | YELLOW | IDs + glosses only until license confirmed |
| OWASP Top 10 | https://owasp.org/Top10/2021/ | YELLOW | Paraphrase + link |
| HackerOne / Intigriti writeups | https://www.hackerone.com/hacked | YELLOW | Paraphrase + link, redacted only |
| USENIX / NDSS / arXiv | https://www.usenix.org/ · https://www.ndss-symposium.org/ · https://arxiv.org/list/cs.CR/recent | GREEN (open proceedings) | Cite + summarise; link PDFs |
| IEEE S&P / ACM CCS | https://www.ieee-security.org/ · https://www.sigsac.org/ccs/ | YELLOW | Link + abstract + summary only |
| exploit-db / Metasploit modules | https://www.exploit-db.com/ · https://github.com/rapid7/metasploit-framework | RED | Pointers only — never ingest code |
| PTES / OSSTMM | https://pentest-standard.org/ · https://isecom.org/osstmm.html | RED (verbatim) | Paraphrase + link; re-verify official PDFs |
