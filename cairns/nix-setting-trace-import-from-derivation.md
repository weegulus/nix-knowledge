+++
name = "nix-setting-trace-import-from-derivation"
description = "nix.conf setting trace-import-from-derivation -- By default, Nix allows Import from Derivation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-trace-import-from-derivation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: trace-import-from-derivation

`trace-import-from-derivation = ...` in nix.conf, `--trace-import-from-derivation` / `--option trace-import-from-derivation ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

By default, Nix allows [Import from Derivation](https://nix.dev/manual/nix/latest/language/import-from-derivation.html).

When this setting is `true`, Nix logs a warning indicating that it performed such an import.
This option has no effect if `allow-import-from-derivation` is disabled.
