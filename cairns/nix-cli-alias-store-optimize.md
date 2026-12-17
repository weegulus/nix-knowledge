+++
name = "nix-cli-alias-store-optimize"
description = "nix store optimize -- alias of nix store optimise"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference", "nix-cli-store-optimise"]
status = "active"
verified = "2026-12-08"
+++

# nix store optimize (alias)

`nix store optimize` runs `nix store optimise`. Read from the alias tables in each implementation's source; `nix __dump-cli` does not list aliases.

| implementation | alias |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | LinguisticVariation -> `nix store optimise` |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | LinguisticVariation -> `nix store optimise` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |
