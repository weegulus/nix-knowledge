+++
name = "nix-setting-warn-import-from-derivation"
description = "nix.conf setting warn-import-from-derivation -- By default, Lix allows you to `import` from a derivation, allowing building at evaluation time."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-warn-import-from-derivation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: warn-import-from-derivation

`warn-import-from-derivation = ...` in nix.conf, `--warn-import-from-derivation` / `--option warn-import-from-derivation ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (lix 2.95.4, lix 2.96.0)

By default, Lix allows you to `import` from a derivation, allowing
building at evaluation time. With this option set to true, Lix will
throw a warning when evaluating an expression that uses this feature,
allowing users to know when their evaluation will requires any builds
to take place.

This option has no effect when `allow-import-from-derivation` is `false`.
