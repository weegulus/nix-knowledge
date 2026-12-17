+++
name = "nix-xp-flakes"
description = "experimental feature flakes -- Enable flakes."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-flakes"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: flakes

enable with `experimental-features = flakes` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Enable flakes. See the manual entry for [`nix
flake`](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-flake.html) for details.


Refer to [flakes tracking issue](https://github.com/NixOS/nix/milestone/27) for feature tracking.

## doc (lix 2.95.4, lix 2.96.0)

Enable flakes. See the manual entry for [`nix
flake`](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix3-flake.html) for details.

## what it gates

### nix 2.35.6+jobserver (live)

- builtin `builtins.flakeRefToString`
- builtin `builtins.getFlake`
- builtin `builtins.parseFlakeRef`
- global flag `--accept-flake-config`
- global flag `--allow-dirty-locks`
- global flag `--commit-lock-file-summary`
- global flag `--flake-registry`
- global flag `--no-accept-flake-config`
- global flag `--no-allow-dirty-locks`
- global flag `--no-use-registries`
- global flag `--use-registries`
- setting `accept-flake-config`
- setting `allow-dirty-locks`
- setting `commit-lock-file-summary`
- setting `flake-registry`
- setting `use-registries`

### nix 2.36.0

- builtin `builtins.flakeRefToString`
- builtin `builtins.getFlake`
- builtin `builtins.parseFlakeRef`
- global flag `--accept-flake-config`
- global flag `--allow-dirty-locks`
- global flag `--commit-lock-file-summary`
- global flag `--flake-registry`
- global flag `--no-accept-flake-config`
- global flag `--no-allow-dirty-locks`
- global flag `--no-use-registries`
- global flag `--use-registries`
- setting `accept-flake-config`
- setting `allow-dirty-locks`
- setting `commit-lock-file-summary`
- setting `flake-registry`
- setting `use-registries`

### lix 2.95.4

- builtin `builtins.fetchTree`
- builtin `builtins.flakeRefToString`
- builtin `builtins.getFlake`
- builtin `builtins.parseFlakeRef`
- setting `accept-flake-config`
- setting `commit-lockfile-summary`
- setting `flake-registry`
- setting `use-registries`

### lix 2.96.0

- builtin `builtins.fetchTree`
- builtin `builtins.flakeRefToString`
- builtin `builtins.getFlake`
- builtin `builtins.parseFlakeRef`
- setting `accept-flake-config`
- setting `commit-lockfile-summary`
- setting `flake-registry`
- setting `use-registries`

### manix 2.37.0pre-5cc4538

- builtin `builtins.flakeRefToString`
- builtin `builtins.getFlake`
- builtin `builtins.parseFlakeRef`
- global flag `--accept-flake-config`
- global flag `--allow-dirty-locks`
- global flag `--commit-lock-file-summary`
- global flag `--flake-registry`
- global flag `--no-accept-flake-config`
- global flag `--no-allow-dirty-locks`
- global flag `--no-reject-flake-config`
- global flag `--no-use-registries`
- global flag `--reject-flake-config`
- global flag `--use-registries`
- setting `accept-flake-config`
- setting `allow-dirty-locks`
- setting `commit-lock-file-summary`
- setting `flake-registry`
- setting `reject-flake-config`
- setting `use-registries`

### nixdram 2.36.0-4

- builtin `builtins.flakeRefToString`
- builtin `builtins.getFlake`
- builtin `builtins.parseFlakeRef`
- global flag `--accept-flake-config`
- global flag `--allow-dirty-locks`
- global flag `--commit-lock-file-summary`
- global flag `--flake-registry`
- global flag `--no-accept-flake-config`
- global flag `--no-allow-dirty-locks`
- global flag `--no-use-registries`
- global flag `--use-registries`
- setting `accept-flake-config`
- setting `allow-dirty-locks`
- setting `commit-lock-file-summary`
- setting `flake-registry`
- setting `use-registries`

### nixsuper 2.35.0pre-b327961

- builtin `builtins.flakeRefToString`
- builtin `builtins.getFlake`
- builtin `builtins.parseFlakeRef`
- global flag `--accept-flake-config`
- global flag `--allow-dirty-locks`
- global flag `--commit-lock-file-summary`
- global flag `--flake-registry`
- global flag `--no-accept-flake-config`
- global flag `--no-allow-dirty-locks`
- global flag `--no-reject-flake-config`
- global flag `--no-use-registries`
- global flag `--reject-flake-config`
- global flag `--use-registries`
- setting `accept-flake-config`
- setting `allow-dirty-locks`
- setting `commit-lock-file-summary`
- setting `flake-registry`
- setting `reject-flake-config`
- setting `use-registries`
