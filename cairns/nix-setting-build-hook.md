+++
name = "nix-setting-build-hook"
description = "nix.conf setting build-hook -- The path to the helper program that executes remote builds."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-build-hook"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: build-hook

`build-hook = ...` in nix.conf, `--build-hook` / `--option build-hook ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `["nix", "__build-remote"]` |  |
| nix 2.36.0 | yes | `["nix", "__build-remote"]` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `["nix", "__build-remote"]` |  |
| lix 2.95.4 | yes | `[]` |  |
| lix 2.96.0 | yes | `[]` |  |
| manix 2.37.0pre-5cc4538 | yes | `["nix", "__build-remote"]` |  |
| nixdram 2.36.0-4 | yes | `["nix", "__build-remote"]` |  |
| nixsuper 2.35.0pre-b327961 | yes | `["nix", "__build-remote"]` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The path to the helper program that executes remote builds.

Nix communicates with the build hook over `stdio` using a custom protocol to request builds that cannot be performed directly by the Nix daemon.
The default value is the internal Nix binary that implements remote building.

> **Important**
>
> Change this setting only if you really know what you’re doing.

## doc (lix 2.95.4, lix 2.96.0)

The path to the helper program that executes remote builds.

Lix communicates with the build hook over `stdio` using a custom protocol to request builds that cannot be performed directly by the Nix daemon.
The default value is the internal Lix binary that implements remote building.

> **Warning**
> Change this setting only if you really know what you’re doing.
