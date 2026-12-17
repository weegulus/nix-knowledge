+++
name = "nix-cli-alias-profile-install"
description = "nix profile install -- alias of nix profile add"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference", "nix-cli-profile-add"]
status = "active"
verified = "2026-12-08"
+++

# nix profile install (alias)

`nix profile install` runs `nix profile add`. Read from the alias tables in each implementation's source; `nix __dump-cli` does not list aliases.

| implementation | alias |
|---|---|
| nix 2.35.6+jobserver (live) | Deprecated -> `nix profile add` |
| nix 2.36.0 | Deprecated -> `nix profile add` |
| determinate 3.24.5-main.59ec5e4 | Deprecated -> `nix profile add` |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | Deprecated -> `nix profile add` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | Deprecated -> `nix profile add` |
