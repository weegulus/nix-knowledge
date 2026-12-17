+++
name = "nix-cli-alias-sign-paths"
description = "nix sign-paths -- alias of nix store sign"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference", "nix-cli-store-sign"]
status = "active"
verified = "2026-12-08"
+++

# nix sign-paths (alias)

`nix sign-paths` runs `nix store sign`. Read from the alias tables in each implementation's source; `nix __dump-cli` does not list aliases.

| implementation | alias |
|---|---|
| nix 2.35.6+jobserver (live) | Deprecated -> `nix store sign` |
| nix 2.36.0 | Deprecated -> `nix store sign` |
| determinate 3.24.5-main.59ec5e4 | Deprecated -> `nix store sign` |
| lix 2.95.4 | alias -> `nix store sign` |
| lix 2.96.0 | alias -> `nix store sign` |
| manix 2.37.0pre-5cc4538 | Deprecated -> `nix store sign` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | Deprecated -> `nix store sign` |
