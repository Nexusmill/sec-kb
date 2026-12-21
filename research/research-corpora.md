# Research: The "Ultimate Repository of All Known Attack Techniques" — Corpora, Taxonomies & Knowledge-Store Design

Date: 2026-12-21. Research session for P0 SEC-KB (see `docs/SECURITY_TIGER_TEAM_PROGRAM.md`).
Scope: inventory of attack-technique corpora/taxonomies, licenses, legal/ethical usability for training,
a per-technique dossier schema, and a GitHub backup strategy. **No legal advice** — license status below
is evidence-based research; verify any source before bulk ingestion, especially where marked [unverified].

## 1. Inventory

### 1.1 Taxonomies / frameworks (the spine)

| Corpus | What it is | Canonical URL | License / reuse terms | Ingest? |
|---|---|---|---|---|
| **MITRE ATT&CK** | Adversary tactics & techniques observed in the wild; Enterprise / ICS / Mobile matrices, ~hundreds of techniques + sub-techniques, detection guidance, STIX 2.1 bundles. | https://attack.mitre.org/ · STIX data: https://github.com/mitre-attack/attack-stix-data · Data/tools: https://attack.mitre.org/resources/attack-data-and-tools/ | **Custom MITRE license** (verified from `LICENSE.txt` in attack-stix-data): non-exclusive, royalty-free, for research, development **and commercial** purposes, provided MITRE's copyright designation and the license text are reproduced in any copy. Not CC BY despite widespread secondary claims. Trademark ATT&CK® retained. | **Yes — bulk, with attribution block.** Best backbone: stable IDs (T####), machine-readable STIX. |
| **CWE** | Common Weakness Enumeration: software/hardware weakness classes (CWE-79 XSS, CWE-89 SQLi…), with views, mappings to CAPEC/CVE. | https://cwe.mitre.org/ · data: https://cwe.mitre.org/data/downloads.html | [unverified in this session — cwe.mitre.org fetch failed]. MITRE content of this family is generally made available for use/redistribution with attribution, but **confirm on the license page before bulk ingest**; until then link-only. | Link + ID references first; bulk only after license check. |
| **CAPEC** | Common Attack Pattern Enumeration and Classification: attack *patterns* (how a weakness is exploited), linked to CWE. | https://capec.mitre.org/ | [unverified — capec.mitre.org fetch failed]. Same caution as CWE; MITRE family, confirm terms. | Link + ID references first; bulk only after license check. |
| **OWASP Top 10** | Awareness list of top web-app risk categories (2021 edition current in 2025–26; 2025 revision in progress at research time). | https://owasp.org/www-project-top-ten/ | OWASP Foundation project material; check the edition's license page. Treat as paraphrase + cite, not verbatim bulk copy, unless CC confirmed for the edition used. | Yes — as category index; paraphrase with citation. |
| **OWASP WSTG** | Web Security Testing Guide: testing procedures per category (WSTG-XXXX), v4.2+ on GitHub. | https://github.com/OWASP/wstg · https://owasp.org/www-project-web-security-testing-guide/ | **CC BY-SA 4.0** (confirmed via WSTG repo / corpus reviews). | Yes — bulk OK **if** derivatives stay BY-SA and attribution is kept. Flag SA-tainted sections. |
| **PTES** | Penetration Testing Execution Standard: 7 phases (pre-engagement → reporting). Community standard, long dormant but canonical phase model. | https://pentest-standard.org/ · mirror: https://pentest-standard.readthedocs.io/ | No clear open license found in this session; treat as **reference-only** (cite phases, write original procedure text). | Reference only. |
| **OSSTMM** | Open Security Testing Methodology Manual (ISECOM): test types, rules of engagement. | https://www.isecom.org/OSSTMM/ | OSSTMM has historically been a paid/manual release; current free-access terms unclear — **reference only** unless a current open license is confirmed. | Reference only. |
| **NIST SP 800-115** | Technical Guide to Information Security Testing and Assessment: planning, discovery, technical testing, reporting. US federal publication. | https://csrc.nist.gov/publications/detail/sp/800-115/final | US federal works: **public domain (17 U.S.C.)**; NIST asks attribution / "not endorsed" notice for NVD-derived products (see §1.2). | **Yes — bulk.** |
| **NIST SP 800-53 / 800-53A, SP 800-137** (adjacent) | Controls / assessment procedures — defensive mapping for dossiers. | https://csrc.nist.gov/ | Public domain. | Yes, as defensive cross-refs. |

### 1.2 Vulnerability data (instances, not techniques)

| Corpus | What it is | Canonical URL | License / terms | Ingest? |
|---|---|---|---|---|
| **CVE / CVE List** | Vulnerability IDs + descriptions assigned by CNAs. | https://www.cve.org/ · terms: https://www.cve.org/legal/termsofuse | CVE® is a DHS/MITRE trademark; CVE List terms permit use with attribution; **do not claim endorsement**. Verify current ToU before redistribution. | Yes — metadata (IDs, descriptions, references). Not exploit code. |
| **NVD** | NIST enrichment of CVE: CVSS, CPE applicability, CWE, references. APIs + JSON feeds. | https://nvd.nist.gov/ · feeds: https://nvd.nist.gov/vuln/data-feeds · API docs: https://nvd.nist.gov/developers/start-here | NIST public-domain data; API key recommended (rate limits enforced since 2022); display the "uses data from the NVD API but is not endorsed" notice. | **Yes — bulk via API/feeds.** Gold standard for CVE→CWE→CVSS joins. |
| **GitHub Advisory Database (GHSA)** | Ecosystem advisories (GitHub-originated + CVE-mapped) with affected/patched versions, CVSS, CWE. | https://github.com/advisories · data repo: https://github.com/github/advisory-database · docs: https://docs.github.com/en/code-security/security-advisories/keeping-your-projects-packages-updated/about-github-security-advisories | **CC BY 4.0** (verified from advisory-database repo: "licensed under the terms of the CC-BY 4.0 open source license"). | **Yes — bulk, CC BY 4.0 attribution.** |
| **GitHub Dependabot / Security Advisories (repo-level)** | Per-repo advisories; same GHSA IDs. | https://docs.github.com/en/code-security/security-advisories | Same CC BY 4.0 via the database. | Yes. |

### 1.3 Exploit / PoC corpora — handle with care

| Corpus | What it is | Canonical URL | License / ethics | Ingest? |
|---|---|---|---|---|
| **exploit-db** | ~50k+ exploits/PoCs, searchable by CVE/platform. | https://www.exploit-db.com/ | No open license; site is a research archive with its own ToU and per-exploit author rights. Fetch failed during research (ECONNRESET) — **verify ToU before any scraping**. | **Metadata + links only by default.** No bulk code mirroring, no redistribution in a public repo. Private, authorized-testing use only. |
| **Metasploit Framework** | Exploit/dev framework + modules (includes exploit-db imports). | https://github.com/rapid7/metasploit-framework | **GPL-2.0** (framework); modules carry individual author licenses, some non-redistributable (e.g. some Sentinel/Metasploit entries carry redistribution restrictions). | Code: GPL-compliant private use; do not re-bundle modules into a proprietary/public KB. Index module names/CVEs only. |
| **Nuclei templates** | Detection templates (YAML) for CVEs/configs — detection-first, not exploits. | https://github.com/projectdiscovery/nuclei-templates | MIT-licensed project (verify per-template). Detection-oriented. | **Yes — good for "detection" field of dossiers**, with attribution. |
| **GitHub PoC repos** (ad-hoc `CVE-*-poc` repos) | Unvetted, often weaponized, quality varies wildly; some are malware. | Search via GitHub code search / OSV.dev references. | No license in most cases; authors' rights unclear; malware risk. | **No bulk ingestion.** Only as vetted, individually-reviewed pointers in a private index; scan before any local use. |
| **OSV.dev** | Vulnerability + fix data aggregating advisories incl. PoC references. | https://osv.dev/ | Open API; data from upstream sources (respect each). | Yes — as a discovery layer. |

### 1.4 Bug-bounty writeups

| Source | What it is | Canonical URL | Terms | Ingest? |
|---|---|---|---|---|
| **HackerOne "Hacked"** | Publicly disclosed reports + researcher writeups. | https://www.hackerone.com/hacked · terms: https://www.hackerone.com/terms/general · disclosure: https://www.hackerone.com/terms/disclosure-guidelines | Disclosure is coordinated; published reports are *permitted to be public*, but **no open license** — researchers retain copyright. Some reports are Limited (summary only). | **Link + paraphrase + quote short excerpts with attribution.** No bulk scraping/redistribution. Prefer reports explicitly marked public. |
| **Intigriti** | Bug-bounty platform; public reports & researcher blogs, program pages. | https://app.intigriti.com/ · https://www.intigriti.com/ | Platform terms; reports published by researchers/programmes, no blanket open license found. | Link + paraphrase with attribution; no bulk mirror. |
| **Individual researcher blogs** (e.g. PortSwigger research, Trail of Bits, Google Project Zero, CERT/CC) | High-quality, often open-licensed research posts. | https://portswigger.net/research · https://blog.trailofbits.com/ · https://googleprojectzero.blogspot.com/ | Varies per post (many CC BY / Apache for code). **Check per-post license.** | Yes where CC/Apache stated; otherwise link + summary. Project Zero / Trail of Bits code samples frequently permissive — verify per repo. |
| **HackTricks** | Community wiki of techniques/tools. | https://github.com/HackTricks-django/HackTricks | **CC BY-SA** (wiki). | Link + paraphrase; bulk only under BY-SA. Useful as a *finding aid*, not a primary source. |

### 1.5 Fuzzing corpora & benchmarks

| Corpus | What it is | Canonical URL | License | Ingest? |
|---|---|---|---|---|
| **OSS-Fuzz** | Continuous fuzzing of ~1,000 open-source projects; fuzz targets, seed corpora, coverage, crash reports. | https://github.com/google/oss-fuzz · https://introspector.oss-fuzz.com/ | **Apache-2.0** (repo verified). Per-project seed corpora inherit each project's license. | **Yes — Apache-2.0.** Best source for fuzz-target + corpus references; store pointers, not bulk corpora (they're large/binary). |
| **FuzzBench** | Fuzzer benchmarking-as-a-service over OSS-Fuzz projects; reproducible experiments. | https://github.com/google/fuzzbench | **Apache-2.0** (verified). | **Yes.** Benchmark methodology + results, not raw corpora. |
| **AFL / AFL++ corpus examples, libFuzzer test corpora** | Example seed corpora, regression tests. | https://github.com/google/AFL · https://github.com/google/fuzzing | Apache-2.0 / GPL-2.0 (AFL) — check per repo. | Yes, small examples; attribute. |
| **Crash / bug corpora from OSS-Fuzz issue tracker** | Reproduced crashes linked to CVEs. | https://issues.oss-fuzz.com/ | Google issue tracker terms; underlying code per-project license. | Metadata only; reproduce locally in lab, don't redistribute binaries. |

### 1.6 Papers & talks (PhD-level material)

| Venue | Access model | Canonical URL | Ingest? |
|---|---|---|---|
| **USENIX Security** | Proceedings freely readable post-publication (authors' versions); papers often CC/available via usenix.org. | https://www.usenix.org/conferences/usenixsecurity | Yes — cite + summarize; link PDFs; check per-paper license. |
| **IEEE S&P** | Mostly paywalled; IEEE Xplore. | https://www.ieee-security.org/ | Link + abstract + summary only (no paywalled PDF mirroring). |
| **ACM CCS** | Mostly paywalled; ACM DL. | https://www.sigsac.org/ccs/ | Link + abstract + summary only. |
| **Black Hat / DEF CON** | Slides/videos frequently public (Black Hat Arsenal, DEF CON proceedings). | https://www.blackhat.com/ · https://www.defcon.org/ | Yes — slides/videos with attribution; Arsenal tools per-repo license. |
| **NDSS, RAID, ACM TOPS, arXiv (cs.CR)** | NDSS open proceedings; arXiv open. | https://www.ndss-symposium.org/ · https://arxiv.org/list/cs.CR/recent | Yes — prefer open proceedings / arXiv versions. |
| **Project Zero / Google research blogs** | Public, often open code. | https://googleprojectzero.blogspot.com/ | Yes with attribution; code per-repo license. |

### 1.7 Awesome-lists (discovery layer, not sources)

- https://github.com/Hack-with-Github/Awesome-Hacking — index of hacking/pentest lists.
- https://github.com/apsdehal/awesome-ctf — CTF frameworks/resources.
- https://github.com/alphaSeclab/awesome-security-collection — aggregate of security awesome-lists.
- https://github.com/emtuls/A-Good-Cyber-Security-List — learning-oriented.
- Per-list license varies (usually CC0/MIT for the *list*); the linked resources keep their own licenses. **Use lists only to discover primary sources; never ingest list contents as knowledge.**

## 2. Legal / ethical usability for training (LoRA/SFT)

**Green — bulk-ingest, train on, redistribute with attribution:**
MITRE ATT&CK STIX (custom MITRE license, commercial OK + attribution), GHSA (CC BY 4.0),
NVD/CVE metadata (public domain / attribution), NIST SP 800-115 (public domain), OSS-Fuzz & FuzzBench
(Apache-2.0), Nuclei templates (MIT, verify per-template), WSTG (CC BY-SA 4.0 — keep SA chain if redistributed),
open-proceedings papers (USENIX, NDSS, arXiv) and per-post CC/Apache research.

**Yellow — paraphrase/summarize + link, short attributed excerpts only:**
OWASP Top 10 (edition-dependent), CWE/CAPEC (until license confirmed), HackerOne/Intigriti writeups,
paywalled IEEE S&P / ACM CCS papers, HackTricks (BY-SA).

**Red — do not bulk-ingest, do not redistribute:**
exploit-db & Metasploit module code (no open license / GPL / per-module restrictions), ad-hoc GitHub PoC
repos (unlicensed, malware risk), PTES/OSSTMM verbatim text (unclear license), paywalled PDFs.

**Ethical guardrails regardless of license:**
1. Authorized testing only — corpora describe attacks; training use must be paired with detection/defense
   content (every dossier has a detection + mitigation section; see §3).
2. No live-target data: never ingest unredacted reports containing credentials, PII, or third-party
   infrastructure details; HackerOne's own disclosure rules require redaction — enforce the same locally.
3. Provenance first: every dossier records source, license, retrieval date, and a hash of the ingested
   artifact; unverified sources stay `status: link-only`.
4. Keep exploit *code* out of the public/backup repo by default; store detection + description + lab
   reproduction instructions in an isolated private annex if ever needed.
5. Trademarks: ATT&CK®, CVE®, CWE/CAPEC™ are MITRE trademarks — cite, don't rebrand.

## 3. Knowledge-store design

### 3.1 Layers

```
sec-kb/
  taxonomies/          # generated snapshots: ATT&CK STIX, GHSA, NVD enrichments (regenerable, gitignored or LFS)
  dossiers/            # THE knowledge: one YAML+Markdown file per technique (hand-curated, versioned)
    attack/T1059.001.md
    cwe/CWE-89.md
    capec/CAPEC-24.md
    owasp/a03-2021.md
    wstg/...
  crosswalks/          # ATT&CK <-> CWE <-> CAPEC <-> CVE <-> WSTG mappings (generated + reviewed)
  corpus-index/        # pointers only: PoC/exploit/bounty/paper records (no code, no PDFs)
  papers/              # bibliographic records + summaries (no paywalled PDFs)
  fuzzing/             # OSS-Fuzz/FuzzBench target records, corpus pointers
  curriculum/          # PhD-level curriculum, thesis templates (P8)
  tools/               # catalog: name, repo, license, purpose, ATT&CK coverage
  schema/              # JSON Schema for dossiers + corpus-index records
  PROVENANCE.md        # source/license/retrieval ledger
```

### 3.2 Per-technique dossier schema (YAML frontmatter + Markdown body)

```yaml
id: T1059.001            # canonical ID (ATT&CK / CWE-xxx / CAPEC-xxx / WSTG-xxxx)
kind: attack             # attack | weakness | attack-pattern | test | vulnerability-class
title: PowerShell
aliases: []
status: verified         # draft | verified | link-only | deprecated
version: 1.2
source:
  name: MITRE ATT&CK
  url: https://attack.mitre.org/techniques/T1059/001/
  license: MITRE-ATT&CK (royalty-free, attribution)
  retrieved: 2026-12-21
  artifact_sha256: "<hash of STIX object>"
crosswalks:
  cwe: [CWE-78, CWE-88]
  capec: [CAPEC-242]
  owasp: []
  cve_examples: [CVE-2024-XXXX]   # examples only; not exhaustive
tactics: [execution]            # ATT&CK tactics (enterprise)
preconditions: []
description: >                  # original paraphrase, not copied text
  ...
procedure: []                  # high-level steps for an AUTHORIZED lab; no weaponized payloads
tooling: []                    # tool names + repo + license (see tools/)
detection:
  data_sources: []             # ATT&CK data sources / telemetry
  queries: []                  # Sigma/YARA/Splunk examples (permissive license only)
mitigation: []
worked_example:                # lab-only, reproducible on arcbox
  lab: "containers/<scenario>"
  notes: ""
references: []                 # papers, writeups (link + summary, license noted)
training:
  safe_for_sft: true           # false for link-only/red sources
  topics: [execution, scripting]
```

Rules: `status: link-only` dossiers contain summary + links only and are excluded from SFT export;
`safe_for_sft: false` is a hard gate in the training-data builder. Every dossier links to at least one
defensive artifact (detection or mitigation) — no offense-only entries.

### 3.3 Retrieval interface

Git-native first: `rg`/`grep` over dossiers + a generated `index.jsonl` (one line per dossier: id, title,
tactics, crosswalks, status). Then: a small MCP/CLI server (`sec-kb query --tactic execution --cwe CWE-89`)
over the same files — no separate database to drift. Embeddings (if added) are derived artifacts,
regenerable from dossiers, stored separately, never the source of truth.

## 4. GitHub backup

1. **Private repo** (owner decision pending: org/name, private vs public, license — see program doc
   open questions). Default recommendation: **private** until license/redaction policy is settled;
   dossiers are paraphrase + attribution, corpus-index is pointers only, so a public mirror is feasible later.
2. **GitHub is the backup, not the only copy**: `git push` from a scheduled sync (mirror via
   `git remote` + `git push --mirror` from a local bare clone), plus a second remote (second GitHub
   account/org or a self-hosted git). Enable branch protection on `main`, signed commits, and
   Dependabot/alerts off for a docs repo.
3. **Size discipline**: GitHub hard limit 100 MB/file. Dossiers are text (KBs). Generated STIX/NVD
   snapshots (tens of MB) → either gitignored + regenerated by a fetch script, or Git LFS
   (https://docs.github.com/en/repositories/working-with-files/managing-large-files/collaboration-with-git-large-file-storage).
   Never commit exploit binaries, corpora blobs, or PDFs.
4. **Integrity**: `PROVENANCE.md` ledger + per-source `artifact_sha256` in frontmatter; a CI check
   (`schema` validation + link/license lint) on push; nightly `git fsck` + mirror verification.
5. **Secrets hygiene**: no API keys (NVD etc.) in repo — use GitHub Actions secrets / local `.env`
   (gitignored). Pre-commit secret scan (gitleaks) before any push.
6. **Restore drill**: quarterly `git clone --mirror` restore into a clean directory and run the
   schema/ingest checks; record the drill in PROVENANCE.md.

## 5. Recommended build order (P0)

1. Schema + `PROVENANCE.md` + license ledger (this report as seed).
2. Ingest ATT&CK STIX + GHSA + NVD (green sources) → auto-draft dossiers, human-verify.
3. CWE/CAPEC license confirmation, then bulk ingest; build crosswalks.
4. WSTG (BY-SA) + OWASP Top 10 (paraphrase) dossiers; PTES/OSSTMM/NIST as methodology dossiers (reference/paraphrase).
5. Corpus-index (pointers only) for exploit-db, Metasploit modules, Nuclei, bounty writeups, papers,
   OSS-Fuzz/FuzzBench targets. No code/PDF mirroring.
6. GitHub private repo + mirror + LFS policy + CI schema gate; first restore drill.
7. SFT export gated on `status: verified` + `training.safe_for_sft: true`.

## Sources consulted

MITRE ATT&CK https://attack.mitre.org/ · attack-stix-data + LICENSE.txt https://github.com/mitre-attack/attack-stix-data ·
CWE https://cwe.mitre.org/ · CAPEC https://capec.mitre.org/ · OWASP WSTG https://github.com/OWASP/wstg ·
NIST SP 800-115 https://csrc.nist.gov/publications/detail/sp/800-115/final · NVD https://nvd.nist.gov/ ·
CVE https://www.cve.org/ · GHSA https://github.com/github/advisory-database · exploit-db https://www.exploit-db.com/ ·
Metasploit https://github.com/rapid7/metasploit-framework · Nuclei https://github.com/projectdiscovery/nuclei-templates ·
HackerOne https://www.hackerone.com/hacked · Intigriti https://app.intigriti.com/ · OSS-Fuzz https://github.com/google/oss-fuzz ·
FuzzBench https://github.com/google/fuzzbench · USENIX Security https://www.usenix.org/conferences/usenixsecurity ·
IEEE S&P https://www.ieee-security.org/ · ACM CCS https://www.sigsac.org/ccs/ · Black Hat https://www.blackhat.com/ ·
Awesome-Hacking https://github.com/Hack-with-Github/Awesome-Hacking · GitHub LFS docs
https://docs.github.com/en/repositories/working-with-files/managing-large-files/collaboration-with-git-large-file-storage
