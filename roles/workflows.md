# Workflows binding the roles

Source: research-tigerteam.md §2. PTES phases are corroborated secondarily
(pentest-standard.org direct fetch failed 2026-12-21 — re-verify against the
official PDF before citing as ground truth). OSSTMM v4 needs the official
ISECOM download before canonising phase names.

## PTES — seven sections
1. Pre-engagement Interactions · 2. Intelligence Gathering · 3. Threat Modelling
· 4. Vulnerability Analysis · 5. Exploitation · 6. Post-Exploitation · 7. Reporting
Source: https://pentest-standard.org/

## OSSTMM (ISECOM)
Rules-of-engagement-centric, measurement-oriented. Tests five channels:
people, technology, physical, procedural, trust.
Source: https://isecom.org/osstmm.html

## MITRE ATT&CK
Adversary-behaviour knowledge base: tactics x techniques/sub-techniques;
Enterprise / Mobile / ICS. Use for scoping, coverage, reporting.
Source: https://attack.mitre.org/

## OWASP WSTG
Information Gathering -> Configuration -> Identity & Authentication ->
Authorization -> Session Management -> Input Handling -> Error Handling ->
Cryptography -> Business Logic -> Client-Side (+ API testing).
Source: https://wstg.owasp.org/latest/ · repo https://github.com/OWASP/wstg/

## Bug-bounty methodology
Scope/safe-harbour check -> passive recon -> asset enumeration ->
hypothesis-driven manual testing -> validate impact -> report with
reproduction, CVSS, remediation. Platforms: HackerOne, Bugcrowd, Immunefi.

## NIST SP 800-115
Technical Guide to Information Security Testing and Assessment:
planning, discovery, attack, reporting, post-engagement; ROE template.
GREEN (public domain). Source:
https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-115.pdf
