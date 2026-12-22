#!/usr/bin/env python3
"""Ingest MITRE ATT&CK Enterprise STIX into draft dossiers.

Usage: python scripts/ingest_attack.py <enterprise-attack.json>
Writes techniques/attack/T*.md (status: draft, safe_for_sft: false) and
taxonomy/attack-index.md. MITRE text is redistributed with attribution
(GREEN tier); human verification flips status/safe_for_sft.
Stdlib + PyYAML only.
"""
import hashlib, json, re, sys
from collections import defaultdict
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
RETRIEVED = "2026-12-22"


def slug(tid):
    return tid.replace(".", "-")


def existing_status(path):
    """Frontmatter status of an existing dossier, or None if absent/unparseable."""
    try:
        head = path.read_text(encoding="utf-8").partition("\n---\n")[0]
        return yaml.safe_load(head[4:] or "{}").get("status")
    except Exception:
        return None


def main():
    if len(sys.argv) != 2:
        print("usage: ingest_attack.py <enterprise-attack.json>", file=sys.stderr); return 2
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    objs = data["objects"]
    by_id = {o["id"]: o for o in objs}
    coa_name = {o["id"]: o.get("name", "") for o in objs if o["type"] == "course-of-action"}
    mitigates = defaultdict(list)
    for r in objs:
        if r["type"] == "relationship" and r.get("relationship_type") == "mitigates":
            mitigates[r["target_ref"]].append(coa_name.get(r["source_ref"], ""))
    out = ROOT / "techniques" / "attack"; out.mkdir(parents=True, exist_ok=True)
    written = set()
    n = 0
    skipped_verified = 0
    for o in objs:
        if o["type"] != "attack-pattern" or o.get("revoked") or o.get("x-mitre-deprecated"):
            continue
        ext = next((r for r in o.get("external_references", []) if r.get("source_name") == "mitre-attack"), None)
        if not ext:
            continue
        tid = ext["external_id"]
        sha = hashlib.sha256(json.dumps(o, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        _TACTIC_MAP = {"stealth": "defense-evasion", "defense-impairment": "defense-evasion"}
        tactics = sorted({_TACTIC_MAP.get(p["phase_name"], p["phase_name"]) for p in o.get("kill_chain_phases", [])})
        refs = [{"title": r.get("source_name", "reference"), "url": r["url"]} for r in o.get("external_references", []) if r.get("url") and r is not ext][:10]
        fm = {
            "id": tid, "kind": "attack", "title": o.get("name", ""), "status": "draft", "version": 1,
            "licence_tier": "green",
            "source": {"name": "MITRE ATT&CK", "url": ext.get("url", "https://attack.mitre.org/"),
                       "license": "MITRE ATT&CK License (royalty-free, attribution required)",
                       "retrieved": RETRIEVED, "artifact_sha256": sha},
            "crosswalks": {"cwe": [], "capec": [], "owasp": [], "wstg": [], "cve_examples": []},
            "tactics": tactics, "platforms": o.get("x_mitre_platforms") or [],
            "preconditions": [], "description": (o.get("description") or "").strip(),
            "procedure": [], "tooling": [],
            "detection": {"data_sources": [], "queries": []},
            "mitigation": sorted(set(m for m in mitigates.get(o["id"], []) if m)),
            "references": refs,
            "training": {"safe_for_sft": False, "topics": tactics},
        }
        body = (f"# {tid} — {o.get('name','')}\n\n> Auto-ingested from MITRE ATT&CK STIX, "
                f"`status: draft` — verify/paraphrase before SFT use.\n\n## Description\n\n{fm['description']}\n\n"
                f"## Detection\n\nTODO (verifier): add data sources / queries.\n\n## Mitigation\n\n"
                + ("\n".join(f"- {m}" for m in fm["mitigation"]) if fm["mitigation"] else "- TODO (verifier): add mitigations.") + "\n")
        dest = out / f"{slug(tid)}.md"
        if dest.exists() and existing_status(dest) != "draft":
            # Fail closed: only refresh files provably still drafts.
            # verified/link-only AND unparseable frontmatter are preserved.
            print(f"ingest: preserving {dest.name} (status not draft)", file=sys.stderr)
            written.add(dest.name)
            skipped_verified += 1
            continue
        dest.write_text("---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=120) + "---\n" + body, encoding="utf-8")
        written.add(f"{slug(tid)}.md")
        n += 1
    # Remove stale dossiers for techniques revoked/deprecated upstream since
    # the last ingest, so the index count stays truthful.
    for p in out.glob("*.md"):
        if p.name not in written and existing_status(p) == "draft":
            p.unlink()
    # taxonomy index: all dossiers on disk grouped by tactic
    rows = []
    preserved_rows = 0
    for p in sorted(out.glob("*.md")):
        try:
            _t = p.read_text(encoding="utf-8")
            fm = yaml.safe_load(_t.partition("\n---\n")[0][4:] or "{}")
            if not isinstance(fm, dict):
                raise ValueError("frontmatter is not a mapping")
        except Exception as e:
            # Preserved non-draft files may be unparseable; never crash the index.
            print(f"ingest: skipping {p.name} in index: {e}", file=sys.stderr)
            continue
        if fm.get("status") != "draft":
            preserved_rows += 1
        rows.append((str(fm.get("id")), str(fm.get("title")), ", ".join(fm.get("tactics") or [])))
    (ROOT / "taxonomy").mkdir(parents=True, exist_ok=True)
    with open(ROOT / "taxonomy" / "attack-index.md", "w", encoding="utf-8") as fh:
        fh.write(f"# ATT&CK Enterprise — ingested dossier index\n\nGenerated by `scripts/ingest_attack.py` from enterprise-attack STIX (retrieved {RETRIEVED}). {len(rows)} dossiers indexed: {len(rows) - preserved_rows} active from this ingest, {preserved_rows} preserved non-draft (human-verified/link-only, may include upstream-revoked). Deprecated/revoked techniques are excluded from new ingest.\n\n| ID | Title | Tactics |\n|---|---|---|\n")
        for r in rows: fh.write(f"| {r[0]} | {r[1]} | {r[2]} |\n")
    print(f"ingested {n} ATT&CK dossiers; preserved {skipped_verified} existing non-draft dossiers"); return 0


if __name__ == "__main__":
    raise SystemExit(main())
