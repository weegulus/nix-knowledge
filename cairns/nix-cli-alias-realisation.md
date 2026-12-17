+++
name = "nix-cli-alias-realisation"
description = "nix realisation -- alias of nix store build-trace"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference", "nix-cli-store-build-trace"]
status = "active"
verified = "2026-12-08"
+++

# nix realisation (alias)

`nix realisation` runs `nix store build-trace`. Read from the alias tables in each implementation's source; `nix __dump-cli` does not list aliases.

| implementation | alias |
|---|---|
| nix 2.35.6+jobserver (live) | Deprecated -> `nix store build-trace` |
| nix 2.36.0 | Deprecated -> `nix store build-trace` |
| determinate 3.24.5-main.59ec5e4 | Deprecated -> `nix store build-trace` |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | Deprecated -> `nix store build-trace` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |
