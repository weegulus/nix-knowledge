+++
name = "nix-cli-alias-verify"
description = "nix verify -- alias of nix store verify"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference", "nix-cli-store-verify"]
status = "active"
verified = "2026-12-08"
+++

# nix verify (alias)

`nix verify` runs `nix store verify`. Read from the alias tables in each implementation's source; `nix __dump-cli` does not list aliases.

| implementation | alias |
|---|---|
| nix 2.35.6+jobserver (live) | Deprecated -> `nix store verify` |
| nix 2.36.0 | Deprecated -> `nix store verify` |
| determinate 3.24.5-main.59ec5e4 | Deprecated -> `nix store verify` |
| lix 2.95.4 | alias -> `nix store verify` |
| lix 2.96.0 | alias -> `nix store verify` |
| manix 2.37.0pre-5cc4538 | Deprecated -> `nix store verify` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | Deprecated -> `nix store verify` |
