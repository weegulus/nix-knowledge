+++
name = "nix-cli-alias-doctor"
description = "nix doctor -- alias of nix config check"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference", "nix-cli-config-check"]
status = "active"
verified = "2026-12-08"
+++

# nix doctor (alias)

`nix doctor` runs `nix config check`. Read from the alias tables in each implementation's source; `nix __dump-cli` does not list aliases.

| implementation | alias |
|---|---|
| nix 2.35.6+jobserver (live) | Deprecated -> `nix config check` |
| nix 2.36.0 | Deprecated -> `nix config check` |
| determinate 3.24.5-main.59ec5e4 | Deprecated -> `nix config check` |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | Deprecated -> `nix config check` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | Deprecated -> `nix config check` |
