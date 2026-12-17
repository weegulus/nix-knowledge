+++
name = "nix-cli-flags-common-evaluation-options"
description = "nix CLI flags, Common evaluation options: --arg, --arg-from-file, --arg-from-stdin, --argstr, --debugger, --eval-store, --impure, --include, --override-flake"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix CLI flag group: Common evaluation options

9 flags.

- `--arg` *name* *expr*: Pass the value *expr* as the argument *name* to Nix functions.
- `--arg-from-file` *name* *path*: Pass the contents of file *path* as the argument *name* to Nix functions. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--arg-from-stdin` *name*: Pass the contents of stdin as the argument *name* to Nix functions. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--argstr` *name* *string*: Pass the string *string* as the argument *name* to Nix functions.
- `--debugger` : Start an interactive environment if evaluation fails.
- `--eval-store` *store-url*: The URL of the Nix store to use for evaluation, i.e. to store derivations (`.drv` files) and inputs referenced by them.
- `--impure` : Allow access to mutable paths and repositories.
- `--include` / `-I` *path*: Add *path* to search path entries used to resolve lookup paths This option may be given multiple times. Paths added through `-I` take precedence over the `nix-path` configuration setting and the `NIX_PATH` environment variable.
- `--override-flake` *original-ref* *resolved-ref*: Override the flake registries, redirecting *original-ref* to *resolved-ref*.
