+++
name = "nix-cli-alias-add-to-store"
description = "nix add-to-store -- alias of nix store add-path"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference", "nix-cli-store-add-path"]
status = "active"
verified = "2026-12-08"
+++

# nix add-to-store (alias)

`nix add-to-store` runs `nix store add-path`. Read from the alias tables in each implementation's source; `nix __dump-cli` does not list aliases.

| implementation | alias |
|---|---|
| nix 2.35.6+jobserver (live) | Deprecated -> `nix store add-path` |
| nix 2.36.0 | Deprecated -> `nix store add-path` |
| determinate 3.24.5-main.59ec5e4 | Deprecated -> `nix store add-path` |
| lix 2.95.4 | alias -> `nix store add-path` |
| lix 2.96.0 | alias -> `nix store add-path` |
| manix 2.37.0pre-5cc4538 | Deprecated -> `nix store add-path` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | Deprecated -> `nix store add-path` |
