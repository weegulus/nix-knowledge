+++
name = "nix-alt-nix-dram"
description = "nix-dram -- cppnix-fork, last commit 2026-11-21: \"Nix with a modified frontend\". It adds a default flake for installables (`nix run hello`) and search tweaks (README)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "cppnix-fork"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# nix-dram

class: cppnix-fork | report status: active | runnable CLI: yes | in nixpkgs: no

live repo status, read 2026-12-08T04:00:28Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-11-21T15:34:20Z", "last_commit": "2026-11-21T15:32:43Z", "default_branch": "main", "stars": 87, "fork_of": null, "license": null}`

## discovery report entry

- **URLs:** https://github.com/dramforever/nix-dram (flake wrapper), patch branch https://github.com/dramforever/nix (branch `nix-dram`)
- **Language / license:** the wrapper repo shows Haskell/no license. The fork is C++ LGPL-2.1.
- **Status:** active. Wrapper last commit 2026-11-21 "Rebase 2.36.0". Fork last commit 2026-11-20 (GH API).
- **What:** "Nix with a modified frontend". It adds a default flake for installables (`nix run hello`) and search tweaks (README).
- **CLI / nixpkgs:** `packages.default` in the flake. nixpkgs: no.

## regrounded against the source (overrides the reports below where they disagree)

- 2026-12-08 TESTED: built github:dramforever/nix-dram/4454dd8 (reports nix 2.36.0+4) and dumped it. Delta vs upstream 2.36.0 from the dumps: settings add `default-flake`, `environment`, `binfmt-misc`; builtins, xp features, commands and every shared default identical. Matches the deep dive.

## deep dive (04-nix-dram.md, subagent report, URL per claim)

# #4 nix-dram (dramforever)

Researched 2026-12-07. Every claim has a URL or `gh api` path fetched this session.

## 1. What it is, who runs it, why

- **Repos:**
  - Flake wrapper: https://github.com/dramforever/nix-dram. Not a GitHub fork, no license field.
  - Patch source branches: https://github.com/dramforever/nix. A GitHub fork of NixOS/nix with default branch `nix-dram`
    (`gh api repos/dramforever/nix` returns `"fork": true, "parent": "NixOS/nix", "default_branch": "nix-dram"`).
- **Maintainer:** dramforever, a single person.
- **Why**, from the README (`gh api repos/dramforever/nix-dram/readme`):
  > "As a Nix Flakes user, I was constantly typing `nixpkgs` over and over again ... The Flakes version of Nix does not
  > have an idea of a 'default' flake of any sort."
  >
  > "This project is called `nix-dram` with the specific intention that it will *never* be official. This is just one
  > person, me, trying out one point in the design space."
- **Upstream history:** the README links the feature request NixOS/nix#4438 and says it "got immediately shut down". That
  issue is `state=closed` (`gh api repos/NixOS/nix/issues/4438`).

## 2. Architecture: patch set vs CppNix

- **It is a patch overlay on nixpkgs' Nix, not a source fork you build directly.** `flake.nix` in the wrapper
  (raw.githubusercontent.com/dramforever/nix-dram/main/flake.nix):
  ```nix
  make-nix-dram = { nix }: (nix.appendPatches [
      ./nix-patches/nix-dram-default-flake.patch
      ./nix-patches/nix-dram-search-meta.patch
      ./nix-patches/nix-dram-environment.patch
      ./nix-patches/nix-dram-binfmt-misc.patch
    ]).overrideAttrs (old: { name = "nix-dram-" + old.version; });
  nix-dram = final.make-nix-dram { nix = final.nixVersions.latest; };
  ```
- **Upstream version:**
  - Latest wrapper commit: `4454dd8820` "Rebase 2.36.0" (2026-11-21). It touched `flake.lock` and all four patches.
  - The locked nixpkgs is `2786a2a72088ecf32aea5b3ec52099e6a7cff78f`. In that rev,
    `pkgs/tools/package-management/nix/default.nix` L243 reads `latest = self.nix_2_36;`. So the build is
    **CppNix 2.36.x + 4 patches**.
  - The fork branch agrees. `gh api repos/NixOS/nix/compare/NixOS:master...dramforever:nix-dram` gives a merge base of
    `bada5b254b` "Bundle of fixes for release (#16844)" (2026-11-17). Ahead are the 2.36-maintenance commits plus the
    `88907193c5` merge, then the patch commits.
- **Patch set.** Each patch is a separate branch on dramforever/nix: `nix-dram-default-flake`, `nix-dram-search-meta`,
  `nix-dram-environment`, `nix-dram-binfmt-misc`. They are merged into `nix-dram` by `4a91879772`. Per-commit data comes
  from `gh api repos/dramforever/nix/commits/<sha>`.

| Patch file (wrapper `nix-patches/`) | Fork commit | Files | What it does |
|---|---|---|---|
| `nix-dram-default-flake.patch` (11732 B) | `de7c668ff3` "Support for default flake in new CLI" | `src/libcmd/installables.cc` +51/-7, `src/libcmd/include/nix/cmd/installables.hh` +11, `src/nix/search.cc` +29/-3, two tests | Adds the setting `default-flake` (`InstallablesSettings`, "The default flake URL when using the command line interface"). An installable matching the attr-path regex (`[a-zA-Z0-9_"-][a-zA-Z0-9_".-]*` plus optional `^outputs`) becomes `<default-flake>#<attrpath>`. If unset, it throws `UsageError` "...because the option 'default-flake' is not set". Shell completion is patched too. `nix search` takes a keyword only, with `-i/--installable` for the flake |
| `nix-dram-search-meta.patch` (1084 B) | `6901e786ae` "Generate metadata for nix search" | `src/nix/search.cc` +5 | `nix search --json` includes the whole `meta` attrset |
| `nix-dram-environment.patch` (6962 B) | `b122dc64e9` "Add environment config" | `src/libstore/globals.cc` +56, `globals.hh` +35, `tests/functional/environment.{nix,sh}` | Adds the setting `environment`: "`name=value`" or "`name`" (inherit). "If the user is trusted (see `trusted-users` option), the daemon will also have these environment variables set." Stated use: "setting `https_proxy` for fixed-output derivations and substituter downloads in a multi-user Nix installation" |
| `nix-dram-binfmt-misc.patch` (21222 B) | `e128bd70d2` (kernel feature check), `e7ca49bd85` (setting + builder), `927e9efb0e` (NixOS VM test `tests/nixos/binfmt-misc.nix` +200) | `src/libutil/linux/linux-namespaces.cc` +72, `src/libstore/include/nix/store/local-settings.hh` +57, `src/libstore/linux/build/linux-derivation-builder.cc` +185 | Adds the setting `binfmt-misc` (`platform=file` items, in systemd binfmt.d format). It sets up a per-build binfmt_misc in the sandbox via a "double-user-namespace trick". Requires Linux >= 6.7. On non-Linux it is "silently ignored". For non-sandboxed builds of a configured platform, "the build fails". Upstream PR NixOS/nix#15539 is `state=open merged=false`, updated 2026-11-20 |

- **Removed patches:**
  - `nix-flake-http-redirect.patch`: README says it was "merged into Nix as pull request #4595".
  - `nix-git-fetch-no-quiet.patch`: added `c3d5199bfd` 2025-08-08; `dc3e97cda1` "Remove now upstream patch" 2026-04-08
    (inferred from commit titles).
  - A test patch, "Add patch for stale-file-handle test 'failure'" (`020dfc3cfa`), is not in the current overlay list.
- **Extra flake outputs** (README "Contents of this flake"):
  - `nix-search-pretty` (Haskell, colorizes `nix search --json`)
  - `nix-search` (a wrapper over the two)
  - `nix-nar-listing`
  - `overlay`

## 3. Install / use

- **Flake ref**, from the README: "To use it, use the following Flake URL: `github:dramforever/nix-dram`". Also: "The
  modified Nix is available as `packages.default`". README example:
  ```console
  $ nix run github:dramforever/nix-dram -- --version
  ```
  The output shown there (`nix (Nix) 2.4pre20201205_a5d85d0`) is stale.
- **Overlay:** `overlay` exposes `make-nix-dram { nix }`, so you can patch a Nix of your choice. That is derived from
  `flake.nix`; the README does not document it. If you pass a Nix other than the one the patches were rebased on, the
  patches may not apply. ASSUMED, untested.
- **Config:** you must set `default-flake`, or bare attr-path installables error out. The maintainer recommends the form
  `default-flake = flake:nixpkgs`. In issue #12 they say `default-flake = nixpkgs` breaks `nix search`
  (https://github.com/dramforever/nix-dram/issues/12, still open).
- **CLI changes** (README tables):
  - `nix run hello` means `<default-flake>#hello`.
  - Use `blender#` or `flake:blender` for a registry flake.
  - Use `./result` or `result/` for a local path.
  - `nix search hello`, `nix search -i github:NixOS/nixpkgs hello`.
- **No binary cache.** `a1cb8f676c` "Remove nixConfig" (2026-03-27).
- **Not packaged in nixpkgs.** Code search `"nix-dram" repo:NixOS/nixpkgs` returns `total_count 0`.

## 4. Compatibility

- **Self-reported:** "These changes are *incompatible* but is predicted to minimally affect current usage." Also: "The
  documentation has *not* yet been changed to reflect the changes." (README)
- **Evidenced:**
  - Bare-word installables change meaning. Scripts that use `nix build foo` (registry) or `nix build some.dir` break.
  - `nix search` positional syntax changed: upstream `nix search nixpkgs hello` becomes `nix search hello`. So any script
    that calls `nix search FLAKE TERM` breaks.
  - Store and daemon: `environment` and `binfmt-misc` are daemon-side settings. A stock daemon will not know them, so a
    nix-dram client against a stock daemon would not get them. That is ASSUMED from the setting being in libstore
    globals; it is not tested.
  - Flake files and lockfiles are unaffected. No libflake changes.
- **CI:**
  - The latest commit `4454dd8820` has one check run, `check success`, completed 2026-11-21T15:58:31Z
    (`gh api repos/dramforever/nix-dram/commits/4454dd8820/check-runs`).
  - The workflow is `.github/workflows/check.yml`: `nix flake check -vL`, which builds `checks.*`. That includes the
    nix-dram package, so it runs Nix's own build-time tests.
  - `garnix.yaml` additionally builds `checks.x86_64-linux.*` and `checks.aarch64-linux.*`.
  - Issue #27, "Build is broken on actions" (2026-04), was closed by the maintainer with "Hasn't happened for a while?".

## 5. Features, limitations, issues, maintenance

- **Maintenance:** active and release-tracking. Commit titles:
  - "Rebase to 2.32" (2025-10-17)
  - "Update to 2.34.1" (2026-03-15)
  - "Rebase to 2.35.1" (2026-07-14)
  - "Rebase to 2.35.3" (2026-10-18)
  - "Rebase 2.36.0" (2026-11-21)

  It follows upstream **releases**, not master. The fork's `pushed_at` is 2026-12-04.
- **Open issues** (`gh api repos/dramforever/nix-dram/issues?state=all`):
  - #26 "nix-search-pretty broken" (maintainer: "Should probably rewrite it in Python")
  - #12 "`nix search` broken with registry refs" (2021)
  - #10 "use a list of flakes to build flat package namespace" (2021)
- **Limitations:**
  - The README is partly stale. It names `nix-binfmt-misc.patch` but the file is `nix-dram-binfmt-misc.patch`, and its
    `flake show` listing says 2.34.1.
  - Docs and manpages are unpatched.
  - The default-flake regex treats any dotted word as an attr path.

## 6. License

- The wrapper repo has no license file or field: `gh api repos/dramforever/nix-dram` returns `"license": null`. **The
  wrapper's own code (patches, Haskell tools) is unlicensed as published.**
- The patched program is Nix, LGPL-2.1 (inherited; the fork repo `dramforever/nix` is a fork of NixOS/nix).
- Whether the patch files are offered under LGPL: not stated. Not found.

## 7. When to pick it / when not

- **Pick it if** you want the smallest delta on current release Nix. It has four focused patches, is rebased within days
  of each upstream release, and has CI that builds and checks it. Pick it specifically for:
  - `nix run hello` without `nixpkgs#`
  - daemon-side `environment` (proxy vars for FODs/substituters)
  - per-build `binfmt-misc` emulation without a global binfmt registration
- **Don't pick it if:**
  - you share scripts with stock-Nix users (installable and `nix search` syntax diverge);
  - you need a clear license on the patches;
  - you want the patches but on Lix/Determinate. They target CppNix sources; porting is not claimed.

## Gaps

- **Exact nixpkgs Nix patch level** (`nix_2_36` -> 2.36.x point release) at the locked rev: not read. Only the `latest`
  alias was read.
- **Whether `make-nix-dram` applies to other `nixVersions`:** untested, no build allowed.
- **Garnix build results:** not fetched. Only the GitHub check run was read.
- **License intent for the patches:** not found. Tried the README and the repo license field.
