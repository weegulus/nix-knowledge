+++
name = "nix-setting-builtin-builder-sandbox-paths"
description = "nix.conf setting builtin-builder-sandbox-paths -- A list of paths bind-mounted into Nix sandbox environments when running builtin builders."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-builtin-builder-sandbox-paths"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: builtin-builder-sandbox-paths

`builtin-builder-sandbox-paths = ...` in nix.conf, `--builtin-builder-sandbox-paths` / `--option builtin-builder-sandbox-paths ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | yes | `[]` |  |
| lix 2.96.0 | yes | `[]` |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (lix 2.95.4, lix 2.96.0)

A list of paths bind-mounted into Nix sandbox environments when running
builtin builders. This is an advanced setting and should usually not be
changed; the default provided by the package build should be work fine.
