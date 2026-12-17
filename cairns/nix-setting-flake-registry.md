+++
name = "nix-setting-flake-registry"
description = "nix.conf setting flake-registry -- Path or URI of the global flake registry."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-flake-registry"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: flake-registry

`flake-registry = ...` in nix.conf, `--flake-registry` / `--option flake-registry ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `"https://channels.nixos.org/flake-registry.json"` | `flakes` |
| nix 2.36.0 | yes | `"https://channels.nixos.org/flake-registry.json"` | `flakes` |
| determinate 3.24.5-main.59ec5e4 | yes | `"https://install.determinate.systems/flake-registry/stable/flake-registry.json"` |  |
| lix 2.95.4 | yes | `"vendored"` | `flakes` |
| lix 2.96.0 | yes | `"vendored"` | `flakes` |
| manix 2.37.0pre-5cc4538 | yes | `"https://channels.nixos.org/flake-registry.json"` | `flakes` |
| nixdram 2.36.0-4 | yes | `"https://channels.nixos.org/flake-registry.json"` | `flakes` |
| nixsuper 2.35.0pre-b327961 | yes | `"https://channels.nixos.org/flake-registry.json"` | `flakes` |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Path or URI of the global flake registry.

When empty, disables the global flake registry.

## doc (lix 2.95.4, lix 2.96.0)

Path or URI of the global flake registry.

URIs are deprecated. When set to 'vendored', defaults to a vendored
copy of https://channels.nixos.org/flake-registry.json.

When empty, disables the global flake registry.
