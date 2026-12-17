+++
name = "nix-alt-nix-super"
description = "Nix Super -- cppnix-fork, last commit 2026-05-13: an \"upstream-tracking fork of Nix that includes various patches, some controversial in nature and not fit for Nix upstream\". Patches include:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "cppnix-fork"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# Nix Super

class: cppnix-fork | report status: active (slow) | runnable CLI: yes | in nixpkgs: no

live repo status, read 2026-12-08T04:00:28Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-07-02T13:06:01Z", "last_commit": "2026-05-13T21:21:37Z", "default_branch": "master", "stars": 93, "fork_of": null, "license": "LGPL-2.1"}`

## discovery report entry

- **URLs:** https://github.com/privatevoid-net/nix-super. Homepage field points to https://forge.privatevoid.net/max/nix-super, not fetched. Discourse also cites https://git.privatevoid.net/max/nix-super.
- **Language / license:** C++, LGPL-2.1.
- **Status:** active, slow. GH API last commit 2026-05-13 "Merge remote-tracking branch 'nixos/master'". Pushed 2026-07-02.
- **What:** an "upstream-tracking fork of Nix that includes various patches, some controversial in nature and not fit for Nix upstream". Patches include:
  - nix-dram's default-flake patch
  - flakes, nix-command and fetch-tree on by default
  - `reject-flake-config`
  - non-trivial `flake.nix` inputs
  - activatables

  Source: README.
- **CLI / nixpkgs:** yes (flake). nixpkgs `nix-super` attr: no.

## regrounded against the source (overrides the reports below where they disagree)

- 2026-12-07 TESTED: built github:privatevoid-net/nix-super/b327961 (reports 2.35.0pre20260513_b327961) and dumped it. With --option experimental-features "" it still runs `nix eval` and `builtins.getFlake` (got past the feature gate to an unlocked-ref error) while upstream nix 2.35.6 refuses with "nix-command is disabled": flakes/nix-command are hard-on, CONFIRMED.
- Dump delta vs his nix 2.35.6: builtins adds `super` (doc: "Used to determine if Nix Super is in use."); settings adds `reject-flake-config`, lacks `http3`; commands add `nix system {activate,apply,boot,build}`, `nix home {apply,build}`, `nix inate`, and keep `nix realisation` (no `store build-trace`). xp list identical to upstream 2.35.6.

## deep dive (03-nix-super.md, subagent report, URL per claim)

# #3 Nix Super (privatevoid-net/nix-super)

Researched 2026-12-07. Every claim has a URL or `gh api` path fetched this session. "Self-reported" means the project
says so and I found no independent evidence.

## 1. What it is, who runs it, why

- Repo: https://github.com/privatevoid-net/nix-super. Maintainer: Max, GitHub `max-privatevoid`, `(email omitted)`
  (`gh api repos/privatevoid-net/nix-super/commits/b327961d6b`, fields `.author.login` and `.commit.author.email`).
- The listed homepage https://forge.privatevoid.net/max/nix-super is a **pull mirror of the GitHub repo**. The Forgejo
  API returns `"mirror": true, "original_url": "https://github.com/privatevoid-net/nix-super"`
  (`curl https://forge.privatevoid.net/api/v1/repos/max/nix-super`).
- Why, in their words (README, `gh api repos/privatevoid-net/nix-super/readme`):
  > "This is an upstream-tracking fork of Nix that includes various patches, some controversial in nature and not fit for
  > Nix upstream."
- Update policy, in the maintainer's words (issue #8, 2023-02-19,
  https://github.com/privatevoid-net/nix-super/issues/8):
  > "The current update policy is 'I'll merge nixos/master every once in a while or if there's a shiny new feature
  > upstream that I want to use'."

  The same comment explains why it is a merge-fork and not a patch set:
  > "The original version of this project was a curated patchset (https://git.privatevoid.net/max/nix-super-archived). I
  > switched away from that model because fixing patch conflicts after updating the upstream rev was a tedious task."
- The same maintainer now also runs **Manix** (#6). Every Manix "misc features" commit is authored by `max-privatevoid`
  (see `06-manix.md`). Several Nix Super features have been re-ported there.

## 2. Architecture: patch set vs CppNix

- **Not a GitHub fork.** `gh api repos/privatevoid-net/nix-super` returns `"fork": false, "parent": null`, so the GitHub
  compare API across networks does not apply. The fork is maintained by merging `nixos/master` into it.
- **Upstream base.** The latest commit is `b327961d6b` (2026-05-13), "Merge remote-tracking branch 'nixos/master'". Its
  second parent is `b3b46091f6` (2026-05-12), and that commit exists in NixOS/nix (`gh api repos/NixOS/nix/commits/b3b46091f6`).
  - `.version` reads `2.35.0`.
  - `gh api repos/NixOS/nix/compare/2.35.0...b3b46091f6` returns `status=behind ahead=0 behind=274`. So the base is a
    **pre-2.35.0 master snapshot**. The upstream 2.35.0 tag is dated 2026-07-13.
  - `gh api repos/NixOS/nix/compare/b3b46091f6...master` returns "ahead_by 1512". **Upstream master is 1512 commits past
    Nix Super's base.**
  - Upstream released 2.36.0 on 2026-11-18 (`gh api repos/NixOS/nix/commits/2.36.0`). Nix Super has none of it.
- How I derived the patch set: `gh api 'repos/privatevoid-net/nix-super/commits?author=max-privatevoid'`, pages 1-2,
  non-merge commits only. I confirmed each feature in current `master` source via raw.githubusercontent.com.

| Feature | Introducing commit(s) | Where it lives now (master) | Notes |
|---|---|---|---|
| nix-dram default-flake installables (old variant: registry entry literally named `default`) | `47f5d658a5` "patch: nix-dram" (2022-02-21); `c6087c318f`, `9df3607c72` fixes | `src/libcmd/installables.cc` L621: `auto actualRef = isAttrPath ? "flake:default#" + prefixS : prefixS;` | README: "uses an older version of the patch, when the name of the default installable was not yet configurable" |
| `flakes`, `nix-command`, `fetch-tree` forced on | `244636e599` (2022-02-21), `cb263a33b9` (2023-05-04), `cb968c096f` (2023-12-05, adds FetchTree) | `src/libutil/configuration.cc` L553-561: `ExperimentalFeatureSettings::isEnabled` returns `true` for `Flakes`, `NixCommand`, `FetchTree` **before** consulting the setting | Hard-coded. Setting `experimental-features` cannot turn these off |
| `reject-flake-config` setting | PR #14 by eclairevoyant, merged `924eb1127a` (2024-02-16) | `src/libflake/include/nix/flake/settings.hh` L41-48 (default `false`); `src/libflake/config.cc` L80-83 (`warn("ignoring untrusted flake configuration setting ...")`) | Rejects **all** `nixConfig`, including whitelisted settings |
| Full thunk evaluation in `flake.nix` (inputs and top level may be non-trivial) | `8f9a499e4d` (2022-02-21); PR #12 (2023-06-22); `661b025c79` "libexpr: really forceValue everything"; PR #19 (2024-07-05) | `src/libflake/flake.cc` L69-72: `forceTrivialValue` is just `state.forceValue(value, pos)`. Upstream L110-114 only forces `if (value.isThunk() && value.isTrivial())` | Lockfiles from flakes that use this won't evaluate on stock Nix |
| Activatables + `nix system` (nixos-rebuild replacement) + `nix home` (home-manager CLI replacement) | `2b621c8a55`, `a2e3eee48f`, `f9717a9141` (2023-01-13) | `src/libcmd/activatables.cc`, `src/libcmd/include/nix/cmd/activatables.hh`, `src/nix/system.cc`, `src/nix/home.cc` | `system.cc` re-execs itself via `doas` then `sudo` when not root, writes `${nixStateDir}/profiles/system`, then runs `bin/switch-to-configuration` |
| `-C` / `--call-package FILE` | `11e229be73` (2023-06-28) | `src/libcmd/installables.cc` L230-240 | "The `callPackage` function is taken from `<nixpkgs>`. Implies `--impure`." |
| CLI overrides `--override`, `--override-pkg`, `--override-from`, `--override-attrs`, `--with`, `--apply-to-installable` | `78384699de`, `9e592b8085` (2022-02-21); `d78992dbff` factor-out | `src/libcmd/installables.cc` L242-288; `src/libcmd/modify-installables.cc` | `--override-from` exists in source but is **not in the README** |
| Extra env vars in `nix shell` (`XDG_DATA_DIRS`, `GI_TYPELIB_PATH`, `TERMINFO_DIRS`, ...) plus `IN_NIX3_SHELL=1` | `3fd4fd0d23` (2022-02-21); `4a9c72b389` (2024-07-23) | `src/nix/env.cc` (code search hit) | |
| `__super` builtin constant (`true`) | `1c49d1f82d` "patch: nix-super primop" | `src/libexpr/primops.cc` L5556 | Lets expressions detect Nix Super |
| Branding: `nix --version` prints "(Nix Super)"; verbose version lists features `super`, `nixos`, `home` | `4c28820dc0`, `16202da2b2`, `ce1a531c5a` | `src/libmain/shared.cc` L342-352 | Tools that parse `nix --version` may need care |
| `nix flake show` skips derivations for foreign systems | `bb60178483`, `6da4cc92d8` (2022-09) | not re-verified in current source | Upstream now has `--all-systems`. Behaviour overlap not checked |
| `external-helper-shell` meson option (busybox for the ssh helpers) | `e3c17c40a4` (2025-07-28) | `src/libstore/meson.build`, `src/libstore/meson.options` | Build-time option only |
| Binary cache in flake `nixConfig`: `https://cache.privatevoid.net`, key `cache.privatevoid.net:SErQ8bvNWANeAvtsOESUwVYr2VJynfuc9JRwlzTTkVg=` | `61feb89177` (2023-12-05) | `flake.nix` L2-5 | The cache is live: `curl https://cache.privatevoid.net/nix-cache-info` returns `StoreDir: /nix/store` |
| Named packages in `nix profile` | merged from `iFreilicht/profile-names-instead-of-index` (`a4a636c69d`) | now upstream | Upstream PR NixOS/nix#8678 merged 2023-12-21 (`gh api repos/NixOS/nix/pulls/8678`). No longer a delta |

### Dropped or stale features

- **`$` operator: removed.** On 2026-04-08, `d34d3c18c6` "remove apply-dollar tests" and `89b3e67eec` "readme: remove $
  operator" took it out. Current `src/libexpr/parser.y` has no `$` application rule; only `DOLLAR_CURLY` remains.
  Upstream PR NixOS/nix#5577 is `state=closed merged=false`.
- **`git+ipld` fetcher: README claim is stale.** The README still advertises "Support for the `git+ipld` fetcher scheme".
  - Code search `ipld repo:privatevoid-net/nix-super` finds only `README.md`.
  - `src/libfetchers/git.cc` on master has no `ipld`.
  - It was originally added in `6281f78ce2` (2022-06-17).
  - Treat it as **not present**.
- **`repl-flake`:** removed in `afffb6659d`, because upstream removed that experimental feature.

## 3. Install / use

- **Flake ref:** `github:privatevoid-net/nix-super`. The flake description is "The purely functional package manager - but
  super!" (`flake.nix` L7). The README has **no install section**.
- **NixOS:** no module. A user in issue #11 (https://github.com/privatevoid-net/nix-super/issues/11, user-reported, 2023)
  uses it as `nix.package`:
  ```nix
  (self: super: {
       nixSuper = inputs.nix-super.packages.x86_64-linux.default;
   })
  ```
  with "Set `nix.package` to `pkgs.nixSuper`".
- **Binary cache:** see the table above. It is only honoured if the user accepts flake `nixConfig` or adds it by hand.
- **Default flake:** "If you have an entry called `default` in your Nix registry, you can do things like:
  `nix shell jq gron kubectl`" (README). The README does not say how to create that registry entry.
- **Not packaged in nixpkgs.** Code search `"nix-super" repo:NixOS/nixpkgs` returns `total_count 0`.

## 4. Compatibility

- **Store and daemon:** the patch set does not touch the store or daemon protocol beyond the meson shell option. It is
  inherited CppNix master of 2026-05-12. ASSUMED compatible with a CppNix daemon of the same era; there is no test.
- **Flakes:**
  - Non-trivial `flake.nix` inputs only evaluate on Nix Super. Upstream errors on them. This is a source-level fact
    (compare `forceTrivialValue` above).
  - Bare attr-path installables change meaning versus stock Nix. Example: `nix build foo` means `flake:default#foo`, not a
    `foo` registry flake or a `./foo` directory.
- **Tests:**
  - Commit `3822d33277` "tests: disable some tests that fail with Nix Super" (2023-05-04).
  - `273ea104c8` "tests: fix flakes test for nix-dram" (2025-12-10).
  - So parts of upstream's suite are disabled or adapted.
- **CI evidence: none for code.**
  - The workflow `CI` (`.github/workflows/ci.yml`) is `state=active` and triggers on `push: master`.
  - But `gh api repos/privatevoid-net/nix-super/actions/runs` lists 28 runs, and every one is a Dependabot update.
  - `commits/master/status` returns `pending, 0` contexts.
  - So no build or test run is visible for the latest merge.
- **Self-reported:** "upstream-tracking". Evidence shows merges roughly every 4-6 months (2025-06-27, 2025-11-07,
  2025-12-10, 2026-04-08, 2026-05-13). That is not continuous tracking.

## 5. Features, limitations, issues, maintenance

- **Maintenance:**
  - Last commit 2026-05-13. `pushed_at` 2026-07-02 (a Dependabot branch).
  - 8 open issues and PRs (`gh api repos/privatevoid-net/nix-super`, `open_issues_count`). The open ones include:
    - #13, "Provide each feature a patch file to apply via overlays". SuperSandro2000: "for 3fd4fd0d23 I also need
      5d4161ea25 which requires some digging".
    - #20, "Apply patches to inputs".
    - Several Dependabot PRs.
  - 93 stars.
- **Limitations:**
  - Forced experimental features: flakes can't be disabled.
  - It is 1512 commits behind upstream master and misses all of 2.35.x/2.36.x, including any security fixes after
    2026-05-12. I did not check which CVEs that covers. See gaps.
  - No per-feature patch files, so you can't cherry-pick features onto stock Nix (issue #13).
  - Some features are already obsolete upstream (named profile entries).
- **Upstream build breakage leaks through.** Issue #11 (2023), maintainer: "Looks like this was an upstream build
  failure."

## 6. License

LGPL-2.1. Sources: `gh api repos/privatevoid-net/nix-super` returns `license.spdx_id=LGPL-2.1`, inherited from Nix.

## 7. When to pick it / when not

- **Pick it if** you want all of the following in one binary and accept a months-stale CppNix base:
  - `nix system` / `nix home` instead of `nixos-rebuild` / `home-manager`
  - `-C file.nix`
  - CLI `--override*` / `--with`
  - non-trivial flake inputs
  - a `reject-flake-config` hard switch
- **Don't pick it if:**
  - you need current upstream fixes, or a CI-evidenced build;
  - your flakes must stay evaluable by stock Nix, Lix or Determinate;
  - you rely on the advertised `git+ipld` or `$` features (gone).
- For a single feature, check whether nix-dram (#4: default flake as a setting, maintained per release) or Manix (#6: same
  author, current upstream base) already carries it.

## Gaps

- **Upstream security fixes missed since 2026-05-12:** not enumerated. Tried: only the commit-count compare. No CVE
  cross-reference done.
- **`nix flake show` foreign-system patch:** not re-located in current source. Not searched beyond the commit history.
- **Whether the cache.privatevoid.net binaries match `master`:** not checked. I did not query a narinfo for a specific
  output.
- **`nix home` command behaviour:** not read. Only `system.cc` was read.
- **`git.privatevoid.net/max/nix-super-archived` (old patch-set form):** not fetched.
