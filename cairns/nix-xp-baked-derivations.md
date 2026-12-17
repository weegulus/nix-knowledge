+++
name = "nix-xp-baked-derivations"
description = "experimental feature baked-derivations -- Enable *baked derivations*: derivations with the builder `builtin:substitute` that are never built, but whose outputs are obtained by substitution."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-baked-derivations"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: baked-derivations

enable with `experimental-features = baked-derivations` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## doc (determinate 3.24.5-main.59ec5e4)

Enable *baked derivations*: derivations with the builder
`builtin:substitute` that are never built, but whose outputs are
obtained by substitution. This enables the `builtins.bakedDerivation`
function and the `nix flake bake` command.


Refer to [baked-derivations tracking issue]() for feature tracking.

## what it gates

### determinate 3.24.5-main.59ec5e4

- builtin `builtins.bakedDerivation`
- command `nix flake bake`
