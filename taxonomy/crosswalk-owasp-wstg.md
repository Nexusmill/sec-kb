# Crosswalk: OWASP Top 10 (2021) <-> OWASP WSTG

OWASP Top 10 is YELLOW (paraphrase + link; edition-dependent). WSTG is GREEN
(CC BY-SA 4.0 — keep the SA chain if redistributed). This is a category-level
map, not a 1:1 test mapping; dossier-level WSTG IDs live in `techniques/web/`.

| OWASP Top 10 (2021) | WSTG categories (current) | Example dossier |
|---|---|---|
| A01 Broken Access Control | Authorization (ATHZ) | `techniques/web/WSTG-ATHZ-01.md` |
| A02 Cryptographic Failures | Cryptography (CRYP) | — |
| A03 Injection | Input Handling (INPV) | `techniques/web/WSTG-INPV-05.md` (SQLi), `WSTG-INPV-01.md` (XSS) |
| A04 Insecure Design | (threat modelling; no single WSTG category) | — |
| A05 Security Misconfiguration | Configuration & Deployment Management (CONF) | — |
| A06 Vulnerable and Outdated Components | Configuration (CONF) | — |
| A07 Identification and Authentication Failures | Identity & Authentication (IDNT) | — |
| A08 Software and Data Integrity Failures | Error Handling / Client-Side (ERRS, CLNT) | — |
| A09 Security Logging and Monitoring Failures | (logging; WSTG coverage partial) | — |
| A10 SSRF | Input Handling (INPV) | — |

Sources: https://owasp.org/Top10/2021/ · https://wstg.owasp.org/latest/
