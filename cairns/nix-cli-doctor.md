+++
name = "nix-cli-doctor"
description = "nix doctor -- check your system for potential problems and print a PASS or FAIL for each check"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-doctor"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix doctor

`nix doctor `

check your system for potential problems and print a PASS or FAIL for each check

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## flags

- `--check-remotes` : Whether to check remote builder connections. Note: When not running in a DAEMON context or as root, access previleges for the ssh-keys might be missing, breaking this check [only: lix 2.96.0]
