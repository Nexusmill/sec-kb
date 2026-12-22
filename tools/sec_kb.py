#!/usr/bin/env python3
"""sec-kb CLI: search dossiers over the files. PyYAML required, no database.

Usage:
  python tools/sec_kb.py search --tactic execution --cwe CWE-89 --json
  python tools/sec_kb.py search sql injection
  python tools/sec_kb.py show T1059.001
  python tools/sec_kb.py --build-index
"""
import argparse, json, re, sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("sec_kb.py: PyYAML is required (pip install PyYAML)", file=sys.stderr)
    sys.exit(2)

ROOT = Path(__file__).resolve().parent.parent
TECH = ROOT / "techniques"


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return {}, text
    head, sep, rest = text.partition("\n---\n")
    if not sep: return {}, text
    return yaml.safe_load(head[4:]), rest.lstrip("\n")


def load_dossiers():
    out = []
    for p in sorted(TECH.rglob("*.md")):
        if p.name in {"SCHEMA.md", "README.md"}:
            continue
        try:
            fm, body = parse_frontmatter(p.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"sec_kb.py: skipping unparseable {p.relative_to(ROOT)}: {e}", file=sys.stderr)
            continue
        if isinstance(fm, dict) and "id" in fm:
            out.append((p, fm, body))
    return out


def matches(fm, body, args):
    if args.id and fm.get("id") != args.id:
        return False
    if args.status and fm.get("status") != args.status:
        return False
    if args.safe_for_sft and not (fm.get("training") or {}).get("safe_for_sft"):
        return False
    if args.tactic and args.tactic.lower() not in [t.lower() for t in fm.get("tactics") or []]:
        return False
    cw = fm.get("crosswalks") or {}
    if args.cwe and args.cwe.upper() not in [c.upper() for c in cw.get("cwe") or []]:
        return False
    if args.capec and args.capec.upper() not in [c.upper() for c in cw.get("capec") or []]:
        return False
    if args.owasp and args.owasp.upper() not in [c.upper() for c in cw.get("owasp") or []]:
        return False
    if args.query:
        hay = (str(fm.get("title", "")) + " " + str(fm.get("id", "")) + " " + str(fm.get("description", "")) + " " + body).lower()
        if not all(tok.lower() in hay for tok in args.query):  # plain substring; re.escape would break "CWE-89"/"T1059.001"
            return False
    return True


def main(argv=None):
    ap = argparse.ArgumentParser(prog="sec-kb")
    ap.add_argument("--build-index", action="store_true", help="regenerate techniques/index.jsonl and exit")
    sub = ap.add_subparsers(dest="cmd")
    s = sub.add_parser("search"); s.add_argument("query", nargs="*")
    s.add_argument("--tactic"); s.add_argument("--cwe"); s.add_argument("--capec")
    s.add_argument("--owasp"); s.add_argument("--id"); s.add_argument("--status")
    s.add_argument("--safe-for-sft", action="store_true"); s.add_argument("--json", action="store_true")
    def _limit(v):
        n = int(v)
        if n < 0: raise argparse.ArgumentTypeError("--limit must be >= 0")
        return n
    s.add_argument("--limit", type=_limit, default=20)
    sh = sub.add_parser("show"); sh.add_argument("id")
    args = ap.parse_args(argv)
    if args.build_index:
        rows = []
        for p, fm, _ in load_dossiers():
            rows.append({"id": fm.get("id"), "title": fm.get("title"), "kind": fm.get("kind"),
                         "status": fm.get("status"), "tactics": fm.get("tactics") or [],
                         "crosswalks": fm.get("crosswalks") or {},
                         "safe_for_sft": bool((fm.get("training") or {}).get("safe_for_sft")),
                         "path": str(p.relative_to(ROOT))})
        (TECH / "index.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        print(f"index: {len(rows)} dossiers -> techniques/index.jsonl"); return 0
    if args.cmd == "show":
        for p, fm, body in load_dossiers():
            if fm.get("id") == args.id:
                print(p.read_text(encoding="utf-8")); return 0
        print(f"no dossier with id {args.id}", file=sys.stderr); return 1
    if args.cmd == "search":
        hits = [(p, fm) for p, fm, body in load_dossiers() if matches(fm, body, args)][:args.limit]
        if args.json:
            print(json.dumps([{"id": fm.get("id"), "title": fm.get("title"), "status": fm.get("status"),
                               "tactics": fm.get("tactics") or [], "path": str(p.relative_to(ROOT))} for p, fm in hits], indent=2))
        else:
            for p, fm in hits:
                print(f"{fm.get('id')}\t{fm.get('status')}\t{fm.get('title')}\t{p.relative_to(ROOT)}")
            print(f"{len(hits)} hit(s)", file=sys.stderr)
        return 0
    ap.print_help(); return 2


if __name__ == "__main__":
    raise SystemExit(main())
