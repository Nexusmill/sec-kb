# Haskell for Polymorphic Security Libraries — Research Report

**Topic:** Build security libraries and tools in Haskell — polymorphic "skeleton key"
libraries installable on any machine/OS and usable by any agent.
**Date:** 2026-12-21 · **Method:** Context7 (GHCup), Exa, web search, Hackage/GitHub
indexing. No code was built; no repo files were edited. Absence of a result is
reported as *not found*, not as proof of non-existence.

---

## 1. Bottom line (honest verdict)

Haskell is **strong for the defensive / verification half** of a security program —
parsers, protocol fuzzing, property-based testing, crypto primitives, typed
network code — and **weak-to-absent for the offensive half** (scanners, exploit
frameworks, payload generation, C2, post-exploitation). No Haskell equivalent of
nmap, nuclei, sqlmap, or Metasploit was found. What exists is mostly *building
blocks* (Hackage libraries), one research-grade coverage-guided fuzzer path
(ghc-libfuzzer), and a mature property-testing ecosystem.

A polymorphic "skeleton key" library in Haskell is therefore **feasible as a
typed technique-runner + parser/fuzzer/cryptographic toolkit with a JSON/MCP
front door**, built mostly on reused Hackage libraries. The *technique catalog*
itself (what to probe, what payloads mean, what a finding is) would have to be
built from scratch — Haskell supplies safety/typing, not security-domain
knowledge. Cross-platform *native* builds are the hardest engineering problem,
not the Haskell code. Do not frame this as "Haskell replaces Python/Go for
offensive tooling"; frame it as: Haskell is right where a wrong byte, a parser
differential, or an unchecked input is the vulnerability itself.

---

## 2. What Haskell security tooling actually exists

### 2.1 Parsers and binary/protocol parsing — REUSE, Haskell's home turf

| Library | Role | Evidence |
|---|---|---|
| **megaparsec** | Monadic parser combinators; modern Parsec successor, error-rich, binary-capable | https://hackage.haskell.org/package/megaparsec |
| **attoparsec** | Fast streaming/byte parsing; pairs with conduit sinks | via megaparsec comparison page, https://hackage.haskell.org/package/megaparsec |
| **binary** (`Data.Binary.Get`/`Put`) | Binary encode/decode; `binary-ext` adds strong-typed errors | https://hackage.haskell.org/package/binary-ext |
| **conduit / conduit-extra** | Streaming pipelines; `Data.Conduit.Attoparsec` sinks | https://hackage.haskell.org/package/conduit-extra/docs/Data-Conduit-Attoparsec.html |
| **aeson** | JSON encode/decode with derived `FromJSON`/`ToJSON` | https://hackage.haskell.org/package/aeson · https://williamyaoh.com/posts/2019-10-19-a-chesheet-to-json-handling.html |

Parser differentials are a classic vuln class; a total, typed parser makes
"crash on malformed input" structurally harder. Strongest reuse case.

### 2.2 Property-based testing — REUSE, mature

- **QuickCheck** — generates Haskell *values*, shrinks counterexamples.
  https://hackage.haskell.org/package/QuickCheck
- **Hedgehog** — integrated shrinking, stateful/monadic properties; designed
  to fix QuickCheck's shrinking weaknesses.
  https://github.com/hedgehogqa/haskell-hedgehog · https://hackage.haskell.org/package/hedgehog

Use for round-trip properties (`decode . encode == id`), parser-vs-reference
differentials, protocol state-machine models. Both are black-box: Tweag notes
black-box fuzzing cannot find magic-string / deep magic-byte bugs without
coverage feedback (§2.3).

### 2.3 Coverage-guided fuzzing — PARTIAL, research-grade

- **ghc-libfuzzer** (Tweag, 2023): GHC with coverage instrumentation feeding
  libFuzzer. Only coverage-guided path found.
  https://www.tweag.io/blog/2023-06-15-ghc-libfuzzer/
  - Requires a specially-instrumented GHC — not a `cabal install`.
  - libFuzzer-style (LLVM coverage), **not** AFL++ QEMU/FRIDA modes.
- **AFL / honggfuzz bindings: NOT FOUND.** Targeted Hackage search returned
  no results. Treat AFL/honggfuzz integration as *unbuilt* unless a fresh
  search proves otherwise. Property-based testing is the pragmatic
  substitute today; coverage-guided is a second phase needing a custom GHC.

### 2.4 Networking, HTTP, TLS — REUSE with caveats

| Library | Role | Evidence |
|---|---|---|
| **network** (`Network.Socket`) | Low-level sockets; "entire C socket API exposed" | https://downloads.haskell.org/~ghc/6.8.3/docs/html/libraries/network/Network-Socket.html |
| **network-simple** | TCP socket patterns (UDP/Unix incomplete) | https://hackage.haskell.org/package/network-simple |
| **http-client / http-conduit** | HTTP client, TLS via separate backend | Hackage / distro packaging |
| **tls** | *Native* Haskell TLS/SSL implementation (not OpenSSL binding) | via warp-tls / http-conduit: https://hackage.haskell.org/package/warp-tls-1.3.0 |
| **warp / wai** | HTTP/1.0–1.1 and HTTP/2 server; warp-tls for TLS | https://hackage.haskell.org/package/warp-3.1.3 |

Caveats: native `tls` avoids C-library drift but is a smaller, less-audited
surface than OpenSSL/BoringSSL. Raw packet work is Linux-centric:
`network-packet-linux` (AF_PACKET) is Linux-only by construction —
https://github.com/rolsdorph/network-packet-linux. No libpcap wrapper of note
found; Windows/macOS raw capture is a gap. **No nmap-style scanner,
service-detection, or vuln-script engine found in Haskell.** A scanner would
be built on `network` + `tls` + parsers — a build, not a reuse.

### 2.5 Cryptography — REUSE primitives, BUILD the protocols

- **cryptonite** — "low-level set of cryptographic primitives"; warns users
  not to use it directly if unsure. https://github.com/haskell-crypto/cryptonite
- **crypton** — newer "cryptographic kitchen sink" successor.
  https://hackage-content.haskell.org/package/crypton-2.1.2
- **sodium** — libsodium bindings (FFI; inherits libsodium platform issues).

Primitives are solid; high-level authenticated encryption / key management /
protocol code thins out. The Discourse thread "Recommended high-level
cryptography library?" confirms this community-recognised gap:
https://discourse.haskell.org/t/recommended-high-level-cryptography-library/4997
Rule: reuse primitives, build (and property-test) the composition. Never
hand-roll primitives.

### 2.6 Type system / safety properties — the actual moat

- **Safe Haskell** — confines untrusted code; purity/no-FFI/no-IO boundaries.
  https://www.microsoft.com/en-us/research/publication/safe-haskell/
- Type-driven information-flow / capability work exists in research form
  ("A Library for Light-Weight Information-Flow Security in Haskell";
  capability-based flow control) — research prototypes, not production
  Hackage libraries. Do not plan on them off the shelf.
- Hackage itself uses signed, key-based package security (**hackage-security**)
  — supply-chain signing for *consuming* Haskell, not a library you ship.

---

## 3. Toolchain for cross-platform builds — the hard part

### 3.1 Baseline: GHCup + cabal

GHCup is the cross-platform installer (GHC, cabal-install, stack, HLS) for
Linux, macOS, FreeBSD, and Windows (PowerShell bootstrap, MSYS2 dependency).
Context7 / GHCup docs: https://www.haskell.org/ghcup/install/ ·
https://www.haskell.org/ghcup/install/manual/
Standardise on **cabal** (stack is a wrapper; Nix is the reproducible
distribution layer). Cabal docs: https://cabal.readthedocs.io/

### 3.2 Static / portable binaries — POSSIBLE, NOT TRIVIAL

- GHC can produce `-static` binaries, but portability breaks on: (a) **native
  dependencies** (FFI: sodium, OpenSSL-backed libs, libpcap) — statically
  linking them is platform-specific pain, worst on Windows/MSYS2; (b) dynamic
  GHC RTS — static RTS builds exist but are slower and less commonly tested.
- **Nix** is the credible reproducibility answer: `nixpkgs` `pkgsCross.*` and
  `pkgsMusl.*` (musl static). https://nix.dev/tutorials/cross-compilation.html ·
  https://wiki.nixos.org/wiki/Cross_compiling
- **Windows cross-compile from Linux/Nix is explicitly incomplete**:
  nixpkgs issue #36200 ("mostly only `pkgsCross.mingw-ucrt-x86_64` works") —
  https://github.com/NixOS/nixpkgs/issues/36200. Discourse confirms aarch64
  cross-compilation is "not reasonably reliable" in general:
  https://discourse.nixos.org/t/state-of-haskell-cross-compilation/24186
- **Practical model:** build per-OS on native CI runners (Linux x86_64,
  Linux aarch64, macOS arm64, Windows x86_64), ship prebuilt tarballs/zips,
  offer `cabal install` / Nix as source fallback. Do **not** promise a single
  "one binary for any machine" — GHC binaries are not that portable, and FFI
  deps make it worse. The "installable on any machine/OS" promise is
  achievable per-OS, not as one universal artifact.

### 3.3 What "polymorphic" must therefore mean

Polymorphism at the **interface/contract level** (same JSON/CLI contract,
same capability model, same finding schema on every OS), not at the **binary
level**. The Haskell type system gives the contract guarantee across
platforms for free; the binary still needs per-OS builds.

---

## 4. How an agent would call such tools

### 4.1 CLI + JSON (build first, zero dependencies)

- `optparse-applicative` for flags: https://hackage.haskell.org/package/optparse-applicative
- `aeson` for `--format json` output with a versioned schema.
- Contract: `tool <technique> --target … --input … --json` → exit code + JSON
  on stdout, diagnostics on stderr. Any shell-capable agent can call this
  today. The "skeleton key" baseline; must exist before anything fancier.

### 4.2 JSON-RPC / stdio server (build second)

Long-lived process, newline-delimited JSON-RPC 2.0 over stdio:
`initialize` → `technique/list` → `technique/run` → `technique/cancel`.
No Haskell JSON-RPC library of note was found; ~200 lines of aeson + a line
loop. Amortises process-startup (significant for GHC binaries) across many
agent calls. Stateless-per-request except an explicit session id.

### 4.3 MCP wrapper (thin adapter, build last)

MCP is JSON-RPC 2.0 underneath: https://mcpservers.org/servers/iamadk/reference-servers ·
https://medium.com/@thirugnanamk/mcp-basics-understanding-the-underlying-protocol-911ee31b1fa7
- **No Haskell MCP SDK was found.** Do not assume one.
- Options: (a) write a stdio MCP server in Haskell directly (small protocol:
  `tools/list`, `tools/call`); (b) wrap the §4.2 server with a Python/TS MCP
  shim. (b) is pragmatic first; (a) only if Haskell purity of the surface
  is a hard requirement.
- MCP `tools` should map 1:1 to CLI techniques with capability annotations
  (§5), so an agent sees *what a tool can do* before calling it.

**Agent-safety rule for all layers:** every invocation takes an explicit
`capability` token / allowlist scope (target host, port range, rate,
mutation budget). Haskell's typed `Capability` value makes "agent cannot
exceed its grant" a type-level property, not a prompt instruction.

---

## 5. Design sketch: polymorphic, capability-based technique runner

```
Technique   :: Type   -- e.g. Parse, Fuzz, Probe, Verify, Encrypt
Input       :: ByteString | JSON Value   (typed per technique)
Target      :: Endpoint | File | Memory   (typed, no string soup)
Capability  :: { scope :: Scope, budget :: Budget, expires :: Time }
Finding     :: { severity, evidence :: ByteString, reproduction :: Input }
Result      :: Either TechniqueError (Finding | Clean)
run :: Capability -> Technique -> Input -> IO Result
```

- **Uniform runner interface:** one entry point for CLI, JSON-RPC, and MCP.
  Techniques differ in their `Input`/`Output` GADTs; runner, error taxonomy,
  and JSON schema are shared.
- **Capability as first-class, unforgeable value** (abstract type, only
  constructible by a trusted issuer). Techniques check the capability
  *before* touching network/filesystem; Safe Haskell can confine untrusted
  technique plugins. This is the honest use of Haskell's type system for
  security — not marketing.
- **Parsers first:** every technique begins with a total megaparsec/binary
  parser for its wire format; fuzzing targets those parsers.
- **Property tests as the spec:** QuickCheck/Hedgehog properties are the
  acceptance tests for each technique, not afterthoughts.
- **No FFI in the core library.** FFI (sodium, raw sockets) lives in adapter
  modules behind the same interface, so the pure core stays Safe-Haskell-
  checkable and cross-compilable; adapters are per-OS.
- **Finding schema is the product:** a stable, versioned `Finding` JSON
  schema every OS build emits identically.

---

## 6. Build vs. reuse — decision table

| Piece | Verdict | Source |
|---|---|---|
| Parsers (text/binary/protocol) | **Reuse** megaparsec, binary, attoparsec | §2.1 |
| JSON / CLI front door | **Reuse** aeson, optparse-applicative | §2.1, §4.1 |
| Property testing | **Reuse** QuickCheck, Hedgehog | §2.2 |
| Coverage-guided fuzzing | **Build on** ghc-libfuzzer (custom GHC); AFL/honggfuzz unbuilt | §2.3 |
| HTTP/TLS client & server | **Reuse** http-client, tls, warp — audit tls risk | §2.4 |
| Raw sockets / capture | **Build**, Linux-first; Windows/macOS capture gap | §2.4 |
| Crypto primitives | **Reuse** cryptonite/crypton | §2.5 |
| High-level crypto / key mgmt | **Build** + property-test | §2.5 |
| Port/service scanner | **Build** (no Haskell equivalent found) | §2.4 |
| Exploit / payload framework | **Build from zero** — or explicitly out of scope | §1 |
| JSON-RPC server | **Build** (~200 lines) | §4.2 |
| MCP SDK | **Not found** — shim or hand-roll | §4.3 |
| Per-OS builds + signing | **Build** CI matrix; Nix for reproducibility | §3 |

---

## 7. Gaps and risks (do not hide these)

1. **Offensive tooling gap is real.** No scanner/exploit ecosystem; every
   offensive technique is greenfield. Budget accordingly or scope to
   defensive/verification tooling.
2. **Coverage-guided fuzzing is research-grade** (custom GHC build). AFL++
   parity unavailable; honggfuzz/AFL bindings not found.
3. **Cross-compilation is unreliable** for Haskell+FFI, especially to
   Windows/aarch64 (nixpkgs #36200). Per-OS native CI builds mandatory.
4. **Native TLS/crypto libraries** (`tls` native but less battle-tested than
   OpenSSL; sodium is FFI) — each FFI dependency is a portability and
   supply-chain liability.
5. **No MCP SDK found** — MCP is an adapter project, not a dependency.
6. **Ecosystem velocity:** Hackage review/audit culture weaker than Go/Rust
   security tooling; pin versions, vendor, verify (hackage-security helps,
   but lockfiles are still your job).
7. **Startup cost:** GHC binaries start slower than Go/Rust; mitigate with
   the long-lived JSON-RPC server (§4.2), not by hoping.

## 8. Recommended first build (if approved)

1. Core library: technique runner + `Capability` + `Finding` schema,
   megaparsec parsers for one protocol, QuickCheck/Hedgehog properties.
2. CLI with `--json` (optparse-applicative + aeson).
3. JSON-RPC stdio server over the same runner.
4. Native CI builds for Linux x86_64/aarch64, macOS arm64, Windows x86_64.
5. MCP shim (Python) wrapping the JSON-RPC server; only hand-roll Haskell
   MCP if the shim proves limiting.
6. Phase 2: ghc-libfuzzer harness for the parsers; scanner techniques.

## Sources

- GHCup install (Context7): https://www.haskell.org/ghcup/install/ · https://www.haskell.org/ghcup/install/manual/
- Cabal user guide: https://cabal.readthedocs.io/
- Tweag, coverage-guided fuzzing / ghc-libfuzzer: https://www.tweag.io/blog/2023-06-15-ghc-libfuzzer/
- QuickCheck: https://hackage.haskell.org/package/QuickCheck
- Hedgehog: https://github.com/hedgehogqa/haskell-hedgehog · https://hackage.haskell.org/package/hedgehog
- Megaparsec: https://hackage.haskell.org/package/megaparsec
- Binary extensions: https://hackage.haskell.org/package/binary-ext
- Conduit/Attoparsec: https://hackage.haskell.org/package/conduit-extra/docs/Data-Conduit-Attoparsec.html
- Warp / warp-tls: https://hackage.haskell.org/package/warp-3.1.3 · https://hackage.haskell.org/package/warp-tls-1.3.0
- Cryptonite: https://github.com/haskell-crypto/cryptonite
- Crypton: https://hackage-content.haskell.org/package/crypton-2.1.2
- High-level crypto gap: https://discourse.haskell.org/t/recommended-high-level-cryptography-library/4997
- Network / network-simple: https://downloads.haskell.org/~ghc/6.8.3/docs/html/libraries/network/Network-Socket.html · https://hackage.haskell.org/package/network-simple
- network-packet-linux: https://github.com/rolsdorph/network-packet-linux
- Nix cross-compilation: https://nix.dev/tutorials/cross-compilation.html · https://wiki.nixos.org/wiki/Cross_compiling
- Haskell→Windows cross-compile (nixpkgs #36200): https://github.com/NixOS/nixpkgs/issues/36200
- Haskell cross-compilation state: https://discourse.nixos.org/t/state-of-haskell-cross-compilation/24186
- Aeson / optparse-applicative: https://hackage.haskell.org/package/aeson · https://hackage.haskell.org/package/optparse-applicative
- Safe Haskell: https://www.microsoft.com/en-us/research/publication/safe-haskell/
- MCP (JSON-RPC 2.0 basis): https://mcpservers.org/servers/iamadk/reference-servers · https://medium.com/@thirugnanamk/mcp-basics-understanding-the-underlying-protocol-911ee31b1fa7
