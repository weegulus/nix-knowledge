+++
name = "nix-xp-configurable-impure-env"
description = "experimental feature configurable-impure-env -- Allow the use of the impure-env setting."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-configurable-impure-env"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: configurable-impure-env

enable with `experimental-features = configurable-impure-env` (or `extra-experimental-features`) in nix.conf.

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

Allow the use of the [impure-env](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-impure-env) setting.


Refer to [configurable-impure-env tracking issue](https://github.com/NixOS/nix/milestone/37) for feature tracking.

## what it gates

### nix 2.35.6+jobserver (live)

- global flag `--extra-impure-env`
- global flag `--impure-env`
- setting `impure-env`

### nix 2.36.0

- global flag `--extra-impure-env`
- global flag `--impure-env`
- setting `impure-env`

### determinate 3.24.5-main.59ec5e4

- global flag `--extra-impure-env`
- global flag `--impure-env`
- setting `impure-env`

### manix 2.37.0pre-5cc4538

- global flag `--extra-impure-env`
- global flag `--impure-env`
- setting `impure-env`

### nixdram 2.36.0-4

- global flag `--extra-impure-env`
- global flag `--impure-env`
- setting `impure-env`

### nixsuper 2.35.0pre-b327961

- global flag `--extra-impure-env`
- global flag `--impure-env`
- setting `impure-env`
