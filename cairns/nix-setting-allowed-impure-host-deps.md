+++
name = "nix-setting-allowed-impure-host-deps"
description = "nix.conf setting allowed-impure-host-deps -- Which prefixes to allow derivations to ask for access to (primarily for Darwin)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-allowed-impure-host-deps"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: allowed-impure-host-deps

`allowed-impure-host-deps = ...` in nix.conf, `--allowed-impure-host-deps` / `--option allowed-impure-host-deps ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `[]` |  |
| nix 2.36.0 | yes | `[]` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `[]` |  |
| lix 2.95.4 | yes | `[]` |  |
| lix 2.96.0 | yes | `[]` |  |
| manix 2.37.0pre-5cc4538 | yes | `[]` |  |
| nixdram 2.36.0-4 | yes | `[]` |  |
| nixsuper 2.35.0pre-b327961 | yes | `[]` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Which prefixes to allow derivations to ask for access to (primarily for Darwin).
