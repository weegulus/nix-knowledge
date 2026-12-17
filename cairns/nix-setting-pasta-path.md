+++
name = "nix-setting-pasta-path"
description = "nix.conf setting pasta-path -- If set to an absolute path, enables fully sandboxing fixed-output derivations, by using `pasta` to pass network traffic between the private network namespace."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-pasta-path"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: pasta-path

`pasta-path = ...` in nix.conf, `--pasta-path` / `--option pasta-path ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | yes | `""` |  |
| lix 2.96.0 | yes | `""` |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (lix 2.95.4, lix 2.96.0)

If set to an absolute path, enables fully sandboxing fixed-output
derivations, by using `pasta` to pass network traffic between the
private network namespace. This allows for greater levels of isolation
of builds to the host.
