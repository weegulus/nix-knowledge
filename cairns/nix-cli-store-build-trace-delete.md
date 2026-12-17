+++
name = "nix-cli-store-build-trace-delete"
description = "nix store build-trace delete -- delete build traces from the store"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-store-build-trace-delete"]
related = ["nix-reference", "nix-cli-store-build-trace"]
status = "active"
verified = "2026-12-08"
+++

# nix store build-trace delete

`nix store build-trace delete id...`

delete build traces from the store

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | yes, needs `nix-command` |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | yes, needs `nix-command` |
| nixsuper 2.35.0pre-b327961 | no |

## doc (nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

# Description

Delete build traces from the store.

# Examples

Delete a build trace by its ID:

```console
$ nix store build-trace delete /nix/store/wfyy9qiwph8zxk68g4p71nrxi0k59x5y-python3-minimal-3.13.12.drv^debug
```
