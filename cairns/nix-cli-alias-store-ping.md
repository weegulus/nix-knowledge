+++
name = "nix-cli-alias-store-ping"
description = "nix store ping -- alias of nix store info"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference", "nix-cli-store-info"]
status = "active"
verified = "2026-12-08"
+++

# nix store ping (alias)

`nix store ping` runs `nix store info`. Read from the alias tables in each implementation's source; `nix __dump-cli` does not list aliases.

| implementation | alias |
|---|---|
| nix 2.35.6+jobserver (live) | Deprecated -> `nix store info` |
| nix 2.36.0 | Deprecated -> `nix store info` |
| determinate 3.24.5-main.59ec5e4 | Deprecated -> `nix store info` |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | Deprecated -> `nix store info` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | Deprecated -> `nix store info` |
