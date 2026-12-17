+++
name = "nix-setting-substituters"
description = "nix.conf setting substituters -- A list of URLs of Nix stores to be used as substituters, separated by whitespace."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-substituters", "binary-caches"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: substituters

`substituters = ...` in nix.conf, `--substituters` / `--option substituters ...` on the command line.

aliases: `binary-caches`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `["https://cache.nixos.org/"]` |  |
| nix 2.36.0 | yes | `["https://cache.nixos.org/"]` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `["https://cache.nixos.org/"]` |  |
| lix 2.95.4 | yes | `["https://cache.nixos.org/"]` |  |
| lix 2.96.0 | yes | `["https://cache.nixos.org/"]` |  |
| manix 2.37.0pre-5cc4538 | yes | `["https://cache.nixos.org/"]` |  |
| nixdram 2.36.0-4 | yes | `["https://cache.nixos.org/"]` |  |
| nixsuper 2.35.0pre-b327961 | yes | `["https://cache.nixos.org/"]` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

A list of [URLs of Nix stores](https://nix.dev/manual/nix/latest/store/types/index.html#store-url-format) to be used as substituters, separated by whitespace.
A substituter is an additional [store](https://nix.dev/manual/nix/latest/glossary.html#gloss-store) from which Nix can obtain [store objects](https://nix.dev/manual/nix/latest/store/store-object.html) instead of building them.

Substituters are tried based on their priority value, which each substituter can set independently.
Lower value means higher priority.
The default is `https://cache.nixos.org`, which has a priority of 40.

At least one of the following conditions must be met for Nix to use a substituter:

- The substituter is in the [`trusted-substituters`](#conf-trusted-substituters) list
- The user calling Nix is in the [`trusted-users`](#conf-trusted-users) list

In addition, each store path should be trusted as described in [`trusted-public-keys`](#conf-trusted-public-keys)

## doc (lix 2.95.4, lix 2.96.0)

A list of [URLs of Nix stores](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix3-help-stores.html#store-url-format) to be used as substituters, separated by whitespace.
A substituter is an additional [store](https://docs.lix.systems/manual/lix/stable/glossary.html#gloss-store) from which Lix can obtain [store objects](https://docs.lix.systems/manual/lix/stable/glossary.html#gloss-store-object) instead of building them.

Substituters are tried based on their priority value, which each substituter can set independently.
Lower value means higher priority.
The default is `https://cache.nixos.org`, which has a priority of 40.

At least one of the following conditions must be met for Lix to use a substituter:

- The substituter is in the [`trusted-substituters`](#conf-trusted-substituters) list
- The user calling Lix is in the [`trusted-users`](#conf-trusted-users) list

In addition, each store path should be trusted as described in [`trusted-public-keys`](#conf-trusted-public-keys)
