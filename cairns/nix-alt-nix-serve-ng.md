+++
name = "nix-alt-nix-serve-ng"
description = "nix-serve-ng -- component (binary cache), last commit 2026-04-30"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "component-binary-cache"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# nix-serve-ng

class: component (binary cache) | report status: active | runnable CLI: yes | in nixpkgs: yes, `nix-serve-ng` 1.1.0-unstable-2026-03-26

live repo status, read 2026-12-08T04:01:26Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-04-30T17:16:15Z", "last_commit": "2026-04-30T17:16:15Z", "default_branch": "main", "stars": 234, "fork_of": null, "license": "NOASSERTION"}`

## discovery report entry

- **URL:** https://github.com/aristanetworks/nix-serve-ng. "A drop-in replacement for nix-serve that is faster and more reliable", Haskell. Last commit 2026-04-30 (GH API).
- nixpkgs: `nix-serve-ng` 1.1.0-unstable-2026-03-26.

## deep dive (79-nix-serve-ng.md, subagent report, URL per claim)

# 79. nix-serve-ng

Everything here was fetched on 2026-12-07/08 UTC through `gh api`, raw.githubusercontent.com and the nixpkgs tree. Labels: **MEASURED**, **SELF-REPORTED**, **CONFIRMED** (checked this session against source), **ASSUMED**, **UNKNOWN**.

## 1. What it is, who runs it, why

- Repo: https://github.com/aristanetworks/nix-serve-ng. Description: "A drop-in replacement for nix-serve that is faster and more reliable" (`gh api repos/aristanetworks/nix-serve-ng`).
- Metadata: created 2022-07-06, 234 stars, 23 forks, last push 2026-04-30. Owner is Arista Networks.
- In their words (README, https://github.com/aristanetworks/nix-serve-ng/blob/main/README.md), the motivation:
  > "Improve reliability … since `nix-serve` would intermittently hang and require restarts"
  > "Improve efficiency … since `nix-serve` was doing some obviously inefficient things"
  > "Be backwards-compatible … a drop-in replacement for the original `nix-serve`, supporting the same command-line options and even sharing the same executable name"
- Contributors (`gh api .../contributors`): Gabriella439 39, zmz-arista 9, evanrelf 2, Mic92 2, chessai-ar 2, bouk 1, Ericson2314 1, ncfavier 1 (15 entries including anonymous). Recent work is by Arista staff (zmz-arista, chessai-ar).

## 2. Architecture

- Language: Haskell (warp web server) plus a C++ shim, `cbits/nix.cpp`, that links the Nix or Lix store library in-process (nix-serve-ng.cabal: `cxx-sources: cbits/nix.cpp`, `-std=c++23`, `pkgconfig-depends: nix-store`, or `lix-main, lix-store` under `flag(lix)`).
- Store access (CONFIRMED, cbits/nix.cpp):
  - `getStore()` calls `openStore()`, or `openStore(uri)` when `--store` is given (added in 1.1.0, PR #51).
  - It then calls `queryPathFromHashPart`, `queryPathInfo`, `narFromPath` into a `LambdaSink` and `getBuildLog`.
  - So which store it actually talks to (local DB or daemon) is decided by libnixstore's own settings. I did not trace that resolution: **UNKNOWN** which one it uses by default as a non-root DynamicUser.
- HTTP layout (CONFIRMED, src/Main.hs): `/nix-cache-info` (with `WantMassQuery: 1` and `Priority`), `/<hash>.narinfo`, `/nar/<hash>.nar` (optionally checks the expected NAR hash in the URL), `/log/<drv>`.
  - narinfo is always written with `Compression: none` (Main.hs line ~182).
  - No `.ls` listing endpoint was found in Main.hs. No `Range` handling was found (a case-insensitive rg for "range" got no hits in Main.hs).
- NAR streaming: `Wai.responseStream`. The callback writes and then `flush`es for every chunk the Nix sink yields (Main.hs ~254-262).
- Signing: one key, read from env `NIX_SECRET_KEY_FILE` (Main.hs `secretKeyFile <- Environment.lookupEnv "NIX_SECRET_KEY_FILE"`). The narinfo fingerprint is signed through `signString` in the C++ shim.
- TLS through warp-tls (`Options{ ssl = Enabled{ cert, key } }`). Unix socket listening is supported (`Socket = Unix{ backlog, path }`).

## 3. Install and use on NixOS

- nixpkgs attr: `nix-serve-ng`. It is defined in pkgs/top-level/all-packages.nix as `haskell.lib.compose.justStaticExecutables haskellPackages.nix-serve-ng` (non-Darwin).
- **Which Nix it links depends on the nixpkgs branch (CONFIRMED):**
  - master: `super.nix-serve-ng.override { nix = pkgs.lix; }` with `enableCabalFlag "lix"`, src pinned to rev f63998a6, version `1.1.0-unstable-2026-03-26` (pkgs/development/haskell-modules/configuration-nix.nix). The release note doc/release-notes/rl-2611.section.md says: "`nix-serve-ng` ... is now built against Lix instead of CppNix, following upstream which has switched to Lix as its supported Nix implementation."
  - nixos-26.05 and nixos-25.11: `override { nix = pkgs.nixVersions.nix_2_28; }`.
  - Also `lixPackageSets.<x>.nix-serve-ng` in pkgs/tools/package-management/lix/default.nix.
- NixOS module: there is **no nix-serve-ng module**. You reuse nixpkgs `services.nix-serve` (nixos/modules/services/networking/nix-serve.nix). Its options:
  - `enable`, `port` (5000), `bindAddress` ("0.0.0.0"), `package` (`mkPackageOption pkgs "nix-serve"`), `openFirewall`, `secretKeyFile` (passed via `LoadCredential` as `NIX_SECRET_KEY_FILE`), `extraParams`.
  - The service runs as `DynamicUser`, user `nix-serve`.
- README "Variant A" (recommended), copied:
  ```nix
  services.nix-serve.enable = true;
  services.nix-serve.package = pkgs.nix-serve-ng;
  ```
- Variant B (flake): `inputs.nix-serve-ng.url = "github:aristanetworks/nix-serve-ng";` plus `nix-serve-ng.nixosModules.default`. That overlays `pkgs.nix-serve` with nix-serve-ng.
- Upstream flake defaults: `nix-serve-ng = final.nixVersions.nix_2_28; lix-serve-ng = final.lix;`, with pinned `lix-serve-ng-<ver>` builds for Lix 2.92.3, 2.93.3, 2.94.1, 2.95.1 and unstable (flake.nix lines 5-9 and 52-54). So upstream's *default* package still links CppNix 2.28, while nixpkgs master links Lix.
- CLI: same executable name `nix-serve`. Starman-only flags (`--workers`, `--preload-app`, `--disable-proctitle`) are listed as unsupported. `--max-requests`, `--keepalive-timeout`, `--user`/`--group` etc. are also unsupported (README "Backwards-compatibility").

## 4. Compatibility with CppNix and Lix

- **CppNix, as the linked library:** CHANGELOG 1.1.0 says "Support for Nix up to 2.28 and Lix up to 2.93" (CHANGELOG.md, CONFIRMED). The source has `#if CPPNIX` paths only for the current `nix/store/*.hh` header layout.
  - Open issue #64 (xokdvium, 2026-04-23): "It seems like the latest version of supported CppNix is 2.28, which is long since EOL and is on the chopping block in nixpkgs." No reply.
  - nixpkgs master now has `nix_2_28 = throw "nix_2_28 has been removed. use nix_2_34."` (pkgs/tools/package-management/nix/default.nix line 269, CONFIRMED). In practice CppNix support ends at 2.28.
- **Lix, as the linked library:** supported, with version-specific `#if` paths up to 2.95 (cbits/nix.cpp; commits "Support lix 2.94.0" 2025-12-17, "Support lix < 2.96 rev b94d615ba" 2026-03-25).
  - Open issue #65 (2026-08-31): it fails to build against Lix after commit 90cea3cf (`Hash::to_string` removed). A user posted a patch on 2026-12-03, and it is not merged.
  - Open issue #66 (2026-09-13): "Crash with lix 2.96" from `lixPackageSets.git.nix-serve-ng`, showing a "Lix crashed" stack trace inside nix-serve-ng.
- **Clients (any Nix or Lix substituting over HTTP):** the narinfo/NAR format is plain binary-cache HTTP, so clients don't care about the server's Nix version.
  - **MEASURED (pass/fail):** upstream CI runs one NixOS VM test, `test/basic.nix` (added 2026-04-30, PR #59). It only `curl`s `/nix-cache-info`, one narinfo, and checks the NAR is non-empty. No Nix client substitution is tested (.github/workflows/ci.yml builds `.#checks.x86_64-linux.basic`).
  - nixpkgs master has `passthru.tests.lix = pkgs.lixPackageSets.stable.nix-serve-ng`. That is a build, not a functional test.
  - The nixpkgs `nixosTests.nix-serve` uses the default `nix-serve` package, not nix-serve-ng (nixos/tests/nix-serve.nix).

## 5. Features, performance, limitations, maintenance

- Features: narinfo, NAR, build logs, a single signing key, TLS, Unix socket, logging formats (`--log-format`, 2025-12 PR #54), IPv6 (PR #50), `--store` URI (PR #51).
- Missing (CONFIRMED by source reading): no compression (`Compression: none`), no range requests, no `.ls`, no multi-key signing, no metrics endpoint found.
- **Performance:**
  - SELF-REPORTED/MEASURED in 2022: the README benchmark table (24-core Xeon E5-2680 v3, added 2022-09-02 commit ba2028f) shows "Fetch 10 MB NAR ×10": nix-serve 291 ms, harmonia 487 ms, nix-serve-ng 86.9 ms. The README's caveats: "We haven't used any of these services' tuning options" and "We haven't benchmarked memory utilization". The benchmark suite is `benchmark/Main.hs`.
  - These numbers are stale. Open issue #63 (Mic92, 2026-04-20) is "Benchmark results might be out-dated" and links https://github.com/Mic92/cache-shootout.
  - The newer cross-server run is MEASURED by Mic92 (the harmonia maintainer) on loopback, results/shootout.csv, pinned nix-serve-ng f63998a. It gives nix-serve-ng a fast narinfo (firefox closure 0.093 s vs harmonia 0.072 s and nix-serve 3.27 s), but **slow NAR download that gets worse with concurrency**: firefox 31.9 s at 1 connection, 42.3 s at 16. Plain nix-serve took 29.8 s and 5.0 s.
  - Arista's reply (zmz-arista, 2026-04-21): "nix-serve-ng scaling with the number of connections seems suspicious to me". They asked that benchmarks separate servers backed by a daemon store from those backed by a binary cache. No follow-up was found.
  - So no current benchmark supports the README's performance claim for NAR serving.
- Reliability claims (README): "test-driven this internally under heavy load with stable memory usage". It also says: "we have *not* done ... Memory leak detection ... Exploit detection". A later commit is "fix some memory leaks (#58)" (2026-03-03).
- Maintenance (CONFIRMED via API):
  - Last commit 2026-04-30. Last release in CHANGELOG is 1.1.0 (commit 2025-11-13).
  - 6 open issues (#28, #48, #63, #64, #65, #66) and 1 open PR. 20 closed issues.
  - Two Lix-breakage issues (#65, #66) have been open for over 2 months with no maintainer reply.

## 6. License

BSD-3-Clause text ("Copyright (c) 2022, Arista Networks, Inc." with the three clauses, including the "Neither the name of Arista Networks" clause) (LICENSE, CONFIRMED). GitHub API shows `NOASSERTION`.

## 7. When to pick it, when not

- Pick it if:
  - You already run `services.nix-serve` and want the smallest possible change: one line, `package = pkgs.nix-serve-ng`.
  - Your load is narinfo-heavy (lots of cache misses or lookups).
  - Your NixOS branch's build links a Nix/Lix it supports (nixos-26.05: CppNix 2.28; master: Lix).
- Don't pick it if:
  - You serve large closures or many parallel downloads. The only current benchmark has it slower than plain nix-serve on NARs.
  - You need zstd, range resume, multiple keys or metrics.
  - You track Lix git/2.96+. #65 and #66 are open.
  - You want a CppNix newer than 2.28 linked in.
- **vs harmonia:** harmonia matches it on narinfo and beats it by about 10x or more on NAR download in the shootout (see 78-harmonia.md). It has the feature list nix-serve-ng lacks and is more actively maintained. nix-serve-ng's only edge is drop-in reuse of `services.nix-serve`.
- **vs nix-serve:** about 35x faster on narinfo in the shootout, but slower on NARs there. The 2022 README numbers say the opposite for NARs (3.35x faster), on different hardware and older versions.

## Gaps

- I didn't run anything. The concurrency regression in the shootout is not root-caused. The per-chunk `flush` in Main.hs is a fact from the source, but its link to the slowdown is **not established**.
- **UNKNOWN** whether `openStore()` as a DynamicUser goes through the daemon or opens the local DB.
- The nixpkgs comment "following upstream which has switched to Lix" doesn't match the upstream flake default (`nixVersions.nix_2_28`). I did not find an upstream statement of the switch.
- No CI run results fetched.
