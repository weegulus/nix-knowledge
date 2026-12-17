+++
name = "nix-setting-use-cgroups"
description = "nix.conf setting use-cgroups -- Whether to execute builds inside cgroups."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-use-cgroups"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: use-cgroups

`use-cgroups = ...` in nix.conf, `--use-cgroups` / `--option use-cgroups ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `false` | `cgroups` |
| lix 2.96.0 | yes | `false` | `cgroups` |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to execute builds inside cgroups.
This is only supported on Linux.

Cgroups are required and enabled automatically for derivations
that require the `uid-range` system feature.

## doc (lix 2.95.4, lix 2.96.0)

Whether to execute builds inside cgroups.

Cgroups are required and enabled automatically for derivations
that require the `uid-range` system feature.

Cgroups requires a cgroup delegation according to <https://systemd.io/CGROUP_DELEGATION/>, i.e.
the Nix process (`nix-daemon` or any single user command) should run in a cgroup tree of a parent cgroup which possess the `user.delegate=1` extended attribute.

In this scenario, Nix will run builds in a sibling cgroup named `nix-build-uid-<build user uid>`.

Be aware that this option is incompatible with various [`nix-build`](https://docs.lix.systems/manual/lix/stable/command-ref/nix-build.html), [`nix-store`](https://docs.lix.systems/manual/lix/stable/command-ref/nix-store.html), [`nix store`](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix3-store.html), and [`nix verify`](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix3-store.html) sub-commands when using a [`local`](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix3-help-stores.html#local-store) store which will need the option explicitely turned off with the argument `--no-use-cgroups`.
