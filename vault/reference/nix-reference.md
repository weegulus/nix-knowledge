---
source: cairns/nix-reference.md
tags: [nix, nixos, nixpkgs, lib, builtins, noogle, lix, determinate, reference, hub, nix-ref]
type: reference
status: active
verified: 2026-12-08
---

# nix-reference

> Hub for the generated nix reference in this pack: every builtin, nix.conf setting, experimental and deprecated feature, CLI command and flag, repl command, store type, fetcher, nix/lix/determinate/nixpkgs/NixOS manual section, release note, nixpkgs lib function and data table, noogle page and Nix alternative, each with per-implementation availability across 8 dumped binaries. What is in it, how recall shows it, what is excluded and what is not verified.

## What is in it

A snapshot generated on 2026-12-08 from public sources. Every generated cairn carries the tag `nix-ref-generated`.
The hand-written lessons (traps, mechanisms, measured results) are listed in the last section of this cairn.

| kind | cairns | name pattern | source |
|---|---|---|---|
| builtins | 126 | `nix-builtin-<name>` | `__dump-language` plus `builtins.attrNames` with every experimental feature on, per implementation |
| nix.conf settings | 170 | `nix-setting-<name>` | `nix config show --json` with live values stripped, default per implementation |
| experimental features | 34 | `nix-xp-<name>` | `__dump-xp-features` plus everything each one gates |
| Lix deprecated features | 15 | `nix-dp-<name>` | `__dump-dp-features` |
| CLI commands, aliases, flag groups | 161 | `nix-cli-<cmd>`, `nix-cli-alias-<cmd>`, `nix-cli-flags-<group>` | `__dump-cli` plus alias tables read from each source tree |
| repl commands | 25 | `nix-repl-<name>` | `:?` piped into `nix repl` and `nix eval --debugger` |
| store types, fetchers | 19 | `nix-store-type-*`, `nix-fetcher-*` | `__dump-cli` |
| manual sections, glossary, env vars, release notes | 2683 | `nix-man-*`, `lix-man-*`, `determinate-man-*`, `nixsuper-man-*`, `manix-man-*`, `nixpkgs-man-*`, `nixos-man-*`, `nix-release-<impl>-<ver>` | every `.md` in each manual tree, split at headings, verbatim |
| nixpkgs lib | 742 | `nix-lib-<path>` | nixdoc, plus a lib walk for anything undocumented |
| lib data | 557 | `nix-lib-types-*`, `-licenses-*`, `-systems-examples-*`, `-platforms-*` | evaluated from the generating nixpkgs pin |
| noogle-only (pkgs.*, lib not in nixdoc) | 683 | `nix-pkgs-*`, `nix-lib-*`, `nix-noogle-*` | 2151 noogle.dev pages, nixpkgs master as noogle indexed it |
| Nix alternatives | 194 | `nix-alt-*` (plus `-adjacent-`, `-spin-`, `-lead-`) | discovery report, live status via API, 45 deep dives, regrounding notes |

## The 8 implementations dumped (the availability tables)

`nix 2.35.6+jobserver (live)` is the nix on the machine that generated this reference: 2.35.6 plus a local
`jobserver` patch, so the `jobserver` and `jobserver-slots` settings are that patch, not upstream (see
[[nix-impl-cppnix]]). The others are `nix 2.36.0`, `determinate 3.24.5-main.59ec5e4`, `lix 2.95.4`, `lix 2.96.0`,
`manix 2.37.0pre-5cc4538` (its full package fails its own `gc-transient` test, so the `nix-cli` attribute was
dumped), `nixdram 2.36.0-4` and `nixsuper 2.35.0pre-b327961`. Determinate, Nix Super, nix-dram and Manix were built
from source. The `nixpkgs 27.05pre1131287.78cc855faf43` pin named in the lib cairns is the nixpkgs revision the lib
cairns were generated from.

## How recall shows it

`cairn recall` prints the hand-written lessons first, ranked by name and tag over body, then
`--- reference (N generated matches, top 8) ---` with the generated hits. Any tag ending `-generated` goes in that
block. Mixing the two into one list pushed lessons out of the top 8 on most real queries, which is why they are split.

## Regenerating

The generator and its raw dumps are not part of this pack. The pack is the 2026-12-08 snapshot. Release notes and
manuals move on, so treat availability tables as dated and check the version of your own nix first (`nix --version`).

## Excluded

- NixOS module options (the roughly 20k `services.*` and friends).
- `lib.maintainers` (5389 entries) and `lib.teams` (106).
- Deep dives for NixNG, sixos, finix and SLAM: both attempts were stopped by Anthropic's safeguards. They have
  discovery-report cairns only.

## Not verified

- Darwin-only settings (for example `darwin-log-sandbox-violations`) are declared in source but absent from Linux
  dumps, so they have no setting cairn.
- noogle content reflects nixpkgs master on 2026-12-08, not the generating pin. Lib cairns from nixdoc and the walk
  are the generating pin.
- Determinate's manual `@docroot@` links are left raw because its manual host was not verified.
- Deep-dive and discovery content is subagent research with a URL per claim, regrounded only where a
  `regrounded against the source` section says so.

## Hand-Written Lessons

Traps, mechanisms and measured results, each dated by when it was last checked on the machine it came from. They are leads, not live state: reground one against your own system before acting on it (status `migrated` means exactly that).

- [[adguardhome-config-mechanics]] -- How the nixpkgs services.adguardhome module and AdGuard Home 0.107.78 treat config: no users block means an unauthenticated API, mutableSett
- [[age-post-quantum]] -- age has native post-quantum recipients since v1.3.0 via age-keygen -pq; PQ and classic recipients cannot be mixed in one file, but the rule 
- [[agenix-authoring]] -- Creating a new agenix secret and the four things that bite: the secrets.nix rule must exist before `agenix -e`, RULES defaults to ./secrets.
- [[agenix-pq-fido2]] -- Using agenix with only post-quantum age recipients (mlkem768x25519): hardware-key identities (age-plugin-fido2-hmac -pq) plus a host key fro
- [[agenix-secret-content-stale]] -- Changing an agenix secret's content (same .age path) does not restart the units that consume it on a NixOS switch, so the running system kee
- [[audacity-4-qt-6-12-build-broken]] -- audacity 4.0.0 does not build against Qt 6.12.0 in nixos-unstable as of 2026-10-21 (generated qmlcache code hits an ambiguous 'Type'), and t
- [[bun-standalone-nix]] -- Packaging a bun build --compile single-file executable for nix: set the interpreter, never set an RPATH (it segfaults the binary), and dontS
- [[cachix-measure-first]] -- Before standing up a binary cache for a project, measure your OWN output against the closure. A wrapper-and-script flake can have a few KB o
- [[comma-use-channel-trap]] -- comma silently ignores COMMA_NIXPKGS_FLAKE whenever NIX_PATH contains 'nixpkgs=', which is the default on NixOS. comma then resolves against
- [[dbus-servicedir-duplication]] -- NixOS scans dbus service files from both the aggregate system.path and every package's own dir, so many names are read twice and logged as '
- [[empty-grep-is-not-absence]] -- An empty search result is evidence about the SEARCH, not the world. grep -r skips symlinks and on NixOS /etc is almost entirely symlinks int
- [[eval-the-nix-before-calling-it-right]] -- A nix edit is not right until the host toplevel EVALUATES. A formatter, a tool's own config validator and a string eval of the snippet all p
- [[flake-eval-tracked-files-only]] -- Flake eval copies the git tree into the store, so .# only sees git-tracked files; gitignored or untracked files are invisible to it while a 
- [[fzakaria-blog-index]] -- Catalog of 146 posts on fzakaria.com (2020-03 to 2026-08) with a one-line lesson each and the exact URL, by Farid Zakaria (Nix/CppNix contri
- [[fzakaria-elf-linking-cost]] -- The measured cost of dynamic linking in a store-based system: RUNPATH search is a stat storm and symbol relocation is O(R + nr log s) with a
- [[fzakaria-flakes-critique]] -- What flake follows does (faster, less correct) and its measured cost: the median flake pins a nixpkgs 506 days stale today but only 17 days 
- [[fzakaria-guix-nix-interop]] -- guix-transfer: a .drv does not know which language emitted it, so rewriting /gnu/store to /nix/store and swapping builtin:download for built
- [[fzakaria-jvm-reproducibility]] -- Getting the JVM to behave under Nix: JARs are ZIPs so they are not bit-reproducible, the JVM hardcodes /usr/lib64 into java.library.path whe
- [[fzakaria-method]] -- Working habits visible across Farid Zakaria's 146 blog posts: smallest reproducer first, read the source instead of guessing, publish the ne
- [[fzakaria-nix-binary-cache]] -- The Nix binary cache HTTP protocol reverse-engineered from cache.nixos.org: narinfo fields, NAR, nixbase32, and /nix-cache-info's StoreDir (
- [[fzakaria-nix-dynamic-derivations]] -- Content-addressed derivations give early cutoff; dynamic derivations (a derivation whose output is a .drv, reached via builtins.outputOf) gi
- [[fzakaria-nix-eval-traps]] -- Nix evaluation traps that silently cause mass rebuilds or slow evals: directory string-interpolation, IFD head-of-line blocking, eager fromJ
- [[fzakaria-nix-sandbox-hidden-input]] -- sandbox-paths is a hidden input to every Nix build: it is not in the .drv, so the same derivation can produce different bytes under the same
- [[fzakaria-nix-shell-closures]] -- Shrinking and shipping a nix-shell closure: the references+realise+requisites trick, inputDerivation as the supported route, mkShellNoCC -> 
- [[fzakaria-nix-store-internals]] -- How a /nix/store path is actually computed (it is not the hash of the .drv), what a derivation really is, and the 1:N derivation-to-output m
- [[fzakaria-relocatable-nix]] -- Why you cannot move /nix/store: the prefix is in the hash, so a different store prefix invalidates the graph down to gcc. $ORIGIN fixes RUNP
- [[hjem-clobber-persist]] -- Why hjem-managed files in a persisted directory stop updating on rebuild (clobber = false), the L/L+ mechanism, the option names, the global
- [[hjem-copy-permissions]] -- hjem files with type = "copy" land read-only (mode 444, copied from the nix store); apps that truncate-write their config need permissions =
- [[impermanence-vs-preservation]] -- impermanence vs preservation, both mechanisms read from source: impermanence uses bash (chown at creation, --reference) via activation scrip
- [[installer-needed-for-boot]] -- A fresh install wedges on a black screen. Root cause: nixos-generate-config drops neededForBoot, so a persistent volume never mounts in the 
- [[installer-store-not-ram]] -- During a NixOS install, build through nixos-install (--file/--attr or --flake), never with a bare nix-build: nixos-install passes --store $m
- [[logrotate-files-list]] -- NixOS services.logrotate.settings.<n>.files must be a list for multiple paths -- a space-joined string silently becomes one quoted literal p
- [[nh-os-test-writes-no-profile]] -- `nh os test` activates a NixOS build but writes no system profile generation, so a reboot loses it and the build is rooted only by /run/curr
- [[nix-add-fixed-has-no-gcroot]] -- `nix-store --add-fixed`, `nix build --no-link` and `nix flake prefetch` create store paths with no GC root, so a scheduled nix-gc deletes th
- [[nix-attrset-yaml-alphabetical]] -- Nix attrsets have no order: they serialize alphabetically, and pkgs.formats.yaml sorts keys A-Z with no toggle, so the key order of a map ge
- [[nix-build-log-timing]] -- How long does this take to compile, without compiling it. /nix/var/log/nix/drvs only holds logs for local builds, so a log's existence prove
- [[nix-conf-include]] -- How to get a secret into nix.conf without putting it in the world-readable /etc/nix/nix.conf: nix.extraOptions with a bare `!include <runtim
- [[nix-eval-profiler]] -- nix 2.34.8 ships a built-in sampling eval profiler (`--eval-profiler flamegraph`) that emits flamegraph.pl-ready folded stacks. How to run i
- [[nix-flake-show-works]] -- nix flake show walks into nixosConfigurations far enough to trip assertions, so it is not a cheap metadata-only walk; flake eval only sees t
- [[nix-getenv-impure-readdir]] -- Reading a shell env var as a path in Nix: use builtins.getEnv (not $VAR interpolation, since nix runs no shell); it only works in impure eva
- [[nix-impl-cppnix]] -- Upstream Nix (CppNix, NixOS/nix) as of 2026-12-07: 2.35.6 vs 2.36.0 deltas from dumps, nix-command and flakes still experimental with RFC 13
- [[nix-impl-determinate]] -- Determinate Nix (Determinate Systems' CppNix downstream, v3.x tracking upstream 2.35.6): flakes and nix-command stable, 7 extra xp features 
- [[nix-impl-lix]] -- Lix, the community fork of CppNix (from 2.18, versions 2.90+): what it drops, what it adds, the exact feature delta against nix 2.36 from bi
- [[nix-implementations]] -- Hub for every alternative to CppNix, NixOS and nixpkgs found on 2026-12-07 (131 confirmed, plus 32 adjacent, 15 NixOS spins, 16 unconfirmed)
- [[nix-index-db-provenance]] -- The nix-index-database release db is built from an unpinned nixpkgs-unstable tarball via NIX_PATH, not from its own flake.lock, so the tree 
- [[nix-json-keyed-record]] -- nix `--json` (path-info and likely others) now outputs a record keyed by store path (json-format 1, the current default) and warns that the 
- [[nix-multiline-string-quotes]] -- Two single quotes '' inside a Nix ''...'' multiline string terminate the string and cause a parse error
- [[nix-pipe-operators]] -- Nix's |> and <| pipe operators are experimental in every implementation and the flag is spelled differently: CppNix `pipe-operators`, Lix `p
- [[nix-refactor-proof-method]] -- How a large nix config refactor can be proven safe phase by phase without touching the live tree until a patch is applied: scratch copy, scr
- [[nix-release-traps]] -- Generic release-hygiene traps to check before publishing a flake or package: callPackage silently filling a parameter from pkgs, a dropped s
- [[nix-run-is-not-tied-to-nixpkgs]] -- `nix run` is not tied to your nixpkgs: a flake ref pins whatever nixpkgs revision it names. What it does require is that you already know th
- [[nix-shop]] -- Tool reference for nix-shop (command: shop), which runs a chosen version of a nixpkgs package by the command name you type, without installi
- [[nix-shop-ci-restock]] -- How nix-shop's revision index is refreshed by a scheduled GitHub Actions workflow, with the traps found, the measured scheduling delay and w
- [[nix-shop-dependency-shim]] -- How to keep a package that nixpkgs dropped alive as a BUILD dependency by using nix-shop's engine as an overlay source, since `shop <cmd>@<v
- [[nix-vendored-source-traps]] -- Three traps that only appear once a hand-built source tree becomes a real derivation: GitHub tarballs ship submodule paths as EMPTY DIRS so 
- [[nix-wrapped-binary-inspection]] -- `bin/<name>` in a nix output is often a makeCWrapper shim, a real ELF of about 20KB that execs the actual program at `bin/.<name>-wrapped`. 
- [[nix-yaml-indent-trap]] -- A nested `''` block interpolated into a `''` YAML heredoc dedents to column 0 and silently corrupts the YAML. The fix is to never nest: buil
- [[nixos-coredump-handling]] -- How systemd-coredump works on NixOS, the three real core_pattern states, why `systemd.coredump.enable = false` does not discard cores, and h
- [[nixos-firewall-ports-merge]] -- networking.firewall.allowedTCPPorts is a MERGED list. A module setting it to [ ] does not close anything, because other modules append to th
- [[nixos-generate-config-drops-declarations]] -- nixos-generate-config only reports what it can see on a running mount. It cannot emit by-label devices, cannot know about neededForBoot, and
- [[nixpkgs-channel-tarball-pin]] -- Pinning nixpkgs to the channels.nixos.org tarball instead of a GitHub archive: the channel tarball ships flake.nix, so flake-shaped consumer
- [[nixpkgs-master-vs-channel-2026-10-23]] -- Measured on 2026-10-23: whether pinning nixpkgs master is a fix path while nixos-unstable is stalled, plus the scratch-copy method for evalu
- [[nixpkgs-multiverse]] -- fzakaria/nixpkgs-multiverse: MIT, zero flake inputs, lazy fetchTree by narHash. What its index actually contains (30,947 top-level attrs onl
- [[nixpkgs-ships-the-module]] -- Before importing an upstream flake's nixosModule, check nixos/modules/module-list.nix. If nixpkgs already ships the same module it is ALREAD
- [[only-imports-vs-config]] -- In the NixOS module system `imports` is resolved before `config`, so lib.mkIf cannot gate an import list; specialArgs are available at that 
- [[preservation]] -- Ephemeral-root persistence on NixOS with nix-community/preservation: live activation of new persist paths, the empty-seed trap and seeding d
- [[preservation-bare-string-root]] -- A bare string in preservation's `directories` list silently defaults to root:root 0755, because the coercion supplies defaultOwner = "root";
- [[python-structuredattrs-makewrapperargs]] -- buildPythonPackage defaults __structuredAttrs to true in nixpkgs from mid-October 2026, so a makeWrapperArgs entry written as one string wit
- [[removed-module-leaves-state]] -- Deleting a NixOS module does not delete its persisted state or its uid/gid map entries; on an impermanence or preservation setup the leftove
- [[restock-repo-trap]] -- How to run nix-shop's `restock` correctly, and the ways it fails quietly: `--repo` defaults to `.` and flake.lock beats a pins lockfile so a
- [[searx-secret-envfile]] -- SearXNG's NixOS `services.searx.environmentFile` is a systemd EnvironmentFile, so the secret MUST be a `SEARX_SECRET_KEY=<hex>` line. A bare
- [[shop-choices-cache]] -- How nix-shop's choices cache works after the 2026-10-21 redesign: `--cache`, `--pick`, `-a`, a stderr line naming the package that ran, date
- [[shop-index-generation]] -- How nix-shop generates its own nixpkgs revision index instead of fetching nixpkgs-multiverse's: the two stages, the bare-clone requirement, 
- [[systemd-sandbox-af-unix]] -- A hardened systemd unit's RestrictAddressFamilies allowlist usually omits AF_UNIX, so any preStart helper that talks to a local daemon over 
- [[tack-github-token]] -- Without a GitHub token, tack (manic-systems/tack) does not just warn: it reports wrong drift, calling a plainly-ahead nixpkgs 'diverged'. Th
- [[tack-inputs]] -- How tack (manic-systems/tack) manages inputs: pins.toml declares and pins.lock.json locks, all_follow applies to every pin (exclude_follow o
- [[tack-submodule-narhash]] -- tack's locked narHash for a submodule git pin is incompatible with nix builtins.fetchTree, and eval dies with 'NAR hash mismatch'. Fix by pa
- [[tauri-cross-build-nixos]] -- Cross-building a Tauri v2 app to Windows and Android from NixOS: nixpkgs rustc ships std only for the host and a few bare targets, so rustup
- [[tmpfiles-z-beats-d]] -- systemd-tmpfiles: a Z line beats a d line on the same path regardless of line order, and d still creates the dir; no Duplicate-line warning 
- [[udev-uaccess-not-plugdev]] -- udev TAG+="uaccess" grants the logged-in seat user a per-device POSIX ACL, so device-access GROUP= lines and matching extraGroups are dead w
- [[version-attr-is-not-the-rev]] -- pkgs.<x>.version matching your flake pin's version does not mean they are the same code. nixpkgs packages a tag; a pin on the default branch
- [[vulnix-scan]] -- How to CVE-scan a running NixOS system with vulnix without being fooled: scan the runtime closure, NVD coverage is six years, structuredAttr
- [[webkitgtk-harness-traps]] -- Rendering a page in webkitgtk 4.1 from a nix-shell to test it: four traps. A plain mkShell gives webkit no TLS backend so every https reques
- [[zswap-over-zram]] -- A kernel that builds zswap in as default-on silently stacks it in front of zram; how to spot it, why zswap over a disk swap partition is the

## Related cairns

- [[adguardhome-config-mechanics]]
- [[age-post-quantum]]
- [[agenix-authoring]]
- [[agenix-pq-fido2]]
- [[agenix-secret-content-stale]]
- [[audacity-4-qt-6-12-build-broken]]
- [[bun-standalone-nix]]
- [[cachix-measure-first]]
- [[comma-use-channel-trap]]
- [[dbus-servicedir-duplication]]
- [[empty-grep-is-not-absence]]
- [[eval-the-nix-before-calling-it-right]]
- [[flake-eval-tracked-files-only]]
- [[fzakaria-blog-index]]
- [[fzakaria-elf-linking-cost]]
- [[fzakaria-flakes-critique]]
- [[fzakaria-guix-nix-interop]]
- [[fzakaria-jvm-reproducibility]]
- [[fzakaria-method]]
- [[fzakaria-nix-binary-cache]]
- [[fzakaria-nix-dynamic-derivations]]
- [[fzakaria-nix-eval-traps]]
- [[fzakaria-nix-sandbox-hidden-input]]
- [[fzakaria-nix-shell-closures]]
- [[fzakaria-nix-store-internals]]
- [[fzakaria-relocatable-nix]]
- [[hjem-clobber-persist]]
- [[hjem-copy-permissions]]
- [[impermanence-vs-preservation]]
- [[installer-needed-for-boot]]
- [[installer-store-not-ram]]
- [[logrotate-files-list]]
- [[nh-os-test-writes-no-profile]]
- [[nix-add-fixed-has-no-gcroot]]
- [[nix-attrset-yaml-alphabetical]]
- [[nix-build-log-timing]]
- [[nix-conf-include]]
- [[nix-eval-profiler]]
- [[nix-flake-show-works]]
- [[nix-getenv-impure-readdir]]
- [[nix-impl-cppnix]]
- [[nix-impl-determinate]]
- [[nix-impl-lix]]
- [[nix-implementations]]
- [[nix-index-db-provenance]]
- [[nix-json-keyed-record]]
- [[nix-multiline-string-quotes]]
- [[nix-pipe-operators]]
- [[nix-refactor-proof-method]]
- [[nix-release-traps]]
- [[nix-run-is-not-tied-to-nixpkgs]]
- [[nix-shop]]
- [[nix-shop-ci-restock]]
- [[nix-shop-dependency-shim]]
- [[nix-vendored-source-traps]]
- [[nix-wrapped-binary-inspection]]
- [[nix-yaml-indent-trap]]
- [[nixos-coredump-handling]]
- [[nixos-firewall-ports-merge]]
- [[nixos-generate-config-drops-declarations]]
- [[nixpkgs-channel-tarball-pin]]
- [[nixpkgs-master-vs-channel-2026-10-23]]
- [[nixpkgs-multiverse]]
- [[nixpkgs-ships-the-module]]
- [[only-imports-vs-config]]
- [[preservation]]
- [[preservation-bare-string-root]]
- [[python-structuredattrs-makewrapperargs]]
- [[removed-module-leaves-state]]
- [[restock-repo-trap]]
- [[searx-secret-envfile]]
- [[shop-choices-cache]]
- [[shop-index-generation]]
- [[systemd-sandbox-af-unix]]
- [[tack-github-token]]
- [[tack-inputs]]
- [[tack-submodule-narhash]]
- [[tauri-cross-build-nixos]]
- [[tmpfiles-z-beats-d]]
- [[udev-uaccess-not-plugdev]]
- [[version-attr-is-not-the-rev]]
- [[vulnix-scan]]
- [[webkitgtk-harness-traps]]
- [[zswap-over-zram]]
