# Process review — P0 tooling arc (3 BLOCK rounds, escalation valve)

Date: 2026-12-22. Written by the arc's author as a diagnosis for the gate;
the gate injects this text as context and must verify its claims against the
bytes — it is not an independent review and makes no verdict recommendation.
Arc (`.adversary/escalation.json`, arc `3ca16eae87fa745b`, rounds=3,
escalated=true):

- `scripts/ingest_attack.py`
- `techniques/dossier.schema.json`
- `tools/mcp_server.py`
- `tools/sec_kb.py`
- `tools/validate.py`

## Evidence scope (read first)

Every probe result below was gathered against the author's local worktree,
which contains 723 dossiers on disk. The staged tranche-1 tree contains NO
dossiers — they land in tranches 2–8, reviewed separately. None of the probe
results is therefore reproducible from this commit alone; they are recorded
here so they can be re-run after the corpus lands. On the staged tranche-1
tree alone, `tools/validate.py` correctly reports `no dossiers found` and
exits 1, which is why the CI workflow ships in tranche 8 with the corpus.

Tranche 1 stages only files whose claims are true of the staged tree.
Deferred to tranche 8: `corpora/PROVENANCE.md`, `corpora/corpus-index.md`,
`taxonomy/attack-index.md`, `taxonomy/attack-tactics.md`,
`taxonomy/crosswalk-attack-cwe-capec.md`, `taxonomy/crosswalk-owasp-wstg.md`,
`taxonomy/cwe-index.md` and `.github/workflows/validate.yml` (CI validates
strictly, no `--allow-empty`; that flag is local-only).

## Method

Per-file, context-first: each gate artifact was read in full; each fix was
verified by running the tool against the worktree corpus before the next
round. Findings that survived verification are fixed below; findings
rejected as design-intent are recorded with the reason.

## Per-file dispositions

### `scripts/ingest_attack.py`
- Round 1: legacy STIX tactic names `stealth` / `defense-impairment` leaked
  into dossiers. Fixed: tactic map normalises both to `defense-evasion`.
  Worktree check: all 718 dossiers carry only the canonical 14 tactics.
- Round 3 (LOW): writer uses `slug(tid) = tid.replace(".", "-")`, so files
  are `T1059-001.md` while `SCHEMA.md` documented `T<NNNN>[.<NNN>].md`.
  Fixed in the doc (not the writer — hyphenated filenames are the shipped
  convention): `SCHEMA.md` now reads `T<NNNN>[-<NNN>].md`, dots hyphenated
  in filenames, dotted in the `id` field.
- `x_mitre_platforms` key typo fixed round 1; worktree re-check: 0
  platformless attack dossiers.

### `techniques/dossier.schema.json`
- Round 1: no tactic enum. Fixed: canonical 14-tactic enum added to the
  schema; `tools/validate.py` enforces it. Ingest itself carries only a
  two-entry alias map (`stealth`/`defense-impairment` → `defense-evasion`);
  any other tactic passes through to validation, which catches it.
- Round 2: validator did not read the schema. Fixed in `tools/validate.py`
  (see below) — the schema is now the single source of truth.

### `tools/mcp_server.py`
- Round 1: `--` separator placed before flags; bare exception swallow.
  Fixed: flags built before `--`; JSON-RPC errors returned, not swallowed.
- Round 2: parameter guards added.
- Round 4 (anchored): `tools/call` with a non-string `query` (e.g.
  `["a","b"]`) raised `AttributeError` inside the handler; `main()`'s
  `except Exception: continue` dropped the reply and the client hung.
  Fixed: parameter type validation returns JSON-RPC `-32602`; the exception
  handler now returns `-32603` instead of `continue`. Worktree probes:
  `{"query":["a","b"]}` → `-32602`; `{"limit":"2"}` → `-32602`;
  `{"query":"injection","tactic":"execution","limit":2}` → results.
- Round 6 (LOW): `{"limit": null}` passed the type guard and produced
  `--limit None` (argparse exit 2 returned as text content). Fixed: `None`
  limit normalises to the default 20. Worktree probe: `limit: null` → results.
- Round 8 (MEDIUM): a valid-JSON non-object line (`5`, `[]`, `"x"`) made
  `handle()` raise `AttributeError`, and the `except` handler then called
  `msg.get("id")` on the same non-dict, killing the server. Fixed: non-dict
  messages are rejected before dispatch with JSON-RPC `-32600`. Worktree
  probe: `5`, `[]`, `"x"` and a bad-JSON line each get `-32600`; a valid
  `tools/call` and `initialize` afterwards still answer; exit 0.
- Round 9 (LOW): flag values starting with `-` (e.g. `{"tactic": "-x"}`)
  reached argparse as flags, producing an argparse error returned as text.
  Fixed: such flag values are rejected with `-32602`, as are negative
  `limit` values. Worktree probes: both return `-32602`; a valid call
  still returns results.

### `scripts/ingest_attack.py` (round 9)
- (LOW) The `taxonomy/attack-index.md` write assumed `taxonomy/` existed;
  on a fresh tree it raised `FileNotFoundError` after the dossiers were
  written. Fixed: `mkdir(parents=True, exist_ok=True)` before the write.

### `tools/sec_kb.py` (round 9)
- (LOW) Negative `--limit` used Python slice semantics (`[:-1]` drops the
  last hit) instead of erroring. Fixed: `_limit` type validator rejects
  negative values (argparse exit 2). Worktree probes: `--limit -1` → exit 2;
  `--limit 0` → 0 hits; `--limit 2` → 2 hits.

### `tools/sec_kb.py`
- Round 3 (MEDIUM): `matches()` applied `re.escape` to a plain substring
  test, so `CWE-89` became `CWE\-89` and `T1059.001` never matched the
  haystack — silent false negatives for the KB's own identifier syntax.
  Fixed: plain substring (`tok.lower() in hay`). Worktree probes:
  `search T1059.001` → 1 hit (`T1059-001.md`); `search --tactic execution
  --limit 2` → 2 hits. (`search CWE-89` free-text returning 0 is correct
  data, not the bug: `CWE-89` lives in frontmatter `crosswalks`, which the
  haystack excludes by design; `search --cwe CWE-89` → 1 hit, the verified
  `WSTG-INPV-05` exemplar.)
- Round 6 (LOW): without PyYAML, `parse_frontmatter` returned `{}` for every
  dossier and `search` returned zero hits with exit 0; `load_dossiers`
  swallowed parse errors silently. Fixed: missing PyYAML exits 2 with a
  clear message (as `validate.py` already did); unparseable dossiers warn
  to stderr. Worktree probes: normal search hits; yaml-blocked run → exit 2.

### `tools/validate.py`
- Round 1: tactic enum + empty-corpus exit-1 behaviour. Fixed.
- Round 2: validator was hand-rolled and drifted from the schema. Rewritten
  to enforce `techniques/dossier.schema.json` generically (subset checker:
  type/enum/pattern/minLength/required/properties/items/
  additionalProperties) plus `--allow-empty`. Worktree probe: a
  bad-dossier probe (pattern/version/tactic enum) is caught; strict run
  over the worktree corpus: `validated 723 dossiers, 0 failing`, exit 0.
- Round 3 (LOW): `SCHEMA.md` said "every dossier needs detection or
  mitigation" but the validator enforces it only for non-drafts, and ingest
  emits empty `detection` / possibly-empty `mitigation` for drafts.
  Disposition: design-intent, now documented. Drafts carry explicit TODOs
  and `training.safe_for_sft: false` (the hard SFT gate), so empty
  detection/mitigation on drafts cannot leak into training data. `SCHEMA.md`
  now qualifies the rule: verified/link-only dossiers need detection or
  mitigation; drafts carry explicit TODOs and stay `safe_for_sft: false`.
- Round 6 (LOW): a non-dict `detection` (e.g. a list) raised `AttributeError`
  after `schema_check` had already recorded the type error. Fixed:
  non-dict detection degrades to `{}` for the semantic check. Worktree
  probe: malformed dossier returns the clean type-error line, no traceback.

## Cross-file consistency (checked, not asserted by the probes above)

- The 14-tactic enum lives only in `techniques/dossier.schema.json`;
  `tools/validate.py` enforces it by reading the schema at runtime,
  `scripts/ingest_attack.py` normalises the two legacy STIX names via a
  two-entry alias map, and `taxonomy/attack-tactics.md` (deferred to
  tranche 8) documents the same 14 tactics in the final tree.
- Dossier field names identical in schema, ingest writer, `sec_kb.py`
  filters (`--tactic/--cwe/--capec/--owasp/--id/--status/--safe-for-sft`)
  and `SCHEMA.md`.
- `validate.py` reads `dossier.schema.json` at runtime; there is no second
  hand-maintained rule set left to drift.

### `tools/validate.py` (round 12)
- (LOW) The schema declares `"format": "uri"` on `source.url` but the
  subset checker ignored `format`, so a malformed URL passed validation.
  Fixed: `format: uri` is enforced via `urllib.parse.urlparse`
  (scheme + netloc required). Worktree probes: `"not a uri"` →
  `is not a valid URI`; `https://example.com/x` → no error; full corpus
  still `validated 723 dossiers, 0 failing`.

### `tools/mcp_server.py` (round 12)
- (LOW) A non-zero child exit from `sec_kb.py` was returned as a
  successful `result` with the error text as content. Fixed: non-zero
  exit returns `result.isError: true` with the stderr text. Worktree
  probe: valid `tools/call` still returns results, exit 0.

### `scripts/ingest_attack.py` (round 13)
- (LOW) The writer never deleted old output, so a technique revoked or
  deprecated upstream kept a stale dossier on a re-ingest, and the
  generated index's "active ... deprecated/revoked excluded" count went
  false. Fixed: the ingest tracks written filenames and unlinks any
  `techniques/attack/*.md` not written in this run before building the
  index. Verified: py_compile OK, `validate.py` still 723/723, and the
  deletion block simulated on a temp dir keeps only written files.

### `scripts/ingest_attack.py` (round 14)
- (MEDIUM) Re-ingest unconditionally overwrote every dossier, silently
  clobbering human verification work (verified status, paraphrased
  description) and reverting it to draft. Fixed: `existing_status()`
  reads the current frontmatter; files already `verified`/`link-only`
  are skipped (counted and reported in the final line), and the
  stale-cleanup step likewise preserves non-draft files. Worktree
  probes: status detection returns verified/draft/None correctly for
  verified, draft, unparseable, and missing files; `validate.py`
  still 723/723.

### `scripts/ingest_attack.py` (round 15)
- (MEDIUM) The round-14 guard treated `existing_status() == None`
  (unparseable frontmatter) as safe to overwrite/delete, so a verified
  dossier with a YAML typo would still be clobbered. Fixed fail-closed:
  the write loop refreshes only files provably `status: draft` (or new
  files); any existing file whose status is not draft — including
  unparseable — is preserved with a stderr warning and counted. The
  stale-cleanup step likewise deletes only provably-draft files.
  Worktree probes: verified → PRESERVE, draft → WRITE, broken YAML →
  PRESERVE, no-frontmatter → PRESERVE, missing → WRITE.

### `scripts/ingest_attack.py` (round 16)
- (MEDIUM) The taxonomy index build parsed every `techniques/attack/*.md`
  with a bare `yaml.safe_load` — after round 15, preserved unparseable
  files stay on disk, so a YAML typo or missing frontmatter crashed the
  run after writes, leaving a stale index and no success line. Fixed:
  the index loop wraps parsing in try/except, requires a dict
  frontmatter, and skips bad files with a stderr warning. Worktree
  probe (exact block simulated on a temp dir): 1 good dossier indexed,
  broken-YAML, frontmatter-less, and string-frontmatter files skipped
  with warnings, no traceback.

### `scripts/ingest_attack.py` (round 17)
- (LOW) The index header claimed all counted dossiers were "active ...
  deprecated/revoked excluded", but preserved non-draft files (e.g. a
  verified dossier later revoked upstream) were counted too. Fixed:
  the index loop counts preserved (non-draft) rows separately and the
  header now reads "{total} dossiers indexed: {active} active from
  this ingest, {preserved} preserved non-draft (human-verified/
  link-only, may include upstream-revoked). Deprecated/revoked
  techniques are excluded from new ingest." Worktree probe: draft +
  verified fixtures → total 2, active 1, preserved 1.

## Residual risks (accepted, recorded for the reviewer)

1. Draft dossiers are schema-valid but human-unverified by design; the
   `status: draft` + `safe_for_sft: false` pair is the control. The
   draft→verified paraphrase pass is P1 work, not part of this arc.
2. CWE/CAPEC crosswalks in drafts are seed-only (STIX carries only 5 CWE
   refs); bulk CWE/CAPEC ingest is pending licence confirmation (YELLOW tier).
3. `--allow-empty` remains available locally for empty-tree smoke tests; CI
   does not use it.
4. Probe results in this document describe the worktree corpus, not the
   staged tranche-1 tree (see Evidence scope). Re-running them requires
   tranches 2–8 to land first.
