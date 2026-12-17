+++
name = "nix-cli-flags-options-that-change-environment-variables"
description = "nix CLI flags, Options that change environment variables: --ignore-env, --keep-env-var, --set-env-var, --unset-env-var"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix CLI flag group: Options that change environment variables

4 flags.

- `--ignore-env` / `-i` / `--ignore-environment` (alias) : Clear the entire environment, except for those specified with `--keep-env-var`. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--keep-env-var` / `-k` / `--keep` (alias) *name*: Keep the environment variable *name*, when using `--ignore-env`. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--set-env-var` / `-s` *name* *value*: Sets an environment variable *name* with *value*. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--unset-env-var` / `-u` / `--unset` (alias) *name*: Unset the environment variable *name*. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
