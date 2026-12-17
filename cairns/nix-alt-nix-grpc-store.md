+++
name = "nix-alt-nix-grpc-store"
description = "nix-grpc-store -- component (store backend), last commit 2026-12-07"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "component-store-backend"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# nix-grpc-store

class: component (store backend) | report status: active | runnable CLI: yes | in nixpkgs: no

live repo status, read 2026-12-08T04:01:34Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T21:17:34Z", "last_commit": "2026-12-07T21:17:33Z", "default_branch": "main", "stars": 81, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URL:** https://github.com/Mic92/nix-grpc-store. "Nix remote store and build farm over gRPC: faster nix copy than ssh-ng, with mTLS and a scheduler for builders", C++, MIT. Last commit 2026-12-07 (GH API). Used by iets as a build target.

---

## deep dive (90-nix-grpc-store.md, subagent report, URL per claim)

# 90. nix-grpc-store

Everything here was fetched on 2026-12-07/08 UTC through `gh api` and one small chart PNG (docs/bench.png, 38 KB, read for its values). Labels: **MEASURED**, **SELF-REPORTED**, **CONFIRMED** (checked this session), **ASSUMED**, **UNKNOWN**.

## 1. What it is, who runs it, why

- Repo: https://github.com/Mic92/nix-grpc-store. Description: "Nix remote store and build farm over gRPC: faster nix copy than ssh-ng, with mTLS and a scheduler for builders". C++, MIT, 81 stars, 14 forks. Created 2026-07-09, last push 2026-12-07 (`gh api repos/Mic92/nix-grpc-store`).
- Maintainer: Mic92 (Jörg Thalheim), who also maintains harmonia. Contributors (`gh api .../contributors`): Mic92 444, github-actions 25, dependabot 23, ConnorBaker 19, zimbatm 13, GaetanLepage 8, Kranzes 7, mulatta 7, arianvp 1, DavHau 1.
- In their words (README, https://github.com/Mic92/nix-grpc-store/blob/main/README.md):
  > "**Status: Stable.** Remote Nix store access over gRPC instead of SSH. Over a WAN link `nix copy` is 5.5x faster than with `ssh-ng://`."
  > "It is a full replacement for `ssh-ng://`. The gRPC layer is a thin tunnel to the `nix-daemon` on the other side, with dedicated RPCs for the `nix copy` hot path".
- Why: to batch and pipeline path queries and NAR transfers so they tolerate latency, to replace SSH keys with X.509 mTLS or OIDC, and to schedule builds across a farm "like Hydra's queue runner but for any Nix client and without a database" (README).
- Used by numtide/iets as a `grpc://` build target (see 21-iets.md and alt-discovery.md #90).

## 2. Architecture

- Two halves:
  - A **client Nix store plugin**, `lib/nix/plugins/nix-grpc-store-loader.so`. It registers the `grpc://` store URI and "dispatches to the plugin build matching the running Nix version" (README "Install").
  - A **server**, `nix-grpc-daemon`, that proxies to the local `nix-daemon` socket (`--proxy-socket`, default `/nix/var/nix/daemon-socket/socket`).
- gRPC service `NixRemote` (proto/nix_remote.proto, CONFIRMED):
  - `Connect(stream Chunk) returns (stream Chunk)` is the raw worker-protocol tunnel.
  - Dedicated RPCs: `QueryValidPaths`, `AddMultipleToStore` (streamed), `QueryPathInfos` (batched), `FetchNars` (server-driven stream of zstd frames), `BuildDerivation` (streamed), `QueryMissing`, `StoreInfo`, `GetBuildLog`.
  - A second service, `Scheduler`, has `Schedule` and `WorkerSession` for the farm.
- Transport: HTTP/2, TLS/mTLS, zstd on all traffic, with "A batch of paths shares a zstd stream, so the compression window spans all its NARs" (README).
- Round trips (docs/latency.md):
  - Substitution is "connection setup + 1 RTT + transfer time", with `FetchNars` on 4 connections by default.
  - Upload is "2 RTT total".
- It is not an HTTP binary cache. Its `read-only` role can act as a substituter (`nix copy --from`, substituters) over `grpc://`.
- Formal spec: `spec/scheduler.qnt` and `spec/push.qnt` (Quint), checked in CI (`spec` check in nix/checks.nix).

## 3. Install and use on NixOS

- Not in nixpkgs (code search "nix-grpc-store" in NixOS/nixpkgs: 0 hits). It ships as a flake.
- README "Quick start (NixOS)", copied:
  ```nix
  # flake.nix inputs
  nix-grpc-store.url = "github:Mic92/nix-grpc-store";

  # server
  imports = [ nix-grpc-store.nixosModules.server ];
  services.nix-grpc-daemon.enable = true;
  services.nix-grpc-daemon.tls = { certFile = ./server.pem; keyFile = ./server.key; };

  # client
  imports = [ nix-grpc-store.nixosModules.client ];
  programs.nix-grpc-store.enable = true;
  ```
- Server options (nixos/common.nix, CONFIRMED by listing `mkOption` names under `services.nix-grpc-daemon`):
  - basics: `enable`, `package`, `trustClients`, `listen`, `idleTimeout`, `logLevel`, `workerName`, `metricsListen`, `proxySocket`
  - TLS: `tls.{certFile, keyFile, clientCaFile, clientSpiffeBundlesFile}`
  - access: `accessRules` (`{ cn; role; }`), `anonymousRole`, `trustedProxies`, `oidc`
  - farm: `roles`, `scheduler`, `schedulerTokenFile`, `advertise`, `extraSystems`, `maxJobs`, `lookupThreads`, `minFree`, `buildLogRetention`
  - other: niks3 settings, `flakelet.enable` (nixos/server.nix)
- Client options: `programs.nix-grpc-store.{enable, packageSet, package, daemonEgressPorts}` (nixos/client.nix). There is also a darwin module (`nixos/darwin.nix`) and an L7 balancer module (`nixos/lb.nix`).
- Remote builder (README):
  ```nix
  nix.buildMachines = [{
    hostName = "grpc://builder:50051";
    protocol = null;
    systems = [ "x86_64-linux" "aarch64-linux" ];
    maxJobs = 64;
  }];
  ```
- Manual use: `nix-grpc-daemon --listen 0.0.0.0:50051` on the server. On the client: `nix copy --to 'grpc://builder:50051?insecure=1' ./result`. The client needs `plugin-files` or the `nix-with-plugin` wrapper. `nix-grpc-store.lib.wrapNix pkgs pkgs.nix` and `lib.nixToolsWithPlugin pkgs` wrap nix, nix-eval-jobs and nix-fast-build.
- Trust model (README): clients act as the unprivileged `nix-grpc-daemon` user. Remote-builder use needs `trustClients = true` or the `trusted` role, because the inputs it receives are unsigned.

## 4. Compatibility with CppNix and Lix

- **Client plugin, CppNix:** nix/packages/default.nix builds "One plugin per supported Nix release". It keeps the nixpkgs `nixVersions.nix_X_Y` attributes where `versionAtLeast ... "2.31"` and `libs ? nix-store`, with the comment: "2.31 is the oldest release with ParsedURL::Authority and StoreConfig::getReference(), which the plugin relies on". The default plugin is built against a pinned Nix master (`nix-git.json`: NixOS/nix rev 7dc6d7f2, version `2.37.0pre20261122`). So **CppNix ≥ 2.31 only** (CONFIRMED from source).
- **Lix:** no Lix build in the package set (the filter only matches `nix_[0-9]+_[0-9]+` names). Issue/PR search for "lix" finds one unrelated hit (#271). **Not supported on the client.** **UNKNOWN** whether `nix-grpc-daemon` works with a Lix `nix-daemon` behind it. No test or statement was found.
- Determinate Nix: not mentioned. **UNKNOWN.**
- Tests: about 40 entries under `tests/`. They include NixOS VM tests:
  - `vm` and `vm-upload` (nixos-test.nix)
  - `acme-vm`, `farm`, `tunnel`, `flakelet`, `helm`, `k3s`
  - `exit-stress`, `sanitize-smoke` (ASan), `fuzz`, `clang-tidy`
  - many C++ unit tests (nix/checks.nix and the tests/ listing)
  - CI is buildbot-nix (`buildbot-mic92`). At HEAD 266a14c, check runs show `buildbot/nix-build` success, `buildbot/nix-eval` success and GitHub Actions builds for x86_64/aarch64 succeeded (`gh api repos/Mic92/nix-grpc-store/commits/<sha>/check-runs`, CONFIRMED). **ASSUMED** that nix-build covers the VM tests. I did not open the buildbot job list.

## 5. Features, performance, limitations, maintenance

- Features (README, SELF-REPORTED):
  - mTLS, SPIFFE IDs, OIDC bearer tokens (same schema as niks3), roles `read-only` / `write` / `trusted`, envoy `x-forwarded-client-cert` support.
  - Prometheus metrics, a per-RPC logfmt access log.
  - A fair-share farm scheduler, builders behind NAT via tunnels, a Helm chart, niks3 cache publishing.
- **Performance:**
  - `nix copy` chart (docs/bench.png, viewed this session). Setup: "101-path, 411 MB closure ... ~47 ms RTT, with 10 interleaved runs per transport", dated 2026-08-15. Results: grpc 3.7 s, `https://cache.thalheim.io` 3.1 s, `ssh-ng://` 19.4 s.
  - That is **MEASURED by the author on his own hosts**. Raw data isn't committed, only the PNG. The script is `scripts/bench-transports.py`.
  - From the rounded bar labels the gap is about 5.2x. The README says 5.5x. A static HTTP cache is still faster (README admits this).
  - "Copying 200 small paths at 50 ms RTT takes 1.3 s. A client that needs a round trip per path takes 11.8 s" is SELF-REPORTED. It is backed by a VM benchmark check, `nix build .#bench-latency` (tests/latency-test.nix). No output was fetched.
  - Remote builds: "grpc is 1.4x faster than `ssh-ng://` in hook mode", and comparable in direct mode (docs/bench-builds.png, not viewed).
  - "has run on clusters of 400 to 500 machines" is SELF-REPORTED with no public evidence.
- Limitations:
  - It needs the plugin loaded into every client Nix, which ties it to the CppNix version.
  - The server's capabilities are those of the uid running `nix-grpc-daemon`.
  - The README says remote-builder use gives every authenticated client trusted-user power unless access rules are used.
- Maintenance (CONFIRMED via API):
  - v1.0.0 released 2026-11-28 after six 0.3.0 betas. `.version` reads `1.0.0`.
  - 2 open issues, 8 closed issues, 365 closed PRs.
  - 143 open PRs, of which 139 are by ConnorBaker. The sample checked (#527-#531) are drafts in a stacked series.
  - The project is 5 months old, which makes "Stable" a self-label on a young codebase.

## 6. License

MIT (GitHub API `spdx_id: MIT`, LICENSE 1071 bytes).

## 7. When to pick it, when not

- Pick it when:
  - You copy closures or run remote builds over WAN links where `ssh-ng://` round trips hurt.
  - You want PKI/OIDC auth instead of SSH keys.
  - You want a multi-builder farm without Hydra.
  - All clients run CppNix ≥ 2.31 and can load a plugin.
- Don't pick it when:
  - You are on Lix (no client plugin).
  - You only need to serve a cache to stock Nix clients. A plain HTTP cache (harmonia, nginx, S3) needs no client plugin and is still faster in the author's own chart.
  - You can't add a flake input (not in nixpkgs).
- Relation to the binary caches here: it complements harmonia and nix-serve-ng rather than competing with them. The same author recommends HTTP caches for download-only use.

## Gaps

- No buildbot job list or VM test logs opened. VM test coverage on HEAD is ASSUMED from the `buildbot/nix-build` success.
- Not confirmed which software serves `https://cache.thalheim.io` in the benchmark.
- Lix and Determinate daemon behind `nix-grpc-daemon`: no data.
- bench-builds.png not viewed, so the 1.4x figure is README text only.
