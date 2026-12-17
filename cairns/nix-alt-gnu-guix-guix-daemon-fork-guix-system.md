+++
name = "nix-alt-gnu-guix-guix-daemon-fork-guix-system"
description = "GNU Guix (guix-daemon fork; Guix System) -- cppnix-fork (daemon) + whole distro, last commit 2026-12-08"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "cppnix-fork-daemon-whole-distro"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# GNU Guix (guix-daemon fork; Guix System)

class: cppnix-fork (daemon) + whole distro | report status: active | runnable CLI: yes (`guix`) | in nixpkgs: yes, `guix` 1.5.0-unstable-2026-08-23

live repo status, read 2026-12-08T04:00:30Z via forgejo api: `{"how": "forgejo api", "archived": false, "updated_at": "2026-12-08T04:50:47+01:00", "default_branch": "master", "stars": 1077}`

## discovery report entry

- **URLs:** https://codeberg.org/guix/guix, https://guix.gnu.org
- **Language / license:** Scheme (Guile) + C++ daemon. License not read this session.
- **Status:** active. Codeberg API `archived=false`, last commit `5d16df327a` 2026-12-07T23:30:32+05:30 "gnu: chawan: Update to 0.5.4."
- **Relation:** "the guix-daemon is a fork of the nix-daemon with some tweaks made over the years… implemented in C++" (Guix blog "A build daemon in Guile", Christopher Baines, 2023-10-30, https://guix.gnu.org/en/blog/2023/a-build-daemon-in-guile/, fetched via curl).
  - Scheme replaces the Nix language.
  - It has its own package set and its own distro, Guix System, listed as "Fork of Nix, alternative kernel, alternative package set" on https://wiki.nixos.org/wiki/NixOS-based_distributions.
  - Discourse: "completely incompatible with nixpkgs" (https://discourse.nixos.org/t/the-alternative-implementation-problem/45541).
- **CLI / nixpkgs:** `guix`. nixpkgs `guix` = 1.5.0-unstable-2026-08-23.

## deep dive (07-guix.md, subagent report, URL per claim)

# #7 GNU Guix (guix-daemon / Guix System): its relationship to Nix

Researched 2026-12-07. Every claim has a URL or API path fetched this session. Scope: what Guix shares with Nix and what
is and isn't interoperable. This is not a Guix manual.

## 1. What it is, who runs it, why

- **Where it lives:**
  - Repo: https://codeberg.org/guix/guix (Codeberg API: `archived=false`, 1208 open issues, 799 open PRs, last commit
    `5d16df327a` 2026-12-07 "gnu: chawan: Update to 0.5.4.").
  - Site: https://guix.gnu.org.
  - The repo description: "Transactional package manager, declarative GNU/Linux distribution, reproducible deployment
    tool, and more!"
- **Lineage, in their words.** Manual, Acknowledgments (https://guix.gnu.org/manual/en/html_node/Acknowledgments.html):
  > "Guix is based on the Nix package manager, which was designed and implemented by Eelco Dolstra ... (see the nix/AUTHORS
  > file in Guix) ... Without this work, Guix would not exist. The Nix-based software distributions, Nixpkgs and NixOS,
  > have also been an inspiration for Guix."
- `nix/AUTHORS` in the Guix tree (https://codeberg.org/guix/guix/raw/branch/master/nix/AUTHORS):
  > "Most of the code is this directory was written by several people for the Nix project (http://nixos.org/nix)."
- Guix blog, "A build daemon in Guile" (https://guix.gnu.org/en/blog/2023/a-build-daemon-in-guile/):
  > "the guix-daemon is a fork of the nix-daemon with some tweaks made over the years. Rather than being implemented in
  > Guile though, the daemon is implemented in C++ with some helpers written in Guile."
- Manual, "Managing Software the Guix Way":
  > "Under the hood, Guix implements the functional package management discipline pioneered by Nix."
- The NixOS wiki lists "Guix System" as "Fork of nix" (https://wiki.nixos.org/wiki/NixOS-based_distributions).
- **Status:** Guix 1.5.0 was released 2026-01-23 (https://guix.gnu.org/en/blog/2026/gnu-guix-1.5.0-released/).

## 2. Architecture vs CppNix/NixOS

What is replaced:

- **Language.** Nix expressions are replaced by Guile Scheme. Guix's own package set replaces nixpkgs, and Guix System
  (Shepherd init, Linux-libre/Hurd) replaces NixOS.
- **Daemon.** Only the daemon is Nix-derived, under `nix/` (`libstore`, `libutil`, `nix-daemon`). Codeberg API
  `contents/nix`: `nix/libstore/` contains `build.cc builtins.cc derivations.cc gc.cc local-store.cc ... worker-protocol.hh`.
- **Divergence point.** Guix once tracked upstream through a `nix-upstream` git submodule. Commit `ce44657aab` (2014-12-20)
  is "Really remove the 'nix-upstream' submodule." (Codeberg API `commits?path=nix-upstream`). Since then the daemon has
  evolved independently. Recent `nix/` commits (2026-06 to 2026-11) are Guix-only hardening, e.g. `801a1ae714`,
  `358f36e71d`, `45c06cdbb3`.
- **Guile daemon (2023 plan):** stated goals in the 2023 post: "allow switching between the C++ implementation and Guile
  implementation", "not making changes to the database schema". The daemon in master is still C++ under `nix/`. Merge
  status of a Guile daemon: not found (see gaps).

Shared with Nix (verified in source):

| Concept | Guix evidence | Nix evidence | Same? |
|---|---|---|---|
| Store-path algorithm | `guix/store.scm` `make-store-path`: `type ":sha256:" hex ":" store-prefix ":" name`, sha256, `compressed-hash` to 20 bytes, `bytevector->nix-base32-string` (comment `; makeStorePath`) | CppNix `makeStorePath` (same comment name) | Same algorithm. Path hashes differ because the prefix differs (`/gnu/store` vs `/nix/store`) |
| Store location | Manual "The Store": "by default, /gnu/store" | `/nix/store` | No |
| Derivation file format | `guix/derivations.scm` L685 `(put-string port "Derive(")`; daemon `nix/libstore/derivations.cc` L157 `s += "Derive([";` | ATerm `Derive(` | Same on-disk ATerm family. Content references `/gnu/store` |
| Daemon wire protocol magic | `nix/libstore/worker-protocol.hh`: `WORKER_MAGIC_1 0x6e697863`, `WORKER_MAGIC_2 0x6478696f` | upstream `worker-protocol.hh` L13-14: identical | Same handshake magic |
| Protocol version | `PROTOCOL_VERSION 0x164` (major 1, minor 100) | upstream `PROTOCOL_VERSION (1 << 8 \| 39)`, `MINIMUM_PROTOCOL_VERSION (1 << 8 \| 18)` | Diverged. Guix's minor numbering doesn't correspond to Nix's feature gates |
| Op codes | `wopIsValidPath = 1` ... `wopVerifyStore = 35`, plus Guix-only `wopBuiltinBuilders = 80`, `wopSubstituteURLs = 81` | low numbers shared historically | Partially. Guix-only ops at 80/81 |
| Builtin builders | `nix/libstore/builtins.cc` L60-63: `download`, `git-download` | upstream registers `fetchurl`, `buildenv`, `unpack-channel` | **No overlap** |
| Daemon socket | `/var/guix/daemon-socket/socket`, env `GUIX_DAEMON_SOCKET` (`guix/store.scm` L222-228; manual "The Store") | `/nix/var/nix/daemon-socket/socket` | No |
| Env var names | daemon still honours `NIX_STORE_DIR`/`NIX_STORE` for the store dir (`nix/libstore/globals.cc` L62); `NIX_BUILD_CORES` is exported to builds (manual "Invoking guix-daemon") | same names | Heritage names kept |
| Substitute index | `https://bordeaux.guix.gnu.org/nix-cache-info` and `https://ci.guix.gnu.org/nix-cache-info` both return `StoreDir: /gnu/store`, `WantMassQuery: 0`, `Priority: 100` | Nix's `nix-cache-info` format | Same file format, different `StoreDir` |
| Narinfo signatures | `guix/narinfo.scm` L113-133: `Signature` is `version;host-name;base64(canonical s-expression)`, version must be `1` (libgcrypt sexp) | upstream `local-keys.cc` `parseColonBase64`: `keyName:base64` (ed25519) | **Incompatible** |

## 3. Install / use (the Nix-adjacent ways)

- **On a foreign distro**, from manual "Binary Installation"
  (https://guix.gnu.org/manual/en/html_node/Binary-Installation.html):
  ```
  wget https://guix.gnu.org/guix-install.sh
  chmod +x guix-install.sh
  ./guix-install.sh
  ```
  Uninstall: `./guix-install.sh --uninstall`.
- **On NixOS**, nixpkgs ships a module, `nixos/modules/services/misc/guix` (listed in `module-list.nix` L939). Options
  read from `raw.githubusercontent.com/NixOS/nixpkgs/master/nixos/modules/services/misc/guix/default.nix`:
  - `services.guix.enable` ("Guix build daemon service")
  - `group`, `nrBuildUsers`, `extraArgs`, `package`
  - `storeDir`, default `/gnu/store`. Description: "Guix cannot take advantage of substitutes if you set it something
    other than /gnu/store" and "This will also recompile all packages".
  - `stateDir`, default `/var`
  - `substituters.urls`, default `https://ci.guix.gnu.org`, `https://bordeaux.guix.gnu.org`, `https://berlin.guix.gnu.org`
  - `substituters.authorizedKeys`
  - `publish.enable` ("substitute server for your Guix store directory"), `publish.generateKeyPair`, `publish.port`,
    `publish.user` (default `guix-publish`), `publish.extraArgs`
  - `gc.enable`, `gc.extraArgs`, `gc.dates` (default `"03:15"`)
- **nixpkgs package:** `pkgs/by-name/gu/guix/package.nix`.
  - `version = "1.5.0-unstable-2026-08-23"`, `rev = "bf8a5bce1bdbddc2a0097e153ef06210d637e398"`.
  - Built with `--with-store-dir=${storeDir}` and `--localstatedir=${stateDir}`.
  - `license = lib.licenses.gpl3Plus`.
- **Daemon modes:**
  - Root with build users: `guix-daemon --build-users-group=guixbuild`.
  - Preferred: "Daemon Running Without Privileges" as a `guix-daemon` user. Manual "Build Environment Setup".
  - Since 1.5.0 the rootless mode "is now the default when installing Guix 1.5.0 on" foreign distros (1.5.0 release
    post).

## 4. Compatibility with CppNix, nixpkgs, flakes, NixOS

- **nixpkgs / Nix language:** not compatible. Guix does not evaluate Nix expressions.
  - The one bridge, `guix import nix`, was **removed** in commit `d95168321f` (2021-04-18): "This importer has suffered
    from bitrot and no longer works with current Nix and Nixpkgs."
  - The current importer list (`guix/import/`) has no Nix importer.
- **Flakes:** no relationship found.
- **Nix substitutes:** not usable by Guix, or vice versa.
  - The store dirs differ. Upstream Nix's `binary-cache-store.cc` L66-72 throws "binary cache '%s' is for Nix stores with
    prefix '%s', not '%s'" when `StoreDir` mismatches.
  - The signature formats differ (table above).
- **Daemons:** same magic bytes, divergent protocol versions and ops. A Nix client talking to guix-daemon (or the reverse)
  is not claimed by either project. NOT TESTED; ASSUMED broken beyond the handshake.
- **Derivations:** the same `Derive(` ATerm family and the same store-path math, but `/gnu/store` paths and disjoint
  builtin builders. A `.drv` from one store is not directly realisable by the other's daemon. Derived from source; not
  tested.
- **Coexistence on one machine: yes, evidenced.**
  - The nixpkgs `services.guix` module runs guix-daemon alongside nix-daemon with a separate `/gnu/store`.
  - It can serve a Guix cache via `guix publish`.
- **Shared security heritage: evidenced.** Guix's June 2025 advisory
  (https://guix.gnu.org/en/blog/2025/privilege-escalation-vulnerabilities-2025/) discusses CVE-2025-46415/46416 against
  Nix's seccomp filter, "but Guix never had any such filter to begin with". It cites CVE-2024-27297, a Nix CVE, as the
  same "abstract Unix-domain socket hole" class.
  - The 1.5.0 release notes list guix-daemon fixes for CVE-2024-27297, CVE-2024-52867 and CVE-2025-46415.
  - The Guix blog index also lists CVE-2025-59378 (2025-09-01) and "'guix substitute' and 'guix pull' Vulnerabilities"
    (2026-07-02).
  - **Daemon bugs found in one lineage are worth checking in the other.**

## 5. Features, limitations, issues, maintenance

- **Maintenance:** very active. Commits daily; 1.5.0 is the latest release (2026-01-23); 1208 open issues and 799 open
  PRs on Codeberg. The project moved to Codeberg in 2025 (blog "Migrating to Codeberg", 2025-05-11).
- **Daemon-relevant features vs Nix:**
  - Rootless daemon by default (1.5.0).
  - `--listen` TCP/Unix endpoints and `GUIX_DAEMON_SOCKET` URIs (manual "Invoking guix-daemon", "The Store").
  - Guix-only substitute RPC `wopSubstituteURLs`.
- **Limitations relative to Nix users:**
  - No Nix-language or nixpkgs reuse.
  - A non-default `storeDir` loses substitutes (nixpkgs module text).
  - Daemon security advisories recur in the shared lineage (above).

## 6. License

- Guix as a whole: GPL-3.0-or-later. The top-level `COPYING` is "GNU GENERAL PUBLIC LICENSE Version 3", and nixpkgs
  `meta.license = gpl3Plus`.
- The Nix-derived daemon directory `nix/` carries `nix/COPYING` = "GNU LESSER GENERAL PUBLIC LICENSE Version 2.1".

## 7. When to pick it / when not

- **Pick it if** you want the Nix store model with Scheme as the language, a fully bootstrappable free-software distro, or
  a rootless daemon by default. On NixOS you can add it side by side (`services.guix.enable = true;`) without touching
  nix-daemon.
- **Don't pick it as a Nix replacement** if anything depends on:
  - nixpkgs
  - flakes
  - Nix expressions
  - `cache.nixos.org`
  - Nix-format signatures

  None of it carries over. Code, caches and keys are all separate. It is a sibling of Nix, not an implementation of it.

## Gaps

- **Guile daemon merge status after the 2023 post:** not found. Tried a Codeberg issue search `q=guile daemon` (no relevant
  hit) and recent `nix/` commits (still C++).
- **The exact Nix version Guix forked from:** not found beyond the 2014 submodule removal. Tried Codeberg commits for
  `nix-upstream`.
- **A real Guix narinfo:** not fetched, because I had no known store hash. The signature format was taken from the parser
  source only.
- **`guix archive` export format vs `nix-store --export`:** not checked.
- **Whether a Nix client can do any RPC against guix-daemon:** not tested (read-only rules).
