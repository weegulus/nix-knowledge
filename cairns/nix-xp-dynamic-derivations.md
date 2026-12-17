+++
name = "nix-xp-dynamic-derivations"
description = "experimental feature dynamic-derivations -- Allow the use of a few things related to dynamic derivations: - \"text hashing\" derivation outputs, so we can build .drv files."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-dynamic-derivations"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: dynamic-derivations

enable with `experimental-features = dynamic-derivations` (or `extra-experimental-features`) in nix.conf.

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

Allow the use of a few things related to dynamic derivations:

  - "text hashing" derivation outputs, so we can build .drv
    files.

  - dependencies in derivations on the outputs of
    derivations that are themselves derivations outputs.


Refer to [dynamic-derivations tracking issue](https://github.com/NixOS/nix/milestone/39) for feature tracking.

## what it gates

### nix 2.35.6+jobserver (live)

- builtin `builtins.outputOf`

### nix 2.36.0

- builtin `builtins.outputOf`
- command `nix store submit-output`

### determinate 3.24.5-main.59ec5e4

- builtin `builtins.outputOf`

### manix 2.37.0pre-5cc4538

- builtin `builtins.outputOf`
- command `nix store submit-output`

### nixdram 2.36.0-4

- builtin `builtins.outputOf`
- command `nix store submit-output`

### nixsuper 2.35.0pre-b327961

- builtin `builtins.outputOf`
