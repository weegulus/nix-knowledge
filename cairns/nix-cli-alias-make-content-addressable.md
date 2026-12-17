+++
name = "nix-cli-alias-make-content-addressable"
description = "nix make-content-addressable -- alias of nix store make-content-addressed"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference", "nix-cli-store-make-content-addressed"]
status = "active"
verified = "2026-12-08"
+++

# nix make-content-addressable (alias)

`nix make-content-addressable` runs `nix store make-content-addressed`. Read from the alias tables in each implementation's source; `nix __dump-cli` does not list aliases.

| implementation | alias |
|---|---|
| nix 2.35.6+jobserver (live) | Deprecated -> `nix store make-content-addressed` |
| nix 2.36.0 | Deprecated -> `nix store make-content-addressed` |
| determinate 3.24.5-main.59ec5e4 | Deprecated -> `nix store make-content-addressed` |
| lix 2.95.4 | alias -> `nix store make-content-addressed` |
| lix 2.96.0 | alias -> `nix store make-content-addressed` |
| manix 2.37.0pre-5cc4538 | Deprecated -> `nix store make-content-addressed` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | Deprecated -> `nix store make-content-addressed` |
