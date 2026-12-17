+++
name = "nix-alt-lix"
description = "Lix -- cppnix-fork, last commit 2026-12-07"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "cppnix-fork"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# Lix

class: cppnix-fork | report status: active | runnable CLI: yes (`nix`) | in nixpkgs: yes, `lix` 2.95.4

live repo status, read 2026-12-08T04:00:26Z via forgejo api: `{"how": "forgejo api", "archived": false, "updated_at": "2026-12-07T20:42:12Z", "default_branch": "main", "stars": 105}`

## discovery report entry

- **URLs:** https://git.lix.systems/lix-project/lix (canonical), GitHub mirror https://github.com/lix-project/lix, site https://lix.systems
- **Language / license:** C++ (Meson). LGPL-2.1 per GitHub API.
- **Status:** active. Forgejo API: `archived=false`, last commit `7af36370eb` 2026-12-07T20:20:32Z "nix/daemon: report accurately the root user connections in logs". The GitHub mirror reads the same.
- **What it replaces:** all of CppNix (CLI, evaluator, store, daemon). It is a hard fork.
- **Compatibility:** "As a fork of CppNix (last shared release: 2.18)". "designed to be fully compatible with the original CppNix implementation". Lix deviates in places:
  - no lazy trees
  - CA derivations being rewritten
  - some legacy language features deprecated
  - language versioning planned

  Source: https://lix.systems/about/
- **CLI / nixpkgs:** ships `nix`. nixpkgs `lix` = 2.95.4, `meta.mainProgram = nix`. `lixPackageSets.latest.lix` = 2.95.4.
- **Notable:** better errors, REPL features (`repl-overlays`), 8-20% perf claims over 2.18, no libgit2, Rust components planned (https://lix.systems/about/). LixCon 2026 exists: https://media.ccc.de/c/lixcon2026
- **Governance:** volunteer, "Built for a community, not for a corporation" (lix.systems/about).
