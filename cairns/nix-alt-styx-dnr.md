+++
name = "nix-alt-styx-dnr"
description = "Styx (dnr) -- component (substituter), last commit 2026-09-27"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "component-substituter"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# Styx (dnr)

class: component (substituter) | report status: active | runnable CLI: yes | in nixpkgs: no (nixpkgs `styx` is the unrelated static-site generator)

live repo status, read 2026-12-08T04:01:28Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-11-01T00:25:12Z", "last_commit": "2026-09-27T07:21:58Z", "default_branch": "main", "stars": 224, "fork_of": null, "license": "GPL-2.0"}`

## discovery report entry

- **URL:** https://github.com/dnr/styx. "alternate nix substitution", Go, GPL-2.0, 224 stars. Last commit 2026-09-27 (GH API).
- "downloads data on-demand, stores common chunks of data only once… differential compression" (README).
- nixpkgs `styx` 0.7.5 is the unrelated static site generator (`meta.homepage` styx-static.github.io).

## deep dive (82-styx.md, subagent report, URL per claim)

# 82. Styx (dnr/styx)

Everything here was fetched on 2026-12-07/08 UTC through `gh api`, the Discourse JSON API, the NixCon pretalx schedule export and the torvalds/linux tree via `gh api`. Labels: **MEASURED**, **SELF-REPORTED**, **CONFIRMED** (checked this session), **ASSUMED**, **UNKNOWN**.

Name collision: nixpkgs `styx` 0.7.5 is the unrelated static site generator (`homepage = "https://styx-static.github.io/styx-site/"`). nixpkgs `styx-cli` is bearcove's "Document language for mortals" (pkgs/by-name/st/styx*/package.nix). Neither is this project.

## 1. What it is, who runs it, why

- Repo: https://github.com/dnr/styx. Description: "alternate nix substitution". Go, GPL-2.0, 224 stars, 4 forks, created 2024-02-13 (`gh api repos/dnr/styx`).
- Author: dnr (David Reiss, named on the NixCon 2025 schedule). Sole contributor: dnr with 412 commits (`gh api repos/dnr/styx/contributors`).
- In their words (README, https://github.com/dnr/styx/blob/main/README.md):
  > "Styx is an alternate binary substitution mechanism for Nix. It downloads data on-demand, stores common chunks of data only once to reduce local disk usage, and uses differential compression to reduce bandwidth usage."
  > "It's currently quite experimental, though the basic features are working."
- Why: a full xz NAR "can only eliminate redundancy within the package, not across packages or versions of a package". The successor to the author's nix-sandwich (differential NAR downloads).
- Status in the author's words: "It's a hobby project for the moment" (Discourse, 2024-05-28, https://discourse.nixos.org/t/45579, post 7). "Don't do this on a production system" (README).
- NixCon 2025 talk: "Styx: Faster substitution, less disk space", David Reiss, 2025-09-06, https://talks.nixcon.org/nixcon-2025/talk/TQSJBE/. Its abstract promises "performance numbers". No recording was found on media.ccc.de: the nixcon2025 conference API lists 42 events and none is this talk.

## 2. Architecture

- It is not a binary cache server and not a daemon-protocol implementation. It is a **substituter plugin in the local Nix daemon (via a patch), plus a local Go daemon, plus cloud services** (README "Overall design").
  - Local: the Styx daemon, BoltDB, and the kernel EROFS + fscache + cachefiles on-demand mode.
  - Cloud (AWS Lambda + S3 in the reference deployment, `tf/` dir): a "manifester" turns NARs from a normal binary cache into manifests and content-addressed chunks, a "chunk differ" serves binary diffs, and there is a chunk store and a manifest cache.
- Flow (README): Nix still fetches the narinfo from a normal binary cache. Then, "if configured, it asks Styx to substitute it instead of downloading the nar file". Styx builds a per-store-path EROFS image from the manifest and mounts it on the store path. File data comes lazily through cachefiles from a shared "slab".
- Chunks are 64 KiB, 256 KiB or 1 MiB, and digests are a "192-bit prefix of SHA-256" (README "definitions").
- **Nix integration is a patch to CppNix** (CONFIRMED):
  - `patches/` holds `nix_2_18.patch`, `nix_2_24.patch` and `nix_2_28.patch`.
  - default.nix: `patchedNix = pkgs.nixVersions.nix_2_28.overrideAttrs (prev: { patches = prev.patches ++ [ ./patches/nix_2_28.patch ]; ...` with a `# TODO: switch to nixVersions.stable` comment.
  - The patch touches `substitution-goal.cc`, `gc.cc`, `local-store.cc`, `globals.hh` and adds `styx.cc`/`styx.hh`. It adds nix.conf settings `styx-ondemand`, `styx-materialize` and `styx-substituters`.
- Security model (README "Security"):
  > "the manifester verifies the nar hash, and then signs the manifest with its own key ... **the end user needs to trust the manifester**, in addition to the nar signer as usual."
  Chunks are content-addressed, so the chunk store and differ need no trust.
- Modes: on-demand EROFS mount; `styx prefetch`; `materialize` (copies onto a real filesystem, sharing extents on btrfs/XFS); `vaporize` (imports existing paths into the slab); `styx gc` ("*This is only lightly tested.*").

## 3. Install and use on NixOS

- Not in nixpkgs (code search for "dnr/styx" in NixOS/nixpkgs: 0 hits). It ships its own NixOS module at `module/default.nix`.
- README example, copied:
  ```nix
  imports = [
    "${fetchTarball "https://github.com/dnr/styx/archive/release.tar.gz"}/module"
  ];
  services.styx.enable = true;
  nix.settings.styx-ondemand = [ "list" "of" "package" "name" "regexp-.*" ];
  nix.settings.styx-materialize = [ ".*" ];
  ```
  Then run `StyxInitTest1`, or `styx init --params=https://styx-1.s3.amazonaws.com/params/test-1 --styx_pubkey=styx-test-1:bmMrKgN5yF3dGgOI67TZSfLts5IQHwdrOCZ7XHcaN+w=`.
- Module options (CONFIRMED, module/default.nix):
  - `services.styx.{enable, enablePatchedNix, enableNixSettings, enableStyxNixCache, enableKernelOptions, publicCommands, package, includeSpin}`
- What `enable` does:
  - Sets **`nix.package = styx.patchedNix`**, which replaces the system Nix.
  - Adds `substituters = [ "http://localhost:7444/" ]` and `styx-substituters = [ "https://cache.nixos.org/" ]`.
  - Adds an S3 binary cache `https://styx-1.s3.amazonaws.com/nixcache/` with key `styx-nixcache-test-1:...`.
  - Asserts the kernel is 6.8 or newer and turns on `CACHEFILES_ONDEMAND` and `EROFS_FS_ONDEMAND` via `boot.kernelPatches` (a custom kernel build).
  - Runs `styx daemon` under `unshare -m`.
- The default cloud services are the author's own AWS account: "I may turn it off or break it at any time" (README). Terraform to self-host is in `tf/`.
- The module does `import ../. { inherit pkgs; }`. So `patchedNix` comes from **your** nixpkgs `nixVersions.nix_2_28`.
  - nixos-26.05 still has `nix_2_28`.
  - nixpkgs master has `nix_2_28 = throw "nix_2_28 has been removed. use nix_2_34."` (pkgs/tools/package-management/nix/default.nix line 269, CONFIRMED).
  - So the module is **ASSUMED to fail evaluation on nixpkgs master/unstable**. That is inferred from source; I did not evaluate it.

## 4. Compatibility with CppNix and Lix

- CppNix: only patched 2.18, 2.24 and 2.28 builds exist (CONFIRMED, patches/). A stock Nix won't talk to Styx at all. Styx needs its patched Nix as the local daemon.
- Lix: no patch, no mention in the repo. The author in 2024: "so far I integrated Styx with Nix 2.18, but I'm very open to integration with other implementations" (Discourse post 1). **Not supported.**
- Upstream integration: dnr in issue #2 (2025-07-21): "I don't think the Nix team (or any fork of Nix) would accept those patches in their current form: they're a quick hack". A plugin mechanism would need an RFC, "maybe 2-3 years".
- Tests: there are 15 Go integration tests in `tests/` (e.g. `gc_test.go`, `materialize_test.go`, `vaporize_test.go`), run in a VM with `testvm`, or `testlocal` on a custom kernel (README). There is no GitHub Actions workflow. "Charon" CI (`ci/`) runs on the author's infrastructure. **No public test results found.**

## 5. Features, performance, limitations, maintenance

- **Hard blocker, kernel (CONFIRMED in mainline):** Linux removed the EROFS fscache backend.
  - torvalds/linux commit c37460cd9b (2026-06-22), "erofs: remove fscache backend entirely": "this feature has been deprecated for almost two years ... I hope this patch can be merged into Linux 7.2".
  - `fs/erofs/fscache.c` exists at tag v7.1 and is absent at v7.2 (`gh api repos/torvalds/linux/contents/fs/erofs/fscache.c?ref=v7.2` → 404).
  - Styx's `release` branch commit (2026-08-15): "ci: switch back to default kernel, fscache is going away soon 😢", with the comment "erofs fscache ondemand is removed in 7.2, use default kernel until we remove support".
  - So **Styx on `main`/`release` only works on kernels ≤ 7.1**.
- Rewrite in progress, unreleased: branch `file-dev` is 73 commits ahead of main (last commit 2026-10-31). The work there is "slabs", forked go-nbd, devmapper and loopback devices. An older `file-fanotify-dev` branch stopped on 2025-10-12. dnr in 2024 favoured fanotify pre-content plus file-backed EROFS (Discourse post 15).
- Performance:
  - Bandwidth and disk savings are **SELF-REPORTED only**. The README says "(Benchmarks TBD)" and "Cost of server components: TBD".
  - A branch `nixcon-2025-talk-experiments` exists ("various stuff to get stats for talk", 2025-09-04), but no published numbers were found.
- Other features: diffing through gzip (man pages) and xz (kernel modules) by recompressing. zstd-compressed NARs are accepted by the manifester (commit 2026-07-20).
- Limitations (README and Discourse):
  - It can't be used for packages needed early in boot (fscache needs the daemon running to mount).
  - The cachefiles fd must survive in the systemd fd store.
  - Manifester trust is required.
- Maintenance (CONFIRMED via API):
  - Last main commit 2026-09-27. Last push (file-dev) 2026-11-01.
  - 2 issues total (#1 closed, #2 open). One contributor.

## 6. License

GPL-2.0-only (README "License"). The author says it "incorporates bits of code from Linux so it could be considered a derived work". `common/errgroup` is BSD. In issue #2 a user asked for LGPL-2.1+ for Nix compatibility, and dnr said "open to changing the licensing but it seems way premature".

## 7. When to pick it, when not

- Pick it only to experiment, on a test machine with a ≤ 7.1 kernel and a custom kernel config, if you accept replacing the system Nix with a patched CppNix 2.28 and trusting the author's AWS manifester (or running your own).
- Don't pick it:
  - On Lix.
  - On kernel 7.2 or newer.
  - On nixpkgs unstable (nix_2_28 is removed).
  - For anything production.
  - If you need measured savings.
- It is not comparable to harmonia or nix-serve-ng. They serve a store over HTTP. Styx changes how the client side substitutes, and still needs a normal binary cache upstream for narinfo and NARs.

## Gaps

- No recording, slides or numbers from the NixCon 2025 talk were found.
- I did not evaluate the module against nixpkgs master. The eval failure is inferred.
- No test-run output (Charon CI or testvm) was found.
- Not checked: whether the `file-dev` rewrite still needs a patched Nix, and what kernel features it needs.
