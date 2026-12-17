+++
name = "nix-setting-auto-optimise-store"
description = "nix.conf setting auto-optimise-store -- If set to `true`, Nix automatically detects files in the store that have identical contents, and replaces them with hard links to a single copy."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-auto-optimise-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: auto-optimise-store

`auto-optimise-store = ...` in nix.conf, `--auto-optimise-store` / `--option auto-optimise-store ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to `true`, Nix automatically detects files in the store
that have identical contents, and replaces them with hard links to
a single copy. This saves disk space. If set to `false` (the
default), you can still run `nix-store --optimise` to get rid of
duplicate files.

## doc (lix 2.95.4, lix 2.96.0)

If set to `true`, Lix automatically detects files in the store
that have identical contents, and replaces them with hard links to
a single copy. This saves disk space. If set to `false` (the
default), you can still run `nix-store --optimise` to get rid of
duplicate files.
