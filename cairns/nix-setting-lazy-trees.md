+++
name = "nix-setting-lazy-trees"
description = "nix.conf setting lazy-trees -- If set to true, flakes and trees fetched by `builtins.fetchTree` are only copied to the Nix store when they're used as a dependency of a derivation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-lazy-trees"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: lazy-trees

`lazy-trees = ...` in nix.conf, `--lazy-trees` / `--option lazy-trees ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (determinate 3.24.5-main.59ec5e4)

If set to true, flakes and trees fetched by [`builtins.fetchTree`](@docroot@/language/builtins.md#builtins-fetchTree) are only copied to the Nix store when they're used as a dependency of a derivation. This avoids copying (potentially large) source trees unnecessarily.
