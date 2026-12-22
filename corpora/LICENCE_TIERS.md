# Licence tiers — ingest policy (P0)

Source: research-corpora.md §2 (2026-12-21). This is research, not legal
advice; verify any source before bulk ingestion, especially YELLOW items.

## GREEN — bulk-ingest, train on, redistribute with attribution
MITRE ATT&CK STIX (custom MITRE license, commercial OK + attribution) ·
GHSA (CC BY 4.0) · NVD/CVE metadata (public domain / attribution) ·
NIST SP 800-115 (public domain) · OSS-Fuzz & FuzzBench (Apache-2.0) ·
Nuclei templates (MIT — verify per template) · WSTG (CC BY-SA 4.0 — keep
the SA chain if redistributed) · open-proceedings papers (USENIX, NDSS,
arXiv) and per-post CC/Apache research.

## YELLOW — paraphrase/summarise + link, short attributed excerpts only
OWASP Top 10 (edition-dependent) · CWE/CAPEC (until license confirmed) ·
HackerOne/Intigriti writeups · paywalled IEEE S&P / ACM CCS papers ·
HackTricks (BY-SA).

## RED — do not bulk-ingest, do not redistribute
exploit-db & Metasploit module code (no open license / GPL / per-module
restrictions) · ad-hoc GitHub PoC repos (unlicensed, malware risk) ·
PTES/OSSTMM verbatim text (unclear license) · paywalled PDFs.

## Ethical guardrails regardless of license
1. Authorised testing only; verified and link-only dossiers carry detection
   or mitigation (at least one, enforced by `tools/validate.py`); drafts carry
   explicit TODOs and stay `safe_for_sft: false` until human-verified.
2. No live-target data: no unredacted reports with credentials, PII, or
   third-party infrastructure details.
3. Provenance first: source, license, retrieval date, artifact hash in
   every dossier; unverified GREEN ingests are written as `status: draft`
   (`safe_for_sft: false`), while unverified YELLOW sources stay
   `status: link-only` (summary + links only, per `techniques/SCHEMA.md`).
4. Exploit *code* stays out of this public repo by default; detection +
   description + lab reproduction instructions only.
5. Trademarks: ATT&CK(R), CVE(R), CWE/CAPEC(TM) are MITRE trademarks —
   cite, don't rebrand.
