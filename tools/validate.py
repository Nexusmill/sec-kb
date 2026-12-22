#!/usr/bin/env python3
"""Validate every technique dossier frontmatter against techniques/dossier.schema.json.

Enforces the JSON Schema itself (required fields, types, enums, patterns,
minLength, nested required) with a small stdlib subset checker, plus SEC-KB
semantic rules (detection/mitigation, safe_for_sft gate). Stdlib + PyYAML only.

Run: python tools/validate.py [--allow-empty]
Exit 1 on any failure; exit 1 on an empty corpus unless --allow-empty
(tooling-only commits may legitimately stage no dossiers yet).
"""
import argparse, json, re, sys
from urllib.parse import urlparse
from pathlib import Path
try:
    import yaml
except ImportError:
    print("PyYAML required: pip install pyyaml", file=sys.stderr); sys.exit(2)

ROOT = Path(__file__).resolve().parent.parent
TECH = ROOT / "techniques"
SCHEMA = json.loads((TECH / "dossier.schema.json").read_text(encoding="utf-8"))


def _type_ok(v, t):
    if t == "string": return isinstance(v, str)
    if t == "boolean": return isinstance(v, bool)
    if t == "number": return isinstance(v, (int, float)) and not isinstance(v, bool)
    if t == "integer": return isinstance(v, int) and not isinstance(v, bool)
    if t == "array": return isinstance(v, list)
    if t == "object": return isinstance(v, dict)
    return True


def schema_check(value, schema, where, errs):
    """Minimal JSON Schema subset: type/enum/pattern/minLength/required/properties/items/format."""
    t = schema.get("type")
    if t and not _type_ok(value, t):
        errs.append(f"{where}: expected {t}, got {type(value).__name__}")
        return
    if "enum" in schema and value not in schema["enum"]:
        errs.append(f"{where}: {value!r} not in enum {schema['enum']}")
    if isinstance(value, str):
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errs.append(f"{where}: {value!r} fails pattern {schema['pattern']}")
        if "minLength" in schema and len(value) < schema["minLength"]:
            errs.append(f"{where}: shorter than minLength {schema['minLength']}")
        if schema.get("format") == "uri":
            p = urlparse(value)
            if not p.scheme or not p.netloc:
                errs.append(f"{where}: {value!r} is not a valid URI")
    if isinstance(value, dict):
        for k in schema.get("required", []):
            if k not in value:
                errs.append(f"{where}.{k}: missing required field")
        for k, sub in schema.get("properties", {}).items():
            if k in value:
                schema_check(value[k], sub, f"{where}.{k}", errs)
        if schema.get("additionalProperties") is False:
            for k in value:
                if k not in schema.get("properties", {}):
                    errs.append(f"{where}.{k}: additional property not allowed")
    if isinstance(value, list) and "items" in schema:
        for i, item in enumerate(value):
            schema_check(item, schema["items"], f"{where}[{i}]", errs)


def check(path, text):
    errs = []
    if not text.startswith("---\n"):
        return ["missing YAML frontmatter"]
    try:
        head, sep, _rest = text.partition("\n---\n")
        if not sep: return ["unterminated frontmatter"]
        fm = yaml.safe_load(head[4:])
    except Exception as e:
        return [f"frontmatter parse error: {e}"]
    if not isinstance(fm, dict):
        return ["frontmatter is not a mapping"]
    schema_check(fm, SCHEMA, "frontmatter", errs)
    # Semantic rules the schema cannot express.
    if isinstance(fm.get("description"), str) and len(fm["description"]) < 20:
        errs.append("description < 20 chars")
    src = fm.get("source") or {}
    if isinstance(src, dict) and src.get("artifact_sha256") \
            and not re.fullmatch(r"[0-9a-f]{64}", str(src["artifact_sha256"])):
        errs.append("source.artifact_sha256 not 64-hex")
    if fm.get("status") != "draft":  # drafts carry explicit TODOs until human-verified
        det = fm.get("detection")
        if not isinstance(det, dict): det = {}  # schema_check already flagged the type error
        if not det.get("data_sources") and not det.get("queries") and not fm.get("mitigation"):
            errs.append("no detection and no mitigation (offense-only dossier)")
    if fm.get("status") == "verified" and not fm.get("mitigation"):
        errs.append("verified dossier has empty mitigation")
    if fm.get("status") in ("draft", "link-only") and (fm.get("training") or {}).get("safe_for_sft"):
        errs.append("draft/link-only dossier must have training.safe_for_sft: false")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--allow-empty", action="store_true",
                    help="exit 0 when no dossiers found (tooling-only trees)")
    args = ap.parse_args()
    bad = 0; total = 0
    for p in sorted(TECH.rglob("*.md")):
        if p.name in {"SCHEMA.md", "README.md"}:
            continue
        total += 1
        errs = check(p, p.read_text(encoding="utf-8"))
        if errs:
            bad += 1
            print(f"FAIL {p.relative_to(ROOT)}")
            for e in errs: print(f"  - {e}")
    print(f"validated {total} dossiers, {bad} failing")
    if bad: return 1
    if total == 0 and not args.allow_empty:
        print("no dossiers found (use --allow-empty for tooling-only trees)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
