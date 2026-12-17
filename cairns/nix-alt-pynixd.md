+++
name = "nix-alt-pynixd"
description = "pynixd -- component (daemon proxy), last commit 2026-12-08"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "component-daemon-proxy"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# pynixd

class: component (daemon proxy) | report status: active | runnable CLI: yes | in nixpkgs: no

live repo status, read 2026-12-08T04:01:21Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-08T01:14:48Z", "last_commit": "2026-12-08T01:12:31Z", "default_branch": "main", "stars": 6, "fork_of": null, "license": "Apache-2.0"}`

## discovery report entry

- **URLs:** https://github.com/nixidae/pynixd, https://nixidae.github.io/pynixd/
- Python, Apache-2.0. Last commit 2026-12-08 (GH API).
- "A Nix daemon protocol proxy and distributed build cache… Implements the Nix daemon wire protocol over SSH" (README).

## deep dive (72-pynixd.md, subagent report, URL per claim)

# 72. pynixd

Everything here was fetched on 2026-12-07/08 UTC through `gh api` (repos nixidae/pynixd and nixidae/nixidae, including the Actions API). Labels: **MEASURED**, **SELF-REPORTED**, **CONFIRMED** (checked this session), **ASSUMED**, **UNKNOWN**.

## 1. What it is, who runs it, why

- Repo: https://github.com/nixidae/pynixd. Docs: https://nixidae.github.io/pynixd/. GitHub description: "Nix daemon protocol in Python". Python, 6 stars, 0 forks, created 2026-03-23, last push 2026-12-08 (`gh api repos/nixidae/pynixd`).
- Who:
  - The single contributor is Lillecarl, with 3887 commits (`gh api .../contributors`).
  - The README credits sponsorship to Dynamist ("This project is made possible by Dynamist", https://dynamist.se/).
  - The repo is an export of the nixidae/nixidae monorepo. Recent commits are all "Lock the sources at nixidae <sha>", and nixidae/nixidae runs a "josh export" workflow (`gh api repos/nixidae/nixidae/actions/runs`).
- In their words (README, https://github.com/nixidae/pynixd/blob/main/README.md):
  > "Built by me with a bunch of AI models"
  > "A Nix daemon protocol proxy and distributed build cache implemented in Python using AsyncSSH. pynixd acts as an intermediary between Nix clients and remote builders, providing query caching, build deduplication, and intelligent scheduling across multiple build backends."
- Positioning: "`pynixd` is preparing to be the daemon-service project under the broader `nanopynix` Python-and-Nix umbrella" (README; docs/umbrella.md).

## 2. Architecture

- From docs/architecture.md (https://github.com/nixidae/pynixd/blob/main/docs/architecture.md):
  > "pynixd serves the Nix daemon protocol, from version 1.35. It answers what it can from its own store engine, and gives the rest to a Nix daemon under it. With `daemon = false` there is no daemon, and pynixd answers everything (nixidae/nixidae#1155)."
- Three packages:
  - `nix-daemon-protocol`: "Declarative, transport-neutral Python codecs for Nix daemon protocol versions 1.35 through 1.38". Pydantic models generate the wire encoders and decoders (nix-daemon-protocol/README.md, docs/daemon-protocol/index.md).
  - `pynixd-store`: "the engine: Nix's `LocalStore` in Python, and the local builder".
  - `pynixd`: the server.
- Transports:
  - Unix socket (`pynixd/unix_server.py`)
  - SSH server via AsyncSSH, so Nix clients reach it as `ssh-ng://`
  - reverse builders
  - an HTTP binary cache (`pynixd/http_server.py`) "serves a binary cache and the metrics, not the protocol"
- Per-operation routing (`pynixd/op_routes.py`): `daemon`, `shadow` ("both answer, and the two answers are compared") or `pynixd`.
- Backend stores:
  - daemon-protocol stores: `ssh-subprocess` (`nix-daemon --stdio`, "recommended"), `ssh-socket`, `local-socket`, `local-subprocess`
  - binary-cache stores: HTTP, local, S3
- Features listed (README):
  - build deduplication of concurrent identical derivations
  - locality-aware multi-backend scheduling
  - local query cache for `IsValidPath`, `QueryPathInfo` and `NarFromPath`
  - proactive input prefetch
  - an optional HTTP binary cache with basic auth
- The source tree also has `reapi/`, `reapi_runner.py` and `tests/buildbarn` (Bazel Remote Execution API / Buildbarn integration) and `nix/krun` (libkrun). I did not read these.

## 3. Install and use on NixOS

- Not in nixpkgs (code search "pynixd" in NixOS/nixpkgs: 0 hits).
- docs/getting-started.md, copied:
  ```nix
  { pkgs, ... }:
  let
    pynixd = import (builtins.fetchTarball "https://github.com/nixidae/pynixd/archive/main.tar.gz") {
      inherit pkgs;
    };
  in
  {
    imports = [ pynixd.nixosModules.default ];
    services.pynixd = {
      enable = true;
      package = pynixd.packages.pynixd;
    };
  }
  ```
  The flake form takes `inputs.pynixd.nixosModules.default` and `inputs.pynixd.packages.${system}.pynixd`.
- Modes (docs/getting-started.md; nix/nixos/default.nix, CONFIRMED):
  - `services.pynixd.mode = "beside"` (default): pynixd has its own socket. Clients select it with `--store unix:///run/pynixd/pynixd.sock`.
  - `"replace"`: pynixd takes nix-daemon's socket and runs nix-daemon behind it as `nix-daemon-upstream`. The module disables `systemd.sockets.nix-daemon` and `systemd.services.nix-daemon` (lines 85-86).
- Other option names seen in nix/common.nix: `enable`, `mode`, `package`, an HTTP block with `enable`, `port`, `listenAddress` and `openFirewall`, and `settings`. There is also a `fallback` option in the NixOS module. I did not read the full option docs page.
- Non-NixOS (README): `pip install .`, `PYNIXD_BACKEND_FILE=... python -m pynixd`. Then on the client: `nix build --builders ssh-ng://localhost?port=2234 ...`. Env vars include `PYNIXD_HOST`, `PYNIXD_PORT` (2234), `PYNIXD_HTTP_PORT` and `PYNIXD_HTTP_PRIORITY` (30).
- Python requirement mismatch: the README says "Python >= 3.12", pyproject.toml says `requires-python = ">=3.13"`.

## 4. Compatibility with CppNix and Lix

- Protocol range: 1.35-1.38. From docs/daemon-protocol/index.md:
  > "1.35 is the floor for a client, a store and a builder alike: Lix and nixbuild.net speak it. Fast in-memory compatibility tests run every protocol boundary in that interval. Real-daemon tests run the current Nix protocol, and **no real-daemon test runs 1.35**."
- **CppNix: MEASURED only by its own suites, which are currently failing.**
  - tests/suites.toml defines `unit`, `protocol`, `functional`, `differential`, `client` and `parity` suites. The `client` suite runs "Nix's client code (huggorm) against `nix daemon` and pynixd", with extended lanes `["nix_2_34", "git", "determinate"]` and default lane nix_2_35.
  - The monorepo workflow `pynixd: tests` (nixidae/nixidae workflow id 384426848) has 751 runs and 215 successes.
  - The last success was 2026-11-01. The last 30 runs are 28 failures and 2 cancelled (`gh api .../actions/workflows/384426848/runs`).
  - On the newest run the failing steps are "Functional tests" and "Build the suite for nix 2.35".
  - `pynixd: extended`: 24 failures and 6 successes in the last 30, last success 2026-11-19.
- **Determinate Nix:** there is a `determinate` lane in the extended client suite. Results are not broken out per lane in what I fetched: **UNKNOWN**.
- **Lix:** only the in-memory codec tests cover protocol 1.35. By the docs' own statement there is no real-daemon test. Monorepo issue search "pynixd lix" found nothing Lix-specific. **Not tested against a real Lix daemon (SELF-REPORTED by the docs).**

## 5. Features, performance, limitations, maintenance

- Performance: I found no published numbers. `nix-daemon-protocol/benchmarks/serde.py` and `loadtest/` exist, and docs/index.md says the designs are "options weighed against measurements", but I read no measurement output. **UNKNOWN.**
- Limitations and risks:
  - The README's own disclosure that it was built with AI models.
  - It is a single-maintainer project.
  - CI has been red since 2026-11-01.
  - Real-daemon coverage is CppNix-only.
  - The `replace` mode puts a Python process in front of every Nix client on the box.
  - The "daemonless" mode is an open "moonshot" (nixidae/nixidae#1155, open).
- Maintenance (CONFIRMED via API):
  - Very active: 3887 commits in about 8.5 months.
  - 0 issues and PRs on the pynixd repo. Tracking happens in nixidae/nixidae.
  - Version `0.1.0` in pyproject.toml. No releases.

## 6. License

**Conflicting.** The LICENSE file is Apache License 2.0, pyproject.toml has `license = "Apache-2.0"`, and the GitHub API shows Apache-2.0. The README ends with "## License — MIT". Treat it as Apache-2.0, since the license file and package metadata agree, and note the README error.

## 7. When to pick it, when not

- Pick it to experiment with:
  - a Python-hackable daemon proxy in front of `nix-daemon`
  - build dedup and scheduling across SSH builders
  - comparing daemon answers (`shadow` routing)
  - research on a daemonless store
- Don't pick it for production or as the system daemon (`mode = "replace"`). The reasons: CI is currently failing, it is version 0.1.0, nothing is packaged in nixpkgs, there is no real Lix test, and the README discloses it is AI-built.
- For remote building or copying over WAN, nix-grpc-store (90-nix-grpc-store.md) is the more mature alternative. It is v1.0.0 with green CI at HEAD, but CppNix-only.

## Gaps

- I did not open CI logs (forbidden: big files), so the failure cause is unknown beyond the step names.
- Not read: the full options doc, the reapi/buildbarn integration, the HTTP cache implementation details (compression, signing).
- No per-lane (nix_2_34 / git / determinate) results.
- I did not fetch the nixidae.github.io rendered docs. The source markdown was read instead.
