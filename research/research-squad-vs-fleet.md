# Squad vs fleet — attack-bot swarm orchestration (P6)

Date: 2026-12-21. Research only; no repo files edited, no squad created, no
OpenRouter used. Program context:
`Nexusmill/docs/SECURITY_TIGER_TEAM_PROGRAM.md` (P6: roles recon / fuzzer /
exploit dev / reverse engineer / reporter, shared queue, dependencies,
local models only).

## Verdict

**Run the swarm on OpenChamber squad. Keep fleet as the durable scoring /
eval / RSI back-end (P2/P3), not the swarm runtime — unless the unlock work
in §6 is funded.** Squad is the only one of the two that is actually shaped
like a swarm: one queue, dependency-gated claiming, exclusive resources,
per-role models, a shared knowledge store, and lead integration. Fleet is a
mature, heavily gated *sequential* dev pipeline (1790 tests passing at HEAD)
whose parallel layer is a dead Google-era code path and whose default seats
are OpenRouter presets. Its strengths — Postgres checkpoints, resume,
CPU-only scorers, Langfuse, LanceDB — are exactly what the battery/RSI
factory needs, not what a lead-driven attack swarm needs.

Caveat that decides the pilot: squad is new (Pool→Squad rename 2026-12-20),
hard-capped at **8 concurrent workers / 200 tasks**, and restart recovery is
documented for *workflows*, not explicitly for squads. "8+ bots" therefore
means 8 at a time, with extra capacity only from multiple squads or from
fleet — test the kill/restart behaviour in a pilot before committing P6.

## Evidence base

- OpenChamber tool surface, live in this session: `tools.openchamber`
  `squad.create/status/configure/enqueue/knowledge/answer/pause/resume/
  stop/result` (signatures read via Code Mode `search`). `squad.list` → `[]`
  (no squad exists yet to observe).
- `tools.openchamber models.list` (live): local providers are addressable
  as `provider/model` — `basalt/Qwen4-35B-A3B-STQ-3.000bpw-16GB-500x1`
  (5080), `arcbox-b70-llamacpp/muse-glimmer-1.5-128x8` and
  `…-1mx1`, `arcbox-b65-llamacpp/muse-glimmer-1.5-1mx1` — so
  `approvedModels` can be local-only. [verified]
- Docs: https://docs.openchamber.dev/leads/ ,
  https://docs.openchamber.dev/workflows/ ,
  https://docs.openchamber.dev/agent-control-tool/
- Squad implementation doc (upstream, pre-rename name "Pool"):
  https://github.com/openchamber/openchamber/blob/main/packages/web/server/lib/pools/DOCUMENTATION.md
  plus rename commit
  https://github.com/openchamber/openchamber/commit/2d50977427bd9f9f8cb9f4b6f75a73165497c6ea
  ("refactor(squad): rename Pool to Squad where users and agents meet it",
  2026-12-20; storage/fields unchanged).
- Fleet: jCodemunch `local/fleet` (480 files indexed vs 459 tracked —
  healthy), HEAD `85967ef` 2026-12-16, battery "1790 passed / 16 deselected"
  (commit message). Key files read: `fleet/graph.py`, `fleet/cli.py`,
  `fleet/persistence.py`, `fleet/config.py`, `fleet/providers.py`,
  `fleet/personas/__init__.py`, `fleet/observability/{scoring,evaluators}.py`,
  `fleet/memory/lance_store.py`, `agents/{orchestrator,run_store,
  agentcomms,dev_fleet,routing,pytorch_scorer,trajectory_eval,eval_dataset}.py`,
  `docs/HANDOFF_2026-11-10_FLEET_STACK.md` (stale: 533 tests, R6–R9 as
  future work — R6/R7 have since landed; do not cite it for current state).
- LangGraph checkpoint semantics via Context7 `/langchain-ai/langgraph`:
  `interrupt()`/resume requires a checkpointer; PostgresSaver persists
  checkpoint writes/resume payloads. Fleet's `persistence.py` implements
  exactly this.

## Comparison

| Dimension | OpenChamber squad | Fleet |
|---|---|---|
| **Concurrency** | Server claims tasks; **max 8 concurrent workers, max 200 tasks per pool** (pool DOCUMENTATION.md). Per-role `limit` and a squad-wide `limit` in `squad.configure`. One claim owns all its resource reservations; a lost connection never authorizes a second writer (claim fences). | `fleet/graph.py` is a **sequential** persona-handoff chain (conditional edges, no `Send` fan-out). One worker per store (`jobslot` byte lock, "one worker per store"); machine-wide cap `max_concurrent_instances = 4` (`fleet/config.py`). Parallel `Send` fan-out exists only in the dead Google-era `agents/orchestrator.py` / `agents/dev_fleet.py` (3 named teams). |
| **Durability** | `pools` + `pool_facts` in `<dataDir>/openchamber.sqlite`, one SQLite writer, transaction per transition; scheduler wakes on changes/reconnect/failed delivery. Completed pools remain owner-readable. Claim outlives the worker's turn while its background command runs. **Restart recovery explicitly proven only for workflows** (docs.openchamber.dev/workflows) — squad restart behaviour is inferred, not documented: pilot must kill OpenChamber mid-run. | Strongest point. PostgresSaver checkpoints (default; live run *refuses* without `PG_DSN` unless `FLEET_CHECKPOINT=memory`), `interrupt`/`resume` via `fleet resume`, run-cfg files, `agent_runs`/`fleet_runs` JSONB + relational rows in `run_store.py`, agentcomms Postgres transport with in-memory fallback. |
| **Task queue / dependencies** | First-class: `squad.enqueue` tasks `{key, brief, role?, dependsOn?, resources?: exclusiveNames[], acceptance?}`; `blockers` is the only claim rule; `squad.status` reports `waitingFor`; role questions become dependencies; `squad.answer` retries a blocked task; `squad.configure` replaces queued/blocked tasks. | **None.** No dependency queue. Work is one brief per CLI invocation; ordering is the graph's handoff chain. `agentcomms` is pub/sub message transport (`publish_message`/`get_latest_message`), not a queue. Coordination with the work registry happens outside fleet (autoland workitem claim/release). |
| **State / knowledge sharing** | `squad.knowledge`: owner or active worker publishes/searches facts; `pool_facts` unique by pool+trimmed text, first author kept; a new claim includes only complete recent entries within its prompt budget (archive searchable by `query`/`after`/`limit`). Facts commit atomically with the worker's report. | Richer but pull-based: LanceDB memory (`fleet/memory/lance_store.py`, MiniLM embed) built into the graph; `agentcomms` durable handoffs surfaced as a situation block; checkpoint state is per-thread, not shared across concurrent runs. Knowledge is not a first-class shared, searchable-by-text store for a swarm. |
| **Scoring / eval hooks** | None built in. `acceptance` is a declared task field; whether the server enforces it beyond the worker's final JSON report is **unverified** (no doc evidence). Scoring must be bolted on via task briefs / a reviewer role / squad.result evidence. | Real but code-centric: `fleet/observability/scoring.py` CPU-only deterministic scorers (`tests-pass, diff-applies, json-valid, cost, latency`, weighted, Langfuse score push, best-effort); `evaluators.py` Langfuse code evaluators; `trajectory_eval.py` LLM-as-judge (Google, best-effort, degrades gracefully); `pytorch_scorer.py` trains a linear quality scorer on dev-fleet records. Nothing attack-shaped (no exploitability, CWE coverage, severity, dedup). |
| **Lead integration** | Native. Squad is a lead mode ("Keep a squad of three working through this queue"); questions and the final report wake the lead; Overview shows tasks and what holds them up; `lead.team` reports unfinished squads. | None. Standalone CLI (`fleet run/brief/verified/resume/watcher`); no OpenChamber lead/squad bridge. Integration would be a subprocess/MCP shim. |
| **Cost** | $0 inference if `approvedModels` is local-only (verified addressable above); cost is the local GPUs' time. `squad.status` reports spend (usage-read failures → `missing`, lower bound). | Local seats supported — `local:<alias>@<base_url>` OpenAI-compatible, no key by default, $0 by construction, bench-derived 600 s timeout (`fleet/providers.py`, roster file overlay `FLEET_ROSTER_FILE=fleet/roster.json`, 2026-11-29). But **defaults are OpenRouter presets** (`ENGINEERING_ROSTER`/`DEFAULT_ROSTER` in `fleet/config.py`); local is an opt-in file edit, and `budget_usd`/ledger machinery is built around paid calls. |
| **Maturity** | New: renamed 2026-12-20, docs thin (leads page gives one paragraph), no live squad observed in this session. Workflows (its sibling) are better documented and restart-proven. | Mature and adversarially gated (114 `tests/fleet` files, 1790 passing at HEAD, gate-station/remediation/watcher/multi-instance landed since the 2026-11-10 handoff). But it is mature *as a dev pipeline*, not as a swarm. |

## Fit for ~8+ attack bots (B70 8×128k, B65 1M, 5080)

- **Squad maps 1:1 onto the P6 design**: recon → fuzzer → exploit dev →
  reporter as roles with `dependsOn` chains; `resources: ["target-lab"]`
  serializes bots against one live target surface while other work fans
  out; B70's 8 slots ≈ the squad's 8-worker cap (assign B65 1M-context
  roles — e.g. reverse engineering / corpus ingestion — and the 5080 as
  lead/reviewer via `approvedModels`).
- **Fleet does not**: 4-instance cap, sequential handoffs, dev personas
  (chair/architect/builder/tester/reviewer/skeptic/integrator/remediation),
  no dependency queue. Running "8 attack bots" on fleet today means 8
  independent CLI invocations with no shared queue, knowledge, or
  dependency gating — i.e. reimplementing squad badly.
- **Hybrid (recommended)**: squad owns the swarm; squad tasks invoke
  fleet's *scoring* layer (CPU scorers + Langfuse) or the P2 battery
  harness as a tool/check, and results land in `squad.knowledge`. Fleet
  stays the P3 RSI factory's durable loop (checkpointed, scored, gated).

## What it would take to unlock fleet (if chosen instead)

1. **Attack lane**: new personas + craft tools (recon, fuzzer, exploit
   dev, reverse engineer, reporter) replacing/augmenting `PERSONA_SPECS`;
   per-seat family-tailored prompts through the `prompt_texts` pipeline.
2. **Local-only roster by default** for the attack lane: `local:` specs
   for B70 (8 slots × 128k), B65 (1M), 5080; stop shipping OpenRouter
   presets as the default; tune `RequestGate` pacing and the 600 s timeout
   per seat.
3. **Real parallelism**: `Send`-based fan-out in `fleet/graph.py` (or
   distinct-store instances with `max_concurrent_instances` raised and
   slot-contention measured — the handoff's R8 caution still applies) plus
   per-resource locking so bots don't stomp one target.
4. **Dependency queue**: a Postgres-backed claim/lease queue with
   `dependsOn` semantics (agentcomms pub/sub is not a queue) — this is
   squad's core, reimplemented.
5. **Attack scorers**: extend `observability/scoring.py`
   `deterministic_features` with exploitability/CWE coverage/severity/
   dedup verdicts and wire them into P2's improved/worse/no-change gates.
6. **Shared knowledge**: promote LanceDB from graph-local priming to a
   swarm-writable, text-searchable findings store with provenance
   (first-finder, attempt) like `pool_facts`.
7. **Lead bridge**: MCP/CLI contract so a lead can enqueue, watch
   `waitingFor`, and consume results — today there is no bridge at all.
8. **Tests**: attack-lane, >8-concurrency, kill-and-resume, and
   resource-exclusion tests in `tests/fleet` (hermetic, fakes, no paid
   calls — the existing pattern).

This is a multi-week build, not a config change. Squad needs a pilot
only.

## Pilot (before P6 commits)

1. Create one squad: roles recon (B70), fuzzer (B65), reporter (5080);
   `approvedModels` local-only; 8 tasks, one `dependsOn` chain, one
   `resources: ["target-lab"]` pair.
2. Kill/restart OpenChamber mid-run; verify queue, claims and knowledge
   survive (the one unproven durability claim).
3. Check whether `acceptance` failures are enforced or just reported;
   if reported-only, add a reviewer role as the gate.
4. Measure claim latency and knowledge propagation; decide squad count
   for >8 bots (multiple squads sharing `resources` names are
   cross-pool exclusive per the pool doc — verify).

## Sources

- https://docs.openchamber.dev/leads/
- https://docs.openchamber.dev/workflows/
- https://docs.openchamber.dev/agent-control-tool/
- https://github.com/openchamber/openchamber/blob/main/packages/web/server/lib/pools/DOCUMENTATION.md
- https://github.com/openchamber/openchamber/commit/2d50977427bd9f9f8cb9f4b6f75a73165497c6ea
- Fleet repo (local, HEAD `85967ef` 2026-12-16): `fleet/graph.py`,
  `fleet/cli.py`, `fleet/persistence.py`, `fleet/config.py`,
  `fleet/providers.py`, `fleet/personas/__init__.py`,
  `fleet/observability/{scoring,evaluators}.py`,
  `fleet/memory/lance_store.py`, `agents/{orchestrator,run_store,
  agentcomms,dev_fleet,routing}.py`, `fleet/roster.json`,
  `docs/HANDOFF_2026-11-10_FLEET_STACK.md` (stale — see above).
- Context7: LangGraph `/langchain-ai/langgraph` — checkpointing /
  `interrupt` resume semantics.
