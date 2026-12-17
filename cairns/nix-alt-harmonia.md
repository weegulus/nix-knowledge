+++
name = "nix-alt-harmonia"
description = "harmonia -- component (binary cache), last commit 2026-12-07"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "component-binary-cache"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# harmonia

class: component (binary cache) | report status: active | runnable CLI: yes | in nixpkgs: yes, `harmonia` 3.3.0

live repo status, read 2026-12-08T04:01:25Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T20:33:24Z", "last_commit": "2026-12-07T20:29:32Z", "default_branch": "main", "stars": 675, "fork_of": null, "license": "NOASSERTION"}`

## discovery report entry

- **URL:** https://github.com/nix-community/harmonia. "Nix binary cache implemented in rust (maintainer: @Mic92)". Last commit 2026-12-07 (GH API).
- The old repo https://github.com/helsinki-systems/harmonia is archived (2023-05-24 "archive project") and said "using libnix-store".
- nixpkgs: `harmonia` 3.3.0. Replaces nix-serve.

## deep dive (78-harmonia.md, subagent report, URL per claim)

# 78. harmonia

Everything here was fetched on 2026-12-07/08 UTC through `gh api`, raw.githubusercontent.com and the nixpkgs tree. Labels: **MEASURED** means benchmark or test output exists and I say who produced it. **SELF-REPORTED** means it is only in prose. **CONFIRMED** means I checked it this session against source. **UNKNOWN** means not found.

## 1. What it is, who runs it, why

- Repo: https://github.com/nix-community/harmonia. Description: "Nix binary cache implemented in rust (maintainer: @Mic92)" (`gh api repos/nix-community/harmonia`).
- Metadata: created 2023-01-22, 675 stars, 44 forks, default branch `main`, pushed 2026-12-07 (`gh api repos/nix-community/harmonia`).
- Origin: the original repo, helsinki-systems/harmonia, was archived in 2023 (alt-discovery.md #78). The LICENSE copyright lines are "Helsinki Systems GmbH" (2022), "Brian Olsen (Nix.rs portions)" (2024), "Jörg Thalheim" (2025), "Obsidian Systems LLC" (2025) and "PDT Partners, LLC." (2025) (`gh api repos/nix-community/harmonia/contents/LICENSE`).
- In their words (README, https://github.com/nix-community/harmonia/blob/main/README.md):
  > "Harmonia is a binary cache for nix that serves your /nix/store as a binary cache over http. It's written in Rust for speed."
- The crate README calls it "a drop-in replacement for nix-serve with additional features" (harmonia-cache/README.md).
- Contributors by commits (`gh api repos/nix-community/harmonia/contributors`): Mic92 745, dependabot 680, github-actions 604, Ericson2314 179, Conni2461 113, bors 46, Kranzes 34, amaanq 20. 39 entries including bots and anonymous.
- It has grown past a cache. It is now a Rust workspace of about 30 crates that includes a daemon-protocol server (`harmonia-daemon`), a garbage collector (`harmonia-gc`) and pure store libraries (docs/architecture/harmonia-store-structure.md).

## 2. Architecture

- Language: Rust. HTTP is served by actix-web 4 with rustls 0.23, zstd 0.14 and rusqlite 0.43 (bundled) (harmonia-cache/Cargo.toml and the workspace Cargo.toml). Workspace version 3.3.0.
- Layering: "The crate layout follows the hnix-store layering model: pure store semantics are kept separate from effectful I/O" (docs/architecture/harmonia-store-structure.md). The layers are utilities, then pure store crates, then file/NAR and DB crates, then protocol, then applications (cache, daemon, client).
- **Binary cache HTTP layout** (harmonia-cache/README.md endpoint table, CONFIRMED against the `harmonia-cache/src/` file list):
  - `/nix-cache-info`
  - `/{hash}.narinfo`
  - `/nar/{hash}.nar`
  - `/{hash}.ls` (NAR listing)
  - `/log/{drv}`
  - `/serve/{hash}/...` (direct file access)
  - `/health`, `/metrics`, `/version`
  - `realisations.rs` exists. The 3.1.0 notes add a `/build-trace-v2` endpoint for CA derivations ("worker protocol ≥ 1.38").
- **Metadata source (key design change, 3.1.0):** "`harmonia-cache` now reads all store metadata directly from `db.sqlite` and no longer connects to `nix-daemon` at all" (release harmonia-v3.1.0, `gh api repos/nix-community/harmonia/releases`).
  - PR #985 explains how: open db.sqlite read-only per worker thread, "non-immutable so concurrent WAL writes from nix-daemon stay visible, with the same 1h busy_timeout libnixstore uses" (`gh api repos/nix-community/harmonia/pulls/985`).
  - Consequence: harmonia-cache depends on the on-disk Nix SQLite schema, not on the daemon protocol. The architecture doc states "Schema matches Nix's `db.sqlite` exactly".
- **NAR serving:** harmonia has its own Rust NAR serializer (`harmonia-file-nar`). It is streamed, never needing the full input in memory. Since 3.2.0 it uses chunked `read()` instead of `mmap`, because eBPF profilers patching uprobes into mappings "could make harmonia serve NARs that fail signature verification on all clients" (release v3.2.0, fixes #1140).
- **Daemon protocol (harmonia-daemon, separate binary):** "server-side implementation of the Nix daemon protocol". Its README says "**Nix 2.24+** (protocol version 1.37) is required. Older Nix versions are not supported." (harmonia-daemon/README.md). Protocol code is derived from Nix.rs by Brian Olsen (LICENSE footer).
- `harmonia-gc` (3.3.0): "replaces `nix-collect-garbage` and reads the same database, locks and root directories Nix uses, so it can run while `nix-daemon` is building" (release v3.3.0).

## 3. Install and use on NixOS

- nixpkgs attr: `harmonia`.
  - master: 3.3.0, `mainProgram = "harmonia-cache"`, `license = lib.licenses.mit`, `doCheck = false`, passthru tests `nixosTests.harmonia` and `nixosTests.harmonia-gc` (pkgs/by-name/ha/harmonia/package.nix).
  - nixos-26.05: 3.1.0.
  - nixos-25.11: 2.1.0 (raw package.nix per branch).
- nixpkgs NixOS module: `nixos/modules/services/networking/harmonia.nix` (master, read in full). Options:
  - `services.harmonia.package`
  - `services.harmonia.cache.{enable, signKeyPath (deprecated), signKeyPaths, settings}`
  - `services.harmonia.gc.{enable, automatic, dates, randomizedDelaySec, persistent, deleteOlderThan, ensureFree, keepRecent, noVacuum, chunkSize, gcRootsDirs, extraArgs}`
  - `services.harmonia.daemon.{enable, socketPath, storeDir, dbPath, logLevel}`
  - Old flat names (`services.harmonia.enable`, `.signKeyPaths`, `.settings`) are `mkRenamedOptionModule` aliases to `services.harmonia.cache.*`.
  - The module's default settings are `bind = "[::]:5000"`, `workers = 4`, `max_connection_rate = 256`, `priority = 50`. The upstream default priority is 30 (README config block).
  - The module uses systemd socket activation (`systemd.sockets.harmonia`), `DynamicUser`, `PrivateNetwork = true`, `RestrictAddressFamilies = [ "AF_UNIX" ]`, `Type = "notify"` and `WatchdogSec = 15`. Sign keys are passed via `LoadCredential` and the `SIGN_KEY_PATHS` env var.
  - On nixos-26.05 the module has the daemon block but no `gc` block. nixos-25.11 has neither (rg count on the branch files).
- README example (nixpkgs module, nginx in front), copied:
  ```nix
  services.harmonia.cache.enable = true;
  services.harmonia.cache.signKeyPaths = [ "/var/lib/secrets/harmonia.secret" ];
  # key: nix-store --generate-binary-cache-key cache.yourdomain.tld-1 /var/lib/secrets/harmonia.secret /var/lib/secrets/harmonia.pub
  ```
  In the nginx location, `proxy_pass http://127.0.0.1:5000;`. The README keeps a commented line `#services.harmonia.signKeyPaths = ...` that uses the old, now-renamed path.
- Flake version (README): `inputs.harmonia.url = "github:nix-community/harmonia";`, then `imports = [ inputs.harmonia.nixosModules.harmonia ];` and **`services.harmonia-dev.cache.enable`** (a different option prefix from nixpkgs). There is also a nix-darwin module (`nix/darwin-module.nix`).
- Client side (README):
  ```nix
  nix.settings = {
    substituters = [ "https://cache.yourdomain.tld" ];
    trusted-public-keys = [ "cache.yourdomain.tld-1:AAAA...=" ];
  };
  ```
- Standalone config is TOML via `CONFIG_FILE` (README). Keys: `bind` (also `unix:/path`), `workers`, `max_connection_rate`, `priority`, `enable_compression`, `virtual_nix_store`, `real_nix_store`, `nix_db_path`, `sign_key_paths`, `tls_cert_path`, `tls_key_path`.
- Upgrade note from 3.1.0: "The service user must be able to read `<store-root>/var/nix/db/db.sqlite` (and the WAL sidecar files)". The `daemon_socket` option is gone.

## 4. Compatibility with CppNix and Lix

- **CppNix client substituting from harmonia: MEASURED (VM test, pass/fail only).**
  - nixpkgs `nixos/tests/harmonia.nix`: a client with `substituters = [ "http://harmonia:5000" ]` and a trusted key runs `nix-store --realise ${pkgs.emptyFile} --store /root/other-store`. The client is nixpkgs' default Nix.
  - Upstream `nix/tests/basic.nix`: runs `nix copy --from http://harmonia:5000/` and checks `.ls` JSON and `/serve`, but with `require-sigs = false`.
  - I did not fetch a CI run log, so I can't say these pass at HEAD. Upstream CI is buildbot-nix (`buildbot/nix-build` status context, .github/workflows/benchmark.yml).
- **CppNix stock clients against harmonia-daemon: SELF-REPORTED as fixed only recently.** 3.3.0 notes: "Stock Nix clients failed to connect, because they send `SetOptions` after the handshake and harmonia answered 'unimplemented'. It is accepted by default now." The daemon README requires Nix 2.24+ (protocol 1.37).
- **Lix: no positive test found.**
  - `gh api search/issues?q=repo:nix-community/harmonia+lix` returns 1 hit: #591, "Signing tests fail against lix" (mweinelt, 2025-08-18). It was closed 2025-11-30, with Mic92 saying "We no longer build those tests in the default package". The tests were moved rather than fixed against Lix.
  - Code search for "lix" in the repo returned nothing.
  - harmonia-cache reads db.sqlite directly. Whether Lix's db.sqlite schema matches is **UNKNOWN** (not checked).
  - harmonia-daemon requires protocol 1.37. pynixd's docs say "Lix and nixbuild.net speak" 1.35 (https://github.com/nixidae/pynixd/blob/main/docs/daemon-protocol/index.md). So a Lix client against harmonia-daemon is **ASSUMED incompatible**, inferred from two documents, not tested.

## 5. Features, performance, limitations, maintenance

- Features (README + release notes, SELF-REPORTED unless noted):
  - HTTP range requests on NARs. 3.2.0 fixed "Ranged NAR stream responses now return HTTP 206 instead of 200", and 3.3.0 fixed an invalid `Content-Encoding` on ranges that broke resume.
  - Transparent zstd. Enabled by default since 3.2.0 (#1145), although the 3.1.0 notes still say "compression remains opt-in". Since 3.1.0 the default is level 1 with long-distance matching. 3.3.0 caps the window at 8 MiB for non-NAR responses (RFC 9659).
  - Multiple signing keys. narinfo also carries "signatures stored in the Nix database" (3.1.0).
  - Built-in TLS (rustls). Unix socket binding. systemd socket activation and sd_notify.
  - Prometheus `/metrics` and a Grafana dashboard JSON.
  - Streaming build logs, `.ls` listings (`narOffset` included since 3.3.0) and `/serve` for browsing or hosting websites out of the store.
  - CA realisations served signed (3.3.0).
  - Security hardening list in 3.1.0: XSS fixes, constant-time signature comparison, NAR parser bounds, Range header hardening.
- **Performance, MEASURED by the maintainer** (Mic92 runs both harmonia and the benchmark):
  - PR #985, criterion, 46-path closure, single keep-alive connection: narinfo 158 µs → 82 µs (daemon → sqlite). The PR says "Now on par with nix-serve-ng".
  - PR #980: 500 MiB python closure download at 1/4/16 connections went 839/394/284 ms → 401/179/154 ms (~3.2 GiB/s peak), measured with `perf` and harmonia-bench.
  - Independent-ish cross-server benchmark: https://github.com/Mic92/cache-shootout, also by Mic92, committed 2026-04-20.
    - Setup: criterion mean of 10 samples, loopback only, AMD EPYC 7713P, ZFS, page-cache-hot, all servers up at once ("treat near-ties as noise", commit 4811ca5).
    - Pinned revisions (flake.lock): harmonia 6079f74 (PR #985 merged, so pre-3.1.0 release), nix-serve-ng f63998a, nix-serve e27bbf8.
    - Results from `results/shootout.csv` (seconds; firefox closure 373 paths / 1541 MiB; nixos-minimal 493 paths / 1033 MiB):

      | metric | harmonia (none) | harmonia (zstd) | nix-serve-ng | nix-serve | nginx flat-file |
      |---|---|---|---|---|---|
      | firefox narinfo, all paths | 0.072 | 0.070 | 0.093 | 3.27 | 0.060 |
      | firefox NAR, 1 conn | 2.67 | 14.6 | 31.9 | 29.8 | 1.21 |
      | firefox NAR, 16 conn | 0.56 | 4.47 | 42.3 | 5.03 | 0.43 |
      | nixos-minimal NAR, 1 conn | 5.72 | 15.4 | 102.1 | 41.6 | 0.84 |
      | nixos-minimal NAR, 16 conn | 4.18 | 6.88 | 92.6 | 8.99 | 0.22 |

    - Caveat from the README: "Loopback only: no network latency or bandwidth cap, so on-the-fly compression looks strictly worse than it would over a real link". Harmonia's zstd numbers are therefore pessimistic for real links.
  - Older counter-benchmark: nix-serve-ng's README (2022, commit ba2028f "Add benchmark numbers") had harmonia slower than nix-serve on NARs (10 MB NAR ×10: 487 ms vs 291 ms). Mic92 in harmonia #335 (2024-06-12): "No. They are not up-to-date... Before it used some slow callback to nix when it was streaming the nar file."
- Known issues and history:
  - #113 (2023): periodic hash-mismatch from libnixstore's in-memory path-info cache. Fixed in PR #129. Mic92 noted that "all binary caches i.e. nix-serve-ng, eris and nix-serve should have the same issue".
  - Open issues: #204 (default priority vs cache.nixos.org), #120 (`/nar/<hash>-<name>.narinfo` queries), #1187 (publish to docs.rs).
  - 3.3.0 fixed a number of harmonia-daemon bugs (crash on `accept()` failure, fixed-output derivation builds, `AddMultipleToStore` store dir). Read that as: the daemon component is young.
- Maintenance (CONFIRMED via API):
  - Last push 2026-12-07.
  - Releases: v3.3.0 2026-09-18, v3.2.0 2026-08-15, v3.1.0 2026-04-27, v3.0.0 2026-02-08.
  - 3 open issues and 42 open PRs. About 30 of those PRs are a Kranzes perf series from 2026-11-25/28. 31 closed issues.
  - Benchmarks run in CI with bencher.dev (.github/workflows/benchmark.yml).

## 6. License

MIT (LICENSE file, CONFIRMED). GitHub shows `NOASSERTION` because of the appended note that Nix.rs-derived code is "triple-licensed under EUPL-1.2, LGPL-2.1-or-later, and MIT". nixpkgs meta says `lib.licenses.mit`.

## 7. When to pick it, when not

- Pick harmonia to serve a machine's own /nix/store over HTTP on NixOS. The reasons:
  - It is in nixpkgs with a hardened module (socket activation, empty network namespace).
  - It has signing with multiple keys, built-in TLS, zstd, range/resume, metrics, and a GC on top.
  - It is the clear winner on NAR throughput in the only cross-server benchmark found. That benchmark is maintainer-run, on loopback.
- **harmonia vs nix-serve-ng:**
  - narinfo latency: roughly equal (shootout: 72 vs 93 ms per firefox closure).
  - NAR download: harmonia was 10-20x faster in the shootout, and nix-serve-ng got slower with more connections. nix-serve-ng's maintainer called that scaling "suspicious" (nix-serve-ng #63).
  - nix-serve-ng only does `Compression: none` and one key (see 79-nix-serve-ng.md).
  - nix-serve-ng is a drop-in for `services.nix-serve`. harmonia needs its own module and options.
- **harmonia vs plain nix-serve:**
  - narinfo is about 45x faster in the shootout (0.072 s vs 3.27 s).
  - NAR at 1 connection: 2.7 s vs 29.8 s.
  - nix-serve is Perl/starman on the Nix Perl bindings, with no zstd or ranges (nixpkgs pkgs/by-name/ni/nix-serve/package.nix wraps `starman`).
- Don't pick it if:
  - Your store is served by Lix and you need tested compatibility. There is none on record.
  - You need a cache that is not your local store. harmonia-cache reads the local db.sqlite and store directory. For S3 or flat-file, nginx/minio beat every dynamic server in the shootout.
  - You need to run on nixos-25.11 and want the features above. 25.11 ships 2.1.0, which still goes through the daemon.

## Gaps

- I did not open any CI run logs (the rules forbid downloading logs), so pass/fail at HEAD of the VM tests is not confirmed.
- I did not check Lix db.sqlite schema compatibility with harmonia-store-db.
- No third-party (non-Mic92) benchmark of current harmonia was found. The cache-shootout numbers predate 3.2.0 (mmap → read change) and the 3.2.0 zstd-default change.
- I did not verify whether `cache.thalheim.io` runs harmonia.
- Memory use under load: no measurement found.
