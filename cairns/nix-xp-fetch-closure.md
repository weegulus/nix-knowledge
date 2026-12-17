+++
name = "nix-xp-fetch-closure"
description = "experimental feature fetch-closure -- Enable the use of the `fetchClosure` built-in function in the Nix language."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-fetch-closure"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: fetch-closure

enable with `experimental-features = fetch-closure` (or `extra-experimental-features`) in nix.conf.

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

Enable the use of the [`fetchClosure`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchClosure) built-in function in the Nix language.


Refer to [fetch-closure tracking issue](https://github.com/NixOS/nix/milestone/40) for feature tracking.

## what it gates

### nix 2.35.6+jobserver (live)

- builtin `builtins.fetchClosure`

### nix 2.36.0

- builtin `builtins.fetchClosure`

### determinate 3.24.5-main.59ec5e4

- builtin `builtins.fetchClosure`

### manix 2.37.0pre-5cc4538

- builtin `builtins.fetchClosure`

### nixdram 2.36.0-4

- builtin `builtins.fetchClosure`

### nixsuper 2.35.0pre-b327961

- builtin `builtins.fetchClosure`
