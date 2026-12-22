# Crosswalk: ATT&CK <-> CWE <-> CAPEC

**Status (2026-12-22): curated seed, not bulk.** ATT&CK STIX `attack-pattern`
objects carry almost no CWE/CAPEC `external_references` (5 hits in the
2026-12-22 enterprise bundle), so bulk crosswalks cannot be generated from STIX
alone. The table below is hand-curated for high-value techniques; verify each
row against CWE/CAPEC primary pages before flipping a dossier to `verified`.
CWE/CAPEC bulk ingest is gated on license confirmation (research-corpora.md §2:
YELLOW until confirmed). `taxonomy/attack-index.md` lists all 718 ingested IDs.

| ATT&CK | CWE | CAPEC | Basis |
|---|---|---|---|
| T1059.003 Windows Command Shell | CWE-78 | CAPEC-242 | OS command injection pattern |
| T1059.001 PowerShell | CWE-78, CWE-88 | CAPEC-242 | Scripting / command execution |
| T1190 Exploit Public-Facing Application | CWE-79, CWE-89, CWE-918 | CAPEC-152 | Web attack surface |
| T1055 Process Injection | CWE-565, CWE-693 | CAPEC-170 | Privilege/protection bypass |
| T1053 Scheduled Task/Job | CWE-284 | CAPEC-148 | Privilege escalation via config |
| T1078 Valid Accounts | CWE-287, CWE-798 | CAPEC-664 | Trusted relationship abuse |
| T1098 Account Manipulation | CWE-284 | CAPEC-148 | Privilege escalation via config |
| T1027 Obfuscated Files or Information | CWE-116, CWE-693 | CAPEC-21, CAPEC-174 | Data encoding / obfuscation |
| T1566 Phishing | CWE-20, CWE-434 | CAPEC-164, CAPEC-210 | Social engineering |
| T1071 Application Layer Protocol | CWE-319 | CAPEC-176 | Plaintext transmission |
| T1041 Exfiltration Over C2 Channel | CWE-200, CWE-319 | CAPEC-176 | Sensitive data exposure |
| T1485 Data Destruction | CWE-400 | CAPEC-122 | Resource exhaustion / deletion |
| T1486 Data Encrypted for Impact | CWE-400 | CAPEC-122 | Resource exhaustion / deletion |
| T1105 Ingress Tool Transfer | CWE-494 | CAPEC-23 | Malicious code download |
| T1056 Input Capture | CWE-201 | CAPEC-98 | Information gathering |
| T1552 Unsecured Credentials | CWE-200, CWE-798 | CAPEC-98 | Sensitive info exposure |
| T1070 Indicator Removal | CWE-693 | CAPEC-98 | Defence evasion |
| T1095 Non-Application Layer Protocol | CWE-319 | CAPEC-176 | Plaintext transmission |
| T1021 Remote Services | CWE-284 | CAPEC-148 | Privilege escalation via config |
| T1136 Create Account | CWE-284 | CAPEC-148 | Privilege escalation via config |

Method: add a row only with a CWE/CAPEC primary URL in the dossier `references`;
then mirror the IDs into the dossier `crosswalks`. Never infer from title alone.
