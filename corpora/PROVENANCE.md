# PROVENANCE ledger

Source/license/retrieval record for everything ingested into SEC-KB.
STIX-ingested dossiers carry `source.artifact_sha256` in frontmatter (sha256 of the canonicalized STIX object). Hand-written exemplars are paraphrases with no source artifact to hash, so they carry only source `name`/`url`/`license`/`retrieved` (the field is optional in the schema).

| Date | Artifact | Source | Licence tier | Ingested as |
|---|---|---|---|---|
| 2026-12-22 | enterprise-attack STIX bundle (55,277,605 bytes, raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json) | MITRE ATT&CK | GREEN (MITRE license, attribution) | 718 `techniques/attack/*.md` dossiers, `status: draft`, `safe_for_sft: false`; `taxonomy/attack-index.md` |
| 2026-12-22 | WSTG INPV-05, INPV-01, ATHZ-01 (paraphrased) | OWASP WSTG | GREEN (CC BY-SA 4.0) | 3 `techniques/web/*.md` exemplars, `verified` |
| 2026-12-22 | SWC-107, SWC-105 (paraphrased) | SWC Registry | YELLOW (CC BY-SA 4.0, paraphrased) | 2 `techniques/smart-contract/*.md` exemplars, `verified` |
| 2026-12-22 | Roles/tools/curriculum/thesis content | research-tigerteam.md (2026-12-21) | Internal research synthesis | `roles/`, `tools/`, `curriculum/`, `thesis/` |

## Rules
- Deprecated/revoked ATT&CK objects (149 in this bundle) are excluded.
- Re-ingest: `python scripts/ingest_attack.py <enterprise-attack.json>`
  then `python tools/validate.py` and `python tools/sec_kb.py --build-index`.
- Generated STIX snapshots are scratch (`junk/`, gitignored), never committed.
- Restore drill (quarterly): `git clone --mirror` into a clean directory
  and re-run the schema/ingest checks; record the drill here.
