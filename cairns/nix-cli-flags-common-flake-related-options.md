+++
name = "nix-cli-flags-common-flake-related-options"
description = "nix CLI flags, Common flake-related options: --commit-lock-file, --inputs-from, --no-registries, --no-update-lock-file, --no-write-lock-file, --output-lock-file, --override-input, --recreate-lock-file, --reference-lock-file,"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix CLI flag group: Common flake-related options

10 flags.

- `--commit-lock-file` : Commit changes to the flake's lock file.
- `--inputs-from` *flake-url*: Use the inputs of the specified flake as registry entries.
- `--no-registries` : Don't allow lookups in the flake registries. DEPRECATED Use `--no-use-registries` instead.
- `--no-update-lock-file` : Do not allow any updates to the flake's lock file.
- `--no-write-lock-file` : Do not write the flake's newly generated lock file.
- `--output-lock-file` *flake-lock-path*: Write the given lock file instead of `flake.lock` within the top-level flake.
- `--override-input` *input-path* *flake-url*: Override a specific flake input (e.g. `dwarffs/nixpkgs`). The input path must not be empty. This implies `--no-write-lock-file`.
- `--recreate-lock-file` : Recreate the flake's lock file from scratch. DEPRECATED Use `nix flake update` instead. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--reference-lock-file` *flake-lock-path*: Read the given lock file instead of `flake.lock` within the top-level flake.
- `--update-input` *input-path*: Update a specific flake input (ignoring its previous entry in the lock file). DEPRECATED Use `nix flake update` instead. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
