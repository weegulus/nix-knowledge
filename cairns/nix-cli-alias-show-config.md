+++
name = "nix-cli-alias-show-config"
description = "nix show-config -- alias of nix config show"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference", "nix-cli-config-show"]
status = "active"
verified = "2026-12-08"
+++

# nix show-config (alias)

`nix show-config` runs `nix config show`. Read from the alias tables in each implementation's source; `nix __dump-cli` does not list aliases.

| implementation | alias |
|---|---|
| nix 2.35.6+jobserver (live) | Deprecated -> `nix config show` |
| nix 2.36.0 | Deprecated -> `nix config show` |
| determinate 3.24.5-main.59ec5e4 | Deprecated -> `nix config show` |
| lix 2.95.4 | alias -> `nix config show` |
| lix 2.96.0 | alias -> `nix config show` |
| manix 2.37.0pre-5cc4538 | Deprecated -> `nix config show` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | Deprecated -> `nix config show` |
