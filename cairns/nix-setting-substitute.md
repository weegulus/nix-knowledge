+++
name = "nix-setting-substitute"
description = "nix.conf setting substitute -- If set to `true` (default), Nix uses binary substitutes if available."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-substitute", "build-use-substitutes"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: substitute

`substitute = ...` in nix.conf, `--substitute` / `--option substitute ...` on the command line.

aliases: `build-use-substitutes`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `true` |  |
| nix 2.36.0 | yes | `true` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `true` |  |
| lix 2.95.4 | yes | `true` |  |
| lix 2.96.0 | yes | `true` |  |
| manix 2.37.0pre-5cc4538 | yes | `true` |  |
| nixdram 2.36.0-4 | yes | `true` |  |
| nixsuper 2.35.0pre-b327961 | yes | `true` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to `true` (default), Nix uses binary substitutes if
available. This option can be disabled to force building from
source.

## doc (lix 2.95.4, lix 2.96.0)

If set to `true` (default), Lix will use binary substitutes if
available. This option can be disabled to force building from
source.
