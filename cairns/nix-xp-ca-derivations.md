+++
name = "nix-xp-ca-derivations"
description = "experimental feature ca-derivations -- Allow derivations to be content-addressed in order to prevent rebuilds when changes to the derivation do not result in changes to the derivation's output."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-ca-derivations"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: ca-derivations

enable with `experimental-features = ca-derivations` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Allow derivations to be content-addressed in order to prevent
rebuilds when changes to the derivation do not result in changes to
the derivation's output. See
[__contentAddressed](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-__contentAddressed)
for details.


Refer to [ca-derivations tracking issue](https://github.com/NixOS/nix/milestone/35) for feature tracking.

## what it gates

### nix 2.36.0

- command `nix store build-trace`

### manix 2.37.0pre-5cc4538

- command `nix store build-trace`

### nixdram 2.36.0-4

- command `nix store build-trace`
