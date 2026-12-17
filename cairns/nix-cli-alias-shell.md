+++
name = "nix-cli-alias-shell"
description = "nix shell -- alias of nix env shell"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference", "nix-cli-env-shell"]
status = "active"
verified = "2026-12-08"
+++

# nix shell (alias)

`nix shell` runs `nix env shell`. Read from the alias tables in each implementation's source; `nix __dump-cli` does not list aliases.

| implementation | alias |
|---|---|
| nix 2.35.6+jobserver (live) | AcceptedShorthand -> `nix env shell` |
| nix 2.36.0 | AcceptedShorthand -> `nix env shell` |
| determinate 3.24.5-main.59ec5e4 | AcceptedShorthand -> `nix env shell` |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | AcceptedShorthand -> `nix env shell` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | AcceptedShorthand -> `nix env shell` |
